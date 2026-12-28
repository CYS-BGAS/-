import pymupdf, os, glob

src = r"D:\流行病学"
out = os.path.join(src, "_txt")
os.makedirs(out, exist_ok=True)

files = {
    "S4": "2 疾病分布202611（纪颖）.pdf",
    "S5": "3 描述性研究（现况和生态）口腔专业202611.pdf",
    "S6": "5 队列研究_李宏田.pdf",
    "S7": "6 实验研究2h202611（删）.pdf",
    "S8": "7 诊断-2026秋季（给学生）.pdf",
    "S9": "8 偏倚及控制202612 .pdf",
    "S10": "9 病因推断202612.pdf",
    "S11": "10 传染病预防控制（本科2026-1201）.pdf",
    "S12": "11 Meta分析-马德福.pdf",
}

for tag, name in files.items():
    path = os.path.join(src, name)
    doc = pymupdf.open(path)
    lines = []
    for i, page in enumerate(doc, 1):
        text = page.get_text("text").strip()
        text = "\n".join(l.strip() for l in text.splitlines() if l.strip())
        lines.append(f"=== P{i} ===\n{text}")
    dst = os.path.join(out, f"{tag}.txt")
    with open(dst, "w", encoding="utf-8") as f:
        f.write(f"# {tag} {name} | pages={doc.page_count}\n")
        f.write("\n".join(lines))
    print(tag, doc.page_count, os.path.getsize(dst))
    doc.close()
