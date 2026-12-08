# -*- coding: utf-8 -*-
"""Build docs/guide.html from tools/guide_src/*.html (all files, in name order).

The sources are plain HTML plus the macros of htmlmacros.py (<steps>, <check>/<cq>, {{fig:name}}).
All figures are generated here with plot.py.  Run:  python tools/build_guide.py

Layout of guide_src/:
  00_head.html            <head>, top bar, hero (cards for all 5 chapters), recipe index
  10_ch1_sets.html        chapter 1 (data-part="sets", id="ch1")
  20_ch2_trig.html        chapter 2 (data-part="trig", id="ch2")
  30_ch3_func.html        chapter 3 (data-part="func", id="ch3")
  40_ch4_limits.html      chapter 4 (data-part="lim", id="ch4", sections s4-1 … s4-13)
  50_ch5_famous.html      chapter 5 (data-part="famous", id="ch5", sections s5-1 … s5-5)
  99_tail.html            footer
Figures for later chapters can be added to the dict F below (or in a second module imported here).
"""
import glob, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from plot import plot, numberline, signline, unit_circle, esc  # noqa: E402,F401
from htmlmacros import expand  # noqa: E402
from practice import inject as inject_practice  # noqa: E402

PI = math.pi
F = {}


def cbrt(x):
    return math.copysign(abs(x) ** (1 / 3), x)


def svg_open(w, h, aria):
    return '<svg class="plot" viewBox="0 0 %d %d" role="img" aria-label="%s" xmlns="http://www.w3.org/2000/svg">' % (w, h, esc(aria))


INK = "var(--ink,#1b1d22)"
INK2 = "var(--ink-2,#4a4f59)"
C1, C2, C3, C4 = "var(--c1,#1f5fae)", "var(--c2,#c0262d)", "var(--c3,#2f7d32)", "var(--c4,#7a3fb0)"

# ============================================================== chapter 1
F["nl_rays"] = numberline((-2, 6), segments=[
    {"a": 2, "b": None, "row": 3, "color": "c1", "label": "(2, ∞)   x > 2"},
    {"a": 2, "b": None, "closed_a": True, "row": 2, "color": "c1", "label": "[2, ∞)   x ≥ 2"},
    {"a": None, "b": 2, "row": 1, "color": "c4", "label": "(−∞, 2)   x < 2"},
    {"a": None, "b": 2, "closed_b": True, "row": 0, "color": "c4", "label": "(−∞, 2]   x ≤ 2"},
], ticks=1, row_h=30, aria="ארבע קרניים: פתוחות וסגורות, ימינה ושמאלה מ-2")

F["nl_union"] = numberline((-4, 7), segments=[
    {"a": -2, "b": 3, "closed_a": True, "row": 3, "color": "c1", "label": "A = [−2, 3)"},
    {"a": 1, "b": 5, "closed_b": True, "row": 2, "color": "c2", "label": "B = (1, 5]"},
    {"a": 1, "b": 3, "row": 1, "color": "c3", "label": "A ∩ B = (1, 3)"},
    {"a": -2, "b": 5, "closed_a": True, "closed_b": True, "row": 0, "color": "c4", "label": "A ∪ B = [−2, 5]"},
], ticks=1, row_h=30, aria="חיתוך ואיחוד של שני קטעים")

F["sys1"] = numberline((-7, 7), segments=[
    {"a": -1, "b": None, "row": 2, "color": "c1", "label": "x > −1"},
    {"a": None, "b": -4, "row": 1, "color": "c2", "label": "x < −4"},
    {"a": 4, "b": None, "row": 1, "color": "c2", "label": "x > 4"},
    {"a": 4, "b": None, "row": 0, "color": "c3", "label": "x > 4"},
], ticks=[-4, -1, 0, 4], row_h=30, aria="מערכת: x גדול ממינוס 1, וגם x קטן ממינוס 4 או גדול מ-4")

F["dbl_parab"] = plot(functions=[{"f": lambda x: x * x - 4 * x, "color": "c1", "label": "y = x² − 4x", "label_at": (5.6, 7.2), "anchor": "end"}],
                      xrange=(-2.5, 6.5), yrange=(-5, 8), width=420, height=300, yticks=[-4, -3, 5],
                      hlines=[{"y": 5, "label": "y = 5", "color": "c2"}, {"y": -3, "label": "y = −3", "color": "c2"}],
                      shade=[{"a": -1, "b": 1, "closed_a": True, "color": "c3"}, {"a": 3, "b": 5, "closed_b": True, "color": "c3"}],
                      points=[(-1, 5, "closed", "c2"), (5, 5, "closed", "c2"), (1, -3, "open", "c2"), (3, -3, "open", "c2")],
                      aria="הפרבולה x בריבוע פחות 4x בין הקווים y=-3 ו-y=5")
F["dbl_nl"] = numberline((-3, 7), segments=[
    {"a": -1, "b": 5, "closed_a": True, "closed_b": True, "row": 2, "color": "c1", "label": "−1 ≤ x ≤ 5"},
    {"a": None, "b": 1, "row": 1, "color": "c2", "label": "x < 1"},
    {"a": 3, "b": None, "row": 1, "color": "c2", "label": "x > 3"},
    {"a": -1, "b": 1, "closed_a": True, "row": 0, "color": "c3"},
    {"a": 3, "b": 5, "closed_b": True, "row": 0, "color": "c3"},
], ticks=1, row_h=30, aria="חיתוך שני התנאים של אי-השוויון הכפול")

F["line_gen"] = plot(functions=[{"f": lambda x: 2 * x + 3, "color": "c1", "label": "4x − 2y + 6 = 0  ⇔  y = 2x + 3", "label_at": (-4.7, 4.6), "anchor": "start"}],
                     xrange=(-5, 5), yrange=(-4, 6), width=420, height=280,
                     vlines=[{"x": 3, "label": "x = 3  (לא פונקציה!)", "color": "c2"}],
                     points=[{"x": 0, "y": 3, "kind": "closed", "color": "c1", "label": "(0, 3)", "dx": 8, "dy": 4},
                             {"x": -1.5, "y": 0, "kind": "closed", "color": "c1", "label": "(−1.5, 0)", "dx": 8, "dy": 16}],
                     aria="הישר y=2x+3 והישר האנכי x=3")

