package com.worstpossibleuserlol.gtavlite

import android.app.Activity
import android.content.Intent
import android.graphics.Color
import android.graphics.Typeface
import android.net.Uri
import android.os.Bundle
import android.os.CancellationSignal
import android.os.Handler
import android.os.Looper
import android.view.Gravity
import android.view.View
import android.view.ViewGroup
import android.widget.Button
import android.widget.LinearLayout
import android.widget.ScrollView
import android.widget.TextView
import org.json.JSONObject
import java.io.File
import com.worstpossibleuserlol.gtavlite.compat.DeviceSnapshot
import com.worstpossibleuserlol.gtavlite.compat.VulkanProbe
import com.worstpossibleuserlol.gtavlite.diagnostics.ThermalBudgetSnapshot
import com.worstpossibleuserlol.gtavlite.diagnostics.DiagnosticReportExporter
import com.worstpossibleuserlol.gtavlite.storage.GameFolderRepository
import java.util.concurrent.Executors

/**
 * Native compatibility-first launcher shell.
 * It reports Android properties only and deliberately has no Play button:
 * no GTA V runtime is integrated.
 */
class MainActivity : Activity() {
    private lateinit var cards: LinearLayout
    private lateinit var folderRepository: GameFolderRepository
    private lateinit var folderStatus: TextView
    private lateinit var vulkanStatus: TextView
    private val worker = Executors.newSingleThreadExecutor()
    private val mainHandler = Handler(Looper.getMainLooper())
    @Volatile private var activeScanSignal: CancellationSignal? = null
    @Volatile private var latestVulkanJson: String? = null
    private var pendingDiagnosticsExport: String? = null

