# -*- coding: utf-8 -*-
"""Practice by topic 8: famous limits.  python tools/exam_src/p8.py → exams/p8.json"""
from common import *

E = Exam("p8", "תרגול לפי נושא: גבולות מפורסמים",
         "\\(\\frac{\\sin x}{x}\\) והמשפחה שלו (\\(\\sin ax\\), tan, \\(1-\\cos x\\)), המספר e ומצב \\(1^\\infty\\) בשיטת \\(e^{\\lim\\alpha\\beta}\\) (גם עם פרמטר), \\(\\frac{a^x-1}{x}\\), \\(\\frac{\\ln(1+x)}{x}\\), \\(\\frac{x^n-a^n}{x-a}\\), חסומה כפול שואפת ל-0 וסנדוויץ', והשוואה בין גבולות – מהקל אל הקשה.",
         "topic")
DNE_TXT = "הגבול לא קיים."
A_ = sp.Symbol("A")


def L(e, pt, d=None):
    v = lim(e, pt, d)
    if v != DNE and sp.sympify(pt).is_Rational:
        numlim_check(e, pt, v, side=(-1 if d == "-" else 1))
    return v


# 1
e1 = 3 * x / sp.sin(4 * x)
E.q("\\(\\frac{\\sin ax}{bx}\\)", "r-sinx",
    r"ערכו של הגבול \(\displaystyle\lim_{x\to0}\frac{3x}{\sin4x}\) הוא:",
    [r"\(\frac43\)", r"\(1\)", r"\(\frac34\)", r"\(0\)"], 2,
    r"""<steps>
\frac{0}{\sin0}=\frac00 || מציבים: מקרה בלתי מוגדר עם sin ← \(\frac{\sin\square}{\square}\to1\)
3x=\frac34\cdot4x || רוצים לראות \(4x\) – אותו ביטוי כמו בתוך ה-sin
\frac{3x}{\sin4x}=\frac34\cdot\frac{4x}{\sin4x} || מוציאים את \(\frac34\) החוצה
\frac{4x}{\sin4x}=\frac{1}{\ \frac{\sin4x}{4x}\ } || ה-sin במכנה – הופכים את השבר
\frac{\sin4x}{4x}\to1 || \(\square=4x\to0\) (בדף הנוסחאות)
! \to\frac34\cdot\frac11=\frac34 || מחשבים
</steps>""",
    [r"הפכו את התשובה: הנוסחה \(\frac{\sin ax}{bx}\to\frac ab\) היא כשה-sin <b>במונה</b>. כאן הוא במכנה, ולכן \(\frac34\).",
     r"\(\frac{\square}{\sin\square}\to1\) רק כשהביטויים זהים. כאן \(3x\) ו-\(4x\) שונים.", "",
     r"\(\frac00\) אינו 0 – זה מקרה בלתי מוגדר."],
    lambda: match(L(e1, 0), [R(4, 3), 1, R(3, 4), 0]))

# 2
e2 = sp.tan(6 * x) / (2 * x + sp.sin(x))
E.q("tan ו-sin יחד", "r-sinx",
    r"ערכו של הגבול \(\displaystyle\lim_{x\to0}\frac{\tan6x}{2x+\sin x}\) הוא:",
    [r"\(6\)", r"\(2\)", r"\(3\)", r"\(0\)"], 1,
    r"""<steps>
\frac{\tan0}{0+\sin0}=\frac00 || מציבים: מקרה בלתי מוגדר
=\frac{\ \frac{\tan6x}{x}\ }{\ \frac{2x}{x}+\frac{\sin x}{x}\ } || מחלקים מונה ומכנה ב-x (מותר – כפל ב-1)
\frac{\tan6x}{x}\to6 || \(\frac{\tan ax}{bx}\to\frac ab\) (בדף הנוסחאות)
\frac{2x}{x}=2,\ \ \frac{\sin x}{x}\to1 || (בדף הנוסחאות)
\to\frac{6}{2+1} || מציבים את שלושת הגבולות
! =2 || מחשבים
</steps>""",
    [r"התעלמו מ-\(2x\) במכנה. המכנה הוא \(2x+\sin x\), ואחרי החלוקה ב-x הוא שואף ל-\(2+1=3\).", "",
     r"התעלמו מ-\(\sin x\) במכנה (\(\frac62\)). גם \(\frac{\sin x}{x}\) תורם 1.",
     r"\(\frac00\) אינו 0 – זה מקרה בלתי מוגדר."],
    lambda: match(L(e2, 0), [6, 2, 3, 0]))