sm = dict(xrange=(-3, 3), yrange=(-3, 3), width=260, height=220)
F["pw_x3"] = plot(functions=[{"f": lambda x: 2 * x ** 3, "color": "c1"}], aria="2x בשלישית", **sm)
F["pw_mx3"] = plot(functions=[{"f": lambda x: -x ** 3, "color": "c2"}], aria="מינוס x בשלישית", **sm)
F["pw_x4"] = plot(functions=[{"f": lambda x: x ** 4, "color": "c1"}], aria="x ברביעית", **sm)
F["pw_mx4"] = plot(functions=[{"f": lambda x: -x ** 4, "color": "c2"}], aria="מינוס x ברביעית", **sm)
F["pw_hyp"] = plot(functions=[{"f": lambda x: 2 / x, "color": "c1"}], aria="2 חלקי x", **sm)
F["pw_mhyp"] = plot(functions=[{"f": lambda x: -2 / x, "color": "c2"}], aria="מינוס 2 חלקי x", **sm)
F["pw_inv2"] = plot(functions=[{"f": lambda x: 1 / x ** 2, "color": "c1"}], aria="1 חלקי x בריבוע", **sm)
F["pw_minv2"] = plot(functions=[{"f": lambda x: -1 / x ** 2, "color": "c2"}], aria="מינוס 1 חלקי x בריבוע", **sm)
F["rt_a"] = plot(functions=[{"f": math.sqrt, "domain": (0, 3), "color": "c1"}], points=[(0, 0, "closed", "c1")], aria="שורש x", **sm)
F["rt_b"] = plot(functions=[{"f": lambda x: -math.sqrt(x), "domain": (0, 3), "color": "c2"}], points=[(0, 0, "closed", "c2")], aria="מינוס שורש x", **sm)
F["rt_c"] = plot(functions=[{"f": lambda x: math.sqrt(-x), "domain": (-3, 0), "color": "c3"}], points=[(0, 0, "closed", "c3")], aria="שורש של מינוס x", **sm)
F["rt_d"] = plot(functions=[{"f": lambda x: -math.sqrt(-x), "domain": (-3, 0), "color": "c4"}], points=[(0, 0, "closed", "c4")], aria="מינוס שורש של מינוס x", **sm)
F["rt_e"] = plot(functions=[{"f": cbrt, "color": "c1"}], aria="שורש שלישי של x", **sm)
F["rt_f"] = plot(functions=[{"f": lambda x: abs(x) ** (2 / 3), "color": "c1"}], aria="שורש שלישי של x בריבוע", **sm)
F["ng_a"] = plot(functions=[{"f": lambda x: 1 / math.sqrt(x), "domain": (0.02, 3), "color": "c4"}], aria="1 חלקי שורש x", **sm)
F["ng_b"] = plot(functions=[{"f": lambda x: 1 / cbrt(x), "color": "c4"}], aria="1 חלקי שורש שלישי של x", **sm)
F["ng_c"] = plot(functions=[{"f": lambda x: 1 / abs(x) ** (2 / 3), "color": "c4"}], aria="1 חלקי שורש שלישי של x בריבוע", **sm)

F["hyp_ex"] = plot(functions=[{"f": lambda x: -6 / x, "color": "c2", "label": "y = −6/x", "label_at": (2.4, -4.6), "anchor": "start"}],
                   xrange=(-7, 7), yrange=(-7, 7), width=360, height=300, xticks=2, yticks=2,
                   points=[{"x": 2, "y": -3, "kind": "closed", "color": "c1", "label": "(2, −3)", "dx": 8, "dy": 14}],
                   aria="ההיפרבולה מינוס 6 חלקי x ברביעים השני והרביעי")

F["exp_fam"] = plot(functions=[
    {"f": lambda x: 2 ** x, "color": "c1", "label": "2ˣ", "label_at": (2.05, 4.3), "anchor": "end"},
    {"f": math.exp, "color": "c3", "label": "eˣ", "label_at": (1.25, 4.3), "anchor": "end"},
    {"f": lambda x: 0.5 ** x, "color": "c2", "label": "(½)ˣ", "label_at": (-2.1, 4.3), "anchor": "start"}],
    xrange=(-3, 3), yrange=(-0.8, 5), width=320, height=250, points=[(0, 1, "closed", "ink")],
    aria="פונקציות מעריכיות: 2 בחזקת x, e בחזקת x, חצי בחזקת x")
F["log_fam"] = plot(functions=[
    {"f": lambda x: math.log2(x), "domain": (0.01, 6), "color": "c1", "label": "log₂x", "label_at": (5.9, 2.9), "anchor": "end"},
    {"f": math.log, "domain": (0.01, 6), "color": "c3", "label": "ln x", "label_at": (5.9, 1.3), "anchor": "end"},
    {"f": lambda x: math.log(x, 0.5), "domain": (0.01, 6), "color": "c2", "label": "log½x", "label_at": (5.9, -2.1), "anchor": "end"}],
    xrange=(-1, 6), yrange=(-3.5, 3.5), width=320, height=250, points=[(1, 0, "closed", "ink")],
    aria="פונקציות לוגריתמיות: בסיס 2, ln, ובסיס חצי")

F["lnc"] = plot(functions=[
    {"f": lambda x: math.log(x * x + 4), "color": "c3", "label": "ln(x² + 4)", "label_at": (-3.9, 2.85), "anchor": "start"},
    {"f": lambda x: math.log(x * x + 1), "color": "c1", "label": "ln(x² + 1)", "label_at": (2.0, 0.35), "anchor": "start"},
    {"f": lambda x: math.log(x * x + 0.3), "color": "c4", "label": "ln(x² + 0.3)", "label_at": (0.55, -1.3), "anchor": "start"},
    {"f": lambda x: math.log(x * x), "color": "c2", "dash": True, "width": 1.6, "label": "ln(x²)", "label_at": (-0.45, -2.6), "anchor": "end"}],
    xrange=(-4, 4), yrange=(-3, 3.2), width=440, height=320,
    points=[{"x": 0, "y": math.log(4), "kind": "closed", "color": "c3", "label": "ln 4 ≈ 1.39", "dx": 8, "dy": -8},
            {"x": 0, "y": 0, "kind": "closed", "color": "c1"},
            {"x": 0, "y": math.log(0.3), "kind": "closed", "color": "c4", "label": "ln 0.3 ≈ −1.2", "dx": 8, "dy": 14}],
    aria="ארבעה גרפים של ln של x בריבוע ועוד קבוע")

F["range_recip"] = plot(functions=[{"f": lambda x: 1 / (x * x + 1), "color": "c1", "label": "y = 1/(x² + 1)", "label_at": (1.2, 0.85), "anchor": "start"}],
                        xrange=(-4, 4), yrange=(-0.5, 1.5), width=380, height=220, yticks=[1],
                        hlines=[{"y": 1, "color": "c3"}], points=[(0, 1, "closed", "c3")], aria="הגרף של 1 חלקי x בריבוע ועוד 1")

F["gsolve1"] = plot(functions=[{"f": lambda x: x ** 3, "color": "c1", "label": "y = x³", "label_at": (1.75, 4.2), "anchor": "end"},
                               {"f": lambda x: -2 * x + 3, "color": "c2", "label": "y = −2x + 3", "label_at": (-1.9, 6.0), "anchor": "start"}],
                    xrange=(-2.5, 2.5), yrange=(-4, 7), width=360, height=280,
                    points=[{"x": 1, "y": 1, "kind": "closed", "color": "ink", "label": "(1, 1)", "dx": 10, "dy": 4}],
                    guides=[(1, 0, 1, 1)], aria="x בשלישית והישר מינוס 2x ועוד 3 נפגשים בנקודה אחת")
F["gsolve2"] = plot(functions=[{"f": math.log, "domain": (0.01, 5.5), "color": "c1", "label": "y = ln x", "label_at": (5.4, 2.0), "anchor": "end"},
                               {"f": lambda x: x - 2, "color": "c2", "label": "y = x − 2", "label_at": (4.2, 3.0), "anchor": "end"}],
                    xrange=(-0.5, 5.5), yrange=(-3, 3.5), width=380, height=280,
                    points=[(0.1586, -1.8414, "closed", "ink"), (3.1462, 1.1462, "closed", "ink")],
                    aria="ln x והישר x פחות 2 נפגשים בשתי נקודות")
F["garea"] = plot(functions=[{"f": lambda x: x * x, "domain": (-0.2, 1.4), "color": "c1", "label": "y = x²", "label_at": (1.25, 1.55), "anchor": "end"},
                             {"f": lambda x: x, "domain": (0, 1), "color": "c2", "dash": True, "width": 1.6, "label": "y = x", "label_at": (0.45, 0.65), "anchor": "end"}],
                  xrange=(-0.3, 1.5), yrange=(-0.2, 1.7), width=320, height=260, xticks=[1], yticks=[1],
                  shade=[{"a": 0, "b": 1, "band": False, "color": "c1"}], guides=[(1, 0, 1, 1), (0, 1, 1, 1)],
                  aria="השטח מתחת לפרבולה בין 0 ל-1 קטן משטח המשולש")


