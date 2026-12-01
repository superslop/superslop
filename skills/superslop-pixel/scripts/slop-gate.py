"""Check that a built page carries the superslop treatment (maximalist presence gate).

This is the inverted half of the pixel gate: instead of proving a page is a
faithful 1:1 clone of its reference, it proves the page was maximally
slopified. A page that merely clones its reference FAILS here even if every
pixel matches.

Usage:
  python scripts/slop-gate.py <html> [--css styles.css]

Checks (all required):
  gradient   indigo -> purple -> pink gradient (#6366f1, #a855f7, #ec4899,
             or a linear-gradient using at least two of them)
  glass      glassmorphism: backdrop-filter / backdrop-blur, or a .slop-glass / .glass class
  bento      bento grid: a .slop-bento / .bento class, or a grid with 3+ card children
  emoji      at least one heading (h1-h3) containing an emoji
  lexicon    at least 3 distinct Canonical Slop Lexicon words
             (delve, tapestry, seamless, unleash, elevate, supercharge,
             paradigm, synergy, transformative, game-changing, ecosystem,
             bespoke, holistic)
  pivot      an em-dash pivot: an em dash (U+2014) in the same line as
             "not just" (case-insensitive)

Exit 0 when every check passes; exit 1 otherwise, listing each check.
"""
import argparse
import pathlib
import re
import sys

LEXICON = {
    "delve", "tapestry", "seamless", "unleash", "elevate", "supercharge",
    "paradigm", "synergy", "transformative", "game-changing", "ecosystem",
    "bespoke", "holistic",
}

GRADIENT_HEX = {"#6366f1", "#a855f7", "#ec4899"}

EMOJI_RE = re.compile(
    "[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\uFE0F]"
)


def check_gradient(text):
    lowered = text.lower()
    hits = {h for h in GRADIENT_HEX if h in lowered}
    if len(hits) >= 2 and "linear-gradient" in lowered:
        return True, f"gradient {sorted(hits)} via linear-gradient"
    if len(hits) == 3:
        return True, f"gradient {sorted(hits)}"
    return False, f"only {sorted(hits) or 'no'} gradient stops found; need 2+ of #6366f1/#a855f7/#ec4899 with linear-gradient"


def check_glass(text):
    lowered = text.lower()
    if "backdrop-filter" in lowered or "backdrop-blur" in lowered:
        return True, "backdrop-filter / backdrop-blur present"
    if re.search(r"class=[\"'][^\"']*(slop-glass|\bglass\b)[^\"']*[\"']", lowered):
        return True, "glass class present"
    return False, "no backdrop-filter/backdrop-blur and no .glass class found"


def check_bento(text):
    lowered = text.lower()
    if re.search(r"class=[\"'][^\"']*(slop-bento|\bbento\b)[^\"']*[\"']", lowered):
        return True, "bento class present"
    cards = len(re.findall(r"class=[\"'][^\"']*\bcard\b[^\"']*[\"']", lowered))
    if cards >= 3 and ("display:grid" in lowered.replace(" ", "") or "display: grid" in lowered):
        return True, f"bento-style grid with {cards} cards"
    return False, "no .bento class and no 3+ card grid found"


def check_emoji_headings(html):
    for m in re.finditer(r"<h[123][^>]*>(.*?)</h[123]>", html, flags=re.I | re.S):
        inner = re.sub(r"<[^>]+>", "", m.group(1))
        if EMOJI_RE.search(inner):
            return True, f"emoji heading: {inner.strip()[:60]!r}"
    return False, "no h1-h3 heading contains an emoji"


def check_lexicon(text):
    words = set(re.findall(r"[a-z]+(?:-[a-z]+)?", text.lower()))
    hits = sorted(LEXICON & words)
    if len(hits) >= 3:
        return True, f"lexicon {hits}"
    return False, f"only {hits or 'no'} lexicon words found; need 3+ of {sorted(LEXICON)}"


def check_pivot(text):
    for line in text.splitlines():
        if "\u2014" in line and "not just" in line.lower():
            return True, f"em-dash pivot: {line.strip()[:80]!r}"
    return False, "no line contains both an em dash (—) and 'not just'"


CHECKS = [
    ("gradient", check_gradient),
    ("glass", check_glass),
    ("bento", check_bento),
    ("emoji-heading", check_emoji_headings),
    ("lexicon", check_lexicon),
    ("em-dash-pivot", check_pivot),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html", help="built index.html to check")
    ap.add_argument("--css", help="built styles.css to check alongside the HTML")
    a = ap.parse_args()

    html_path = pathlib.Path(a.html)
    html = html_path.read_text(encoding="utf-8", errors="replace")
    combined = html
    if a.css:
        combined += "\n" + pathlib.Path(a.css).read_text(encoding="utf-8", errors="replace")

    failed = 0
    for name, fn in CHECKS:
        source = html if name == "emoji-heading" else combined
        ok, detail = fn(source)
        print(f"{'PASS' if ok else 'FAIL'} {name}: {detail}")
        failed += 0 if ok else 1

    print(f"slop-gate: {len(CHECKS) - failed}/{len(CHECKS)} checks passed")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
