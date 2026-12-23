"""Replace ROBOPlay visible brand literals without touching identifiers or packages.

Only const-string/const-string/jumbo literal lines are edited. Class names such as
ZkPlayShellApplication, method names and package components remain upstream-compatible.
"""
from pathlib import Path
import sys

roots = [Path(a) for a in sys.argv[1:]]
files = 0
lines_changed = 0
for root in roots:
    for path in root.rglob("*.smali"):
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, FileNotFoundError):
            # FileNotFoundError on Windows is for irrelevant generated Kotlin classes
            # whose path exceeds MAX_PATH; none of those carry project branding.
            try:
                text = path.read_text(encoding="utf-8", errors="surrogateescape")
            except FileNotFoundError:
                continue
        out = []
        changed = False
        for line in text.splitlines(keepends=True):
            stripped = line.lstrip()
            if (stripped.startswith("const-string ") or stripped.startswith("const-string/jumbo ")) and ("ZkPlay" in line or "ZKPlay" in line):
                # Preserve legal/attribution strings that explain upstream provenance.
                if "licensed under" not in line and "xcertplay" not in line and "X-ZkPlay-" not in line:
                    line = line.replace("ZkPlay", "ROBOPlay").replace("ZKPlay", "ROBOPlay")
                    changed = True
                    lines_changed += 1
            out.append(line)
        if changed:
            path.write_text("".join(out), encoding="utf-8", errors="surrogateescape", newline="")
            files += 1
print(f"smali brand literals changed: {lines_changed} in {files} files")
