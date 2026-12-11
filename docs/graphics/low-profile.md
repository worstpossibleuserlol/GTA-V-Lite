# Low Graphics Profile

The Low profile is a proposed performance-first preset for the target Mali device. It must remain adjustable and must not force unsupported renderer options.

Suggested categories:
- 720p output goal with dynamic render scaling as an experiment.
- Low texture, shadow, reflection, effect, population, and distance settings.
- System Vulkan driver as the initial baseline.
- Shader cache isolated by renderer/driver identity.
- Optional settings must show whether they require a full restart.

The profile is not measured on the Infinix Note Edge. Do not claim that it yields 60 FPS or that every setting is available in the selected runtime.
