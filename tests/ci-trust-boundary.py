#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = ROOT / ".github" / "workflows"
TRUSTED_PUBLISHERS = {
    "development-release.yml",
    "release.yml",
}
HOSTED_RUNNER = "runs-on: ubuntu-latest"

workflow_paths = sorted(
    list(WORKFLOWS.glob("*.yml")) + list(WORKFLOWS.glob("*.yaml"))
)

if not workflow_paths:
    raise SystemExit("No GitHub Actions workflows found.")

for path in workflow_paths:
    text = path.read_text(encoding="utf-8")

    if "pull_request_target:" in text:
        raise SystemExit(
            f"{path.name}: pull_request_target is forbidden for this repository trust boundary."
        )

    path_entries = re.findall(r"(?m)^\s+- ['\"]([^'\"]+)['\"]\s*$", text)
    for entry in path_entries:
        if not any(char in entry for char in "*?[") and (ROOT / entry).is_dir():
            raise SystemExit(
                f"{path.name}: path filter names directory without recursive glob: {entry}"
            )

    if "pull_request:" not in text:
        continue

    if HOSTED_RUNNER not in text:
        raise SystemExit(
            f"{path.name}: public Free PR validation must use an isolated GitHub-hosted runner."
        )
    for runner in re.findall(r"(?m)^\\s*runs-on:\\s*(.+?)\\s*$", text):
        if runner.strip() != "ubuntu-latest":
            raise SystemExit(
                f"{path.name}: public Free pull requests may not access a self-hosted or dynamic runner."
            )

    if re.search(r"(?m)^\s*uses:\s*[^#\n]+@(main|master|HEAD)\s*$", text):
        raise SystemExit(
            f"{path.name}: pull-request workflow contains an unpinned mutable action branch."
        )

    if "permissions:" not in text or not re.search(
        r"(?m)^\s{2}contents:\s*read\s*$", text
    ):
        raise SystemExit(
            f"{path.name}: pull-request workflow must declare read-only contents permission."
        )

    write_permissions = re.findall(
        r"(?m)^\s{2}([A-Za-z0-9_-]+):\s*write\s*$", text
    )
    if write_permissions:
        joined = ", ".join(sorted(set(write_permissions)))
        raise SystemExit(
            f"{path.name}: pull-request workflow grants write permission: {joined}."
        )

for name in TRUSTED_PUBLISHERS:
    path = WORKFLOWS / name
    if not path.is_file():
        raise SystemExit(f"Trusted publisher workflow is missing: {name}")

    text = path.read_text(encoding="utf-8")
    if "pull_request:" in text or "pull_request_target:" in text:
        raise SystemExit(
            f"{name}: trusted publishing must never execute from a pull-request event."
        )
    if HOSTED_RUNNER not in text:
        raise SystemExit(
            f"{name}: trusted publisher must use isolated GitHub-hosted capacity."
        )


# Full Gate always proves the exact bytes. Distribution workflows remain separate.
full = (WORKFLOWS / "ci-full.yml").read_text()
package = full.split("\n  package:\n", 1)[1].split("\n  merge-gate:\n", 1)[0]
for required in (
    'test "$first" = "$second"',
    'python3 scripts/check-wordpress-org-package.py',
    'sha256sum -c -- *.zip.sha256',
    'GITHUB_STEP_SUMMARY',
    "if: github.event_name == 'workflow_dispatch'\n        uses: actions/upload-artifact@",
    'if-no-files-found: error',
):
    if required not in package:
        raise SystemExit(f"Missing Free package verification contract: {required}")
if 'continue-on-error:' in package or package.count('uses: actions/upload-artifact@') != 1:
    raise SystemExit('Unexpected Free upload or optional validation.')
print("Ultimate Commerce public CI trust boundary validated.")
