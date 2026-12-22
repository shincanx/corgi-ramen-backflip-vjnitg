"""Backflip Slurp: Noodle Scarf Over Earth.

Writes one original 1024x1024 PNG picture of a cheerful corgi astronaut
slurping instant ramen in zero gravity beside a window overlooking Earth.
The artwork ships beside this file as corgi-ramen.png and is copied,
byte for byte, to entry.png in the output directory.
"""

import os
import shutil


PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024  # the gate accepts at most 1 MiB


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "corgi-ramen.png")
    with open(source, "rb") as handle:
        header = handle.read(len(PNG_MAGIC))
    if header != PNG_MAGIC:
        raise SystemExit(f"{source} is not a PNG picture")
    size = os.path.getsize(source)
    if size > MAX_BYTES:
        raise SystemExit(f"{source} is {size} bytes, over the 1 MiB gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({os.path.getsize(destination)} bytes)")


if __name__ == "__main__":
    main()
