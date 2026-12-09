# WEEKLY-KIT — 2026-w51-de-zh-cn

German target, Simplified Chinese reader explanations. Lucerna Weekly
VOL.8, week 14–20 December 2026. Fan-out of FINAL core `core-de`
(independent round 5, 0 issues).

- Source core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-de/`
  - Print 7,428,649 B,
    SHA-256 `cc4747e5988dfa8b6ecc26e4349ecdf1dba219245d0360e4e3276b90b2839b5d`
  - Web 1,193,560 B,
    SHA-256 `1a85075675f315d10bbee968f27be59456519e09f94b08020b844c8856b88bd0`
  - 150 exercises (A2 69 / B1 68 / B2 13); MUSTER 100 words.
    Lead: «Vier Kerzen, ein Finale». 6 TO-FILL.
- This edition: 8 pages, 150 exercises, same numbering and keys.
- Scratch/logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-de-zh-cn-dec09/`

## Translation conventions (explanation layer only)

Frozen byte-identical: German articles, exercise prompts/options/matching
words, keys (3rd arg), MUSTER text, captions, heads, box titles/items,
chart labels, table rows, P7 lesson paras/examples, clinic wrong/right
sentences, `label`/`invite`/reader letter, teaser, P8 writing prompt,
`— 第n版 —` separators (page separators translated), P8 keys header
German parts. Notes (4th arg): 84 of 150 translated where explanatory
(German grammar terms kept, glossed in Chinese); pure facts kept
verbatim (dates, scores, amounts, arithmetic, verb forms).

