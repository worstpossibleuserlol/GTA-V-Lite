package com.worstpossibleuserlol.gtavlite

import android.app.Activity
import android.graphics.Color
import android.graphics.Typeface
import android.os.Bundle
import android.view.Gravity
import android.view.View
import android.view.ViewGroup
import android.widget.Button
import android.widget.LinearLayout
import android.widget.ScrollView
import android.widget.TextView
import com.worstpossibleuserlol.gtavlite.compat.DeviceSnapshot

/**
 * Native compatibility-first launcher shell.
 * It reports Android properties only and deliberately has no Play button:
 * no GTA V runtime is integrated.
 */
class MainActivity : Activity() {
    private lateinit var cards: LinearLayout

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        window.statusBarColor = Color.rgb(13, 17, 27)
        window.navigationBarColor = Color.rgb(13, 17, 27)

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

        page.addView(sectionTitle("PROJECT TARGETS"))
        page.addView(infoCard("Game data target", "24 GB · not packaged or measured"))
        page.addView(infoCard("Graphics goal", "Low settings · target configuration only"))
        page.addView(infoCard("Frame-rate goal", "60 FPS experimental · not measured"))
        page.addView(infoCard("Gameplay scope", "Story Mode first · runtime not integrated"))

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
        } catch (error: Exception) {
            cards.addView(infoCard("Device report", "Failed: ${error.javaClass.simpleName}"))
        }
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
