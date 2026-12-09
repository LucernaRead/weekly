# WEEKLY KIT — 2026-w51-ko-en (fan-out from core-ko, VOL.8), issue week 2026-12-14 – 2026-12-20

**Status:** built, rendered, all gates green; self-proofread round 1 CLEAN
after fixes F1–F6 (see `proofread-round1-self.md`); **not final** — an
independent proofreading round follows. No commit, no push, no publish
(per brief; parent handles those).

Fan-out of core-ko (round-3 FINAL, 2026-12-07). Only the explanation layer
was translated to English; all Korean target content (articles, headlines,
stems, keys, facts, captions, model text) is byte-identical to the core
except the three sanctioned translation keys Q137–139 and the Q140 stem
direction change. Full change record: `FIX-LOG.md` (F1–F6).

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green `#37402f`,
  olive `#46581f`, goose-yellow `#f6e08e`; Noto Serif CJK KR (Korean), Newsreader
  (Latin); no gold / red-brown / near-black.
- Masthead: `Lucerna` (UnifrakturMaguntia). Foot line:
  `Lucerna　KOREAN WEEKLY VOL.8　Korean text　English explanations`;
  page line: `Page {n} of {total}`.
- 8-page ladder (§4): P1 표지 / P2 생활 / P3 문화 / P4 스포츠 / P5 청년 /
  P6 깊이 읽기 / P7 말 공부 / P8 시험과 답. Same as core.
- 150 exercises, unified continuous numbering, P8 answers generated from the
  registry (§5). P8 writing key prints as `150. ✓ …` by design.
- Images: Public Domain / CC0 only (§6), same files as core (see
  core `assets/CREDITS.md`).
- Print PDF: CairoSVG full render, slimmed (jpeg_passthrough A4×150 q80 +
  font_dedup). Web PDF: `tools/webpdf.py`, slimmed (flate_to_jpeg q80, no
  font_dedup), text layer present and byte-identical to print.

## Contents (same as core-ko; English is the explanation layer only)

- **P1 표지 (A2, 10 ex.)** — Lead LG cyberattack (confirmed Sun Dec 6 dawn;
  all production pre-emptively halted; 7 of 15 resumed by Mon Dec 7 afternoon;
  8 more preparing sequential resumption; LG CNS cloud intrusion suspicion;
  customers Tesla/GM). Numbers box (15 / 7 / 48.2 / 3.7 / 16) titled
  `숫자로 보는 이번 주　Figures`. Week calendar Dec 14–20; contents; word of
  the week 「재가동」 (= restart); battery photo; brief box; lightning quiz
  (7–10). Exercises: 6 completion + 4 quiz.
- **P2 생활 (A2, 18 ex.)** — Flu surge (week 48: ILI 48.2/1,000, 6 rises,
  ~3.7× threshold 12.9; hospitalizations 1,356; ages 7–12 highest 110.4;
  65+ are 65%+ of hospitalizations; A(H1N1)pdm09; free vaccination until
  Apr 30, 2027) + year-end tax preview (ends Fri Dec 18). Date strip
  (Dec 18/19/20/22) with one-line English labels. A 5 MC + B 5 completion +
  C 4 completion + D match 4.
- **P3 문화 (A2→B1, 18 ex.)** — Seoul Winter Festival + rink opens Fri Dec 18
  + '두번째 시그널' eps 4–5 Dec 14/15 + two films Wed Dec 16 + Jeon Do-yeon
  Oscar race + Dongji preview (Tue Dec 22 05:50). A 5 MC + B 5 completion +
  C 4 completion + D match 4.
- **P4 스포츠 (B1, 18 ex.)** — FC Seoul first title in 10 years (74 pts,
  22W 8D 8L; 7 in Best 11; MVP Lee Dong-gyeong 13G 13A) + relegation playoff
  (TO-FILL: result at press time; leg 1 Wed Dec 9, leg 2 Sat Dec 12) +
  coronation Nov 28 (27,477) + KBO stove league (Kim Tae-gun KIA 3 yrs
  ₩2.5bn). A 5 MC + B 5 completion + C 4 transformation + D match 4.
