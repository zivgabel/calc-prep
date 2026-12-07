# -*- coding: utf-8 -*-
"""Shared helpers for the exam sources (bank.py, mock1.py …).

Each source builds an Exam, adds questions with E.q(...), and calls E.save().  Every question carries a `chk`
callable that recomputes the answer with sympy (or numerically) and returns the list of option indices that are
correct; save() refuses to write the JSON unless that list is exactly [a] for every question.
The `chk` code is NOT written to the JSON – the JSON holds only what the pages need.
"""
import io, json, math, os, sys
import sympy as sp

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(HERE)
ROOT = os.path.dirname(TOOLS)
sys.path.insert(0, TOOLS)
from plot import plot  # noqa: E402  (re-exported for the sources)

x = sp.Symbol("x", real=True)
t = sp.Symbol("t", real=True)
a = sp.Symbol("a", positive=True)
oo = sp.oo
R = sp.Rational
pi = sp.pi
DNE = "dne"      # "the limit does not exist"
OTHER = "other"  # "other answer" / "can't know"


# ------------------------------------------------------------------ comparisons
def eq(u, v):
    if isinstance(u, str) or isinstance(v, str):
        return u == v
    if isinstance(u, bool) or isinstance(v, bool) or isinstance(u, tuple) or isinstance(v, tuple):
        return u == v
    if isinstance(u, sp.Set) or isinstance(v, sp.Set):
        return u == v
    u, v = sp.sympify(u), sp.sympify(v)
    if u.has(oo, -oo, sp.zoo) or v.has(oo, -oo, sp.zoo):
        return u == v
    return sp.simplify(u - v) == 0


def match(truth, vals, other=None):
    """indices i with vals[i] == truth; if none and `other` is given, [other]"""
    idx = [i for i, v in enumerate(vals) if v is not None and eq(v, truth)]
    if not idx and other is not None:
        idx = [other]
    return idx


# ------------------------------------------------------------------ limits
def lim(e, pt, d=None):
    """sympy limit; d='+'/'-' one-sided; for a finite point without d both sides must agree, else DNE."""
    def one(dd):
        try:
            r = sp.limit(e, x, pt, dd)
        except Exception:
            return DNE
        if isinstance(r, sp.AccumBounds) or r.has(sp.AccumBounds) or r is sp.nan:
            return DNE
        return sp.simplify(r)
    if d:
        return one(d)
    if pt in (oo, -oo):
        return one("-" if pt == oo else "+")
    l, r = one("-"), one("+")
    return l if (l != DNE and r != DNE and eq(l, r)) else DNE


def numlim_check(e, pt, value, side=1, ks=(1e-4, 1e-6)):
    """quick numeric sanity check of a limit (independent of sympy.limit)"""
    f = sp.lambdify(x, e, "mpmath")
    import mpmath
    mpmath.mp.dps = 40
    for k in ks:
        xv = (mpmath.mpf(1) / k) * (1 if pt == oo else -1) if pt in (oo, -oo) else mpmath.mpf(pt) + side * k
        y = f(xv)
        if value in (oo, -oo):
            assert (y > 1e3 if value == oo else y < -1e3), (e, pt, y)
        else:
            assert abs(y - float(value)) < 1e-3 * max(1, abs(float(value))), (e, pt, y, value)
    return True


# ------------------------------------------------------------------ domains / parity
def _real(e):
    try:
        val = complex(sp.N(e, 30))
    except Exception:
        return False
    return math.isfinite(val.real) and math.isfinite(val.imag) and abs(val.imag) < 1e-12


def defined(f, v):
    """f is defined (real) at v: every sub-expression must be a finite real number
    (so sqrt(-2)/sqrt(-3), which is 'real' as a complex quotient, still counts as undefined)"""
    return _real(f.subs(x, v)) and all(_real(s.subs(x, v)) for s in sp.preorder_traversal(f) if isinstance(s, sp.Expr) and not s.is_Atom)


SAMPLE = [R(k, 8) for k in range(-56, 57)] + [R(k, 3) for k in range(-12, 13)]


def dom_match(f, sets, extra=()):
    """indices of the option sets that agree with 'f is defined at p' for every sample point p"""
    pts = list(SAMPLE) + [sp.sympify(e) for e in extra]
    good = []
    truth = [(p, defined(f, p)) for p in pts]
    for i, S in enumerate(sets):
        if S is None:
            continue
        if all(bool(S.contains(p)) == d for p, d in truth):
            good.append(i)
    return good


