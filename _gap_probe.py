# -*- coding: utf-8 -*-
import json, os, re
OCR = r"C:\Users\常友善\Doubao\chats\2026-12-28\new-chat-1\_ocr"
def show(pages, nums):
    for p in pages:
        f = os.path.join(OCR, "p%03d.json" % p)
        if not os.path.exists(f):
            continue
        lines = json.load(open(f, encoding="utf-8"))["lines"]
        for i, l in enumerate(lines):
            if any(re.search(r"(?:^|\s)%d\s*[．.、]" % n, l) for n in nums):
                print("p%03d #%d: %s" % (p, i, l[:160]))
                for j in range(i + 1, min(i + 4, len(lines))):
                    print("        +%d: %s" % (j, lines[j][:160]))
                print("---")
print("### ch6 缺 3,7,8（题区 p81-86）")
show(range(81, 89), [3, 7, 8])
print("### ch5 缺 4,7（题区 p70-74）")
show(range(70, 75), [4, 7])
