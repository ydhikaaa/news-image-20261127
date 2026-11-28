#!/usr/bin/env python3
"""NI27 runner: copies the bundled entry.png into the output directory.

Stdlib only. Runs twice with byte-identical output. Never touches the
output directory itself (no chmod, no walking); only the copied file
gets mode 0644 so the collector can read it.
"""
import os
import shutil
import sys


def find_source():
    here = os.path.dirname(os.path.abspath(__file__))
    for cand in (os.path.join(here, "entry.png"),
                 os.path.join(os.getcwd(), "entry.png"),
                 os.path.join("/bot", "entry.png")):
        if os.path.isfile(cand):
            return cand
    return None


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    src = find_source()
    if src is None:
        print("entry.png not found", file=sys.stderr)
        return 1
    dest = os.path.join(out_dir, "entry.png")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    shutil.copyfile(src, dest)
    try:
        os.chmod(dest, 0o644)
    except OSError:
        pass
    if os.path.getsize(dest) != os.path.getsize(src):
        print("size mismatch after copy", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