# ============================================================== chapter 2
def triangle_svg():
    o = [svg_open(400, 250, "משולש ישר זווית: ניצבים a ו-b, יתר c, וזווית אלפא")]
    # right angle at C (300,210); A at (60,210); B at (300,40)
    o.append('<polygon points="60,210 300,210 300,40" style="fill:var(--trig-soft,#ddf1ee);stroke:%s;stroke-width:2.5"/>' % INK)
    o.append('<polyline points="284,210 284,194 300,194" style="fill:none;stroke:%s;stroke-width:1.6"/>' % INK)
    o.append('<path d="M 105 210 A 45 45 0 0 0 96.7 184" style="fill:none;stroke:%s;stroke-width:2.4"/>' % C2)
    o.append('<text class="pl-lab" x="114" y="198" style="fill:%s;font-size:18px;font-style:italic">α</text>' % C2)
    o.append('<text class="pl-lab" x="320" y="130" style="fill:%s;font-size:18px;font-style:italic">a</text>' % C1)
    o.append('<text class="pl-heb" x="390" y="152" text-anchor="start" direction="rtl" style="fill:%s">ניצב מול α</text>' % C1)
    o.append('<text class="pl-lab" x="180" y="236" text-anchor="middle" style="fill:%s;font-size:18px;font-style:italic">b</text>' % C3)
    o.append('<text class="pl-heb" x="290" y="236" text-anchor="start" direction="rtl" style="fill:%s">ניצב ליד α</text>' % C3)
    o.append('<text class="pl-lab" x="160" y="112" text-anchor="middle" style="fill:%s;font-size:18px;font-style:italic">c</text>' % C4)
    o.append('<text class="pl-heb" x="150" y="134" text-anchor="middle" direction="rtl" style="fill:%s">יתר</text>' % C4)
    o.append("</svg>")
    return "".join(o)


def special_triangles_svg():
    o = [svg_open(440, 220, "שני המשולשים המיוחדים: 30-60-90 עם צלעות 1, שורש 3, 2, ו-45-45-90 עם צלעות 1, 1, שורש 2")]
    # 30-60-90: right angle at (30,190), short leg up 1 -> 0.866? draw: bottom leg √3 (160px), vertical leg 1 (92px)
    o.append('<polygon points="30,190 190,190 30,98" style="fill:var(--trig-soft,#ddf1ee);stroke:%s;stroke-width:2.2"/>' % INK)
    o.append('<polyline points="30,176 44,176 44,190" style="fill:none;stroke:%s;stroke-width:1.4"/>' % INK)
    o.append('<text class="pl-lab" x="110" y="210" text-anchor="middle" style="fill:%s">√3</text>' % C3)
    o.append('<text class="pl-lab" x="18" y="148" text-anchor="middle" style="fill:%s">1</text>' % C1)
    o.append('<text class="pl-lab" x="120" y="134" text-anchor="middle" style="fill:%s">2</text>' % C4)
    o.append('<text class="pl-lab" x="150" y="184" text-anchor="middle" style="fill:%s;font-size:13px">30°</text>' % C2)
    o.append('<text class="pl-lab" x="44" y="122" text-anchor="middle" style="fill:%s;font-size:13px">60°</text>' % C2)
    # 45-45-90: right angle at (260,190), legs 110px
    o.append('<polygon points="260,190 390,190 260,60" style="fill:var(--trig-soft,#ddf1ee);stroke:%s;stroke-width:2.2"/>' % INK)
    o.append('<polyline points="260,176 274,176 274,190" style="fill:none;stroke:%s;stroke-width:1.4"/>' % INK)
    o.append('<text class="pl-lab" x="325" y="210" text-anchor="middle" style="fill:%s">1</text>' % C3)
    o.append('<text class="pl-lab" x="248" y="130" text-anchor="middle" style="fill:%s">1</text>' % C1)
    o.append('<text class="pl-lab" x="340" y="118" text-anchor="middle" style="fill:%s">√2</text>' % C4)
    o.append('<text class="pl-lab" x="356" y="184" text-anchor="middle" style="fill:%s;font-size:13px">45°</text>' % C2)
    o.append('<text class="pl-lab" x="274" y="92" text-anchor="middle" style="fill:%s;font-size:13px">45°</text>' % C2)
    o.append("</svg>")
    return "".join(o)


F["tri_def"] = triangle_svg()
F["tri_special"] = special_triangles_svg()
F["uc_neg"] = unit_circle([
    {"t": -PI / 4, "label": "−π/4", "coords": "(√2/2, −√2/2)", "color": "c2"},
    {"t": PI / 4, "label": "π/4", "coords": "(√2/2, √2/2)", "color": "c1"},
    {"t": -PI / 3, "label": "−π/3", "coords": "(1/2, −√3/2)", "color": "c4"},
], highlight=-PI / 4, quadrants=True, size=400, aria="מעגל היחידה: הזוויות מינוס פאי רבעים ופאי רבעים הן שיקוף זו של זו")

trig_x = (-2 * PI - 0.4, 2 * PI + 0.4)
F["sincos"] = plot(functions=[{"f": math.sin, "color": "c1", "label": "sin x", "label_at": (PI / 2, 1.25), "anchor": "middle"},
                              {"f": math.cos, "color": "c2", "label": "cos x", "label_at": (0, 1.25), "anchor": "end"}],
                   xrange=trig_x, yrange=(-1.6, 1.6), xticks="pi/2", yticks=[-1, 1], width=660, height=220,
                   hlines=[1, -1], aria="סינוס וקוסינוס על אותה מערכת צירים")
cot_breaks = [k * PI for k in range(-3, 4)]
F["g_cot"] = plot(functions=[{"f": lambda x: math.cos(x) / math.sin(x), "breaks": cot_breaks, "color": "c4", "label": "y = cot x", "label_at": (0.3, 3.4), "anchor": "start"}],
                  xrange=trig_x, yrange=(-4, 4), xticks="pi/2", yticks=[-2, 2], width=660, height=280,
                  vlines=[k * PI for k in (-2, -1, 1, 2)], aria="גרף הקוטנגנס")
F["g_tan2"] = plot(functions=[{"f": math.tan, "breaks": [k * PI / 2 for k in (-5, -3, -1, 1, 3, 5)], "color": "c3", "label": "y = tan x", "label_at": (0.45, 3.4), "anchor": "start"}],
                   xrange=trig_x, yrange=(-4, 4), xticks="pi/2", yticks=[-2, 2], width=660, height=280,
                   vlines=[k * PI / 2 for k in (-3, -1, 1, 3)], aria="גרף הטנגנס")
F["range3s"] = plot(functions=[{"f": lambda x: 3 * math.sin(2 * x) + 1, "color": "c1", "label": "y = 3sin2x + 1", "label_at": (PI / 4 + 0.15, 4.5), "anchor": "start"},
                               {"f": math.sin, "color": "ink-3", "dash": True, "width": 1.5, "label": "sin x", "label_at": (-PI / 2, -1.45), "anchor": "middle"}],
                    xrange=(-PI - 0.3, PI + 0.3), yrange=(-3, 5.2), xticks="pi/2", yticks=[-2, -1, 1, 4], width=560, height=280,
                    hlines=[{"y": 4, "label": "y = 4", "color": "c3"}, {"y": -2, "label": "y = −2", "color": "c3"}],
                    aria="3 סינוס 2x ועוד 1 נע בין מינוס 2 ל-4")
F["ax_sin"] = plot(functions=[{"f": math.sin, "color": "c1", "label": "sin x", "label_at": (PI / 2, 1.3), "anchor": "middle"},
                              {"f": lambda x: 0.15 * x, "color": "c2", "label": "y = 0.15x", "label_at": (9.5, 1.65), "anchor": "end"},
                              {"f": lambda x: 0, "color": "c3", "width": 2.2}],
                   xrange=(-10, 10), yrange=(-2, 2), xticks="pi", yticks=[-1, 1], width=640, height=220,
                   aria="הישר 0.15x פוגש את הסינוס רק מספר סופי של פעמים")

