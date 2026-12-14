# finlearn — quantitative swing-trading learning plan

A self-paced, 70-lesson curriculum (Markdown under [`trading-plan/`](trading-plan/00_README_and_assumptions.md)) plus runnable Python exercises and a small local reader website. Education only, not financial advice.

## Reader website (Bun)

Requires [Bun](https://bun.sh) ≥ 1.4.

```sh
bun install
bun run dev        # http://localhost:3000, reloads on code changes
# or: PORT=3000 bun run start
```

- Left sidebar: chapters as accordions, sections underneath, with a checkbox per section.
- Progress is stored in your browser's `localStorage` (key `storageKey` in `course.config.json`, currently `finlearn:progress:v1`). Storage is per origin, so keep using the same host and port (default 3000) or your checkmarks will not show up.
- Markdown files are read on every request: edit a file and reload the page.
- Lesson headers render as an objective callout, fact cards and a study-plan list; exercises written as `(A) …; (B) … Self-check: …` render as numbered steps. YouTube links inside lessons embed inline as a player (several in one block become a carousel).

Other commands:

```sh
bun test           # unit tests for content rendering and progress storage
bun run check      # quality checks over trading-plan/, driven by course.config.json (add -- --json for JSON)
```

## Python exercises (uv)

Requires [uv](https://docs.astral.sh/uv/). uv installs Python 3.12 for the project if needed.

```sh
cd trading-plan/exercises
uv sync
uv run python run_all.py --synthetic   # offline, deterministic self-checks
uv run python run_all.py --real        # downloads free daily prices (network needed)
uv run python ex02_returns_volatility.py --synthetic   # a single exercise
```

Open the `exNN_*.py` files in VS Code to run them cell by cell (`# %%` markers). See [`trading-plan/exercises/README.md`](trading-plan/exercises/README.md) for tested status and data limitations.

## Build a course on another topic

The system agent skill `learning-site-builder` (`~/.skills/learning-site-builder`) turns a chat about any topic into a site like this one. It covers the interview, the brief and plan templates, research and writer delegation, and a reusable site template (`template/`) with a configurable checker. This repo's reader and checker are driven by [`course.config.json`](course.config.json), as in that template. Ask your agent to "use the learning-site-builder skill" and name the topic.
