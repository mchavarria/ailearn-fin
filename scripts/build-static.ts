import path from "node:path";
import { mkdir, rm } from "node:fs/promises";
import { PROJECT_ROOT, loadConfig } from "../src/config.ts";
import { loadToc, renderChapter } from "../src/content.ts";

const config = await loadConfig();
const contentRoot = path.resolve(PROJECT_ROOT, config.contentDir);
const outDir = path.join(PROJECT_ROOT, "dist");
const contentOpts = { root: contentRoot, chapterDir: config.chapterDir, title: config.title, storageKey: config.storageKey };

await rm(outDir, { recursive: true, force: true });
await mkdir(path.join(outDir, "data", "chapters"), { recursive: true });

const toc = await loadToc(contentOpts);
await Bun.write(path.join(outDir, "data", "toc.json"), JSON.stringify(toc));

for (const chapter of toc.groups.flatMap((group) => group.chapters)) {
  const rendered = await renderChapter(chapter.id, contentRoot, "./files");
  if (!rendered) throw new Error(`Could not render ${chapter.id}`);
  const file = path.join(outDir, "data", "chapters", `${chapter.id.replaceAll("/", "__")}.json`);
  await Bun.write(file, JSON.stringify(rendered));
}

for await (const rel of new Bun.Glob("**/*").scan({ cwd: contentRoot, dot: true, onlyFiles: true })) {
  if (rel.endsWith(".md")) continue;
  const destination = path.join(outDir, "files", rel);
  await mkdir(path.dirname(destination), { recursive: true });
  await Bun.write(destination, Bun.file(path.join(contentRoot, rel)));
}

let index = await Bun.file(path.join(PROJECT_ROOT, "src/client/index.html")).text();
index = index.replace('<html lang="en">', '<html lang="en" data-data-base="./data">').replace("./app.ts", "./app.js");
await Bun.write(path.join(outDir, "index.html"), index);
await Bun.write(path.join(outDir, "styles.css"), Bun.file(path.join(PROJECT_ROOT, "src/client/styles.css")));

const build = await Bun.build({
  entrypoints: [path.join(PROJECT_ROOT, "src/client/app.ts")],
  outdir: outDir,
  naming: "app.js",
  target: "browser",
});
if (!build.success) {
  console.error(...build.logs);
  process.exit(1);
}

console.log(`Static site written to ${path.relative(PROJECT_ROOT, outDir)}`);
