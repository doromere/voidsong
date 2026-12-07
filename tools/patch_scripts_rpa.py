#!/usr/bin/env python3
"""Rebuild game/scripts.rpa from an original scripts.rpa and modified .rpy files in src/.

Usage:
    python tools/patch_scripts_rpa.py <path-to-Voidsong-0.1-pc>
"""
import os
import pickle
import shutil
import subprocess
import sys
import tempfile
import zlib


def extract_rpa(rpa_path, out_dir):
    with open(rpa_path, "rb") as f:
        hdr = f.readline().decode("ascii")
        off = int(hdr.split()[1], 16)
        key = int(hdr.split()[2], 16)
        f.seek(off)
        idx = pickle.loads(zlib.decompress(f.read()))
        for name, entries in idx.items():
            if not name.endswith(".rpy"):
                continue
            dst = os.path.join(out_dir, name)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with open(dst, "wb") as out:
                for offset, dlen, start in entries:
                    f.seek(offset ^ key)
                    data = f.read(dlen ^ key)
                    if start:
                        data = start + data
                    out.write(data)


def pack_rpa(game_dir, out_rpa):
    files_to_pack = []
    for root, _, files in os.walk(game_dir):
        rel_root = os.path.relpath(root, game_dir).replace("\\", "/")
        if rel_root == "tl" or rel_root.startswith("tl/") or rel_root == "cache" or rel_root.startswith("cache/"):
            continue
        for fn in sorted(files):
            if fn.endswith((".rpy", ".rpyc")):
                full = os.path.join(root, fn)
                rel = os.path.relpath(full, game_dir).replace("\\", "/")
                files_to_pack.append((rel, full))

    key = 0x42424242
    index = {}
    header_len = 34
    with open(out_rpa, "wb") as f:
        f.write(b" " * header_len)
        for rel, full in files_to_pack:
            with open(full, "rb") as src:
                data = src.read()
            offset = f.tell()
            f.write(data)
            index[rel] = [(offset ^ key, len(data) ^ key, b"")]
        index_offset = f.tell()
        f.write(zlib.compress(pickle.dumps(index, protocol=2)))
        f.seek(0)
        f.write(f"RPA-3.0 {index_offset:016x} {key:08x}\n".encode("ascii"))


def main():
    if len(sys.argv) != 2:
        print("Usage: python tools/patch_scripts_rpa.py <path-to-Voidsong-0.1-pc>")
        sys.exit(1)

    game_root = os.path.abspath(sys.argv[1])
    game_dir = os.path.join(game_root, "game")
    orig_rpa = os.path.join(game_dir, "scripts.rpa")
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    src_dir = os.path.join(repo_root, "src")

    if not os.path.isfile(orig_rpa):
        raise FileNotFoundError(f"Not found: {orig_rpa}")

    py_exe = os.path.join(game_root, "lib", "py3-windows-x86_64", "python.exe")
    voidsong_py = os.path.join(game_root, "Voidsong.py")

    # Backup original scripts.rpa outside game_dir temporarily
    with tempfile.TemporaryDirectory() as tmp:
        backup_rpa = os.path.join(tmp, "scripts.rpa.orig")
        shutil.copy2(orig_rpa, backup_rpa)
        os.remove(orig_rpa)
        extract_rpa(backup_rpa, game_dir)
        for root, _, files in os.walk(src_dir):
            for fn in files:
                if fn.endswith(".rpy"):
                    rel = os.path.relpath(os.path.join(root, fn), src_dir)
                    dst = os.path.join(game_dir, rel)
                    os.makedirs(os.path.dirname(dst), exist_ok=True)
                    shutil.copy2(os.path.join(root, fn), dst)

        subprocess.check_call([py_exe, voidsong_py, game_root, "compile"])
        pack_rpa(game_dir, orig_rpa)

        # Clean loose .rpy/.rpyc outside tl/
        for root, _, files in os.walk(game_dir):
            rel_root = os.path.relpath(root, game_dir).replace("\\", "/")
            if rel_root == "tl" or rel_root.startswith("tl/"):
                continue
            for fn in files:
                if fn.endswith((".rpy", ".rpyc")):
                    os.remove(os.path.join(root, fn))

    print("Rebuilt", orig_rpa)


if __name__ == "__main__":
    main()
