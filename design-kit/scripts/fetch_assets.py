#!/usr/bin/env python3
"""Download the official assets listed in assets/manifest.json into assets/_originals/.

Usage (from the project root):
    python3 scripts/fetch_assets.py              # assets marked ship_in_deck only
    python3 scripts/fetch_assets.py --all        # every asset, including spares and references
    python3 scripts/fetch_assets.py --id za-map  # one asset

Standard library only. Re-runs skip files that already exist. After each download the
script reads the real pixel size (PNG/JPEG headers) and reports any mismatch with the manifest.
"""
import argparse, json, pathlib, struct, sys, time, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "assets" / "manifest.json"
UA = "Mozilla/5.0 (presentation asset fetch; personal/educational use)"


def image_size(data: bytes):
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        w, h = struct.unpack(">II", data[16:24])
        return w, h
    if data[:2] == b"\xff\xd8":
        i = 2
        while i < len(data):
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                h, w = struct.unpack(">HH", data[i + 5:i + 9])
                return w, h
            seg = struct.unpack(">H", data[i + 2:i + 4])[0]
            i += 2 + seg
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--id")
    args = ap.parse_args()

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    assets = manifest["assets"]
    if args.id:
        assets = [a for a in assets if a["id"] == args.id]
    elif not args.all:
        assets = [a for a in assets if a["ship_in_deck"]]

    ok = skipped = failed = 0
    for a in assets:
        dest = ROOT / a["path"]
        if dest.exists():
            skipped += 1
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        try:
            req = urllib.request.Request(a["url"], headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                data = r.read()
            dest.write_bytes(data)
            size = image_size(data)
            note = ""
            if size and (size[0], size[1]) != (a["width"], a["height"]):
                note = f"  ! size {size[0]}x{size[1]} differs from manifest {a['width']}x{a['height']}"
            print(f"ok   {a['id']:<32} {len(data)/1024:>7.0f} KB{note}")
            ok += 1
            time.sleep(0.3)  # be polite to the origin
        except Exception as e:  # noqa: BLE001
            print(f"FAIL {a['id']:<32} {e}  ->  open {a['source_page']}", file=sys.stderr)
            failed += 1

    print(f"\n{ok} downloaded, {skipped} already present, {failed} failed.")
    if failed:
        print("For failures: open the source page in a browser and save the image manually to the 'path' in manifest.json.")


if __name__ == "__main__":
    main()
