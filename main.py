#!/usr/bin/env python3
"""Entrypoint for news-image-20261203: verifies entry.png and copies it to output."""

import hashlib
import os
import shutil
import sys
from pathlib import Path

EXPECTED_SHA256 = "941535cfc343ce72ce6995531fc3f333f27e7205aadddc0b28b94313b2a9e21b"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    src = Path(__file__).resolve().parent / "entry.png"
    if not src.is_file():
        print(f"ERROR: missing {src}", file=sys.stderr)
        return 1

    actual = sha256_file(src)
    if actual != EXPECTED_SHA256:
        print(
            f"ERROR: sha256 mismatch for {src}: expected {EXPECTED_SHA256}, got {actual}",
            file=sys.stderr,
        )
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    shutil.copy2(src, dst)
    print(f"OK: copied {src} -> {dst} (sha256={actual})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
