# Graphics Profile Validation

The JSON profile at `config/profiles/low.json` is proposed and unverified. Validate its structure with:

`python tools/config/validate_graphics_profile.py config/profiles/low.json`

The validator checks field types, quality labels, render-scale range/order, and a supported list of target frame-rate values. It does not query Vulkan, detect available renderer settings, or certify that a specific profile works on Mali-G610. The app must hide or disable options unsupported by the selected runtime.
