import type { ChapterMeta, RenderedChapter, Toc } from "../content.ts";
import {
  chapterCount,
  emptyProgress,
  loadProgress,
  saveProgress,
  sectionKey,
  setLast,
  toggleDone,
  type Progress,
} from "./progress.ts";

const sidebar = document.getElementById("sidebar")!;
const content = document.getElementById("content")!;
const overall = document.getElementById("overall")!;

let toc: Toc = { groups: [] };
let progress: Progress = loadProgress(localStorage);
let current: string | null = null;
let observer: IntersectionObserver | null = null;
let lastTimer: number | undefined;
const chapterCache = new Map<string, Promise<RenderedChapter | null>>();

const route = (id: string, section?: string | null) =>
  `#/c/${encodeURIComponent(id)}${section ? `/${encodeURIComponent(section)}` : ""}`;

function el<K extends keyof HTMLElementTagNameMap>(tag: K, attrs: Record<string, string> = {}, text?: string) {
  const node = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) node.setAttribute(k, v);
  if (text !== undefined) node.textContent = text;
  return node;
}

function allChapters(): ChapterMeta[] {
  return toc.groups.flatMap((g) => g.chapters);
}

function commit(next: Progress) {
  progress = next;
  saveProgress(localStorage, progress);
  renderProgress();
}

function toggle(key: string) {
  commit(toggleDone(progress, key));
}

function buildSidebar() {
  sidebar.replaceChildren();
  for (const group of toc.groups) {
    if (group.chapters.length === 0) continue;
    sidebar.append(el("h3", {}, group.title));
    for (const ch of group.chapters) {
      const details = el("details", { class: "chapter", "data-id": ch.id });
      const summary = el("summary");
      summary.append(el("span", { class: "chapter-title" }, ch.title), el("span", { class: "badge" }));
      const list = el("ul", { class: "sections" });
      for (const s of ch.sections) {
        const key = sectionKey(ch.id, s.id);
        const li = el("li", { "data-key": key });
        const box = el("input", { type: "checkbox", "aria-label": `Mark “${s.title}” complete` });
        box.addEventListener("change", () => toggle(key));
        const link = el("a", { href: route(ch.id, s.id) }, s.title);
        link.addEventListener("click", () => document.body.classList.remove("drawer-open"));
        li.append(box, link);
        list.append(li);
      }
      details.append(summary, list);
      sidebar.append(details);
    }
  }
}

function renderProgress() {
  let done = 0;
  let total = 0;
  for (const ch of allChapters()) {
    const count = chapterCount(progress, ch);
    done += count.done;
    total += count.total;
    const badge = sidebar.querySelector<HTMLElement>(`details[data-id="${CSS.escape(ch.id)}"] .badge`);
    if (badge) {
      badge.textContent = `${count.done}/${count.total}`;
      badge.classList.toggle("complete", count.total > 0 && count.done === count.total);
    }
  }
  overall.textContent = `${done} / ${total} sections complete`;
  for (const li of sidebar.querySelectorAll<HTMLLIElement>("li[data-key]")) {
    const isDone = li.dataset.key! in progress.done;
    li.classList.toggle("done", isDone);
    li.querySelector("input")!.checked = isDone;
  }
  for (const btn of content.querySelectorAll<HTMLButtonElement>("button.mark-complete")) {
    const isDone = btn.dataset.key! in progress.done;
    btn.classList.toggle("done", isDone);
    btn.textContent = isDone ? "✓ Completed" : "Mark complete";
    btn.setAttribute("aria-pressed", String(isDone));
  }
}

function fetchChapter(id: string): Promise<RenderedChapter | null> {
  let pending = chapterCache.get(id);
  if (!pending) {
    const url = document.documentElement.dataset.dataBase
      ? `${document.documentElement.dataset.dataBase}/chapters/${id.replaceAll("/", "__")}.json`
      : `/api/chapter?id=${encodeURIComponent(id)}`;
    pending = fetch(url).then((r) => (r.ok ? r.json() : null));
    pending.catch(() => chapterCache.delete(id));
    chapterCache.set(id, pending);
  }
  return pending;
}

