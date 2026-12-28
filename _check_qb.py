import io, re
t = io.open(r"C:\Users\常友善\Doubao\chats\2026-12-28\new-chat-1\流行病学-题库原题.html", encoding="utf-8").read()
print("bytes", len(t.encode("utf-8")))
print("forms", len(re.findall(r"data-review-question", t)))
for tag in ["section", "div", "table", "form", "details", "fieldset", "main", "nav"]:
    o = len(re.findall(r"<" + tag + r"[\s>]", t)); c = len(re.findall(r"</" + tag + r">", t))
    print(tag, o, c, "OK" if o == c else "MISMATCH")
print("body count", re.search(r'data-review-count="(\d+)"', t).group(1))
print("sections", re.findall(r'id="(ch\d|sources|open)"[^>]*data-review-count="(\d+)"', t))
print("p", t.count("<p"), t.count("</p>"))
