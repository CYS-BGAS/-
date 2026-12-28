import io, re, os, subprocess, tempfile
p = r"C:\Users\常友善\Doubao\chats\2026-12-28\new-chat-1\流行病学-题库原题.html"
t = io.open(p, encoding="utf-8").read()
scripts = re.findall(r"<script(?![^>]*src=)[^>]*>(.*?)</script>", t, re.S)
print("inline scripts:", len(scripts), [len(s) for s in scripts])
tmp = os.path.join(tempfile.gettempdir(), "qb_check")
os.makedirs(tmp, exist_ok=True)
for i, s in enumerate(scripts):
    f = os.path.join(tmp, "s%d.js" % i)
    io.open(f, "w", encoding="utf-8").write(s)
    r = subprocess.run(["node", "--check", f], capture_output=True, text=True)
    print(i, "ok" if r.returncode == 0 else "FAIL", (r.stderr or "")[:300].replace("\n", " "))
# also verify key runtime hooks exist
for k in ["data-review-question", "data-review-feedback", "data-review-retry", "data-review-progress",
          "data-review-mistakes", "data-review-topics", "data-review-export"]:
    print(k, t.count(k))