Translated: bridges/glosses (German term kept, explanation in Simplified
Chinese), vocab `words` lists (term kept, gloss in Chinese), P7 `tb`
explanations after `=`, clinic notes (3rd element), P7 intro, `defer`,
word-of-week explanation, phrases second elements, masthead/tagline/top
strip, "More on page 3", "More on pages 3 and 7", BLITZQUIZ caption,
"Answers on page 8", "The data of the week", etvous ("And you? … Write
two sentences in German!"), instr + type labels, P7 golden-sentence
glosses.

- Type labels: Lückentext→完形填空, Multiple Choice→选择题,
  Richtig oder falsch→判断对错, Satzbau→造句, Umschreiben→改写,
  Wortpaare→词语配对, Dialog→对话, Schreiben→写作.
- instr: Ergänzen→填空, Rechnen→计算, Entscheiden→判断, Ordnen→排序,
  Ordnen Sie zu→配对, Umschreiben→改写.
- Furniture: footer `Die Lucerna　德语周报 VOL.8　正文德语　讲解简体中文`
  + `第{n}版／共{total}版`; gloss prefix `译注｜`; top strip
  `WÖCHENTLICH AUF DEUTSCH　每周一期`; subtitle
  `德语周报　VOL.8　第四个降临节与手球决赛`; tagline
  `德语正文　简体中文讲解 — 为中文读者编写的版本`; P8 band
  `ÜBUNGEN & ANTWORTEN　练习与答案` /
  `SCHLUSSTEST　期末测验　Alle Antworten unten auf dieser Seite　全部答案见本页下方`;
  MUSTER label `MUSTER　范文（100词）`; ANTWORTEN header
  `ANTWORTEN　全部答案及简要注释（第1–8版）`; page separators
  `— 第{pg}版 —`; "Options:"→`选项：`; "Answers on page 8"→`答案见第8版`.

Applied via `scratch-fanout-de-zh-cn-dec09/apply_map.py` (122 string rules
+ 74 note rules, each asserting its exact pre-count; idempotent).
One collision found and fixed during application: the note `"39 von 83"`
also labels a P6 chart row (content56.py:160) and must stay German —
that rule is context-scoped to the `ex()` call.

## Build steps

Venv python (cairosvg lives only there):
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`

1. Scratch build copy at `scratch-fanout-de-zh-cn-dec09/build/`
   (content*.py, bslib4.py, svglib.py, run.py, render.py,
   render_serial.py, verify.py, dump_reg.py, assets/). Repoint the
   COPY's `verify.py` BUILD line to the scratch build dir (the
   edition's `verify.py` keeps the edition path). Run `run.py` ONLY in
   the scratch copy, NEVER in the edition dir (an in-place run rewrites
   the shipped SVGs).
2. `run.py`: require 0 FLOW OVERFLOW / TOO WIDE, TOTAL 150, P8-keys
   flow end inside 2560. Final: P1-headline 1836, P1-quiz 2486,
   P2-feature 1358, P2-ex 2270, P3-main 1285, P3-ex 1954, P4-ex 2283,
   P5-ex 2220, P6-ex 2235, P7 col3 1395.5, P8-battery 1274, P8-keys 2327.
3. `dump_reg.py` in the build copy → `scratch-…/registry.json`;
   compare vs `registry-core.json` (page/level/key identical 150/150;
   types differ legitimately by the translated labels; 84 notes
   translated).
4. `verify.py` in the build copy; require rc=0. Re-run in the edition
   dir after shipping to confirm the shipped copy verifies
   (SVGs byte-identical after the re-run).
5. Render under the shared lock
   (`/home/hatch/workspace/weekly-git/tools/render.lock.d/`): claim ONLY
   with a single `&&`-chained command + EXIT trap releasing only if this
   agent created the lock; 3-line owner.txt (`agent:`/`pid:`/`start:`);
   on mkdir failure sleep and re-check; NEVER touch another holder's
   lock; stale-lock removal only if owner.txt is >30 min old AND the
   owner PID is verified dead; foreground 5-second tight poll allowed
   when 2-minute polling repeatedly misses. Check free memory ≥500 MB
   first. `render_serial.py` per page + `pdf` merge, then
   `webpdf.py svg/ Die-Lucerna-VOL8-de-zh-cn.web.pdf` (first arg is the
   SVG directory, not the print PDF). Driver:
   `scratch-…/render_driver.sh` (all 8 cards).
6. Gates (logs in scratch dir): `freeze.py baseline` (core re-render),
   `freeze.py diff` core-svg vs edition-svg, `p8.py extract` +
   `p8.py compare`, `occlusion_audit.py`, `pdftotext` print vs web (one
   explicit file each, stdout `-`).
7. Slim the web PDF personally with
   `tools/flate_to_jpeg.py --quality 80` (webpdf.py output is Flate raw
   pixels, not JPEG — de-ko lesson); see `SLIM-LOG.md`.
8. Export `.text.md` via
   `scratch-…/export_text_fanout_de_zh_cn.py` (writes
   `2026-w51-de-zh-cn.text.md` into the edition dir; cross-checks the
   registry vs core; item 150 intact).
9. Visual proofread round 1 on the rendered cards (all 8 + P8 keys at
   2×); see `proofread-round1.md`.
10. Copy final `svg/`, `cards/`, print PDF, slim web PDF into the
    edition dir. The edition `verify.py` BUILD points at the edition
    dir.

NEVER edit `.py` build sources with `muse.write`/`muse.edit` (they strip
bracketed text and flatten indentation); use exec Python replacements
only. NEVER pass a glob to `pdftotext`. Furniture was written by hand
following the en-zh-cn precedent — `tables.py furniture zh-cn` errors
("no established furniture column for native 'zh-cn'").

## Fixes made in this edition

None. First build was clean: `run.py` 0 overflow, `verify.py` rc=0,
all three gates green, no re-render needed. (The P2 RECHNEN fix
`dy = max(sy3 + sh + 26, 1545)` was inherited from the de-en donor,
whose shorter UND SIE box had required it; the zh-cn P2 flow ends
1358/2270 clear it.)

## Gates (final build, 2026-12-09)

- `run.py`: TOTAL 150, 0 FLOW OVERFLOW / TOO WIDE; P8-keys 2327.
- `verify.py`: rc=0 — TOTAL 150, numbering continuous, SVGs
  byte-identical after verify run, style audit clean, P7 verbatim 8/8
  at 2× each, all forbidden terms absent on all pages, CJK present on
  all 8 pages, Traditional-only probe chars `{}`, footer +
  `第N版／共8版` on all 8 pages, top band no overlap, P1 edition line
  width 649.6 < 1774, P5/P6 chart bars exact, MUSTER label
  `MUSTER　范文（100词）`, MUSTER 100 words, P8 min SVG font 13.0 →
  9.75pt, registry freeze page/level/key OK 150/150.
- `verify.py` re-run in the edition dir after shipping: rc=0, same
  checks green.
- `freeze.py baseline` (core re-render): 8/8 SVGs byte-identical.
- `freeze.py diff` core vs edition: rc=0. Added CJK 1,793 chars total;
  added Latin 203 strings, all adjudicated (P8 answer-run re-wrap
  fragments, retained German gloss/words headwords, `VOL.8` furniture
  fragments, P7 German terms kept in translated explanations);
  removed strings are only German furniture/instructions — no stems,
  article text, or keys removed. Traditional chars in added CJK: NONE.
- `p8.py extract`: 150/150 noted. `p8.py compare`: CLEAN, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- `occlusion_audit.py`: 0 flags (selftest OK — all 6 planted classes
  fired, clean controls silent).
- `pdftotext` print vs web (pre-slim): byte-identical, 45,941 bytes
  each.
- Web PDF slimming: 1,480,486 → 634,205 B (42.8%); 5/5 DCTDecode;
  pdftotext slim vs print byte-identical (both modes); render diff
  worst 0.000332 ≤ 0.0005; see `SLIM-LOG.md`.
- Registry vs core: page/level/key identical 150/150.
- `.text.md` export: 48,123 bytes, 150 exercises, registry match True,
  item 150 intact.
- Visual proofread round 1: 0 issues — see `proofread-round1.md`.

## Final files (SHA-256, lowercase)

- Print `Die-Lucerna-VOL8-de-zh-cn.pdf`: 8,498,279 B,
  `03bdc67f6c72fb876346bbbce4d7d910418fe7af593a3f607ba24bf8a334d995`
- Web `Die-Lucerna-VOL8-de-zh-cn.web.pdf` (slim): 634,205 B,
  `8a04218016a139d54d4ff59b872ae73ef6a9565c20aae7690806c9a249c69091`
- `2026-w51-de-zh-cn.text.md`: 48,123 B,
  `c09c788934c705db2908a5cf16a5bedfab2541482ea0cf40c75b1581dddff758`
- `ABSTRACT.txt`: 306 B,
  `26313bdc6371691d13032451834d3186ebb058e933876d063c46a88b39e38d84`

## TO-FILL (6, carried verbatim from the core)

Handball final + semi results, MD14 results, Darts-WM R1 results,
Bundesrat Pflege decision result, Sachsen-Anhalt vote result, real
reader letters. Nothing invented; no temperatures added.

## Notes

- Core has NO `.text.md` at core stage (fan-out generates it) — not a
  defect. No abstract section in `.text.md` (matches de-en and
  en-zh-cn); the abstract lives in `ABSTRACT.txt` + frontmatter at
  insert time.
- NO commit, NO push. Week 2026-w51 only; nothing under
  `production/2026-w50/`, `issues/`, `covers/`, `hidden_files/w50/`
  was touched. Core-de untouched (read-only; registry generated from a
  scratch copy).
- Render products (svg/cards/PDFs) are kept in this production dir as
  working state, same as the sibling W51 fan-outs; they are not
  committed (insert strips render products per the 2026-12-04 rule).
- The unslimmed (Flate) web PDF is kept only in scratch as backup
  (`scratch-fanout-de-zh-cn-dec09/web-orig-flate.pdf`).
