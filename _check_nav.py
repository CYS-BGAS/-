import io, re
p = r"C:\Users\常友善\Doubao\chats\2026-12-28\new-chat-1\流行病学-题库原题.html"
t = io.open(p, encoding="utf-8").read()
nav = t[t.index('<nav class="review-toc"'):t.index("</nav>") + 6]
print(nav[:1200])
print("---- links ----")
print(re.findall(r'href="#([a-z0-9]+)"', nav))
print("---- ids ----")
print(re.findall(r'id="(ch\d|open|sources)"', t)[:12])
print("---- toc-sub ----")
m = re.search(r'<p class="toc-sub">(.*?)</p>', nav)
print(m.group(1) if m else "none")
