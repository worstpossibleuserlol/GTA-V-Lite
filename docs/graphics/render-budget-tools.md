# Render and memory budgeting tools

Five new estimates support low-end graphics planning without pretending to benchmark a game:

1. Render-scale resolution and pixel-count calculator.
2. Framebuffer attachment/buffering memory estimator.
3. Texture-memory estimator for common uncompressed, ETC2, and ASTC block formats with mip levels.
4. Recursive graphics-profile diff.
5. Fail-closed Vulkan feature gate evaluator (false means blocked; missing means unknown).

Examples:

```sh
python -m tools.config.render_budget dimensions --width 1920 --height 1080 --scale 0.5
python -m tools.config.render_budget framebuffer --width 1280 --height 720 --scale 0.75
python -m tools.config.render_budget textures texture-budget.json
python -m tools.config.render_budget diff-profiles before.json after.json
python -m tools.config.render_budget feature-gates capability-check.json
```

Memory totals are raw estimates. Real GPU usage also depends on tiling, driver compression, alignment, multisampling, resource streaming, and runtime behavior. No estimate predicts FPS or proves Mali-G610 support.
