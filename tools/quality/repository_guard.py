#!/usr/bin/env python3
"""Repository content, Markdown links, secret patterns, release gates, and dependency inventory."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any
from urllib.parse import unquote, urlparse

MARKDOWN_LINK = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)")
SECRET_PATTERNS = (
    ("private_key", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |)PRIVATE KEY-----")),
    ("github_token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr|github_pat)_[A-Za-z0-9_]{20,}\b")),
    ("aws_access_key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("assigned_secret", re.compile(r"""(?i)\b(?:api[_-]?key|client[_-]?secret|access[_-]?token)\s*[:=]\s*["'][^"']{12,}["']""")),
)
FORBIDDEN_GAME_EXTENSIONS = {
    ".rpf", ".ydr", ".ytd", ".yft", ".ybn", ".ymap", ".ytyp", ".ycd",
    ".ysc", ".ynv", ".awc", ".rel", ".gxt2", ".fxc",
}
TEXT_SUFFIXES = {".md", ".py", ".json", ".yaml", ".yml", ".toml", ".txt", ".xml", ".kt", ".java", ".cpp", ".h", ".gradle", ".kts"}


def check_markdown_links(root: Path) -> dict[str, Any]:
    root = root.resolve()
    broken: list[dict[str, str]] = []
    checked = 0
    for source in sorted(root.rglob("*.md")):
        if any(part in {".git", ".venv", "build", "dist"} for part in source.parts):
            continue
        try:
            text = source.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            continue
        for match in MARKDOWN_LINK.finditer(text):
            raw = match.group(1).strip().split()[0].strip("<>")
            parsed = urlparse(raw)
            if parsed.scheme or raw.startswith("//") or not parsed.path:
                continue
            target_text = unquote(parsed.path)
            target = (source.parent / target_text).resolve() if not target_text.startswith("/") else (root / target_text.lstrip("/")).resolve()
            try:
                target.relative_to(root)
            except ValueError:
                broken.append({"source": source.relative_to(root).as_posix(), "target": raw, "reason": "link escapes repository"})
                continue
            checked += 1
            if not target.exists():
                broken.append({"source": source.relative_to(root).as_posix(), "target": raw, "reason": "target does not exist"})
    return {"checked_local_links": checked, "broken_links": broken, "status": "clean" if not broken else "broken_links_found"}


def scan_repository_policy(root: Path, *, max_file_bytes: int = 100_000_000) -> dict[str, Any]:
    root = root.resolve()
    if not root.is_dir():
        raise ValueError("repository root must be a directory")
    if max_file_bytes <= 0:
        raise ValueError("max_file_bytes must be positive")
    oversized: list[dict[str, Any]] = []
    forbidden: list[dict[str, str]] = []
    symlinks: list[str] = []
    files_scanned = 0
    for path in root.rglob("*"):
        if any(part in {".git", ".venv", "build", "dist"} for part in path.parts):
            continue
        try:
            if path.is_symlink():
                symlinks.append(path.relative_to(root).as_posix())
                continue
            if not path.is_file():
                continue
            files_scanned += 1
            relative = path.relative_to(root).as_posix()
            size = path.stat().st_size
            if size > max_file_bytes:
                oversized.append({"path": relative, "size_bytes": size})
            if path.suffix.lower() in FORBIDDEN_GAME_EXTENSIONS:
                forbidden.append({"path": relative, "extension": path.suffix.lower()})
        except OSError:
            oversized.append({"path": path.relative_to(root).as_posix(), "size_bytes": None})
    issues = bool(oversized or forbidden or symlinks)
    return {
        "schema_version": 1, "files_scanned": files_scanned,
        "oversized_files": oversized, "prohibited_game_asset_files": forbidden,
        "symlinks": symlinks, "status": "review_required" if issues else "clean",
        "note": "This is a filename/size guardrail, not a malware scanner or full legal review.",
    }


def scan_secret_patterns(root: Path) -> dict[str, Any]:
    """Find likely secret formats but never return matched secret text or source lines."""
    root = root.resolve()
    findings: list[dict[str, str]] = []
    scanned = 0
    for path in root.rglob("*"):
        if any(part in {".git", ".venv", "build", "dist"} for part in path.parts):
            continue
        try:
            if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES or path.stat().st_size > 5_000_000:
                continue
            content = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            continue
        scanned += 1
        for category, pattern in SECRET_PATTERNS:
            if pattern.search(content):
                findings.append({"path": path.relative_to(root).as_posix(), "category": category})
    unique = sorted({(item["path"], item["category"]) for item in findings})
    return {
        "files_scanned": scanned,
        "findings": [{"path": path, "category": category} for path, category in unique],
        "status": "review_required" if unique else "clean",
        "note": "Heuristic scan only. Findings are redacted and require manual review; a clean scan is not a guarantee.",
    }


def evaluate_release_checklist(evidence: dict[str, Any]) -> dict[str, Any]:
    required_true = (
        "signature_verified", "no_proprietary_assets", "third_party_notices_included",
        "compatibility_matrix_updated", "experimental_features_labeled",
        "privacy_reviewed", "package_audit_passed",
    )
    required_text = ("source_commit", "artifact_sha256", "android_abi", "release_notes")
    missing = [key for key in required_text if not isinstance(evidence.get(key), str) or not evidence[key].strip()]
    false_items = [key for key in required_true if evidence.get(key) is not True]
    digest = evidence.get("artifact_sha256", "")
    if digest and not re.fullmatch(r"[0-9a-fA-F]{64}", digest):
        missing.append("artifact_sha256 (must be 64 hex characters)")
    return {
        "status": "ready_for_human_release_review" if not missing and not false_items else "blocked",
        "missing_or_invalid": missing, "unchecked_or_false": false_items,
        "note": "This gate organizes evidence; it does not publish, sign, certify, or guarantee a release.",
    }


def _declared_pyproject_dependencies(path: Path) -> list[str]:
    """Read direct dependency strings without requiring tomllib (Python 3.10 support)."""
    source = path.read_text(encoding="utf-8")
    project = re.search(r"(?ms)^\[project\]\s*(.*?)(?=^\[|\Z)", source)
    if not project:
        return []
    match = re.search(r"(?ms)^\s*dependencies\s*=\s*\[(.*?)\]", project.group(1))
    if not match:
        return []
    return re.findall(r"""["']([^"']+)["']""", match.group(1))


def inventory_declared_dependencies(pyproject_path: Path, gradle_paths: list[Path]) -> dict[str, Any]:
    """Create a small SBOM-like inventory of declarations, not resolved/transitive packages."""
    dependencies: list[dict[str, str]] = []
    if pyproject_path.exists():
        for item in _declared_pyproject_dependencies(pyproject_path):
            match = re.match(r"([A-Za-z0-9_.-]+)\s*(.*)", item)
            if match:
                dependencies.append({"ecosystem": "pypi", "name": match.group(1), "declared_constraint": match.group(2).strip()})
    coordinate = re.compile(r"""(?:implementation|api|runtimeOnly|compileOnly|testImplementation)\(\s*["']([^:"']+):([^:"']+):([^"']+)["']\s*\)""")
    plugin = re.compile(r"""id\(\s*["']([^"']+)["']\s*\)\s*version\s*["']([^"']+)["']""")
    for gradle in gradle_paths:
        if not gradle.exists():
            continue
        content = gradle.read_text(encoding="utf-8")
        for group, name, version in coordinate.findall(content):
            dependencies.append({"ecosystem": "maven", "name": f"{group}:{name}", "declared_constraint": version})
        for plugin_id, version in plugin.findall(content):
            dependencies.append({"ecosystem": "gradle-plugin", "name": plugin_id, "declared_constraint": version})
    dependencies = sorted(dependencies, key=lambda item: (item["ecosystem"], item["name"], item["declared_constraint"]))
    return {
        "bom_format": "custom-declared-dependency-inventory", "spec_version": "1.0",
        "dependency_count": len(dependencies), "dependencies": dependencies,
        "note": "Only directly declared text entries are inventoried; no lockfile resolution, transitive graph, hashes, or license conclusion.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    links = sub.add_parser("links"); links.add_argument("root", type=Path)
    policy = sub.add_parser("scan"); policy.add_argument("root", type=Path); policy.add_argument("--max-file-bytes", type=int, default=100_000_000)
    secrets = sub.add_parser("secrets"); secrets.add_argument("root", type=Path)
    release = sub.add_parser("release-gate"); release.add_argument("evidence", type=Path)
    bom = sub.add_parser("dependency-inventory")
    bom.add_argument("--pyproject", type=Path, default=Path("pyproject.toml"))
    bom.add_argument("--gradle", type=Path, action="append", default=[])
    args = parser.parse_args()
    try:
        if args.command == "links": result = check_markdown_links(args.root)
        elif args.command == "scan": result = scan_repository_policy(args.root, max_file_bytes=args.max_file_bytes)
        elif args.command == "secrets": result = scan_secret_patterns(args.root)
        elif args.command == "release-gate": result = evaluate_release_checklist(json.loads(args.evidence.read_text(encoding="utf-8")))
        else: result = inventory_declared_dependencies(args.pyproject, args.gradle)
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        parser.exit(2, f"error: {exc}\n")
    print(json.dumps(result, indent=2))
    return 1 if result.get("status") in {"broken_links_found", "review_required", "blocked"} else 0


if __name__ == "__main__":
    raise SystemExit(main())