# 3
e3 = (1 - sp.cos(4 * x)) / x**2
E.q("\\(1-\\cos\\) מעל \\(x^2\\)", "r-sinx",
    r"ערכו של הגבול \(\displaystyle\lim_{x\to0}\frac{1-\cos4x}{x^2}\) הוא:",
    [r"\(\frac12\)", r"\(16\)", r"\(2\)", r"\(8\)"], 3,
    r"""<steps>
\frac{1-1}{0}=\frac00 || מציבים: \(\cos0=1\) – מקרה בלתי מוגדר
=\frac{(1-\cos4x)(1+\cos4x)}{x^2(1+\cos4x)} || כופלים מונה ומכנה ב-\(1+\cos4x\)
=\frac{1-\cos^24x}{x^2(1+\cos4x)} || הפרש ריבועים במונה (בדף הנוסחאות)
=\frac{\sin^24x}{x^2(1+\cos4x)} || \(\sin^2\square+\cos^2\square=1\) (לזכור בעל פה)
=\left(\frac{\sin4x}{x}\right)^2\cdot\frac{1}{1+\cos4x} || מפרידים לשני גורמים
\frac{\sin4x}{x}\to4 || \(\frac{\sin ax}{bx}\to\frac ab\) (בדף הנוסחאות)
! \to4^2\cdot\frac{1}{1+1}=16\cdot\frac12=8 || \(\cos0=1\)
</steps>""",
    [r"השתמשו ב-\(\frac{1-\cos x}{x^2}\to\frac12\) בלי להתחשב בכך שכאן הזווית היא \(4x\).",
     r"שכחו את הגורם \(\frac{1}{1+\cos4x}\to\frac12\).",
     r"לא העלו בריבוע: \(\left(\frac{\sin4x}{x}\right)^2\to4^2=16\), לא 4.", ""],
    lambda: match(L(e3, 0), [R(1, 2), 16, 2, 8]))

# 4
e4 = (1 + 1 / (3 * x))**x
E.q("המספר e", "r-one-inf",
    r"ערכו של הגבול \(\displaystyle\lim_{x\to\infty}\left(1+\frac{1}{3x}\right)^{x}\) הוא:",
    [r"\(e^{\frac13}\)", r"\(e^3\)", r"\(e\)", r"\(1\)"], 0,
    r"""<steps>
1+\frac{1}{3x}\to1,\ \ x\to\infty || הבסיס שואף ל-1 והמעריך לאינסוף – מצב \(1^\infty\), לא 1
x=3x\cdot\frac13 || בדף יש \(\left(1+\frac1\square\right)^\square\) – רוצים במעריך את אותו \(3x\) שבמכנה
\left(1+\frac{1}{3x}\right)^{x}=\left[\left(1+\frac{1}{3x}\right)^{3x}\right]^{\frac13} || חזקה של חזקה \((a^n)^m=a^{nm}\) (בדף הנוסחאות)
\left(1+\frac{1}{3x}\right)^{3x}\to e || \(\square=3x\to\infty\) (בדף הנוסחאות, נוסחה 7)
! \to e^{\frac13}=\sqrt[3]{e} || מעלים את e בחזקת \(\frac13\)
</steps>""",
    ["", r"הפכו: המעריך x הוא <b>שליש</b> מ-\(3x\), ולכן \(e^{1/3}\).",
     r"\((1+\frac1\square)^\square\to e\) רק כשהביטויים זהים. כאן \(3x\) במכנה ו-x במעריך.",
     r"\(1^\infty\) הוא מקרה בלתי מוגדר – הבסיס רק <b>שואף</b> ל-1, ולא שווה לו."],
    lambda: match(L(e4, oo), [sp.exp(R(1, 3)), sp.exp(3), sp.E, 1]))

