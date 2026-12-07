# -*- coding: utf-8 -*-
"""Build docs/basics.html from tools/basics_src/*.html (in name order).

The sources are plain HTML plus the macros of htmlmacros.py (<steps>, <check>/<cq>, {{fig:name}}).
All figures are generated here with plot.py.  Run:  python tools/build_basics.py
"""
import glob, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from plot import plot, numberline, signline, unit_circle, esc  # noqa: E402
from htmlmacros import expand  # noqa: E402

PI = math.pi
F = {}

# ---------------------------------------------------------------- part A
F["sets"] = """<figure class="narrow"><svg class="plot" viewBox="0 0 420 260" role="img" aria-label="קבוצות המספרים זו בתוך זו: טבעיים בתוך שלמים בתוך רציונליים בתוך ממשיים" xmlns="http://www.w3.org/2000/svg">
<rect x="4" y="4" width="412" height="252" rx="16" style="fill:var(--sets-soft,#e1ecfa);stroke:var(--sets,#1f5fae);stroke-width:2"/>
<rect x="128" y="40" width="278" height="206" rx="14" style="fill:var(--card,#fff);stroke:var(--sets,#1f5fae);stroke-width:2"/>
<rect x="196" y="98" width="200" height="138" rx="12" style="fill:var(--sets-soft,#e1ecfa);stroke:var(--sets,#1f5fae);stroke-width:2"/>
<rect x="262" y="150" width="124" height="76" rx="10" style="fill:var(--card,#fff);stroke:var(--sets,#1f5fae);stroke-width:2"/>
<text x="404" y="28" text-anchor="start" direction="rtl" class="pl-heb" style="fill:var(--sets,#1f5fae)">ℝ ממשיים</text>
<text x="394" y="64" text-anchor="start" direction="rtl" class="pl-heb" style="fill:var(--sets,#1f5fae)">ℚ רציונליים</text>
<text x="384" y="122" text-anchor="start" direction="rtl" class="pl-heb" style="fill:var(--sets,#1f5fae)">ℤ שלמים</text>
<text x="374" y="174" text-anchor="start" direction="rtl" class="pl-heb" style="fill:var(--sets,#1f5fae)">ℕ טבעיים</text>
<text x="324" y="208" text-anchor="middle" class="pl-lab">1, 2, 3, …</text>
<text x="228" y="170" text-anchor="middle" class="pl-lab">0</text>
<text x="228" y="206" text-anchor="middle" class="pl-lab">−5</text>
<text x="162" y="120" text-anchor="middle" class="pl-lab">2/3</text>
<text x="162" y="170" text-anchor="middle" class="pl-lab">−0.75</text>
<text x="162" y="216" text-anchor="middle" class="pl-lab">0.333…</text>
<text x="64" y="96" text-anchor="middle" class="pl-lab">√2</text>
<text x="64" y="146" text-anchor="middle" class="pl-lab">π</text>
<text x="64" y="196" text-anchor="middle" class="pl-lab">e</text>
<text x="64" y="236" text-anchor="middle" direction="rtl" class="pl-heb" style="fill:var(--ink-2,#4a4f59)">אי-רציונליים</text>
</svg><figcaption>כל קבוצה נמצאת בתוך הבאה: \\(\\mathbb{N}\\subset\\mathbb{Z}\\subset\\mathbb{Q}\\subset\\mathbb{R}\\). האי-רציונליים הם החלק של \\(\\mathbb{R}\\) שמחוץ ל-\\(\\mathbb{Q}\\).</figcaption></figure>"""

F["nl_kinds"] = numberline((-3, 5), segments=[
    {"a": -1, "b": 2, "row": 0, "label": "(−1, 2)", "color": "c1"},
    {"a": -1, "b": 2, "closed_a": True, "closed_b": True, "row": 1, "label": "[−1, 2]", "color": "c1"},
    {"a": -1, "b": 2, "closed_b": True, "row": 2, "label": "(−1, 2]", "color": "c1"},
    {"a": 2, "b": None, "row": 3, "label": "(2, ∞)", "color": "c4"},
    {"a": 2, "b": None, "closed_a": True, "row": 4, "label": "[2, ∞)", "color": "c4"},
], row_h=30, aria="חמישה קטעים על ציר המספרים")

