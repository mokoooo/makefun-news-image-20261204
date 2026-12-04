"""Carry the finished front page to the place the grader reads from.

The picture itself -- one newspaper page summing up the world news of
Friday 4 December 2026 -- is already finished and committed in this
repository as ``entry.png``. This program draws nothing and changes
nothing: it only checks that the committed picture is a genuine PNG
inside the size limit, then sets its exact bytes down as ``entry.png``
in the grader's output directory, and reads the copy back to prove it
matches the original byte for byte.
"""

import os
import sys
from pathlib import Path

PNG_HEAD = b"\x89PNG\r\n\x1a\n"
SIZE_LIMIT = 1_048_576
PICTURE_NAME = "entry.png"
READABLE_BY_ALL = 0o644


def complain(message):
    """Report a clean, named failure and stop with a non-zero exit."""
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def load_committed_picture(repo_dir):
    """Read and sanity-check the picture shipped in this repository."""
    picture = repo_dir / PICTURE_NAME
    try:
        blob = picture.read_bytes()
    except OSError as exc:
        complain(f"could not read committed picture {picture}: {exc}")
    if not blob.startswith(PNG_HEAD):
        complain("committed picture is not a PNG file (bad signature)")
    if len(blob) > SIZE_LIMIT:
        complain(
            f"committed picture is {len(blob)} bytes, "
            f"over the {SIZE_LIMIT}-byte limit"
        )
    return blob


def prepare_output_dir():
    """Resolve the grader's output directory and make sure it exists."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(chosen)
    try:
        folder.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        complain(f"could not create output directory {folder}: {exc}")
    return folder


def lay_down(blob, folder):
    """Write the picture atomically, then make it world-readable."""
    target = folder / PICTURE_NAME
    staging = folder / (PICTURE_NAME + ".staging")
    try:
        with open(staging, "wb") as handle:
            handle.write(blob)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(staging, target)
    except OSError as exc:
        try:
            staging.unlink(missing_ok=True)
        except OSError:
            pass
        complain(f"could not write output picture {target}: {exc}")
    try:
        os.chmod(target, READABLE_BY_ALL)
    except OSError as exc:
        complain(f"could not set permissions on output picture {target}: {exc}")
    return target


def confirm_copy(blob, target):
    """Read the delivered picture back and compare it with the original."""
    try:
        delivered = target.read_bytes()
    except OSError as exc:
        complain(f"could not read back output picture {target}: {exc}")
    if delivered != blob:
        complain("output picture does not match the committed picture")


def main():
    repo_dir = Path(__file__).resolve().parent
    blob = load_committed_picture(repo_dir)
    folder = prepare_output_dir()
    target = lay_down(blob, folder)
    confirm_copy(blob, target)
    print(f"wrote {target} ({len(blob)} bytes)")


if __name__ == "__main__":
    main()