# 5
e5 = (1 - sp.sin(2 * x))**(1 / (3 * x))
E.q("\\(1^\\infty\\) ← \\(e^{\\lim\\alpha\\beta}\\)", "r-one-inf",
    r"ערכו של הגבול \(\displaystyle\lim_{x\to0}\left(1-\sin2x\right)^{\frac{1}{3x}}\) הוא:",
    [r"\(e^{\frac23}\)", r"\(1\)", r"\(e^{-\frac23}\)", r"\(e^{-6}\)"], 2,
    r"""<steps>
1-\sin0=1,\ \ \frac{1}{3x}\to\pm\infty || הבסיס שואף ל-1 והמעריך לאינסוף – \(1^\infty\)
\lim(1+\alpha)^\beta=e^{\lim\alpha\beta} || המתכון של e (לזכור בעל פה)
\alpha=-\sin2x,\ \ \beta=\frac{1}{3x} || \(\alpha\) = הבסיס פחות 1, \(\beta\) = המעריך
\alpha\beta=\frac{-\sin2x}{3x} || כופלים
\to-\frac23 || \(\frac{\sin ax}{bx}\to\frac ab\) (בדף הנוסחאות), עם המינוס
! \lim=e^{-\frac23} || e בחזקת הגבול של \(\alpha\beta\)
</steps>""",
    [r"שכחו את המינוס: \(\alpha=-\sin2x\) (הבסיס הוא \(1-\sin2x\)).",
     r"\(1^\infty\) הוא מקרה בלתי מוגדר, לא 1.", "",
     r"כפלו \(2\cdot3\) במקום לחלק: \(\frac{\sin2x}{3x}\to\frac23\)."],
    lambda: match(L(e5, 0), [sp.exp(R(2, 3)), 1, sp.exp(-R(2, 3)), sp.exp(-6)]))

# 6
e6 = (4**x - 1) / (2 * x)
E.q("\\(\\frac{a^x-1}{x}\\)", "r-famous-other",
    r"ערכו של הגבול \(\displaystyle\lim_{x\to0}\frac{4^x-1}{2x}\) הוא:",
    [r"\(\ln4\)", r"\(\ln2\)", r"\(2\)", r"\(\frac{1}{2\ln4}\)"], 1,
    r"""<steps>
\frac{4^0-1}{0}=\frac00 || מציבים: \(4^0=1\) – מקרה בלתי מוגדר
\frac{4^x-1}{2x}=\frac12\cdot\frac{4^x-1}{x} || מוציאים את \(\frac12\)
\frac{4^x-1}{x}\to\ln4 || \(\frac{a^x-1}{x}\to\ln a\) (בדף הנוסחאות, נוסחה 3)
\to\frac12\ln4 || כופלים
=\ln4^{\frac12} || \(k\log a=\log a^k\) (בדף הנוסחאות)
! =\ln2 || \(4^{\frac12}=\sqrt4=2\)
</steps>""",
    [r"שכחו את ה-2 שבמכנה: \(\frac12\ln4\).", "",
     r"חילקו 4 ב-2 במקום להשתמש בנוסחה. הגבול של \(\frac{a^x-1}{x}\) הוא \(\ln a\), לא a.",
     r"זו הנוסחה של \(\frac{\log_a(1+x)}{x}\to\frac{1}{\ln a}\) – נוסחה 4, לא 3."],
    lambda: match(L(e6, 0), [sp.log(4), sp.log(2), 2, 1 / (2 * sp.log(4))]))

# 7
e7 = sp.log(1 - 2 * x) / (5 * x)
E.q("\\(\\frac{\\ln(1+\\square)}{\\square}\\)", "r-famous-other",
    r"ערכו של הגבול \(\displaystyle\lim_{x\to0}\frac{\ln(1-2x)}{5x}\) הוא:",
    [r"\(\frac25\)", r"\(-\frac52\)", r"\(0\)", r"\(-\frac25\)"], 3,
    r"""<steps>
\frac{\ln1}{0}=\frac00 || מציבים: \(\ln1=0\) (לזכור בעל פה) – מקרה בלתי מוגדר
\ln(1-2x)=\ln\big(1+(-2x)\big) || \(\square=-2x\to0\)
\frac{\ln(1-2x)}{5x}=\frac{\ln\big(1+(-2x)\big)}{-2x}\cdot\frac{-2x}{5x} || כופלים ומחלקים ב-\(-2x\) – כדי שה-\(\square\) יופיע גם במכנה
\frac{\ln(1+\square)}{\square}\to1 || \(\frac{\log_a(1+x)}{x}\to\frac1{\ln a}\) עם \(a=e\): \(\frac1{\ln e}=1\) (בדף הנוסחאות)
\frac{-2x}{5x}=-\frac25 || מצמצמים את x
! \to1\cdot\left(-\frac25\right)=-\frac25 || מחשבים
</steps>""",
    [r"שכחו את המינוס: בתוך ה-ln יש \(1-2x\), כלומר \(\square=-2x\).",
     r"הפכו את השבר: \(\frac{-2x}{5x}=-\frac25\).",
     r"\(\frac00\) אינו 0 – זה מקרה בלתי מוגדר.", ""],
    lambda: match(L(e7, 0), [R(2, 5), -R(5, 2), 0, -R(2, 5)]))

