# -*- coding: utf-8 -*-
import sys, collections
sys.argv = ["x"]
import importlib.util as u
spec = u.spec_from_file_location("b", r"C:\Users\常友善\Doubao\chats\2026-12-28\new-chat-1\_build.py")
b = u.module_from_spec(spec); spec.loader.exec_module(b)

for cid, cname, title, a, bb in b.CH:
    r = b.build_chapter(cid, cname, title, a, bb)
    if r is None:
        print(cid, "incomplete"); continue
    ns = [q["n"] for q in r["qs"]]
    dup = [k for k, v in collections.Counter(ns).items() if v > 1]
    print("==", cid, "kept", len(r["qs"]), "range", min(ns), max(ns), "dups", dup)
    for q in r["qs"][:2] + r["qs"][-2:]:
        print("  Q%d" % q["n"], q["stem"][:50], "| ANS", q["ans"], "| EXP", " ".join(q["exp"])[:60])
