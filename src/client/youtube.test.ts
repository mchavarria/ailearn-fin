import { describe, expect, test } from "bun:test";
import { buildYouTubeEmbedUrl, parseYouTubeUrl } from "./youtube.ts";

describe("parseYouTubeUrl", () => {
  test("parses standard watch URLs", () => {
    expect(parseYouTubeUrl("https://www.youtube.com/watch?v=KG8JZJ22NQI")).toEqual({
      videoId: "KG8JZJ22NQI",
    });
  });

  test("parses short youtu.be URLs and timestamp parameters", () => {
    expect(parseYouTubeUrl("https://youtu.be/jTLZLqV7VKo?t=1m30s")).toEqual({
      videoId: "jTLZLqV7VKo",
      start: 90,
    });
    expect(parseYouTubeUrl("https://www.youtube.com/watch?v=jTLZLqV7VKo&t=45")).toEqual({
      videoId: "jTLZLqV7VKo",
      start: 45,
    });
  });

  test("rejects non-YouTube hosts, shorts, or malformed IDs", () => {
    expect(parseYouTubeUrl("https://pmc.ncbi.nlm.nih.gov/articles/PMC4916995/")).toBeNull();
    expect(parseYouTubeUrl("https://www.youtube.com/shorts/RX-Hv0xta5Y")).toBeNull();
    expect(parseYouTubeUrl("https://www.youtube.com/watch?v=short")).toBeNull();
    expect(parseYouTubeUrl("not a url")).toBeNull();
  });
});

describe("buildYouTubeEmbedUrl", () => {
  test("uses youtube-nocookie domain and optional start time", () => {
    expect(buildYouTubeEmbedUrl("KG8JZJ22NQI")).toBe(
      "https://www.youtube-nocookie.com/embed/KG8JZJ22NQI?rel=0",
    );
    expect(buildYouTubeEmbedUrl("KG8JZJ22NQI", 75)).toBe(
      "https://www.youtube-nocookie.com/embed/KG8JZJ22NQI?rel=0&start=75",
    );
  });
});