# 8
e8 = (x**4 - 81) / (x - 3)
E.q("\\(\\frac{x^n-a^n}{x-a}\\)", "r-famous-other",
    r"ערכו של הגבול \(\displaystyle\lim_{x\to3}\frac{x^4-81}{x-3}\) הוא:",
    [r"\(108\)", r"\(27\)", r"\(324\)", r"\(12\)"], 0,
    r"""<steps>
\frac{81-81}{0}=\frac00 || מציבים: \(3^4=81\) – מקרה בלתי מוגדר
81=3^4 || כותבים את המספר כחזקה של הנקודה – רואים את התבנית \(\frac{x^n-a^n}{x-a}\)
\frac{x^4-3^4}{x-3}\to4\cdot3^{4-1} || \(\frac{x^n-a^n}{x-a}\to na^{n-1}\) עם \(n=4,\ a=3\) (בדף הנוסחאות, נוסחה 2)
=4\cdot27 || \(3^3=27\)
! =108 || מחשבים
</steps>""",
    ["", r"שכחו את הגורם n: \(na^{n-1}=4\cdot27\), לא \(27\) לבד.",
     r"השתמשו ב-\(a^n\) במקום \(a^{n-1}\): \(4\cdot81\).",
     r"חישבו \(n\cdot a=4\cdot3\). החזקה היא \(a^{n-1}=3^3\)."],
    lambda: match(L(e8, 3), [108, 27, 324, 12]))

# 9
e9 = x * sp.sin(x) / (x**2 + 1)
E.q("חסומה כפול שואפת ל-0", "r-sandwich",
    r"ערכו של הגבול \(\displaystyle\lim_{x\to\infty}\frac{x\sin x}{x^2+1}\) הוא:",
    [r"\(1\)", r"הגבול לא קיים, כי \(\sin x\) לא שואף לשום ערך באינסוף.", r"\(0\)", r"\(\infty\)"], 2,
    r"""<steps>
\frac{x\sin x}{x^2+1}=\sin x\cdot\frac{x}{x^2+1} || מפרידים לשני גורמים
\frac{x}{x^2+1}\to0 || \(\frac\infty\infty\) רציונלי: מעלת המכנה (2) גבוהה ממעלת המונה (1)
-1\le\sin x\le1 || \(\sin x\) לא שואף לשום ערך, אבל הוא <b>חסום</b> (לזכור בעל פה)
-\frac{x}{x^2+1}\le\frac{x\sin x}{x^2+1}\le\frac{x}{x^2+1} || כופלים את אי-השוויון ב-\(\frac{x}{x^2+1}\gt0\) (כש-\(x\gt0\))
\pm\frac{x}{x^2+1}\to0 || שני החסמים שואפים ל-0
! \lim_{x\to\infty}\frac{x\sin x}{x^2+1}=0 || סנדוויץ' (חסומה כפול שואפת ל-0 ← 0)
</steps>""",
    [r"\(\frac{\sin x}{x}\to1\) רק כש-\(x\to0\). כאן \(x\to\infty\) – ו-\(\sin x\) נשאר בין \(-1\) ל-1 בזמן ש-\(\frac{x}{x^2+1}\to0\).",
     r"נכון ש-\(\lim\sin x\) לא קיים, אבל הוא חסום, והוא מוכפל בביטוי ששואף ל-0 – המכפלה שואפת ל-0.", "",
     r"המונה גדל כמו x, אבל המכנה כמו \(x^2\) – המכנה 'מנצח'."],
    lambda: match(L(e9, oo), [1, DNE, 0, oo]))

