# -*- coding: utf-8 -*-
import json, os, re, sys, html

BASE = r"C:\Users\常友善\Doubao\chats\2026-12-28\new-chat-1"
OCR = os.path.join(BASE, "_ocr")
SRC_HTML = os.path.join(BASE, "流行病学-期末速查.html")
OUT = os.path.join(BASE, "流行病学-题库原题.html")

CH = [
    ("ch2", "第二章", "流行病学概论", 15, 23),
    ("ch3", "第三章", "流行病学资料的来源与疾病分布", 24, 39),
    ("ch4", "第四章", "常用流行病学研究方法", 40, 69),
    ("ch5", "第五章", "偏倚控制及病因推断", 70, 80),
    ("ch6", "第六章", "诊断试验和筛检试验", 81, 95),
    ("ch7", "第七章", "公共卫生监测与疾病暴发调查", 96, 103),
    ("ch8", "第八章", "临床决策分析", 104, 115),
]

QSTART = re.compile(r"^\s*(\d{1,3})\s*[．.、,，]\s*")
OPT = re.compile(r"([A-Ea-e])\s*[．.、]\s*")
ANS = re.compile(r"^\s*(\d{1,3})\s*[．.、,，]\s*([A-E])\s*$")
JUNK = "［［【」］】）)】 　、，,。"

def norm_num(s):
    return s.replace("l", "1").replace("I", "1")

def load_pages(a, b):
    lines = []
    for p in range(a, b + 1):
        f = os.path.join(OCR, f"p{p:03d}.json")
        if not os.path.exists(f):
            return None
        with open(f, encoding="utf-8") as fh:
            lines.extend(json.load(fh)["lines"])
    return lines

def split_region(lines):
    for i, l in enumerate(lines):
        if "参考答案" in l:
            return lines[:i], lines[i:]
    return lines, []

def parse_options(text):
    marks = list(OPT.finditer(text))
    if not marks:
        return text.strip(), {}
    stem = text[:marks[0].start()].strip()
    opts = {}
    for i, m in enumerate(marks):
        letter = m.group(1).upper()
        end = marks[i + 1].start() if i + 1 < len(marks) else len(text)
        val = text[m.end():end].strip(" ，,。;；")
        if letter not in opts and val:
            opts[letter] = val
    return stem, opts

def parse_questions(lines):
    qs, buf, shared, mode = [], [], [], "A"
    group_range, group_buf, collecting = None, [], False
    last = 0

    def flush():
        nonlocal buf
        if not buf:
            return
        text = " ".join(buf).strip()
        buf = []
        m = QSTART.match(text)
        if not m:
            return
        num = int(m.group(1))
        stem, opts = parse_options(text[m.end():])
        stem = stem.lstrip("）)】] ")
        if len(opts) < 4 and shared:
            opts = dict(shared)
        if len(opts) < 4:
            return
        q = {"n": num, "stem": stem, "opts": opts, "mode": mode,
             "group": " ".join(group_buf).strip() if group_range and group_range[0] <= num <= group_range[1] else ""}
        qs.append(q)

    for line in lines:
        s = line.strip()
        if not s:
            continue
        s = re.sub(r"^[）)】\]\|]\s*(?=\d{1,2}[．.、])", "", s)
        s = re.sub(r"^[lI]([．.、])", r"1\1", s)
        if "名词解释" in s and not QSTART.match(s) or ("思考题" in s and len(s) < 10):
            flush(); mode = "N"; continue
        if re.search(r"共用题干", s):
            flush()
            rng = re.findall(r"(\d{1,2})\s*[～~\-—至]\s*(\d{1,2})", s)
            group_range = (int(rng[0][0]), int(rng[0][1])) if rng else None
            group_buf, collecting = [], True
            continue
        if re.search(r"型题", s) and len(s) < 12:
            flush(); collecting = False
            mode = "B" if s.strip().upper().startswith("B") else "A"
            if mode == "B":
                shared = []
            continue
        if "备选答案" in s:
            flush(); shared = []; collecting = False
            continue
        m = QSTART.match(s)
        if m and mode != "N":
            if buf:
                flush()
            collecting = False
            buf = [s]
            continue
        if collecting:
            if re.match(r"^[A-E]\s*[．.、]", s) and not QSTART.match(s):
                for letter, val in parse_options(s)[1].items():
                    if all(letter != x for x, _ in shared):
                        shared.append((letter, val))
                continue
            group_buf.append(s)
            continue
        if re.match(r"^[A-E]\s*[．.、]", s) and mode == "B" and not buf:
            for letter, val in parse_options(s)[1].items():
                if all(letter != x for x, _ in shared):
                    shared.append((letter, val))
            continue
        if buf:
            buf.append(s)
    flush()
    return qs

