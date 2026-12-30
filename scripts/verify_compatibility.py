#!/usr/bin/env python3
import json
import re
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "compatibility.json"


def cargo_package(path: Path) -> tuple[str, str]:
    text = (path / "Cargo.toml").read_text(encoding="utf-8")
    package = re.search(r"(?m)^\[package\]\s*$", text)
    name = re.search(r'(?m)^name\s*=\s*"([^"]+)"\s*$', text)
    version = re.search(r'(?m)^version\s*=\s*"([^"]+)"\s*$', text)
    if not package or not name or not version:
        raise SystemExit(f"{path}/Cargo.toml has no package name/version")
    return name.group(1), version.group(1)


def addon_format_version(path: Path) -> str:
    text = (path / "src/lib.rs").read_text(encoding="utf-8")
    version = re.search(
        r'(?m)^pub const FORMAT_VERSION: &str = "([^"]+)";\s*$',
        text,
    )
    if not version:
        raise SystemExit(f"{path}/src/lib.rs has no FORMAT_VERSION")
    return version.group(1)


def git_head(path: Path) -> str:
    return subprocess.run(
        ["git", "-C", str(path), "rev-parse", "HEAD"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()


config = json.loads(CONFIG.read_text(encoding="utf-8"))
if config.get("schema") != 1:
    raise SystemExit("compatibility.json has an unsupported schema version")

for key in ("addon", "item"):
    declaration = config["manifests"][key]
    path = ROOT / key
    package, version = cargo_package(path)
    expected_package = declaration["package"]
    expected_version = declaration["package_version"]
    if package != expected_package:
        raise SystemExit(
            f"{key}: expected package {expected_package}, found {package}"
        )
    if version != expected_version:
        raise SystemExit(
            f"{key}: compatibility.json expects {expected_version}, "
            f"but Cargo.toml declares {version}"
        )
    if key == "addon":
        expected_format = declaration["format_version"]
        actual_format = addon_format_version(path)
        if actual_format != expected_format:
            raise SystemExit(
                f"{key}: compatibility.json expects format {expected_format}, "
                f"but the crate declares {actual_format}"
            )
    subprocess.run(
        ["git", "-C", str(path), "diff", "--exit-code", "--quiet"],
        check=True,
    )
    subprocess.run(
        ["git", "-C", str(path), "diff", "--cached", "--exit-code", "--quiet"],
        check=True,
    )
    print(f"{key}: {package} {version} ({git_head(path)})")
