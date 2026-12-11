# Repository guardrails and release evidence

Five repository-quality helpers are included:

- Internal Markdown link checker.
- Public-repository scan for oversized files, symlinks, and known proprietary GTA asset extensions.
- Heuristic secret-pattern scanner that reports only file path and category, never the matched value or source line.
- Fail-closed release evidence checklist.
- Declared dependency inventory from pyproject/Gradle text.

Commands:

```sh
python -m tools.quality.repository_guard links .
python -m tools.quality.repository_guard scan . --max-file-bytes 100000000
python -m tools.quality.repository_guard secrets .
python -m tools.quality.repository_guard release-gate release-evidence.json
python -m tools.quality.repository_guard dependency-inventory --pyproject pyproject.toml --gradle app/build.gradle.kts
```

The scanners are guardrails, not complete DLP, malware, legal, cryptographic-signature, or dependency-resolution systems. Manually review results before publishing. The dependency inventory contains only directly declared dependencies, not the resolved or transitive graph.
