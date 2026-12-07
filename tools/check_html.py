# -*- coding: utf-8 -*-
"""Sanity checks for the site pages.  Usage: python tools/check_html.py [docs/*.html]
- tags balanced (void elements ignored), no duplicate ids, every in-page #anchor exists
- KaTeX delimiters balanced: \\( … \\) and \\[ … \\] (and no $…$ math)
- no unexpanded source macros (<steps>, <check>, <cq>, {{fig:…}})
"""
import sys, re, glob, os
from html.parser import HTMLParser

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr",
        "path", "circle", "line", "rect", "stop", "polyline", "polygon", "ellipse", "use"}


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.errs, self.ids, self.hrefs = [], [], {}, []
        self.text = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            if a["id"] in self.ids:
                self.errs.append("duplicate id %r (line %d)" % (a["id"], self.getpos()[0]))
            self.ids[a["id"]] = 1
        if a.get("href", "").startswith("#"):
            self.hrefs.append((a["href"][1:], self.getpos()[0]))
        if tag not in VOID:
            self.stack.append((tag, self.getpos()[0]))

    def handle_startendtag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            if a["id"] in self.ids:
                self.errs.append("duplicate id %r" % a["id"])
            self.ids[a["id"]] = 1

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack:
            self.errs.append("stray </%s> line %d" % (tag, self.getpos()[0]))
            return
        t, ln = self.stack[-1]
        if t == tag:
            self.stack.pop()
            return
        # p is closed implicitly by block elements in HTML; report everything else
        self.errs.append("</%s> at line %d closes <%s> opened at line %d" % (tag, self.getpos()[0], t, ln))
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, d):
        self.text.append(d)


def check(path):
    src = open(path, encoding="utf-8").read()
    p = P()
    p.feed(src)
    errs = list(p.errs)
    for t, ln in p.stack:
        if t not in ("html", "body", "head"):
            errs.append("unclosed <%s> from line %d" % (t, ln))
    for h, ln in p.hrefs:
        if h and h not in p.ids:
            errs.append("link to missing #%s (line %d)" % (h, ln))
    body = re.sub(r"<script.*?</script>", "", src, flags=re.S)
    body = re.sub(r"<style.*?</style>", "", body, flags=re.S)
    text = re.sub(r"<[^>]+>", "", body)
    for a, b in (("\\(", "\\)"), ("\\[", "\\]")):
        depth, pos = 0, 0
        for m in re.finditer(re.escape(a) + "|" + re.escape(b), text):
            if m.group() == a:
                if depth:
                    errs.append("nested/unclosed %s near: %r" % (a, text[max(0, m.start() - 60):m.start() + 20]))
                depth += 1
            else:
                if not depth:
                    errs.append("%s without %s near: %r" % (b, a, text[max(0, m.start() - 60):m.start() + 20]))
                depth = max(0, depth - 1)
        if depth:
            errs.append("unclosed %s at end" % a)
    if re.search(r"(?<!\\)\$[^$\s][^$]*\$", text):
        errs.append("found $…$ – use \\( \\) instead")
    for bad in ("<steps>", "<check>", "<cq>", "{{fig:"):
        if bad in src:
            errs.append("unexpanded macro " + bad)
    n_math = len(re.findall(r"\\\(|\\\[", text))
    print("%s: %d ids, %d math blocks, %s" % (os.path.basename(path), len(p.ids), n_math, "OK" if not errs else "%d problems" % len(errs)))
    for e in errs:
        print("   ", e)
    return not errs


if __name__ == "__main__":
    files = sys.argv[1:] or glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "*.html"))
    ok = all([check(f) for f in files])
    sys.exit(0 if ok else 1)
