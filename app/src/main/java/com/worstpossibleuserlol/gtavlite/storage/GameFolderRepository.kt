package com.worstpossibleuserlol.gtavlite.storage

import android.content.Context
import android.content.Intent
import android.net.Uri
import android.os.CancellationSignal
import android.provider.DocumentsContract
import android.provider.DocumentsContract.Document
import android.database.Cursor
import java.util.ArrayDeque

data class FolderScanSummary(
    val fileCount: Int,
    val directoryCount: Int,
    val totalBytes: Long,
    val unknownSizeCount: Int,
    val largestFiles: List<Pair<String, Long>>,
    val truncated: Boolean,
    val errors: List<String>,
) {
    val decimalGigabytes: Double
        get() = totalBytes.toDouble() / 1_000_000_000.0
}

/**
 * Stores a user-granted SAF tree URI and scans only document metadata.
 *
 * It never opens file contents, executes imported files, uploads data, or
 * changes the selected folder. The scan has entry/depth limits so a malformed
 * or unusually large document provider cannot cause unbounded recursion.
 */
class GameFolderRepository(context: Context) {
    private val appContext = context.applicationContext
    private val resolver = appContext.contentResolver
    private val preferences = appContext.getSharedPreferences("local_game_folder", Context.MODE_PRIVATE)

    fun rememberReadOnlyFolder(uri: Uri) {
        resolver.takePersistableUriPermission(uri, Intent.FLAG_GRANT_READ_URI_PERMISSION)
        preferences.edit().putString(KEY_TREE_URI, uri.toString()).apply()
    }

    fun selectedFolder(): Uri? {
        val raw = preferences.getString(KEY_TREE_URI, null) ?: return null
        val uri = runCatching { Uri.parse(raw) }.getOrNull() ?: return null
        val stillGranted = resolver.persistedUriPermissions.any {
            it.uri == uri && it.isReadPermission
        }
        return uri.takeIf { stillGranted }
    }

    fun forgetFolder() {
        val selected = selectedFolder()
        if (selected != null) {
            runCatching {
                resolver.releasePersistableUriPermission(
                    selected,
                    Intent.FLAG_GRANT_READ_URI_PERMISSION,
                )
            }
        }
        preferences.edit().remove(KEY_TREE_URI).apply()
    }

    fun scanMetadata(
        treeUri: Uri,
        cancellationSignal: CancellationSignal = CancellationSignal(),
        maxEntries: Int = DEFAULT_MAX_ENTRIES,
        maxDepth: Int = DEFAULT_MAX_DEPTH,
    ): FolderScanSummary {
        require(maxEntries > 0) { "maxEntries must be positive" }
        require(maxDepth >= 0) { "maxDepth cannot be negative" }

        val rootId = DocumentsContract.getTreeDocumentId(treeUri)
        val queue = ArrayDeque<Pair<String, Int>>()
        val visitedDirectories = HashSet<String>()
        val errors = mutableListOf<String>()
        val largest = mutableListOf<Pair<String, Long>>()
        queue.add(rootId to 0)
        visitedDirectories.add(rootId)

        var fileCount = 0
        var directoryCount = 0
        var totalBytes = 0L
        var unknownSizeCount = 0
        var inspectedEntries = 0
        var truncated = false

        val projection = arrayOf(
            Document.COLUMN_DOCUMENT_ID,
            Document.COLUMN_DISPLAY_NAME,
            Document.COLUMN_MIME_TYPE,
            Document.COLUMN_SIZE,
        )

        while (queue.isNotEmpty()) {
            if (cancellationSignal.isCanceled) {
                errors.add("Scan cancelled by user.")
                break
            }
            val (parentId, depth) = queue.removeFirst()
            val childrenUri = DocumentsContract.buildChildDocumentsUriUsingTree(treeUri, parentId)
            var cursor: Cursor? = null

            try {
                cursor = resolver.query(childrenUri, projection, null, null, null, cancellationSignal)
                if (cursor == null) {
                    errors.add("Provider returned no cursor for a directory.")
                    continue
                }

                val idColumn = cursor.getColumnIndexOrThrow(Document.COLUMN_DOCUMENT_ID)
                val nameColumn = cursor.getColumnIndexOrThrow(Document.COLUMN_DISPLAY_NAME)
                val mimeColumn = cursor.getColumnIndexOrThrow(Document.COLUMN_MIME_TYPE)
                val sizeColumn = cursor.getColumnIndexOrThrow(Document.COLUMN_SIZE)

                while (cursor.moveToNext()) {
                    if (cancellationSignal.isCanceled) break
                    inspectedEntries += 1
                    if (inspectedEntries > maxEntries) {
                        truncated = true
                        break
                    }

                    val documentId = cursor.getString(idColumn) ?: continue
                    val displayName = cursor.getString(nameColumn).orEmpty().ifBlank { "(unnamed)" }
                    val mimeType = cursor.getString(mimeColumn)
                    val isDirectory = mimeType == Document.MIME_TYPE_DIR

                    if (isDirectory) {
                        directoryCount += 1
                        if (depth >= maxDepth) {
                            truncated = true
                        } else if (visitedDirectories.add(documentId)) {
                            queue.add(documentId to depth + 1)
                        } else {
                            errors.add("Repeated directory identifier skipped: $displayName")
                        }
                    } else {
                        fileCount += 1
                        val size = if (cursor.isNull(sizeColumn)) -1L else cursor.getLong(sizeColumn)
                        if (size < 0L) {
                            unknownSizeCount += 1
                        } else {
                            totalBytes = try {
                                Math.addExact(totalBytes, size)
                            } catch (_: ArithmeticException) {
                                errors.add("Byte total overflowed; scan totals are incomplete.")
                                Long.MAX_VALUE
                            }
                            largest.add(displayName to size)
                        }
                    }
                }
            } catch (error: Exception) {
                errors.add("Could not inspect one directory: ${error.javaClass.simpleName}")
            } finally {
                cursor?.close()
            }

            if (truncated || cancellationSignal.isCanceled) break
        }

        return FolderScanSummary(
            fileCount = fileCount,
            directoryCount = directoryCount,
            totalBytes = totalBytes,
            unknownSizeCount = unknownSizeCount,
            largestFiles = largest.sortedByDescending { it.second }.take(10),
            truncated = truncated,
            errors = errors,
        )
    }

    companion object {
        private const val KEY_TREE_URI = "tree_uri"
        const val DEFAULT_MAX_ENTRIES = 200_000
        const val DEFAULT_MAX_DEPTH = 32
    }
}
