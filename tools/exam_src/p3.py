# -*- coding: utf-8 -*-
"""Practice by topic 3: trigonometry.  python tools/exam_src/p3.py → exams/p3.json"""
from common import *

E = Exam("p3", "תרגול לפי נושא: טריגונומטריה",
         "רדיאנים ומעלות, ערכים על מעגל היחידה וסימנים ברביעים, זהויות (מה בדף הנוסחאות ומה לזכור), משוואות בסיסיות, arcsin/arccos/arctan ותחום הערכים של ביטויים כמו \\(3\\sin2x+1\\) – מהקל אל הקשה.",
         "topic")


def same_set(A, B):
    return sp.Complement(A, B) == sp.S.EmptySet and sp.Complement(B, A) == sp.S.EmptySet


def num_range(e, a0=-7.0, a1=7.0, n=40001):
    f = sp.lambdify(x, e, "math")
    ys = [f(a0 + (a1 - a0) * k / (n - 1)) for k in range(n)]
    return min(ys), max(ys)


def range_match(e, opts):
    lo, hi = num_range(e)
    return [i for i, (a_, b_) in enumerate(opts) if abs(lo - float(a_)) < 1e-6 and abs(hi - float(b_)) < 1e-6]


# 1
E.q("מעלות ורדיאנים", "r-trig-value",
    r"זווית של \(135^\circ\) ברדיאנים היא:",
    [r"\(\frac{2\pi}{3}\)", r"\(\frac{5\pi}{4}\)", r"\(\frac{3\pi}{4}\)", r"\(\frac{3\pi}{2}\)"], 2,
    r"""<steps>
180^\circ=\pi || הקשר הבסיסי בין מעלות לרדיאנים (לזכור בעל פה)
135^\circ=135\cdot\frac{\pi}{180} || כופלים את מספר המעלות ב-\(\frac{\pi}{180}\)
\frac{135}{180}=\frac{3\cdot45}{4\cdot45}=\frac34 || מצמצמים ב-45
! 135^\circ=\frac{3\pi}{4} || בדיקה: \(135=180-45\), ו-\(\pi-\frac{\pi}{4}=\frac{3\pi}{4}\) ✓
</steps>""",
    [r"\(\frac{2\pi}{3}\) הוא \(120^\circ\) (\(\frac23\cdot180\)).",
     r"\(\frac{5\pi}{4}\) הוא \(225^\circ=180+45\); צריך \(180-45\).", "",
     r"\(\frac{3\pi}{2}\) הוא \(270^\circ\) – יוצא אם מחלקים ב-90 במקום ב-180."],
    lambda: match(135 * pi / 180, [2 * pi / 3, 5 * pi / 4, 3 * pi / 4, 3 * pi / 2]))

# 2
E.q("ערכים על מעגל היחידה", "r-trig-value",
    r"ערכו של \(\sin\frac{4\pi}{3}\) הוא:",
    [r"\(\frac{\sqrt3}{2}\)", r"\(-\frac{\sqrt3}{2}\)", r"\(-\frac12\)", r"\(\frac12\)"], 1,
    r"""<steps>
\frac{4\pi}{3}=\pi+\frac{\pi}{3} || מפרקים: חצי סיבוב ועוד \(\frac{\pi}{3}\)
\pi\lt\frac{4\pi}{3}\lt\frac{3\pi}{2} || הזווית ברביע III (שמאל-למטה)
\sin\lt0 || ברביע III הנקודה על המעגל מתחת לציר x ← sin שלילי (לזכור בעל פה)
\left|\sin\frac{4\pi}{3}\right|=\sin\frac{\pi}{3} || "זווית הייחוס" – המרחק מציר x – היא \(\frac{\pi}{3}\)
\sin\frac{\pi}{3}=\frac{\sqrt3}{2} || ערך מיוחד (לזכור בעל פה)
! \sin\frac{4\pi}{3}=-\frac{\sqrt3}{2} || מצרפים את הסימן
</steps>""",
    [r"שכחו את הסימן: ברביע III, sin שלילי.", "",
     r"זה \(\cos\frac{4\pi}{3}\) – בלבול בין sin ל-cos של \(\frac{\pi}{3}\).",
     r"גם סימן שגוי וגם ערך של cos: \(\sin\frac{\pi}{3}=\frac{\sqrt3}{2}\), לא \(\frac12\)."],
    lambda: match(sp.sin(4 * pi / 3), [sp.sqrt(3) / 2, -sp.sqrt(3) / 2, -R(1, 2), R(1, 2)]))

