#!/usr/bin/env -S uv run --quiet
"""Generate the Rust project and local Clippy-on-save settings for standalone files.

Run `uv run tools/rust_project.py` after adding or removing a Rust solution.
Commit the generated JSON along with this script. The machine-specific Rust
toolchain link lives under the already ignored compiled/ directory. Editor check
settings are generated in the ignored .vscode/settings.json file for rust-analyzer
from this repository's pinned Rust 1.92 toolchain.
"""

import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def project(root: pathlib.Path) -> dict[str, object]:
    paths = sorted((root / "solutions").glob("*/day_*_part_*.rs"))
    paths += sorted((root / "templates").glob("*.rs"))
    crates = [
        {
            "display_name": "_".join(path.relative_to(root).with_suffix("").parts),
            "root_module": path.relative_to(root).as_posix(),
            "edition": "2024",
            "deps": [],
        }
        for path in paths
        if path.is_file()
    ]
    if not crates:
        raise ValueError("No standalone Rust files found.")
    return {
        "sysroot": "compiled/rust-sysroot",
        "sysroot_src": "compiled/rust-sysroot/lib/rustlib/src/rust/library",
        "crates": crates,
    }


def link_toolchain(root: pathlib.Path) -> None:
    result = subprocess.run(
        ["rustc", "--print", "sysroot"], cwd=root, capture_output=True, text=True, check=True
    )
    sysroot = pathlib.Path(result.stdout.strip())
    if not (sysroot / "lib/rustlib/src/rust/library/std/src/lib.rs").is_file():
        raise ValueError("Rust sources are missing. Run `rustup component add rust-src` first.")
    link = root / "compiled" / "rust-sysroot"
    link.parent.mkdir(exist_ok=True)
    if link.is_symlink():
        if link.resolve() == sysroot.resolve():
            return
        link.unlink()
    elif link.exists():
        raise ValueError("compiled/rust-sysroot exists and is not a symlink; leaving it untouched.")
    link.symlink_to(sysroot, target_is_directory=True)


def configure_editor(root: pathlib.Path) -> None:
    destination = root / ".vscode" / "settings.json"
    settings = json.loads(destination.read_text(encoding="utf-8")) if destination.exists() else {}
    if not isinstance(settings, dict):
        raise ValueError("Expected a JSON object in .vscode/settings.json; leaving it untouched.")
    settings.update(
        {
            "rust-analyzer.checkOnSave": True,
            "rust-analyzer.check.invocationStrategy": "once",
            "rust-analyzer.check.overrideCommand": [
                "clippy-driver",
                "--edition=2024",
                "-D",
                "warnings",
                "--emit=metadata",
                "--error-format=json",
                "--out-dir",
                "compiled",
                "$saved_file",
            ],
        }
    )
    content = json.dumps(settings, indent=2) + "\n"
    destination.parent.mkdir(exist_ok=True)
    if not destination.exists() or destination.read_text(encoding="utf-8") != content:
        destination.write_text(content, encoding="utf-8")


def main() -> int:
    try:
        data = project(ROOT)
        link_toolchain(ROOT)
        configure_editor(ROOT)
        destination = ROOT / "rust-project.json"
        content = json.dumps(data, indent=2) + "\n"
        if not destination.exists() or destination.read_text(encoding="utf-8") != content:
            destination.write_text(content, encoding="utf-8")
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(f"Could not generate the Rust project: {error}", file=sys.stderr)
        return 1
    print("Updated rust-project.json and local Clippy settings. Restart the rust-analyzer server.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