PAR_PTS = [R(3, 10), R(7, 10), R(13, 10), R(29, 10), R(51, 10), R(1, 7), R(17, 3)]


def parity(f):
    even = odd = True
    for p in PAR_PTS:
        dp, dm = defined(f, p), defined(f, -p)
        if dp != dm:
            return "neither"
        if not dp:
            continue
        u, v = complex(sp.N(f.subs(x, p))), complex(sp.N(f.subs(x, -p)))
        even &= abs(u - v) < 1e-9
        odd &= abs(u + v) < 1e-9
    if even and odd:
        return "both"
    return "even" if even else "odd" if odd else "neither"


def always(e, lo, hi, a0=-12.0, a1=12.0, n=24001):
    """numeric: lo <= e(x) <= hi for all sampled x (tan etc. blow up between samples → False)"""
    f = sp.lambdify(x, e, "math")
    for k in range(n):
        xv = a0 + (a1 - a0) * k / (n - 1)
        try:
            y = f(xv)
        except (ValueError, ZeroDivisionError):
            continue
        if not (lo - 1e-9 <= y <= hi + 1e-9):
            return False
    return True


def same_fn(f, g, pts=None):
    pts = pts or [R(k, 4) for k in range(-20, 21)]
    for p in pts:
        u, v = defined(f, p), defined(g, p)
        if u != v:
            return False
        if u and abs(complex(sp.N(f.subs(x, p))) - complex(sp.N(g.subs(x, p)))) > 1e-9:
            return False
    return True


# ------------------------------------------------------------------ the 'two claims about ln' question type
LN_OPTS = [r"הטענה הראשונה נכונה, והטענה השנייה שגויה.", r"הטענה הראשונה שגויה, והטענה השנייה נכונה.",
           r"שתי הטענות נכונות.", r"שתי הטענות שגויות."]
LN_VALS = [(True, False), (False, True), (True, True), (False, False)]


def ln_claims(inner):
    """claim 1: ln(inner) defined for every x; claim 2: all its values are positive (numeric, dense sample)"""
    pts = [R(k, 20) for k in range(-200, 201)]
    c1 = all(defined(sp.log(inner), p) for p in pts)
    vals = [sp.N(sp.log(inner).subs(x, p)) for p in pts if defined(sp.log(inner), p)]
    c2 = all(complex(v).real > 0 for v in vals)
    return (c1, c2)


LN_Q = r"""נתונה הפונקציה \(y=\ln\left(%s\right)\). לפניך שתי טענות:
<ol class="claims"><li>הפונקציה הנתונה מוגדרת <b>לכל</b> \(x\).</li><li>ערכים של הפונקציה הנתונה (ערכים של \(y\)) <b>חיוביים בלבד</b>.</li></ol>"""


# ------------------------------------------------------------------ exam container
class Exam:
    def __init__(self, eid, title, intro, kind):
        self.d = {"id": eid, "title": title, "intro": intro, "kind": kind, "mc": []}
        self.errs = []

    def q(self, topic, guide, q, o, a, sol, why, chk, svg=None, src=None, note=None):
        n = len(self.d["mc"]) + 1
        try:
            got = chk()
        except Exception as e:  # pragma: no cover
            got = "error: %r" % e
        if got != [a]:
            self.errs.append("Q%d: answer key %r but the check found %r" % (n, a, got))
        if len(why) != len(o):
            self.errs.append("Q%d: why_not has %d entries for %d options" % (n, len(why), len(o)))
        item = {"n": n, "topic": topic, "guide": guide, "q": q.strip(), "o": o, "a": a,
                "sol": sol.strip("\n"), "why_not": [("" if i == a else w) for i, w in enumerate(why)]}
        if svg:
            item["svg"] = svg
        if src:
            item["src"] = src
        if note:
            item["note"] = note
        self.d["mc"].append(item)

    def save(self):
        if self.errs:
            print("\n".join("CHECK FAILED " + e for e in self.errs))
            sys.exit(1)
        p = os.path.join(ROOT, "exams", self.d["id"] + ".json")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with io.open(p, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(self.d, fh, ensure_ascii=False, indent=1)
        print("%s: %d questions, every key verified -> %s" % (self.d["id"], len(self.d["mc"]), p))
