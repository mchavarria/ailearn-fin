#!/usr/bin/env bun
/**
 * Structural quality checks over the course content. Exits 1 on any error.
 * Every rule is driven by course.config.json (see the skill's references/site-template.md).
 * Usage: bun scripts/check-course.ts [--json] [--root <project dir>]
 */
import { existsSync } from "node:fs";
import path from "node:path";
import { loadConfig } from "../src/config.ts";

const args = process.argv.slice(2);
const asJson = args.includes("--json");
const rootArg = args.indexOf("--root");
const PROJECT = path.resolve(rootArg >= 0 ? args[rootArg + 1]! : path.join(import.meta.dir, ".."));
const cfg = await loadConfig(PROJECT);
const ROOT = path.resolve(PROJECT, cfg.contentDir);

const LESSONS = cfg.chapters * cfg.lessonsPerChapter;
const START = cfg.startDate ? Date.parse(`${cfg.startDate}T00:00:00Z`) : null;
const TIME_LABEL_RE = /\*\*([^*]+?) \((optional, )?≈ (\d+) min\):\*\*/g;
const PREFIX = cfg.idPrefixes.join("|");
const ID_RE = new RegExp(`\\b(${PREFIX})-\\d{2}\\b`, "g");
const ID_EXACT = new RegExp(`^(${PREFIX})-\\d{2}$`);
const NO_RESOURCE = "none — no verified resource";
const MONTHS = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"];
const WEEKDAYS = ["sun", "mon", "tue", "wed", "thu", "fri", "sat"];
const EXCLUDED = ["exercises/.venv/", "exercises/output/", "exercises/data/"];

const errors: string[] = [];
const warnings: string[] = [];

async function markdownFiles(): Promise<string[]> {
  if (!existsSync(ROOT)) return [];
  const out: string[] = [];
  for await (const rel of new Bun.Glob("**/*.md").scan({ cwd: ROOT, dot: true })) {
    const posix = rel.split(path.sep).join("/");
    if (!posix.split("/").includes("node_modules") && !EXCLUDED.some((p) => posix.startsWith(p))) out.push(posix);
  }
  return out.sort();
}

