# -*- coding: utf-8 -*-
"""Render the topic practice sets (exams/p*.json, kind "topic") inside the guide chapters.

A chapter source puts  {{practice:ch1:p1,p2}}  where the section should go (before the chapter's closing </div></main>).
build_guide.py replaces it with  render("ch1", ["p1", "p2"])  before expanding the macros.
Sets whose JSON does not exist yet are skipped.  Interaction (pick an option → right / wrong) lives in site.js.
"""
import html, io, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXDIR = os.path.join(HERE, "..", "exams")
LET = "אבגדה"
sys.path.insert(0, HERE)
from htmlmacros import expand  # noqa: E402


def fix_math(s):
    """inside \\( \\) and \\[ \\]: raw < > -> \\lt \\gt (HTML-safe) – same as build_exams.fix_math"""
    def f(m):
        return m.group(0).replace("<", "\\lt ").replace(">", "\\gt ")
    return re.sub(r"\\\(.*?\\\)|\\\[.*?\\\]", f, s, flags=re.S)


def block(s):
    s = fix_math(s)
    return s if s.lstrip().startswith("<") else "<p>%s</p>" % s


def recipe_titles():
    src = io.open(os.path.join(HERE, "guide_src", "00_head.html"), encoding="utf-8").read()
    return dict(re.findall(r'<a href="#(r-[\w-]+)">(.*?)</a>', src))


def render(ch, ids):
    sets = []
    for i in ids:
        p = os.path.join(EXDIR, i + ".json")
        if os.path.exists(p):
            sets.append(json.load(io.open(p, encoding="utf-8")))
    if not sets:
        return ""
    rec = recipe_titles()
    total = sum(len(d["mc"]) for d in sets)
    out = [f'''<!-- ---------------------------------------------------------------- practice -->
<section class="topic practice" id="pr-{ch}">
<h3><span class="n">✎</span>תרגול נוסף</h3>
<p>{total} שאלות אמריקאיות על החומר של הפרק, בסגנון של המבחן, מהקלה ועד רמת מבחן. לוחצים על תשובה ורואים מיד אם צדקתם; אם טעיתם – אפשר לנסות שוב, או לפתוח את הפתרון שלב אחרי שלב. כדאי לפתור על דף לפני שלוחצים.</p>''']
    for d in sets:
        out.append(f'<h4 class="pr-set" id="pr-{d["id"]}">{html.escape(d["title"].split(":", 1)[-1].strip())}</h4>')
        if d.get("intro"):
            out.append(f'<p class="pr-intro">{fix_math(d["intro"])}</p>')
        for q in d["mc"]:
            n, a = q["n"], q["a"]
            opts = "".join(
                f'<li><button type="button" class="xo{" wide" if ("displaystyle" in o or "begin{cases}" in o) else ""}" data-i="{i}"><span class="L">{LET[i]}</span><span class="t">{fix_math(o)}</span></button></li>'
                for i, o in enumerate(q["o"]))
            why = "".join(f'<li><b>{LET[i]}.</b> {fix_math(w)}</li>' for i, w in enumerate(q["why_not"]) if i != a and w)
            fig = f'<figure class="xfig">{q["svg"]}</figure>' if q.get("svg") else ""
            note = f'<p class="xnote">⚠ {fix_math(q["note"])}</p>' if q.get("note") else ""
            g = q.get("guide")
            guide = f'<p class="xguide">📘 המתכון: <a href="#{g}">{rec.get(g, "בחומר הקורס")}</a></p>' if g else ""
            out.append(f'''<article class="pq" id="pq-{d["id"]}-{n}" data-a="{a}">
<div class="pq-h"><span class="xn">{n}</span><small>{q["topic"]}</small></div>
<div class="xstem">{block(q["q"])}</div>
{fig}
<ol class="xopts">{opts}</ol>
<p class="pq-fb" aria-live="polite"></p>
<details class="xsol"><summary>פתרון שלב אחרי שלב</summary><div class="xbody">
<p class="xans">התשובה הנכונה: <b>{LET[a]}</b></p>
{note}{fix_math(expand(q["sol"]))}
{('<div class="xwhy"><b>למה לא האחרות:</b><ul>' + why + '</ul></div>') if why else ''}
{guide}
</div></details>
</article>''')
    out.append("</section>")
    return "\n".join(out)


def inject(src):
    return re.sub(r"\{\{practice:(\w+):([\w,]+)\}\}", lambda m: render(m.group(1), m.group(2).split(",")), src)