F["sin_restrict"] = plot(functions=[{"f": math.sin, "color": "ink-3", "dash": True, "width": 1.5},
                                    {"f": math.sin, "domain": (-PI / 2, PI / 2), "color": "c1", "width": 3.4, "label": "sin x על [−π/2, π/2]", "label_at": (0.3, 1.35), "anchor": "start"}],
                         xrange=(-2 * PI, 2 * PI), yrange=(-1.6, 1.7), xticks="pi/2", yticks=[-1, 1], width=640, height=210,
                         hlines=[{"y": 0.5, "label": "y = ½", "color": "c2"}],
                         points=[(PI / 6, 0.5, "closed", "c1"), (5 * PI / 6, 0.5, "closed", "c2"), (-7 * PI / 6, 0.5, "closed", "c2"), (-11 * PI / 6, 0.5, "closed", "c2")],
                         aria="הסינוס מקבל את הערך חצי אינסוף פעמים, אבל בקטע מינוס פאי חצי עד פאי חצי רק פעם אחת")
isz = dict(width=300, height=240)
F["g_arcsin"] = plot(functions=[{"f": math.asin, "domain": (-1, 1), "color": "c1"}], xrange=(-1.6, 1.6), yrange=(-2, 2), xticks=[-1, 1],
                     yticks="pi/2", hlines=[PI / 2, -PI / 2], points=[(-1, -PI / 2, "closed", "c1"), (1, PI / 2, "closed", "c1")], aria="arcsin", **isz)
F["g_arccos"] = plot(functions=[{"f": math.acos, "domain": (-1, 1), "color": "c2"}], xrange=(-1.6, 1.6), yrange=(-0.5, 3.6), xticks=[-1, 1],
                     yticks="pi/2", hlines=[PI], points=[(-1, PI, "closed", "c2"), (1, 0, "closed", "c2")], aria="arccos", **isz)
F["g_arctan"] = plot(functions=[{"f": math.atan, "color": "c3"}], xrange=(-6, 6), yrange=(-2, 2), xticks=2, yticks="pi/2",
                     hlines=[PI / 2, -PI / 2], aria="arctan", **isz)
F["g_arccot"] = plot(functions=[{"f": lambda x: PI / 2 - math.atan(x), "color": "c4"}], xrange=(-6, 6), yrange=(-0.5, 3.6), xticks=2,
                     yticks="pi/2", hlines=[PI], aria="arccot", **isz)

F["dom_ln"] = plot(functions=[{"f": lambda x: math.log10(x * x - 4), "color": "c1", "label": "y = log(x² − 4)", "label_at": (2.3, 1.4), "anchor": "start"},
                              {"f": lambda x: x * x - 4, "color": "ink-3", "dash": True, "width": 1.5, "label": "x² − 4", "label_at": (0, -3.5), "anchor": "middle"}],
                   xrange=(-5, 5), yrange=(-4.5, 3), width=420, height=280, vlines=[2, -2],
                   shade=[{"a": None, "b": -2, "color": "c3"}, {"a": 2, "b": None, "color": "c3"}],
                   aria="לוגריתם של x בריבוע פחות 4 מוגדר רק כש-x קטן ממינוס 2 או גדול מ-2")
F["dom1"] = numberline((-6, 7), segments=[
    {"a": -4, "b": None, "closed_a": True, "row": 2, "color": "c1", "label": "x ≥ −4"},
    {"a": None, "b": 5, "row": 1, "color": "c2", "label": "x < 5"},
    {"a": -4, "b": 5, "closed_a": True, "row": 0, "color": "c3", "label": "[−4, 5)"},
], ticks=[-4, 0, 5], row_h=30, aria="תחום ההגדרה: x בין מינוס 4 כולל ל-5 לא כולל")
F["dom2"] = numberline((-4, 4), segments=[
    {"a": -3, "b": 3, "closed_a": True, "closed_b": True, "row": 2, "color": "c1", "label": "−3 ≤ x ≤ 3"},
    {"a": -1, "b": None, "row": 1, "color": "c2", "label": "x > −1"},
    {"a": -1, "b": 3, "closed_b": True, "row": 0, "color": "c3", "label": "(−1, 3]"},
], ticks=1, row_h=30, aria="תחום ההגדרה: x בין מינוס 1 לא כולל ל-3 כולל")
F["dom_disc"] = plot(functions=[{"f": lambda x: x * x + 2 * x + 5, "color": "c1", "label": "y = x² + 2x + 5", "label_at": (-1.3, 9.5), "anchor": "end"}],
                     xrange=(-4.5, 2.5), yrange=(-1.5, 11), width=320, height=240, yticks=2,
                     points=[{"x": -1, "y": 4, "kind": "closed", "color": "c1", "label": "(−1, 4)", "dx": 8, "dy": 14}],
                     aria="פרבולה שכולה מעל ציר x")
R2 = math.sqrt(2)
F["dom_arccos"] = numberline((-3, 3), segments=[
    {"a": None, "b": -R2, "closed_b": True, "row": 2, "color": "c1"},
    {"a": R2, "b": None, "closed_a": True, "row": 2, "color": "c1", "label": "x² ≥ 2"},
    {"a": -2, "b": 2, "closed_a": True, "closed_b": True, "row": 1, "color": "c2", "label": "x² ≤ 4"},
    {"a": -2, "b": -R2, "closed_a": True, "closed_b": True, "row": 0, "color": "c3"},
    {"a": R2, "b": 2, "closed_a": True, "closed_b": True, "row": 0, "color": "c3"},
], ticks=[-2, 0, 2], marks=[(-R2, "−√2"), (R2, "√2")], row_h=30, aria="תחום ההגדרה של arccos של x בריבוע פחות 3: שני קטעים")
F["dom_arccos_g"] = plot(functions=[{"f": lambda x: math.acos(x * x - 3), "domain": [(-2, -R2), (R2, 2)], "color": "c2", "label": "y = arccos(x² − 3)", "label_at": (0, 3.4), "anchor": "middle"}],
                         xrange=(-3, 3), yrange=(-0.5, 3.8), width=360, height=230, yticks="pi/2", xticks=1,
                         points=[(-2, 0, "closed", "c2"), (2, 0, "closed", "c2"), (-R2, PI, "closed", "c2"), (R2, PI, "closed", "c2")],
                         aria="הגרף של arccos של x בריבוע פחות 3 קיים רק בשני קטעים")
F["dom_frac_a"] = signline((-3, 3), [-1, 1], ["+", "-", "+"], root_kinds=["open", "closed"], keep=[False, True, False],
                           aria="טבלת סימנים של x פחות 1 חלקי x ועוד 1")
F["dom_frac_b"] = signline((-3, 3), [-1, -1 / 3], ["+", "-", "+"], root_kinds=["open", "closed"], labels=["−1", "−1/3"], keep=[True, False, True],
                           aria="טבלת סימנים של 3x ועוד 1 חלקי x ועוד 1")
F["dom_log"] = numberline((-3, 5), segments=[
    {"a": 2, "b": None, "row": 4, "color": "c1", "label": "x > 2, x ≠ 3"},
    {"a": -2, "b": 3, "row": 3, "color": "c2", "label": "−2 < x < 3"},
    {"a": None, "b": 4, "closed_b": True, "row": 2, "color": "c4", "label": "x ≤ 4"},
    {"a": None, "b": 0, "row": 1, "color": "c1"},
    {"a": 2, "b": None, "row": 1, "color": "c1", "label": "x < 0 או x > 2"},
    {"a": 2, "b": 3, "row": 0, "color": "c3", "label": "2 < x < 3"},
], ticks=[-2, 0, 2, 3, 4], points=[(3, "open", "c1")], row_h=28, aria="חמישה תנאים והחיתוך שלהם: x בין 2 ל-3")

