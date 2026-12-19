"""Reconstruct the accepted scripts in a new private directory. Never install them."""
import argparse
import hashlib
import json
import os
from pathlib import Path
from string import Template
import subprocess
import sys

HERE = Path(__file__).resolve().parent
BASE = "v0.1.0"
SETTINGS_SHA = "824b859f97423cd195271d0d0842b391a352bf02cdee3dd64796d12486326710"
BUNDLE_SHA = "e8c9c3f042564d376852b73430061a1e47955f2cfcf58ed407363df7df17cf36"


def render(settings, version):
    """Inputs are trusted literals. The CLI authenticates settings before substitution."""
    values = dict(settings, BASE=version)

    def fill(name):
        source = (HERE / (name + ".in")).read_text(encoding="utf-8")
        return Template(source).substitute(values).encode()

    app = fill("tab-recall")
    tests = fill("test_offline.py")
    values.update(BASE_SHA=hashlib.sha256(app).hexdigest(),
                  TEST_SHA=hashlib.sha256(tests).hexdigest())
    return {version + "/tab-recall": app, "test_offline.py": tests,
            "release.py": fill("release.py"), "test_release.py": fill("test_release.py")}


def reconstruct(config):
    # Only permit the original local file, in a private directory outside Git.
    parent = config.parent.resolve(strict=True)
    if any((p / ".git").exists() for p in (parent, *parent.parents)):
        raise ValueError("設定與輸出必須位於 Git 工作樹之外")
    if config.is_symlink() or not config.is_file() or any(
            p.stat().st_uid != os.getuid() or p.stat().st_mode & 0o077 for p in (parent, config)):
        raise ValueError("請使用本人專用的目錄與一般設定檔")
    raw = config.read_bytes()
    if hashlib.sha256(raw).hexdigest() != SETTINGS_SHA:
        raise ValueError("非原始私人設定")
    settings = json.loads(raw)
    host = subprocess.check_output(["/usr/sbin/scutil", "--get", "LocalHostName"], timeout=5)
    if host.strip() != settings["HOST"].encode():
        raise ValueError("裝置不符")
    files = render(settings, BASE)
    manifest = b"".join(hashlib.sha256(blob).digest() for blob in files.values())
    if hashlib.sha256(manifest).hexdigest() != BUNDLE_SHA:
        raise ValueError("程式或測試與原始交付內容不符")
    out = parent / ("rebuild-" + BASE)
    out.mkdir(mode=0o700)
    (out / BASE).mkdir(mode=0o700)
    for name, blob in files.items():
        path = out / name
        with path.open("xb") as stream:
            stream.write(blob)
        path.chmod(0o700 if path.name in ("tab-recall", "release.py") else 0o600)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("settings", type=Path)
    args = parser.parse_args()
    os.umask(0o077)
    try:
        reconstruct(args.settings)
    except (OSError, ValueError, KeyError, subprocess.SubprocessError):
        sys.exit("無法重建，請核對裝置、設定、權限、範本及輸出目錄。")
    print("四個檔案與原始交付一致，未切版。")
