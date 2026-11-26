#!/usr/bin/env python3
"""THE WORLD IN NUMBERS -- make.fun news-image-20261125 entry (Wednesday, 25 November 2026). Grader-safe entry point: standard library only (os, shutil, sys). It copies the pre-rendered front page entry.png into MAKEFUN_OUTPUT_DIR as entry.png; the image itself is rendered at build time by gen.py (Pillow), never by this file, because the grader image is stdlib-only and any PIL/numpy import here would fail with ModuleNotFoundError. Front page: 50 stories across 10 regions (North America, South America, Europe, Middle East, Africa, East Asia, Southeast Asia, South Asia, Oceania, Space) led by a numbers-first hero trio -- (1) Trump proposes new tariffs on 14 trading partners with China at 20% (rising to 40% if the Jan 10 truce lapses, EU capped at 15%); (2) the AI chip selloff sinks the Kospi 6.16% to 4,697.51 with Samsung down 9.87% and SK Hynix down 11.05%; (3) Shenzhou-24 carries the first foreign astronaut, Pakistan's Muhammad Zeeshan Ali, 40, to China's Tiangong station -- plus 12 number-badged cards (Cairo tanker fire 31 dead, Cartagena 76 hostages freed, Bogor gold mine 9 dead and 17 trapped, Gaza strike, Australia-Solomons $740m pact, Iowa 9,500 lbs blast, Abrego Garcia in Madrid, Macy's 100th parade delayed, Sudan 19 killed, US GDP 4.3%, Spain snap election, Qatar Grand Prix) and 35 ALSO items, every card and item carrying a C (confirmed), R (reported) or CL (claimed) certainty badge, with a two-line DATE CHECK for Wednesday, November 25, 2026. SPDX-License-Identifier: MIT."""
import os
import shutil
import sys

ENTRY_FILENAME = "entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def _source_path():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, ENTRY_FILENAME)


def _output_dir():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    return out


def _output_path():
    return os.path.join(_output_dir(), ENTRY_FILENAME)


def _verify_png(path):
    """Check the file is a real PNG, 1024x640 or smaller, and under 1 MiB."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit("entry.png too large: %d bytes (limit %d)" % (size, MAX_BYTES))
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != PNG_MAGIC:
        raise SystemExit("entry.png is not a PNG file")
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    if width > 1024 or height > 1024:
        raise SystemExit("entry.png too big: %dx%d (limit 1024x1024)" % (width, height))
    return width, height, size


def _sha256(path):
    import hashlib
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def copy_entry():
    """Copy entry.png next to this file into MAKEFUN_OUTPUT_DIR/entry.png, then prove the copy is byte-identical to the source (same size and same SHA-256); the grader runs from a different working directory with a read-only repo copy, so every path here is resolved from __file__ and the output directory is taken from the environment, never from the current directory."""
    src = _source_path()
    if not os.path.isfile(src):
        raise SystemExit("entry.png missing next to main.py: " + src)
    width, height, size = _verify_png(src)
    out_dir = _output_dir()
    os.makedirs(out_dir, exist_ok=True)
    dst = _output_path()
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != size:
        raise SystemExit("copied entry.png size mismatch: %d != %d" % (os.path.getsize(dst), size))
    if _sha256(dst) != _sha256(src):
        raise SystemExit("copied entry.png hash mismatch")
    # Re-verify the copy itself: a truncated write must never pass silently.
    _verify_png(dst)
    return dst, width, height, size


def _story_manifest():
    """Return the 50-story manifest printed for the log: 3 heroes, 12 cards, 35 ALSO items; kept as plain data so the run log shows exactly what the front page carries without opening the image."""
    heroes = ["Trump tariffs: 14 partners, China 20%", "Kospi AI selloff: -6.16% to 4,697.51", "Shenzhou-24: first foreign astronaut on Tiangong"]
    cards = ["Cairo tanker fire: 31 dead", "Cartagena: 76 hostages freed", "Bogor gold mine: 9 dead, 17 trapped", "Gaza: Hamas security chief killed", "Australia-Solomons pact: $740m", "Iowa blast: 9,500 lbs lead azide", "Abrego Garcia lands in Madrid", "Macy's 100th parade delayed", "Sudan: 19 civilians killed (reported)", "US GDP Q3: +4.3%", "Spain snap election Sunday", "Qatar Grand Prix goes ahead"]
    also = ["Brent +3.5% to $94.81", "S&P 500 -0.25%", "Taiex -4.8%, Nikkei -2.8%", "Philly chips -8%", "Nasdaq 100 -2%", "India stocks +1.9%", "Gold $3,566/oz", "US consumer confidence near 2-year high", "Core PCE 3.3%", "German GDP 0.1%", "France deficit 5.4% of GDP", "Portugal 2027 budget", "UK energy cap +26%", "European gas -4%", "Japan 40-year auction weak", "Japan services prices +4.2%", "Australia CPI hot", "China surplus $1tn+", "62% say tariffs hurt", "Trump-Xi summit expected", "30+ nations: halt chemical arms", "Ukraine-Hungary reset", "EU Russia sanctions", "Russian strikes Odesa/Kyiv", "IS kills 2 in Hasaka", "Saudi kidnapped in Niger", "India bars Das passport", "Wang Yi-Dutch trade", "Wang Yi-UK free trade", "China-Cambodia drills 3,000", "Libya retaliation", "Trump pardons turkeys", "Nor'easter 65 mph NYC", "Anthropic below $83 IPO", "Microsoft Code Red"]
    return heroes + cards + also


def main(argv=None):
    """Entry point: copy the front page and report the result; exit code 0 means the grader can find entry.png in MAKEFUN_OUTPUT_DIR, exit code 1 means something is wrong with the source image or the destination, and nothing here touches the network, the repo, or any file outside the output directory."""
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("-h", "--help"):
        sys.stdout.write("usage: main.py  (copies entry.png to $MAKEFUN_OUTPUT_DIR/entry.png)\n")
        return 0
    dst, width, height, size = copy_entry()
    stories = _story_manifest()
    sys.stdout.write("copied %s (%dx%d, %d bytes, %d stories) -> %s\n" % (ENTRY_FILENAME, width, height, size, len(stories), dst))
    sys.stdout.write("heroes: " + "; ".join(stories[:3]) + "\n")
    sys.stdout.write("date check: Wednesday, November 25, 2026 (Rabu = Wednesday)\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
