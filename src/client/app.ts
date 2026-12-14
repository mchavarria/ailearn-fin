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
import { buildYouTubeEmbedUrl, parseYouTubeUrl } from "./youtube.ts";
import { parseFieldLabel, splitStepText, takeStepMarker, type FieldLabel } from "./lesson.ts";

const sidebar = document.getElementById("sidebar")!;
const content = document.getElementById("content")!;
const overall = document.getElementById("overall")!;
const progressBar = document.getElementById("progress-bar")!;
const sidebarBackdrop = document.getElementById("sidebar-backdrop")!;

let toc: Toc = { title: "", storageKey: "", groups: [] };
let progress: Progress = emptyProgress();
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
  saveProgress(localStorage, toc.storageKey, progress);
  renderProgress();
}

function toggle(key: string) {
  commit(toggleDone(progress, key));
}
function closeSidebar() {
  document.body.classList.remove("drawer-open");
  sidebar.classList.remove("is-open");
  sidebarBackdrop.hidden = true;
  document.getElementById("menu-toggle")?.setAttribute("aria-expanded", "false");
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
        link.addEventListener("click", (event) => {
          event.preventDefault();
          closeSidebar();
          const href = link.getAttribute("href")!;
          if (location.hash === href) void onRoute();
          else {
            history.pushState(null, "", href);
            void onRoute();
          }
        });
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
  progressBar.style.width = `${total ? Math.round((done / total) * 100) : 0}%`;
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
    const dataBase = document.documentElement.dataset.dataBase;
    const url = dataBase
      ? `${dataBase}/chapters/${id.replaceAll("/", "__")}.json`
      : `/api/chapter?id=${encodeURIComponent(id)}`;
    pending = fetch(url).then((r) => (r.ok ? r.json() : null));
    pending.catch(() => chapterCache.delete(id));
    chapterCache.set(id, pending);
  }
  return pending;
}

function setActive(id: string, section: string | null) {
  for (const li of sidebar.querySelectorAll<HTMLLIElement>("li.active")) {
    li.classList.remove("active");
    li.removeAttribute("aria-current");
  }
  if (section) {
    const active = sidebar.querySelector<HTMLLIElement>(`li[data-key="${CSS.escape(sectionKey(id, section))}"]`);
    active?.classList.add("active");
    active?.setAttribute("aria-current", "location");
  }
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
        saveProgress(localStorage, toc.storageKey, progress);
        history.replaceState(null, "", route(id, top.id));
      }, 500);
    },
    { rootMargin: "0px 0px -60% 0px", threshold: [0, 1] },
  );
  for (const h of headings) observer.observe(h);
}

const GENERIC_YT_LABELS = new Set(["youtube", "watch", "watch on youtube", "video"]);
const CATALOG_ID_RE = /^[A-Z]{2,4}-\d{2}$/;
const SKIP_EMBED_PAGES = new Set(["04_resources_catalog", "unverified_candidates"]);

function describeYouTubeLink(anchor: HTMLAnchorElement, block: HTMLElement) {
  const rawLabel = anchor.textContent?.trim() ?? "";
  let title = rawLabel && !GENERIC_YT_LABELS.has(rawLabel.toLowerCase()) && !rawLabel.startsWith("http")
    ? rawLabel
    : "";
  let badge = "";

  // Walk backwards inside the same block until we hit an earlier YouTube link.
  let node: ChildNode | null = anchor.previousSibling;
  while (node && node.parentNode === block) {
    if (node instanceof HTMLAnchorElement && parseYouTubeUrl(node.href)) break;
    if (!title && node instanceof HTMLElement && node.tagName === "EM") {
      title = node.textContent?.trim() ?? "";
    }
    if (!badge && node instanceof HTMLAnchorElement && CATALOG_ID_RE.test(node.textContent?.trim() ?? "")) {
      badge = node.textContent!.trim();
    }
    node = node.previousSibling;
  }

  let meta = "";
  if (anchor.nextSibling?.nodeType === Node.TEXT_NODE) {
    const match = /^,\s*([^)]+)/.exec(anchor.nextSibling.textContent ?? "");
    if (match) meta = match[1]!.trim();
  }

  return {
    badge,
    title: title || "Video demonstration",
    meta,
  };
}

