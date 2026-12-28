# -*- coding: utf-8 -*-
import io, re
t = io.open(r"C:\Users\常友善\Doubao\chats\2026-12-28\new-chat-1\流行病学-题库原题.html", encoding="utf-8").read()
blocks = [m.group(0) for m in re.finditer(r'<form id="ch4-q\d+".*?</form>', t, re.S)]
ans = {}
for b in blocks:
    n = int(re.search(r'id="ch4-q(\d+)"', b).group(1))
    ans[n] = re.search(r'data-answer=\'\["([A-E])"\]\'', b).group(1)
print("ch4 答案序列：")
line = []
for n in sorted(ans):
    line.append("%d.%s" % (n, ans[n]))
    if len(line) % 12 == 0:
        print("  " + "  ".join(line)); line = []
print("  " + "  ".join(line))
print()
print("新增段 99–124 题干前 40 字：")
for b in blocks:
    n = int(re.search(r'id="ch4-q(\d+)"', b).group(1))
    if 99 <= n <= 124:
        leg = re.search(r"<legend>(.*?)</legend>", b, re.S).group(1)
        nopt = len(re.findall(r'type="radio"', b))
        print("  %d [%d项] %s" % (n, nopt, leg[:46]))
