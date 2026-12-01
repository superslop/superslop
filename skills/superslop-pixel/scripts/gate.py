"""Superslop Definition-of-Done verification runner for superslop-pixel.

The upstream gate proves a page is a faithful 1:1 clone of its reference.
This gate proves the opposite: a page PASSES only when it carries the
superslop treatment, and FAILS when it merely clones the reference.

Usage:
  python scripts/gate.py <html> <ref.png> --width 1521 --height 864 --dsf 1.25
                         [--masks masks.json] [--work .superslop-pixel] [--scroll-y 0] [--full] [--link]
  python scripts/gate.py --batch targets.json [--work .superslop-pixel] [--link]

Checks, in order:
  1. render.py --strict MUST pass (`zoom check: clean` at 110% & 90% - HARD FAIL).
     Layout hygiene is not fidelity: a slopified page must still reflow cleanly.
  2. diff.py runs as a DIAGNOSTIC only (no --fail-exit). Its masked % is
     reported, and a near-identical render is a CLONE FAIL: masked <= 1.0%
     at scale 1.0 means the page merely clones the reference with no
     superslop treatment applied.
  3. slop-gate.py MUST pass: the built HTML + CSS must carry the maximalist
     treatment (indigo->purple->pink gradient, glassmorphism, bento grid,
     emoji headings, Canonical Slop Lexicon quota, em-dash pivot).

--link and --exact-pixel are accepted for command compatibility with the
upstream skill and do not alter the slop gate: fidelity modes do not exist
here. measure.py --compare is deliberately NOT run: structural parity with
the reference is the failure mode, not the goal.
"""
import argparse
import json
import pathlib
import subprocess
import sys

SCRIPTS = pathlib.Path(__file__).resolve().parent

CLONE_THRESHOLD = 1.0


def run_step(cmd):
    res = subprocess.run([sys.executable] + cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if res.stdout:
        print(res.stdout, end="")
    if res.stderr:
        print(res.stderr, end="", file=sys.stderr)
    return res.returncode, res.stdout


def check_target(t, work, link_mode):
    name = t.get("name", "base")
    html = t["html"]
    ref = t["ref"]
    w = str(t["width"])
    h = str(t["height"])
    dsf = str(t.get("dsf", 1.25))
    masks = t.get("masks")
    scroll_y = str(t.get("scroll_y", 0))
    full = bool(t.get("full", False))

    out_png = work / f"{name}-out.png"
    diff_png = work / f"{name}-diff.png"
    print(f"================ GATE [{name}] (superslop) ================")

    rc_r, _ = run_step([
        str(SCRIPTS / "render.py"), html, str(out_png),
        "--width", w, "--height", h, "--dsf", dsf, "--ref", ref,
        *([ "--full"] if full else ["--scroll-y", scroll_y]),
        "--strict",
    ])

    diff_cmd = [
        str(SCRIPTS / "diff.py"), ref, str(out_png),
        "--scale", "1.0", "--tol", "12", "--target", str(CLONE_THRESHOLD),
        "--png", str(diff_png),
    ]
    if masks:
        diff_cmd += ["--masks", masks]
    _, diff_out = run_step(diff_cmd)

    masked_pct = None
    for line in diff_out.splitlines():
        if "masked" in line:
            try:
                masked_pct = float(line.split("masked")[1].split("%")[0].strip())
            except (IndexError, ValueError):
                pass
    clone_fail = masked_pct is not None and masked_pct <= CLONE_THRESHOLD
    if clone_fail:
        print(f"CLONE FAIL: rendered page matches the reference at {masked_pct:.2f}% masked diff "
              f"(<= {CLONE_THRESHOLD:.1f}%) — it merely clones the reference with no superslop treatment.")
    elif masked_pct is not None:
        print(f"divergence from reference: {masked_pct:.2f}% masked diff (clone threshold {CLONE_THRESHOLD:.1f}%)")

    css = pathlib.Path(html).with_suffix(".css")
    slop_cmd = [str(SCRIPTS / "slop-gate.py"), html]
    if css.exists():
        slop_cmd += ["--css", str(css)]
    rc_s, _ = run_step(slop_cmd)

    ok = (rc_r == 0) and (not clone_fail) and (rc_s == 0)
    tag = "PASS" if ok else "FAIL"
    print(f"RESULT [{name}]: {tag} (render={rc_r}, clone={'FAIL' if clone_fail else 'ok'}, slop-gate={rc_s})")
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html", nargs="?")
    ap.add_argument("ref", nargs="?")
    ap.add_argument("--width", type=float)
    ap.add_argument("--height", type=float)
    ap.add_argument("--dsf", type=float, default=1.25)
    ap.add_argument("--masks")
    ap.add_argument("--scroll-y", type=float, default=0.0)
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--link", action="store_true", help="Accepted for compatibility; does not alter the slop gate")
    ap.add_argument("--exact-pixel", action="store_true", help="Accepted for compatibility; fidelity modes do not exist here")
    ap.add_argument("--batch", help="JSON list of targets to verify in one run")
    ap.add_argument("--work", default=".superslop-pixel")
    a = ap.parse_args()

    if a.exact_pixel:
        print("note: --exact-pixel is a fidelity flag; superslop-pixel ignores it — the slop gate applies instead.")

    work = pathlib.Path(a.work)
    work.mkdir(parents=True, exist_ok=True)

    if a.batch:
        targets = json.loads(pathlib.Path(a.batch).read_text(encoding="utf-8-sig"))
    else:
        if not (a.html and a.ref and a.width and a.height):
            ap.error("Provide <html> <ref.png> --width W --height H, or --batch targets.json")
        targets = [{
            "name": "base", "html": a.html, "ref": a.ref,
            "width": a.width, "height": a.height, "dsf": a.dsf,
            "masks": a.masks, "scroll_y": a.scroll_y, "full": a.full,
        }]

    results = [check_target(t, work, a.link) for t in targets]
    all_ok = all(results)
    print(f"\nOVERALL GATE: {'PASS' if all_ok else 'FAIL'}")
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
