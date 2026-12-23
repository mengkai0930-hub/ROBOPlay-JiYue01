"""Build and sign ROBOPlay's JiYue 01 adaptation from the published toolchain inputs.

This is the reproducible local build entry point. It never downloads anything,
never prints signing passwords, and fails on any missing input or duplicate DEX.

Example (from the workspace root):
  <bundled-python> roboplay-jiyue/tooling/build_release.py \
      --sdk-jar zkplay-jiyue/simo-package-1.0.0/simo-companion-sdk-1.0.0.jar
"""
from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import zipfile

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
WORKSPACE = PROJECT.parent

DEFAULT_SDK = WORKSPACE / "zkplay-jiyue" / "simo-package-1.0.0" / "simo-companion-sdk-1.0.0.jar"
SDK_SHA256 = "dd65f3d7b2f30f5d8be7040a2016c39d219380f8bd2270abf81db8d65a62c5a9"
ORIGINAL_SHA256 = "9ae9f79e86cab9da87c4ef4f1d4181856f498d2a370c93015fe0014b2fbd0db4"

DEFAULT_TOOLS = {
    "sdk": Path(r"D:\android\sdk"),
    "jdk": Path(r"D:\android\jdk-17\jdk-17.0.21.1+2"),
    "apktool": WORKSPACE / "小肥鱼逆向" / "tools" / "apktool.jar",
}


