#!/usr/bin/env bun
/**
 * Automated brief §14 checks over trading-plan/. Exits 1 on any error.
 * Usage: bun scripts/check-plan.ts [--json] [--root <dir>]
 */
import { existsSync } from "node:fs";
import path from "node:path";

const args = process.argv.slice(2);
const asJson = args.includes("--json");
const rootArg = args.indexOf("--root");
const ROOT = path.resolve(rootArg >= 0 ? args[rootArg + 1]! : path.join(import.meta.dir, "../trading-plan"));

const START = Date.UTC(2026, 10, 18); // 2026-11-18, lesson 1
const LESSONS = 70;
const PER_CHAPTER = 7;
const CHAPTER_CAP = 660;
const POSITION_CAP = (pos: number) => (pos <= 5 ? 90 : pos === 6 ? 180 : 30);
const REQUIRED_LABELS = [
  "**Objective:**",
  "**Learning outcomes:**",
  "**Difficulty:**",
  "**Notes (",
  "**Read (",
  "**Watch / Listen (",
  "**Exercise (",
  "**Trading practice (",
  "**Journal prompt (",
  "**Total time:**",
  "**Sources verified on:**",
  "**Suggested date:**",
];
const TIME_LABEL_RE = /\*\*([^*]+?) \((optional, )?≈ (\d+) min\):\*\*/g;
const ID_RE = /\b(BK|PA|OF|CO|TL|PF|AV)-\d{2}\b/g;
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
    if (!/^(BK|PA|OF|CO|TL|PF|AV)-\d{2}$/.test(id)) continue;
    status.set(id, cells.at(-1)?.replace(/\*/g, "").trim() ?? "");
  }
  return status;
}

type Lesson = { n: number; title: string; body: string; file: string };

