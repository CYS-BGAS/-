import io, re
from html.parser import HTMLParser

p = r"C:\Users\常友善\Doubao\chats\2026-12-28\new-chat-1\流行病学-题库原题.html"
t = io.open(p, encoding="utf-8").read()

class C(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack, self.problems = [], []
    def handle_starttag(self, tag, attrs):
        if tag in ("p", "div", "section", "form", "table", "details", "fieldset", "main", "nav", "figure", "ul", "li"):
            self.stack.append((tag, self.getpos()))
    def handle_endtag(self, tag):
        if tag in ("p", "div", "section", "form", "table", "details", "fieldset", "main", "nav", "figure", "ul", "li"):
            if self.stack and self.stack[-1][0] == tag:
                self.stack.pop()
            else:
                # find nearest
                idx = None
                for i in range(len(self.stack) - 1, -1, -1):
                    if self.stack[i][0] == tag:
                        idx = i; break
                if idx is None:
                    self.problems.append(("stray end", tag, self.getpos(), t.count("\n", 0, 0)))
                else:
                    for item in self.stack[idx + 1:]:
                        self.problems.append(("unclosed", item[0], item[1], None))
                    del self.stack[idx:]

c = C(); c.feed(t)
print("problems", len(c.problems))
for pr in c.problems[:10]:
    print(pr)
for tag, pos in c.stack[:10]:
    print("left open", tag, pos)

# option stats
forms = re.findall(r"<form id=\"(ch\d-q\d+)\".*?</form>", t, re.S)
stat = {}
for f in forms:
    n = len(re.findall(r'type="radio"', f))
    stat[n] = stat.get(n, 0) + 1
print("options per question", stat)
