# BUILD-REPORT — Release Notes From Real Life

- Competition: `u-mgwals-release-notes-from-real-life-d5b2f040` — "Release Notes From Real Life", $2, 8 paid places
- Entry deadline: Wed 2 Dec 2026 19:05 WIB (2026-12-02T12:05:00Z)
- Built: 2026-12-01 ~22:50–23:05 WIB, fresh session after the opening (opened 2026-12-01T15:01:58Z)
- Kit: downloaded from `https://make.fun/c/u-mgwals-release-notes-from-real-life-d5b2f040/kit`
  (the `/api/.../kit` endpoint returns the kit.json manifest only; the
  tarball lives at `/c/<slug>/kit` per the kit CLI's own download command)

## Kit hash verification

All 8 files listed in kit.json verified against their sha256 (sizes match):

- RULES.txt — OK (80,547 bytes)
- cli/makefun.mjs — OK (47,477,263 bytes)
- cli/site.json — OK (35 bytes)
- competition.yaml — OK (27,978 bytes)
- harness/CODE.sha256 — OK (21,827 bytes)
- harness/SOURCES.sha256 — OK (21,827 bytes)
- harness/harness-src.tar.gz — OK (3,397,583 bytes)
- harness/harness-src.tar.gz.sha256 — OK (85 bytes)

Tarball sha256: `349a9c3ec399f024534b3e3632f7308694d34f3b736ec007c8e2e5b5684a0cb5`
(manifest `bundle_sha256` is the canonical-JSON bundle hash, not the .tar.gz
file hash — per-file verification above is the kit's own check and it passes
in full.)

## Grader (from competition.yaml + RULES.txt, read in full)

- Program (main.py, Python 3.13 runtime) writes one text to `/output/entry.txt`.
- Gate: UTF-8, 1–160 characters, not only whitespace. Only a valid entry is judged.
- Judge: pairwise, model z-ai/glm-5.3-flash, criteria in order: (1) reads as a
  real one-line changelog about an everyday habit / minor life bug; (2) real
  joke or twist, got on first pass; (3) concrete moment / object / sound /
  number; (4) fewest words, funniest phrase last, never explains the joke;
  (5) flat, factual, unflattering release-note tone, no motivational uplift.
- Blind rounds ON (next round 2026-12-01T22:02:58Z); top 500 dev-board
  entrants go to the final heat; 3 Swiss rounds + top-10 playoff.
- Transcripts required (parent handles bundling/submission from this build).
- No local grade: the server grades every entry. No network in the sandbox;
  the program reads nothing and writes only `/output/entry.txt`.

## Entry text (final)

> [BUG-1187] v2.4.1 — Snooze capped at three presses. The fourth press emails your boss that you're working from home.

- 116 characters, 118 bytes, one line, no trailing newline.

## Revisions (3 rounds on the text, 3 writes of main.py)

- Round 1 — 8 candidates drafted across habits (snooze, phone battery,
  fridge light, browser tabs, "start Monday", laundry piles, microwave,
  chair). The brief's own examples (3 a.m. wake-up, chair-as-wardrobe, gym
  membership v0.0.1) were dropped deliberately: with 815 entries already in,
  those three will be heavily duplicated.
- Round 2 — cut to 5 finalists and tightened each: microwave beeps (114
  chars), phone battery (100), snooze/boss (116), 47 tabs (119), fridge
  light (110). Each scored against the judge's 5 criteria in order.
- Round 3 — pairwise by the brief's own decision procedure (first criterion
  where they differ decides, unless a later one differs by much more):
  snooze/boss beats microwave on criterion 2 (bigger twist: the boss is
  emailed); beats phone battery on criterion 2 (a real twist vs a deadpan
  shrug — the phone line's criterion-3 number advantage, 3 numbers vs 2,
  is not "much more"); beats tabs/fridge on criteria 1+2 (version number
  plus bug-ID changelog vocabulary, stronger twist). Final pick: snooze/boss.

## Verification (local, 2026-12-01 23:02 WIB)

- `python3 main.py` run twice; both outputs byte-identical:
  sha256 `33049a24b958c08b18b0b3c79d0e8ed844583d811c8f48ffe188b4fdacced09e`
- Gate check on `/output/entry.txt`: 116 chars, 118 bytes, single line,
  non-whitespace → PASS (1–160 chars, UTF-8)
- `entry.txt` in this repo is a byte copy of the program's output.
- No network, no environment reads, no input files in main.py (stdlib only).

## Files

- `main.py` (1,036 bytes) — entrypoint, writes `/output/entry.txt`
- `entry.txt` (118 bytes) — the exact entry text
- `README.md` (1,816 bytes) — badges + entry (repo_readme gate)
- `LICENSE` (1,064 bytes) — MIT
- `BUILD-REPORT.md` — this file

Note for the submitter: the README badge URLs assume the GitHub repo
`shusay12/makefun-release-notes-from-real-life-20261201`. If the repo is
created under a different owner/name, update the rank/reward badge URLs in
README.md to match before submitting, or the repo_about/repo_readme checks
will fail. The repo must be created after the competition opened
(2026-12-01T15:01:58Z) and needs a GitHub About website on make.fun plus
the `makefun` topic.
