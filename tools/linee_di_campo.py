"""Genera le linee di campo di dipolo e di due cariche uguali per le figure TikZ.

Uso: python3 tools/linee_di_campo.py dipolo > figure/src/linee_dipolo.tex
     python3 tools/linee_di_campo.py uguali > figure/src/linee_uguali.tex
"""
import sys
from math import cos, sin, pi, hypot

def field(x, y, ch):
    ex = ey = 0.0
    for (cx, cy, q) in ch:
        dx, dy = x - cx, y - cy; r3 = hypot(dx, dy) ** 3
        ex += q * dx / r3; ey += q * dy / r3
    return ex, ey

def line(ch, x, y, sign, box, h=0.01, n=4000):
    pts = [(x, y)]
    for _ in range(n):
        ex, ey = field(x, y, ch); m = hypot(ex, ey)
        if m == 0: break
        x += sign * h * ex / m; y += sign * h * ey / m
        pts.append((x, y))
        if not (box[0] < x < box[1] and box[2] < y < box[3]): break
        if any(hypot(x - cx, y - cy) < 0.18 for cx, cy, _ in ch): break
    return pts

def tikz(pts, style, arrow_at=0.5):
    pts = pts[::4] + [pts[-1]]
    s = f"\\draw[{style}] " + " -- ".join(f"({x:.3f},{y:.3f})" for x, y in pts) + ";"
    k = int(len(pts) * arrow_at); k = max(1, min(k, len(pts) - 2))
    (x0, y0), (x1, y1) = pts[k], pts[k + 1]
    s += f"\n\\draw[{style},-{{Stealth[length=2mm]}}] ({x0:.3f},{y0:.3f}) -- ({x1:.3f},{y1:.3f});"
    return s

def lines(ch, box, nper=12, style="formula,thick"):
    out = []
    for (cx, cy, q) in ch:
        if q <= 0: continue
        for i in range(nper):
            a = 2 * pi * (i + 0.5) / nper
            pts = line(ch, cx + 0.2 * cos(a), cy + 0.2 * sin(a), +1, box)
            out.append(tikz(pts, style))
    if all(q < 0 for *_, q in ch):
        for (cx, cy, q) in ch:
            for i in range(nper):
                a = 2 * pi * (i + 0.5) / nper
                pts = line(ch, cx + 0.2 * cos(a), cy + 0.2 * sin(a), -1, box)
                pts.reverse(); out.append(tikz(pts, style))
    return "\n".join(out)

kind = sys.argv[1]
box = (-3.2, 3.2, -2.4, 2.4)
if kind == "dipolo":
    print(lines([(-1.0, 0, 1), (1.0, 0, -1)], box, 14))
elif kind == "uguali":
    print(lines([(-1.0, 0, 1), (1.0, 0, 1)], box, 12))