F["nl_inter"] = numberline((-4, 10), segments=[
    {"a": -2, "b": 5, "closed_a": True, "row": 2, "color": "c1", "label": "[−2, 5)"},
    {"a": 1, "b": 8, "closed_b": True, "row": 1, "color": "c2", "label": "(1, 8]"},
    {"a": 1, "b": 5, "row": 0, "color": "c3", "label": "(1, 5)"},
], ticks=1, row_h=30, aria="חיתוך הקטעים")

F["nl_system"] = numberline((-10, 10), segments=[
    {"a": None, "b": 2, "row": 2, "color": "c2", "label": "x < 2"},
    {"a": None, "b": -7, "row": 1, "color": "c1", "label": "x < −7"},
    {"a": 7, "b": None, "row": 1, "color": "c1", "label": "x > 7"},
    {"a": None, "b": -7, "row": 0, "color": "c3", "label": "x < −7"},
], ticks=[-7, 0, 2, 7], row_h=30, aria="פתרון מערכת של שני אי-שוויונות")

F["abs"] = plot(functions=[{"f": abs, "color": "c1", "label": "y = |x|", "label_at": (2.3, 3.4), "anchor": "end"}],
                xrange=(-4, 4), yrange=(-1, 4.5), width=380, height=240, aria="גרף הערך המוחלט")

F["nl_abs1"] = numberline((-1, 5), segments=[{"a": 1, "b": 3, "closed_a": True, "closed_b": True, "color": "c3", "label": "1 ≤ x ≤ 3"}],
                          points=[(2, "closed", "ink-3")], aria="הקטע מ-1 עד 3")

# ---------------------------------------------------------------- part B
F["exp_two"] = plot(functions=[
    {"f": lambda x: 2 ** x, "color": "c1", "label": "y = 2ˣ", "label_at": (1.7, 4.4), "anchor": "end"},
    {"f": lambda x: 0.5 ** x, "color": "c2", "label": "y = (½)ˣ", "label_at": (-1.7, 4.4), "anchor": "start"}],
    xrange=(-3, 3), yrange=(-0.8, 5), width=300, height=240, points=[(0, 1, "closed", "ink")], aria="גרפים של 2 בחזקת x ושל חצי בחזקת x")
F["exp_ln"] = plot(functions=[
    {"f": lambda x: x, "color": "ink-3", "dash": True, "width": 1.5, "label": "y = x", "label_at": (3.6, 4.4), "anchor": "end"},
    {"f": math.exp, "color": "c1", "label": "y = eˣ", "label_at": (0.9, 4.3), "anchor": "end"},
    {"f": math.log, "domain": (0.005, 5), "color": "c2", "label": "y = ln x", "label_at": (4.9, 1.9), "anchor": "end"}],
    xrange=(-3, 5), yrange=(-3, 5), width=300, height=240, points=[(0, 1, "closed", "c1"), (1, 0, "closed", "c2")], aria="גרפים של e בחזקת x ושל ln x")

F["parab_ineq"] = plot(functions=[{"f": lambda x: x * x - x - 6, "color": "c1", "label": "y = x² − x − 6", "label_at": (0.5, -7.4), "anchor": "middle"}],
                       xrange=(-4, 5), yrange=(-8, 8), yticks=2, shade=[{"a": -2, "b": 3, "closed_a": True, "closed_b": True, "color": "c3"}],
                       aria="פרבולה, והקטע שבו היא מתחת לציר")
F["sign_frac"] = signline((-4, 3), [-2, 1], ["+", "-", "+"], root_kinds=["open", "closed"], keep=[True, False, True],
                          aria="טבלת סימנים של השבר x מינוס 1 חלקי x ועוד 2")
F["nl_double"] = numberline((-3, 9), segments=[
    {"a": -1, "b": 7, "closed_a": True, "closed_b": True, "row": 2, "color": "c1", "label": "−1 ≤ x ≤ 7"},
    {"a": None, "b": 2, "row": 1, "color": "c2", "label": "x < 2"},
    {"a": 4, "b": None, "row": 1, "color": "c2", "label": "x > 4"},
    {"a": -1, "b": 2, "closed_a": True, "row": 0, "color": "c3"},
    {"a": 4, "b": 7, "closed_b": True, "row": 0, "color": "c3"},
], ticks=1, row_h=30, aria="חיתוך של שני תנאים")