function parseLessons(md: string, file: string): Lesson[] {
  const lessons: Lesson[] = [];
  const parts = md.split(/^(?=## )/m);
  for (const part of parts) {
    const m = /^## Lesson (\d+) — (.+)$/m.exec(part);
    if (m && part.startsWith("## Lesson")) lessons.push({ n: Number(m[1]), title: m[2]!.trim(), body: part, file });
  }
  return lessons;
}

function expectedDate(n: number): Date {
  return new Date(START + (n - 1) * 86_400_000);
}

function checkDate(lesson: Lesson, line: string) {
  const want = expectedDate(lesson.n);
  const m = /(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})/.exec(line);
  const where = `${lesson.file} Lesson ${lesson.n}`;
  if (!m) return errors.push(`${where}: cannot parse Suggested date "${line.trim()}"`);
  const got = Date.UTC(Number(m[3]), MONTHS.indexOf(m[2]!.toLowerCase()), Number(m[1]));
  if (got !== want.getTime()) {
    errors.push(`${where}: Suggested date ${line.trim()} ≠ expected ${want.toISOString().slice(0, 10)}`);
    return;
  }
  const wd = /\b(Sun|Mon|Tue|Wed|Thu|Fri|Sat)[a-z]*\b/i.exec(line);
  if (wd && WEEKDAYS.indexOf(wd[1]!.slice(0, 3).toLowerCase()) !== want.getUTCDay()) {
    errors.push(`${where}: weekday "${wd[0]}" does not match ${want.toISOString().slice(0, 10)}`);
  }
}

function labelLine(body: string, label: string): string | null {
  const line = body.split("\n").find((l) => l.includes(label));
  return line ?? null;
}

const files = await markdownFiles();
if (files.length === 0) errors.push(`no markdown files found under ${ROOT}`);
const texts = new Map<string, string>();
for (const f of files) texts.set(f, await Bun.file(path.join(ROOT, f)).text());

// Check 4 prerequisites: catalog
const catalogText = texts.get("04_resources_catalog.md");
if (!catalogText) errors.push("04_resources_catalog.md missing");
const catalog = parseCatalog(catalogText ?? "");

// Check 1: chapters & lesson numbering
const chapterFiles = files.filter((f) => /^02_chapters\/[^/]+\.md$/.test(f));
if (chapterFiles.length !== 10) errors.push(`expected 10 chapter files in 02_chapters/, found ${chapterFiles.length}`);

const loCoverage: Record<string, number[]> = {};
for (let i = 1; i <= 10; i++) loCoverage[`LO${i}`] = [];
const chapters: { id: string; coreMinutes: number }[] = [];
const allLessons: Lesson[] = [];

chapterFiles.forEach((file, ci) => {
  const lessons = parseLessons(texts.get(file)!, file);
  const c = ci + 1;
  const expected = Array.from({ length: PER_CHAPTER }, (_, k) => PER_CHAPTER * (c - 1) + k + 1);
  const got = lessons.map((l) => l.n);
  if (got.join(",") !== expected.join(",")) {
    errors.push(`${file}: lessons [${got.join(", ")}] ≠ expected [${expected.join(", ")}]`);
  }
  let core = 0;
  for (const lesson of lessons) {
    allLessons.push(lesson);
    const where = `${file} Lesson ${lesson.n}`;
    const pos = ((lesson.n - 1) % PER_CHAPTER) + 1;
    // Check 2: labels
    for (const label of REQUIRED_LABELS) if (!lesson.body.includes(label)) errors.push(`${where}: missing label ${label}`);
    // Check 3: time
    const header = lesson.body.split(/^### /m)[0]!;
    let sum = 0;
    for (const m of header.matchAll(TIME_LABEL_RE)) if (!m[2]) sum += Number(m[3]);
    const total = /\*\*Total time:\*\*\s*(\d+)\s*min/.exec(lesson.body);
    if (!total) errors.push(`${where}: cannot parse Total time`);
    else {
      const t = Number(total[1]);
      if (t !== sum) errors.push(`${where}: Total time ${t} ≠ sum of core labels ${sum}`);
      if (t > POSITION_CAP(pos)) errors.push(`${where}: Total time ${t} > cap ${POSITION_CAP(pos)} for position ${pos}`);
      core += t;
    }
    // Check 4: Read line for positions 1–5
    const read = labelLine(header, "**Read (");
    if (read && pos <= 5) {
      const ids = [...read.matchAll(ID_RE)].map((m) => m[0]);
      if (read.includes(NO_RESOURCE)) warnings.push(`${where}: ${NO_RESOURCE}`);
      else if (!ids.some((id) => !id.startsWith("AV-"))) errors.push(`${where}: Read line cites no non-AV catalog ID`);
    }
    // Check 5: LO coverage
    const lo = labelLine(lesson.body, "**Learning outcomes:**");
    for (const m of lo?.matchAll(/\bLO(\d+)\b/g) ?? []) loCoverage[`LO${m[1]}`]?.push(lesson.n);
    // Check 6: date
    const date = labelLine(lesson.body, "**Suggested date:**");
    if (date) checkDate(lesson, date.replace("**Suggested date:**", ""));
  }
  if (core > CHAPTER_CAP) errors.push(`${file}: core minutes ${core} > ${CHAPTER_CAP}`);
  chapters.push({ id: file.replace(/\.md$/, ""), coreMinutes: core });
});

const numbers = allLessons.map((l) => l.n);
if (numbers.length !== LESSONS || numbers.some((n, i) => n !== i + 1)) {
  errors.push(`lessons must be numbered 1–${LESSONS} consecutively; found ${numbers.length} lessons`);
}
for (const [lo, list] of Object.entries(loCoverage)) if (list.length === 0) errors.push(`${lo} not covered by any lesson`);

// Check 4: IDs exist; chapter IDs Verified
for (const [file, text] of texts) {
  if (file === "04_resources_catalog.md") continue;
  const ids = new Set([...stripCode(text).matchAll(ID_RE)].map((m) => m[0]));
  for (const id of ids) {
    const status = catalog.get(id);
    if (status === undefined) errors.push(`${file}: ${id} not in 04_resources_catalog.md`);
    else if (file.startsWith("02_chapters/") && status !== "Verified") {
      errors.push(`${file}: ${id} has status "${status}", chapters may only cite Verified items`);
    }
  }
}

// Check 7: relative links resolve
const LINK_RE = /!?\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+"[^"]*")?\s*\)|(?:href|src)="([^"]+)"/g;
for (const [file, text] of texts) {
  for (const m of stripCode(text).matchAll(LINK_RE)) {
    const href = (m[1] ?? m[2])!;
    if (/^[a-z][a-z0-9+.-]*:/i.test(href) || href.startsWith("#") || href.startsWith("/")) continue;
    const target = href.split("#")[0]!;
    let decoded: string;
    try {
      decoded = decodeURIComponent(target);
    } catch {
      decoded = target;
    }
    const resolved = path.resolve(ROOT, path.dirname(file), decoded);
    if (!existsSync(resolved)) errors.push(`${file}: broken link ${href}`);
  }
}

const report = { lessons: allLessons.length, chapters, loCoverage, warnings, errors };
if (asJson) {
  console.log(JSON.stringify(report, null, 2));
} else {
  console.log(`Checked ${files.length} markdown files under ${path.relative(process.cwd(), ROOT) || "."}`);
  console.log(`Lessons: ${report.lessons}   Chapters: ${chapters.length}`);
  for (const ch of chapters) console.log(`  ${ch.id}: ${ch.coreMinutes} core min`);
  console.log("LO coverage:");
  for (const [lo, list] of Object.entries(loCoverage)) console.log(`  ${lo}: ${list.length ? list.map((n) => `L${n}`).join(", ") : "—"}`);
  if (warnings.length) console.log(`\nWarnings (${warnings.length}):\n${warnings.map((w) => `  ⚠ ${w}`).join("\n")}`);
  if (errors.length) console.log(`\nErrors (${errors.length}):\n${errors.map((e) => `  ✗ ${e}`).join("\n")}`);
  console.log(errors.length ? "\nFAIL" : "\nOK");
}
process.exit(errors.length ? 1 : 0);
