# -*- coding: utf-8 -*-
"""Build docs/formulas.html ("דף נוסחאות") from tools/formulas_src.html.

The source is plain HTML plus the macros of htmlmacros.py ({{fig:name}}, <steps>, <check>).
Formula cards use the .fcard component (site.js adds the zoom dialog); cards are grouped in
<div class="fgrid">.  Every card: .fname (the sheet's own number when it has one), .fx (display math),
.fnote ("when to use" sentence + link to guide.html / basics.html).
Run:  python tools/build_formulas.py   then   python tools/check_html.py
"""
import math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from plot import unit_circle  # noqa: E402
from htmlmacros import expand  # noqa: E402

PI = math.pi
F = {}
F["uc"] = unit_circle([
    {"t": 0, "label": "0", "coords": "(1, 0)"},
    {"t": PI / 6, "label": "π/6", "coords": "(√3/2, 1/2)"},
    {"t": PI / 4, "label": "π/4", "coords": "(√2/2, √2/2)"},
    {"t": PI / 3, "label": "π/3", "coords": "(1/2, √3/2)"},
    {"t": PI / 2, "label": "π/2", "coords": "(0, 1)"},
    {"t": PI, "label": "π", "coords": "(−1, 0)", "color": "ink-2"},
    {"t": 3 * PI / 2, "label": "3π/2", "coords": "(0, −1)", "color": "ink-2"},
], size=380, quadrants=True, aria="מעגל היחידה: הזוויות המיוחדות והנקודות (cos, sin) שלהן, וסימני הרביעים")


def split_fx(src):
    r"""Inside every <div class="fx">, turn \qquad separators into separate display lines,
    so that each formula gets its own line and nothing is cut off on a phone."""
    def one(m):
        body = re.sub(r"(\\qquad)+", lambda _: r"\]\[", m.group(2))
        return m.group(1) + body + m.group(3)
    return re.sub(r'(<div class="fx">)(.*?)(</div>)', one, src, flags=re.S)


def build():
    src = split_fx(open(os.path.join(HERE, "formulas_src.html"), encoding="utf-8").read())
    out = expand(src, F)
    dst = os.path.join(HERE, "..", "docs", "formulas.html")
    with open(dst, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(out)
    print("wrote", os.path.normpath(dst), len(out), "bytes")


if __name__ == "__main__":
    build()