# ---------------------------------------------------------------- part C
F["uc_def"] = unit_circle(highlight=PI / 3, quadrants=True, aria="מעגל היחידה עם זווית פאי חלקי 3")
F["uc_all"] = unit_circle([
    {"t": 0, "label": "0", "coords": "(1, 0)"},
    {"t": PI / 6, "label": "π/6", "coords": "(√3/2, 1/2)"},
    {"t": PI / 4, "label": "π/4", "coords": "(√2/2, √2/2)"},
    {"t": PI / 3, "label": "π/3", "coords": "(1/2, √3/2)"},
    {"t": PI / 2, "label": "π/2", "coords": "(0, 1)"},
    {"t": PI, "label": "π", "coords": "(−1, 0)", "color": "ink-2"},
    {"t": 3 * PI / 2, "label": "3π/2", "coords": "(0, −1)", "color": "ink-2"},
], size=420, aria="מעגל היחידה עם הזוויות המיוחדות")
trig_x = (-2 * PI - 0.4, 2 * PI + 0.4)
F["g_sin"] = plot(functions=[{"f": math.sin, "color": "c1", "label": "y = sin x", "label_at": (PI / 2 + 0.15, 1.3), "anchor": "start"}],
                  xrange=trig_x, yrange=(-1.6, 1.6), xticks="pi/2", yticks=[-1, 1], width=640, height=200, aria="גרף הסינוס")
F["g_cos"] = plot(functions=[{"f": math.cos, "color": "c2", "label": "y = cos x", "label_at": (0.25, 1.3), "anchor": "start"}],
                  xrange=trig_x, yrange=(-1.6, 1.6), xticks="pi/2", yticks=[-1, 1], width=640, height=200, aria="גרף הקוסינוס")
tan_breaks = [k * PI / 2 for k in (-5, -3, -1, 1, 3, 5)]
F["g_tan"] = plot(functions=[{"f": math.tan, "breaks": tan_breaks, "color": "c3", "label": "y = tan x", "label_at": (0.45, 3.4), "anchor": "start"}],
                  xrange=trig_x, yrange=(-4, 4), xticks="pi/2", yticks=[-2, 2], width=640, height=280,
                  vlines=[k * PI / 2 for k in (-3, -1, 1, 3)], aria="גרף הטנגנס")

# ---------------------------------------------------------------- part D
F["machine"] = """<svg class="plot" viewBox="0 0 420 130" role="img" aria-label="מכונה: נכנס 3, יוצא 9" xmlns="http://www.w3.org/2000/svg">
<defs><marker id="mArr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" style="fill:var(--ink-2,#4a4f59)"/></marker></defs>
<text x="40" y="58" text-anchor="middle" class="pl-lab" style="font-size:26px;fill:var(--c1,#1f5fae)">3</text>
<text x="40" y="88" text-anchor="middle" class="pl-heb" direction="rtl" style="fill:var(--ink-2,#4a4f59)">קלט x</text>
<line x1="62" y1="50" x2="140" y2="50" style="stroke:var(--ink-2,#4a4f59);stroke-width:2" marker-end="url(#mArr)"/>
<rect x="146" y="14" width="128" height="74" rx="14" style="fill:var(--func-soft,#f8e3ea);stroke:var(--func,#a2365d);stroke-width:2.5"/>
<text x="210" y="46" text-anchor="middle" class="pl-lab" style="font-size:22px;font-style:italic;fill:var(--func,#a2365d)">f</text>
<text x="210" y="74" text-anchor="middle" class="pl-lab" style="font-size:16px">x ↦ x²</text>
<line x1="280" y1="50" x2="358" y2="50" style="stroke:var(--ink-2,#4a4f59);stroke-width:2" marker-end="url(#mArr)"/>
<text x="384" y="58" text-anchor="middle" class="pl-lab" style="font-size:26px;fill:var(--c2,#c0262d)">9</text>
<text x="384" y="88" text-anchor="middle" class="pl-heb" direction="rtl" style="fill:var(--ink-2,#4a4f59)">פלט f(x)</text>
<text x="210" y="118" text-anchor="middle" class="pl-lab" style="font-size:15px">f(3) = 3² = 9</text>
</svg>"""
F["vline"] = plot(functions=[{"f": math.sqrt, "domain": (0, 6.5), "color": "c2", "label": "x = y²", "label_at": (2.3, 2.6), "anchor": "end"},
                             {"f": lambda x: -math.sqrt(x), "domain": (0, 6.5), "color": "c2"}],
                  xrange=(-1, 6.5), yrange=(-3.5, 3.5), width=360, height=260, vlines=[{"x": 4, "color": "c1", "label": "x = 4"}],
                  points=[(4, 2, "closed", "c1"), (4, -2, "closed", "c1")], aria="פרבולה שוכבת וקו אנכי שחותך אותה פעמיים")
