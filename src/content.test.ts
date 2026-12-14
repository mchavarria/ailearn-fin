import { describe, expect, test } from "bun:test";
import path from "node:path";
import { loadToc, renderChapter, resolveContentPath } from "./content.ts";

const root = path.join(import.meta.dir, "__fixtures__/course");
const opts = { root, chapterDir: "02_chapters", title: "Fixture course", storageKey: "fixture:progress:v1" };

describe("loadToc", () => {
  test("groups files in fixed order and skips generated output", async () => {
    const toc = await loadToc(opts);
    expect(toc.title).toBe("Fixture course");
    expect(toc.groups.map((g) => g.title)).toEqual(["Start here", "Chapters", "Reference"]);
    expect(toc.groups.map((g) => g.chapters.map((c) => c.id))).toEqual([
      ["00_README_and_assumptions"],
      ["02_chapters/ch01-x"],
      ["12_glossary"],
    ]);
  });

  test("extracts h2 sections with deduplicated ids and decoded titles", async () => {
    const toc = await loadToc(opts);
    const ch = toc.groups[1]!.chapters[0]!;
    expect(ch.title).toBe("Chapter 1 — X");
    expect(ch.sections.map((s) => s.id)).toEqual(["overview", "lesson-1-a-b", "lesson-1-a-b-1"]);
    expect(ch.sections[1]!.title).toBe("Lesson 1 — A & B");
  });
});

describe("renderChapter", () => {
  test("rewrites md links to hash routes and other files to /files", async () => {
    const readme = await renderChapter("00_README_and_assumptions", root);
    expect(readme!.html).toContain('href="#/c/02_chapters%2Fch01-x/lesson-1-a-b"');
    expect(readme!.html).toContain('href="/files/sheets/t.csv"');
  });

  test("rewrites relative images against the chapter directory", async () => {
    const ch = await renderChapter("02_chapters/ch01-x", root);
    expect(ch!.html).toContain('src="/files/images/f.png"');
  });

  test("returns null for unknown or excluded ids", async () => {
    expect(await renderChapter("nope", root)).toBeNull();
    expect(await renderChapter("exercises/output/skip", root)).toBeNull();
  });
});

test("resolveContentPath rejects paths escaping the root", () => {
  expect(resolveContentPath(root, "../package.json")).toBeNull();
  expect(resolveContentPath(root, "sheets/t.csv")).toBe(path.join(root, "sheets/t.csv"));
});
