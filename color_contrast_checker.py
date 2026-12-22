#!/usr/bin/env python3
"""WCAG 2.x contrast checker for hex color pairs.

Reports the contrast ratio, AA/AAA pass-fail for normal and large text,
and -- when a pair fails -- the nearest darker/lighter foreground shade
that passes AA. Standard library only.
"""
import argparse, sys

def parse_hex(s):
    s = s.strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    if len(s) != 6:
        raise ValueError(f"bad hex color: {s!r}")
    return tuple(int(s[i:i+2], 16) for i in (0, 2, 4))

def _lum(rgb):
    def chan(c):
        c /= 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (chan(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def contrast_ratio(fg, bg):
    l1, l2 = sorted((_lum(fg), _lum(bg)), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)

def verdicts(ratio):
    return {"AA normal": ratio >= 4.5, "AA large": ratio >= 3.0,
            "AAA normal": ratio >= 7.0, "AAA large": ratio >= 4.5}

def suggest_fix(fg, bg, target=4.5):
    """Nearest shade of fg (toward black or white) reaching target ratio."""
    best = None
    for direction in (0, 255):
        for step in range(1, 101):
            t = step / 100
            cand = tuple(round(c + (direction - c) * t) for c in fg)
            if contrast_ratio(cand, bg) >= target:
                if best is None or step < best[0]:
                    best = (step, cand)
                break
    return best[1] if best else None

def to_hex(rgb):
    return "#" + "".join(f"{c:02x}" for c in rgb)

def main(argv=None):
    p = argparse.ArgumentParser(description="Check WCAG contrast of a foreground/background pair.")
    p.add_argument("foreground", help="hex color, e.g. #333333")
    p.add_argument("background", help="hex color, e.g. #ffffff")
    a = p.parse_args(argv)
    try:
        fg, bg = parse_hex(a.foreground), parse_hex(a.background)
    except ValueError as e:
        p.error(str(e))
    ratio = contrast_ratio(fg, bg)
    print(f"{to_hex(fg)} on {to_hex(bg)}: {ratio:.2f}:1")
    for name, ok in verdicts(ratio).items():
        print(f"  {name}: {'PASS' if ok else 'FAIL'}")
    if ratio < 4.5:
        fix = suggest_fix(fg, bg)
        if fix:
            print(f"  nearest AA-passing foreground: {to_hex(fix)} "
                  f"({contrast_ratio(fix, bg):.2f}:1)")
    return 0 if ratio >= 4.5 else 1

if __name__ == "__main__":
    raise SystemExit(main())