function setActive(id: string, section: string | null) {
  for (const li of sidebar.querySelectorAll("li.active")) li.classList.remove("active");
  if (section) sidebar.querySelector(`li[data-key="${CSS.escape(sectionKey(id, section))}"]`)?.classList.add("active");
}

function watchSections(id: string) {
  observer?.disconnect();
  const headings = [...content.querySelectorAll<HTMLHeadingElement>("h2[id]")];
  if (headings.length === 0) return;
  observer = new IntersectionObserver(
    () => {
      const top = headings.filter((h) => h.getBoundingClientRect().top <= 120).at(-1) ?? headings[0]!;
      setActive(id, top.id);
      clearTimeout(lastTimer);
      lastTimer = window.setTimeout(() => {
        progress = setLast(progress, id, top.id);
        saveProgress(localStorage, progress);
        history.replaceState(null, "", route(id, top.id));
      }, 500);
    },
    { rootMargin: "0px 0px -60% 0px", threshold: [0, 1] },
  );
  for (const h of headings) observer.observe(h);
}

function decorate(id: string) {
  for (const table of content.querySelectorAll("table")) {
    const wrap = el("div", { class: "table-wrap" });
    table.replaceWith(wrap);
    wrap.append(table);
  }
  for (const h2 of content.querySelectorAll<HTMLHeadingElement>("h2[id]")) {
    const key = sectionKey(id, h2.id);
    const btn = el("button", { type: "button", class: "mark-complete", "data-key": key });
    btn.addEventListener("click", () => toggle(key));
    h2.after(btn);
  }
}

function scrollToSection(section: string | null) {
  const target = section ? document.getElementById(section) : null;
  if (target) target.scrollIntoView();
  else window.scrollTo(0, 0);
}

async function show(id: string, section: string | null) {
  for (const d of sidebar.querySelectorAll<HTMLDetailsElement>("details.chapter")) {
    if (d.dataset.id === id) d.open = true;
  }
  if (current !== id) {
    const chapter = await fetchChapter(id);
    if (!chapter) {
      current = null;
      content.replaceChildren(el("p", { class: "muted" }, `Chapter not found: ${id}`));
      return;
    }
    current = id;
    content.innerHTML = chapter.html;
    document.title = `${chapter.title} — finlearn`;
    decorate(id);
    renderProgress();
    watchSections(id);
  }
  setActive(id, section);
  scrollToSection(section);
  progress = setLast(progress, id, section);
  saveProgress(localStorage, progress);
}

function parseHash(hash: string): { id: string; section: string | null } | null {
  const m = /^#\/c\/([^/]+)(?:\/(.+))?$/.exec(hash);
  if (!m) return null;
  try {
    return { id: decodeURIComponent(m[1]!), section: m[2] ? decodeURIComponent(m[2]) : null };
  } catch {
    return null;
  }
}

async function onRoute() {
  const parsed = parseHash(location.hash);
  if (parsed) return show(parsed.id, parsed.section);
  const fallback = progress.last ?? (allChapters()[0] ? { chapter: allChapters()[0]!.id, section: null } : null);
  if (!fallback) {
    content.replaceChildren(el("p", { class: "muted" }, "No content found in trading-plan/."));
    return;
  }
  history.replaceState(null, "", route(fallback.chapter, fallback.section));
  return show(fallback.chapter, fallback.section);
}

document.getElementById("reset")!.addEventListener("click", () => {
  if (confirm("Reset all reading progress? This cannot be undone.")) commit(emptyProgress());
});

document.getElementById("menu-toggle")!.addEventListener("click", (e) => {
  const open = document.body.classList.toggle("drawer-open");
  (e.currentTarget as HTMLElement).setAttribute("aria-expanded", String(open));
});

window.addEventListener("hashchange", () => void onRoute());

const dataBase = document.documentElement.dataset.dataBase;
const tocUrl = dataBase ? `${dataBase}/toc.json` : "/api/toc";
toc = await (await fetch(tocUrl)).json();
buildSidebar();
renderProgress();
await onRoute();
