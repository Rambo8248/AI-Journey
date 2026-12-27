"""AI Journey 网站的页面布局与首页。"""
from html import escape
from urllib.parse import quote
import posixpath


def path_url(path):
    return quote(path, safe="/")


def relative(dest, current):
    return path_url(posixpath.relpath(dest, posixpath.dirname(current) or "."))


LOGO = """<svg class="brand-mark" viewBox="0 0 36 36" aria-hidden="true"><rect width="36" height="36" rx="10" fill="#164b3c"/><path d="M8 25 18 8l10 17h-5l-5-9-5 9z" fill="#c6ed89"/><path d="M15 25h6" stroke="#c6ed89" stroke-width="2" stroke-linecap="round"/></svg>"""
ARROW = '<span aria-hidden="true">↗</span>'


def layout(title, content, current, entries, groups):
    root = posixpath.relpath(".", posixpath.dirname(current) or ".")
    root = "" if root == "." else root + "/"
    home = current == "index.html"
    nav = "".join(
        f'<a href="{root}index.html#{anchor}">{label}</a>'
        for anchor, label in [("courses", "课程"), ("papers", "论文"), ("interviews", "访谈"), ("history", "AI 历史"), ("library", "知识图谱")]
    )
    sidebar = ""
    if not home:
        sections = ""
        for key, name in sorted(groups.items()):
            items = [e for e in entries if e["group"] == key]
            if not items:
                continue
            links = "".join(
                f'<a href="{relative(e["path"], current)}"'
                + (' aria-current="page"' if e["path"] == current else "")
                + f'>{escape(e["title"])}</a>' for e in items
            )
            sections += f'<details open><summary>{escape(name)}</summary><div class="nav-items">{links}</div></details>'
        sidebar = f'<aside id="sidebar"><div class="side-caption">LIBRARY INDEX</div><nav>{sections}</nav></aside>'
    shell = "home-shell" if home else "shell"
    return f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#f6f5ef"><title>{escape(title)} · AI Journey</title>
<link rel="stylesheet" href="{root}style.css"></head>
<body data-root="{root}"><header class="topbar"><div class="topbar-inner">
<a class="brand" href="{root}index.html">{LOGO}<span>AI Journey<small>RESEARCH LIBRARY</small></span></a>
<nav class="top-nav" aria-label="主导航">{nav}</nav>
<div class="header-actions"><label class="search"><svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="8.5" cy="8.5" r="5.5"/><path d="m13 13 4 4"/></svg><input id="search" type="search" placeholder="搜索知识库" autocomplete="off" aria-label="搜索知识库"><kbd>/</kbd></label>
{'' if home else '<button id="menu" aria-expanded="false" aria-controls="sidebar">目录</button>'}</div>
</div></header>
<div id="results" hidden></div><div class="{shell}">{sidebar}<main>{content}</main></div>
<footer><span>AI Journey</span><span>Research Library · 持续更新的学习知识库</span></footer>
<script src="{root}search-index.js"></script><script src="{root}app.js"></script></body></html>'''


def home_page(entries, groups):
    def href(e):
        return path_url(e["path"])
    def find(key):
        return next((e for e in entries if e["group"] == key), None)
    import re
    courses = sorted(
        [e for e in entries if e["group"] in {"01","02","03","04","05","06","07"}
         and re.search(r"/\d{2}-", e["path"])],
        key=lambda e: int(re.search(r"/(\d{2})-", e["path"])[1])
    )
    paper = find("09")
    interview = find("12")
    start = href(courses[0]) if courses else "#library"
    hero = f'''<section class="hero">
<div class="hero-copy"><div class="eyebrow"><i></i> AI JOURNEY <b></b> 研究知识库</div>
<h1>探索 AI 的<br><em>技术疆域</em></h1>
<p>从基础原理到前沿研究，连接课程、论文与一线访谈。</p>
<a class="primary" href="{start}">开始学习 <span>→</span></a></div>
<div class="hero-art"><img src="orbit.svg" alt="抽象的神经网络球体与轨道图谱"></div>
<div class="hero-foot"><span>FIELD NOTES / 001</span><span>知识图谱 · 持续更新</span></div>
</section>'''
    lesson_rows = ""
    for i, e in enumerate(courses[:6], 1):
        title = e["title"].split("：", 1)[-1]
        desc = "建立模型生成流程的整体认知" if i == 1 else "理解查询、键、值与注意力计算" if i == 2 else "阅读课程笔记"
        lesson_rows += f'''<a class="lesson-row" href="{href(e)}"><span class="lesson-num">{i:02}</span>
<span class="lesson-text"><small>基础课程 / LESSON {i:02}</small><strong>{escape(title)}</strong><span>{desc}</span></span><span class="row-arrow">→</span></a>'''
    side = ""
    if interview:
        side += f'''<a class="feature interview" href="{href(interview)}"><span class="feature-label">INTERVIEW <i>访谈精选</i></span>
<div class="quote-art" aria-hidden="true">“</div><strong>{escape(interview["title"])}</strong><span class="feature-bottom">阅读访谈笔记 {ARROW}</span></a>'''
    if paper:
        side += f'''<a class="feature paper" id="papers" href="{href(paper)}"><span class="feature-label">PAPER <i>论文精读</i></span>
<strong>{escape(paper["title"])}</strong><span class="feature-bottom">阅读论文笔记 {ARROW}</span></a>'''
    library = ""
    for key, name in sorted(groups.items()):
        subset = [e for e in entries if e["group"] == key]
        if not subset:
            continue
        library += f'''<a class="topic" href="topics/{key}.html"><span class="topic-id">{key}</span><strong>{escape(name)}</strong><small>{len(subset)} 篇</small><span>↗</span></a>'''
    return f'''<div class="home-content">{hero}
<div class="section-heading" id="courses"><div><p class="kicker">01 / LEARNING PATH</p><h2>从基础开始</h2></div><a href="docs/学习路线.html">查看完整学习路线 →</a></div>
<div class="home-grid"><section class="lesson-list">{lesson_rows}</section><div class="feature-stack" id="interviews">{side}</div></div>
<div class="section-heading" id="history"><div><p class="kicker">HISTORY / AI</p><h2>AI 历史</h2></div><a href="topics/13.html">浏览历史专题 →</a></div>
<div class="section-heading" id="library"><div><p class="kicker">02 / KNOWLEDGE INDEX</p><h2>知识图谱</h2></div><span class="section-meta">{len(entries)} 篇文档</span></div>
<div class="topic-grid">{library}</div></div>'''
