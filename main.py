"""Copy the committed picture to /output/entry.png (stdlib only)."""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "penguin.png")
DST = "/output/entry.png"


def main():
    with open(SRC, "rb") as fh:
        magic = fh.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("penguin.png is not a PNG")
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"wrote {DST} ({os.path.getsize(DST)} bytes)")


if __name__ == "__main__":
    main()