type VideoItem = { href: string; embedUrl: string; badge: string; title: string; meta: string };

const IFRAME_ALLOW =
  "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share";

function buildCarousel(items: VideoItem[]): HTMLElement {
  const multiple = items.length > 1;
  const root = el("div", {
    class: multiple ? "video-carousel" : "video-carousel is-single",
    role: "group",
    "aria-roledescription": "carousel",
    "aria-label": "Video demonstrations",
  });

  const card = el("figure", { class: "video-card" });
  const header = el("figcaption", { class: "video-card-header" });
  const info = el("div", { class: "video-card-info" });
  const external = el("a", { class: "video-external", target: "_blank", rel: "noopener" }, "YouTube ↗");
  header.append(info, external);
  const frameWrap = el("div", { class: "video-frame" });
  const iframe = el("iframe", {
    width: "560",
    height: "315",
    loading: "lazy",
    allow: IFRAME_ALLOW,
    referrerpolicy: "strict-origin-when-cross-origin",
    allowfullscreen: "",
  });
  frameWrap.append(iframe);
  card.append(header, frameWrap);

  const prev = el("button", { type: "button", class: "video-nav video-nav-prev", "aria-label": "Previous video" }, "‹");
  const next = el("button", { type: "button", class: "video-nav video-nav-next", "aria-label": "Next video" }, "›");
  const footer = el("div", { class: "video-footer" });
  const status = el("span", { class: "video-status", "aria-live": "polite" });
  const dots = items.map((item, i) => {
    const dot = el("button", { type: "button", class: "video-dot", "aria-label": `Show video ${i + 1}: ${item.title}` });
    dot.addEventListener("click", () => go(i));
    return dot;
  });
  footer.append(status, ...dots);

  let index = 0;
  function go(target: number) {
    if (target < 0 || target >= items.length) return;
    index = target;
    const item = items[index]!;
    info.replaceChildren();
    if (item.badge) info.append(el("span", { class: "video-badge" }, item.badge));
    info.append(el("span", { class: "video-title" }, item.title));
    if (item.meta) info.append(el("span", { class: "video-meta" }, item.meta));
    external.href = item.href;
    external.setAttribute("aria-label", `Watch ${item.title} on YouTube`);
    iframe.setAttribute("title", `Video demonstration: ${item.title}`);
    iframe.setAttribute("src", item.embedUrl);
    prev.disabled = index === 0;
    next.disabled = index === items.length - 1;
    status.textContent = `${index + 1} / ${items.length}`;
    dots.forEach((dot, i) => {
      if (i === index) dot.setAttribute("aria-current", "true");
      else dot.removeAttribute("aria-current");
    });
  }

  go(0);
  if (!multiple) {
    root.append(card);
    return root;
  }

  prev.addEventListener("click", () => go(index - 1));
  next.addEventListener("click", () => go(index + 1));
  root.addEventListener("keydown", (event) => {
    if (event.key === "ArrowLeft") go(index - 1);
    else if (event.key === "ArrowRight") go(index + 1);
  });
  root.append(prev, card, next, footer);
  return root;
}

function embedYouTubeLinks(id: string) {
  if (SKIP_EMBED_PAGES.has(id)) return;
  const blocks = new Map<HTMLElement, HTMLAnchorElement[]>();
  for (const anchor of content.querySelectorAll<HTMLAnchorElement>("a[href]")) {
    if (anchor.closest("table, pre, code, .video-carousel")) continue;
    if (!parseYouTubeUrl(anchor.href)) continue;
    const block = anchor.closest<HTMLElement>("p, li");
    if (!block) continue;
    const list = blocks.get(block) ?? [];
    list.push(anchor);
    blocks.set(block, list);
  }

  for (const [block, anchors] of blocks) {
    const seen = new Set<string>();
    const items: VideoItem[] = [];
    for (const anchor of anchors) {
      const parsed = parseYouTubeUrl(anchor.href);
      if (!parsed || seen.has(parsed.videoId)) continue;
      seen.add(parsed.videoId);
      const { badge, title, meta } = describeYouTubeLink(anchor, block);
      items.push({ href: anchor.href, embedUrl: buildYouTubeEmbedUrl(parsed.videoId, parsed.start), badge, title, meta });
    }
    if (items.length === 0) continue;
    const carousel = buildCarousel(items);
    if (block.tagName === "LI") block.append(carousel);
    else block.after(carousel);
  }
}

