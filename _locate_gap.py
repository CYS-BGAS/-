# -*- coding: utf-8 -*-
import json, os, re
BASE = r"C:\Users\常友善\Doubao\chats\2026-12-28\new-chat-1"
OCR = os.path.join(BASE, "_ocr")
CH = {"ch2": (15, 23), "ch3": (24, 39), "ch4": (40, 69), "ch5": (70, 80),
      "ch6": (81, 95), "ch7": (96, 103), "ch8": (104, 115)}
WANT = {"ch3": [32], "ch4": [79], "ch5": [4, 7, 12, 17, 18, 20, 23, 25, 28, 29, 35, 37, 40],
        "ch6": [3, 7, 8, 17, 18, 19, 27, 28, 30, 32, 34, 36], "ch8": [10, 13, 14, 15, 18, 40]}
for cid, nums in WANT.items():
    a, b = CH[cid]
    for n in nums:
        where = []
        for p in range(a, b + 1):
            f = os.path.join(OCR, "p%03d.json" % p)
            if not os.path.exists(f):
                continue
            lines = json.load(open(f, encoding="utf-8"))["lines"]
            if any(re.match(r"^\s*%d\s*[．.、]" % n, l) for l in lines):
                where.append(p)
        print(cid, n, "→ PDF 页", where, "书页", [w - 4 for w in where])
