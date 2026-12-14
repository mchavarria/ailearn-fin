import path from "node:path";
import index from "./client/index.html";
import { PROJECT_ROOT, loadConfig } from "./config.ts";
import { loadToc, renderChapter, resolveContentPath } from "./content.ts";

const config = await loadConfig();
const contentRoot = path.resolve(PROJECT_ROOT, config.contentDir);
const contentOpts = { root: contentRoot, chapterDir: config.chapterDir, title: config.title, storageKey: config.storageKey };

const notFound = () => Response.json({ error: "not found" }, { status: 404 });

const server = Bun.serve({
  port: Number(process.env.PORT ?? 3000),
  routes: {
    "/": index,
    "/api/toc": async () => Response.json(await loadToc(contentOpts)),
    "/api/chapter": async (req) => {
      const id = new URL(req.url).searchParams.get("id");
      const chapter = id ? await renderChapter(id, contentRoot) : null;
      return chapter ? Response.json(chapter) : notFound();
    },
    "/files/*": async (req) => {
      let rel: string;
      try {
        rel = decodeURIComponent(new URL(req.url).pathname.slice("/files/".length));
      } catch {
        return notFound();
      }
      const p = resolveContentPath(contentRoot, rel);
      if (p === null || p === contentRoot) return notFound();
      const file = Bun.file(p);
      // Explicit type so HEAD responses carry it too (Bun omits it for HEAD otherwise).
      return (await file.exists()) ? new Response(file, { headers: { "Content-Type": file.type } }) : notFound();
    },
  },
  fetch: () => notFound(),
});

console.log(`${config.title}: listening on http://localhost:${server.port}`);
