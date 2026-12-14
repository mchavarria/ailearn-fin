import path from "node:path";

export type PositionKind = "study" | "project" | "review";

/** Shape of `course.config.json` at the project root. See the skill's references/site-template.md. */
export type CourseConfig = {
  title: string;
  /** localStorage key; changing it orphans saved progress. Bump the `:vN` suffix only on purpose. */
  storageKey: string;
  /** Markdown content root, relative to the project root. */
  contentDir: string;
  catalogFile: string;
  chapterDir: string;
  chapters: number;
  lessonsPerChapter: number;
  /** One entry per lesson position in a chapter (index 0 = position 1): its kind and core-minute cap.
   *  Only `study` lessons must cite a required catalog ID on their Read line. */
  positions: { kind: PositionKind; cap: number }[];
  chapterCap: number;
  /** ISO date of lesson 1 for the suggested calendar, or null for no dates. */
  startDate: string | null;
  /** Number of learning outcomes LO1..LOn that must each be covered. */
  outcomes: number;
  /** Catalog ID prefixes, e.g. BK-01. */
  idPrefixes: string[];
  /** Prefixes that never satisfy the "at least one required read" rule (e.g. optional video/podcast). */
  optionalIdPrefixes: string[];
  requiredLabels: string[];
};

export const PROJECT_ROOT = path.resolve(import.meta.dir, "..");

export async function loadConfig(root = PROJECT_ROOT): Promise<CourseConfig> {
  const config = (await Bun.file(path.join(root, "course.config.json")).json()) as CourseConfig;
  if (config.positions.length !== config.lessonsPerChapter) {
    throw new Error("course.config.json: positions length must equal lessonsPerChapter");
  }
  return config;
}
