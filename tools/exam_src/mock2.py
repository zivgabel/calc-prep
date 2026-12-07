# -*- coding: utf-8 -*-
"""Mock midterm 2.  python tools/exam_src/mock2.py → exams/mock2.json"""
from common import *

E = Exam("mock2", "מבחן תרגול 2",
         "מבחן חדש באותו מבנה כמו מאגר השאלות, עם מספרים ומלכודות אחרים. מומלץ לפתור ב-90 דקות, עם דף הנוסחאות בלבד.",
         "mock")

# 1
E.q("ערכים של sin ו-cos", "r-trig-value",
    r"ערכו של הביטוי \(\sin\frac{5\pi}{6}+\cos(-\pi)\) הוא:",
    [r"\(\frac32\)", r"\(-\frac32\)", r"\(-\frac12\)", r"\(\frac{\sqrt3}{2}-1\)"], 2,
    r"""<steps>
\frac{5\pi}{6}=\pi-\frac{\pi}{6} || הזווית ברביע השני
\sin\left(\pi-\frac{\pi}{6}\right)=\sin\frac{\pi}{6} || \(\sin(\pi-\alpha)=\sin\alpha\): ברביע השני sin חיובי
=\frac12 || ערך ממעגל היחידה (לזכור)
\cos(-\pi)=\cos\pi || cos זוגית (בדף)
=-1 || הנקודה \((-1,0)\) על מעגל היחידה
\frac12+(-1) || מחברים
! =-\frac12 || חצי פחות אחד
</steps>""",
    [r"יוצא אם כותבים \(\cos(-\pi)=1\). בזווית \(\pi\) הנקודה על המעגל היא \((-1,0)\), לכן \(\cos\pi=-1\).",
     r"יוצא אם חושבים שב-\(\frac{5\pi}{6}\) הסינוס שלילי. ברביע השני sin חיובי (רק cos שלילי).", "",
     r"יוצא אם מבלבלים \(\sin\frac{\pi}{6}=\frac12\) עם \(\cos\frac{\pi}{6}=\frac{\sqrt3}{2}\)."],
    lambda: match(sp.sin(5 * pi / 6) + sp.cos(-pi), [R(3, 2), -R(3, 2), -R(1, 2), sp.sqrt(3) / 2 - 1]))

# 2
E.q("ערכי arcsin ו-arctan", "r-arc",
    r"ערכו של הביטוי \(\arcsin\frac{\sqrt3}{2}+\arctan(-1)\) הוא:",
    [r"\(\frac{7\pi}{12}\)", r"\(\frac{\pi}{12}\)", r"\(-\frac{\pi}{12}\)", r"\(\frac{13\pi}{12}\)"], 1,
    r"""<steps>
\arcsin\frac{\sqrt3}{2}=\frac{\pi}{3} || \(\sin\frac{\pi}{3}=\frac{\sqrt3}{2}\), ו-\(\frac{\pi}{3}\) בטווח \([-\frac{\pi}{2},\frac{\pi}{2}]\)
\arctan(-1)=-\arctan1 || arctan אי-זוגית
\arctan1=\frac{\pi}{4} || \(\tan\frac{\pi}{4}=1\), בטווח \((-\frac{\pi}{2},\frac{\pi}{2})\)
\frac{\pi}{3}-\frac{\pi}{4}=\frac{4\pi}{12}-\frac{3\pi}{12} || מכנה משותף 12
! =\frac{\pi}{12} || מחסירים מונים
</steps>""",
    [r"יוצא אם שוכחים את המינוס של \(\arctan(-1)\): \(\frac{\pi}{3}+\frac{\pi}{4}=\frac{7\pi}{12}\).", "",
     r"יוצא אם כותבים \(\arcsin\frac{\sqrt3}{2}=\frac{\pi}{6}\) (מבלבלים עם \(\arcsin\frac12\)).",
     r"יוצא אם בוחרים \(\arctan(-1)=\frac{3\pi}{4}\): נכון ש-\(\tan\frac{3\pi}{4}=-1\), אבל הטווח של arctan הוא \((-\frac{\pi}{2},\frac{\pi}{2})\)."],
    lambda: match(sp.asin(sp.sqrt(3) / 2) + sp.atan(-1), [7 * pi / 12, pi / 12, -pi / 12, 13 * pi / 12]))