- **P5 청년 (B1, 18 ex.)** — Jungkook 'Love Is Blind' (Dec 3) + new songs
  Dec 14 ('Afterglow', 'NOISE IN BLUE') + year-end concerts Dec 18–20
  (DAY6 'The Present' KSPO Dome) + SBS Gayo Daejeon Dec 24–25 (preview
  only; results VOL.9) + Hanyang exam AI cheating + 2027 fortune searches.
  A 5 MC + B 5 completion + C 4 completion + D sentence building 4.
- **P6 깊이 읽기 (B2, 18 ex.)** — LG deep read + stock-price-suppression law
  & ₩825tn 2027 budget + drone appeal trial 23 yrs + LG plant table.
  A 5 table-reading + B 5 MC + C 4 completion + D 4 true/false.
- **P7 말 공부 (A2→B2, 12 ex.)** — A2 '-(으)면' / B1 '-기 전에'·'-은 후에' /
  B2 '-는 바람에' + error clinic (4 items; the 「中」 spacing note now reads
  'Leave a space before 「中」.', F5) + this week's pattern + readers'
  letters (editor's example + disclosure; no real letters arrived) +
  sentences of the week (8 verbatim quotes with English translations) +
  next week (VOL.9) band.
- **P8 시험과 답 (All, 38 ex.)** — A timeline 8 + B general 8 + C reading 4 +
  D sentence building 4 + E translation 4 (Q137–139 English model answers;
  Q140 now EN→KO: 'On Saturday I go to the Dongji event with my family.')
  + F vocabulary matching 4 + G school dialogue 5 + H writing 1 (model
  text 151 chars) + answer key 1–150 (one short English note per item).

## Translation scope (what is English, what stays Korean)

- English: all glosses (`Note — ` prefix), exercise instructions and
  section heads' glosses, type names, box-title glosses, P7 quote
  translations, reader-letter disclosures, error-clinic notes, the
  'And you?' prompts, answer-key notes, foot/page lines, ABSTRACT.txt.
- Korean (byte-identical to core): articles, headlines, stems, keys
  (except Q137–139), facts, captions, P7 teaching paragraphs, example
  letter, model text, TO-FILL placeholder, section heads, box titles'
  Korean part, date-strip Korean labels.
- Shortened to fit fixed furniture (F4, measured with text_w/wrap):
  P2 date labels ('December 18: tax preview ends', 'December 19: Dongji
  at Unhyeongung'); box titles ('Figures', 'Culture calendar',
  'Youth figures', 'Economy figures'); P8 F instr ('Match word to
  definition').

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-ko-en`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-ko-en-dec08`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Render lock: `/home/hatch/workspace/weekly-git/tools/render.lock.d`
(mkdir claim + owner.txt; release owner.txt + rmdir immediately after;
never touch a live holder's lock; 5-s foreground poll).

```
# build (final build is build 4; builds 1–3 are superseded, see FIX-LOG)
./venv/bin/python run.py > <scratch>/build4.log 2>&1
./venv/bin/python dump_reg.py > <scratch>/dump-reg3.log 2>&1
./venv/bin/python textmd.py . 2026-w51-ko-en 2026-w51-ko-en.text.md \
  "Lucerna Korean Weekly VOL.8 — LG cyberattack · flu · The Second Signal"
# render (lock-gated; <scratch>/render_driver.sh, 480×5s poll)
sh <scratch>/render_driver.sh
# slim (raw renders kept in scratch as print-raw.pdf / web-raw.pdf)
./venv/bin/python /home/hatch/workspace/weekly-git/tools/jpeg_passthrough.py <scratch>/print-raw.pdf . <scratch>/print-jpeg.pdf
./venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/print-jpeg.pdf <scratch>/print-slim.pdf
./venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py <scratch>/web-raw.pdf <scratch>/web-slim.pdf
# gates (from weekly-git/tools/)
./venv/bin/python freeze.py baseline --build ../production/2026-w51/core-ko \
  --core-svg ../production/2026-w51/core-ko/svg --out <scratch>/freeze-base
./venv/bin/python freeze.py diff --core-svg ../production/2026-w51/core-ko/svg \
  --edition-svg ../production/2026-w51/2026-w51-ko-en/svg/ --json <scratch>/freeze-diff.json
./venv/bin/python p8.py extract --p8 ../production/2026-w51/2026-w51-ko-en/svg/p8-siheom.svg --total 150
./venv/bin/python p8.py compare --core-p8 ../production/2026-w51/core-ko/svg/p8-siheom.svg \
  --edition-p8 ../production/2026-w51/2026-w51-ko-en/svg/p8-siheom.svg --total 150
./venv/bin/python occlusion_audit.py ../production/2026-w51/2026-w51-ko-en/svg/ --core ../production/2026-w51/core-ko/svg
./venv/bin/python boxtitle_check.py ../production/2026-w51/2026-w51-ko-en --json-dir <scratch>
./venv/bin/python spill_sweep.py ../production/2026-w51/2026-w51-ko-en --json-dir <scratch>
./venv/bin/python <scratch>/checks_ko_en.py
./venv/bin/python <scratch>/check_gloss_ko_en.py
./venv/bin/python <scratch>/three_way_check.py
```

## Measurements

### Core (for reference)
- Print PDF: 55,071,970 B,
  sha256 `2ad68b31ffb3bfb6a144a0d2c4a3c00de798e6b8a6bcef8054d4879ae33b8108`
- Web PDF: 2,587,465 B,
  sha256 `d9a8c8c41c9b936cccdf3d4fe3d02044f3ff240b31c6ddf6296c2bdcdf350e12`
- text.md: 39,859 B, 555 items,
  sha256 `25270e7aaa0ee6e0747683708e95055cb245985fb2b5427f06470f95fb4f32bc`
- ABSTRACT.txt: 348 B (Chinese),
  sha256 `d49197cf824d75839722d3456cd048278e5e1ab13c7897375dd176658159b633`

### Edition (final, build 4)
- Print PDF (slimmed): 575,602 B (< 1 MB),
  sha256 `6cd75ac02e7ef80e0694c4027e836bec429221f2a3189652d4da78db99fb0190`
  Raw render 53,642,864 B → jpeg_passthrough (A4×150 q80) 7,457,666 B →
  font_dedup 575,602 B.
- Web PDF (slimmed): 1,328,401 B (< 7 MB),
  sha256 `686d5e190b0032c58ca4cf9c759a0c1722d67bde86b465e1c38122e97e1f7837`
  Raw render 2,245,744 B → flate_to_jpeg q80 1,328,401 B (no font_dedup
  on web). Text layer byte-identical raw vs slimmed for both PDFs
  (pdftotext plain + -layout).
- pdftotext print vs web (slimmed): byte-identical, 52,901 bytes
  (raw), 108,263 bytes (-layout).
- text.md: 40,197 bytes; 1,129 lines; 555 items; pages 1–8;
  sha256 `15ebf4bc99693c008c154dc604c5d3f6df9868aec011d9c0af0cbac94e55d3f0`
- ABSTRACT.txt: 340 bytes (English, single line, no ASCII double quotes);
  sha256 `9251d8ae5d522c214cd437e17c6f02a55161b2845414de83664ce826bcc16356`
- Registry: TOTAL 150; by level A2 50 / B1 73 / B2 27;
  by page 10/18/18/18/18/18/12/38;
  by type Sentence completion 48, Multiple choice 52, Vocabulary matching 16,
  Cloze choice 13, Sentence building 8, Sentence transformation 4,
  True or false 4, Translation 4, Writing 1; model chars 151.
- Flow ends (build 4): P1 headline 1761/1828, P1 weekend 2094/2290,
  P1 quiz 2491/2540; P2 feature 1000/1540, P2 col3 1218.1, P2 ex 2342/2580;
  P3 feature 1111/1560, P3 col3 1152.95, P3 ex 2234/2580; P4 feature 927/1180,
  P4 col3 903.95, P4 ex 2053/2580; P5 feature 1144/1560, P5 col3 1170.5,
  P5 ex 2225/2580; P6 feature 978/1180, P6 col3 882.5, P6 ex 2282/2580;
  P7 a2 1056, b1 1116, b2 1145 (bottom 1560); P7 col3 1776.32,
  P7 photo 1631.8, P7 teaser 2518.32; P8 ex 561/1252, P8 photo 894.545,
  P8 keys 2531/2540. Zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- P8 last baseline: 2530.35 (SVG text max y, footer rule 2596 — 65.65px
  clear; flow cursor 2531). P8 answer min font 9.975pt (floor 9.75pt;
  = core). Whole-doc min font 9.98pt (P8); p1–p4 11.62, p5–p6 12.75,
  p7 11.62 (PyMuPDF, slimmed print PDF).
- D2 re-test: all four CJK↔Latin boundaries verified visually at 3× in
  the final cards (qc/p3-ddp.png, qc/p5-afterglow.png, qc/p5-day6.png,
  qc/p8-q81.png) AND by pdftotext (0 abutments): P3 `DDP, 보신각`
  (보신각 x 265.4), P5 `'Afterglow', 김지웅의` (김지웅의 x 227.7),
  P5 `DAY6 스페셜` (on P5, not P6 as the core FIX-LOG mislabels it),
  P8 Q81 `DAY6 콘서트는`. The D2 fix is inherited in svglib.py
  `Page.text()` and confirmed working in this edition's render.

## Proofread record

- Self-proofread round 1 (builder, 2026-12-08, `proofread-round1-self.md`):
  full read of the 1,129-line text export + all 8 cards viewed + all gates.
  Found and fixed: F4 layout defects (2 SPILL, 4 boxtitle DEFECT, 6
  occlusion flags — all from longer English strings), F5 note error
  ('after' → 'before' for 「中」), F6 render race (print/web 1-byte split).
  Conclusion CLEAN. **Not FINAL** — independent proofreading follows.
- Inherited from core (not changed, for the independent reader):
  'AAA를 봐요' (P8 C Q2 option A, core content8.py:54); '100.5명' in 3 MCQ
  distractors (sanctioned by core FIX-LOG issue 3); Q150 key frozen in
  Chinese (invisible in PDF); P7 '「中」' is the character under discussion.

## Gate results (final build)

- `run.py`: rc 0, zero warnings, TOTAL 150 (see Measurements).
- `freeze.py baseline`: **8/8** byte-identical (core self-reproduction).
  Core integrity: shipped core SVGs unchanged by the run.
- `freeze.py diff` (core vs edition): added CJK ideographs = 1 fragment
  only ('「中」', the character under discussion — legitimate); added
  Hangul strings are all re-wrap fragments of unchanged Korean text;
  added Latin strings 476, all from the translation map or re-wraps of
  unchanged text (verified: every added string is a substring of a map
  new value or of the core/edition SVG text); removed strings are all
  Chinese explanation layer + re-wrap fragments + translated instruction
  headers. Full adjudication: `<scratch>/freeze-adjudication.txt`.
- `p8.py extract`: noted set **150 of 150**. `compare`: **CLEAN**
  (missing=[], extra=0, keydiff=[137, 138, 139] — the three legitimate
  translation keys).
- `occlusion_audit.py`: **0 flags** (selftest OK); NEW vs core: 0.
  First run had 6 flags (F4); fixed and re-run green.
- `boxtitle_check.py`: **0 DEFECT**, 0 OBSERVE, 0 marginal
  (109 titles, 1050 body lines). First run had 4 DEFECT (F4).
- `spill_sweep.py`: **0 SPILL**, 413 OBSERVE (core: 0 SPILL, 406 OBSERVE).
  First run had 2 SPILL (P2 date strip, F4).
- `checks_ko_en.py` (adapted check_core): gloss fails **0**; P7 phrases
  **8/8 verbatim**; orphan issues **0**; dates verified (Dec 14 Mon,
  Dec 15 Tue, Dec 16 Wed, Dec 18 Fri, Dec 19 Sat, Dec 22 Tue, Dec 24 Thu,
  Dec 25 Fri, Dec 6 Sun, Dec 7 Mon, Dec 9 Wed, Dec 12 Sat, Dec 31 Thu).
- `check_gloss_ko_en.py`: 7 misses — all verified wrap-split false
  positives (same class as core's adjudication; each headword confirmed
  contiguous in reading order on its page).
- Three-way check (`three_way_check.py`): (a) registry keys vs core
  **147/150**, diff=[137, 138, 139]; (b) printed keys in PDF answers block
  **149/149** (excl. Q150, which prints only its note by design);
  (c) key-in-article 149 checked, 1 false positive (Q42 key '1000' vs
  article '1,000' — thousands-comma formatting, same number; key is the
  core's byte-identical key).
- Leakage scan: 0 hits for TO-FILL / TODO / FIXME / VOL.7 / W50 /
  2026-w50 / VOL.6 / W49 / 2026-w49 / 2026-w51-ko-zh-cn / 译注 in SVG text,
  print/web extracted text, and .text.md. 100.5 ×3 lines (distractors),
  110.4 ×4 lines in the text export (as core).
- Visual: all 8 cards viewed (overflow, overlap, truncation, orphan,
  wrong image, footer intrusion) — no defects. P7 attribution lines
  checked in-column, tight to quotes.
- Text export: 1 CJK-ideograph line only ('Leave a space before 「中」.');
  0 U+FFFD.

## TO-FILL (carried from core)

1. **Relegation playoff result** — legs Wed Dec 9 (Seoul E-Land home) and
   Sat Dec 12 (Gwangju World Cup Stadium). P4 box carries the honest Korean
   placeholder 「승강 플레이오프 결과는 인쇄 시점에 채워요」; no result is
   stated anywhere in this edition.
2. **VOL.9 carry-overs** — SBS Gayo Daejeon results (Dec 24–25), Christmas,
   Dongji Dec 22, genuine reader letters / best P8 writing (F-MAIL rule:
   only letters the user sends directly count; none arrived, so the
   editor's example + disclosure print again and the promise carries to
   VOL.9).

## Items needing a coordinator decision

1. **Q140 is now an EN→KO exercise** ('On Saturday I go to the Dongji event
   with my family. → ___', key Korean '토요일에는 가족과 동지 행사에 가요.').
   Parallel to es-en Q139/140 (English stems, target-language keys).
   Deliberate, but flagging it since it changes the exercise direction.
2. **Q150 key frozen in Chinese** '(开放题，范文如下）' — invisible in the
   PDF (Writing items print only the note), same as es-en precedent.
   No action needed unless the coordinator wants it re-registered.
3. **'AAA를 봐요' distractor** (P8 C Q2 option A) — inherited byte-identical
   from the FINAL core. Left as-is; the independent proofreader may want
   to rule on it.
4. **Render-lock incidents (process, not content)** — (a) the first render
   raced with the F5 rebuild (print/web 1-byte split; fixed by re-render,
   F6). Lesson: never run run.py while a render driver holds the lock.
   (b) Two stale locks had to be cleared during the re-render queue:
   ko-ja's holder pid dead after a runtime restart (no driver running);
   an empty ownerless lock dir after pt-de's driver exited. Both verified
   dead/empty before removal. (c) My driver3 claimed the lock, then I
   removed it by mistake while it was rendering; I SIGKILLed driver3
   (trap never ran) so it could not delete the next holder's (zh-cn-es)
   lock — no harm done, but `render_driver.sh`'s release() should verify
   ownership (owner.txt names my agent/pid) before removing the lock.
   Recommend that fix for the shared driver template.
5. **Core FIX-LOG mislabel** (minor): the D2 bonus fix 'DAY6 스페셜' is on
   P5, not P6 as the core FIX-LOG says. No content impact.

## Files

- `2026-w51-ko-en.text.md` (40,197 B, 555 items)
- `Lucerna-VOL8.pdf` (slimmed print, 575,602 B)
- `Lucerna-VOL8-web.pdf` (slimmed web, 1,328,401 B)
- `ABSTRACT.txt` (English, 340 B)
- `WEEKLY-KIT.md` (this file)
- `FIX-LOG.md` (F1–F6)
- `proofread-round1-self.md` (builder self-check, NOT FINAL)
- `svg/` (8 pages), `cards/` (8 PNGs), `content*.py`, `bslib4.py`,
  `svglib.py` (D2 fix present), `run.py`, `render.py`, `dump_reg.py`,
  `textmd.py`, `check_core.py`, `check_gloss.py`, `assets/`
- Scratch (not in repo): `scratch-fanout-ko-en-dec08/` — map.json (232
  entries), apply/fix scripts, build logs 1–4, freeze/p8/occlusion/
  boxtitle/spill/three-way logs, raw renders (print-raw.pdf 53,642,864 B,
  web-raw.pdf 2,245,744 B), slimmed intermediates, qc/ crops.
