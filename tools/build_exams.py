# -*- coding: utf-8 -*-
"""Render exams/*.json into docs/exam-<id>.html + the index docs/exams.html.

JSON format (see README):  {id, title, intro, kind: "bank"|"mock", mc: [{n, topic, guide, q, o[], a, sol, why_not[], svg?, src?, note?}]}
Strings are HTML with KaTeX \\( … \\) / \\[ … \\].  `sol` may use the <steps> macro of htmlmacros.py
(one row per line: MATH || why, "! " = final row, "# " = caption) – it is expanded here.
Inside math, raw < and > are turned into \\lt / \\gt so the HTML stays valid.
Usage: python tools/build_exams.py   (run tools/validate_exam.py first)"""
import glob, html, io, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from htmlmacros import expand  # noqa: E402

ROOT = os.path.dirname(HERE)
EXDIR = os.path.join(ROOT, "exams")
DOCS = os.path.join(ROOT, "docs")
LET = "אבגדה"
ORDER = ["bank", "mock1", "mock2", "mock3"]

MATH = re.compile(r"\\\((.*?)\\\)|\\\[(.*?)\\\]", re.S)


def fix_math(s):
    """inside \\( \\) and \\[ \\]: raw < > → \\lt \\gt (HTML-safe)"""
    def f(m):
        t = m.group(0)
        return t[:2] + t[2:-2].replace("<", r"\lt ").replace(">", r"\gt ") + t[-2:]
    return MATH.sub(f, s)


def recipes():
    """anchor -> title of the recipe, read from the guide's recipe index"""
    g = io.open(os.path.join(DOCS, "guide.html"), encoding="utf-8").read()
    box = g[g.index('id="recipes"'):]
    box = box[:box.index("</ul>")]
    return {a: t for a, t in re.findall(r'<a href="#(r-[^"]+)">(.*?)</a>', box)}


HEAD = '''<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Assistant:wght@400;500;600;700;800&family=Frank+Ruhl+Libre:wght@400;500;700;900&display=swap">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css">
<link rel="stylesheet" href="site.css">
<link rel="stylesheet" href="exam.css">
<script defer src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.js"></script>
<script defer src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/contrib/auto-render.min.js"></script>
<script defer src="site.js"></script>
<script defer src="exam.js"></script>
</head>
<body data-part="exam">
<nav class="topbar" aria-label="ניווט">
  <div class="in">
    <b>חדו"א 1 · מבחנים</b>
    <a class="pill go" href="exams.html">כל המבחנים</a>
    <a class="pill" data-part="basics" href="basics.html">רקע מאפס</a>
    <a class="pill" data-part="sets" href="guide.html">חומר הקורס</a>
    <a class="pill" data-part="lim" href="formulas.html">דף נוסחאות</a>
    <a class="pill" href="index.html">דף הבית</a>
    <button class="pill btn" id="themeBtn" type="button">מצב תצוגה</button>
  </div>
</nav>
'''

FOOT = '''<footer>
<p>הפתרונות נבדקו שלב אחרי שלב וכל מפתח תשובות נבדק גם במחשב. מצאתם משהו שנראה לא נכון? כדאי לבדוק מול סיכומי הקורס ולספר לנו.</p>
<p><a href="index.html">דף הבית</a> · <a href="basics.html">רקע מאפס</a> · <a href="guide.html">חומר הקורס</a> · <a href="formulas.html">דף נוסחאות</a> · <a href="exams.html">מבחנים</a></p>
</footer>
</body>
</html>
'''


def block(s):
    s = fix_math(s)
    return s if s.lstrip().startswith("<") else "<p>%s</p>" % s


