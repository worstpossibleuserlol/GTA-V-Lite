# Renderer Smoke-Test Requirements

The first renderer test must not load GTA V data.

1. Create an Android surface.
2. Create a Vulkan instance and select a qualifying physical device.
3. Verify required queues, formats, extensions, and limits.
4. Create a logical device and swapchain.
5. Clear/present a known color frame.
6. Compile one vertex and fragment shader.
7. Render a simple test primitive.
8. Validate resize, pause/resume, and surface recreation.
9. Capture validation output, frame timings, and driver identity.

Passing this test only validates the tested renderer path and device tuple. It does not prove GTA V compatibility or gameplay performance.