F["piecewise"] = plot(functions=[{"f": math.exp, "domain": (-4, 0), "color": "c1", "label": "eˣ", "label_at": (-2.2, 0.75), "anchor": "middle"},
                                 {"f": lambda x: -x + 2, "domain": (0, 4), "color": "c4", "label": "−x + 2", "label_at": (2.6, 0.9), "anchor": "start"}],
                      xrange=(-4, 4), yrange=(-2.2, 3), width=360, height=250,
                      points=[(0, 1, "closed", "c1"), (0, 2, "open", "c4")], aria="פונקציה מפוצלת עם קפיצה ב-0")
F["g_lines"] = plot(functions=[{"f": lambda x: 2 * x + 4, "color": "c2", "label": "y = 2x + 4", "label_at": (0.25, 5.2), "anchor": "start"},
                               {"f": lambda x: 2, "color": "c1", "label": "y = 2", "label_at": (-4.8, 2.4), "anchor": "start"},
                               {"f": lambda x: -x - 1, "color": "c3", "label": "y = −x − 1", "label_at": (2.2, -4.4), "anchor": "start"}],
                    xrange=(-5, 5), yrange=(-5, 6), width=420, height=300,
                    points=[(0, 4, "closed", "c2"), (-2, 0, "closed", "c2"), (0, -1, "closed", "c3"), (-1, 0, "closed", "c3")], aria="שלושה ישרים")
F["parab_sketch"] = plot(functions=[{"f": lambda x: x * x - 2 * x - 8, "color": "c2", "label": "y = x² − 2x − 8", "label_at": (5.3, 6.4), "anchor": "end"}],
                         xrange=(-4, 6), yrange=(-10, 8), yticks=2, vlines=[1],
                         points=[{"x": -2, "y": 0, "kind": "closed", "color": "c1", "label": "(−2, 0)", "dx": -6, "dy": -10, "anchor": "end"},
                                 {"x": 4, "y": 0, "kind": "closed", "color": "c1", "label": "(4, 0)", "dx": 8, "dy": -10},
                                 {"x": 0, "y": -8, "kind": "closed", "color": "c1", "label": "(0, −8)", "dx": -8, "dy": 4, "anchor": "end"},
                                 {"x": 1, "y": -9, "kind": "closed", "color": "c4", "label": "(1, −9)", "dx": 10, "dy": 4}],
                         aria="סקיצה של הפרבולה x בריבוע פחות 2x פחות 8")
small = dict(xrange=(-3, 3), yrange=(-3, 3), width=280, height=230)
F["g_x3"] = plot(functions=[{"f": lambda x: x ** 3, "color": "c1"}], aria="x בשלישית", **small)
F["g_recip"] = plot(functions=[{"f": lambda x: 1 / x, "color": "c4"}], aria="אחד חלקי x", **small)
F["g_recip2"] = plot(functions=[{"f": lambda x: 1 / x ** 2, "color": "c4"}], aria="אחד חלקי x בריבוע", **small)
F["g_sqrt"] = plot(functions=[{"f": math.sqrt, "domain": (0, 3), "color": "c3"}], points=[(0, 0, "closed", "c3")], aria="שורש x", **small)
F["g_cbrt"] = plot(functions=[{"f": lambda x: math.copysign(abs(x) ** (1 / 3), x), "color": "c3"}], aria="שורש שלישי של x", **small)
F["g_x4"] = plot(functions=[{"f": lambda x: x ** 4, "color": "c1"}, {"f": lambda x: x * x, "color": "ink-3", "dash": True, "width": 1.5}],
                 aria="x ברביעית, ולידה x בריבוע מקווקו", **small)


def build():
    parts = sorted(glob.glob(os.path.join(HERE, "basics_src", "*.html")))
    src = "".join(open(p, encoding="utf-8").read() for p in parts)
    out = expand(src, F)
    dst = os.path.join(HERE, "..", "docs", "basics.html")
    with open(dst, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(out)
    print("wrote", os.path.normpath(dst), len(out), "bytes")


if __name__ == "__main__":
    build()
