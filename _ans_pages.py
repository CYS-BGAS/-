# -*- coding: utf-8 -*-
import json, os
BASE = r"C:\Users\常友善\Doubao\chats\2026-12-28\new-chat-1"
OCR = os.path.join(BASE, "_ocr")
CH = [("ch2", 15, 23), ("ch3", 24, 39), ("ch4", 40, 69), ("ch5", 70, 80),
      ("ch6", 81, 95), ("ch7", 96, 103), ("ch8", 104, 115)]
for cid, a, b in CH:
    pages = []
    for p in range(a, b + 1):
        f = os.path.join(OCR, "p%03d.json" % p)
        if os.path.exists(f):
            lines = json.load(open(f, encoding="utf-8"))["lines"]
            if any("参考答案" in l for l in lines):
                pages.append(p)
    print(cid, "答案区起始页", pages)