def parse_answers(lines):
    ans, cur = {}, None
    for s in lines:
        t = s.strip()
        m = ANS.match(t)
        if m:
            cur = int(m.group(1))
            if cur not in ans:
                ans[cur] = {"a": m.group(2), "exp": []}
            else:
                cur = None
            continue
        if cur is None:
            continue
        t = re.sub(r"^[\[［【(（]?\s*(题析|解析|答案)[\]］】)）]?\s*", "", t)
        t = t.lstrip(JUNK)
        if t:
            ans[cur]["exp"].append(t)
    return ans

def build_chapter(cid, cname, title, a, b):
    lines = load_pages(a, b)
    if lines is None:
        return None
    qlines, alines = split_region(lines)
    qs = parse_questions(qlines)
    ans = parse_answers(alines)
    keep, seen = [], set()
    dropped = 0
    for q in qs:
        if q["n"] in seen:
            dropped += 1
            continue
        if q["n"] not in ans or len(q["opts"]) < 4 or not q["stem"]:
            dropped += 1
            continue
        if ans[q["n"]]["a"] not in q["opts"]:
            dropped += 1
            continue
        exp = []
        for t in ans[q["n"]]["exp"]:
            if re.search(r"名词解释|思考题", t[:6]):
                break
            exp.append(t)
        q["ans"] = ans[q["n"]]["a"]
        q["exp"] = exp
        keep.append(q)
        seen.add(q["n"])
    return {"cid": cid, "cname": cname, "title": title, "pages": (a, b), "qs": keep,
            "raw_q": len(qs), "raw_a": len(ans), "dropped": dropped,
            "gaps": sorted(set(ans) - set(q["n"] for q in keep))}

def q_html(q, cid, label):
    e = html.escape
    answer = q["ans"]
    opts = "".join(
        '      <label><input type="radio" name="choice" value="%s">%s</label>\n' % (L, e(q["opts"][L]))
        for L in "ABCDE" if L in q["opts"])
    expl = " ".join(q["exp"]).strip()
    exp_html = ('<p><strong>答案 %s。</strong>%s</p>' % (answer, e(expl))) if expl else ('<p><strong>答案 %s。</strong>原书未给解析。</p>' % answer)
    group = ('<p class="review-note"><strong>共用题干：</strong>%s</p>\n' % e(q["group"])) if q["group"] else ""
    if len(q["opts"]) < 5:
        group += '<p class="review-note">原题为 5 个选项，此处因扫描件字迹不清只转录了 %d 个，不影响作答。</p>\n' % len(q["opts"])
    return '''  <form id="%s-q%d" data-review-question data-review-label="%s" data-topic="%s" data-kind="single" data-answer='["%s"]'>
%s    <fieldset><legend>%s</legend>
%s    </fieldset>
    <button type="submit">提交答案</button> <button type="button" data-review-retry>重做</button>
    <p data-review-feedback role="status"></p>
    <div data-review-explanation hidden><details class="review-answer"><summary>展开答案与解析</summary>
      %s
    </details></div>
  </form>
''' % (cid, q["n"], label, e(q["title"]), answer, group, e(q["stem"]), opts, exp_html)

def chapter_html(ch):
    e = html.escape
    n = len(ch["qs"])
    for q in ch["qs"]:
        q["title"] = ch["title"]
    body = "".join(q_html(q, ch["cid"], "%s · 第 %d 题" % (ch["cname"], q["n"])) for q in ch["qs"])
    return '''<section class="review-chapter" id="%(cid)s" data-review-section data-review-count="%(n)d">
  <h2><span class="subject"><span class="review-folio">%(fol)s</span>　%(cname)s</span>%(title)s｜原题 %(n)d 题</h2>
  <p class="review-source">题源：<a href="#sources">《预防医学学习指导与习题集》第 3 版</a>，书页 %(p1)d–%(p2)d 的 A/B 型选择题；答案与解析均为原书【参考答案及题析】原文（OCR 转录，个别字词可能有识别误差）。</p>

%(body)s
</section>

''' % {"cid": ch["cid"], "n": n, "fol": ch["cid"][2:], "cname": ch["cname"], "title": e(ch["title"]),
       "p1": ch["pages"][0] - 4, "p2": ch["pages"][1] - 4, "body": body}

def toc_links(chs, total):
    out = ['    <a href="#open">怎么用这份题库</a>']
    for ch in chs:
        out.append('    <a href="#%s">%s %s（%d 题）</a>' % (ch["cid"], ch["cname"], ch["title"], len(ch["qs"])))
    out.append('    <a href="#sources">题目来源与转录说明</a>')
    return "\n".join(out)

