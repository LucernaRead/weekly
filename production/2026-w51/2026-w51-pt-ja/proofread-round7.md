**Verdict: FINAL — 0 issues.**

# W51 pt-ja — Independent proofread, round 7 (2026-12-10)

Proofreader: independent round-7 proofer (not the FIX6 fix agent). Basis: the
rendered product as shipped after the round-6 kinsoku fixes (print PDF
`Lucerna-VOL8.pdf`, web PDF `Lucerna-VOL8.web.pdf`, 8 SVG + 8 card PNG).
Every check below was re-run or re-read by this proofer; the FIX6 log was
used only as a pointer to what to verify, never as evidence.

Scratch (all logs, dumps, scripts): `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-pt-ja-r7-dec09/`

## 0. Note on a scratch-file incident during this round (disclosed)

My first kinsoku-sweep run used the round-6 script copied verbatim, whose
`SCRATCH` path still pointed at the round-6 scratch dir: it overwrote two
round-6 evidence files (`all-lines-r6.tsv`, `sweep-report-r6.txt`) with the
round-7 output. Both were restored immediately afterwards:

- `all-lines-r6.tsv` restored from the FIX5 dump
  (`scratch-correction-pt-ja-dec09/all-lines-fix5.tsv`, md5
  `66edc9927d76d226e1764b0df5db749b`), which the round-6 report states is
  byte-identical to the round-6 dump. Verified: the restored file diffs
  against the round-7 dump in exactly the 5 changed lines (3 P3 + 2 P6).
- `sweep-report-r6.txt` restored from `kinsoku-r6.log` in the same dir
  (the script prints exactly the report it writes, so the log content is
  the file content; `diff` clean).

The round-7 sweep script was then repointed at my own scratch
(`kinsoku_sweep_r7.py`, outputs `all-lines-r7.tsv` /
`sweep-report-r7.txt`) and re-run: identical results (dump md5
`c8148b1b67f4bb7f4d6417082f6ef91e`, same as the FIX6 dump). No edition
file, core file, or other scratch was touched.

## 1. Fix verification (the two round-6 kinsoku fixes landed)

- SHAs re-computed, all four match the brief exactly:
  - `2026-w51-pt-ja.text.md` 51,968 B `66e60d34b0b39feb7c995887c80cae5d7dc3b473d1f9a7a5ee9c39ad257478f0`
  - print `Lucerna-VOL8.pdf` 12,757,578 B `1b2a0c7b33f3a64f9280d97140ed0efafeaa39b682ed8ab9ca53f6d47abfdb40`
  - web `Lucerna-VOL8.web.pdf` 786,902 B `dea954f449f6bb699c274f27d35e566aef6e36058de2bd29adddb4f9698789b5`
  - `ABSTRACT.txt` 493 B `f9c45c0ea598d99c7e5b9bb4cc8d9deed673758c6cd701fcf211350ec1b527ab` (unchanged)
- Text diff (new `.text.md` vs the pre-fix backup in
  `scratch-fix-pt-ja-r6-dec09/backup/`): **exactly two lines** —
  line 325 (`サングラスの歌手` → `サングラスをかけた歌手`) and line 735
  (`選びましょう` → `選んでください`). Nothing else differs.
- Answer registry re-dumped from the current edition sources
  (`dump_ed_reg_r7.py`, the FIX6 stub-runner repointed at my scratch):
  **150 entries, byte-identical to the FIX6 registry and to the FIX5
  registry** — all 150 answer keys, pages, levels, types and notes
  unchanged by this fix.
- Kinsoku sweep re-run fresh (`kinsoku_sweep_r7.py`, visual-line
  grouping): **1,390 visual lines, 0 violations, 0 strict-notes**
  (round 6: 0 violations + 2 strict-notes — both notes are gone). The
  dump differs from the FIX5 dump in exactly 5 lines (3 P3 + 2 P6), and
  is byte-identical to the FIX6 dump.
- Visual check of both fixes on the rendered cards (zoomed crops in
  scratch: `qc-p3-caption-r7.png`, `qc-p6-bridge-r7.png`):
  1. P3 caption: last line reads `リッチーが公演する。` — リッチー whole
     on one line, no ー at line head; credit line
     `Foto: Ruda Jesień / Wikimedia Commons — CC0` clean below.
  2. P6 section-A bridge: `上の二つの表を見て、正しい答えを選んでく` /
     `ださい。` — clean, no small kana at line head.
