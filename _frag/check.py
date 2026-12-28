import io, re, sys
p = r"C:\Users\常友善\Doubao\chats\2026-12-28\new-chat-1\流行病学-期末速查.html"
t = io.open(p, encoding="utf-8").read()
pairs = ["section", "div", "table", "figure", "form", "details", "fieldset", "ul", "ol", "nav", "main", "svg", "g", "thead", "tbody", "tr", "p", "label", "callout"]
for tag in ["section", "div", "table", "figure", "form", "details", "fieldset", "ul", "ol", "nav", "main", "tbody", "thead"]:
    o = len(re.findall(r"<" + tag + r"[\s>]", t))
    c = len(re.findall(r"</" + tag + r">", t))
    print(tag, o, c, "OK" if o == c else "MISMATCH")
print("forms with data-review-question:", len(re.findall(r"data-review-question", t)))
print("exam questions:", len(re.findall(r'data-review-label="模拟卷', t)))
print("chapter counts:", re.findall(r'id="(ch\d+)"[^>]*data-review-count="(\d+)"', t))
print("body count:", re.search(r'data-review-count="(\d+)"', t).group(1))
print("bytes:", len(t.encode("utf-8")))
# unclosed p check (p cannot nest; count <p and </p
print("<p:", len(re.findall(r"<p[\s>]", t)), "</p>:", len(re.findall(r"</p>", t)))
print("stray 30 条:", t.count("30 条"), "44 条:", t.count("44 条"))