# 3
QUAD = [pi / 4, 3 * pi / 4, 5 * pi / 4, 7 * pi / 4]
E.q("סימנים ברביעים", "r-trig-value",
    r"ידוע ש-\(\sin x<0\) וגם \(\tan x>0\). באיזה רביע נמצאת הזווית x?",
    [r"רביע I", r"רביע II", r"רביע III", r"רביע IV"], 2,
    r"""<steps>
\sin x\lt0 || sin = שיעור ה-y של הנקודה על המעגל ← שלילי מתחת לציר x: רביעים III ו-IV
\tan x=\frac{\sin x}{\cos x}\gt0 || tan חיובי כש-sin ו-cos <b>באותו סימן</b>
\sin x\lt0\Rightarrow\cos x\lt0 || כדי שהמנה תהיה חיובית, גם cos שלילי
\cos x\lt0 || cos = שיעור ה-x ← שלילי משמאל לציר y: רביעים II ו-III
! \pi\lt x\lt\frac{3\pi}{2} || רק רביע III מקיים את שני התנאים
</steps>""",
    [r"ברביע I הכול חיובי, גם sin.",
     r"ברביע II, sin חיובי (מעל ציר x).", "",
     r"ברביע IV, sin שלילי אבל cos חיובי ← tan שלילי."],
    lambda: [i for i, q in enumerate(QUAD) if sp.sin(q) < 0 and sp.tan(q) > 0])

# 4
OPT4 = [sp.sin(3 * pi / 4), sp.cos(5 * pi / 3), sp.tan(7 * pi / 6), sp.cos(2 * pi / 3)]
E.q("סימנים ברביעים", "r-trig-value",
    r"איזה מהמספרים הבאים <b>שלילי</b>?",
    [r"\(\sin\frac{3\pi}{4}\)", r"\(\cos\frac{5\pi}{3}\)", r"\(\tan\frac{7\pi}{6}\)", r"\(\cos\frac{2\pi}{3}\)"], 3,
    r"""<steps>
\frac{3\pi}{4}\in\left(\frac{\pi}{2},\pi\right) || א': רביע II – רק sin חיובי ← \(\sin\frac{3\pi}{4}>0\)
\frac{5\pi}{3}\in\left(\frac{3\pi}{2},2\pi\right) || ב': רביע IV – רק cos חיובי ← \(\cos\frac{5\pi}{3}>0\)
\frac{7\pi}{6}\in\left(\pi,\frac{3\pi}{2}\right) || ג': רביע III – sin ו-cos שליליים, אז tan חיובי
\frac{2\pi}{3}\in\left(\frac{\pi}{2},\pi\right) || ד': רביע II – cos שלילי (הנקודה משמאל לציר y)
! \cos\frac{2\pi}{3}=-\frac12\lt0 || התשובה: ד'
</steps>""",
    [r"ברביע II, sin חיובי: \(\sin\frac{3\pi}{4}=\frac{\sqrt2}{2}\).",
     r"ברביע IV, cos חיובי: \(\cos\frac{5\pi}{3}=\frac12\).",
     r"ברביע III, tan חיובי (מינוס חלקי מינוס): \(\tan\frac{7\pi}{6}=\frac{1}{\sqrt3}\).", ""],
    lambda: [i for i, v in enumerate(OPT4) if v < 0])

