"""ROBOPlay JiYue01: replace Zeekr-facing branding with JiYue.

Only human-facing brand names/labels are changed. Technical identifiers that
must keep talking to the OEM/upstream plumbing (class names, reflection keys,
SharedPreferences keys, provider authorities, resource identifiers, log tags)
are intentionally not renamed.

Run from the workspace root or anywhere: the project root is this script's parent.
The script is idempotent for resources and fails loudly if a smali anchor is
missing or ambiguous.
"""
from __future__ import annotations
from pathlib import Path
import sys

PROJECT = Path(__file__).resolve().parent.parent
CORE = PROJECT / "analysis" / "smali-core-fresh" / "com" / "shilapi" / "xcertplay"
RES = PROJECT / "apktool-base" / "res"


def one(text: str, old: str, new: str, label: str) -> str:
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"{label}: expected exactly one anchor, got {count}")
    return text.replace(old, new, 1)


def replace_file(path: Path, old: str, new: str, label: str) -> None:
    text = path.read_text(encoding="utf-8")
    if new in text and old not in text:
        print(f"already applied: {label}")
        return
    path.write_text(one(text, old, new, label), encoding="utf-8", newline="\n")
    print(f"applied: {label}")


def rebrand_resources() -> None:
    mapping = [("极氪", "极越"), ("極氪", "極越"), ("ZEEKR", "JIYUE"), ("Zeekr", "JiYue")]
    changed_files = 0
    tokens = 0
    for path in sorted(RES.glob("values*/strings.xml")):
        text = path.read_text(encoding="utf-8")
        updated = text
        for old, new in mapping:
            # Resource identifiers use lowercase zeekr and are deliberately untouched.
            updated = updated.replace(old, new)
        if updated != text:
            changed_files += 1
            tokens += sum(text.count(old) for old, _ in mapping)
            path.write_text(updated, encoding="utf-8", newline="\n")
    print(f"resources: updated_files={changed_files} tokens_replaced={tokens}")


def rebrand_core_smali() -> None:
    # 1. AirPlay identity: default visible OEM label and migration of the old
    #    persisted label. The method descriptor and preference key stay intact.
    path = CORE / "AirPlayPersistence.smali"
    old = '''    const-string v0, "oem_label"

    const-string v1, "Zeekr"

    invoke-interface {p1, v0, v1}, Landroid/content/SharedPreferences;->getString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;

    move-result-object p1

    if-nez p1, :cond_18
'''
    new = '''    const-string v0, "oem_label"

    const-string v1, "极越"

    invoke-interface {p1, v0, v1}, Landroid/content/SharedPreferences;->getString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;

    move-result-object p1

    # ROBOPlay JiYue01 brand migration: a label previously persisted with the
    # old Zeekr spelling follows the new default. Custom user labels stay as-is.
    const-string v0, "Zeekr"

    invoke-virtual {v0, p1}, Ljava/lang/String;->equalsIgnoreCase(Ljava/lang/String;)Z

    move-result v0

    if-nez v0, :cond_jiyue_label_legacy_cn

    const-string p1, "极越"

    goto :cond_jiyue_label_migrated

    :cond_jiyue_label_legacy_cn

    const-string v0, "极氪"

    invoke-virtual {v0, p1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-nez v0, :cond_jiyue_label_legacy_tw

    const-string p1, "极越"

    goto :cond_jiyue_label_migrated

    :cond_jiyue_label_legacy_tw

    const-string v0, "極氪"

    invoke-virtual {v0, p1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-nez v0, :cond_jiyue_label_migrated

    const-string p1, "极越"

    :cond_jiyue_label_migrated

    if-nez p1, :cond_18
'''
    text = path.read_text(encoding="utf-8")
    if ":cond_jiyue_label_migrated" not in text:
        text = one(text, old, new, "AirPlayPersistence.loadOemLabel default+migration")
        path.write_text(text, encoding="utf-8", newline="\n")
        print("applied: AirPlayPersistence.loadOemLabel default+migration")
    else:
        print("already applied: AirPlayPersistence.loadOemLabel")

    # 2. Host Activity's direct field initialization before prefs override.
    path = CORE / "CarPlayHostActivity.smali"
    old = '''    const-string v2, "Zeekr"

    iput-object v2, p0, Lcom/shilapi/xcertplay/CarPlayHostActivity;->oemLabel:Ljava/lang/String;
'''
    new = '''    const-string v2, "极越"

    iput-object v2, p0, Lcom/shilapi/xcertplay/CarPlayHostActivity;->oemLabel:Ljava/lang/String;
'''
    text = path.read_text(encoding="utf-8")
    if old in text:
        path.write_text(one(text, old, new, "CarPlayHostActivity.oemLabel default"), encoding="utf-8", newline="\n")
        print("applied: CarPlayHostActivity.oemLabel default")
    else:
        print("already applied: CarPlayHostActivity.oemLabel default")

    # 3. Settings/diagnostic text shown by the core Activity.
    path = CORE / "DiPlayActivity.smali"
    replace_file(path, '    const-string v9, "Saved Zeekr media source (next connection): "',
                 '    const-string v9, "Saved JiYue media source (next connection): "', "DiPlayActivity saved media source copy")
    replace_file(path, '    const-string v0, "\\nUI revision: Zeekr Cockpit v8\\n"',
                 '    const-string v0, "\\nUI revision: JiYue Cockpit v8\\n"', "DiPlayActivity UI revision copy")

    # 4. Compile-time public diagnostic constant retained for reflection/readers.
    path = CORE / "settings" / "ZkPlayChrome.smali"
    replace_file(path, '.field public static final REVISION:Ljava/lang/String; = "Zeekr Cockpit v8"',
                 '.field public static final REVISION:Ljava/lang/String; = "JiYue Cockpit v8"', "ZkPlayChrome.REVISION label")


