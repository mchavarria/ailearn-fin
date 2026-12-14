import path from "node:path";

export type Section = { id: string; title: string };
export type ChapterMeta = { id: string; path: string; title: string; sections: Section[] };
export type GroupTitle = "Start here" | "Chapters" | "Reference";
export type Toc = { title: string; storageKey: string; groups: { title: GroupTitle; chapters: ChapterMeta[] }[] };
export type ContentOptions = { root: string; chapterDir: string; title: string; storageKey: string };
export type RenderedChapter = { id: string; title: string; html: string };

/** Generated or bulky folders inside the content root that must never appear in the reader. */
const EXCLUDED_PREFIXES = ["exercises/.venv/", "exercises/output/", "exercises/data/"];
const H2_RE = /<h2 id="([^"]+)">([\s\S]*?)<\/h2>/g;
const ENTITIES: Record<string, string> = { "&amp;": "&", "&lt;": "<", "&gt;": ">", "&quot;": '"', "&#39;": "'" };

function isExcluded(rel: string): boolean {
  return rel.split("/").includes("node_modules") || EXCLUDED_PREFIXES.some((p) => rel.startsWith(p));
}

async function listMarkdown(root: string): Promise<string[]> {
  const files: string[] = [];
  for await (const rel of new Bun.Glob("**/*.md").scan({ cwd: root, dot: true })) {
    const posix = rel.split(path.sep).join("/");
    if (!isExcluded(posix)) files.push(posix);
  }
  return files.sort();
}

function groupOf(rel: string, chapterDir: string): GroupTitle {
  if (/^0[01]_/.test(rel)) return "Start here";
  if (rel.startsWith(`${chapterDir}/`)) return "Chapters";
  return "Reference";
}

function decodeText(html: string): string {
  return html.replace(/<[^>]*>/g, "").replace(/&(amp|lt|gt|quot|#39);/g, (m) => ENTITIES[m] ?? m).trim();
}

function titleOf(md: string, rel: string): string {
  const m = /^# (.+)$/m.exec(md);
  return m?.[1]?.trim() ?? path.posix.basename(rel, ".md");
}

function renderMarkdown(md: string): string {
  return Bun.markdown.html(md, { headings: { ids: true } });
}

function sectionsOf(html: string): Section[] {
  return [...html.matchAll(H2_RE)].map((m) => ({ id: m[1]!, title: decodeText(m[2]!) }));
}

const idOf = (rel: string) => rel.replace(/\.md$/, "");

export async function loadToc(opts: ContentOptions): Promise<Toc> {
  const order: GroupTitle[] = ["Start here", "Chapters", "Reference"];
  const groups = order.map((title) => ({ title, chapters: [] as ChapterMeta[] }));
  for (const rel of await listMarkdown(opts.root)) {
    const md = await Bun.file(path.join(opts.root, rel)).text();
    const meta: ChapterMeta = { id: idOf(rel), path: rel, title: titleOf(md, rel), sections: sectionsOf(renderMarkdown(md)) };
    groups[order.indexOf(groupOf(rel, opts.chapterDir))]!.chapters.push(meta);
  }
  return { title: opts.title, storageKey: opts.storageKey, groups };
}

export async function renderChapter(id: string, root: string, assetBase = "/files"): Promise<RenderedChapter | null> {
  const files = await listMarkdown(root);
  const rel = `${id}.md`;
  if (!files.includes(rel)) return null;
  const md = await Bun.file(path.join(root, rel)).text();
  const knownIds = new Set(files.map(idOf));
  return { id, title: titleOf(md, rel), html: rewriteLinks(renderMarkdown(md), rel, knownIds, assetBase) };
}

const EXTERNAL_RE = /^(https?:|mailto:)/i;
const SCHEME_RE = /^[a-z][a-z0-9+.-]*:/i;

function resolveRelative(chapterPath: string, href: string): string | null {
  const joined = path.posix.normalize(path.posix.join(path.posix.dirname(chapterPath), href));
  if (joined === ".." || joined.startsWith("../") || path.posix.isAbsolute(joined)) return null;
  return joined;
}

function chapterRoute(id: string, frag?: string): string {
  return `#/c/${encodeURIComponent(id)}${frag ? `/${encodeURIComponent(frag)}` : ""}`;
}

export function rewriteLinks(
  html: string,
  chapterPath: string,
  knownIds: Set<string>,
  assetBase = "/files",
): string {
  const chapterId = idOf(chapterPath);
  return new HTMLRewriter()
    .on("a[href]", {
      element(el) {
        const href = el.getAttribute("href") ?? "";
        if (EXTERNAL_RE.test(href)) {
          el.setAttribute("target", "_blank");
          el.setAttribute("rel", "noopener");
          return;
        }
        if (href.startsWith("#")) {
          el.setAttribute("href", chapterRoute(chapterId, decodeURIComponent(href.slice(1))));
          return;
        }
        if (SCHEME_RE.test(href) || href.startsWith("/")) return;
        const hashAt = href.indexOf("#");
        const target = hashAt === -1 ? href : href.slice(0, hashAt);
        const frag = hashAt === -1 ? undefined : href.slice(hashAt + 1);
        const resolved = resolveRelative(chapterPath, decodeURIComponent(target));
        if (resolved === null) {
          el.setAttribute("class", "broken-link");
          return;
        }
        const id = idOf(resolved);
        if (resolved.endsWith(".md") && knownIds.has(id)) {
          el.setAttribute("href", chapterRoute(id, frag ? decodeURIComponent(frag) : undefined));
        } else {
          el.setAttribute("href", `${assetBase}/${encodeURI(resolved)}`);
        }
      },
    })
    .on("img[src]", {
      element(el) {
        const src = el.getAttribute("src") ?? "";
        if (SCHEME_RE.test(src) || src.startsWith("/")) return;
        const resolved = resolveRelative(chapterPath, decodeURIComponent(src));
        if (resolved !== null) el.setAttribute("src", `${assetBase}/${encodeURI(resolved)}`);
      },
    })
    .transform(html);
}

export function resolveContentPath(root: string, rel: string): string | null {
  const base = path.resolve(root);
  const p = path.resolve(base, rel);
  return p === base || p.startsWith(base + path.sep) ? p : null;
}