# 5
E.q("ערכים על מעגל היחידה", "r-trig-value",
    r"ערכו של הביטוי \(\tan\frac{\pi}{3}\cdot\cos\frac{\pi}{6}\) הוא:",
    [r"\(\frac32\)", r"\(\frac{\sqrt3}{2}\)", r"\(\frac12\)", r"\(\frac{\sqrt3}{6}\)"], 0,
    r"""<steps>
\tan\frac{\pi}{3}=\sqrt3 || ערך מיוחד (לזכור בעל פה); או \(\frac{\sin}{\cos}=\frac{\sqrt3/2}{1/2}\)
\cos\frac{\pi}{6}=\frac{\sqrt3}{2} || ערך מיוחד (לזכור בעל פה)
\sqrt3\cdot\frac{\sqrt3}{2}=\frac{\sqrt3\cdot\sqrt3}{2} || כופלים
! =\frac32 || \(\sqrt3\cdot\sqrt3=3\)
</steps>""",
    ["", r"יוצא אם לוקחים \(\cos\frac{\pi}{6}=\frac12\) (זה \(\cos\frac{\pi}{3}\)).",
     r"יוצא אם לוקחים \(\tan\frac{\pi}{3}=\frac{1}{\sqrt3}\) (זה \(\tan\frac{\pi}{6}\)).",
     r"שתי הטעויות יחד: \(\frac{1}{\sqrt3}\cdot\frac12\)."],
    lambda: match(sp.tan(pi / 3) * sp.cos(pi / 6), [R(3, 2), sp.sqrt(3) / 2, R(1, 2), sp.sqrt(3) / 6]))

# 6
x6 = pi - sp.asin(R(3, 5))
E.q("הזהות \\(\\sin^2x+\\cos^2x=1\\)", "r-trig-value",
    r"ידוע ש-\(\sin x=\frac35\) ו-x ברביע II (\(\frac{\pi}{2}<x<\pi\)). אז \(\cos x\) שווה ל-",
    [r"\(\frac45\)", r"\(\frac25\)", r"\(\frac{16}{25}\)", r"\(-\frac45\)"], 3,
    r"""<steps>
\sin^2x+\cos^2x=1 || הזהות היסודית – <b>לא</b> בדף הנוסחאות, לזכור בעל פה
\cos^2x=1-\sin^2x || מבודדים את \(\cos^2x\)
\cos^2x=1-\left(\frac35\right)^2=1-\frac{9}{25} || מציבים – מעלים את <b>כל</b> השבר בריבוע
\cos^2x=\frac{16}{25} || \(1=\frac{25}{25}\)
\cos x=\pm\frac45 || שורש – שני סימנים אפשריים
! \cos x=-\frac45 || ברביע II, cos שלילי (משמאל לציר y)
</steps>""",
    [r"שכחו את הסימן: ברביע II, cos שלילי.",
     r"יוצא אם כותבים \(\cos x=1-\sin x\) – בלי הריבועים. הזהות היא על <b>ריבועים</b>.",
     r"זה \(\cos^2x\); שכחו להוציא שורש.", ""],
    lambda: match(sp.cos(x6), [R(4, 5), R(2, 5), R(16, 25), -R(4, 5)]))

