#!/usr/bin/env python3
"""One-Line Tech Roast entry: write the roast line to $MAKEFUN_OUTPUT_DIR/entry.txt.

Reads entry.txt next to this script, copies it to the output directory
(default /output), and verifies the copy by size. Stdlib only.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.txt")


def sha256_of(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")

    shutil.copyfile(SRC, dst)

    src_size = os.path.getsize(SRC)
    dst_size = os.path.getsize(dst)
    if src_size != dst_size:
        print(
            f"ERROR: size mismatch after copy: source {src_size} bytes, "
            f"destination {dst_size} bytes",
            file=sys.stderr,
        )
        return 1

    src_hash = sha256_of(SRC)
    dst_hash = sha256_of(dst)
    if src_hash != dst_hash:
        print(
            f"ERROR: sha256 mismatch after copy: source {src_hash}, "
            f"destination {dst_hash}",
            file=sys.stderr,
        )
        return 1

    print(f"Wrote {dst} ({dst_size} bytes, sha256 {dst_hash})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