/** Removes fenced code blocks and inline code so their contents are not parsed as links or IDs. */
function stripCode(md: string): string {
  return md.replace(/^(```|~~~)[\s\S]*?^\1/gm, "").replace(/`[^`\n]*`/g, "");
}

function parseCatalog(md: string): Map<string, string> {
  const status = new Map<string, string>();
  for (const line of md.split("\n")) {
    if (!line.trimStart().startsWith("|")) continue;
    const cells = line.split(/(?<!\\)\|/).slice(1, -1).map((c) => c.trim());
    const id = cells[0]?.replace(/<[^>]*>/g, "").trim() ?? "";
    if (!ID_EXACT.test(id)) continue;
    status.set(id, cells.at(-1)?.replace(/\*/g, "").trim() ?? "");
  }
  return status;
}

type Lesson = { n: number; body: string; file: string };

function parseLessons(md: string, file: string): Lesson[] {
  return md
    .split(/^(?=## )/m)
    .map((part) => ({ part, m: /^## Lesson (\d+) — .+$/m.exec(part) }))
    .filter(({ part, m }) => m && part.startsWith("## Lesson"))
    .map(({ part, m }) => ({ n: Number(m![1]), body: part, file }));
}

function checkDate(lesson: Lesson, line: string) {
  if (START === null) return;
  const want = new Date(START + (lesson.n - 1) * 86_400_000);
  const where = `${lesson.file} Lesson ${lesson.n}`;
  const m = /(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})/.exec(line);
  if (!m) return void errors.push(`${where}: cannot parse Suggested date "${line.trim()}"`);
  const got = Date.UTC(Number(m[3]), MONTHS.indexOf(m[2]!.toLowerCase()), Number(m[1]));
  if (got !== want.getTime()) {
    return void errors.push(`${where}: Suggested date ${line.trim()} ≠ expected ${want.toISOString().slice(0, 10)}`);
  }
  const wd = /\b(Sun|Mon|Tue|Wed|Thu|Fri|Sat)[a-z]*\b/i.exec(line);
  if (wd && WEEKDAYS.indexOf(wd[1]!.slice(0, 3).toLowerCase()) !== want.getUTCDay()) {
    errors.push(`${where}: weekday "${wd[0]}" does not match ${want.toISOString().slice(0, 10)}`);
  }
}

const labelLine = (body: string, label: string) => body.split("\n").find((l) => l.includes(label)) ?? null;

const files = await markdownFiles();
if (files.length === 0) errors.push(`no markdown files found under ${ROOT}`);
const texts = new Map<string, string>();
for (const f of files) texts.set(f, await Bun.file(path.join(ROOT, f)).text());

const catalogText = texts.get(cfg.catalogFile);
if (!catalogText) errors.push(`${cfg.catalogFile} missing`);
const catalog = parseCatalog(catalogText ?? "");

// 1. Chapters and lesson numbering
const chapterRe = new RegExp(`^${cfg.chapterDir}/[^/]+\\.md$`);
const chapterFiles = files.filter((f) => chapterRe.test(f));
if (chapterFiles.length !== cfg.chapters) {
  errors.push(`expected ${cfg.chapters} chapter files in ${cfg.chapterDir}/, found ${chapterFiles.length}`);
}

const loCoverage: Record<string, number[]> = {};
for (let i = 1; i <= cfg.outcomes; i++) loCoverage[`LO${i}`] = [];
const chapters: { id: string; coreMinutes: number }[] = [];
const allLessons: Lesson[] = [];
const requiredLabels = cfg.startDate ? cfg.requiredLabels : cfg.requiredLabels.filter((l) => !l.includes("Suggested date"));

chapterFiles.forEach((file, ci) => {
  const lessons = parseLessons(texts.get(file)!, file);
  const per = cfg.lessonsPerChapter;
  const expected = Array.from({ length: per }, (_, k) => per * ci + k + 1);
  const got = lessons.map((l) => l.n);
  if (got.join(",") !== expected.join(",")) errors.push(`${file}: lessons [${got.join(", ")}] ≠ expected [${expected.join(", ")}]`);
  let core = 0;
  for (const lesson of lessons) {
    allLessons.push(lesson);
    const where = `${file} Lesson ${lesson.n}`;
    const pos = ((lesson.n - 1) % per) + 1;
    const { kind, cap } = cfg.positions[pos - 1]!;
    // 2. Required labels
    for (const label of requiredLabels) if (!lesson.body.includes(label)) errors.push(`${where}: missing label ${label}`);
    // 3. Time budget: sum of non-optional labels before the first ### heading equals Total time
    const header = lesson.body.split(/^### /m)[0]!;
    let sum = 0;
    for (const m of header.matchAll(TIME_LABEL_RE)) if (!m[2]) sum += Number(m[3]);
    const total = /\*\*Total time:\*\*\s*(\d+)\s*min/.exec(lesson.body);
    if (!total) errors.push(`${where}: cannot parse Total time`);
    else {
      const t = Number(total[1]);
      if (t !== sum) errors.push(`${where}: Total time ${t} ≠ sum of core labels ${sum}`);
      if (t > cap) errors.push(`${where}: Total time ${t} > cap ${cap} for position ${pos}`);
      core += t;
    }
    // 4. Study lessons cite at least one non-optional catalog ID on the Read line
    const read = labelLine(header, "**Read (");
    if (read && kind === "study") {
      const ids = [...read.matchAll(ID_RE)].map((m) => m[0]);
      if (read.includes(NO_RESOURCE)) warnings.push(`${where}: ${NO_RESOURCE}`);
      else if (!ids.some((id) => !cfg.optionalIdPrefixes.some((p) => id.startsWith(`${p}-`)))) {
        errors.push(`${where}: Read line cites no required catalog ID`);
      }
    }
    // 5. Learning-outcome coverage
    for (const m of labelLine(lesson.body, "**Learning outcomes:**")?.matchAll(/\bLO(\d+)\b/g) ?? []) loCoverage[`LO${m[1]}`]?.push(lesson.n);
    // 6. Suggested date
    const date = labelLine(lesson.body, "**Suggested date:**");
    if (date) checkDate(lesson, date.replace("**Suggested date:**", ""));
  }
  if (core > cfg.chapterCap) errors.push(`${file}: core minutes ${core} > ${cfg.chapterCap}`);
  chapters.push({ id: file.replace(/\.md$/, ""), coreMinutes: core });
});

const numbers = allLessons.map((l) => l.n);
if (numbers.length !== LESSONS || numbers.some((n, i) => n !== i + 1)) {
  errors.push(`lessons must be numbered 1–${LESSONS} consecutively; found ${numbers.length} lessons`);
}
for (const [lo, list] of Object.entries(loCoverage)) if (list.length === 0) errors.push(`${lo} not covered by any lesson`);

// 4b. IDs exist in the catalog; chapter files may cite only Verified items
for (const [file, text] of texts) {
  if (file === cfg.catalogFile) continue;
  for (const id of new Set([...stripCode(text).matchAll(ID_RE)].map((m) => m[0]))) {
    const status = catalog.get(id);
    if (status === undefined) errors.push(`${file}: ${id} not in ${cfg.catalogFile}`);
    else if (file.startsWith(`${cfg.chapterDir}/`) && status !== "Verified") {
      errors.push(`${file}: ${id} has status "${status}", chapters may only cite Verified items`);
    }
  }
}

// 7. Relative links resolve to existing files
const LINK_RE = /!?\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+"[^"]*")?\s*\)|(?:href|src)="([^"]+)"/g;
for (const [file, text] of texts) {
  for (const m of stripCode(text).matchAll(LINK_RE)) {
    const href = (m[1] ?? m[2])!;
    if (/^[a-z][a-z0-9+.-]*:/i.test(href) || href.startsWith("#") || href.startsWith("/")) continue;
    const target = href.split("#")[0]!;
    let decoded = target;
    try {
      decoded = decodeURIComponent(target);
    } catch {}
    if (!existsSync(path.resolve(ROOT, path.dirname(file), decoded))) errors.push(`${file}: broken link ${href}`);
  }
}

const report = { lessons: allLessons.length, chapters, loCoverage, warnings, errors };
if (asJson) console.log(JSON.stringify(report, null, 2));
else {
  console.log(`${cfg.title}: checked ${files.length} markdown files under ${path.relative(process.cwd(), ROOT) || "."}`);
  console.log(`Lessons: ${report.lessons}/${LESSONS}   Chapters: ${chapters.length}/${cfg.chapters}`);
  for (const ch of chapters) console.log(`  ${ch.id}: ${ch.coreMinutes} core min`);
  console.log("LO coverage:");
  for (const [lo, list] of Object.entries(loCoverage)) console.log(`  ${lo}: ${list.length ? list.map((n) => `L${n}`).join(", ") : "—"}`);
  if (warnings.length) console.log(`\nWarnings (${warnings.length}):\n${warnings.map((w) => `  ⚠ ${w}`).join("\n")}`);
  if (errors.length) console.log(`\nErrors (${errors.length}):\n${errors.map((e) => `  ✗ ${e}`).join("\n")}`);
  console.log(errors.length ? "\nFAIL" : "\nOK");
}
process.exit(errors.length ? 1 : 0);