# 7
PTS7 = [0.3, 0.7, 1.1, 2.0, 2.5, 4.0, 5.5]
E.q("פישוט עם זהויות", "r-trig-value",
    r"לכל x שבו הביטוי מוגדר, \(\dfrac{1-\cos^2x}{\sin x\cos x}\) שווה ל-",
    [r"\(\tan x\)", r"\(\cot x\)", r"\(\sin x\)", r"\(\frac{1}{\cos x}\)"], 0,
    r"""<steps>
1-\cos^2x=\sin^2x || מהזהות \(\sin^2x+\cos^2x=1\) (לזכור בעל פה – לא בדף)
\frac{\sin^2x}{\sin x\cos x} || מציבים במונה
=\frac{\sin x\cdot\sin x}{\sin x\cdot\cos x} || כותבים את הריבוע כמכפלה
=\frac{\sin x}{\cos x} || מצמצמים <b>גורם אחד</b> של \(\sin x\) (מותר: \(\sin x\ne0\) בתחום)
! =\tan x || הגדרת tan (לזכור בעל פה)
</steps>""",
    ["", r"\(\cot x=\frac{\cos x}{\sin x}\) – הפוך. אחרי הצמצום נשאר sin במונה ו-cos במכנה.",
     r"יוצא אם מצמצמים \(\frac{\sin^2x}{\sin x}=\sin x\) ושוכחים את \(\cos x\) שנשאר במכנה.",
     r"יוצא אם מצמצמים את <b>שני</b> ה-sin של \(\sin^2x\) עם sin אחד במכנה."],
    lambda: [i for i, g in enumerate([sp.tan(x), sp.cot(x), sp.sin(x), 1 / sp.cos(x)])
             if all(abs(sp.N(((1 - sp.cos(x)**2) / (sp.sin(x) * sp.cos(x)) - g).subs(x, p))) < 1e-9 for p in PTS7)])

# 8
E.q("זוגיות של sin, cos, tan", "r-parity",
    r"לכל x שבו הביטוי מוגדר, \(\cos(-x)\cdot\tan(-x)\) שווה ל-",
    [r"\(\sin x\)", r"\(-\sin x\)", r"\(-\frac{\cos^2x}{\sin x}\)"], 1,
    r"""<steps>
\cos(-x)=\cos x || cos זוגית (בדף הנוסחאות)
\tan(-x)=-\tan x || tan אי-זוגית (בדף הנוסחאות)
\cos x\cdot(-\tan x) || מציבים
=-\cos x\cdot\frac{\sin x}{\cos x} || \(\tan x=\frac{\sin x}{\cos x}\) (לזכור בעל פה)
! =-\sin x || מצמצמים את \(\cos x\)
</steps>""",
    [r"יוצא אם מתייחסים גם ל-cos כאל אי-זוגית: \((-\cos x)(-\tan x)\). אבל \(\cos(-x)=\cos x\).", "",
     r"יוצא אם מבלבלים tan עם cot: \(\tan x=\frac{\sin x}{\cos x}\), לא \(\frac{\cos x}{\sin x}\)."],
    lambda: [i for i, g in enumerate([sp.sin(x), -sp.sin(x), -sp.cos(x)**2 / sp.sin(x)])
             if all(abs(sp.N((sp.cos(-x) * sp.tan(-x) - g).subs(x, p))) < 1e-9 for p in PTS7)])

# 9
E.q("מחזוריות", "r-trig-value",
    r"ערכו של \(\cos\frac{13\pi}{3}\) הוא:",
    [r"\(\frac12\)", r"\(-\frac12\)", r"\(\frac{\sqrt3}{2}\)", r"\(-\frac{\sqrt3}{2}\)"], 0,
    r"""<steps>
\frac{13\pi}{3}=\frac{12\pi}{3}+\frac{\pi}{3} || מפרקים את המונה: \(13=12+1\)
=4\pi+\frac{\pi}{3} || \(\frac{12\pi}{3}=4\pi\) – שני סיבובים שלמים
\cos(x+2\pi k)=\cos x || המחזור של cos הוא \(2\pi\) (לזכור בעל פה; רואים גם בגרף שבדף)
\cos\frac{13\pi}{3}=\cos\frac{\pi}{3} || מורידים את \(4\pi\)
! =\frac12 || ערך מיוחד (לזכור בעל פה)
</steps>""",
    ["", r"יוצא אם מורידים \(3\pi\) (כאילו המחזור של cos הוא \(\pi\)): \(\cos\frac{4\pi}{3}=-\frac12\). המחזור של cos הוא \(2\pi\); של tan הוא \(\pi\).",
     r"בלבול בין \(\cos\frac{\pi}{3}=\frac12\) ל-\(\cos\frac{\pi}{6}=\frac{\sqrt3}{2}\).",
     r"זה \(\sin\frac{4\pi}{3}\) – גם מחזור שגוי וגם sin במקום cos."],
    lambda: match(sp.cos(13 * pi / 3), [R(1, 2), -R(1, 2), sp.sqrt(3) / 2, -sp.sqrt(3) / 2]))

