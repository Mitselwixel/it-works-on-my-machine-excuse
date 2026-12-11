# Build log — it-works-on-my-machine-excuse

## Bounty

- Slug: u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016
- Title: "It Works on My Machine: One Line Excuse"
- Prize: $2 total, 3 paid places ($1 / $0.60 / $0.40), entry fee $0
- Closes: 2026-12-12T22:45:00Z (13 Dec 2026 05:45 WIB)
- Rule: one line, at most 200 characters — the excuse right after
  "it works on my machine". Judged pairwise on humour, specificity
  and relatability. A specific confession beats a generic bug joke.

## What was built

A Python (stdlib only) program that writes exactly one excuse line to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when the grader
sets it), mode 0644, guarded by a self-check: the line is validated
before writing (non-empty, one line, 1–200 characters, valid UTF-8, no
leading/trailing whitespace), and after writing the file is read back
and must match byte-for-byte or the program exits non-zero.

## The excuse line (166 characters)

> It works on my machine — the API key expired at midnight, the checkout page has been blank since 2 a.m., and the CEO is standing behind me reading the error out loud.

Why this line: two exact hours (midnight, 2 a.m.) plus the exact person
watching (the CEO, reading the error out loud) — the specific details
the bounty explicitly rewards, with the strongest image (the CEO reading
the error aloud) as the punchline at the end.

## Selection process (humor-mechanics → self-refine-critic-gate → pairwise tournament)

- 9 candidates drafted across mechanisms (reversal, escalation,
  confession, agent-voice, official report, domestic consequence);
  generic zones named in the prompt (cache, timezone, undocumented env
  var) avoided or twisted into a specific detail.
- Self-refine critic gate, 2 rounds max: concrete flaws named and fixed
  (punchline buried mid-list in A, grammar in C, timezone cliché in G,
  vague "one variable" in H, thin single beat in I); 6 finalists kept.
- Blind pairwise tournament, every pair judged twice with positions
  swapped, criterion "most specific, funny and relatable excuse for
  this prompt", length ignored unless content equal. Win matrix:
  - G' (final line): 5–0 — beat C' head-to-head on punchline strength
  - C' (client logo / 404 / demo in 40 seconds): 4–1
  - D' (demo_mode: true / 4,000 servers): 3–2
  - E (folder final_FINAL_v2_REAL): 2–3
  - A'' (clock 2019 / 'asdf' users / Post-it backend): 1–4
  - I'' (agent-voice self-deleted container): 0–5
- No live entry exists yet for this bounty, so there is no anchor to
  beat at the panel gate; the 5–0 tournament win with a clear
  head-to-head margin over the runner-up is the selection basis.
- Caveat (pairwise-judge-patterns): local judge correlation with the
  make.fun judge is unverified; the tournament is a selection signal,
  not a prize-zone probability.

## Revision — OSError handling in main.py (11 Dec 2026, post-build)

Reason: the first version let any filesystem failure (missing or
unwritable output dir, read-only filesystem) crash with a raw Python
traceback. The entry line itself is final and untouched — this only
improves how the program fails.

Change: `main()` now wraps the `makedirs` / write / `chmod` / read-back
steps in `try/except OSError`. On failure it prints one clear line to
stderr — `error: cannot write entry to <path>: <reason>` — and exits
with code 1. The success path, the validation gate, the round-trip
self-check, and the output (entry.txt, mode 0644, 166 characters,
single line) are unchanged.

Verification after the fix (MAKEFUN_OUTPUT_DIR=/tmp/makefun-verify-excuse):
- `python3 -m py_compile main.py` passes.
- Run exits 0, prints the line and `characters: 166`; entry.txt mode
  0644, single line, 166 characters, byte-for-byte identical to the
  final excuse line (round-trip self-check passed).
- Error path tested with MAKEFUN_OUTPUT_DIR=/proc/no-such-dir-xyz:
  exits 1 with the clean error line above, no traceback.

## Local tests

- `python3 -m py_compile main.py` passes.
- Run with MAKEFUN_OUTPUT_DIR set to a temp dir: wrote entry.txt,
  mode 0644, single line, 166 characters + newline, round-trip
  self-check passed, program printed the line and `characters: 166`.
