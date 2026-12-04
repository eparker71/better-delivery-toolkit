#!/usr/bin/env python3
"""Make the small board pictures that "Show previews" on the home page uses, in thumbs/.

Needs Google Chrome or Chromium. build_pdfs.py runs this too, so changing a board needs no extra step. Like the PDFs,
screenshots can't be rebuilt byte-for-byte in CI: thumbs/manifest.json records a fingerprint of each board's SVG, only
changed boards are redrawn, and check_site.py fails if a picture is missing or out of date.
"""
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_site import find_chrome  # noqa: E402

OUT = Path(__file__).resolve().parent.parent
THUMBS = OUT / "thumbs"
MANIFEST = THUMBS / "manifest.json"
WIDTH = 660  # twice the width a card shows it at, for sharp screens; boards are 1680x1190


def boards():
    return [p for p in sorted((OUT / "boards").glob("*.svg")) if p.with_suffix(".html").exists()]


def fingerprint(svg):
    return hashlib.sha256(svg.read_bytes()).hexdigest()[:16]


def build(force=False):
    chrome = find_chrome()
    if not chrome:
        sys.exit("build_thumbs.py needs Google Chrome or Chromium")
    THUMBS.mkdir(exist_ok=True)
    manifest = json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {}
    made, wanted = 0, boards()
    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp) / "board.html"
        for svg in wanted:
            fp, target = fingerprint(svg), THUMBS / f"{svg.stem}.webp"
            if not force and manifest.get(svg.stem) == fp and target.exists():
                continue
            page.write_text('<!DOCTYPE html><meta charset="utf-8"><style>body{margin:0}'
                            'body>svg{display:block;width:840px!important;height:595px!important}</style>'
                            + svg.read_text(encoding="utf-8"), encoding="utf-8")
            target.unlink(missing_ok=True)
            subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
                            "--window-size=840,595", f"--force-device-scale-factor={WIDTH / 840}",
                            "--virtual-time-budget=20000", f"--screenshot={target}", page.as_uri()],
                           capture_output=True, timeout=180)
            if not target.exists() or target.read_bytes()[8:12] != b"WEBP":
                sys.exit(f"{svg.stem}: no WebP picture was made")
            manifest[svg.stem] = fp
            made += 1
            print("made", target.relative_to(OUT))
    for stale in set(manifest) - {s.stem for s in wanted}:     # boards that no longer exist
        manifest.pop(stale)
        (THUMBS / f"{stale}.webp").unlink(missing_ok=True)
    MANIFEST.write_text(json.dumps(dict(sorted(manifest.items())), indent=1) + "\n")
    print(f"{made} thumbnail(s) made, {len(wanted) - made} already up to date")


if __name__ == "__main__":
    build(force="--force" in sys.argv)
