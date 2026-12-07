# -*- coding: utf-8 -*-
"""Tiny macro layer for writing page sources by hand. expand(src, figs) returns final HTML.

Macros (each on its own lines in the source):

<steps>                       one derivation; every line = one step
MATH || why (Hebrew, may contain \\( inline \\))
! MATH || why                 final line (green ✓)
~ MATH || why                 a wrong step to show a trap (red ✗)
# caption text                a small heading row inside the block
</steps>
   -> <div class="steps"><div class="st"><div class="m">\\[MATH\\]</div><div class="why">why</div></div>…</div>
   A line without "||" is math with an empty reason.

<check>                       "בדקו את עצמכם" box; contains <cq> blocks
<cq>
<q>question html</q>
answer html (first <p> is shown bold – put the short answer there; then <steps> etc.)
</cq>
</check>
   -> the chemistry-site markup: div.check > div.cq > p.q (span.qn + span.qt) + details.reveal > summary + div.a

{{fig:name}}                  replaced with figs[name] (an SVG string)
"""
import re

TAG_CHECK = "בדקו את עצמכם"
TAG_SHOW = "הצגת התשובה"


def _steps(body):
    rows = []
    for raw in body.strip("\n").split("\n"):
        line = raw.strip()
        if not line:
            continue
        cls = "st"
        if line.startswith("# "):
            rows.append('<div class="cap">%s</div>' % line[2:].strip())
            continue
        if line.startswith("! "):
            cls, line = "st res", line[2:]
        elif line.startswith("~ "):
            cls, line = "st bad", line[2:]
        if "||" in line:
            m, why = line.split("||", 1)
        else:
            m, why = line, ""
        rows.append('<div class="%s"><div class="m">\\[%s\\]</div><div class="why">%s</div></div>' % (cls, m.strip(), why.strip()))
    return '<div class="steps">\n' + "\n".join(rows) + "\n</div>"


def _cq(body, n):
    m = re.search(r"<q>(.*?)</q>", body, re.S)
    if not m:
        raise ValueError("<cq> without <q>: " + body[:80])
    q = m.group(1).strip()
    a = (body[:m.start()] + body[m.end():]).strip()
    return ('<div class="cq"><p class="q"><span class="qn">%d</span><span class="qt">%s</span></p>'
            '<details class="reveal"><summary>%s</summary><div class="a">\n%s\n</div></details></div>' % (n, q, TAG_SHOW, a))


def _check(body):
    parts = re.findall(r"<cq>(.*?)</cq>", body, re.S)
    if not parts:
        raise ValueError("<check> without <cq>")
    return ('<div class="check"><span class="tag">%s</span>\n' % TAG_CHECK
            + "\n".join(_cq(p, i + 1) for i, p in enumerate(parts)) + "\n</div>")


def expand(src, figs=None):
    figs = figs or {}
    src = re.sub(r"<steps>(.*?)</steps>", lambda m: _steps(m.group(1)), src, flags=re.S)
    src = re.sub(r"<check>(.*?)</check>", lambda m: _check(m.group(1)), src, flags=re.S)

    def fig(m):
        k = m.group(1)
        if k not in figs:
            raise KeyError("missing figure: " + k)
        return figs[k]
    src = re.sub(r"\{\{fig:([\w-]+)\}\}", fig, src)
    return src
