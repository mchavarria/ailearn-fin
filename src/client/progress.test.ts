import { expect, test } from "bun:test";
import {
  chapterCount,
  emptyProgress,
  loadProgress,
  parseProgress,
  saveProgress,
  sectionKey,
  setLast,
  toggleDone,
} from "./progress.ts";

test("corrupt or wrongly shaped storage yields empty progress", () => {
  expect(parseProgress("{not json")).toEqual(emptyProgress());
  expect(parseProgress(JSON.stringify({ version: 2, done: {}, last: null }))).toEqual(emptyProgress());
  expect(parseProgress(JSON.stringify({ version: 1, done: { a: 1 }, last: null }))).toEqual(emptyProgress());
});

test("toggling a section twice removes it without mutating the input", () => {
  const key = sectionKey("02_chapters/ch01", "lesson-1");
  const start = emptyProgress();
  const once = toggleDone(start, key, new Date("2026-11-18T10:00:00Z"));
  expect(once.done[key]).toBe("2026-11-18T10:00:00.000Z");
  expect(start.done).toEqual({});
  expect(key in toggleDone(once, key).done).toBe(false);
});

test("chapterCount ignores keys for sections that no longer exist", () => {
  let p = emptyProgress();
  p = toggleDone(p, sectionKey("ch", "a"));
  p = toggleDone(p, sectionKey("ch", "removed"));
  p = toggleDone(p, sectionKey("other", "a"));
  const ch = { id: "ch", sections: [{ id: "a", title: "A" }, { id: "b", title: "B" }] };
  expect(chapterCount(p, ch)).toEqual({ done: 1, total: 2 });
});

test("save/load round trip is isolated per storage key", () => {
  const map = new Map<string, string>();
  const storage = { getItem: (k: string) => map.get(k) ?? null, setItem: (k: string, v: string) => void map.set(k, v) };
  const p = setLast(toggleDone(emptyProgress(), sectionKey("ch", "a")), "ch", "a");
  saveProgress(storage, "course-a:progress:v1", p);
  expect(loadProgress(storage, "course-a:progress:v1")).toEqual(p);
  expect(loadProgress(storage, "course-b:progress:v1")).toEqual(emptyProgress());
});
