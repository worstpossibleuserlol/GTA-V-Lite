# Tests

- `unit/` — deterministic local logic tests, including the 30-feature engineering tool pack.
- `integration/` — future file-import, runtime-adapter, and UI integration tests.
- `device/` — physical-device Vulkan, sustained-performance, installation, and gameplay qualification.

Run all Python unit tests with:

```sh
python -m unittest discover -s tests/unit -v
```

Every test report must state what was actually run. Do not store proprietary assets or unredacted logs in test fixtures. Passing local logic tests does not establish Android runtime, Vulkan rendering, or GTA V gameplay compatibility.