def run(cmd: list[str], *, env=None, cwd: Path | None = None) -> None:
    print("+", " ".join(str(c) for c in cmd), flush=True)
    result = subprocess.run([str(c) for c in cmd], env=env, cwd=cwd, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if result.stdout:
        print(result.stdout, end="" if result.stdout.endswith("\n") else "\n")
    if result.returncode != 0:
        raise SystemExit(f"command failed with exit {result.returncode}: {cmd[0]}")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sdk-jar", type=Path, default=DEFAULT_SDK)
    ap.add_argument("--android-sdk", type=Path, default=DEFAULT_TOOLS["sdk"])
    ap.add_argument("--jdk", type=Path, default=DEFAULT_TOOLS["jdk"])
    ap.add_argument("--apktool-jar", type=Path, default=DEFAULT_TOOLS["apktool"])
    ap.add_argument("--build-tools", default="36.0.0")
    ap.add_argument("--platform", default="android-37.0")
    ap.add_argument("--original-apk", type=Path, required=True)
    ap.add_argument("--version", required=True, help="e.g. 0.4.6-roboplay01.3")
    ap.add_argument("--build-dir", type=Path, default=None)
    ap.add_argument("--out-dir", type=Path, default=PROJECT / "dist")
    args = ap.parse_args()

    sdk_jar = args.sdk_jar.resolve()
    if sha256(sdk_jar) != SDK_SHA256:
        raise SystemExit("supplied SDK jar SHA-256 does not match its official SHA256SUMS entry")
    if sha256(args.original_apk.resolve()) != ORIGINAL_SHA256:
        raise SystemExit("original ZkPlay 0.4.6.apk hash mismatch")
    jar = args.jdk / "bin" / "java.exe"
    javac = args.jdk / "bin" / "javac.exe"
    jar_tool = args.jdk / "bin" / "jar.exe"
    build_tools = args.android_sdk / "build-tools" / args.build_tools
    android_jar = args.android_sdk / "platforms" / args.platform / "android.jar"
    d8 = build_tools / "d8.bat"
    zipalign = build_tools / "zipalign.exe"
    apksigner = build_tools / "apksigner.bat"
    for tool in (jar, javac, jar_tool, android_jar, d8, zipalign, apksigner, args.apktool_jar.resolve()):
        if not tool.is_file():
            raise SystemExit(f"missing tool: {tool}")

    build = (args.build_dir or (PROJECT / "build" / ("v" + args.version))).resolve()
    if build.exists():
        shutil.rmtree(build)
    classes = build / "classes"
    dex_dir = build / "dex"
    classes.mkdir(parents=True)
    dex_dir.mkdir()
    env = dict(os.environ)
    env["JAVA_HOME"] = str(args.jdk)

    # 1. Compile only the application adapter against android.jar + the single official SDK jar.
    sources = sorted(str(p) for p in (PROJECT / "adaptation" / "src").rglob("*.java"))
    run([javac, "-encoding", "UTF-8", "-source", "8", "-target", "8", "-Xlint:-options",
         "-cp", f"{android_jar};{sdk_jar}", "-d", classes, *sources], env=env)
    adapter_jar = build / "roboplay-adapter.jar"
    run([jar_tool, "cf", adapter_jar, "-C", classes, "."], env=env)

    # 2. D8 combines our adapter classes and the official jar into one new classesN.dex.
    run([d8, "--release", "--min-api", "24", "--lib", android_jar, "--output", dex_dir,
         adapter_jar, sdk_jar], env=env)
    dex_files = list(dex_dir.glob("classes*.dex"))
    if [p.name for p in dex_files] != ["classes.dex"]:
        raise SystemExit(f"unexpected D8 outputs: {[p.name for p in dex_files]}")
    new_dex = dex_files[0]

    # 3. apktool rebuilds resources + manifest from the reviewed decoded tree.
    base_apk = build / "base-rebuilt.apk"
    run([jar, "-jar", args.apktool_jar.resolve(), "b", PROJECT / "apktool-base", "-o", base_apk,
         "-p", PROJECT / "apktool-framework"], env=env, cwd=WORKSPACE)

    # 4. Add the new DEX under the next free name; fail on collision.
    with zipfile.ZipFile(base_apk) as z:
        names = set(z.namelist())
    existing_dex = sorted(n for n in names if n.startswith("classes") and n.endswith(".dex"))
    if "classes3.dex" in names or existing_dex != ["classes.dex", "classes2.dex"]:
        raise SystemExit(f"unexpected existing DEX names: {existing_dex}")
    with zipfile.ZipFile(base_apk, "a", compression=zipfile.ZIP_DEFLATED) as z:
        z.writestr("classes3.dex", new_dex.read_bytes())
    with zipfile.ZipFile(base_apk) as z:
        if z.testzip() is not None:
            raise SystemExit("bad zip after adding classes3.dex")
        if z.read("classes3.dex") != new_dex.read_bytes():
            raise SystemExit("classes3.dex content mismatch inside APK")

    # 5. Align then sign with the project's independent stable key (v2 + v3).
    aligned = build / "aligned-unsigned.apk"
    run([zipalign, "-p", "-f", "4", base_apk, aligned], env=env)
    signing = PROJECT / "signing"
    props = {}
    for raw in (signing / "signing.properties").read_text(encoding="utf-8").splitlines():
        if raw.strip() and not raw.lstrip().startswith("#") and "=" in raw:
            k, v = raw.split("=", 1)
            props[k.strip()] = v.strip()
    ks = Path(props["storeFile"])
    if not ks.is_absolute():
        ks = (signing / ks).resolve()
    if not ks.is_file():
        raise SystemExit("signing keystore missing")
    sign_env = dict(env)
    sign_env["ROBO_KS_PW"] = props["storePassword"]
    sign_env["ROBO_KEY_PW"] = props["keyPassword"]
    args.out_dir.mkdir(parents=True, exist_ok=True)
    out_name = f"ROBOPlay-JiYue01-{args.version}.apk"
    out_apk = args.out_dir / out_name
    run([apksigner, "sign", "--ks", ks, "--ks-type", "PKCS12", "--ks-key-alias", props["keyAlias"],
         "--ks-pass", "env:ROBO_KS_PW", "--key-pass", "env:ROBO_KEY_PW", "--min-sdk-version", "24",
         "--v1-signing-enabled", "false", "--v2-signing-enabled", "true", "--v3-signing-enabled", "true",
         "--v4-signing-enabled", "false", "--out", out_apk, aligned], env=sign_env)

    # Keep build provenance next to the artifact without copying private material.
    manifest = {
        "version": args.version, "sdkJar": sdk_jar.name, "sdkJarSha256": SDK_SHA256,
        "originalApkSha256": ORIGINAL_SHA256, "classes3DexBytes": new_dex.stat().st_size,
        "classes3DexSha256": sha256(new_dex), "apk": out_name, "apkBytes": out_apk.stat().st_size,
        "apkSha256": sha256(out_apk),
    }
    import json
    (build / "build-info.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(manifest, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