# 3
E.q("טענות על ln", "r-lnc", LN_Q % "1+e^x", LN_OPTS, 2,
    r"""<steps>
e^x\gt0 || e בחזקת כל מספר – חיובי (לזכור)
1+e^x\gt1 || מוסיפים 1
1+e^x\gt0 || ובוודאי חיובי → ln מוגדר לכל x: טענה 1 נכונה
\ln(1+e^x)\gt\ln1 || ln עולה, ומה שבפנים גדול מ-1
! \ln(1+e^x)\gt0 || \(\ln1=0\) → כל הערכים חיוביים: טענה 2 נכונה. התשובה: ג
</steps>""",
    [r"גם טענה 2 נכונה: \(1+e^x>1\) תמיד, ולכן ה-ln תמיד חיובי (גם אם קרוב מאוד ל-0 כש-\(x\to-\infty\)).",
     r"טענה 1 נכונה – אין x שבו \(1+e^x\le0\).", "",
     r"שתיהן נכונות – ראו את הפתרון."],
    lambda: match(ln_claims(1 + sp.exp(x)), LN_VALS))

# 4
E.q("זוגיות", "r-parity",
    r"מבין הפונקציות הבאות, <b>הפונקציה הזוגית</b> היא:",
    [r"\(y=x^3\cos x\)", r"\(y=x+\cos x\)", r"\(y=\sin x\cos x\)", r"\(y=|x|+\cos x\)"], 3,
    r"""<steps>
(-x)^3\cos(-x)=-x^3\cos x || א': \((-x)^3=-x^3\), cos זוגית → אי-זוגית
(-x)+\cos(-x)=-x+\cos x || ב': לא \(f\) ולא \(-f\) → חסרת זוגיות
\sin(-x)\cos(-x)=-\sin x\cos x || ג': אי-זוגית כפול זוגית = אי-זוגית
|-x|+\cos(-x)=|x|+\cos x || ד': \(|-x|=|x|\) ו-cos זוגית → \(f(-x)=f(x)\)
! y=|x|+\cos x || זוגית: ד
</steps>""",
    [r"\(x^3\) אי-זוגית ו-cos זוגית; המכפלה אי-זוגית.",
     r"סכום של אי-זוגית (x) וזוגית (cos) – חסר זוגיות: ב-\(x=\pi\): \(f=\pi-1\), \(f(-\pi)=-\pi-1\).",
     r"sin אי-זוגית, cos זוגית – המכפלה אי-זוגית.", ""],
    lambda: [i for i, f in enumerate([x**3 * sp.cos(x), x + sp.cos(x), sp.sin(x) * sp.cos(x), abs(x) + sp.cos(x)]) if parity(f) == "even"])

# 5
E.q("זוגיות", "r-parity",
    r"איזו מבין הפונקציות הבאות <b>חסרת זוגיות</b>?",
    [r"\(y=e^x+e^{-x}\)", r"\(y=e^x\)", r"\(y=e^x-e^{-x}\)", r"\(y=e^{x^2}\)"], 1,
    r"""<steps>
e^{-x}+e^{-(-x)}=e^{-x}+e^x || א': אותו סכום בסדר הפוך → זוגית
e^{-x}\ne e^x\ \text{and}\ e^{-x}\ne-e^x || ב' (and = וגם): למשל ב-\(x=1\): \(e^{-1}\approx0.37\), לא \(e\) ולא \(-e\)
e^{-x}-e^{x}=-\left(e^x-e^{-x}\right) || ג': \(f(-x)=-f(x)\) → אי-זוגית
e^{(-x)^2}=e^{x^2} || ד': זוגית
! y=e^x || חסרת זוגיות: ב
</steps>""",
    [r"\(f(-x)=e^{-x}+e^{x}=f(x)\) – זוגית.", "", r"\(f(-x)=e^{-x}-e^x=-f(x)\) – אי-זוגית.", r"\((-x)^2=x^2\), לכן זוגית."],
    lambda: [i for i, f in enumerate([sp.exp(x) + sp.exp(-x), sp.exp(x), sp.exp(x) - sp.exp(-x), sp.exp(x**2)]) if parity(f) == "neither"])

# 6
E.q("תחום הגדרה", "r-domain",
    r"תחום ההגדרה של הפונקציה \(f(x)=\ln\left(x^2-5x+6\right)\) הוא:",
    [r"\(2<x<3\)", r"\(x\le2\) או \(x\ge3\)", r"\(x>3\)", r"\(x<2\) או \(x>3\)"], 3,
    r"""<steps>
x^2-5x+6\gt0 || ln – מה שבפנים חיובי ממש
x^2-5x+6=(x-2)(x-3) || פירוק טרינום: שני מספרים שמכפלתם 6 וסכומם \(-5\)
x=2,\ x=3 || השורשים
a=1\gt0 || פרבולה "מחייכת": שלילית בין השורשים, חיובית מחוץ להם
! x\lt2\ \ \text{or}\ \ x\gt3 || מחוץ לשורשים, בלי השורשים עצמם (or = או)
</steps>""",
    [r"זה התחום שבו \(x^2-5x+6<0\) – בדיוק המקום שבו ln לא מוגדר.",
     r"השורשים עצמם לא שייכים: ב-\(x=2\) מקבלים \(\ln0\).",
     r"שכחו את החלק \(x<2\): גם ב-\(x=0\) מקבלים \(\ln6\), מוגדר.", ""],
    lambda: dom_match(sp.log(x**2 - 5 * x + 6),
                      [sp.Interval.open(2, 3), sp.Union(sp.Interval(-oo, 2), sp.Interval(3, oo)), sp.Interval.open(3, oo),
                       sp.Union(sp.Interval.open(-oo, 2), sp.Interval.open(3, oo))]))