type LessonField = FieldLabel & { nodes: ChildNode[] };

const LESSON_FACTS = new Set(["Learning outcomes", "Difficulty", "Total time", "Suggested date"]);

function trimNodes(nodes: ChildNode[]): ChildNode[] {
  const first = nodes[0];
  if (first?.nodeType === Node.TEXT_NODE) first.textContent = (first.textContent ?? "").trimStart();
  const last = nodes[nodes.length - 1];
  if (last?.nodeType === Node.TEXT_NODE) last.textContent = (last.textContent ?? "").trimEnd();
  return nodes.filter((n) => n.nodeType !== Node.TEXT_NODE || n.textContent !== "");
}

function collectLessonFields(paragraph: HTMLElement): LessonField[] {
  const fields: LessonField[] = [];
  let current: LessonField | null = null;
  for (const node of Array.from(paragraph.childNodes)) {
    if (node instanceof HTMLElement && node.tagName === "STRONG") {
      const label = parseFieldLabel(node.textContent ?? "");
      if (label) {
        current = { ...label, nodes: [] };
        fields.push(current);
        continue;
      }
    }
    current?.nodes.push(node);
  }
  return fields;
}

function renderExerciseBody(nodes: ChildNode[]): HTMLElement[] {
  const segments: ChildNode[][] = [[]];
  for (const node of nodes) {
    if (node.nodeType !== Node.TEXT_NODE) {
      segments[segments.length - 1]!.push(node);
      continue;
    }
    splitStepText(node.textContent ?? "").forEach((part, i) => {
      if (i > 0) segments.push([]);
      segments[segments.length - 1]!.push(document.createTextNode(part));
    });
  }
  const parts = segments.map(trimNodes).filter((s) => s.length > 0);
  const leadText = (segment: ChildNode[]) =>
    segment[0]?.nodeType === Node.TEXT_NODE ? (segment[0].textContent ?? "") : "";

  if (!parts.some((s) => takeStepMarker(leadText(s)))) {
    const paragraph = el("p");
    paragraph.append(...nodes);
    return [paragraph];
  }

  const out: HTMLElement[] = [];
  let list: HTMLElement | null = null;
  for (const segment of parts) {
    const text = leadText(segment);
    const step = takeStepMarker(text);
    if (step) {
      segment[0]!.textContent = step.rest;
      if (!list) {
        list = el("ol", { class: "lesson-steps" });
        out.push(list);
      }
      const item = el("li", { class: "lesson-step" });
      const body = el("div", { class: "lesson-step-body" });
      body.append(...segment);
      item.append(el("span", { class: "lesson-step-marker", "aria-hidden": "true" }, step.marker), body);
      list.append(item);
    } else if (text.startsWith("Self-check:")) {
      segment[0]!.textContent = text.slice("Self-check:".length);
      const check = el("p", { class: "lesson-selfcheck" });
      check.append(el("strong", {}, "Self-check:"), ...segment);
      out.push(check);
    } else {
      const intro = el("p", { class: "lesson-intro" });
      intro.append(...segment);
      out.push(intro);
    }
  }
  return out;
}

function buildPlanRow(field: LessonField): HTMLElement {
  const row = el("li", { class: "lesson-row" });
  const label = el("div", { class: "lesson-row-label" });
  label.append(el("span", { class: "lesson-row-name" }, field.name));
  if (field.detail) label.append(el("span", { class: "lesson-row-detail" }, field.detail));

  const body = el("div", { class: "lesson-row-body" });
  const nodes = trimNodes(field.nodes);
  if (field.name === "Exercise") {
    body.append(...renderExerciseBody(nodes));
  } else {
    const paragraph = el("p");
    paragraph.append(...nodes);
    body.append(paragraph);
  }
  row.append(label, body);
  return row;
}