def render(d, rec):
    eid, mc = d["id"], d["mc"]
    kicker = "חשבון דיפרנציאלי ואינטגרלי 1 · מבחן אמצע · פונקציות וגבולות"
    out = [HEAD.format(title=html.escape(d["title"]) + ' – חדו"א 1',
                       desc="שאלות אמריקאיות בפורמט של מבחן האמצע בחדו\"א 1, עם פתרון שלב אחרי שלב והסבר למה כל תשובה שגויה שגויה")]
    out.append(f'''<header class="hero xhero">
  <div class="kicker">{kicker}</div>
  <h1>{html.escape(d["title"])}</h1>
  <p class="lede">{fix_math(d["intro"])}</p>
  <p class="lede">{len(mc)} שאלות אמריקאיות, תשובה אחת נכונה בכל שאלה. מסמנים תשובה בכל שאלה ובסוף לוחצים <b>"סיום ובדיקה"</b>. ליד כל שאלה יש פתרון שלב אחרי שלב, הסבר למה כל תשובה אחרת שגויה, וקישור למתכון המתאים בחומר הקורס.</p>
  <div class="xbar">
    <button class="xbtn" type="button" data-act="print-exam">🖨 הדפסת המבחן</button>
    <button class="xbtn" type="button" data-act="print-key">🖨 הדפסת דף התשובות המנומק</button>
    <button class="xbtn ghost" type="button" data-act="reset">התחלה מחדש</button>
  </div>
  <p class="xprog" aria-live="polite"></p>
</header>
<main class="xwrap" data-exam="{eid}">''')
    for q in mc:
        n, a = q["n"], q["a"]
        opts = "".join(
            f'<li><button type="button" class="xo{" wide" if ("displaystyle" in o or "begin{cases}" in o) else ""}" data-i="{i}"><span class="L">{LET[i]}</span><span class="t">{fix_math(o)}</span></button></li>'
            for i, o in enumerate(q["o"]))
        why = "".join(f'<li><b>{LET[i]}.</b> {fix_math(w)}</li>' for i, w in enumerate(q["why_not"]) if i != a and w)
        src = f'<span class="src">בקובץ: {html.escape(q["src"])}</span>' if q.get("src") else ""
        fig = f'<figure class="xfig">{q["svg"]}</figure>' if q.get("svg") else ""
        note = f'<p class="xnote">⚠ {fix_math(q["note"])}</p>' if q.get("note") else ""
        g = q.get("guide")
        guide = (f'<p class="xguide">📘 המתכון בחומר הקורס: <a href="guide.html#{g}">{rec[g]}</a></p>' if g else "")
        out.append(f'''<article class="xq" id="q{n}" data-a="{a}">
<h3><span class="xn">{n}</span><small>{q["topic"]}</small>{src}</h3>
<div class="xstem">{block(q["q"])}</div>
{fig}
<ol class="xopts">{opts}</ol>
<details class="xsol"><summary>פתרון שלב אחרי שלב</summary><div class="xbody">
<p class="xans">התשובה הנכונה: <b>{LET[a]}</b></p>
{note}{fix_math(expand(q["sol"]))}
{('<div class="xwhy"><b>למה לא האחרות:</b><ul>' + why + '</ul></div>') if why else ''}
{guide}
</div></details>
</article>''')
    out.append('''<div class="xdone">
  <button class="xbtn big" type="button" data-act="check">סיום ובדיקה</button>
  <div class="xscore" aria-live="polite"></div>
</div>
</main>''')
    out.append(FOOT)
    return "\n".join(out)


