"""One Image: The Fridge at 3 A.M. — interrogation of the cake.

Stdlib-only entrypoint: copies the shipped entry.png artwork to the
grader output path /output/entry.png (falling back to ./output/entry.png
when /output is not writable, e.g. local runs).
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as fh:
        header = fh.read(8)
    assert header == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    size = os.path.getsize(src)
    assert 0 < size <= 1024 * 1024, "entry.png exceeds 1 MiB gate"
    assert os.path.basename(src) == "entry.png"

    candidates = ["/output/entry.png", os.path.join(os.getcwd(), "output", "entry.png")]
    last_err = None
    for dst in candidates:
        try:
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copyfile(src, dst)
            print(f"wrote {dst} ({size} bytes)")
            return 0
        except OSError as err:  # /output may be read-only outside the grader
            last_err = err
    print(f"failed to write entry.png: {last_err}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
