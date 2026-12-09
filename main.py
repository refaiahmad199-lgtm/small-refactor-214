"""Deadpan commit message for a refactor that escaped its cage."""

import os

NOTE = (
    "chore: tiny cleanup, no behavior change "
    "(+18,442 −17,991, 214 files; reviewers, kindly skip the lockfile)"
)


def emit() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(NOTE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    emit()
