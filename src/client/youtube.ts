export type ParsedYouTube = {
  videoId: string;
  start?: number;
};

const VIDEO_ID_RE = /^[A-Za-z0-9_-]{11}$/;

/** Parse `t` or `start` timestamp strings such as "90", "90s", or "1m30s" into seconds. */
function parseStartSeconds(raw: string | null): number | undefined {
  if (!raw) return undefined;
  const trimmed = raw.trim();
  if (/^\d+$/.test(trimmed)) {
    const n = Number(trimmed);
    return n > 0 ? n : undefined;
  }
  const match = /^(?:(\d+)h)?(?:(\d+)m)?(?:(\d+)s?)?$/i.exec(trimmed);
  if (!match || (!match[1] && !match[2] && !match[3])) return undefined;
  const seconds =
    Number(match[1] ?? 0) * 3600 +
    Number(match[2] ?? 0) * 60 +
    Number(match[3] ?? 0);
  return seconds > 0 ? seconds : undefined;
}

/** Extract a YouTube video ID and optional start timestamp from watch, short, or embed URLs. */
export function parseYouTubeUrl(rawUrl: string): ParsedYouTube | null {
  let url: URL;
  try {
    url = new URL(rawUrl);
  } catch {
    return null;
  }
  if (url.protocol !== "https:" && url.protocol !== "http:") return null;

  const host = url.hostname.toLowerCase().replace(/^www\./, "");
  let videoId: string | null = null;

  if (host === "youtu.be") {
    videoId = url.pathname.slice(1).split("/")[0] ?? null;
  } else if (host === "youtube.com" || host === "m.youtube.com" || host === "youtube-nocookie.com") {
    if (url.pathname === "/watch") {
      videoId = url.searchParams.get("v");
    } else {
      const m = /^\/(?:embed|live|v)\/([^/?#]+)/.exec(url.pathname);
      if (m) videoId = m[1] ?? null;
    }
  }

  if (!videoId || !VIDEO_ID_RE.test(videoId)) return null;
  const start = parseStartSeconds(url.searchParams.get("t") ?? url.searchParams.get("start"));
  return start ? { videoId, start } : { videoId };
}

/** Build a privacy-enhanced YouTube embed URL for a validated video ID. */
export function buildYouTubeEmbedUrl(videoId: string, start?: number): string {
  const params = new URLSearchParams({ rel: "0" });
  if (start && start > 0) params.set("start", String(start));
  return `https://www.youtube-nocookie.com/embed/${videoId}?${params.toString()}`;
}
