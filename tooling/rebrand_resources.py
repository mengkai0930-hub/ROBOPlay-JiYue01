"""Apply the ROBOPlay project rename to decoded visible resources only.

Upstream attribution lines are intentionally excluded from mechanical replacement;
the default and zh-CN provenance notices are expanded separately by hand.
Internal Java classes under com.shilapi/com.zkplay are never renamed here.
"""
from pathlib import Path
import re
import sys

root = Path(sys.argv[1]) / "apktool-base"
changed_files = 0
replaced = 0
for path in sorted((root / "res").glob("values*/strings.xml")):
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines(keepends=True)
    out = []
    for line in lines:
        if 'name="receiver_based_on_xcertplay_licensed_under_gpl_3_0_diplay"' not in line and ("ZkPlay" in line or "ZKPlay" in line):
            count = line.count("ZkPlay")
            replaced += count
            count_upper = line.count("ZKPlay")
            replaced += count_upper
            line = line.replace("ZkPlay", "ROBOPlay").replace("ZKPlay", "ROBOPlay")
        out.append(line)
    updated = "".join(out)
    if updated != text:
        path.write_text(updated, encoding="utf-8", newline="")
        changed_files += 1

for name in ("settings-backup.html", "settings-code.html"):
    path = root / "assets" / name
    if path.is_file():
        text = path.read_text(encoding="utf-8")
        count = text.count("ZkPlay")
        if count:
            path.write_text(text.replace("ZkPlay", "ROBOPlay"), encoding="utf-8", newline="")
            replaced += count
            changed_files += 1
print(f"ROBOPlay rebrand: string occurrences={replaced}, files={changed_files}")