function buildLessonMeta(fields: LessonField[]): HTMLElement {
  const section = el("section", { class: "lesson-meta" });
  const facts = el("dl", { class: "lesson-facts" });
  const plan = el("ol", { class: "lesson-plan" });
  let verified: LessonField | null = null;

  for (const field of fields) {
    if (field.name === "Objective") {
      const objective = el("div", { class: "lesson-objective" });
      const text = el("p");
      text.append(...trimNodes(field.nodes));
      objective.append(el("span", { class: "lesson-objective-label" }, "Objective"), text);
      section.prepend(objective);
    } else if (LESSON_FACTS.has(field.name)) {
      const fact = el("div", { class: "lesson-fact" });
      const value = el("dd");
      value.append(...trimNodes(field.nodes));
      fact.append(el("dt", {}, field.name), value);
      facts.append(fact);
    } else if (field.name === "Sources verified on") {
      verified = field;
    } else {
      plan.append(buildPlanRow(field));
    }
  }

  if (facts.childElementCount > 0) section.append(facts);
  if (plan.childElementCount > 0) section.append(plan);
  if (verified) {
    const note = el("p", { class: "lesson-verified" });
    note.append(`${verified.name}: `, ...trimNodes(verified.nodes));
    section.append(note);
  }
  return section;
}

function structureLessonMeta() {
  for (const paragraph of content.querySelectorAll<HTMLParagraphElement>("p")) {
    const lead = paragraph.firstElementChild;
    if (!lead || paragraph.firstChild !== lead || lead.tagName !== "STRONG") continue;
    if (parseFieldLabel(lead.textContent ?? "")?.name !== "Objective") continue;
    paragraph.replaceWith(buildLessonMeta(collectLessonFields(paragraph)));
  }
}

function decorate(id: string) {
  for (const table of content.querySelectorAll("table")) {
    const wrap = el("div", { class: "table-wrap" });
    table.replaceWith(wrap);
    wrap.append(table);
  }
  structureLessonMeta();
  embedYouTubeLinks(id);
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
    document.title = `${chapter.title} — ${toc.title}`;
    decorate(id);
    renderProgress();
    watchSections(id);
  }
  setActive(id, section);
  scrollToSection(section);
  progress = setLast(progress, id, section);
  saveProgress(localStorage, toc.storageKey, progress);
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
    content.replaceChildren(el("p", { class: "muted" }, "No content found."));
    return;
  }
  history.replaceState(null, "", route(fallback.chapter, fallback.section));
  return show(fallback.chapter, fallback.section);
}

document.getElementById("reset")!.addEventListener("click", () => {
  if (confirm("Reset all reading progress? This cannot be undone.")) commit(emptyProgress());
});

document.getElementById("menu-toggle")!.addEventListener("click", () => {
  const open = !document.body.classList.contains("drawer-open");
  if (open) {
    document.body.classList.add("drawer-open");
    sidebar.classList.add("is-open");
    sidebarBackdrop.hidden = false;
  } else {
    closeSidebar();
  }
  document.getElementById("menu-toggle")!.setAttribute("aria-expanded", String(open));
});

sidebarBackdrop.addEventListener("click", closeSidebar);
window.addEventListener("keydown", (event) => {
  if (event.key === "Escape") closeSidebar();
});
window.addEventListener("hashchange", () => void onRoute());
window.addEventListener("popstate", () => void onRoute());

const dataBase = document.documentElement.dataset.dataBase;
const tocUrl = dataBase ? `${dataBase}/toc.json` : "/api/toc";
toc = await (await fetch(tocUrl)).json();
progress = loadProgress(localStorage, toc.storageKey);
document.title = toc.title;
document.querySelector(".brand")!.textContent = toc.title;
buildSidebar();
renderProgress();
await onRoute();