# 10
low10, up10 = sp.sin(2 * x) / x, 2 + x**2
E.q("כלל הסנדוויץ'", "r-sandwich",
    r"הפונקציה \(f(x)\) מקיימת בסביבת \(x=0\) (ל-\(x\ne0\)) את אי-השוויון \(\dfrac{\sin2x}{x}\le f(x)\le2+x^2\). אז \(\displaystyle\lim_{x\to0}f(x)\) שווה ל-",
    [r"\(1\)", r"\(2\)", r"\(0\)", r"אי אפשר לדעת."], 1,
    r"""<steps>
# החסם התחתון
\frac{\sin2x}{x}=2\cdot\frac{\sin2x}{2x} || כופלים ומחלקים ב-2 כדי שבמכנה יופיע אותו \(\square=2x\)
\to2\cdot1=2 || \(\frac{\sin\square}{\square}\to1\) (בדף הנוסחאות, נוסחה 5; או ישר נוסחה 6: \(\frac{\sin ax}{bx}\to\frac ab=\frac21\))
# החסם העליון
2+x^2\to2+0=2 || פולינום – פשוט מציבים \(x=0\)
# סנדוויץ'
2\le\lim f\le2 || שני החסמים שואפים לאותו מספר
! \lim_{x\to0}f(x)=2 || כלל הסנדוויץ' (לזכור בעל פה)
</steps>""",
    [r"\(\frac{\sin\square}{\square}\to1\) רק כשבמכנה אותו ביטוי; כאן \(\square=2x\) ובמכנה x, ולכן החסם התחתון שואף ל-2.", "",
     r"הציבו \(\sin0=0\) רק במונה. אבל גם המכנה 0 – זה \(\frac00\), לא 0.",
     r"'אי אפשר לדעת' רק כשהחסמים שואפים למספרים <b>שונים</b>. כאן שניהם שואפים ל-2."],
    lambda: match(L(low10, 0) if eq(L(low10, 0), L(up10, 0)) else OTHER, [1, 2, 0, None], other=3))

# 11
E.q("\\(1^\\infty\\) עם פרמטר", "r-one-inf",
    r"ידוע ש-\(\displaystyle\lim_{x\to\infty}\left(\frac{x+a}{x-2}\right)^{3x}=e^{12}\). אז \(a\) שווה ל-",
    [r"\(4\)", r"\(10\)", r"\(6\)", r"\(2\)"], 3,
    r"""<steps>
\frac{x+a}{x-2}\to1,\ \ 3x\to\infty || מצב \(1^\infty\) (מעלות שוות, מקדמים 1 ו-1)
\alpha=\frac{x+a}{x-2}-1 || \(\alpha\) = הבסיס פחות 1
=\frac{x+a-(x-2)}{x-2}=\frac{a+2}{x-2} || מכנה משותף; \(-(-2)=+2\)
\alpha\beta=\frac{(a+2)\cdot3x}{x-2} || כופלים במעריך \(\beta=3x\)
\to3(a+2) || \(\frac\infty\infty\) עם מעלות שוות: יחס המקדמים \(\frac{3(a+2)}{1}\)
e^{3(a+2)}=e^{12} || \(\lim(1+\alpha)^\beta=e^{\lim\alpha\beta}\) (לזכור בעל פה)
3(a+2)=12 || משווים מעריכים
a+2=4 || מחלקים ב-3
! a=2 || מחסירים 2
</steps>""",
    [r"איבדו את ה-2 של המכנה: \(\alpha=\frac{a+2}{x-2}\), לא \(\frac{a}{x-2}\).",
     r"שכחו את ה-3 שבמעריך: \(\alpha\beta\to3(a+2)\).",
     r"שגיאת סימן: \(x+a-(x-2)=a+2\), לא \(a-2\).", ""],
    lambda: match(sp.solve(sp.Eq(lim(((x + A_) / (x - 2) - 1) * 3 * x, oo), 12), A_)[0], [4, 10, 6, 2])
    if eq(L(((x + 2) / (x - 2))**(3 * x), oo), sp.exp(12)) else [])

