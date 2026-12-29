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
import math
import pathlib
import re
import subprocess
import sys

SCRIPTS = pathlib.Path(__file__).resolve().parent

CLONE_THRESHOLD = 1.0

SAFE_NAME_RE = re.compile(r"[^A-Za-z0-9_-]+")


def _positive_num(val):
    if isinstance(val, bool) or val in (None, ""):
        return False
    try:
        num = float(val)
    except (TypeError, ValueError):
        return False
    return math.isfinite(num) and num > 0


def sanitize_target_name(raw, fallback="base"):
    if raw is None:
        return fallback
    cleaned = SAFE_NAME_RE.sub("-", str(raw).strip()).strip("-_")[:120].strip("-_")
    return cleaned or fallback


def prepare_targets(raw_targets):
    if not isinstance(raw_targets, list) or not raw_targets:
        raise ValueError("--batch file must contain a non-empty JSON list of target objects.")
    prepared = []
    used = set()
    for idx, item in enumerate(raw_targets, start=1):
        if not isinstance(item, dict):
            raise ValueError(f"--batch target #{idx} must be a JSON object.")
        raw_name = item.get("name")
        if raw_name is not None and (isinstance(raw_name, bool) or not isinstance(raw_name, (str, int))):
            raise ValueError(f"--batch target #{idx} 'name' must be a string.")
        html, ref = item.get("html"), item.get("ref")
        if not (isinstance(html, str) and html.strip() and isinstance(ref, str) and ref.strip()):
            raise ValueError(f"--batch target #{idx} requires non-empty string 'html' and 'ref'.")
        if not (_positive_num(item.get("width")) and _positive_num(item.get("height"))):
            raise ValueError(f"--batch target #{idx} requires positive numeric 'width' and 'height'.")
        if item.get("dsf") is not None and not _positive_num(item.get("dsf")):
            raise ValueError(f"--batch target #{idx} 'dsf' must be a positive number.")
        stem = sanitize_target_name(raw_name)[:100].strip("-_") or "base"
        name = stem
        suffix = 2
        while name.lower() in used:
            name = f"{stem}-{suffix}"
            suffix += 1
        used.add(name.lower())
        prepared.append({**item, "name": name})
    return prepared


def run_step(cmd):
    res = subprocess.run([sys.executable] + cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if res.stdout:
        print(res.stdout, end="")
    if res.stderr:
        print(res.stderr, end="", file=sys.stderr)
    return res.returncode, res.stdout


def check_target(t, work, link_mode):
    work = pathlib.Path(work)
    work.mkdir(parents=True, exist_ok=True)
    name = sanitize_target_name(t.get("name"))
    html = t["html"]
    ref = t["ref"]
    w = str(t["width"])
    h = str(t["height"])
    dsf = str(1.25 if t.get("dsf") is None else t["dsf"])
    masks = t.get("masks")
    scroll_y = str(0 if t.get("scroll_y") is None else t["scroll_y"])
    full = bool(t.get("full", False))

    base_dir = work.resolve()
    out_png = work / f"{name}-out.png"
    diff_png = work / f"{name}-diff.png"
    # Remove any prior outputs first so a failed render cannot fall back to stale PNGs.
    for p in (out_png, diff_png):
        if p.is_symlink():
            p.unlink()
        if p.resolve().parent != base_dir:
            raise ValueError(f"Target output path escapes work directory: {name!r}")
        p.unlink(missing_ok=True)
    print(f"================ GATE [{name}] (superslop) ================")

    rc_r, _ = run_step([
        str(SCRIPTS / "render.py"), html, str(out_png),
        "--width", w, "--height", h, "--dsf", dsf, "--ref", ref,
        *([ "--full"] if full else ["--scroll-y", scroll_y]),
        "--strict",
    ])
    if not out_png.is_file() or out_png.stat().st_size == 0:
        out_png.unlink(missing_ok=True)
        rc_r = rc_r or 1
        print(f"render did not write {out_png}; skipping diff and slop-gate.")
        print(f"RESULT [{name}]: FAIL (render={rc_r}, clone=FAIL, slop-gate=1)")
        return False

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


def main(argv=None):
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
    a = ap.parse_args(argv)

    if a.exact_pixel:
        print("note: --exact-pixel is a fidelity flag; superslop-pixel ignores it — the slop gate applies instead.")

    if a.batch is not None:
        try:
            raw_targets = json.loads(pathlib.Path(a.batch).read_text(encoding="utf-8-sig"))
            targets = prepare_targets(raw_targets)
        except (OSError, json.JSONDecodeError, ValueError) as exc:
            ap.error(str(exc))
    else:
        if not (a.html and a.ref and _positive_num(a.width) and _positive_num(a.height)):
            ap.error("Provide <html> <ref.png> --width W --height H, or --batch targets.json")
        if not _positive_num(a.dsf):
            ap.error("--dsf must be a positive number")
        targets = [{
            "name": "base", "html": a.html, "ref": a.ref,
            "width": a.width, "height": a.height, "dsf": a.dsf,
            "masks": a.masks, "scroll_y": a.scroll_y, "full": a.full,
        }]

    work = pathlib.Path(a.work)
    work.mkdir(parents=True, exist_ok=True)

    results = [check_target(t, work, a.link) for t in targets]
    all_ok = all(results)
    print(f"\nOVERALL GATE: {'PASS' if all_ok else 'FAIL'}")
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