def main():
    rec = recipes()
    exams = [json.load(io.open(f, encoding="utf-8")) for f in glob.glob(os.path.join(EXDIR, "*.json"))]
    exams = [d for d in exams if d["kind"] != "topic"]   # topic practice sets are rendered inside the guide chapters
    exams.sort(key=lambda d: ORDER.index(d["id"]) if d["id"] in ORDER else 99)
    for d in exams:
        io.open(os.path.join(DOCS, f'exam-{d["id"]}.html'), "w", encoding="utf-8", newline="\n").write(render(d, rec))

    cards = []
    for d in exams:
        topics = []
        for q in d["mc"]:
            if q["topic"] not in topics:
                topics.append(q["topic"])
        kind = "השאלות של הקורס, פתורות" if d["kind"] == "bank" else "מבחן תרגול חדש באותה רמה"
        cards.append(f'''<a class="day xcard" href="exam-{d["id"]}.html" data-exam="{d["id"]}">
  <div class="d">{kind}</div><h2>{html.escape(d["title"])}</h2>
  <p>{len(d["mc"])} שאלות אמריקאיות · פתרון שלב אחרי שלב · למה כל תשובה שגויה שגויה</p>
  <p class="xtopics">{" · ".join(fix_math(t) for t in topics)}</p>
  <p class="xlast"></p></a>''')
    idx = HEAD.replace('<script defer src="exam.js"></script>\n', "").format(
        title='מבחנים – חדו"א 1', desc='מאגר השאלות של מבחן האמצע בחדו"א 1 פתור שלב אחרי שלב, ושלושה מבחני תרגול חדשים') + f'''
<header class="hero xhero">
  <div class="kicker">חשבון דיפרנציאלי ואינטגרלי 1 · מבחן אמצע · פונקציות וגבולות</div>
  <h1>מבחנים</h1>
  <p class="lede">מבחן האמצע הוא שאלות אמריקאיות על פונקציות וגבולות. כאן יש את <b>מאגר השאלות של הקורס</b> – כל שאלה פתורה שלב אחרי שלב – ו<b>שלושה מבחני תרגול חדשים</b> של 20 שאלות, באותם נושאים ובאותה רמה, עם מספרים אחרים. כדאי להתחיל מהמאגר, ואחר כך לעשות את מבחני התרגול בתנאי מבחן.</p>
</header>
<main class="xwrap"><div class="callout tip prbox"><span class="tag">חדש: 120 שאלות תרגול</span><p>בסוף כל פרק בחומר הקורס יש עכשיו <b>"תרגול נוסף"</b>: שאלות אמריקאיות לפי נושא, מהקלה ועד רמת מבחן. לוחצים על תשובה ורואים מיד אם צדקתם, ויש פתרון שלב אחרי שלב. קפיצה ישירה לתרגול:</p><p class="prlinks"><a class="pill" href="guide.html#pr-ch1">פרק 1 · קבוצות ופונקציות יסוד</a><a class="pill" href="guide.html#pr-ch2">פרק 2 · טריגונומטריה ותחום הגדרה</a><a class="pill" href="guide.html#pr-ch3">פרק 3 · מפוצלת, מורכבת וזוגיות</a><a class="pill" href="guide.html#pr-ch4">פרק 4 · גבולות</a><a class="pill" href="guide.html#pr-ch5">פרק 5 · גבולות מפורסמים</a></p></div>
<div class="days xcards">
{"".join(cards)}
</div>
<div class="callout tip"><span class="tag">איך להתאמן</span><ul>
<li>פותרים על דף, עם שעון, בלי לפתוח פתרונות באמצע – ורק בסוף לוחצים "סיום ובדיקה".</li>
<li>קוראים את הפתרון גם בשאלות שצדקתם בהן: לפעמים צודקים מהסיבה הלא נכונה. החלק "למה לא האחרות" מראה מאיזו טעות נוצרה כל תשובה שגויה – אלה בדיוק הטעויות שהמבחן מנסה לתפוס.</li>
<li>כל טעות ← פותחים את המתכון שמקושר בסוף הפתרון <a href="guide.html#recipes">בחומר הקורס</a>, ואז מנסים שוב.</li>
<li>הסימונים והציון האחרון נשמרים בדפדפן הזה בלבד. "התחלה מחדש" מוחקת אותם.</li>
</ul></div>
</main>
<script>
document.querySelectorAll(".xcard").forEach(c=>{{try{{const r=JSON.parse(localStorage.getItem("math_exam_"+c.dataset.exam)||"null");
 if(r&&r.score!=null) c.querySelector(".xlast").textContent="ניסיון אחרון: "+r.score+" מתוך "+r.total;
 else if(r&&r.sel&&Object.values(r.sel).some(v=>v!=null)) c.querySelector(".xlast").textContent="התחלתם – עוד לא בדקתם";}}catch(e){{}}}});
</script>
''' + FOOT
    io.open(os.path.join(DOCS, "exams.html"), "w", encoding="utf-8", newline="\n").write(idx)
    print(len(exams), "exams:", ", ".join("%s (%d)" % (d["id"], len(d["mc"])) for d in exams))


if __name__ == "__main__":
    main()