# 7
E.q("תחום הגדרה", "r-domain",
    r"תחום ההגדרה של הפונקציה \(f(x)=\arcsin\frac{x}{2}+\sqrt x\) הוא:",
    [r"\(-2\le x\le2\)", r"\(0\le x\le2\)", r"\(x\ge0\)", r"\(0<x\le2\)"], 1,
    r"""<steps>
-1\le\frac x2\le1 || arcsin – רק בין \(-1\) ל-1 (לזכור)
-2\le x\le2 || כופלים ב-2
x\ge0 || שורש – לא שלילי (0 מותר: \(\sqrt0=0\))
-2\le x\le2\ \ \text{and}\ \ x\ge0 || שני האיברים יחד (and = וגם) – חיתוך
! 0\le x\le2 || החלק המשותף
</steps>""",
    [r"זה רק התנאי של arcsin – שכחו את \(\sqrt x\).", "", r"זה רק התנאי של השורש – ב-\(x=4\) מקבלים \(\arcsin2\), לא מוגדר.",
     r"\(x=0\) כן בתחום: \(\arcsin0+\sqrt0=0\). השורש מוגדר ב-0."],
    lambda: dom_match(sp.asin(x / 2) + sp.sqrt(x), [sp.Interval(-2, 2), sp.Interval(0, 2), sp.Interval(0, oo), sp.Interval.Lopen(0, 2)]))

# 8
E.q("הצבה \\(f(x+1)\\)", "r-fx1",
    r"אם \(f(x)=x^2-2x+3\), אז:",
    [r"\(f(x+1)=x^2+2\)", r"\(f(x+1)=x^2-4x+6\)", r"\(f(x+1)=x^2-2x+4\)", r"\(f(x+1)=x^2+4\)"], 0,
    r"""<steps>
f(x+1)=(x+1)^2-2(x+1)+3 || מחליפים <b>כל</b> x ב-\((x+1)\) – גם ב-\(-2x\)
(x+1)^2=x^2+2x+1 || כפל מקוצר (בדף)
-2(x+1)=-2x-2 || פתיחת סוגריים
x^2+2x+1-2x-2+3 || מחברים הכול
! =x^2+2 || \(2x-2x=0\), \(1-2+3=2\)
</steps>
<p>בדיקה: ב-\(x=0\) צריך לצאת \(f(1)=1-2+3=2\) – רק בא'.</p>""",
    ["", r"זה \(f(x-1)\): \((x-1)^2-2(x-1)+3=x^2-4x+6\).", r"זה \(f(x)+1\).",
     r"החליפו את x רק בריבוע ולא ב-\(-2x\): \((x+1)^2-2x+3=x^2+4\)."],
    lambda: match(sp.expand((x + 1)**2 - 2 * (x + 1) + 3), [x**2 + 2, x**2 - 4 * x + 6, x**2 - 2 * x + 4, x**2 + 4]))

# 9  graph a|x|+b
g9 = 3 * abs(x) - 2
svg9 = plot(functions=[{"f": lambda v: 3 * abs(v) - 2, "color": "c1"}], xrange=(-3, 3), yrange=(-3, 5), width=360, height=260,
            xticks=1, yticks=1, points=[(0, -2, "closed", "c1"), (1, 1, "closed", "c1"), (-1, 1, "closed", "c1")],
            aria="V פתוח למעלה עם קודקוד בנקודה (0,מינוס 2), עובר בנקודות (1,1) ו-(מינוס 1,1)")
