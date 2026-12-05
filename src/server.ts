import index from "./client/index.html";
import { CONTENT_ROOT, loadToc, renderChapter, resolveContentPath } from "./content.ts";

const notFound = () => Response.json({ error: "not found" }, { status: 404 });

const server = Bun.serve({
  port: Number(process.env.PORT ?? 3000),
  routes: {
    "/": index,
    "/api/toc": async () => Response.json(await loadToc()),
    "/api/chapter": async (req) => {
      const id = new URL(req.url).searchParams.get("id");
      const chapter = id ? await renderChapter(id) : null;
      return chapter ? Response.json(chapter) : notFound();
    },
    "/files/*": async (req) => {
      let rel: string;
      try {
        rel = decodeURIComponent(new URL(req.url).pathname.slice("/files/".length));
      } catch {
        return notFound();
      }
      const p = resolveContentPath(CONTENT_ROOT, rel);
      if (p === null || p === CONTENT_ROOT) return notFound();
      const file = Bun.file(p);
      // Explicit type so HEAD responses carry it too (Bun omits it for HEAD otherwise).
      return (await file.exists()) ? new Response(file, { headers: { "Content-Type": file.type } }) : notFound();
    },
  },
  fetch: () => notFound(),
});

console.log(`Listening on http://localhost:${server.port}`);
