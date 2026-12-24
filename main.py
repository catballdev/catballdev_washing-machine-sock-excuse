"""Publish the make.fun competition entry from line.txt to entry.txt deterministically."""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR when set, falling back to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Write the sibling line.txt verbatim into entry.txt with 0644 permissions."""
    # Resolve line.txt relative to this script so cwd differences cannot break reads.
    entry_source = Path(__file__).resolve().parent / "line.txt"

    # Ensure the target directory exists before writing the artifact.
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_target = output_dir / "entry.txt"
    entry_target.write_bytes(entry_source.read_bytes())

    # Grant world-read permission (0644) so external evaluators can read entry.txt.
    os.chmod(entry_target, 0o644)


if __name__ == "__main__":
    main()
