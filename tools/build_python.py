#!/usr/bin/env python3
"""Syntax-check and build the selected desktop Python applications with Nuitka."""

import argparse
import platform
import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
PROJECTS = {
    "ai": (
        ROOT / "kody_psane_pomoci_AI/Python",
        (
            ("tetris", "tetris.py"),
            ("tetris_ai", "tetris(ai).py"),
        ),
    ),
    "manual": (
        ROOT / "kody_psane_rucne/Python",
        (
            ("kalkulacka", "kalkulacka-(pc).py"),
        ),
    ),
}


def platform_label() -> str:
    system = {"linux": "linux", "win32": "windows", "darwin": "macos"}.get(sys.platform)
    if system is None:
        raise RuntimeError(f"Unsupported operating system: {sys.platform}")

    machine = platform.machine().lower()
    architecture = {
        "x86_64": "x86_64",
        "amd64": "x86_64",
        "aarch64": "arm64",
        "arm64": "arm64",
    }.get(machine)
    if architecture is None:
        raise RuntimeError(f"Unsupported CPU architecture: {machine}")
    return f"{system}-{architecture}"


def selected_projects(project: str):
    if project == "all":
        return PROJECTS.items()
    return ((project, PROJECTS[project]),)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", choices=("all", *PROJECTS), default="all")
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--check", action="store_true", help="check Python syntax")
    action.add_argument("--build", action="store_true", help="create native one-file executables")
    action.add_argument("--clean", action="store_true", help="remove generated executables")
    args = parser.parse_args()

    if args.clean:
        for _, (directory, _) in selected_projects(args.project):
            output = directory / "dist"
            for label in ("linux-x86_64", "linux-arm64", "windows-x86_64", "macos-x86_64", "macos-arm64"):
                shutil.rmtree(output / label, ignore_errors=True)
            if output.is_dir() and not any(output.iterdir()):
                output.rmdir()
        return 0

    sources = []
    for _, (directory, applications) in selected_projects(args.project):
        for _, filename in applications:
            source = directory / filename
            if not source.is_file():
                parser.error(f"Python entry point is missing: {source.relative_to(ROOT)}")
            sources.append(source)

    if not args.build:
        for source in sources:
            compile(source.read_bytes(), str(source), "exec")
            print(f"syntax OK: {source.relative_to(ROOT)}")
        return 0

    label = platform_label()
    for _, (directory, applications) in selected_projects(args.project):
        output = directory / "dist" / label
        output.mkdir(parents=True, exist_ok=True)
        for name, filename in applications:
            source = directory / filename
            command = [
                sys.executable,
                "-m",
                "nuitka",
                "--onefile",
                "--enable-plugin=tk-inter",
                "--assume-yes-for-downloads",
                f"--output-dir={output}",
                f"--output-filename={name}",
                str(source),
            ]
            subprocess.run(command, cwd=ROOT, check=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