# 12
e12 = (sp.cbrt(x) - 2) / (x - 8)
E.q("\\(\\frac{x^n-a^n}{x-a}\\) עם שורש", "r-famous-other",
    r"ערכו של הגבול \(\displaystyle\lim_{x\to8}\frac{\sqrt[3]{x}-2}{x-8}\) הוא:",
    [r"\(\frac{1}{12}\)", r"\(\frac13\)", r"\(\frac14\)", r"\(12\)"], 0,
    r"""<steps>
\frac{\sqrt[3]8-2}{0}=\frac00 || מציבים: \(\sqrt[3]8=2\) – מקרה בלתי מוגדר
\sqrt[3]{x}=x^{\frac13},\ \ 2=8^{\frac13} || שורש כחזקה \(a^{\frac mn}=\sqrt[n]{a^m}\) (בדף הנוסחאות)
\frac{x^{\frac13}-8^{\frac13}}{x-8}\to\frac13\cdot8^{\frac13-1} || \(\frac{x^n-a^n}{x-a}\to na^{n-1}\) עם \(n=\frac13,\ a=8\) (בדף הנוסחאות)
8^{-\frac23}=\frac{1}{8^{\frac23}}=\frac{1}{\left(\sqrt[3]8\right)^2} || חזקה שלילית ושבר (בדף הנוסחאות)
=\frac{1}{2^2}=\frac14 || \(\sqrt[3]8=2\)
! \to\frac13\cdot\frac14=\frac{1}{12} || מחשבים
</steps>""",
    ["", r"שכחו את הגורם \(a^{n-1}=8^{-\frac23}=\frac14\).", r"שכחו את הגורם \(n=\frac13\).",
     r"הפכו את התשובה. \(8^{-\frac23}\) הוא \(\frac14\), לא 4."],
    lambda: match(L(e12, 8), [R(1, 12), R(1, 3), R(1, 4), 12]))

# 13
e13 = sp.sin(x) / (x - pi)
E.q("\\(\\frac{\\sin\\square}{\\square}\\) בנקודה שאינה 0", "r-sinx",
    r"ערכו של הגבול \(\displaystyle\lim_{x\to\pi}\frac{\sin x}{x-\pi}\) הוא:",
    [r"\(1\)", r"\(0\)", r"\(-1\)", DNE_TXT], 2,
    r"""<steps>
\frac{\sin\pi}{\pi-\pi}=\frac00 || מציבים: \(\sin\pi=0\) – מקרה בלתי מוגדר
t=x-\pi\to0 || משתנה חדש: מה ששואף ל-0
x=t+\pi || מבטאים את x בעזרת t
\sin(t+\pi)=-\sin t || הוספת \(\pi\) מעבירה את הנקודה במעגל היחידה לצד הנגדי – הסימן מתהפך (לזכור בעל פה)
\frac{\sin x}{x-\pi}=\frac{-\sin t}{t} || מציבים
! \to-1 || \(\frac{\sin t}{t}\to1\) (בדף הנוסחאות), עם המינוס
</steps>""",
    [r"התבנית \(\frac{\sin\square}{\square}\) דורשת אותו ביטוי בשני המקומות. כאן ב-sin יש x ובמכנה \(x-\pi\); ו-\(\sin x=-\sin(x-\pi)\).",
     r"\(\frac00\) אינו 0 – זה מקרה בלתי מוגדר.", "",
     r"\(\frac00\) לא אומר 'לא קיים': אחרי ההחלפה \(t=x-\pi\) מקבלים \(-1\) משני הצדדים."],
    lambda: match(L(e13, pi), [1, 0, -1, DNE]))