OPT9 = [-3 * abs(x) - 2, 3 * abs(x) + 2, abs(x) / 3 - 2, 3 * abs(x) - 2]
E.q("גרף \\(y=a|x|+b\\)", "r-abs-line",
    r"הציור שלפניך מתאר את גרף הפונקציה:",
    [r"\(y=-3|x|-2\)", r"\(y=3|x|+2\)", r"\(y=\frac13|x|-2\)", r"\(y=3|x|-2\)"], 3,
    r"""<steps>
x=0:\ \ y=b || בקודקוד \(|0|=0\)
(0,-2)\ \Rightarrow\ b=-2 || קוראים מהגרף
x\gt0:\ \ y=ax-2 || מימין לציר y, \(|x|=x\) – ישר
a=\frac{1-(-2)}{1-0}=3 || שיפוע בין \((0,-2)\) ל-\((1,1)\)
! y=3|x|-2 || בדיקה: ב-\(x=-1\): \(3\cdot1-2=1\) ✓
</steps>""",
    [r"\(a<0\) נותן V הפוך; בציור ה-V פתוח למעלה.", r"\(b=+2\) שם את הקודקוד מעל ציר x; בציור הוא ב-\(-2\).",
     r"שיפוע \(\frac13\) הוא עלייה של 1 על כל 3 צעדים; בציור עולים 3 על כל צעד אחד (מ-\(-2\) ל-1 בין \(x=0\) ל-\(x=1\)).", ""],
    lambda: [i for i, g in enumerate(OPT9) if same_fn(g, g9)], svg=svg9)

# 10  piecewise graph
svg10 = plot(functions=[{"f": lambda v: v + 3, "domain": (-4, -1), "color": "c1"}, {"f": lambda v: v * v, "domain": (-1, 2.2), "color": "c1"}],
             xrange=(-4, 2.5), yrange=(-1, 5), width=380, height=260, xticks=1, yticks=1,
             points=[(-1, 2, "closed", "c1"), (-1, 1, "open", "c1")],
             aria="משמאל ישר עולה שמסתיים בנקודה מלאה (מינוס 1,2); מימין פרבולה שמתחילה בעיגול ריק (מינוס 1,1)")
f10 = sp.Piecewise((x + 3, x <= -1), (x**2, True))
OPT10 = [sp.Piecewise((x + 3, x < -1), (x**2, True)), sp.Piecewise((x + 3, x <= -1), (x**2, True)),
         sp.Piecewise((x + 3, x <= -1), (x**2 + 1, True)), sp.Piecewise((3 - x, x <= -1), (x**2, True))]
E.q("גרף של פונקציה מפוצלת", "r-piecewise-graph",
    r"הציור שלפניך מתאר פונקציה:",
    [r"\(f(x)=\begin{cases}x+3, &amp; x<-1\\ x^2, &amp; x\ge-1\end{cases}\)",
     r"\(f(x)=\begin{cases}x+3, &amp; x\le-1\\ x^2, &amp; x>-1\end{cases}\)",
     r"\(f(x)=\begin{cases}x+3, &amp; x\le-1\\ x^2+1, &amp; x>-1\end{cases}\)",
     r"\(f(x)=\begin{cases}3-x, &amp; x\le-1\\ x^2, &amp; x>-1\end{cases}\)"], 1,
    r"""<steps>
(-3,0),\ (-1,2) || החלק השמאלי ישר עולה, שעובר בשתי הנקודות האלה
m=\frac{2-0}{-1-(-3)}=1 || שיפוע: הפרש גבהים חלקי הפרש x
y=x+3 || ישר עם שיפוע 1 שעובר ב-\((-3,0)\)
x+3,\ \ x\le-1 || עיגול מלא בקצה – הנקודה שייכת לחלק השמאלי
y=x^2 || החלק הימני – פרבולה שהקודקוד שלה בראשית
x^2,\ \ x\gt-1 || \((-1)^2=1\), עיגול ריק – לא שייך לחלק הימני
! f(-1)=-1+3=2 || בדיקה: הערך ב-\(-1\) הוא 2 – מתאים לב'
</steps>""",
    [r"כאן \(f(-1)=(-1)^2=1\): העיגול המלא היה בגובה 1 – הפוך מהציור.", "",
     r"\(x^2+1\) מתחיל בגובה 2 ב-\(x=-1\) ועובר ב-\((0,1)\); בציור הפרבולה עוברת בראשית.",
     r"\(3-x\) הוא ישר יורד (ובנוסף \(3-(-1)=4\)); בציור הישר עולה."],
    lambda: [i for i, g in enumerate(OPT10) if same_fn(g, f10)], svg=svg10)

