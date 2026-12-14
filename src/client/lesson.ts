export type FieldLabel = { name: string; detail: string };

const FIELD_LABEL_RE =
  /^(Objective|Learning outcomes|Difficulty|Notes|Read|Watch \/ Listen|Exercise|Practice|Trading practice|Journal prompt|Total time|Sources verified on|Suggested date)(?:\s*\(([^)]*)\))?:$/;

const STEP_SPLIT_RE = /(?:;\s*|(?<=:)\s+)(?=\((?:[A-Z]|\d)\))|(?<=[.!])\s+(?=Self-check:)/;

const STEP_MARKER_RE = /^\(([A-Z]|\d)\)\s*/;

export function parseFieldLabel(text: string): FieldLabel | null {
  const match = FIELD_LABEL_RE.exec(text.trim());
  if (!match) return null;
  return { name: match[1]!, detail: (match[2] ?? "").replace(/\s*,\s*/g, " · ") };
}

export function splitStepText(text: string): string[] {
  return text.split(STEP_SPLIT_RE);
}

export function takeStepMarker(text: string): { marker: string; rest: string } | null {
  const match = STEP_MARKER_RE.exec(text);
  if (!match) return null;
  return { marker: match[1]!, rest: text.slice(match[0].length) };
}
