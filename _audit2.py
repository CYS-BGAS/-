import io, re
p = r"C:\Users\常友善\Doubao\chats\2026-12-28\new-chat-1\流行病学-题库原题.html"
t = io.open(p, encoding="utf-8").read()
blocks = [m.group(0) for m in re.finditer(r'<form id="ch\d-q\d+".*?</form>', t, re.S)]
stat, bad = {}, []
for b in blocks:
    n = len(re.findall(r'type="radio"', b))
    stat[n] = stat.get(n, 0) + 1
    ans = re.search(r"data-answer='\[\"([A-E])\"\]'", b)
    if not ans:
        bad.append(("noanswer", b[:70]))
    else:
        vals = re.findall(r'value="([A-E])"', b)
        if ans.group(1) not in vals:
            bad.append(("answer-not-option", ans.group(1), vals, b[:70]))
print("forms", len(blocks))
print("options per question", stat)
print("bad", len(bad))
for x in bad[:6]:
    print(x)