- Print text layer: `サングラスをかけた歌手` 1×, `サングラスの歌手`
  0×; `選んでく` / `ださい。` on consecutive lines 583–584 (the wrap);
  `98. internações` 1×; `150. ✓ モデル文は下（100語）` 1×,
  `Texto modelo abaixo` 0×. The four untouched `選びましょう` bridges
  (P2–P5 section instructions) are still present (4× in `.text.md`,
  4× `選び` in the print text); they wrap as `選びましょ` / `う。`,
  which is permitted — う is a full-size kana, not a line-start
  prohibited character, and the sweep passes all of them.

## 2. Mechanical gates — independently re-run

- `tools/p8.py compare` (edition P8 vs core-pt P8): **CLEAN**,
  150/150 noted both sides, missing=[] extra_count=0, keydiff=**[98]**
  only.
- `tools/p8.py extract` (both SVGs): 150/150 noted each. Printed keys
  vs the registry: **149/150 match** — the only mismatch is Q150
  (registry key `Texto modelo abaixo` vs printed `✓`), the known
  exporter artifact, same as FIX5/FIX6.
- `tools/occlusion_audit.py`: selftest OK (all 6 planted classes fired,
  clean controls silent); real audit **0 flags** on the edition SVGs.
- `tools/freeze.py baseline` (core-pt, re-run by this proofer): **8/8
  SVGs byte-identical**; core integrity re-hashed unchanged.
- `tools/freeze.py diff` (true rebuilt core vs edition): **added CJK
  3869, added Latin 286 strings**, per-page +61/−30, +61/−33, +69/−42,
  +62/−36, +72/−38, +42/−26, +86/−43, +678/−204. Decisive cross-check:
  the freeze-diff JSON vs the round-6 JSON is **identical on pages 1,
  2, 4, 5, 7, 8**, and on pages 3/6 the removed sets are identical
  while the added sets differ only in the two reworded Japanese
  strings (P3 CJK 355→358, P6 172→173; +4 total = P3 +3 / P6 +1).
  No other core text changed in FIX6. (Note on method: the removed
  strings include furniture/captions/instructions that this edition
  renders in Japanese by design — e.g. the P1 date line is
  `2026年12月14日〜20日` instead of the core's
  `14 A 20 DE DEZEMBRO DE 2026`, and photo captions are translated —
  so a naive Latin word-multiset comparison is not the right test; the
  JSON-level diff against round 6 is.)
- `pdftotext -layout` print vs web: **byte-identical** (107,492 B each).
- `pdffonts`, re-run: print **18 CJKjp subsets, 0 CJKsc**; web **18
  CJKJP, 0 CJKSC**.
- SVG font families, counted fresh: Noto Sans CJK JP **294** + Noto
  Serif CJK JP **367**, **0 SC** (Newsreader 1879, UnifrakturMaguntia 1).
- Web PDF: 8 pages, 5/5 images JPEG (DCTDecode), 0 Flate.
- Simplified-residue scan (re-run, `scan_simplified_r7.py`, OpenCC s2t
  + EUC-JP refinement): rendered text (280 distinct CJK, 3,210
  occurrences) **0 chars, 0 occurrences**. Build sources: 21
  s2t-changing chars, 19 of them legitimate Japanese kanji in EUC-JP;
  the 2 not in EUC-JP are the same non-rendered code text as FIX5/FIX6
  — `帯` in a `svglib.py` comment and `語` in a `gates_core.py` check
  string (that file is not imported by the build). 0 occurrences in any
  SVG / `.text.md` / ABSTRACT.

## 3. Full proofread of the rendered product (read end to end)

- Read the full `.text.md` (P1–P8 + all 150 answers) and all 8 cards
  page by page. Portuguese spelling, accents, agreement, conjugation,
  punctuation: no errors found. Japanese explanation layer: every
  glossed word occurs in the body text; no fact outside the core is
  introduced; the layer is entirely Japanese (plus the Portuguese
  headwords it glosses).
- All 150 answers re-checked against question stem, body text and
  charts: no wrong key. The `.text.md` Answers appendix (149 entries +
  the Q150 ✓ form) matches the registry exactly — 0 mismatches in
  level, type, key and note (verified by script, `answers_check_r7.py`).
  Spot-verified arithmetic: P6 chart 50.4% + 49.6% = 100%; 10 states
  listed (Bahia, Mato Grosso, Mato Grosso do Sul, Goiás, Minas
  Gerais, São Paulo, Rio de Janeiro, Espírito Santo, Paraná, Santa
  Catarina) + DF; P4 Palmeiras titles 1998/2012/2015/2020 + 2026 = 5th;
  Flamengo 82 / Palmeiras 75 points consistent on P1 and P4; P5 Fuvest
  31.7 mil / 8,147 vagas, Unesp 65,706 / 5,850, Enem 45+45 / 90
  questions; P3 Sandy & Junior 6 + 6 dates, Multishow Anitta 10 /
  João Gomes 6 / Jão & Marina Sena 5, 19 categories.
