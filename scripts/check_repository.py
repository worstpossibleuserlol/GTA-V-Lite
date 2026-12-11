#!/usr/bin/env python3
"""Dependency-free structure and UI validation for the GTA V Lite repository."""
from __future__ import annotations
from html.parser import HTMLParser
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = (
    "README.md", "SECURITY.md", "CONTRIBUTING.md",
    "docs/compatibility/README.md", "docs/compatibility/device-matrix.md",
    "docs/compatibility/runtime-requirements.md", "docs/compatibility/mali-g610-test-plan.md",
    "docs/compatibility/vulkan-probe.md", "docs/compatibility/vulkan-requirement-evaluator.md",
    "docs/storage/24gb-target.md", "docs/storage/package-audit.md",
    "docs/architecture/overview.md", "docs/architecture/android-lifecycle.md",
    "docs/ui/screen-spec.md", "docs/feature-pack/30-features.md",
    "docs/compatibility/qualification-tool.md", "docs/storage/package-safety-tools.md",
    "docs/performance/benchmark-quality.md", "docs/graphics/render-budget-tools.md",
    "docs/testing/apk-audit.md", "docs/quality/repository-guardrails.md",
    "native/vulkan-probe/CMakeLists.txt", "native/vulkan-probe/src/vulkan_probe.cpp",
    "tools/file_audit/audit_directory.py", "tools/compatibility/collect_adb_report.py",
    "tools/compatibility/evaluate_vulkan_requirements.py", "tools/compatibility/qualification.py",
    "tools/package/manifest.py", "tools/package/package_safety.py",
    "tools/config/validate_graphics_profile.py", "tools/config/render_budget.py",
    "tools/performance/analyze_frame_times.py", "tools/performance/compare_reports.py",
    "tools/performance/benchmark_quality.py", "tools/android/apk_audit.py",
    "tools/diagnostics/redact_json_report.py", "tools/quality/repository_guard.py",
    "config/renderer/required-vulkan-features.example.json",
    "tests/unit/test_audit_directory.py", "tests/unit/test_adb_report.py",
    "tests/unit/test_frame_time_analysis.py", "tests/unit/test_manifest.py",
    "tests/unit/test_vulkan_requirements.py", "tests/unit/test_graphics_profile.py",
    "tests/unit/test_redaction.py", "tests/unit/test_compare_reports.py",
    "tests/unit/test_qualification.py", "tests/unit/test_package_safety.py",
    "tests/unit/test_benchmark_quality.py", "tests/unit/test_render_budget.py",
    "tests/unit/test_apk_audit.py", "tests/unit/test_repository_guard.py",
    "ui/prototype/index.html", "ui/prototype/styles.css", "ui/prototype/app.js",
)

class PrototypeParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.errors: list[str] = []
        self.ids: set[str] = set()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for name, value in attrs:
            if name == "id" and value:
                if value in self.ids:
                    self.errors.append(f"duplicate HTML id: {value}")
                self.ids.add(value)

def main() -> int:
    missing = [item for item in REQUIRED_FILES if not (ROOT / item).is_file()]
    if missing:
        print("Missing required files:")
        for item in missing:
            print(f" - {item}")
        return 1
    html_path = ROOT / "ui/prototype/index.html"
    parser = PrototypeParser()
    try:
        parser.feed(html_path.read_text(encoding="utf-8"))
        parser.close()
    except Exception as exc:
        print(f"HTML parse failed: {exc}")
        return 1
    if parser.errors:
        print("HTML checks failed:")
        for error in parser.errors:
            print(f" - {error}")
        return 1
    print(f"Repository structure checks passed. Parsed {html_path.relative_to(ROOT)}.")
    print("This does not build an APK, native Vulkan library, or GTA V runtime.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