# 11
E.q("טווח של פונקציה טריגונומטרית", "r-trig-range",
    r"מבין ארבע הטענות הבאות, מצא את הטענה <b>הנכונה</b>.",
    [r"\(0\le1-2\sin x\le2\)", r"\(-1\le\cos3x+1\le1\)", r"\(1\le2+\tan x\le3\)", r"\(-1\le1-2\sin x\le3\)"], 3,
    r"""<steps>
-1\le\sin x\le1 || sin בין \(-1\) ל-1
2\ge-2\sin x\ge-2 || כופלים ב-\((-2)\): הכיוונים מתהפכים
-2\le-2\sin x\le2 || מסדרים מהקטן לגדול
1-2\le1-2\sin x\le1+2 || מוסיפים 1
! -1\le1-2\sin x\le3 || טענה ד' נכונה
0\le\cos3x+1\le2 || ב': הטווח האמיתי – מ-0 עד 2
-\infty\lt2+\tan x\lt\infty || ג': tan לא חסומה
</steps>""",
    [r"שכחו לכפול ב-2: הטווח של \(1-2\sin x\) הוא \([-1,3]\) (למשל \(x=\frac{\pi}{2}\) נותן \(-1\)).",
     r"\(\cos3x+1\) נע בין 0 ל-2 – למשל ב-\(x=0\) הוא 2.", r"tan לא חסומה: \(\tan x=5\) נותן 7.", ""],
    lambda: [i for i, (e, lo, hi) in enumerate([(1 - 2 * sp.sin(x), 0, 2), (sp.cos(3 * x) + 1, -1, 1), (2 + sp.tan(x), 1, 3),
                                                (1 - 2 * sp.sin(x), -1, 3)]) if always(e, lo, hi)])

# 12
E.q("גבול רציונלי באינסוף", "r-rational-inf",
    r"ערכו של הגבול \(\displaystyle\lim_{x\to\infty}\frac{2x^2+1}{x^3-4}\) הוא:",
    [r"\(2\)", r"\(\infty\)", r"\(0\)", r"\(-\frac14\)", "תשובה אחרת."], 2,
    r"""<steps>
\frac{2x^2+1}{x^3-4}=\frac{x^2\left(2+\frac1{x^2}\right)}{x^3\left(1-\frac4{x^3}\right)} || מוציאים מכל ביטוי את החזקה הגבוהה שלו
=\frac1x\cdot\frac{2+\frac1{x^2}}{1-\frac4{x^3}} || \(\frac{x^2}{x^3}=\frac1x\)
\frac{2+0}{1-0}=2,\ \ \frac1x\to0 || כל חלק לחוד
! 0\cdot2=0 || חזקת המכנה גדולה יותר → 0
</steps>""",
    [r"2 הוא יחס המקדמים המובילים – נכון רק כשהחזקות שוות. כאן 2 במונה ו-3 במכנה.",
     r"הפוך: אינסוף מתקבל כשחזקת ה<b>מונה</b> גדולה יותר.", "",
     r"\(\frac{1}{-4}\) הוא הערך ב-\(x=0\) (הצבה של המספרים החופשיים), לא באינסוף.", r"0 ברשימה."],
    lambda: match(lim((2 * x**2 + 1) / (x**3 - 4), oo), [2, oo, 0, -R(1, 4), None], other=4))

# 13
E.q("שורש ב-\\(-\\infty\\)", "r-sqrt-inf",
    r"ערכו של הגבול \(\displaystyle\lim_{x\to-\infty}\frac{3x-1}{\sqrt{x^2+5}+2x}\) הוא:",
    [r"\(3\)", r"\(1\)", r"\(\frac32\)", r"\(0\)"], 0,
    r"""<steps>
\sqrt{x^2+5}=\sqrt{x^2\left(1+\frac5{x^2}\right)} || מוציאים \(x^2\) כגורם משותף בתוך השורש
=\sqrt{x^2}\cdot\sqrt{1+\frac5{x^2}} || שורש של מכפלה = מכפלת שורשים
=-x\sqrt{1+\frac5{x^2}} || x שלילי: \(\sqrt{x^2}=|x|=-x\) (לזכור!)
\sqrt{x^2+5}+2x=-x\sqrt{1+\frac5{x^2}}+2x || מציבים במכנה
=x\left(2-\sqrt{1+\frac5{x^2}}\right) || גורם משותף x
3x-1=x\left(3-\frac1x\right) || מוציאים x במונה
\frac{x\left(3-\frac1x\right)}{x\left(2-\sqrt{1+\frac5{x^2}}\right)}=\frac{3-\frac1x}{2-\sqrt{1+\frac5{x^2}}} || מצמצמים x
\to\frac{3-0}{2-\sqrt1} || \(\frac1x\to0,\ \frac5{x^2}\to0\)
! =\frac31=3 || \(2-1=1\)
</steps>""",
    ["", r"זה מה שיוצא עם \(\sqrt{x^2}=x\): המכנה נהיה \(x(1+2)=3x\) ו-\(\frac{3x}{3x}=1\). ב-\(-\infty\) צריך \(-x\).",
     r"יוצא אם מתעלמים מהשורש: \(\frac{3x}{2x}\). אבל השורש בגודל \(|x|\) – אותו סדר גודל, ואסור לזרוק אותו.",
     r"'יש \(x^2\) במכנה ולכן המכנה גדל מהר יותר' – אבל \(\sqrt{x^2}\) הוא מחזקה 1, כמו המונה."],
    lambda: match(lim((3 * x - 1) / (sp.sqrt(x**2 + 5) + 2 * x), -oo), [3, 1, R(3, 2), 0]))