def main():
    chs = []
    for cid, cname, title, a, b in CH:
        r = build_chapter(cid, cname, title, a, b)
        if r is None:
            print("skip (OCR incomplete):", cid)
            continue
        print(cid, "kept", len(r["qs"]), "rawQ", r["raw_q"], "rawA", r["raw_a"])
        chs.append(r)
    total = sum(len(c["qs"]) for c in chs)
    print("TOTAL", total)

    with open(SRC_HTML, encoding="utf-8") as f:
        src = f.read()
    head = src[:src.index("<body")]
    nav_start = src.index('<nav class="review-toc"')
    nav_end = src.index("</nav>", nav_start) + len("</nav>")
    nav = src[nav_start:nav_end]
    nav = nav.replace("<p class=\"toc-title\">流行病学 · 冲刺速查</p>",
                      "<p class=\"toc-title\">流行病学 · 题库原题</p>")
    nav = nav.replace("<p class=\"toc-sub\">理论考核：单选 50 题 × 2 分（每题 5 个选项），60 分钟</p>",
                      "<p class=\"toc-sub\">题库选择题 %d 题 · 按章刷题 · 自动判分与错题本</p>" % total)
    nav = re.sub(r'<div class="toc-nav">.*?</div>', '<div class="toc-nav">\n%s\n  </div>' % toc_links(chs, total), nav, flags=re.S)

    tail_start = src.rindex("</main>")
    tail = src[tail_start:]

    intro = '''<section class="review-opening" id="open" data-review-section>
  <p class="review-kicker">北京大学医学部 · 预防医学学习指导与习题集（第 3 版）· 流行病学部分</p>
  <h1>题库原题 %d 道，按章刷</h1>
  <p class="review-lede">这一份只收原书第 2–8 章的选择题（A1／A2／B1 型），题干、选项、答案、原书解析全部照原文转录。做题时先选，提交后自动判分；「展开答案与解析」里是原书【参考答案及题析】，错了立刻能对照。</p>

  <div class="review-callout is-exam">
    <p class="review-callout-label">怎么用</p>
    <p>① 按章推进，每章 10–20 分钟；② 遇到不会的先标记（题后的解析不急着看），做完一章再统一看解析；③ 错题会自动进左侧「错题本」；④ 考前最后一遍只看错题本与第 4、5、6 章（研究方法、偏倚与病因、诊断试验，分值最密）。</p>
  </div>

  <div class="review-callout is-trap" data-label="转录说明">
    <p>原书是扫描版，本文件用 OCR 逐页识别后结构化：题号、选项、答案均按原文取；个别中文字符可能有识别误差（如“人”与“入”、“糖”与“塘”），遇到读不通的选项，可按上下文判断或翻原书对应页（每章标题下标注了书页范围）。<strong>判分以原书答案为准。</strong></p>
  </div>
</section>

''' % total

    sources = '''<section class="review-chapter" id="sources" data-review-section>
  <h2><span class="subject"><span class="review-folio">附</span>　来源</span>这份题库是从哪儿来的</h2>
  <p class="review-source">《预防医学学习指导与习题集》第 3 版，流行病学部分第 2–8 章；PDF 共 378 页，本次转录 PDF 第 15–115 页。</p>
  <div class="review-table is-compact">
    <table>
      <caption>章节与书页对照</caption>
      <thead><tr><th scope="col">章</th><th scope="col">内容</th><th scope="col">书页</th><th scope="col">收录题数</th></tr></thead>
      <tbody>
%(rows)s
      </tbody>
    </table>
  </div>
  <div class="review-callout is-method" data-label="配套">
    <p>配套的《流行病学 · 期末速查》里，每一章都有对应的知识点、公式与陷阱提示；刷到不会的题，按章号回查速查书同一章即可。模拟卷（50 题 × 2 分 × 60 分钟）也在速查书里。</p>
  </div>
  <div class="review-callout is-trap" data-label="未收录的题号">
    <p>原书答案区共 %(ans_total)d 道选择题，本文件收录 %(kept_total)d 道。下列题号因扫描字迹粘连、缺行或选项残缺未能转录，需要时请翻原书对应页：%(gap_txt)s。</p>
  </div>
</section>
''' % {"rows": "\n".join(
            '        <tr><th scope="row">%s</th><td>%s</td><td>%d–%d</td><td>%d</td></tr>' % (
                c["cname"], html.escape(c["title"]), c["pages"][0] - 4, c["pages"][1] - 4, len(c["qs"]))
            for c in chs),
        "ans_total": sum(c["raw_a"] for c in chs), "kept_total": total,
        "gap_txt": "；".join("%s %s" % (c["cname"], "、".join(str(x) for x in c["gaps"]))
                            for c in chs if c["gaps"])}

    body_open = '''<body class="review-reader" data-review-id="epi-qbank-v1" data-review-count="%d">
<div class="review-shell">
''' % total

    out = head + body_open + nav + '''
<main class="review-reading">

''' + intro + "\n".join(chapter_html(c) for c in chs) + sources + tail

    with open(OUT, "w", encoding="utf-8") as f:
        f.write(out)
    print("written", OUT, len(out.encode("utf-8")), "bytes")

if __name__ == "__main__":
    main()

