# Editing the course

This file is for people (and AI agents) **changing the course**. If you are coaching a learner, read `AGENTS.md` instead.

## Who reads what

- `AGENTS.md` and `UCA-teaching.md` are the **course coach's** prompt. An AI reads them before every coaching session.
- Each lesson file (`01-second-brain.md` to `18-maintenance.md`) is read by that coach while teaching. Write lessons as instructions to the coach, with quoted lines it can say to the learner.
- Keep the two AI roles apart: the **course coach** teaches, the **implementation agent** writes code. Prompts the learner pastes to build things go to the implementation agent. See `UCA-teaching.md`.

## Lesson shape

Most teaching lessons use this shape, in this order (a few, like 01, 10 and 14, differ):

1. `## Stage Start`: what to tell the learner first
2. `## Phase 1: Understand — [[UCA-teaching.md]]`, then Phase 2: Contextualize and Phase 3: Apply, written the same way
3. `## What They Should Write`: notes for the learner's second brain
4. `## Gate`: yes/no checks, ending with a link to the next lesson, like `[[10-goat-app]]`

Adding or renumbering a lesson? Also update the table in `AGENTS.md`, the list in `README.md`, and the `progress.md` template in `01-second-brain.md`.

## Links

- Link course files with wikilinks: `[[09-skills]]` or `[[UCA-teaching.md]]`.
- Paths in the learner's second brain (`security/...`, `lessons/...`, `[[progress]]`) are their files, not ours.
- Refer to lessons by number, like "lesson 9" or "stage 7b". The number is the file's prefix. If you add a title, as in "Stage 3 (Spec Writing)", it must match that file's heading.
- Run `python3 scripts/check_links.py` before you open a pull request. CI runs it too.

## Writing style

- Plain words and short sentences. Many learners speak English as a second language.
- New text: no em dashes. Use a colon, a comma, or a new sentence. Older text still has them; replace them when you edit that part anyway.
- Explain any technical word the first time a lesson uses it.
- Keep examples secular and everyday: a sports club, a small shop, a family recipe app. No religious or ministry examples.

## Safety

The security red lines in `AGENTS.md` apply to lesson content too. Don't add an exercise that breaks one (for example, pasting a real API key into a chat).