# 14
E.q("\\(\\infty-\\infty\\) עם שורש", "r-inf-minus",
    r"ערכו של הגבול \(\displaystyle\lim_{x\to-\infty}\left(\sqrt{x^2-4x}+x\right)\) הוא:",
    [r"\(-2\)", r"\(0\)", r"\(2\)", r"\(-\infty\)"], 2,
    r"""<steps>
\sqrt{x^2-4x}\to+\infty,\ \ x\to-\infty || \(\infty-\infty\) (השורש חיובי ענק, x שלילי ענק) → צמוד
\frac{\left(\sqrt{x^2-4x}+x\right)\left(\sqrt{x^2-4x}-x\right)}{\sqrt{x^2-4x}-x} || כופלים ומחלקים בצמוד
=\frac{x^2-4x-x^2}{\sqrt{x^2-4x}-x}=\frac{-4x}{\sqrt{x^2-4x}-x} || \((p+q)(p-q)=p^2-q^2\)
\sqrt{x^2-4x}=\sqrt{x^2\left(1-\frac4x\right)} || מוציאים \(x^2\) כגורם משותף בתוך השורש
=-x\sqrt{1-\frac4x} || x שלילי, לכן \(\sqrt{x^2}=|x|=-x\)
\frac{-4x}{\sqrt{x^2-4x}-x}=\frac{-4x}{-x\sqrt{1-\frac4x}-x} || מציבים במכנה
=\frac{-4x}{-x\left(\sqrt{1-\frac4x}+1\right)} || גורם משותף \(-x\) במכנה
=\frac{4}{\sqrt{1-\frac4x}+1} || מצמצמים \(-x\): \(\frac{-4x}{-x}=4\)
! \to\frac{4}{1+1}=2 || \(\frac4x\to0\)
</steps>
<p>דרך קצרה: מציבים \(x=-t\) (\(t\to+\infty\)) ומקבלים \(\sqrt{t^2+4t}-t\to\frac42=2\).</p>""",
    [r"יוצא מהקיצור '\(\frac b2\)' של \(+\infty\) עם \(b=-4\). ב-\(-\infty\) הסימן מתהפך – בדקו עם ההצבה \(x=-t\).",
     r"'השורש ו-x מבטלים זה את זה' – הם כמעט מבטלים, אבל ההפרש שואף ל-2, לא ל-0.", "",
     r"זה מה שיוצא אם כותבים \(\sqrt{x^2-4x}\approx x\) ואז \(x+x=2x\to-\infty\). ב-\(-\infty\) השורש הוא בערך \(-x\), חיובי."],
    lambda: match(lim(sp.sqrt(x**2 - 4 * x) + x, -oo), [-2, 0, 2, -oo]))

# 15
F15 = 1 / (1 + sp.exp(1 / x))
E.q("גבול חד-צדדי עם \\(e^{1/x}\\)", "r-exp-onesided",
    r"נתונה הפונקציה \(f(x)=\dfrac{1}{1+e^{\frac1x}}\). איזו מהטענות הבאות נכונה?",
    [r"\(\displaystyle\lim_{x\to0^+}f(x)=0\) ו-\(\displaystyle\lim_{x\to0^-}f(x)=1\)",
     r"\(\displaystyle\lim_{x\to0^+}f(x)=1\) ו-\(\displaystyle\lim_{x\to0^-}f(x)=0\)",
     r"שני הגבולות החד-צדדיים שווים \(\frac12\)", r"\(\displaystyle\lim_{x\to0}f(x)=0\)"], 0,
    r"""<steps>
# מימין
\frac1x\to+\infty\ \Rightarrow\ e^{1/x}\to\infty || 1 חלקי חיובי קטן – ענק
\frac{1}{1+e^{1/x}}\to\frac{1}{\infty}=0 || 1 חלקי ענק
# משמאל
\frac1x\to-\infty\ \Rightarrow\ e^{1/x}\to0 || \(e^{-\infty}=0\)
\frac{1}{1+e^{1/x}}\to\frac{1}{1+0}=1 || מציבים
! \lim_{0^+}=0,\ \ \lim_{0^-}=1 || התשובה: א (והגבול הדו-צדדי לא קיים)
</steps>""",
    ["", r"הפוך: מימין \(e^{1/x}\) ענק (אז השבר קטן), ומשמאל \(e^{1/x}\) זעיר (אז השבר 1).",
     r"יוצא מהצבה 'של 0' בתוך \(e^{1/x}\): \(e^0=1\) ו-\(\frac{1}{1+1}\). אבל \(\frac1x\) לא שואף ל-0 – הוא שואף ל-\(\pm\infty\).",
     r"מימין אכן 0, אבל משמאל 1 – לכן הגבול הדו-צדדי לא קיים."],
    lambda: match((lim(F15, 0, "+"), lim(F15, 0, "-")), [(0, 1), (1, 0), (R(1, 2), R(1, 2)), (0, 0)]))

