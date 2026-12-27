"""生成可部署的静态 AI Journey 知识网站。"""
from pathlib import Path
from urllib.parse import urlsplit, unquote, quote
import html
import json
import os
import re
import posixpath
import markdown

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "website"
GROUPS = {
    "01": "基础知识", "02": "大模型架构", "03": "训练与推理",
    "04": "智能体与多模态", "05": "AI 基础设施", "06": "具身智能与科学",
    "07": "安全与评估", "08": "公司技术档案", "09": "论文精读",
    "10": "实践", "11": "前沿追踪", "12": "访谈笔记", "13": "AI 历史",
}
sources = [ROOT / "学习路线.md", ROOT / "学习进度.md"]
for folder in sorted(ROOT.iterdir()):
    if not folder.is_dir() or folder.name[:2] not in GROUPS:
        continue
    if folder.name.startswith("12"):
        sources.extend(p for p in sorted((folder / "笔记").rglob("*.md")) if p.name != "README.md")
    else:
        sources.extend(sorted(folder.rglob("*.md")))

def group(p):
    return p.relative_to(ROOT).parts[0][:2] if len(p.relative_to(ROOT).parts) > 1 else "00"

GROUPS["00"] = "学习规划"
mapping = {p.resolve(): "docs/" + p.relative_to(ROOT).with_suffix(".html").as_posix() for p in sources}
esc = html.escape

def urlpath(s):
    return quote(s, safe="/")

def relative(dest, current):
    return urlpath(posixpath.relpath(dest, posixpath.dirname(current) or "."))

def rewrite_links(content, src, current):
    def replace(m):
        raw = html.unescape(m.group(1))
        u = urlsplit(raw)
        if u.scheme or raw.startswith(("#", "//")):
            return m.group(0)
        target = (src.parent / unquote(u.path)).resolve()
        if (target.parent == (ROOT / "09-论文精读" / "论文原文").resolve()
                and target.suffix == ".pdf" and re.fullmatch(r"\d{4}\.\d{4,5}", target.stem)):
            return 'href="https://arxiv.org/pdf/' + target.stem + '"'
        if target in mapping:
            dest = relative(mapping[target], current)
            if u.fragment:
                dest += "#" + u.fragment
            return 'href="' + esc(dest, quote=True) + '"'
        return 'title="此资料未包含在网站中"'
    return re.sub(r'href="([^"]*)"', replace, content)

entries = []
for p in sources:
    raw = p.read_text(encoding="utf-8")
    title = next((line[2:].strip() for line in raw.splitlines() if line.startswith("# ")), p.stem)
    entries.append({"path": mapping[p.resolve()], "title": title, "group": group(p), "source": p, "raw": raw})
entries.sort(key=lambda e: (e["group"], e["path"]))

def link(entry, current):
    return '<a href="' + relative(entry["path"], current) + '">' + esc(entry["title"]) + '</a>'

from 网站页面 import layout, home_page

OUT.mkdir(exist_ok=True)
for e in entries:
    def timeline_block(match):
        number, title, bullets = match.groups()
        bullets = "\n".join("    " + line.lstrip() for line in bullets.splitlines())
        return f'{number}. <span class="timeline-title">{title}</span>\n\n{bullets}\n\n'
    source = re.sub(r"(?m)^(\d+)\. 🟢 ([^\n]+)\n((?:[ ]+- [^\n]+\n?)+)",
                    timeline_block, e["raw"])
    source = source.replace("[本地 PDF](", "[原文 PDF](")
    body = markdown.markdown(source, extensions=["tables", "fenced_code", "sane_lists"])
    body = rewrite_links(body, e["source"], e["path"])
    dest = OUT / e["path"]
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(layout(e["title"], '<article>' + body + '</article>', e["path"], entries, GROUPS), encoding="utf-8")

for key, name in sorted(GROUPS.items()):
    subset = [e for e in entries if e["group"] == key]
    if not subset:
        continue
    current = f"topics/{key}.html"
    items = "".join("<li>" + link(e, current) + "</li>" for e in subset)
    content = "<article><h1>" + esc(name) + "</h1><ul>" + items + "</ul></article>"
    dest = OUT / current
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(layout(name, content, current, entries, GROUPS), encoding="utf-8")

home = home_page(entries, GROUPS)
(OUT / "index.html").write_text(layout("学习首页", home, "index.html", entries, GROUPS), encoding="utf-8")
index = [{"path": e["path"], "title": e["title"], "group": GROUPS[e["group"]],
          "text": re.sub(r"\s+", " ", e["raw"])} for e in entries]
(OUT / "search-index.js").write_text("window.AI_INDEX = " + json.dumps(index, ensure_ascii=False).replace("</", "<\\/") + ";", encoding="utf-8")
print("已生成", len(entries), "篇文档", OUT)
import shutil
for asset in ("style.css", "app.js", "orbit.svg"):
    shutil.copyfile(ROOT / "工具" / "网站资源" / asset, OUT / asset)
