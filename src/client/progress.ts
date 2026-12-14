export type Section = { id: string; title: string };
export type Progress = {
  version: 1;
  /** sectionKey → ISO date when marked done */
  done: Record<string, string>;
  last: { chapter: string; section: string | null } | null;
};

export function emptyProgress(): Progress {
  return { version: 1, done: {}, last: null };
}

const isPlainObject = (v: unknown): v is object => typeof v === "object" && v !== null && !Array.isArray(v);

/** Parses persisted progress; anything malformed yields empty progress. */
export function parseProgress(raw: string | null): Progress {
  if (raw === null) return emptyProgress();
  let data: unknown;
  try {
    data = JSON.parse(raw);
  } catch {
    return emptyProgress();
  }
  if (!isPlainObject(data) || !("version" in data) || data.version !== 1) return emptyProgress();
  if (!("done" in data) || !isPlainObject(data.done)) return emptyProgress();
  if (!Object.values(data.done).every((v) => typeof v === "string")) return emptyProgress();
  const rawLast = "last" in data ? data.last : null;
  let last: Progress["last"] = null;
  if (rawLast !== null) {
    if (!isPlainObject(rawLast) || !("chapter" in rawLast) || typeof rawLast.chapter !== "string") return emptyProgress();
    const section = "section" in rawLast ? rawLast.section : null;
    if (section !== null && typeof section !== "string") return emptyProgress();
    last = { chapter: rawLast.chapter, section };
  }
  return { version: 1, done: data.done as Record<string, string>, last };
}

export function sectionKey(chapterId: string, sectionId: string): string {
  return `${chapterId}#${sectionId}`;
}

export function toggleDone(p: Progress, key: string, now = new Date()): Progress {
  const done = { ...p.done };
  if (key in done) delete done[key];
  else done[key] = now.toISOString();
  return { ...p, done };
}

export function setLast(p: Progress, chapter: string, section: string | null): Progress {
  return { ...p, last: { chapter, section } };
}

export function chapterCount(p: Progress, ch: { id: string; sections: Section[] }): { done: number; total: number } {
  const done = ch.sections.filter((s) => sectionKey(ch.id, s.id) in p.done).length;
  return { done, total: ch.sections.length };
}

/** `key` comes from course.config.json `storageKey`; changing it orphans saved progress. */
export function loadProgress(storage: Pick<Storage, "getItem">, key: string): Progress {
  return parseProgress(storage.getItem(key));
}

export function saveProgress(storage: Pick<Storage, "setItem">, key: string, p: Progress): void {
  storage.setItem(key, JSON.stringify(p));
}