# 10
OPT10 = [sp.FiniteSet(pi / 6), sp.FiniteSet(pi / 6, 5 * pi / 6), sp.FiniteSet(pi / 6, 7 * pi / 6), sp.FiniteSet(pi / 3, 2 * pi / 3)]
E.q("משוואה טריגונומטרית", "r-trig-value",
    r"הפתרונות של המשוואה \(2\sin x=1\) בתחום \(0\le x\le2\pi\) הם:",
    [r"\(x=\frac{\pi}{6}\) בלבד", r"\(x=\frac{\pi}{6}\) ו-\(x=\frac{5\pi}{6}\)", r"\(x=\frac{\pi}{6}\) ו-\(x=\frac{7\pi}{6}\)",
     r"\(x=\frac{\pi}{3}\) ו-\(x=\frac{2\pi}{3}\)"], 1,
    r"""<steps>
\sin x=\frac12 || מחלקים ב-2
\sin x\gt0 || sin חיובי ← רביע I או רביע II (מעל ציר x)
x_1=\frac{\pi}{6} || ברביע I: \(\sin\frac{\pi}{6}=\frac12\) (לזכור בעל פה)
x_2=\pi-\frac{\pi}{6} || ברביע II: אותו גובה, בצד השמאלי של המעגל – \(\pi\) פחות הזווית
x_2=\frac{5\pi}{6} || מחשבים: \(\frac{6\pi}{6}-\frac{\pi}{6}\)
! x=\frac{\pi}{6},\ \ \frac{5\pi}{6} || אין עוד פתרונות ב-\([0,2\pi]\): ברביעים III ו-IV sin שלילי
</steps>""",
    [r"שכחו את הפתרון השני: גם \(\sin\frac{5\pi}{6}=\frac12\). למשוואה \(\sin x=c\) יש בדרך כלל שני פתרונות בסיבוב אחד.", "",
     r"\(\sin\frac{7\pi}{6}=-\frac12\) (רביע III, sin שלילי).",
     r"אלה פתרונות של \(\sin x=\frac{\sqrt3}{2}\) – בלבול בין \(\frac{\pi}{6}\) ל-\(\frac{\pi}{3}\)."],
    lambda: [i for i, S in enumerate(OPT10) if same_set(sp.solveset(2 * sp.sin(x) - 1, x, sp.Interval(0, 2 * pi)), S)])

# 11
E.q("משוואה טריגונומטרית", "r-trig-value",
    r"כמה פתרונות יש למשוואה \(\sin2x=0\) בתחום \(0\le x\le\pi\)?",
    [r"\(1\)", r"\(2\)", r"\(3\)", r"\(4\)"], 2,
    r"""<steps>
\sin t=0\iff t=k\pi || sin מתאפס בכל כפולה שלמה של \(\pi\) (\(0,\pm\pi,\pm2\pi,\dots\)) – רואים בגרף שבדף
2x=k\pi || כאן \(t=2x\)
x=\frac{k\pi}{2} || מחלקים ב-2
k=0,1,2:\ \ x=0,\ \frac{\pi}{2},\ \pi || מציבים k עד שיוצאים מהתחום (\(k=3\) נותן \(\frac{3\pi}{2}>\pi\))
! 3 || שלושה פתרונות – כולל שני הקצוות, כי התחום סגור
</steps>""",
    [r"יש יותר מ-\(x=0\): למשל \(\sin(2\cdot\frac{\pi}{2})=\sin\pi=0\).",
     r"יוצא אם פותרים \(\sin x=0\) (רק 0 ו-\(\pi\)) ושוכחים שבתוך הסינוס יש 2x – הוא 'מסתובב' פי שניים מהר.", "",
     r"\(x=\frac{3\pi}{2}\) כבר מחוץ לתחום \([0,\pi]\)."],
    lambda: match(len(sp.solveset(sp.sin(2 * x), x, sp.Interval(0, pi))), [1, 2, 3, 4]))