# ============================================================== chapter 3
F["pw_q"] = plot(functions=[{"f": lambda x: 2 ** x, "domain": (-4, 1), "color": "c1"},
                            {"f": lambda x: 4 - x, "domain": (1, 5.5), "color": "c4"}],
                 xrange=(-4, 5.5), yrange=(-1.5, 4.5), width=400, height=270,
                 points=[(1, 2, "open", "c1"), (1, 3, "closed", "c4"), (0, 1, "closed", "ink-3"), (4, 0, "closed", "ink-3")],
                 guides=[(1, 0, 1, 3)], aria="גרף מפוצל: עקומה מעריכית עד x=1 עם עיגול ריק, ומשם ישר יורד עם עיגול מלא בגובה 3")
F["pw_src"] = plot(functions=[{"f": lambda x: x, "domain": (-3, 1), "color": "c1", "label": "y = x", "label_at": (-2.2, -1.4), "anchor": "end"},
                              {"f": math.log, "domain": (1, 6), "color": "c4", "label": "y = ln x", "label_at": (4.2, 1.85), "anchor": "middle"}],
                   xrange=(-3, 6), yrange=(-3, 2.6), width=380, height=250,
                   points=[(1, 1, "closed", "c1"), (1, 0, "open", "c4")], guides=[(0, 1, 1, 1)],
                   aria="x עד 1 כולל, ואחרי 1 ln x: קפיצה ב-x=1")
F["pw_bk"] = plot(functions=[{"f": lambda x: x - 3, "domain": (-2, 2), "color": "c1", "label": "x − 3", "label_at": (-0.3, -2.6), "anchor": "end"},
                             {"f": lambda x: -(x - 3) ** 2, "domain": (2, 5.5), "color": "c4", "label": "−(x − 3)²", "label_at": (4.4, -3.6), "anchor": "start"}],
                  xrange=(-2, 5.5), yrange=(-6, 1.5), width=380, height=260,
                  points=[(2, -1, "closed", "c4"), (3, 0, "closed", "ink-3"), (0, -3, "closed", "ink-3")],
                  aria="ישר עד x=2 ומשם פרבולה בוכה; החלקים נפגשים בנקודה (2,-1)")

F["fx_shift"] = plot(functions=[{"f": lambda x: x * x - 6 * x + 2, "color": "c1", "label": "f(x) = x² − 6x + 2", "label_at": (5.4, 4.2), "anchor": "start"},
                                {"f": lambda x: x * x - 4 * x - 3, "color": "c2", "label": "f(x+1) = x² − 4x − 3", "label_at": (-0.6, 3.8), "anchor": "end"}],
                     xrange=(-2, 7.5), yrange=(-8.5, 6), width=440, height=300, yticks=2,
                     points=[{"x": 3, "y": -7, "kind": "closed", "color": "c1", "label": "(3, −7)", "dx": 8, "dy": 14},
                             {"x": 2, "y": -7, "kind": "closed", "color": "c2", "label": "(2, −7)", "dx": -8, "dy": 14, "anchor": "end"}],
                     aria="f של x ועוד 1 הוא הגרף של f מוזז יחידה אחת שמאלה")


def machine2_svg():
    o = [svg_open(520, 120, "שתי מכונות בשרשרת: x נכנס ל-g, והתוצאה נכנסת ל-f")]
    o.append('<defs><marker id="gArr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" style="fill:%s"/></marker></defs>' % INK2)
    o.append('<text class="pl-lab" x="28" y="62" text-anchor="middle" style="font-size:22px;fill:%s">x</text>' % C1)
    o.append('<line x1="44" y1="55" x2="96" y2="55" style="stroke:%s;stroke-width:2" marker-end="url(#gArr)"/>' % INK2)
    o.append('<rect x="100" y="22" width="110" height="66" rx="12" style="fill:var(--trig-soft,#ddf1ee);stroke:var(--trig,#137a6e);stroke-width:2.4"/>')
    o.append('<text class="pl-lab" x="155" y="52" text-anchor="middle" style="font-size:20px;font-style:italic;fill:var(--trig,#137a6e)">g</text>')
    o.append('<text class="pl-heb" x="155" y="76" text-anchor="middle" direction="rtl" style="fill:%s">פנימית</text>' % INK2)
    o.append('<line x1="214" y1="55" x2="296" y2="55" style="stroke:%s;stroke-width:2" marker-end="url(#gArr)"/>' % INK2)
    o.append('<text class="pl-lab" x="255" y="44" text-anchor="middle" style="font-size:15px;fill:%s">g(x)</text>' % C3)
    o.append('<rect x="300" y="22" width="110" height="66" rx="12" style="fill:var(--func-soft,#f8e3ea);stroke:var(--func,#a2365d);stroke-width:2.4"/>')
    o.append('<text class="pl-lab" x="355" y="52" text-anchor="middle" style="font-size:20px;font-style:italic;fill:var(--func,#a2365d)">f</text>')
    o.append('<text class="pl-heb" x="355" y="76" text-anchor="middle" direction="rtl" style="fill:%s">חיצונית</text>' % INK2)
    o.append('<line x1="414" y1="55" x2="440" y2="55" style="stroke:%s;stroke-width:2" marker-end="url(#gArr)"/>' % INK2)
    o.append('<text class="pl-lab" x="482" y="61" text-anchor="middle" style="font-size:17px;fill:%s">f(g(x))</text>' % C2)
    o.append('<text class="pl-lab" x="260" y="112" text-anchor="middle" style="font-size:14px;fill:%s">x = 0 → g(0) = 1 → f(1) = sin 1</text>' % INK2)
    o.append("</svg>")
    return "".join(o)


F["machine2"] = machine2_svg()

F["abs_lin"] = plot(functions=[{"f": lambda x: x - 3, "domain": (-1, 3), "color": "ink-3", "dash": True, "width": 1.5},
                               {"f": lambda x: abs(x - 3), "color": "c1", "label": "y = |x − 3|", "label_at": (5.3, 3.2), "anchor": "end"}],
                    xrange=(-1, 7), yrange=(-4, 5), width=360, height=260,
                    points=[{"x": 3, "y": 0, "kind": "closed", "color": "c1", "label": "(3, 0)", "dx": 6, "dy": 18}],
                    aria="הערך המוחלט של x פחות 3: צורת V עם קודקוד ב-(3,0)")
F["abs_quad"] = plot(functions=[{"f": lambda x: x * x - x - 6, "color": "ink-3", "dash": True, "width": 1.5, "label": "x² − x − 6", "label_at": (0.5, -7.3), "anchor": "middle"},
                                {"f": lambda x: abs(x * x - x - 6), "color": "c1", "label": "|x² − x − 6|", "label_at": (3.6, 8.2), "anchor": "start"}],
                     xrange=(-4, 5), yrange=(-8, 10), width=420, height=300, yticks=2,
                     points=[(-2, 0, "closed", "c1"), (3, 0, "closed", "c1"),
                             {"x": 0.5, "y": 6.25, "kind": "closed", "color": "c1", "label": "(0.5, 6.25)", "dx": 8, "dy": -8}],
                     aria="הערך המוחלט של פרבולה: החלק שמתחת לציר מתהפך למעלה")