# 16
A_ = sp.Symbol("A")
E.q("פרמטר בפונקציה מפוצלת", "r-pw-param",
    r"""נתונה הפונקציה \(f(x)=\begin{cases}\dfrac{\sqrt{x+2}-2}{x-2}, &amp; x\gt2\\ ax, &amp; x\le2\end{cases}\)<br>עבור איזה ערך של \(a\) קיים גבול של הפונקציה בנקודה \(x=2\)?""",
    [r"\(a=\frac14\)", r"\(a=\frac12\)", r"\(a=0\)", r"\(a=\frac18\)", "אין ערך כזה."], 3,
    r"""<steps>
# מימין (\(x\gt2\)): מציבים ומקבלים \(\frac{\sqrt4-2}{0}=\frac00\) → צמוד
\frac{\left(\sqrt{x+2}-2\right)\left(\sqrt{x+2}+2\right)}{(x-2)\left(\sqrt{x+2}+2\right)} || כופלים מונה ומכנה בצמוד של המונה
=\frac{x+2-4}{(x-2)\left(\sqrt{x+2}+2\right)} || במונה: \((p-q)(p+q)=p^2-q^2\)
=\frac{x-2}{(x-2)\left(\sqrt{x+2}+2\right)} || \(2-4=-2\)
=\frac{1}{\sqrt{x+2}+2} || מצמצמים \(x-2\) (מותר: \(x\ne2\))
\lim_{x\to2^+}f(x)=\frac{1}{\sqrt4+2}=\frac14 || מציבים
# משמאל (\(x\le2\))
\lim_{x\to2^-}f(x)=2a || מציבים בביטוי הקווי
# משווים
2a=\frac14 || גבול קיים ⇔ שני הצדדים שווים
! a=\frac18 || מחלקים ב-2
</steps>""",
    [r"שכחו לחלק ב-2: הגבול משמאל הוא \(2a\), לא a.",
     r"יוצא אם מחליטים ש-\(\frac00=1\) ואז \(2a=1\). \(\frac00\) הוא לא מספר – מפשטים בעזרת הצמוד.",
     r"יוצא אם מחליטים ש-\(\frac00=0\).", "", r"יש ערך – \(a=\frac18\)."],
    lambda: match(sp.solve(sp.Eq(lim((sp.sqrt(x + 2) - 2) / (x - 2), 2, "+"), 2 * A_), A_)[0], [R(1, 4), R(1, 2), 0, R(1, 8), None], other=4))

# 17
E.q("כלל הסנדוויץ'", "r-sandwich",
    r"ערכו של הגבול \(\displaystyle\lim_{x\to\infty}\frac{x+\sin x}{x}\) הוא:",
    [r"\(1\)", r"\(2\)", r"\(0\)", "הגבול לא קיים."], 0,
    r"""<steps>
\frac{x+\sin x}{x}=\frac xx+\frac{\sin x}{x}=1+\frac{\sin x}{x} || מפרקים את השבר לשניים
-1\le\sin x\le1 || sin חסומה
-\frac1x\le\frac{\sin x}{x}\le\frac1x || מחלקים ב-x חיובי
\pm\frac1x\to0\ \Rightarrow\ \frac{\sin x}{x}\to0 || סנדוויץ'
! 1+0=1 || מחברים
</steps>""",
    ["", r"יוצא אם משתמשים ב-\(\frac{\sin x}{x}\to1\) – אבל זה נכון רק כש-\(x\to0\). באינסוף \(\frac{\sin x}{x}\to0\).",
     r"יוצא אם 'זורקים' את ה-x שבמונה. \(\frac{x}{x}=1\) נשאר.",
     r"sin מתנדנד, אבל אחרי חלוקה ב-x התנודה נעלמת – הגבול קיים."],
    lambda: match(lim((x + sp.sin(x)) / x, oo), [1, 2, 0, DNE]))

