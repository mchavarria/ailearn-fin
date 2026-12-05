import path from "node:path";
import { mkdir, rm } from "node:fs/promises";
import { CONTENT_ROOT, loadToc, renderChapter } from "../src/content.ts";

const PROJECT_ROOT = path.resolve(import.meta.dir, "..");
const OUT_DIR = path.join(PROJECT_ROOT, "dist");

await rm(OUT_DIR, { recursive: true, force: true });
await mkdir(path.join(OUT_DIR, "data", "chapters"), { recursive: true });

const toc = await loadToc();
await Bun.write(path.join(OUT_DIR, "data", "toc.json"), JSON.stringify(toc));

for (const chapter of toc.groups.flatMap((group) => group.chapters)) {
  const rendered = await renderChapter(chapter.id, CONTENT_ROOT, "./files");
  if (!rendered) throw new Error(`Could not render ${chapter.id}`);
  const file = path.join(OUT_DIR, "data", "chapters", `${chapter.id.replaceAll("/", "__")}.json`);
  await Bun.write(file, JSON.stringify(rendered));
}

for await (const rel of new Bun.Glob("**/*").scan({ cwd: CONTENT_ROOT, dot: true, onlyFiles: true })) {
  if (rel.endsWith(".md")) continue;
  const destination = path.join(OUT_DIR, "files", rel);
  await mkdir(path.dirname(destination), { recursive: true });
  await Bun.write(destination, Bun.file(path.join(CONTENT_ROOT, rel)));
}

let index = await Bun.file(path.join(PROJECT_ROOT, "src/client/index.html")).text();
index = index.replace('<html lang="en">', '<html lang="en" data-data-base="./data">').replace("./app.ts", "./app.js");
await Bun.write(path.join(OUT_DIR, "index.html"), index);
await Bun.write(path.join(OUT_DIR, "styles.css"), Bun.file(path.join(PROJECT_ROOT, "src/client/styles.css")));

const build = await Bun.build({
  entrypoints: [path.join(PROJECT_ROOT, "src/client/app.ts")],
  outdir: OUT_DIR,
  naming: "app.js",
  target: "browser",
});
if (!build.success) {
  console.error(...build.logs);
  process.exit(1);
}

console.log(`Static site written to ${path.relative(PROJECT_ROOT, OUT_DIR)}`);