- Weekdays re-verified with `date` (America/Sao_Paulo): 2026-11-21 Sat,
  11-29 Sun, 12-02 Wed, 12-03 Thu, 12-04 Fri, 12-05 Sat, 12-06 Sun,
  12-07 Mon, 12-13 Sun, 12-14 Mon, 12-15 Tue, 12-16 Wed, 12-17 Thu,
  12-18 Fri, 12-19 Sat, 12-20 Sun, 12-21 Mon, 12-25 Fri, 12-26 Sat,
  12-31 Thu, 2027-01-01 Fri, 2027-01-24 Sun — every weekday claim in
  the edition matches its date.
- Level badges checked on the rendered cards against the answer
  appendix levels (P1 Q1–6 A2×5/B1, P2 Q11–28, P3 Q29–46, P4 Q47–64
  all B1, P5 Q65–82, P6 Q83–100 all B2, P7 Q101–112 A2/B1/B2,
  P8 Q113–150): all match.
- Cross-references: P1 "NESTA EDIÇÃO" page/level list matches P2–P8;
  P7 "FRASES DA SEMANA" 8 quotes verbatim from the body with correct
  page numbers (P1–P7); P7 "A PRÓXIMA SEMANA (VOL.9)" dates/weekdays
  consistent; P2 "E VOCÊ?" promise vs P7 "CARTAS DOS LEITORES"
  (editorial example + VOL.9 carry-over note) consistent.
- Model essay (Q150): 100 words by this proofer's own count (101
  whitespace tokens minus the standalone em-dash); content dates all
  match the week's events (Sun 6 final, Mon 7 Unesp, Wed 16 Vingadores,
  Thu 17 Duna, Fri 18 13º, Sun 20 4th candle).
- ABSTRACT.txt: single line, Japanese, no ASCII double quotes, facts
  correct (Dec 14–20, Vingadores + Duna, 13º 2nd parcela, Mega > R$1
  bilhão, Sandy & Junior, Fuvest phase 2, covid resurgence, 150
  questions, A2–B2, answers p8).
- Visual check of all 8 cards: no overflow, overlap, truncation, tofu,
  footer intrusion, or line struck through text anywhere. P8 answers
  1–150 all present with a clean gap above the footer (tail crop in
  scratch: `qc-p8-tail-r7.png`; last line `150. ✓ モデル文は下（100語）`).
  Images with correct captions/credits on P1 (Washoe Theater), P3
  (Budapest concert), P5 (library), P7 (Thomas Nast 1881), P8
  (Copacabana 1927–1933). P6 chart bars proportional (50.4% > 49.6%).
- Core layer: freeze diff (§2) proves no core text changed between
  FIX5 and FIX6 except the two reworded Japanese strings.

## 4. Inherited items (recorded, not issues in this round)

- P3 `[TO-FILL: vencedores do Prêmio Multishow 2026, 9 de dezembro]` —
  exactly 1× in the rendered SVGs and 1× in the print text; the
  Multishow winners were unknown at the Dec 7 close. Present in
  round-5 FINAL and accepted there.
- Q98 keydiff [98] (edition plural `internações` vs core singular
  `internação`) — deliberate and grammatically correct (§2).
- P8 short tails (Q134 `所` / Q136 `的語` / Q98 `＋目的語` / Q140 `の動詞`)
  — same as core, inherited.
- The 2 non-rendered Simplified code-text chars (§2) — comments/check
  strings only, 0 rendered occurrences.
- The four untouched `選びましょう` section bridges (P2–P5) wrap as
  `選びましょ` / `う。` — う is a full-size kana, line-start permitted,
  sweep-clean; FIX6 explicitly left these strings alone.

## 5. What was NOT changed

Only `proofread-round7.md` (this file) was written in the edition dir,
plus scratch files under `hidden_files/w51/scratch-proof-pt-ja-r7-dec09/`.
No other edition file, no core-pt file, no index.json, no commit/push.
(One scratch incident is disclosed in §0; the two affected round-6
files were restored to their original content.)
