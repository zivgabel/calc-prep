# -*- coding: utf-8 -*-
"""Pure-Python SVG plots for the calculus site (no numpy).

Every colour is a CSS variable with a fallback (var(--c1,#1f5fae)), so the SVGs follow the site's
light/dark theme and still look fine when opened on their own.

Main entry points
-----------------
plot(...)        a coordinate plane with function curves, points, asymptotes, shaded x-intervals
numberline(...)  a horizontal number line with intervals / rays (open & closed ends), several rows
signline(...)    a number line with roots and + / − signs between them (sign chart)
unit_circle(...) the unit circle with chosen angles, their (cos, sin) points and labels

Quick example
-------------
    from plot import plot
    import math
    svg = plot(functions=[{"f": math.tan, "color": "c1", "label": "y = tan x"}],
               xrange=(-2*math.pi, 2*math.pi), yrange=(-4, 4), xticks="pi/2",
               vlines=[k*math.pi/2 for k in (-3, -1, 1, 3)])

Run `python plot.py` to write plot_demo.html next to this file.
"""
import math, hashlib, html

# ----------------------------------------------------------------------------------- helpers
COLORS = {"c1": "#1f5fae", "c2": "#c0262d", "c3": "#2f7d32", "c4": "#7a3fb0",
          "accent": "#5b3fa0", "ink": "#1b1d22", "ink-2": "#4a4f59", "ink-3": "#7b808a",
          "trap": "#c0262d", "ok": "#1d7a4f"}


def cvar(name):
    """'c1' -> 'var(--c1,#1f5fae)'. Also accepts '--c1', 'var(...)' or a literal colour."""
    if name is None:
        name = "c1"
    if name.startswith("var(") or name.startswith("#") or name in ("currentColor", "none"):
        return name
    n = name.lstrip("-")
    return "var(--%s,%s)" % (n, COLORS.get(n, "#1f5fae"))


def esc(s):
    return html.escape(str(s), quote=True)


def fmt(v):
    """number -> short string for SVG coordinates"""
    s = "%.2f" % v
    s = s.rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def fmt1(v):
    """one decimal – enough for curve vertices"""
    s = ("%.1f" % v).rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def _simplify(pts, eps):
    """Ramer–Douglas–Peucker in pixel space: drop vertices closer than eps px to the chord."""
    if len(pts) < 3:
        return pts
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        i, j = stack.pop()
        (x1, y1), (x2, y2) = pts[i], pts[j]
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy) or 1e-9
        best, bi = -1.0, -1
        for k in range(i + 1, j):
            d = abs(dy * (pts[k][0] - x1) - dx * (pts[k][1] - y1)) / L
            if d > best:
                best, bi = d, k
        if best > eps:
            keep[bi] = True
            stack += [(i, bi), (bi, j)]
    return [p for p, k in zip(pts, keep) if k]


MINUS = "−"


def num_label(v):
    """nice tick label: integers without .0, unicode minus"""
    if abs(v - round(v)) < 1e-9:
        s = str(int(round(v)))
    else:
        s = ("%.2f" % v).rstrip("0").rstrip(".")
    return s.replace("-", MINUS)


def pi_label(k, den):
    """label for k*pi/den, reduced: 0, π, −π, π/2, 3π/2, −π/4 ..."""
    if k == 0:
        return "0"
    g = math.gcd(abs(k), den)
    k, den = k // g, den // g
    sign = MINUS if k < 0 else ""
    k = abs(k)
    top = "π" if k == 1 else "%dπ" % k
    return sign + (top if den == 1 else "%s/%d" % (top, den))


def make_ticks(spec, lo, hi):
    """spec: None/'auto' (integers, thinned), a number (step), 'pi', 'pi/2', 'pi/4', 'pi/6',
    or a list of values / (value, label) pairs.  Returns [(value, label)]."""
    if spec is False or spec == "none":
        return []
    if isinstance(spec, (list, tuple)):
        out = []
        for t in spec:
            if isinstance(t, (list, tuple)):
                out.append((float(t[0]), str(t[1])))
            else:
                out.append((float(t), num_label(t)))
        return out
    if isinstance(spec, str) and spec.startswith("pi"):
        den = int(spec.split("/")[1]) if "/" in spec else 1
        step = math.pi / den
        k0, k1 = math.ceil(lo / step - 1e-9), math.floor(hi / step + 1e-9)
        return [(k * step, pi_label(k, den)) for k in range(k0, k1 + 1)]
    if spec in (None, "auto"):
        span = hi - lo
        step = 1
        for s in (1, 2, 5, 10, 20, 50, 100):
            if span / s <= 14:
                step = s
                break
    else:
        step = float(spec)
    k0, k1 = math.ceil(lo / step - 1e-9), math.floor(hi / step + 1e-9)
    return [(k * step, num_label(k * step)) for k in range(k0, k1 + 1)]