# 12
E.q("ערכי arctan ו-arccos", "r-arc",
    r"ערכו של הביטוי \(\arctan\left(-\sqrt3\right)+\arccos\left(-\frac{\sqrt2}{2}\right)\) הוא:",
    [r"\(-\frac{7\pi}{12}\)", r"\(\frac{7\pi}{12}\)", r"\(\frac{5\pi}{12}\)", r"\(\frac{17\pi}{12}\)"], 2,
    r"""<steps>
\arctan(-t)=-\arctan t || arctan אי-זוגית (לזכור בעל פה)
\arctan\sqrt3=\frac{\pi}{3} || \(\tan\frac{\pi}{3}=\sqrt3\), ו-\(\frac{\pi}{3}\) בטווח \(\left(-\frac{\pi}{2},\frac{\pi}{2}\right)\)
\arctan\left(-\sqrt3\right)=-\frac{\pi}{3} || מצרפים את המינוס
\arccos(-t)=\pi-\arccos t || arccos <b>לא</b> אי-זוגית – הטווח שלה \([0,\pi]\) (לזכור בעל פה)
\arccos\left(-\frac{\sqrt2}{2}\right)=\pi-\frac{\pi}{4}=\frac{3\pi}{4} || \(\arccos\frac{\sqrt2}{2}=\frac{\pi}{4}\)
-\frac{\pi}{3}+\frac{3\pi}{4}=-\frac{4\pi}{12}+\frac{9\pi}{12} || מכנה משותף 12
! =\frac{5\pi}{12} || מחשבים
</steps>""",
    [r"יוצא אם כותבים \(\arccos\left(-\frac{\sqrt2}{2}\right)=-\frac{\pi}{4}\). אבל arccos תמיד בין 0 ל-\(\pi\).",
     r"יוצא אם לוקחים \(\arctan\sqrt3=\frac{\pi}{6}\) (זה \(\arctan\frac{1}{\sqrt3}\)).", "",
     r"יוצא אם לוקחים \(\arctan(-\sqrt3)=\frac{2\pi}{3}\). נכון ש-\(\tan\frac{2\pi}{3}=-\sqrt3\), אבל \(\frac{2\pi}{3}\) מחוץ לטווח של arctan."],
    lambda: match(sp.atan(-sp.sqrt(3)) + sp.acos(-sp.sqrt(2) / 2), [-7 * pi / 12, 7 * pi / 12, 5 * pi / 12, 17 * pi / 12]))

# 13
E.q("הטווח של arccos", "r-arc",
    r"ערכו של \(\arccos\left(\cos\frac{5\pi}{3}\right)\) הוא:",
    [r"\(\frac{5\pi}{3}\)", r"\(\frac{\pi}{3}\)", r"\(-\frac{\pi}{3}\)", r"\(\frac{2\pi}{3}\)"], 1,
    r"""<steps>
\frac{5\pi}{3}=2\pi-\frac{\pi}{3} || רביע IV
\cos\frac{5\pi}{3}=\cos\left(-\frac{\pi}{3}\right) || מורידים סיבוב שלם \(2\pi\) (המחזור של cos)
=\cos\frac{\pi}{3}=\frac12 || cos זוגית (בדף הנוסחאות), וערך מיוחד
\arccos\frac12 || עכשיו מחפשים זווית בין 0 ל-\(\pi\) שה-cos שלה \(\frac12\)
! \arccos\frac12=\frac{\pi}{3} || \(\frac{\pi}{3}\in[0,\pi]\) ✓
</steps>
<p>המלכודת: arccos "מבטלת" את cos רק לזוויות בטווח \([0,\pi]\). \(\frac{5\pi}{3}\) מחוץ לטווח, ולכן התשובה לא \(\frac{5\pi}{3}\).</p>""",
    [r"arccos מחזירה רק זוויות בין 0 ל-\(\pi\), ו-\(\frac{5\pi}{3}>\pi\). 'מבטלים' רק כשהזווית בטווח.", "",
     r"\(\cos\left(-\frac{\pi}{3}\right)=\frac12\) נכון, אבל \(-\frac{\pi}{3}\) שלילית – מחוץ לטווח של arccos.",
     r"\(\cos\frac{2\pi}{3}=-\frac12\), לא \(\frac12\)."],
    lambda: match(sp.acos(sp.cos(5 * pi / 3)), [5 * pi / 3, pi / 3, -pi / 3, 2 * pi / 3]))

