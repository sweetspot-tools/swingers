#!/usr/bin/env python3
"""Zips files and folders as the top-level entries of a release asset.

Usage: pack_zip.py <out.zip> <path>...
Each path is added under its own base name (a folder with everything in it), keeping the executable bits.
"""
import os
import sys
import zipfile


def add(archive, path, arcname):
    if os.path.isdir(path):
        for name in sorted(os.listdir(path)):
            add(archive, os.path.join(path, name), f"{arcname}/{name}")
        return
    info = zipfile.ZipInfo.from_file(path, arcname)
    info.compress_type = zipfile.ZIP_DEFLATED
    with open(path, "rb") as f:
        archive.writestr(info, f.read())


def main(argv):
    if len(argv) < 3:
        sys.exit(__doc__)
    out, paths = argv[1], argv[2:]
    for path in paths:
        if not os.path.exists(path):
            sys.exit(f"pack_zip: {path} does not exist")
    with zipfile.ZipFile(out, "w") as archive:
        for path in paths:
            add(archive, path, os.path.basename(path.rstrip("/\\")))
    print(out)


if __name__ == "__main__":
    main(sys.argv)
