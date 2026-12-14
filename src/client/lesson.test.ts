import { describe, expect, test } from "bun:test";
import { parseFieldLabel, splitStepText, takeStepMarker } from "./lesson.ts";

describe("parseFieldLabel", () => {
  test("splits name and timing detail", () => {
    expect(parseFieldLabel("Read (≈ 5 min):")).toEqual({ name: "Read", detail: "≈ 5 min" });
    expect(parseFieldLabel("Watch / Listen (optional, ≈ 5 min):")).toEqual({
      name: "Watch / Listen",
      detail: "optional · ≈ 5 min",
    });
    expect(parseFieldLabel("Objective:")).toEqual({ name: "Objective", detail: "" });
    expect(parseFieldLabel("Trading practice (≈ 0 min):")).toEqual({ name: "Trading practice", detail: "≈ 0 min" });
  });

  test("rejects bold text that is not a lesson label", () => {
    expect(parseFieldLabel("Floor Pike Push-Ups")).toBeNull();
    expect(parseFieldLabel("Stop rule:")).toBeNull();
  });
});

describe("splitStepText", () => {
  test("separates lettered steps and the self-check", () => {
    expect(splitStepText("After warm-up: (A) ")).toEqual(["After warm-up:", "(A) "]);
    expect(splitStepText(" 4 × 6 reps (90 s rest); (B) ")).toEqual([" 4 × 6 reps (90 s rest)", "(B) "]);
    expect(splitStepText(" 2 × 10 reps. Self-check: elbows track inward.")).toEqual([
      " 2 × 10 reps.",
      "Self-check: elbows track inward.",
    ]);
  });

  test("leaves parenthesised timings and plain text alone", () => {
    expect(splitStepText("(3 min rest between tests; stop on pain): ")).toEqual([
      "(3 min rest between tests; stop on pain): ",
    ]);
    expect(splitStepText("Gentle hangs; easy walk.")).toEqual(["Gentle hangs; easy walk."]);
  });
});

describe("takeStepMarker", () => {
  test("extracts letter and digit markers", () => {
    expect(takeStepMarker("(B) Strict raises")).toEqual({ marker: "B", rest: "Strict raises" });
    expect(takeStepMarker("(2) Max rows")).toEqual({ marker: "2", rest: "Max rows" });
    expect(takeStepMarker("Self-check: x")).toBeNull();
  });
});
