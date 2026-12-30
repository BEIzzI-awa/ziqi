"""ZIQI Vibo. Optional project-only installer. Run with Python 3.9+ from the unpacked kit."""

import argparse
import hashlib
import os
from pathlib import Path
import stat
import sys

ID = "voice-intent"
ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "skills" / ID if (ROOT / "skills" / ID).is_dir() else ROOT / ".agents" / "skills" / ID
FILES = ("SKILL.md", "agents/openai.yaml")
MARK = ".voice-intent-install"


def check(condition, message):
    if not condition:
        raise ValueError(message)


def inspect(path, directory=False):
    """Accept only real directories and private, regular files. Never follow a leaf link."""
    try:
        info = path.lstat()
    except FileNotFoundError:
        return False
    check(not stat.S_ISLNK(info.st_mode) and not getattr(info, "st_file_attributes", 0) & 0x400,
          f"Link or reparse point at {path}")
    if directory:
        check(stat.S_ISDIR(info.st_mode), f"Expected a directory at {path}")
    else:
        check(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, f"Expected a single regular file at {path}")
    return True


def contents(path):
    check(inspect(path), f"Missing {path}")
    return path.read_bytes()


def no_conflicts(project, dest):
    home = Path.home()
    roots = {home / ".agents", Path(os.getenv("CODEX_HOME") or home / ".codex")}
    roots.update(parent / ".agents" for parent in project.parents)
    roots.update(parent / ".codex" for parent in (project, *project.parents))
    for root in roots:
        other = root / "skills" / ID
        if other != dest and os.path.lexists(other):
            raise ValueError(f"A skill with the same ID (voice-intent) already exists at {other}. No installation performed.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("install", "verify", "uninstall"))
    parser.add_argument("project", type=Path, help="An existing project directory")
    args = parser.parse_args()
    raw = args.project.expanduser()
    check(inspect(raw, True), "Choose an existing project folder.")
    project = raw.resolve(strict=True)
    home = Path.home().resolve()
    check(project not in (home, Path(project.anchor)), "Choose a project, not your home or a drive root.")
    for private in (home / ".agents", home / ".codex", Path(os.getenv("CODEX_HOME") or home / ".codex")):
        check(not project.is_relative_to(private.resolve()), "Choose a project outside user configuration.")
    base = project / ".agents"
    skills = base / "skills"
    dest = skills / ID
    mark = base / MARK
    for directory in (base, skills, dest, dest / "agents"):
        inspect(directory, True)
    check(dest.resolve() != SOURCE, "The demo already contains the skill. Choose another project.")
    check(inspect(SOURCE, True) and inspect(SOURCE / "agents", True), "Incomplete kit.")
    files = {name: contents(SOURCE / name) for name in FILES}
    receipt = ("voice-intent 1\n" + "".join(
        f"{hashlib.sha256(data).hexdigest()}  {name}\n" for name, data in files.items()
    )).encode("ascii")

    if args.action != "uninstall":
        no_conflicts(project, dest)
    if args.action == "install" and not dest.exists():
        check(not inspect(mark), f"Existing installation record at {mark}")
        for directory in (base, skills):
            if not inspect(directory, True):
                directory.mkdir()
        dest.mkdir()
        (dest / "agents").mkdir()
        for name, data in files.items():
            with (dest / name).open("xb") as out:
                out.write(data)
        with mark.open("xb") as out:
            out.write(receipt)
        print("Installed ZIQI Vibo in this project only. Keep this kit for verification and removal.")
        return

    check(inspect(dest, True), "No project installation found.")
    check(contents(mark) == receipt, "No matching installation record. Leave existing files in place.")
    check({p.name for p in dest.iterdir()} == {"SKILL.md", "agents"} and
          {p.name for p in (dest / "agents").iterdir()} == {"openai.yaml"},
          "Unexpected contents. Review this directory manually.")
    for name, data in files.items():
        check(contents(dest / name) == data, f"Different or modified file: {name}. No changes made.")
    if args.action == "uninstall":
        for name in FILES:
            (dest / name).unlink()
        (dest / "agents").rmdir()
        dest.rmdir()
        mark.unlink()
        print("Removed this project installation of ZIQI Vibo. Shared folders and project rules were left in place.")
    else:
        print("This version of ZIQI Vibo is already installed and matches both files.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        sys.exit(f"ZIQI Vibo — {exc}")