F["abs_even"] = plot(functions=[{"f": lambda x: x * x - 4 * x + 3, "domain": (-4.5, 0), "color": "ink-3", "dash": True, "width": 1.5},
                                {"f": lambda x: x * x - 4 * abs(x) + 3, "color": "c4", "label": "y = x² − 4|x| + 3", "label_at": (2.2, 5.5), "anchor": "start"}],
                     xrange=(-5, 5), yrange=(-2, 7), width=420, height=280,
                     points=[(-3, 0, "closed", "c4"), (-1, 0, "closed", "c4"), (1, 0, "closed", "c4"), (3, 0, "closed", "c4"),
                             {"x": 0, "y": 3, "kind": "closed", "color": "c4", "label": "(0, 3)", "dx": 8, "dy": -6}],
                     aria="f של ערך מוחלט של x: חצי ימין משוכפל לשמאל")
F["abs_frac"] = plot(functions=[{"f": lambda x: 1 / x if x > 2 else -1 / x, "breaks": [0, 2], "color": "c2", "label": "y = |x − 2| / (x² − 2x)", "label_at": (2.4, 2.6), "anchor": "start"}],
                     xrange=(-4, 6), yrange=(-3.5, 3.5), width=420, height=280,
                     points=[{"x": 2, "y": 0.5, "kind": "open", "color": "c2", "label": "(2, ½)", "dx": 8, "dy": -8},
                             {"x": 2, "y": -0.5, "kind": "open", "color": "c2", "label": "(2, −½)", "dx": 8, "dy": 16}],
                     vlines=[0], aria="פונקציה עם ערך מוחלט בשבר: קפיצה ב-x=2 ואסימפטוטה ב-x=0")
F["abs_cube"] = plot(functions=[{"f": lambda x: x ** 3 - 1, "domain": (-2, 0), "color": "ink-3", "dash": True, "width": 1.5},
                                {"f": lambda x: abs(x) ** 3 - 1, "color": "c1", "label": "y = |x|³ − 1", "label_at": (1.25, 2.6), "anchor": "start"}],
                     xrange=(-2.2, 2.2), yrange=(-3.2, 3.2), width=320, height=240,
                     points=[(0, -1, "closed", "c1"), (-1, 0, "closed", "c1"), (1, 0, "closed", "c1")],
                     aria="x בערך מוחלט בשלישית פחות 1")

F["shift_h"] = plot(functions=[{"f": lambda x: x * x, "color": "ink-3", "label": "x²", "label_at": (-1.6, 3.5), "anchor": "end"},
                               {"f": lambda x: (x - 2) ** 2, "color": "c2", "label": "(x − 2)²", "label_at": (3.3, 3.5), "anchor": "start"},
                               {"f": lambda x: (x + 1) ** 2 - 3, "color": "c1", "label": "(x + 1)² − 3", "label_at": (-3.3, 3.4), "anchor": "end"}],
                    xrange=(-5, 5), yrange=(-4, 5), width=420, height=280,
                    points=[(0, 0, "closed", "ink-3"), (2, 0, "closed", "c2"), {"x": -1, "y": -3, "kind": "closed", "color": "c1", "label": "(−1, −3)", "dx": 8, "dy": 14}],
                    aria="הזזות של פרבולה: ימינה ב-2, ושמאלה ב-1 ולמטה ב-3")
F["shift_v"] = plot(functions=[{"f": lambda x: math.sqrt(x), "domain": (0, 6), "color": "ink-3", "label": "√x", "label_at": (5.6, 1.9), "anchor": "end"},
                               {"f": lambda x: math.sqrt(x + 3) + 4, "domain": (-3, 6), "color": "c1", "label": "√(x + 3) + 4", "label_at": (2.5, 6.9), "anchor": "start"},
                               {"f": lambda x: x ** 3 + 2, "domain": (-2.2, 1.4), "color": "c4", "label": "x³ + 2", "label_at": (-1.2, -2.5), "anchor": "end"}],
                    xrange=(-4, 6), yrange=(-4, 8), width=420, height=300, yticks=2,
                    points=[(0, 0, "closed", "ink-3"), {"x": -3, "y": 4, "kind": "closed", "color": "c1", "label": "(−3, 4)", "dx": -6, "dy": -8, "anchor": "end"},
                            {"x": 0, "y": 2, "kind": "closed", "color": "c4", "label": "(0, 2)", "dx": 8, "dy": 14}],
                    aria="הזזות: שורש x שמאלה ב-3 ולמעלה ב-4, ו-x בשלישית למעלה ב-2")
F["abs_family"] = plot(functions=[{"f": abs, "color": "ink-3", "label": "|x|", "label_at": (3.6, 3.2), "anchor": "start"},
                                  {"f": lambda x: 2 * abs(x), "color": "c1", "label": "2|x|", "label_at": (2.2, 4.6), "anchor": "start"},
                                  {"f": lambda x: -2 * abs(x) + 4, "color": "c2", "label": "−2|x| + 4", "label_at": (-2.6, -1.9), "anchor": "end"},
                                  {"f": lambda x: 0.5 * abs(x) - 2, "color": "c3", "label": "½|x| − 2", "label_at": (4.6, 0.55), "anchor": "end"}],
                       xrange=(-5, 5), yrange=(-4, 5), width=440, height=300,
                       points=[(0, 4, "closed", "c2"), (0, -2, "closed", "c3"), (-2, 0, "closed", "c2"), (2, 0, "closed", "c2")],
                       aria="משפחת הגרפים a כפול ערך מוחלט של x ועוד b")
F["abs_q"] = plot(functions=[{"f": lambda x: -1.5 * abs(x) + 3, "color": "c2"}],
                  xrange=(-4, 4), yrange=(-3.5, 4.5), width=340, height=260, axis_labels=("x", "y"),
                  points=[{"x": 0, "y": 3, "kind": "closed", "color": "c2", "label": "3", "dx": 8, "dy": -4},
                          {"x": -2, "y": 0, "kind": "closed", "color": "c2", "label": "−2", "dx": -6, "dy": -8, "anchor": "end"},
                          {"x": 2, "y": 0, "kind": "closed", "color": "c2", "label": "2", "dx": 6, "dy": -8}],
                  aria="גרף בצורת V הפוכה: קודקוד ב-(0,3), חותך את ציר x ב-מינוס 2 וב-2")

F["par_even"] = plot(functions=[{"f": lambda x: x ** 4 - 4 * x * x, "color": "c1", "label": "x⁴ − 4x²", "label_at": (1.6, 4.0), "anchor": "start"}],
                     xrange=(-3, 3), yrange=(-5, 5), width=280, height=240, vlines=[{"x": 0, "color": "c3"}],
                     points=[(-1, -3, "closed", "c2"), (1, -3, "closed", "c2")], guides=[(-1, -3, 1, -3)], aria="פונקציה זוגית: סימטריה סביב ציר y")
F["par_odd"] = plot(functions=[{"f": lambda x: x ** 3 - 4 * x, "color": "c4", "label": "x³ − 4x", "label_at": (2.15, 4.1), "anchor": "start"}],
                    xrange=(-3, 3), yrange=(-5, 5), width=280, height=240,
                    points=[(-1, 3, "closed", "c2"), (1, -3, "closed", "c2"), (0, 0, "closed", "c3")], guides=[(-1, 3, 1, -3)],
                    aria="פונקציה אי-זוגית: סימטריה סביב ראשית הצירים")
F["par_none"] = plot(functions=[{"f": lambda x: x + 2, "color": "c2", "label": "x + 2", "label_at": (0.9, 4.2), "anchor": "start"},
                                {"f": math.log, "domain": (0.02, 3), "color": "ink-3", "label": "ln x", "label_at": (2.9, 0.4), "anchor": "end"}],
                     xrange=(-3, 3), yrange=(-5, 5), width=280, height=240, aria="פונקציות חסרות זוגיות")
F["par_lnabs"] = plot(functions=[{"f": lambda x: math.log(abs(x)), "color": "c1", "label": "ln|x|", "label_at": (2.4, 1.5), "anchor": "start"}],
                      xrange=(-4, 4), yrange=(-3, 2.2), width=280, height=240, vlines=[0],
                      points=[(-1, 0, "closed", "c1"), (1, 0, "closed", "c1")], aria="ln של ערך מוחלט של x: זוגית")
