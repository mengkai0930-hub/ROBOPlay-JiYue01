"""Read-only DEX definition audit for a built ROBOPlay APK.

Parses DEX string/type/class_def tables directly (no external packages) and
prints which classes are defined in each classesN.dex. Also fails if the
official SDK namespace overlaps the original DEXes or if 1.2.1-only classes
appear in a build that is supposed to pin SDK 1.0.0.
"""
from __future__ import annotations
import argparse, hashlib, re, struct, sys, zipfile

def defined_classes(data: bytes) -> list[str]:
    if data[:4] != b"dex\n":
        raise SystemExit("not a DEX file")
    string_ids_size, string_ids_off = struct.unpack_from("<II", data, 56)
    type_ids_size, type_ids_off = struct.unpack_from("<II", data, 64)
    class_defs_size, class_defs_off = struct.unpack_from("<II", data, 96)
    offsets = [struct.unpack_from("<I", data, string_ids_off + 4 * i)[0] for i in range(string_ids_size)]
    def text_at(off: int) -> str:
        p = off
        while data[p] & 0x80:
            p += 1
        p += 1
        return data[p:data.index(0, p)].decode("utf-8", "replace")
    types = [text_at(offsets[struct.unpack_from("<I", data, type_ids_off + 4 * i)[0]]) for i in range(type_ids_size)]
    return [types[struct.unpack_from("<I", data, class_defs_off + 32 * i)[0]] for i in range(class_defs_size)]

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("apk")
    ap.add_argument("--expect-sdk", default="1.0.0")
    args = ap.parse_args()
    with zipfile.ZipFile(args.apk) as z:
        dex_names = sorted(n for n in z.namelist() if re.fullmatch(r"classes\d*\.dex", n))
        sets = {}
        for name in dex_names:
            raw = z.read(name)
            classes = defined_classes(raw)
            sets[name] = set(classes)
            print(f"{name}: bytes={len(raw)} sha256={hashlib.sha256(raw).hexdigest()} defined={len(classes)}")
            if name == "classes3.dex":
                adapter = sorted(c for c in classes if c.startswith("Lcom/roboplay/jiyue/"))
                simo = sorted(c for c in classes if c.startswith("Lkmp/buquee/simo/"))
                print(f"  adapter_or_synthetic={len(adapter)}")
                for c in adapter:
                    print("    " + c)
                print(f"  simo_related_including_d8_synthetics={len(simo)}")
                print("  sdk_key_classes_present=" + ",".join(c for c in ("AdapterClient", "CompanionConnection", "Wire$CompanionProtocol", "PolicyCache") if "Lkmp/buquee/simo/companion/sdk/" + c + ";" in simo))
                if args.expect_sdk == "1.0.0":
                    newer = [c for c in simo if c.startswith("Lkmp/buquee/simo/companion/sdk/FullscreenController") or c.startswith("Lkmp/buquee/simo/companion/sdk/TimedTextTrack")]
                    if newer:
                        raise SystemExit("1.2.1-only SDK classes found: " + repr(newer))
                    print("  sdk_1_2_1_only_classes=absent")
        for a in dex_names:
            for b in dex_names:
                if a < b:
                    overlap = sets[a] & sets[b]
                    print(f"defined_overlap {a} & {b} = {len(overlap)}")
                    if overlap:
                        raise SystemExit("duplicate defined classes across DEX files")
        for name in dex_names:
            if name != "classes3.dex":
                bad = [c for c in sets[name] if c.startswith("Lkmp/buquee/simo/companion/")]
                if bad:
                    raise SystemExit(f"original DEX {name} unexpectedly defines companion classes")
        if "classes3.dex" not in sets:
            raise SystemExit("classes3.dex missing")

if __name__ == "__main__":
    main()
