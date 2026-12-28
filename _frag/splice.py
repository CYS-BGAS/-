import io, os, re, shutil

base = r"C:\Users\常友善\Doubao\chats\2026-12-28\new-chat-1"
html = os.path.join(base, "流行病学-期末速查.html")
frag = os.path.join(base, "_frag")

shutil.copyfile(html, os.path.join(frag, "backup.html"))

with io.open(html, "r", encoding="utf-8", newline="") as f:
    lines = f.read().split("\n")

def load(name):
    with io.open(os.path.join(frag, name), "r", encoding="utf-8", newline="") as f:
        txt = f.read()
    if txt.endswith("\n"):
        txt = txt[:-1]
    return txt.split("\n")

def at(n):
    return lines[n - 1].strip()

checks = {
    1444: "<h3>随堂练习</h3>",
    1530: "<h3>随堂练习</h3>",
    1622: "<h3>随堂练习</h3>",
    1863: "<h3>随堂练习</h3>",
    1947: "<h3>随堂练习</h3>",
    2042: "<h3>随堂练习</h3>",
    2126: "<h3>随堂练习</h3>",
    2192: "</section>",
    2235: "</section>",
    2279: "</section>",
}
for n, expect in checks.items():
    assert at(n) == expect, (n, at(n), expect)
assert at(2895).startswith('<section class="review-chapter" id="sources"'), at(2895)
assert at(2925) == "</section>", at(2925)

inserts = {
    1444: "ch1.html",
    1530: "ch2.html",
    1622: "ch3.html",
    1863: "ch5.html",
    1947: "ch6.html",
    2042: "ch7.html",
    2126: "ch8.html",
    2192: "ch9.html",
    2235: "ch10.html",
    2279: "ch11.html",
}
replace_start, replace_end, replace_file = 2895, 2925, "sources.html"

out = []
i = 0
n = len(lines)
while i < n:
    ln = i + 1
    if ln == replace_start:
        out.extend(load(replace_file))
        i = replace_end
        continue
    if ln in inserts:
        out.extend(load(inserts[ln]))
        out.append(lines[i])
        i += 1
        continue
    out.append(lines[i])
    i += 1

text = "\n".join(out)
text = text.replace("考前 30 条", "考前 44 条")

evid = {
    "ch1": "s1 s2 s4",
    "ch2": "s1 s4 s5",
    "ch3": "s1 s6",
    "ch5": "s1 s7",
    "ch6": "s1 s8",
    "ch7": "s1 s9",
    "ch8": "s1 s10",
    "ch9": "s1 s11",
    "ch10": "s1 s12",
    "ch11": "s1 s2 s3 s4 s5 s6 s7 s8 s9 s10 s11 s12",
}
for cid, sources in evid.items():
    pat = re.compile(r'(id="' + cid + r'"[^>]*?data-review-evidence=")([^"]*)(")')
    m = pat.search(text)
    assert m, cid
    text = text[:m.start()] + m.group(1) + sources + m.group(3) + text[m.end():]

with io.open(html, "w", encoding="utf-8", newline="") as f:
    f.write(text)

print("lines", len(out), "bytes", len(text.encode("utf-8")))
for cid in evid:
    print(cid, re.search(r'id="' + cid + r'"[^>]*data-review-evidence="[^"]*"', text).group(0)[:120])
