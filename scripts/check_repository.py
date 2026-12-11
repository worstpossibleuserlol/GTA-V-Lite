#!/usr/bin/env python3
"""Dependency-free structure and UI validation for the GTA V Lite repository."""
from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = (
    "README.md",
    "SECURITY.md",
    "CONTRIBUTING.md",
    "docs/compatibility/README.md",
    "docs/compatibility/device-matrix.md",
    "docs/compatibility/runtime-requirements.md",
    "docs/compatibility/mali-g610-test-plan.md",
    "docs/compatibility/16kb-page-size.md",
    "docs/storage/24gb-target.md",
    "docs/architecture/overview.md",
    "docs/architecture/android-lifecycle.md",
    "docs/ui/screen-spec.md",
    "native/vulkan-probe/CMakeLists.txt",
    "native/vulkan-probe/src/vulkan_probe.cpp",
    "app/src/main/cpp/CMakeLists.txt",
    "app/src/main/java/com/worstpossibleuserlol/gtavlite/MainActivity.kt",
    "app/src/main/java/com/worstpossibleuserlol/gtavlite/compat/DeviceSnapshot.kt",
    "app/src/main/java/com/worstpossibleuserlol/gtavlite/compat/VulkanProbe.java",
    "app/src/main/java/com/worstpossibleuserlol/gtavlite/storage/GameFolderRepository.kt",
    "app/src/main/java/com/worstpossibleuserlol/gtavlite/diagnostics/ThermalBudgetSnapshot.kt",
    "tools/file_audit/audit_directory.py",
    "tools/compatibility/collect_adb_report.py",
    "tools/android/check_16kb_alignment.py",
    "tools/performance/analyze_frame_times.py",
    "tests/unit/test_audit_directory.py",
    "tests/unit/test_frame_time_analysis.py",
    "tests/unit/test_16kb_alignment.py",
    "ui/prototype/index.html",
    "ui/prototype/styles.css",
    "ui/prototype/app.js",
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

    print(f"Repository checks passed. Parsed {html_path.relative_to(ROOT)}.")
    print("This does not certify physical-device compatibility or GTA V gameplay.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
