const root = document.body.dataset.root || "";
const search = document.getElementById("search");
const results = document.getElementById("results");
search.addEventListener("input", () => {
  const q = search.value.trim().toLowerCase();
  results.replaceChildren();
  results.hidden = !q;
  if (!q) return;
  const words = q.split(/\s+/);
  const matches = (window.AI_INDEX || []).filter(e =>
    words.every(w => (e.title + " " + e.group + " " + e.text).toLowerCase().includes(w)));
  if (!matches.length) results.textContent = "没有找到相关内容";
  for (const e of matches) {
    const a = document.createElement("a");
    a.href = root + e.path.split("/").map(encodeURIComponent).join("/");
    a.textContent = e.title;
    const small = document.createElement("small");
    small.textContent = " · " + e.group;
    a.append(small);
    results.append(a);
  }
});
document.addEventListener("keydown", e => { if (e.key === "Escape") results.hidden = true; });
document.addEventListener("click", e => { if (!results.contains(e.target) && e.target !== search) results.hidden = true; });
const menu = document.getElementById("menu");
if (menu) menu.addEventListener("click", () => {
  const open = document.getElementById("sidebar").classList.toggle("open");
  menu.setAttribute("aria-expanded", String(open));
});
for (const a of document.querySelectorAll("nav a")) {
  if (a.href === location.href.split("#")[0]) a.setAttribute("aria-current", "page");
}

document.addEventListener("keydown", e => { if (e.key === "/" && !["INPUT","TEXTAREA"].includes(document.activeElement.tagName)) { e.preventDefault(); search.focus(); } });
