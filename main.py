#!/usr/bin/env python3
"""Copy the finished news poster into the output folder.

This is the program the make.fun bounty actually runs. The poster itself
is already drawn and stored in this repository as entry.png; this script
just places a copy of it where the harness expects it, then double-checks
the copy is complete and really a PNG. It needs nothing but the standard
library and never touches the network, so repeated runs always produce
the same file.
"""
import os
import shutil

SCRIPT_FOLDER = os.path.dirname(os.path.abspath(__file__))


def main():
    source_file = os.path.join(SCRIPT_FOLDER, "entry.png")
    target_folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_folder, exist_ok=True)
    target_file = os.path.join(target_folder, "entry.png")
    shutil.copyfile(source_file, target_file)
    os.chmod(target_file, 0o644)
    # Confirm the copy came out whole: same byte count as the original,
    # and the first eight bytes must be the PNG magic number, so a
    # truncated or corrupted copy fails loudly instead of slipping through.
    if os.path.getsize(target_file) != os.path.getsize(source_file):
        raise SystemExit("entry.png copy size mismatch")
    with open(target_file, "rb") as handle:
        if handle.read(8) != b"\x89PNG\r\n\x1a\n":
            raise SystemExit("entry.png is not a PNG file")


if __name__ == "__main__":
    main()
