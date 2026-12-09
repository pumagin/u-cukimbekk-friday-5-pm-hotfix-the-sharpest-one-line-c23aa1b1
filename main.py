"""Write one sharp Friday 5 PM hotfix commit line to /output/entry.txt.

The line names what broke (checkout double-charging) and the fix (revert
the Friday 5pm deploy) in as few hard words as possible, the way a tired
engineer would actually write it in the log at 5 PM on a Friday.
"""

import os
from pathlib import Path

ENTRY = "hotfix: revert Friday 5pm deploy; checkout double-charged cards"


def resolve_output_dir() -> Path:
    """Resolve the output directory from MAKEFUN_OUTPUT_DIR.

    Unset -> ./out relative to this file's directory (repo root).
    Absolute -> use as-is. Relative -> resolve from the repo root.
    """
    repo_root = Path(__file__).resolve().parent
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return repo_root / "out"
    candidate = Path(raw)
    if candidate.is_absolute():
        return candidate
    return (repo_root / candidate).resolve()


def main() -> None:
    # Mirror the gate locally: one line, 1-100 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 100 and ENTRY.strip() and "\n" not in ENTRY
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write exactly the line, no trailing newline, so the file holds
    # one commit subject and nothing else.
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
