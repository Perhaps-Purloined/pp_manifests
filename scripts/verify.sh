#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$root"

python3 scripts/verify_compatibility.py

cargo test --manifest-path addon/Cargo.toml --locked
cargo test --manifest-path item/Cargo.toml --locked
cargo test --manifest-path ase/Cargo.toml --locked