# 14
E.q("תחום הערכים של ביטוי טריגונומטרי", "r-trig-range",
    r"תחום הערכים של הפונקציה \(y=3\sin2x+1\) הוא:",
    [r"\([-2,4]\)", r"\([0,2]\)", r"\([-5,7]\)", r"\([0,6]\)"], 0,
    r"""<steps>
-1\le\sin2x\le1 || sin של <b>כל</b> ביטוי בין \(-1\) ל-1 – ה-2 שבפנים לא משנה את הטווח (לזכור בעל פה)
-3\le3\sin2x\le3 || כופלים ב-3 (חיובי – הכיוונים נשמרים)
-3+1\le3\sin2x+1\le3+1 || מוסיפים 1
! -2\le y\le4 || הערכים \(-2\) ו-4 באמת מתקבלים (כש-\(\sin2x=\mp1\))
</steps>""",
    ["", r"שכחו לכפול ב-3: \(\sin2x+1\) הוא בין 0 ל-2.",
     r"כפלו גם ב-2 שבתוך הסינוס: \(6\sin\) במקום \(3\sin\). ה-2 משנה רק את המחזור, לא את הגובה.",
     r"יוצא אם מוסיפים 1 לפני שכופלים ב-3: \(3(\sin2x+1)\). הסדר: קודם כפל, אחר כך חיבור."],
    lambda: range_match(3 * sp.sin(2 * x) + 1, [(-2, 4), (0, 2), (-5, 7), (0, 6)]))

# 15
E.q("תחום הערכים של ביטוי טריגונומטרי", "r-trig-range",
    r"תחום הערכים של הפונקציה \(y=\dfrac{4}{2+\sin x}\) הוא:",
    [r"\([1,3]\)", r"\([4,12]\)", r"\(\left[\frac13,1\right]\)", r"\(\left[\frac43,4\right]\)"], 3,
    r"""<steps>
-1\le\sin x\le1 || החסימות של sin (לזכור בעל פה)
1\le2+\sin x\le3 || מוסיפים 2 – המכנה תמיד חיובי
\frac{1}{3}\le\frac{1}{2+\sin x}\le\frac11 || הופכים (1 חלקי): כשמספר חיובי <b>גדל</b>, ההופכי שלו <b>קטן</b> ← הכיוונים מתהפכים
\frac43\le\frac{4}{2+\sin x}\le4 || כופלים ב-4
! \left[\frac43,4\right] || 4 מתקבל כש-\(\sin x=-1\), ו-\(\frac43\) כש-\(\sin x=1\)
</steps>""",
    [r"זה הטווח של המכנה \(2+\sin x\), לא של השבר.",
     r"כפלו את המכנה ב-4 במקום לחלק: \(4\cdot[1,3]\).",
     r"שכחו את המונה 4: זה הטווח של \(\frac{1}{2+\sin x}\).", ""],
    lambda: range_match(4 / (2 + sp.sin(x)), [(1, 3), (4, 12), (R(1, 3), 1), (R(4, 3), 4)]))

E.save()