    companion object {
        private const val REQUEST_PICK_GAME_FOLDER = 4101
        private const val REQUEST_EXPORT_DIAGNOSTICS = 4102
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        window.statusBarColor = Color.rgb(13, 17, 27)
        window.navigationBarColor = Color.rgb(13, 17, 27)
        folderRepository = GameFolderRepository(this)

        val scroll = ScrollView(this).apply {
            setBackgroundColor(Color.rgb(13, 17, 27))
            isFillViewport = true
        }
        val page = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(22), dp(26), dp(22), dp(28))
        }
        scroll.addView(page)
        setContentView(scroll)

        page.addView(text("GTA V LITE", 12, Color.rgb(119, 224, 193), true))
        page.addView(text("Compatibility first", 29, Color.WHITE, true).also {
            it.setPadding(0, dp(8), 0, dp(4))
        })
        page.addView(text(
            "Android development shell · no game runtime included",
            14,
            Color.rgb(166, 181, 202),
            false
        ))
        page.addView(statusBanner())
        page.addView(sectionTitle("DEVICE REPORT"))

        cards = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL }
        page.addView(cards)

        val refresh = Button(this).apply {
            text = "Refresh device compatibility"
            isAllCaps = false
            setTextColor(Color.rgb(8, 32, 27))
            setBackgroundColor(Color.rgb(119, 224, 193))
            setOnClickListener { refreshDeviceReport() }
        }
        page.addView(refresh, marginParams(top = 14, bottom = 12))

        page.addView(sectionTitle("VULKAN INVENTORY"))
        vulkanStatus = text(
            "Not run. Inventory only; renderer and gameplay compatibility remain untested.",
            13,
            Color.rgb(190, 202, 219),
            false
        )
        page.addView(vulkanStatus, marginParams(bottom = 8))
        page.addView(actionButton("Run Vulkan device probe") { runVulkanProbe() }, marginParams(bottom = 10))

        page.addView(sectionTitle("PROJECT TARGETS"))
        page.addView(infoCard("Game data target", "24 GB · not packaged or measured"))
        page.addView(infoCard("Graphics goal", "Low settings · target configuration only"))
        page.addView(infoCard("Frame-rate goal", "60 FPS experimental · not measured"))
        page.addView(infoCard("Gameplay scope", "Story Mode first · runtime not integrated"))

        page.addView(sectionTitle("LOCAL GAME DATA"))
        folderStatus = text(
            if (folderRepository.selectedFolder() != null)
                "A local folder permission is saved. Scan only reads file metadata."
            else
                "No local folder selected.",
            13,
            Color.rgb(190, 202, 219),
            false
        )
        page.addView(folderStatus, marginParams(bottom = 8))
        page.addView(actionButton("Select local folder") { chooseGameFolder() }, marginParams(bottom = 8))
        page.addView(actionButton("Scan folder metadata") { scanSelectedFolder() }, marginParams(bottom = 8))
        page.addView(actionButton("Cancel scan") { activeScanSignal?.cancel() }, marginParams(bottom = 8))
        page.addView(actionButton("Export diagnostics JSON") { exportDiagnostics() }, marginParams(bottom = 8))
        page.addView(actionButton("Forget folder access") {
            folderRepository.forgetFolder()
            folderStatus.text = "Saved folder permission removed."
        }, marginParams(bottom = 10))
        page.addView(text(
            "Read-only metadata scan. It does not open, copy, modify, upload, or execute game files.",
            11,
            Color.rgb(154, 168, 188),
            false
        ))

        page.addView(sectionTitle("RUNTIME STATUS"))
        page.addView(infoCard("Game runtime", "Not selected / not integrated"))
        page.addView(infoCard("Vulkan renderer", "Not tested by this launcher"))
        page.addView(infoCard("Game data", "No game files bundled or scanned"))

        refreshDeviceReport()
    }

    private fun refreshDeviceReport() {
        cards.removeAllViews()
        try {
            val snapshot = DeviceSnapshot.collect(this)
            cards.addView(infoCard("Device", "${snapshot.manufacturer} ${snapshot.model}".trim()))
            cards.addView(infoCard("Device code", snapshot.deviceCode))
            cards.addView(infoCard("Android", "${snapshot.androidRelease} (API ${snapshot.sdkInt})"))
            cards.addView(infoCard("SoC model", snapshot.socModel ?: "Not reported by Android"))
            cards.addView(infoCard("Supported ABIs", snapshot.supportedAbis.joinToString().ifBlank { "Unknown" }))
            cards.addView(infoCard(
                "ARM64",
                if (snapshot.arm64V8aAvailable) "arm64-v8a is available" else "arm64-v8a not advertised"
            ))
            cards.addView(infoCard(
                "RAM",
                snapshot.totalRamBytes?.let { "${it / (1024 * 1024)} MB total" } ?: "Unknown"
            ))
            cards.addView(infoCard(
                "Available RAM",
                snapshot.availableRamBytes?.let { "${it / (1024 * 1024)} MB at capture time" } ?: "Unknown"
            ))
            cards.addView(infoCard(
                "Android Vulkan feature",
                if (snapshot.advertisesVulkan) "Advertised by Android; native Vulkan probe still required"
                else "Not advertised; final status needs native Vulkan query"
            ))
            val budget = ThermalBudgetSnapshot.collect(this)
            cards.addView(infoCard("Android thermal status", budget.thermalStatusLabel))
            cards.addView(infoCard("App process memory", "${budget.processPssKb} KB PSS"))
            cards.addView(infoCard("Native process memory", "${budget.nativePssKb} KB"))
            cards.addView(infoCard(
                "Android low-memory state",
                if (budget.lowMemory) "System reports low memory" else "No low-memory warning"
            ))
        } catch (error: Exception) {
            cards.addView(infoCard("Device report", "Failed: ${error.javaClass.simpleName}"))
        }
    }



    private fun runVulkanProbe() {
        vulkanStatus.text = "Querying Vulkan physical-device inventory…"
        worker.execute {
            val result = runCatching {
                val raw = VulkanProbe.nativeCollect()
                latestVulkanJson = raw
                val json = JSONObject(raw)
                val reportDirectory = File(filesDir, "diagnostics").apply { mkdirs() }
                val reportFile = File(reportDirectory, "vulkan-inventory-${System.currentTimeMillis()}.json")
                reportFile.writeText(raw, Charsets.UTF_8)

                val status = json.optString("status", "unknown")
                val devices = json.optJSONArray("devices")
                val summary = if (status == "enumerated" && devices != null) {
                    val lines = mutableListOf("Detected ${devices.length()} Vulkan device(s).")
                    val pageBytes = json.optLong("system_page_size_bytes", -1L)
                    if (pageBytes > 0L) lines.add("System memory page size: ${pageBytes} bytes")
                    for (index in 0 until devices.length()) {
                        val device = devices.optJSONObject(index) ?: continue
                        val api = device.optJSONObject("api_version")
                        val version = if (api == null) "unknown" else
                            "${api.optInt("major") }.${api.optInt("minor") }.${api.optInt("patch") }"
                        lines.add("${device.optString("name", "Unknown GPU")} · Vulkan $version")
                    }
                    lines.joinToString("\\n")
                } else {
                    "Vulkan probe status: $status · stage: ${json.optString("stage", "unknown")} · result: ${json.optInt("vk_result", 0)}"
                }
                "$summary\\nInventory only. No surface, shaders, renderer, or game was tested.\\nSaved privately: ${reportFile.name}"
            }
            mainHandler.post {
                if (isFinishing || isDestroyed) return@post
                vulkanStatus.text = result.getOrElse { error ->
                    "Vulkan probe failed: ${error.javaClass.simpleName}. Check device driver and diagnostics."
                }
            }
        }
    }

    private fun exportDiagnostics() {
        val report = runCatching {
            DiagnosticReportExporter.build(
                context = this,
                device = DeviceSnapshot.collect(this),
                thermal = ThermalBudgetSnapshot.collect(this),
                vulkanJson = latestVulkanJson,
            )
        }.getOrElse { error ->
            folderStatus.text = "Could not prepare diagnostics: " + error.javaClass.simpleName
            return
        }

        val intent = Intent(Intent.ACTION_CREATE_DOCUMENT).apply {
            addCategory(Intent.CATEGORY_OPENABLE)
            type = "application/json"
            putExtra(Intent.EXTRA_TITLE, "gtav-lite-diagnostics.json")
        }
        pendingDiagnosticsExport = report
        @Suppress("DEPRECATION")
        startActivityForResult(intent, REQUEST_EXPORT_DIAGNOSTICS)
    }
    private fun actionButton(label: String, action: () -> Unit): Button =
        Button(this).apply {
            text = label
            isAllCaps = false
            setOnClickListener { action() }
        }

    private fun chooseGameFolder() {
        val intent = Intent(Intent.ACTION_OPEN_DOCUMENT_TREE).apply {
            addFlags(
                Intent.FLAG_GRANT_READ_URI_PERMISSION or
                    Intent.FLAG_GRANT_PERSISTABLE_URI_PERMISSION
            )
        }
        @Suppress("DEPRECATION")
        startActivityForResult(intent, REQUEST_PICK_GAME_FOLDER)
    }

    @Deprecated("Uses the platform document-tree picker for broad Android compatibility.")
    override fun onActivityResult(requestCode: Int, resultCode: Int, data: Intent?) {
        super.onActivityResult(requestCode, resultCode, data)
        if (requestCode == REQUEST_EXPORT_DIAGNOSTICS) {
            val report = pendingDiagnosticsExport
            pendingDiagnosticsExport = null
            if (resultCode != RESULT_OK || data?.data == null) {
                folderStatus.text = "Diagnostics export cancelled."
                return
            }
            val uri = data.data!!
            try {
                contentResolver.openOutputStream(uri, "w")?.bufferedWriter(Charsets.UTF_8)?.use {
                    it.write(report ?: error("No pending diagnostics report"))
                } ?: error("Android did not provide an output stream")
                folderStatus.text = "Diagnostics JSON exported. Review it before sharing."
            } catch (error: Exception) {
                folderStatus.text = "Export failed: " + error.javaClass.simpleName
            }
            return
        }
        if (requestCode != REQUEST_PICK_GAME_FOLDER || resultCode != RESULT_OK) return
        val uri: Uri = data?.data ?: run {
            folderStatus.text = "No folder was returned by Android."
            return
        }
        try {
            val grantedFlags = data.flags and Intent.FLAG_GRANT_READ_URI_PERMISSION
            if (grantedFlags == 0) {
                folderStatus.text = "Android did not grant read access to that folder."
                return
            }
            folderRepository.rememberReadOnlyFolder(uri)
            folderStatus.text = "Folder access saved. Tap Scan folder metadata to inspect it."
        } catch (error: Exception) {
            folderStatus.text = "Could not save folder permission: ${error.javaClass.simpleName}"
        }
    }

    private fun scanSelectedFolder() {
        val uri = folderRepository.selectedFolder()
        if (uri == null) {
            folderStatus.text = "Select a local folder first. The permission may have been revoked."
            return
        }
        activeScanSignal?.cancel()
        val signal = CancellationSignal()
        activeScanSignal = signal
        folderStatus.text = "Scanning folder metadata…"
        worker.execute {
            val result = runCatching { folderRepository.scanMetadata(uri, signal) }
            mainHandler.post {
                if (isFinishing || isDestroyed) return@post
                activeScanSignal = null
                result.onSuccess { summary ->
                    val targetBytes = 24_000_000_000L
                    val knownBytes = summary.totalBytes
                    val formatGb: (Long) -> String = { bytes ->
                        String.format(java.util.Locale.ROOT, "%.3f GB", bytes.toDouble() / 1_000_000_000.0)
                    }
                    val targetProgress = knownBytes.toDouble() * 100.0 / targetBytes.toDouble()
                    val scanIncomplete = summary.truncated ||
                        summary.unknownSizeCount > 0 ||
                        summary.errors.isNotEmpty()
                    val targetState = when {
                        knownBytes > targetBytes ->
                            "OVER 24 GB TARGET by ${formatGb(knownBytes - targetBytes)} (known files alone)."
                        scanIncomplete ->
                            "NOT CONFIRMED: scan is partial; additional or unknown-size files may change the total."
                        knownBytes == targetBytes ->
                            "EXACTLY AT 24 GB by scanned file metadata."
                        else ->
                            "WITHIN 24 GB TARGET by scanned metadata; ${formatGb(targetBytes - knownBytes)} remains."
                    }
                    val size = formatGb(knownBytes)
                    folderStatus.text = buildString {
                        append(if (scanIncomplete) "Scan incomplete or contains warnings." else "Metadata scan complete.")
                        append("\nFiles: ${summary.fileCount} · Folders: ${summary.directoryCount}")
                        append("\nKnown size: $size")
                        append("\n24 GB package-budget usage: ${String.format(java.util.Locale.ROOT, "%.1f%%", targetProgress)}")
                        append("\n$targetState")
                        append("\nSize is not proof that required game files are complete or compatible.")
                        if (summary.unknownSizeCount > 0) append("\nUnknown file sizes: ${summary.unknownSizeCount}")
                        if (summary.truncated) append("\nThe scan reached its safety limit.")
                        if (summary.errors.isNotEmpty()) append("\nWarnings: ${summary.errors.size}")
                    }
                }.onFailure { error ->
                    folderStatus.text = "Scan failed: ${error.javaClass.simpleName}"
                }
            }
        }
    }

    override fun onDestroy() {
        activeScanSignal?.cancel()
        worker.shutdownNow()
        super.onDestroy()
    }

    private fun statusBanner(): View = TextView(this).apply {
        text = "RESEARCH BUILD  ·  NOT PLAYABLE"
        textSize = 11f
        typeface = Typeface.DEFAULT_BOLD
        setTextColor(Color.rgb(255, 208, 128))
        setBackgroundColor(Color.rgb(54, 42, 27))
        setPadding(dp(14), dp(12), dp(14), dp(12))
        gravity = Gravity.CENTER_VERTICAL
        layoutParams = marginParams(top = 20, bottom = 16)
    }

    private fun sectionTitle(label: String): TextView =
        text(label, 11, Color.rgb(119, 224, 193), true).apply {
            setPadding(0, dp(22), 0, dp(9))
        }

    private fun infoCard(title: String, value: String): View {
        val card = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(15), dp(13), dp(15), dp(13))
            setBackgroundColor(Color.rgb(22, 30, 45))
        }
        card.addView(text(title, 11, Color.rgb(154, 168, 188), true))
        card.addView(text(value.ifBlank { "Unknown" }, 15, Color.WHITE, false).apply {
            setPadding(0, dp(6), 0, 0)
        })
        card.layoutParams = marginParams(bottom = 8)
        return card
    }

    private fun text(value: String, size: Int, color: Int, bold: Boolean): TextView =
        TextView(this).apply {
            text = value
            textSize = size.toFloat()
            setTextColor(color)
            if (bold) typeface = Typeface.DEFAULT_BOLD
            setLineSpacing(dp(2).toFloat(), 1f)
        }

    private fun marginParams(top: Int = 0, bottom: Int = 0): LinearLayout.LayoutParams =
        LinearLayout.LayoutParams(
            ViewGroup.LayoutParams.MATCH_PARENT,
            ViewGroup.LayoutParams.WRAP_CONTENT
        ).apply {
            topMargin = dp(top)
            bottomMargin = dp(bottom)
        }

    private fun dp(value: Int): Int = (value * resources.displayMetrics.density).toInt()
}
