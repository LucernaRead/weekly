# WEEKLY-KIT — 2026-w51-zh-cn-it

Edition: Simplified Chinese target × Italian reader, VOL.8, week
14–20 December 2026. Slug `2026-w51-zh-cn-it`.

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-zh-cn/`
  (round-3 proofread verdict **FINAL — 0 issues**, 2026-12-07).
  Core print PDF `Lucerna-VOL8.pdf` 21,614,646 B, sha256
  `937a40407b33cde86aef6f725150940f8a963c721f0356c600bf68b5faa6fd90`;
  core web PDF `Lucerna-VOL8-web.pdf` 2,698,510 B, sha256
  `630ff065d38a42d22e7e3b74f3f19c4d19b1b381b71e68c3e3da52294558a273`;
  core `.text.md` `2026-w51-zh-cn-zh-cn.text.md` 46,462 B, sha256
  `c0b80c3e19b4aeb04d1791ec073f1b947522eedc8978834dca55102ca86ee52b`;
  core `ABSTRACT.txt` 295 B, sha256
  `87f9567f32706ba6311a7d4efaacb1d53fab42051382afb71d1b0b8e1cc9c6f1`.
  (All four re-verified 2026-12-08.)
- Reference: W50 zh-cn-it fan-out (the pair precedent for which strings
  are translated) and the W51 en-it fan-out (its KIT, build sequence and
  gate conventions). SOP: `hidden_files/w51/SOP-2026-w51.md`.
- Scratch (this build):
  `hidden_files/w51/scratch-fanout-zh-cn-it-dec08/` (translations.py,
  translations2.py, build_map.py, apply_map.py, map.json, residual_check.py,
  extract_strings.py, strings.txt, w50-diff.txt, check_core_layer.py,
  p8_notes.py, p8_notes2.py, fix1_test.py, apply_fix1.py, fix1.json,
  apply_fix2.py, build1.log, build2.log, build3.log, dump_reg.log,
  dump_reg2.log, registry.json, render_driver.sh, render.log,
  export_text_zhcn_it.py, junctions.py, junctions2.py, junctions3.py,
  junctions4.py, junctions5.py, junctions6.py, junctions.txt,
  junctions2.txt, junctions3.txt, junctions4.txt, p8_baseline.py,
  freeze-baseline/, freeze-diff.json, freeze-diff3.json, p8-extract.json,
  p8-compare.json, occlusion.json, boxtitle/, boxtitle3/, spill/,
  spill-core/, spill3/, print.txt, web.txt, qc-junction-p2header.png,
  qc-junction-p2band.png).

## Build

- Copied the core's build sources (content12/34/56/7/8.py, bslib4.py,
  svglib.py, run.py, render.py, render_pdf.py, dump_reg.py, assets/)
  unchanged, then applied a 297-entry literal translation map
  (scratch `map.json`, applied by `apply_map.py` with per-entry count
  verification — 451 occurrences; the applier aborts without writing on
  any count mismatch and checks for U+FFFD). Changed lines vs core
  (diff `^[<>]` count): content12 106, content34 120, content56 120,
  content7 68, content8 92, bslib4 6, render.py 2, dump_reg.py 2.
  `.text.md` diff vs core: every changed line is an explanation-layer
  string, a registry-note / type-name line in the Answers appendix, or a
  furniture line — no article paragraph, stem, key, caption, chart figure
  or model-text line changed. Core-layer integrity: 0 pure-CJK changed
  lines in the sources; the CJK multiset delta is exactly the masthead
  badge line (`简体中文正文　英语讲解` → Italian) plus the footer page
  number (`第{n}版／共{total}版` → `Pagina {n} di {total}`), both per
  the W50 pair precedent (W50 zh-cn-it also prints `Pagina N di 8`).
- D2 fix ported verbatim from `core-ko/svglib.py` (trailing-space runs
  advance by unkerned width) into the edition `svglib.py` after the D1
  block; diff vs core svglib shows only the 16-line D2 insertion.
- run.py (build 3, final): rc=0, zero warnings, TOTAL 150 exercises,
  MODEL 132 words. By page 10/18/18/18/18/18/12/38; A2 60 / B1 64 /
  B2 26. Types (Chinese names kept): 完成句子 69, 单选 49, 词汇配对 20,
  完形单选 11, 写作 1.
  Flow ends (build 3): P1-headline 1626/1828; P1-week 2094/2300;
  P1-quiz 2491/2560; P2-feature 1008/1540; P2-ex 2309/2560;
  P3-feature 1081/1560; P3-ex 2146/2560; P4-feature 1139/1180;
  P4-ex 2222/2560; P5-feature 881/1560; P5-ex 2113/2560;
  P6-feature 971/1180; P6-ex 2113/2560; P7-a2 1148/1560;
  P7-b1 1177/1560; P7-b2 1147/1560; P7-col3 1625.3/2560;
  P7 image 1839.1; P7 teaser 2525.1/2560; P8-ex 822.5/1300;
  P8-keys 2475.7/2560.
  Build history: build 1 had 2 defects (P7-b2 head too wide, P8 keys
  overflow) — fixed by FIX-1; build 2 clean but spill sweep found 1
  SPILL (P1 press line) — fixed by FIX-2; build 3 clean. See FIX-LOG.md.
- Render (memory + lock gated): `free -m` available 1219 MB (≥500 MB
  gate) at the second claim; lock `tools/render.lock.d` claimed twice
  (first render waited on fanout-zh-cn-en, then on fanout-zh-cn-ko;
  second render waited on fanout-zh-cn-ko, claimed, rendered, released
  cleanly — LOCK-RELEASED 2026-12-08T19:47:23Z). Guarded release only;
  no other holder's lock touched.
- Print PDF: `Lucerna-VOL8.pdf` — 21,603,017 B, sha256
  `7ecc3c0b429913f98caaf5c1894f37508645fe3a03c9dcd18e426da2bf8436b0`
  (render 2026-12-08 19:46 UTC).
- Web PDF: `Lucerna-VOL8-web.pdf` — 2,687,334 B, sha256
  `971cbe6fe87c12d4e61a711a21203559b607ea8a39215d5680a8cec915255ca0`
  (via `tools/webpdf.py svg Lucerna-VOL8-web.pdf`; 8 pages, 45,900 text
  bytes; 876 distinct chars).
- Text export: `2026-w51-zh-cn-it.text.md`, 47,766 B, sha256
  `aa99d5603cc3b7245b40c919803a54615271958f2f2b8ec723bc86505849ce8e`
  (SVG `<text>`-element dump in document order, never from the PDF;
  3804 lines).
- ABSTRACT.txt (Italian, single line): 300 B, sha256
  `2d08124eb117eb57e863111d8ee60068b977c4c554f0d0645b1154a7a52f9fd1`.

## Measurements

- P8 answers min font size: 13.3 px (= 9.98 pt), measured from the
  rendered P8 SVG (distinct sizes on P8: 13.3–46.0).
- P8 true last keys baseline: y=2523.69 (Q37's line, 13.3 pt) — measured
  from the SVG text elements in the keys region (y 1384–2560), NOT the
  flow cursor (2475.7). Footer hline y=2596; clean gap 72.3 px.
- D2 junction re-test: 160 CJK↔Latin space-junctions measured on the
  rendered PNG cards (background-adaptive ink detection): min gap 3 px,
  median 25 px, 0 eaten spaces; P8 13.3 pt key lines 4–5 px. D3 NOT
  ported (no collapsed junction remains). See FIX-LOG.md.
- Reproduction commands (from repo root):
  `/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py`
  (in the edition dir) → `dump_reg.py` → `render.py` (cards + print PDF,
  lock-gated) → `/home/hatch/workspace/weekly-git/tools/venv/bin/python
  /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL8-web.pdf`
  → gates below.

## Gates (final render, 2026-12-08 19:46–19:47 UTC)

- run.py: zero warnings.
- freeze.py baseline (core self-reproduction): 8/8 byte-identical
  (verified by sha256 of the reproduced SVGs vs the shipped core SVGs).
- freeze.py diff --strict-cjk: TOTAL added CJK characters: 0 on all
  pages (CJK drops are the badge line on P1 and the footer page number
  on all pages, both per the W50 precedent; the remaining per-line
  differences are reflow splits of identical Chinese text).
- p8.py extract: 150/150 noted; compare vs core: CLEAN, missing=[],
  extra_count=0, keydiff=[].
- occlusion_audit.py: 0 flags (selftest OK).
- boxtitle_check.py: 56 titles, 582 body lines, 0 DEFECT, 0 OBSERVE.
- spill_sweep.py: 36 boxes, 97 candidates, 0 SPILL, 97 OBSERVE (same
  OBSERVE count as core).
- pdftotext print vs web: byte-identical (97,732 B each).
- Three-way key check: (a) registry keys vs core 150/150 identical
  (notes differ on 146 — 4 are language-neutral: `474 − 347 = 127.`,
  `46.`, `Harbin.` ×2); (b) registry vs P8-SVG printed keys 149/150,
  the one exception being Q150 (registry label `(开放题，范文如下)`,
  printed as `✓` — the standard open-question exception, same as core);
  (c) key-in-article 147/150 by substring search, the 3 misses explained
  (Q39 `21` — article states the session in characters; Q112 `中式DNA觉醒`
  — split across wrapped lines in the dump; Q150 label — see (b)).
  Keys are byte-identical to the FINAL core in all three checks.

## Translation decisions

Translated into Italian (W50 pair precedent): masthead badge line
(`简体中文正文　英语讲解` → `TESTO CINESE　SPIEGAZIONI IN ITALIANO`),
kicker, learners' line, gloss/bridge strings (`Note｜` → `Note｜`,
gloss prefix `Nota — `, bridge prefix `Nota: `), exercise type names +
registry notes, `instr` values (`Fill in the blank` → `Completa la
frase`, `Fill in` → `Completa`, `Match the words` → `Abbina le parole`,
`Writing` → `Scrittura`), band subtitles, section heads, box titles,
quiz instructions, P2 etvous (`E tu?`), `E tu?` boxes, P7 glosses /
bridges / drills / clinic notes / quotes (`(Pagina N)` refs),
Readers' Corner promise + disclosure paras (VOL.7→VOL.8 / VOL.8→VOL.9
rollover), P8 ANSWERS header / page separators (`— Pagina {pg} —`) /
`Opzioni:`, footer left (`Lucerna　简体中文周报 VOL.8　LUCERNA —
SETTIMANALE IN CINESE SEMPLIFICATO`), footer right (`Pagina {n} di 8`),
P1 word-of-the-week headword, P1 press line, P6 chart title + caption,
P8 writing-section intro (`Scrittura — non c'è un'unica risposta
giusta. Un modello di 132 caratteri segue.`), Q150 open-question label
(`Compito aperto — modello sezione F (132 caratteri).`).

Kept Chinese (byte-identical to core): article paragraphs, exercise
stems, keys, captions + credits, chart figures, model text, exercise
type names (单选/完成句子/词汇配对/写作/完形单选）, TO-FILL labels and
their Chinese text, photo credits, acronyms inside Chinese stems
(CBA/PMGC/PGC/WCBA/AI/DNA), Italian number style applied in translated
strings only (comma decimals, dot thousands: 1,25 milioni; 190.500;
12.999 ¥), dates `16 dic., mercoledì`.

## TO-FILL (3 — carried over verbatim from core, none filled)

1. **P3:** Star Awards Dec 20 evening results (winners, red carpet).
2. **P4:** PMGC/PGC champions + Chinese teams' final standings (finals
   end Dec 13).
3. **P5:** Post-考研初试 reactions (out-of-exam first reactions, Dec 20).
- All three say 截稿前补填，不得预写 + Italian `TO-FILL: … Non
  inventare.` P1 press line records the Dec 7 press time in Italian.
- Harbin Ice and Snow World exact opening date is still TBC as of Dec 7
  (official line 预计12月中旬）; the issue states only the official line.
- Reader letters: NO real letter had arrived by Dec 7 (F-MAIL rule: only
  letters the user sends directly count — never invent one). P7 prints
  the editor's example letter (小林） + disclosure, promise carried to
  VOL.9.

## W50 promises check (from `hidden_files/w51/w50-promises.md` §11)

1. **考研初试考完了** — exam Dec 19–20, inside W51 week → covered in P5
   (exam weekend) + P6 (numbers). ✓
2. **冰雪大世界开园了吗？** — P2 lead (opening imminent, date TBC) + P8
   Q148. ✓
3. **冬至快到了** — teaser only (Dec 22 is VOL.9); P7 teaser carries it.
   ✓
4. **你们的来信和第8版最佳作文** — P7 Readers' Corner: no real letter
   yet; example letter + disclosure; promise carried to VOL.9. ✓

## Standing rules honoured

- Simplified Chinese throughout; never converted to/from Traditional.
- F-MAIL: no real letter arrived; the editor's example letter +
  disclosure are printed, in Italian framing; no reader letter invented.
- No commit, no push, no publishing (coordinator handles insertion).
- No git operations; other editions untouched.
- Render lock: guarded claim/release only; never touched another
  holder's lock; waited on zh-cn-en and zh-cn-ko holders in turn.

## Proofread record

- Self-proofread round 1: `proofread-round1-self.md` in this directory.
  Full read-through (all 8 cards viewed + full `.text.md` read + every
  key checked against the core registry and the P8 SVG). 0 findings.
  This is a SELF check, NOT independent proofread — it does not certify
  FINAL.
- Independent proofread: pending (this edition is ready for it).