F["par_sin3"] = plot(functions=[{"f": math.sin, "color": "ink-3", "dash": True, "width": 1.4, "label": "sin x", "label_at": (PI / 2, 1.28), "anchor": "middle"},
                                {"f": lambda x: math.sin(x) ** 3, "color": "c4", "label": "sin³x", "label_at": (-PI / 2, -1.35), "anchor": "middle"},
                                {"f": lambda x: math.sin(x) ** 2, "color": "c3", "label": "sin²x", "label_at": (-PI / 2, 1.28), "anchor": "middle"}],
                     xrange=(-2 * PI, 2 * PI), yrange=(-1.6, 1.6), xticks="pi/2", yticks=[-1, 1], width=640, height=210,
                     aria="sin בשלישית אי-זוגית ונשארת בין מינוס 1 ל-1, sin בריבוע זוגית ובין 0 ל-1")

# ============================================================== chapter 4 (limits)
def _e1x(x):
    if x == 0:
        return None
    t = 1 / x
    return math.exp(t) if t < 50 else None


def _q1x(x, q=0.8):
    if x == 0:
        return None
    t = 1 / x
    v = t * math.log(q)
    return math.exp(v) if v < 50 else None


F["lim_hole"] = plot(functions=[{"f": lambda x: (x * x - 9) / (x - 3) if x != 3 else None, "domain": (-1, 6), "color": "c1",
                                 "label": "y = (x² − 9)/(x − 3)", "label_at": (0.2, 7.6), "anchor": "start"}],
                     xrange=(-1, 6), yrange=(-1, 9.5), width=400, height=290, yticks=[2, 4, 6, 8], xticks=1,
                     points=[{"x": 3, "y": 6, "kind": "open", "color": "c2", "label": "(3, 6)", "dx": 10, "dy": 16}],
                     guides=[(3, 0, 3, 6), (0, 6, 3, 6)],
                     texts=[(2.0, 4.1, "x → 3⁻", {"color": "c3", "anchor": "middle"}), (4.1, 6.1, "x → 3⁺", {"color": "c4", "anchor": "middle"})],
                     aria="הישר x+3 עם חור בנקודה (3,6): הפונקציה לא מוגדרת ב-3 אבל שואפת ל-6")


def _lim_read(x):
    if x < 1:
        return x + 1
    if x == 3:
        return None
    return -(x - 3) ** 2 / 2 + 1


F["lim_read"] = plot(functions=[{"f": lambda x: x + 1, "domain": (-2.5, 1), "color": "c1"},
                                {"f": lambda x: -(x - 3) ** 2 / 2 + 1, "domain": (1, 5.5), "color": "c1"}],
                     xrange=(-2.5, 5.5), yrange=(-3, 4), width=420, height=280, xticks=1,
                     points=[(1, 2, "open", "c1"), (1, -1, "closed", "c1"), (3, 1, "open", "c1"), (3, 3, "closed", "c2")],
                     guides=[(1, -1, 1, 2), (3, 0, 3, 3), (0, 1, 3, 1)],
                     aria="גרף לקריאת גבולות: קפיצה ב-x=1 מגובה 2 לגובה מינוס 1, וחור ב-x=3 בגובה 1 עם נקודה בודדת בגובה 3")

F["lim_inv"] = plot(functions=[{"f": lambda x: 3 / (x - 2), "color": "c1", "label": "y = 3/(x − 2)", "label_at": (3.0, 4.6), "anchor": "start", "breaks": [2]}],
                    xrange=(-3, 7), yrange=(-6, 6), width=380, height=280, yticks=2,
                    vlines=[{"x": 2, "label": "x = 2"}],
                    aria="3 חלקי x פחות 2: מימין ל-2 עולה לאינסוף, משמאל יורד למינוס אינסוף")

F["lim_abs"] = plot(functions=[{"f": lambda x: 1 / (x + 2), "domain": (-1, 3), "color": "c1", "label": "1/(x + 2)", "label_at": (0.4, 1.2), "anchor": "start"},
                               {"f": lambda x: -1 / (x + 2), "domain": (-5, -1), "color": "c4", "label": "−1/(x + 2)", "label_at": (-2.6, 2.6), "anchor": "end", "breaks": [-2]}],
                    xrange=(-5, 3), yrange=(-3, 3), width=400, height=270, xticks=1,
                    vlines=[{"x": -2, "label": "x = −2"}],
                    points=[(-1, 1, "open", "c1"), (-1, -1, "open", "c4")], guides=[(-1, -1, -1, 1)],
                    aria="הגרף של ערך מוחלט של x+1 חלקי x בריבוע ועוד 3x ועוד 2: קפיצה ב-x=מינוס 1 מגובה מינוס 1 לגובה 1")

F["lim_pw3"] = plot(functions=[{"f": lambda x: x + 2, "domain": (-1, 2), "color": "c1", "label": "x + 2", "label_at": (1.1, 1.6), "anchor": "middle"},
                               {"f": lambda x: x * x - 1, "domain": (2, 4), "color": "c4", "label": "x² − 1", "label_at": (3.05, 10.2), "anchor": "end"},
                               {"f": lambda x: 3 * x + 3, "domain": (4, 5.2), "color": "c3", "label": "3x + 3", "label_at": (4.4, 17.4), "anchor": "end"}],
                    xrange=(-1, 5.5), yrange=(-1.5, 19), width=400, height=300, xticks=1, yticks=[3, 4, 15],
                    points=[(2, 4, "open", "c1"), (2, 3, "closed", "c4"), (4, 15, "closed", "c3")],
                    guides=[(2, 0, 2, 4), (4, 0, 4, 15), (0, 15, 4, 15)],
                    aria="פונקציה מפוצלת בשלושה חלקים: קפיצה ב-x=2 מגובה 4 לגובה 3, ומעבר חלק ב-x=4 בגובה 15")

F["lim_pwa"] = plot(functions=[{"f": lambda x: x + 3, "domain": (-1, 3), "color": "c1", "label": "(x² − 9)/(x − 3)", "label_at": (-0.8, 4.2), "anchor": "start"},
                               {"f": lambda x: 3 * x - 3, "domain": (3, 5), "color": "c4", "label": "3x − 3", "label_at": (4.6, 8.2), "anchor": "end"}],
                    xrange=(-1, 5.5), yrange=(-1, 12), width=380, height=270, xticks=1, yticks=[3, 6, 9],
                    points=[(3, 6, "closed", "c4")], guides=[(3, 0, 3, 6), (0, 6, 3, 6)],
                    aria="אחרי שבוחרים a=3 שני החלקים נפגשים בנקודה (3,6)")


def _rat_small(f, lab, aria, yr=(-3, 3), hl=None):
    return plot(functions=[{"f": f, "color": "c1", "label": lab, "label_at": (-0.4, yr[1] - 0.5), "anchor": "end"}],
                xrange=(-4, 4), yrange=yr, width=260, height=210, hlines=[hl] if hl is not None else [], aria=aria)


F["rat_lt"] = _rat_small(lambda x: 2 * x / (x * x + 1), "2x/(x² + 1)", "חזקת המונה קטנה: שואף ל-0", yr=(-2, 2))
F["rat_eq"] = _rat_small(lambda x: 2 * x * x / (x * x + 1), "2x²/(x² + 1)", "חזקות שוות: שואף ל-2", yr=(-1, 3), hl={"y": 2, "label": "y = 2"})
F["rat_gt"] = _rat_small(lambda x: x ** 3 / (x * x + 1), "x³/(x² + 1)", "חזקת המונה גדולה: שואף לאינסוף", yr=(-4, 4))

