# -*- coding: utf-8 -*-
import sys, re
sys.path.insert(0, r"C:\Users\常友善\Doubao\chats\2026-12-28\new-chat-1")
import _build as B

for cid, cname, title, a, b in B.CH:
    lines = B.load_pages(a, b)
    qlines, alines = B.split_region(lines)
    qs = B.parse_questions(qlines)
    ans = B.parse_answers(alines)
    qmap = {}
    for q in qs:
        qmap.setdefault(q["n"], q)
    kept = set()
    reasons = []
    for q in qs:
        n = q["n"]
        if n in kept:
            reasons.append((n, "dup"))
            continue
        if n not in ans:
            reasons.append((n, "noanswer", len(q["opts"])))
            continue
        if len(q["opts"]) < 4:
            reasons.append((n, "fewopts:%d" % len(q["opts"]), "".join(sorted(q["opts"]))))
            continue
        if ans[n]["a"] not in q["opts"]:
            reasons.append((n, "ans-not-opt", ans[n]["a"], "".join(sorted(q["opts"]))))
            continue
        kept.add(n)
    ans_only = sorted(set(ans) - set(qmap))
    print("==", cid, "答案数", len(ans), "题", len(qmap), "收", len(kept))
    print("   drop:", reasons[:20])
    print("   仅答案无题:", ans_only[:25])
