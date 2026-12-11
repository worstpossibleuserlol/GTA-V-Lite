# User-Exported Diagnostics Format

The Android launcher can export a JSON report through Android's document picker. Export is user-initiated; the app does not upload it.

## Included
- App package/version.
- Device manufacturer/model/code, Android release/API, supported ABIs, reported SoC model.
- Total and currently available RAM readings.
- Android thermal status and app process PSS breakdown.
- Optional Vulkan physical-device inventory.
- Explicit limitations and privacy flags.

## Excluded
- Android serial numbers and unique hardware IDs.
- Account credentials, authentication tokens, installed-app inventory.
- Absolute file paths and selected Storage Access Framework URIs.
- Game archives, executable files, saves, screenshots, and proprietary assets.

Review the JSON before sharing. Device model and GPU/driver information can still identify a device family. The report is diagnostic evidence, not proof that a renderer or GTA V build works.
