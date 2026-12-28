# -*- coding: utf-8 -*-
import io, re
p = r"C:\Users\常友善\Doubao\chats\2026-12-28\new-chat-1\流行病学-题库原题.html"
t = io.open(p, encoding="utf-8").read()
m = re.search(r"未收录的题号</p>\s*<p>(.*?)</p>", t, re.S)
print(m.group(1) if m else "未找到")
print()
print("题目条数统计（按章）：", re.findall(r'data-review-section data-review-count="(\d+)"', t))