# 14
vals14 = [L((sp.exp(3 * x) - 1) / x, 0), L((1 + 2 / x)**x, oo), L(sp.log(1 + 5 * x) / x, 0), L((x**6 - 1) / (x - 1), 1)]
E.q("השוואה בין גבולות מפורסמים", "r-famous-other",
    r"איזה מהגבולות הבאים הוא <b>הגדול ביותר</b>?",
    [r"\(\displaystyle\lim_{x\to0}\frac{e^{3x}-1}{x}\)", r"\(\displaystyle\lim_{x\to\infty}\left(1+\frac2x\right)^x\)",
     r"\(\displaystyle\lim_{x\to0}\frac{\ln(1+5x)}{x}\)", r"\(\displaystyle\lim_{x\to1}\frac{x^6-1}{x-1}\)"], 1,
    r"""<steps>
\frac{e^{3x}-1}{x}=3\cdot\frac{e^{3x}-1}{3x}\to3 || א': \(\frac{e^\square-1}{\square}\to\ln e=1\) (בדף הנוסחאות, נוסחה 3)
\left(1+\frac2x\right)^x=\left[\left(1+\frac{2}{x}\right)^{\frac x2}\right]^2\to e^2 || ב': \(\square=\frac x2\) ו-\(\left(1+\frac1\square\right)^\square\to e\) (בדף הנוסחאות, נוסחה 7)
\frac{\ln(1+5x)}{x}=5\cdot\frac{\ln(1+5x)}{5x}\to5 || ג': \(\frac{\ln(1+\square)}{\square}\to1\) (בדף הנוסחאות, נוסחה 4)
\frac{x^6-1}{x-1}\to6 || ד': \(\frac{x^n-1}{x-1}\to n\) (בדף הנוסחאות, נוסחה 1)
e\approx2.718\ \Rightarrow\ e^2\approx7.39 || מעריכים: \(e^2\) קצת יותר מ-7 (לזכור בעל פה: \(e\approx2.718\))
! 3\lt5\lt6\lt e^2 || הגדול ביותר – ב'
</steps>""",
    [r"\(\frac{e^{3x}-1}{x}\to3\) – הקטן מכולם.", "",
     r"\(\frac{\ln(1+5x)}{x}\to5\), פחות מ-6 ומ-\(e^2\approx7.39\).",
     r"\(\frac{x^6-1}{x-1}\to6\). זה פחות מ-\(e^2\approx7.39\) – קל לטעות ולחשוב ש-\(e^2\) 'בערך 5'."],
    lambda: [max(range(4), key=lambda i: float(vals14[i]))] if len(set(float(v) for v in vals14)) == 4 else [])

# 15
e15 = sp.cos(2 * x)**(1 / x**2)
E.q("\\(1^\\infty\\) עם cos", "r-one-inf",
    r"ערכו של הגבול \(\displaystyle\lim_{x\to0}\left(\cos2x\right)^{\frac{1}{x^2}}\) הוא:",
    [r"\(e^{-2}\)", r"\(e^{2}\)", r"\(e^{-\frac12}\)", r"\(1\)"], 0,
    r"""<steps>
\cos0=1,\ \ \frac{1}{x^2}\to\infty || הבסיס שואף ל-1 והמעריך לאינסוף – \(1^\infty\)
\alpha=\cos2x-1,\ \ \beta=\frac{1}{x^2} || \(\alpha\) = הבסיס פחות 1 (שלילי!), \(\beta\) = המעריך
\alpha\beta=\frac{\cos2x-1}{x^2}=-\frac{1-\cos2x}{x^2} || מוציאים מינוס
\frac{(1-\cos2x)(1+\cos2x)}{x^2(1+\cos2x)} || מחשבים את \(\frac{1-\cos2x}{x^2}\): כופלים מונה ומכנה ב-\(1+\cos2x\) (כפל ב-1)
=\frac{1-\cos^22x}{x^2(1+\cos2x)} || הפרש ריבועים במונה (בדף הנוסחאות)
=\frac{\sin^22x}{x^2(1+\cos2x)} || \(\sin^2\square+\cos^2\square=1\) (לזכור בעל פה)
=\left(\frac{\sin2x}{x}\right)^2\cdot\frac{1}{1+\cos2x} || מפרידים לשני גורמים
\frac{\sin2x}{x}\to2 || \(\frac{\sin ax}{bx}\to\frac ab\) (בדף הנוסחאות)
\frac{1}{1+\cos2x}\to\frac{1}{1+1}=\frac12 || מציבים: \(\cos0=1\)
\frac{1-\cos2x}{x^2}\to2^2\cdot\frac12=2 || מכפלת הגבולות
\alpha\beta\to-2 || עם המינוס
! \lim=e^{-2} || \(e^{\lim\alpha\beta}\) (לזכור בעל פה)
</steps>""",
    ["", r"שכחו שהבסיס קטן מ-1: \(\alpha=\cos2x-1\) שלילי, ולכן המעריך של e שלילי.",
     r"השתמשו ב-\(\frac{1-\cos x}{x^2}\to\frac12\) כאילו הזווית היא x. עם \(2x\) יוצא \(\frac{1-\cos2x}{x^2}\to2\).",
     r"\(1^\infty\) הוא מקרה בלתי מוגדר, לא 1."],
    lambda: match(L(e15, 0), [sp.exp(-2), sp.exp(2), sp.exp(-R(1, 2)), 1]))

E.save()