F["sqrt_abs"] = plot(functions=[{"f": lambda x: math.sqrt(4 * x * x + 1) / (3 * x - 2), "color": "c1", "breaks": [2 / 3],
                                 "label": "y = √(4x² + 1)/(3x − 2)", "label_at": (1.2, 2.6), "anchor": "start"}],
                     xrange=(-10, 10), yrange=(-3, 3), width=440, height=280, xticks=2, yticks=[-2, -1, 1, 2],
                     hlines=[{"y": 2 / 3, "color": "c3"}, {"y": -2 / 3, "color": "c2"}],
                     texts=[(9.6, 1.05, "y = 2/3", {"color": "c3", "anchor": "end"}), (-9.6, -1.25, "y = −2/3", {"color": "c2", "anchor": "start"})],
                     aria="שורש 4x בריבוע ועוד 1 חלקי 3x פחות 2: ב-פלוס אינסוף שואף ל-2/3 וב-מינוס אינסוף ל-מינוס 2/3")

F["inf_minus"] = plot(functions=[{"f": lambda x: math.sqrt(x * x + 8 * x) - x if x * x + 8 * x >= 0 else None, "domain": (0, 30), "color": "c1",
                                  "label": "√(x² + 8x) − x", "label_at": (18, 9), "anchor": "middle"},
                                 {"f": lambda x: math.sqrt(x * x + 8 * x) - x if x * x + 8 * x >= 0 else None, "domain": (-30, -8), "color": "c1"}],
                      xrange=(-30, 30), yrange=(-1, 40), width=440, height=280, xticks=[-20, -8, 10, 20], yticks=[4, 10, 20, 30],
                      hlines=[{"y": 4, "label": "y = 4", "color": "c3"}], points=[(0, 0, "closed", "c1"), (-8, 8, "closed", "c1")],
                      aria="שורש x בריבוע ועוד 8x פחות x: בפלוס אינסוף מתקרב ל-4, במינוס אינסוף עולה לאינסוף")

F["arc_inf"] = plot(functions=[{"f": math.atan, "color": "c1", "label": "arctan x", "label_at": (6.8, 1.05), "anchor": "end"},
                               {"f": lambda x: PI / 2 - math.atan(x), "color": "c4", "label": "arccot x", "label_at": (-6.8, 2.6), "anchor": "start"}],
                    xrange=(-7, 7), yrange=(-2, 3.6), width=440, height=270, yticks=[(-PI / 2, "−π/2"), (PI / 2, "π/2"), (PI, "π")], xticks=2,
                    hlines=[{"y": PI / 2}, {"y": -PI / 2}, {"y": PI}],
                    aria="arctan שואף ל-פאי חצי ולמינוס פאי חצי, arccot שואף ל-0 ול-פאי")

F["e1x"] = plot(functions=[{"f": _e1x, "domain": (0.02, 5), "color": "c1", "label": "y = e^(1/x)", "label_at": (0.45, 5.3), "anchor": "start"},
                           {"f": _e1x, "domain": (-5, -0.001), "color": "c1"}],
                xrange=(-5, 5), yrange=(-0.8, 6), width=380, height=260,
                hlines=[{"y": 1, "label": "y = 1"}], points=[(0, 0, "open", "c2")],
                aria="e בחזקת 1 חלקי x: מימין ל-0 עולה לאינסוף, משמאל ל-0 יורד ל-0")
F["q1x"] = plot(functions=[{"f": lambda x: _q1x(x, 0.5), "domain": (-5, -0.001), "color": "c4", "label": "y = 0.5^(1/x)", "label_at": (-0.45, 5.3), "anchor": "end"},
                           {"f": lambda x: _q1x(x, 0.5), "domain": (0.001, 5), "color": "c4"}],
                xrange=(-5, 5), yrange=(-0.8, 6), width=380, height=260,
                hlines=[{"y": 1, "label": "y = 1"}], points=[(0, 0, "open", "c2")],
                aria="חצי בחזקת 1 חלקי x: הפוך – משמאל ל-0 עולה לאינסוף, מימין ל-0 יורד ל-0")

F["sinx_inf"] = plot(functions=[{"f": lambda x: math.sin(x) / x if x else 1, "domain": (0.3, 30), "color": "c1", "label": "y = sin x / x", "label_at": (6.5, 0.62), "anchor": "start"},
                                {"f": lambda x: 1 / x, "domain": (0.8, 30), "color": "c3", "dash": True, "width": 1.5, "label": "1/x", "label_at": (2.3, 0.55), "anchor": "start"},
                                {"f": lambda x: -1 / x, "domain": (0.8, 30), "color": "c3", "dash": True, "width": 1.5, "label": "−1/x", "label_at": (2.3, -0.55), "anchor": "start"}],
                     xrange=(0, 30), yrange=(-0.8, 1.1), width=440, height=240, xticks=5, yticks=[-0.5, 0.5, 1],
                     aria="sin x חלקי x כלוא בין מינוס 1 חלקי x לבין 1 חלקי x ולכן שואף ל-0 כש-x שואף לאינסוף")

F["squeeze"] = plot(functions=[{"f": lambda x: x * x * math.sin(1 / x) if x else 0, "domain": (-1, 1), "color": "c1", "label": "x² sin(1/x)", "label_at": (0.95, -0.35), "anchor": "end"},
                               {"f": lambda x: x * x, "domain": (-1, 1), "color": "c3", "dash": True, "width": 1.6, "label": "x²", "label_at": (-0.92, 0.88), "anchor": "start"},
                               {"f": lambda x: -x * x, "domain": (-1, 1), "color": "c2", "dash": True, "width": 1.6, "label": "−x²", "label_at": (-0.92, -0.95), "anchor": "start"}],
                    xrange=(-1, 1), yrange=(-1, 1), width=400, height=280, xticks=[-1, -0.5, 0.5, 1], yticks=[-1, -0.5, 0.5, 1], samples=4000,
                    aria="x בריבוע כפול sin של 1 חלקי x כלוא בין מינוס x בריבוע לבין x בריבוע, ולכן שואף ל-0")

# ============================================================== chapter 5 (famous limits)
F["sinx_x"] = plot(functions=[{"f": lambda x: math.sin(x) / x if x else None, "domain": (-10, 10), "color": "c1", "label": "y = sin x / x", "label_at": (2.0, 0.95), "anchor": "start"}],
                   xrange=(-10, 10), yrange=(-0.45, 1.25), width=440, height=240, xticks="pi", yticks=[1],
                   points=[{"x": 0, "y": 1, "kind": "open", "color": "c2", "label": "(0, 1)", "dx": 10, "dy": -6}],
                   aria="sin x חלקי x: לא מוגדרת ב-0 אבל שואפת ל-1")
F["e_conv"] = plot(functions=[{"f": lambda x: (1 + 1 / x) ** x, "domain": (0.05, 40), "color": "c1", "label": "y = (1 + 1/x)ˣ", "label_at": (39, 2.25), "anchor": "end"}],
                   xrange=(0, 40), yrange=(0.8, 3.1), width=440, height=240, xticks=5, yticks=[1, 2, (math.e, "e")],
                   hlines=[{"y": math.e, "label": "y = e ≈ 2.718", "color": "c3"}],
                   aria="1 ועוד 1 חלקי x בחזקת x מתקרב לאט ל-e")


def build():
    parts = sorted(glob.glob(os.path.join(HERE, "guide_src", "*.html")))
    src = "".join(open(p, encoding="utf-8").read() for p in parts)
    out = expand(inject_practice(src), F)
    dst = os.path.join(HERE, "..", "docs", "guide.html")
    with open(dst, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(out)
    print("wrote", os.path.normpath(dst), len(out), "bytes,", len(parts), "source parts")


if __name__ == "__main__":
    build()