def _safe(f, x):
    try:
        y = f(x)
    except (ValueError, ZeroDivisionError, OverflowError, TypeError):
        return None
    if y is None or isinstance(y, complex):
        return None
    y = float(y)
    if math.isnan(y) or math.isinf(y):
        return None
    return y


# ----------------------------------------------------------------------------------- plot()
def plot(functions=(), xrange=(-5, 5), yrange=(-5, 5), width=420, height=300,
         points=(), vlines=(), hlines=(), shade=(), guides=(), texts=(),
         xticks="auto", yticks="auto", grid=True, axis_labels=("x", "y"),
         samples=700, aria="גרף", pad=(30, 18, 26, 22), tick_labels=True, origin_label=True):
    """Return an SVG string.

    functions: list of dicts
        f        callable x -> y (may raise / return None where undefined)
        domain   (a, b) or list of (a, b) – where to draw (default: whole xrange)
        color    'c1'..'c4', 'accent', 'trap', '--var' or '#hex'   (alias: color_var)
        label    text drawn next to the curve, e.g. 'y = x²'
        label_at (x, y) in math coordinates for the label (default: near the right end)
        anchor   'start' | 'middle' | 'end' for the label
        breaks   list of x where the curve must be cut (e.g. tan asymptotes)
        dash     True for a dashed curve
        width    stroke width
    points:  (x, y, 'open'|'closed') or (x, y, kind, color) or dict(x, y, kind, color, label, dx, dy)
    vlines / hlines: x (or y) values or dicts {x|y, label, color} – drawn dashed (asymptotes)
    guides:  [(x1, y1, x2, y2)] thin dotted helper segments (e.g. from a point to the axes)
    shade:   list of dicts {a, b, color, closed_a, closed_b, band}  – a/b may be None (=±∞).
             Shades the vertical strip a<x<b lightly and draws a thick band on the x axis with
             open/closed end dots.  Set band=False to only shade.
    texts:   [(x, y, text, opts)] free labels; opts dict: color, anchor, cls ('pl-lab' or 'pl-heb'), dx, dy
    xticks/yticks: see make_ticks();  'pi/2' gives π multiples.
    """
    x0, x1 = map(float, xrange)
    y0, y1 = map(float, yrange)
    pl, pt, pr, pb = pad  # left, top, right, bottom padding in px
    W, H = width - pl - pr, height - pt - pb
    sx = lambda x: pl + (x - x0) / (x1 - x0) * W
    sy = lambda y: pt + (y1 - y) / (y1 - y0) * H
    span = y1 - y0
    out = []
    body = []  # clipped content
    # axis positions (clamped so the axes stay visible when 0 is outside the window)
    ax_y = sy(min(max(0.0, y0), y1))
    ax_x = sx(min(max(0.0, x0), x1))
    xt = make_ticks(xticks, x0, x1)
    yt = make_ticks(yticks, y0, y1)

    # grid
    if grid:
        g = []
        for v, _ in xt:
            g.append('<line class="pl-grid" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (fmt(sx(v)), fmt(pt), fmt(sx(v)), fmt(pt + H)))
        for v, _ in yt:
            g.append('<line class="pl-grid" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (fmt(pl), fmt(sy(v)), fmt(pl + W), fmt(sy(v))))
        out.append('<g style="stroke:var(--rule,#dfdbd0)">' + "".join(g) + "</g>")

    # shaded strips
    for s in shade:
        a = s.get("a")
        b = s.get("b")
        col = cvar(s.get("color", "accent"))
        xa = sx(x0 if a is None else max(a, x0))
        xb = sx(x1 if b is None else min(b, x1))
        if s.get("strip", True):
            body.append('<rect class="pl-shade" x="%s" y="%s" width="%s" height="%s" style="fill:%s"/>' % (
                fmt(xa), fmt(pt), fmt(max(0, xb - xa)), fmt(H), col))

    # asymptotes / helper lines
    for v in vlines:
        d = v if isinstance(v, dict) else {"x": v}
        X = sx(d["x"])
        body.append('<line class="pl-asym" x1="%s" y1="%s" x2="%s" y2="%s" style="stroke:%s"/>' % (
            fmt(X), fmt(pt), fmt(X), fmt(pt + H), cvar(d.get("color", "ink-3"))))
        if d.get("label"):
            body.append('<text class="pl-lab" x="%s" y="%s" text-anchor="start" style="fill:%s">%s</text>' % (
                fmt(X + 4), fmt(pt + 14), cvar(d.get("color", "ink-2")), esc(d["label"])))
    for v in hlines:
        d = v if isinstance(v, dict) else {"y": v}
        Y = sy(d["y"])
        body.append('<line class="pl-asym" x1="%s" y1="%s" x2="%s" y2="%s" style="stroke:%s"/>' % (
            fmt(pl), fmt(Y), fmt(pl + W), fmt(Y), cvar(d.get("color", "ink-3"))))
        if d.get("label"):
            body.append('<text class="pl-lab" x="%s" y="%s" text-anchor="end" style="fill:%s">%s</text>' % (
                fmt(pl + W - 4), fmt(Y - 5), cvar(d.get("color", "ink-2")), esc(d["label"])))
    for (a1, b1, a2, b2) in guides:
        body.append('<line class="pl-guide" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (fmt(sx(a1)), fmt(sy(b1)), fmt(sx(a2)), fmt(sy(b2))))

    # curves
    labels = []
    for fn in functions:
        f = fn["f"]
        col = cvar(fn.get("color", fn.get("color_var", "c1")))
        doms = fn.get("domain") or (x0, x1)
        if not isinstance(doms[0], (list, tuple)):
            doms = [doms]
        breaks = sorted(fn.get("breaks", ()))
        segs = []
        for (a, b) in doms:
            a, b = max(float(a), x0), min(float(b), x1)
            if a >= b:
                continue
            n = max(40, int(samples * (b - a) / (x1 - x0)))
            # sub-intervals between user breaks
            cuts = [a] + [c for c in breaks if a < c < b] + [b]
            for ca, cb in zip(cuts, cuts[1:]):
                eps = (cb - ca) * 1e-6
                m = max(20, int(n * (cb - ca) / (b - a)))
                cur, prev = [], None
                for i in range(m + 1):
                    x = ca + (cb - ca) * i / m
                    if i == 0 and ca != a:
                        x += eps
                    if i == m and cb != b:
                        x -= eps
                    y = _safe(f, x)
                    if y is None and i in (0, m):  # open end (e.g. ln at 0): nudge inside
                        y = _safe(f, x + (eps if i == 0 else -eps))
                    if y is None:
                        if len(cur) > 1:
                            segs.append(cur)
                        cur, prev = [], None
                        continue
                    yc = min(max(y, y0 - span), y1 + span)  # clamp far-away values
                    if prev is not None:
                        jump_across = (prev > y1 and yc < y0) or (prev < y0 and yc > y1)
                        big_jump = abs(yc - prev) > 1.2 * span and (y0 <= prev <= y1 or y0 <= yc <= y1)
                        if jump_across or big_jump:
                            if len(cur) > 1:
                                segs.append(cur)
                            cur = []
                    cur.append((x, yc))
                    prev = yc
                if len(cur) > 1:
                    segs.append(cur)
        style = "stroke:%s" % col
        if fn.get("width"):
            style += ";stroke-width:%s" % fn["width"]
        if fn.get("dash"):
            style += ";stroke-dasharray:7 6"
        for seg in segs:
            pix = _simplify([(sx(x), sy(y)) for x, y in seg], 0.25)
            d = "M" + " L".join("%s %s" % (fmt1(X), fmt1(Y)) for X, Y in pix)
            body.append('<path class="pl-curve" d="%s" style="%s"/>' % (d, style))
        if fn.get("label"):
            if fn.get("label_at"):
                lx, ly = fn["label_at"]
                anchor = fn.get("anchor", "start")
            else:
                vis = [(x, y) for s_ in segs for (x, y) in s_ if y0 <= y <= y1]
                if not vis:
                    continue
                lx, ly = vis[-1]
                anchor = fn.get("anchor", "end")
                ly = ly + span * 0.06 if ly < y1 - span * 0.1 else ly - span * 0.08
            labels.append('<text class="pl-lab" x="%s" y="%s" text-anchor="%s" style="fill:%s">%s</text>' % (
                fmt(sx(lx)), fmt(sy(ly)), anchor, col, esc(fn["label"])))

    # axes (drawn above curves' shading, below points)
    axes = []
    axes.append('<line class="pl-axis" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (fmt(pl - 6), fmt(ax_y), fmt(pl + W + 8), fmt(ax_y)))
    axes.append('<path class="pl-arrow" d="M%s %s l-9 -4.5 v9 z"/>' % (fmt(pl + W + 14), fmt(ax_y)))
    axes.append('<line class="pl-axis" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (fmt(ax_x), fmt(pt + H + 6), fmt(ax_x), fmt(pt - 8)))
    axes.append('<path class="pl-arrow" d="M%s %s l-4.5 9 h9 z"/>' % (fmt(ax_x), fmt(pt - 14)))
    if axis_labels:
        axes.append('<text class="pl-al" x="%s" y="%s" text-anchor="end">%s</text>' % (fmt(pl + W + 12), fmt(ax_y + 18), esc(axis_labels[0])))
        axes.append('<text class="pl-al" x="%s" y="%s" text-anchor="start">%s</text>' % (fmt(ax_x + 8), fmt(pt - 4), esc(axis_labels[1])))
    for v, lab in xt:
        X = sx(v)
        axes.append('<line class="pl-tick" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (fmt(X), fmt(ax_y - 4), fmt(X), fmt(ax_y + 4)))
        if tick_labels and lab and not (abs(v) < 1e-12 and not origin_label):
            dx = -5 if abs(v) < 1e-12 else 0
            axes.append('<text class="pl-tl" x="%s" y="%s" text-anchor="middle">%s</text>' % (fmt(X + dx), fmt(ax_y + 17), esc(lab)))
    for v, lab in yt:
        if abs(v) < 1e-12:
            continue
        Y = sy(v)
        axes.append('<line class="pl-tick" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (fmt(ax_x - 4), fmt(Y), fmt(ax_x + 4), fmt(Y)))
        if tick_labels and lab:
            axes.append('<text class="pl-tl" x="%s" y="%s" text-anchor="end">%s</text>' % (fmt(ax_x - 7), fmt(Y + 4.5), esc(lab)))

    # bands on the x axis for shaded intervals
    bands = []
    for s in shade:
        if not s.get("band", True):
            continue
        a, b = s.get("a"), s.get("b")
        col = cvar(s.get("color", "accent"))
        xa = sx(x0) - 4 if a is None else sx(max(a, x0))
        xb = sx(x1) + 4 if b is None else sx(min(b, x1))
        bands.append('<line class="pl-band" x1="%s" y1="%s" x2="%s" y2="%s" style="stroke:%s"/>' % (fmt(xa), fmt(ax_y), fmt(xb), fmt(ax_y), col))
        for v, closed in ((a, s.get("closed_a", False)), (b, s.get("closed_b", False))):
            if v is None or not (x0 <= v <= x1):
                continue
            bands.append(_dot(sx(v), ax_y, closed, col, 5))

    # points
    pts = []
    for p in points:
        if isinstance(p, dict):
            d = p
        else:
            d = {"x": p[0], "y": p[1], "kind": p[2] if len(p) > 2 else "closed"}
            if len(p) > 3:
                d["color"] = p[3]
        col = cvar(d.get("color", "c1"))
        X, Y = sx(d["x"]), sy(d["y"])
        pts.append(_dot(X, Y, d.get("kind", "closed") == "closed", col, d.get("r", 4.6)))
        if d.get("label"):
            pts.append('<text class="pl-lab" x="%s" y="%s" text-anchor="%s" style="fill:%s;font-size:13px">%s</text>' % (
                fmt(X + d.get("dx", 8)), fmt(Y + d.get("dy", -8)), d.get("anchor", "start"), cvar(d.get("tcolor", "ink")), esc(d["label"])))
    for t in texts:
        x, y, s = t[0], t[1], t[2]
        o = t[3] if len(t) > 3 else {}
        pts.append('<text class="%s" x="%s" y="%s" text-anchor="%s" style="fill:%s"%s>%s</text>' % (
            o.get("cls", "pl-lab"), fmt(sx(x) + o.get("dx", 0)), fmt(sy(y) + o.get("dy", 0)), o.get("anchor", "middle"),
            cvar(o.get("color", "ink")), ' direction="rtl"' if o.get("cls") == "pl-heb" else "", esc(s)))

    content = "".join(body)
    cid = "clip" + hashlib.md5((content + str(xrange) + str(yrange) + str(width) + str(height)).encode()).hexdigest()[:8]
    svg = ['<svg class="plot" viewBox="0 0 %d %d" role="img" aria-label="%s" xmlns="http://www.w3.org/2000/svg">' % (width, height, esc(aria))]
    svg.append('<defs><clipPath id="%s"><rect x="%s" y="%s" width="%s" height="%s"/></clipPath></defs>' % (cid, fmt(pl), fmt(pt - 2), fmt(W), fmt(H + 4)))
    svg += out
    svg.append('<g clip-path="url(#%s)">%s</g>' % (cid, content))
    svg += axes + bands + labels + pts
    svg.append("</svg>")
    return "".join(svg)


def _dot(X, Y, closed, col, r=4.6):
    if closed:
        return '<circle class="pl-closed" cx="%s" cy="%s" r="%s" style="fill:%s;stroke:%s"/>' % (fmt(X), fmt(Y), fmt(r), col, col)
    return '<circle class="pl-open" cx="%s" cy="%s" r="%s" style="stroke:%s;fill:var(--card,#fff)"/>' % (fmt(X), fmt(Y), fmt(r), col)


# ----------------------------------------------------------------------------------- numberline()
def numberline(xrange=(-5, 5), segments=(), points=(), ticks="auto", width=380, row_h=28,
               marks=(), aria="ציר מספרים", tick_labels=True, labels_right=True):
    """A horizontal number line; intervals drawn as thick bars above the axis, one row each.

    segments: dicts {a, b, closed_a, closed_b, color, row, label}
              a=None means −∞ (arrow to the left), b=None means +∞ (arrow to the right).
              row 0 is closest to the axis; use several rows to show two conditions and their
              intersection.  label is drawn at the left end of the bar (LTR text, e.g. 'x < 2').
    points:   (x, 'open'|'closed'[, color]) single points on the axis
    marks:    extra tick values to label (added to ticks), e.g. [-1.5]
    """
    x0, x1 = map(float, xrange)
    rows = max([s.get("row", 0) for s in segments] + [0]) + 1 if segments else 0
    pl, pr = 22, 26
    W = width - pl - pr
    top = 14 + rows * row_h
    ax_y = top + 6
    height = int(ax_y + 30)
    sx = lambda x: pl + (x - x0) / (x1 - x0) * W
    o = ['<svg class="plot nl" viewBox="0 0 %d %d" role="img" aria-label="%s" xmlns="http://www.w3.org/2000/svg">' % (width, height, esc(aria))]
    o.append('<line class="pl-axis" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (fmt(pl - 10), fmt(ax_y), fmt(pl + W + 12), fmt(ax_y)))
    o.append('<path class="pl-arrow" d="M%s %s l-9 -4.5 v9 z"/>' % (fmt(pl + W + 18), fmt(ax_y)))
    tk = make_ticks(ticks, x0, x1)
    for m in marks:
        if isinstance(m, (list, tuple)):
            tk.append((float(m[0]), str(m[1])))
        else:
            tk.append((float(m), num_label(m)))
    seen = set()
    for v, lab in tk:
        if round(v, 9) in seen:
            continue
        seen.add(round(v, 9))
        X = sx(v)
        o.append('<line class="pl-tick" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (fmt(X), fmt(ax_y - 4), fmt(X), fmt(ax_y + 4)))
        if tick_labels:
            o.append('<text class="pl-tl" x="%s" y="%s" text-anchor="middle">%s</text>' % (fmt(X), fmt(ax_y + 19), esc(lab)))
    for s in segments:
        r = s.get("row", 0)
        y = ax_y - 12 - r * row_h
        col = cvar(s.get("color", "accent"))
        a, b = s.get("a"), s.get("b")
        xa = sx(x0) - 8 if a is None else sx(a)
        xb = sx(x1) + 8 if b is None else sx(b)
        # drop lines from the bar ends to the axis (like the course drawings)
        for v in (a, b):
            if v is not None:
                o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" style="stroke:%s;stroke-width:1.4;stroke-dasharray:3 3"/>' % (
                    fmt(sx(v)), fmt(y), fmt(sx(v)), fmt(ax_y), col))
        o.append('<line class="pl-band" x1="%s" y1="%s" x2="%s" y2="%s" style="stroke:%s"/>' % (fmt(xa), fmt(y), fmt(xb), fmt(y), col))
        if a is None:
            o.append('<path d="M%s %s l10 -6 v12 z" style="fill:%s"/>' % (fmt(xa - 8), fmt(y), col))
        if b is None:
            o.append('<path d="M%s %s l-10 -6 v12 z" style="fill:%s"/>' % (fmt(xb + 8), fmt(y), col))
        if a is not None:
            o.append(_dot(sx(a), y, s.get("closed_a", False), col, 5))
        if b is not None:
            o.append(_dot(sx(b), y, s.get("closed_b", False), col, 5))
        if s.get("label"):
            o.append('<text class="pl-lab" x="%s" y="%s" text-anchor="middle" style="fill:%s;font-size:14px">%s</text>' % (
                fmt((max(xa, pl) + min(xb, pl + W)) / 2), fmt(y - 8), col, esc(s["label"])))
    for p in points:
        col = cvar(p[2] if len(p) > 2 else "accent")
        o.append(_dot(sx(p[0]), ax_y, p[1] == "closed", col, 5))
    o.append("</svg>")
    return "".join(o)


# ----------------------------------------------------------------------------------- signline()
def signline(xrange, roots, signs, width=380, aria="טבלת סימנים על ציר", root_kinds=None, labels=None, keep=None):
    """Sign chart: roots on a line and the sign of the expression in each gap.

    roots: sorted x values (only their order matters for the drawing; they are spread evenly)
    signs: list of '+' / '-' with len(roots)+1 entries (left to right)
    root_kinds: list of 'closed' (expression = 0, allowed) / 'open' (not allowed / undefined)
    labels: tick labels for the roots (default: num_label)
    keep: list of booleans – which gaps belong to the answer (shaded band)
    """
    n = len(roots)
    pl, pr = 20, 26
    W = width - pl - pr
    ax_y = 44
    height = 76
    pos = [pl + W * (i + 1) / (n + 1) for i in range(n)]
    edges = [pl] + pos + [pl + W]
    o = ['<svg class="plot sl" viewBox="0 0 %d %d" role="img" aria-label="%s" xmlns="http://www.w3.org/2000/svg">' % (width, height, esc(aria))]
    if keep:
        for i, k in enumerate(keep):
            if k:
                o.append('<line class="pl-band" x1="%s" y1="%s" x2="%s" y2="%s" style="stroke:var(--ok,#1d7a4f)"/>' % (
                    fmt(edges[i] - (8 if i == 0 else 0)), fmt(ax_y), fmt(edges[i + 1] + (8 if i == n else 0)), fmt(ax_y)))
    o.append('<line class="pl-axis" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (fmt(pl - 10), fmt(ax_y), fmt(pl + W + 12), fmt(ax_y)))
    o.append('<path class="pl-arrow" d="M%s %s l-9 -4.5 v9 z"/>' % (fmt(pl + W + 18), fmt(ax_y)))
    for i in range(n + 1):
        s = signs[i]
        cx = (edges[i] + edges[i + 1]) / 2
        col = "var(--ok,#1d7a4f)" if s == "+" else "var(--trap,#c0262d)"
        o.append('<text class="pl-sign" x="%s" y="%s" text-anchor="middle" style="fill:%s">%s</text>' % (
            fmt(cx), fmt(ax_y - 12), col, "+" if s == "+" else MINUS))
    for i, (X, r) in enumerate(zip(pos, roots)):
        kind = (root_kinds or ["closed"] * n)[i]
        o.append(_dot(X, ax_y, kind == "closed", "var(--ink,#1b1d22)", 5))
        lab = labels[i] if labels else num_label(r)
        o.append('<text class="pl-tl" x="%s" y="%s" text-anchor="middle">%s</text>' % (fmt(X), fmt(ax_y + 21), esc(lab)))
    o.append("</svg>")
    return "".join(o)


# ----------------------------------------------------------------------------------- unit_circle()
def unit_circle(angles=(), size=360, aria="מעגל היחידה", show_coords=True, highlight=None, deg=False, quadrants=False):
    """Unit circle. angles: list of (theta_in_radians, label) or dicts {t, label, coords, color}.
    highlight: one angle (radians) drawn with its cos/sin projections and an arc."""
    c = size / 2
    R = size * 0.34
    X = lambda x: c + x * R
    Y = lambda y: c - y * R
    o = ['<svg class="plot uc" viewBox="0 0 %d %d" role="img" aria-label="%s" xmlns="http://www.w3.org/2000/svg">' % (size, size, esc(aria))]
    if quadrants:
        for (qx, qy, t) in ((1, 1, "I"), (-1, 1, "II"), (-1, -1, "III"), (1, -1, "IV")):
            o.append('<text class="pl-lab" x="%s" y="%s" text-anchor="middle" style="fill:var(--ink-3,#7b808a);font-size:16px">%s</text>' % (
                fmt(X(qx * 0.5)), fmt(Y(qy * 0.5) + 5), t))
    o.append('<line class="pl-axis" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (fmt(8), fmt(c), fmt(size - 14), fmt(c)))
    o.append('<path class="pl-arrow" d="M%s %s l-9 -4.5 v9 z"/>' % (fmt(size - 6), fmt(c)))
    o.append('<line class="pl-axis" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (fmt(c), fmt(size - 8), fmt(c), fmt(14)))
    o.append('<path class="pl-arrow" d="M%s %s l-4.5 9 h9 z"/>' % (fmt(c), fmt(6)))
    o.append('<circle cx="%s" cy="%s" r="%s" style="fill:none;stroke:var(--ink,#1b1d22);stroke-width:2"/>' % (fmt(c), fmt(c), fmt(R)))
    o.append('<text class="pl-tl" x="%s" y="%s" text-anchor="start">1</text>' % (fmt(X(1) + 4), fmt(c + 16)))
    o.append('<text class="pl-tl" x="%s" y="%s" text-anchor="end">%s1</text>' % (fmt(X(-1) - 4), fmt(c + 16), MINUS))
    o.append('<text class="pl-tl" x="%s" y="%s" text-anchor="end">1</text>' % (fmt(c - 5), fmt(Y(1) + 15)))
    o.append('<text class="pl-tl" x="%s" y="%s" text-anchor="end">%s1</text>' % (fmt(c - 5), fmt(Y(-1) - 6), MINUS))
    o.append('<text class="pl-al" x="%s" y="%s" text-anchor="end">x</text>' % (fmt(size - 8), fmt(c + 18)))
    o.append('<text class="pl-al" x="%s" y="%s" text-anchor="start">y</text>' % (fmt(c + 8), fmt(14)))
    if highlight is not None:
        t = highlight
        px, py = math.cos(t), math.sin(t)
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" style="stroke:var(--c1,#1f5fae);stroke-width:2.4"/>' % (fmt(c), fmt(c), fmt(X(px)), fmt(Y(py))))
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" style="stroke:var(--c2,#c0262d);stroke-width:3"/>' % (fmt(X(px)), fmt(c), fmt(X(px)), fmt(Y(py))))
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" style="stroke:var(--c3,#2f7d32);stroke-width:3"/>' % (fmt(c), fmt(c), fmt(X(px)), fmt(c)))
        r = R * 0.22
        large = 1 if t % (2 * math.pi) > math.pi else 0
        o.append('<path d="M%s %s A%s %s 0 %d 0 %s %s" style="fill:none;stroke:var(--accent,#5b3fa0);stroke-width:2"/>' % (
            fmt(c + r), fmt(c), fmt(r), fmt(r), large, fmt(c + r * math.cos(t)), fmt(c - r * math.sin(t))))
        o.append('<text class="pl-lab" x="%s" y="%s" text-anchor="middle" style="fill:var(--accent,#5b3fa0)">α</text>' % (
            fmt(c + r * 1.5 * math.cos(t / 2)), fmt(c - r * 1.5 * math.sin(t / 2) + 5)))
        o.append('<text class="pl-lab" x="%s" y="%s" text-anchor="middle" style="fill:var(--c3,#2f7d32)">cos α</text>' % (
            fmt(X(px / 2)), fmt(c + (18 if py >= 0 else -8))))
        o.append('<text class="pl-lab" x="%s" y="%s" text-anchor="%s" style="fill:var(--c2,#c0262d)">sin α</text>' % (
            fmt(X(px) + (6 if px >= 0 else -6)), fmt(Y(py / 2) + 5), "start" if px >= 0 else "end"))
        o.append(_dot(X(px), Y(py), True, "var(--c1,#1f5fae)", 5))
        o.append('<text class="pl-lab" x="%s" y="%s" text-anchor="%s" style="fill:var(--c1,#1f5fae);font-size:13px">(cos α, sin α)</text>' % (
            fmt(X(px) + (8 if px >= 0 else -8)), fmt(Y(py) - 10), "start" if px >= 0 else "end"))
    for a in angles:
        d = a if isinstance(a, dict) else {"t": a[0], "label": a[1]}
        t = d["t"]
        px, py = math.cos(t), math.sin(t)
        col = cvar(d.get("color", "accent"))
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" style="stroke:%s;stroke-width:1;opacity:.45"/>' % (fmt(c), fmt(c), fmt(X(px)), fmt(Y(py)), col))
        o.append(_dot(X(px), Y(py), True, col, 4.2))
        lx, ly = X(px * 1.17), Y(py * 1.17) + 5
        anchor = "middle" if abs(px) < 0.2 else ("start" if px > 0 else "end")
        o.append('<text class="pl-lab" x="%s" y="%s" text-anchor="%s" style="fill:%s;font-size:14px">%s</text>' % (
            fmt(lx), fmt(ly), anchor, col, esc(d.get("label", ""))))
        if show_coords and d.get("coords"):
            o.append('<text class="pl-tl" x="%s" y="%s" text-anchor="%s" style="font-size:11.5px">%s</text>' % (
                fmt(lx), fmt(ly + 14), anchor, esc(d["coords"])))
    o.append("</svg>")
    return "".join(o)


# ----------------------------------------------------------------------------------- demo
if __name__ == "__main__":
    import os
    tan_breaks = [k * math.pi / 2 for k in (-5, -3, -1, 1, 3, 5)]
    figs = [
        plot(functions=[{"f": lambda x: x * x - 2 * x - 8, "color": "c2", "label": "y = x² − 2x − 8"}],
             xrange=(-4, 6), yrange=(-10, 8), yticks=2, points=[(-2, 0, "closed"), (4, 0, "closed"), (1, -9, "closed", "c1")],
             vlines=[{"x": 1}]),
        plot(functions=[{"f": math.tan, "breaks": tan_breaks, "label": "y = tan x", "label_at": (0.35, 3.3)}],
             xrange=(-2 * math.pi, 2 * math.pi), yrange=(-4, 4), xticks="pi/2", width=520, vlines=tan_breaks[1:-1]),
        plot(functions=[{"f": lambda x: 1 / x, "color": "c4", "label": "y = 1/x"}], xrange=(-5, 5), yrange=(-5, 5),
             vlines=[0], hlines=[0]),
        plot(functions=[{"f": lambda x: x + 1, "domain": (-4, 1), "color": "c1"}, {"f": lambda x: 3 - x, "domain": (1, 4), "color": "c1"}],
             xrange=(-4, 4), yrange=(-2, 4), points=[(1, 2, "open"), (1, 3, "closed")],
             shade=[{"a": 1, "b": None, "closed_a": False, "color": "c3"}]),
        numberline((-3, 5), segments=[{"a": -1, "b": 2, "closed_a": True, "label": "−1 ≤ x < 2"},
                                      {"a": 3, "b": None, "row": 1, "color": "c2", "label": "x > 3"}]),
        signline((-3, 5), [-1, 2], ["+", "-", "+"], root_kinds=["closed", "open"], keep=[True, False, True]),
        unit_circle([(math.pi / 6, "π/6"), (math.pi / 2, "π/2"), (math.pi, "π")], highlight=math.pi / 3, quadrants=True),
    ]
    page = ('<!doctype html><meta charset="utf-8"><title>plot demo</title>'
            '<link rel="stylesheet" href="../docs/site.css"><body style="padding:20px">'
            + "".join("<figure>%s</figure>" % s for s in figs) + "</body>")
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "plot_demo.html")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(page)
    print("wrote", path)