# 18
E.q("\\(1^\\infty\\) – גבול של e", "r-one-inf",
    r"ערכו של הגבול \(\displaystyle\lim_{x\to\infty}\left(\frac{x+2}{x-1}\right)^{x}\) הוא:",
    [r"\(e\)", r"\(1\)", r"\(e^3\)", r"\(e^{-3}\)", r"\(\infty\)"], 2,
    r"""<steps>
\frac{x+2}{x-1}\to1,\ \ x\to\infty || מקרה \(1^\infty\)
\lim f^g=e^{\lim(f-1)\cdot g} || מתכון ה-e (לזכור בעל פה)
f-1=\frac{x+2}{x-1}-1=\frac{x+2-(x-1)}{x-1} || מכנה משותף
=\frac{3}{x-1} || \(x+2-x+1=3\)
(f-1)\cdot g=\frac{3x}{x-1}\to3 || חזקות שוות → יחס מקדמים
! e^3 || מציבים במתכון
</steps>""",
    [r"'כל \(1^\infty\) הוא e' – לא. התוצאה \(e^{\lim(f-1)g}\), וכאן הגבול במעריך הוא 3.",
     r"\(1^\infty\) הוא מקרה בלתי מוגדר, לא 1.", "",
     r"חישבו \(f-1\) הפוך (\(\frac{x-1}{x+2}-1=\frac{-3}{x+2}\)) – החליפו מונה ומכנה.", r"הבסיס שואף ל-1, לא למספר גדול מ-1."],
    lambda: match(lim(((x + 2) / (x - 1))**x, oo), [sp.E, 1, sp.exp(3), sp.exp(-3), oo]))

# 19
E.q("גבולות מפורסמים עם sin", "r-sinx",
    r"ערכו של הגבול \(\displaystyle\lim_{x\to0}\frac{\tan3x}{\sin6x}\) הוא:",
    [r"\(2\)", r"\(1\)", r"\(3\)", r"\(0\)", r"\(\frac12\)"], 4,
    r"""<steps>
\frac{\tan3x}{\sin6x}=\frac{\tan3x}{3x}\cdot\frac{6x}{\sin6x}\cdot\frac{3x}{6x} || כופלים ומחלקים ב-\(3x\) וב-\(6x\) כדי לקבל תבניות מוכרות
\frac{\tan3x}{3x}\to1 || \(\frac{\tan\square}{\square}\to1\) (בדף)
\frac{6x}{\sin6x}\to1 || ההופכי של \(\frac{\sin\square}{\square}\to1\) – גם 1
\frac{3x}{6x}=\frac12 || מצמצמים x
! \to1\cdot1\cdot\frac12=\frac12 || כופלים את הגבולות
</steps>""",
    [r"הפוך: \(\frac63\). המקדם של המונה (3) בא למעלה.", r"יוצא אם מחליטים ש-\(\frac{\tan}{\sin}\to1\) בלי להסתכל על המקדמים 3 ו-6.",
     r"יוצא אם מתייחסים רק למונה: \(\frac{\tan3x}{x}\to3\).", r"\(\frac00\) הוא לא 0.", ""],
    lambda: match(lim(sp.tan(3 * x) / sp.sin(6 * x), 0), [2, 1, 3, 0, R(1, 2)]))

# 20
E.q("השוואת גבולות", "r-one-inf",
    r"נתון כי \(\displaystyle\lim_{x\to\infty}\left(\frac{2x+1}{2x}\right)^{x}=A\) וגם \(\displaystyle\lim_{x\to0}(1+2x)^{\frac1x}=B\). איזו מהטענות הבאות נכונה?",
    [r"\(A>B\)", r"\(A=B\)", r"\(A<B\)", "אחד מהגבולות לא קיים."], 2,
    r"""<steps>
# A
\frac{2x+1}{2x}=1+\frac{1}{2x} || מפרקים את השבר
\left(1+\frac1{2x}\right)^x || בסיס → 1, מעריך → ∞: מקרה \(1^\infty\), מתכון ה-e
(f-1)\cdot g=\frac{1}{2x}\cdot x=\frac12 || \(f-1=\frac1{2x}\), \(g=x\); x מצטמצם
A=e^{\frac12}=\sqrt e\approx1.65 || מציבים במתכון
# B
(1+2x)^{\frac1x} || גם כאן \(1^\infty\) (ב-\(x\to0\) הבסיס → 1 והמעריך → ∞)
(f-1)\cdot g=2x\cdot\frac1x=2 || \(f-1=2x\), \(g=\frac1x\)
B=e^2\approx7.39 || מציבים במתכון
! A=\sqrt e\lt e^2=B || התשובה: ג
</steps>""",
    [r"הפוך: \(e^{1/2}<e^2\), כי e גדול מ-1 ולכן חזקה גדולה יותר נותנת יותר.",
     r"יוצא אם חושבים ששניהם 'בדיוק e'. המעריכים שונים: \(\frac12\) ו-2.", "",
     r"שניהם קיימים: \(\sqrt e\) ו-\(e^2\)."],
    lambda: (lambda A, B: [0] if A > B else [1] if eq(A, B) else [2])(lim(((2 * x + 1) / (2 * x))**x, oo), lim((1 + 2 * x)**(1 / x), 0)))

if __name__ == "__main__":
    E.save()
