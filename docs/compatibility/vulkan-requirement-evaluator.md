# Vulkan Probe Requirement Evaluator

The helper at `tools/vulkan/evaluate_report.py` compares a saved native probe JSON report with a renderer requirement JSON file.

Run:
`python tools/vulkan/evaluate_report.py probe.json renderer-requirements.json --output comparison.json`

The template at `config/renderer/mali-g610-requirements.template.json` is intentionally empty. Until a renderer/runtime is selected and its requirements are known, the tool reports UNKNOWN. It never invents Vulkan extensions or features.

A “requirements_met_for_this_probe_only” result is narrow: it compares only the declared extension names, core feature booleans, and optimal-tiling format flags. It does not test Android surface creation, swapchain presentation, shader compilation, memory pressure, rendering correctness, engine startup, or gameplay.