def remove_unused_zeekr_artwork() -> None:
    """The upstream APK bundled an unreferenced Zeekr 001 top-view illustration.

    Static reference audit covered smali, core module and all decoded resources:
    only its own R/public declarations referenced it. Remove the brand-specific
    artwork and those dead declarations. The generic media icon used at runtime
    (ic_zeekr_media_source) is not a Zeekr wordmark and its identifier stays.
    """
    res = PROJECT / "apktool-base" / "res"
    artwork = res / "drawable-nodpi" / "zeekr_001_top.webp"
    public = res / "values" / "public.xml"
    rdraw = PROJECT / "apktool-base" / "smali_classes2" / "com" / "shilapi" / "xcertplay" / "host" / "R$drawable.smali"
    public_line = '    <public type="drawable" name="zeekr_001_top" id="0x7f06009d" />\n'
    r_line = '.field public static zeekr_001_top:I = 0x7f06009d\n\n'
    changed = False
    if artwork.exists():
        artwork.unlink()
        changed = True
    for path, anchor in ((public, public_line), (rdraw, r_line)):
        text = path.read_text(encoding="utf-8")
        if anchor in text:
            path.write_text(one(text, anchor, "", str(path.name) + " dead Zeekr artwork declaration"), encoding="utf-8", newline="\n")
            changed = True
        elif "zeekr_001_top" in text:
            raise SystemExit(f"unexpected residual zeekr_001_top declaration in {path}")
    print("unused Zeekr 001 artwork removed" if changed else "already removed: unused Zeekr 001 artwork")


def main() -> None:
    rebrand_resources()
    remove_unused_zeekr_artwork()
    rebrand_core_smali()
    # Guard: no old brand tokens may remain in any localized strings values.
    leftovers = []
    for path in sorted(RES.glob("values*/strings.xml")):
        text = path.read_text(encoding="utf-8")
        for token in ("极氪", "極氪", "ZEEKR", "Zeekr"):
            if token in text:
                leftovers.append((path.name, token))
    if leftovers:
        raise SystemExit("old brand tokens remain: " + repr(leftovers))
    print("brand rebrand OK")


if __name__ == "__main__":
    main()
