"""将访谈 Markdown 转为带绿色时间线的独立 HTML 页面。"""
import argparse
import re
from pathlib import Path
import markdown

p = argparse.ArgumentParser()
p.add_argument("note", type=Path)
args = p.parse_args()
source = args.note.read_text(encoding="utf-8")
source = re.sub(r"(?m)^(\d+)\. 🟢 (.+)$",
                r'\1. <span class="timeline-title">\2</span>', source)
body = markdown.markdown(source, extensions=["tables", "fenced_code", "sane_lists"])
html = """<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>访谈笔记</title>
<style>
:root { color-scheme: light dark; }
body { max-width: 850px; margin: 32px auto; padding: 0 22px 50px;
       font: 16px/1.65 -apple-system, BlinkMacSystemFont, "PingFang SC", sans-serif; }
.timeline-title { color: #16803c; }
ol > li { margin: 5px 0; }
li ul { margin: 2px 0 5px; padding-left: 1.4em; }
li ul li { margin: 0; }
h2 { margin-top: 1.6em; }
a { color: #3478cb; }
table { border-collapse: collapse; }
td, th { border: 1px solid #8886; padding: 5px 9px; }
@media (prefers-color-scheme: dark) {
 .timeline-title { color: #68cf86; }
}
</style></head><body>""" + body + "</body></html>"
out = args.note.with_suffix(".html")
out.write_text(html, encoding="utf-8")
print(out)
