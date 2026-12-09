# WEEKLY-KIT — 2026-w51-ko-fr

Korean target, French reader explanations. Lucerna Weekly VOL.8,
week 14–20 December 2026. Fan-out of FINAL core `core-ko` (round-3 FINAL,
0 issues; see the core's `WEEKLY-KIT.md` for the core's own build record).

- Source core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-ko/`
  - Print 55,071,970 B,
    SHA-256 `2ad68b31ffb3bfb6a144a0d2c4a3c00de798e6b8a6bcef8054d4879ae33b8108`
  - Web 2,587,465 B,
    SHA-256 `d9a8c8c41c9b936cccdf3d4fe3d02044f3ff240b31c6ddf6296c2bdcdf350e12`
  - Text `2026-w51-ko-zh-cn.text.md` 39,859 B,
    SHA-256 `25270e7aaa0ee6e0747683708e95055cb245985fb2b5427f06470f95fb4f32bc`
  - ABSTRACT.txt 348 B,
    SHA-256 `d49197cf824d75839722d3456cd048278e5e1ab13c7897375dd176658159b633`
  - 150 exercises (A2 50 / B1 73 / B2 27); P8 model text 151 chars.
    P8 answer min font 9.975pt (floor 9.75pt).
- This edition: 8 pages, 150 exercises, same numbering and keys.
  P8 translation keys Q137–139 are French model translations
  (translation-exempt); Q140 key stays Korean; Q150 prints as `150. ✓ …`
  by design (open question, model text in part H).
- Scratch/logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-ko-fr-dec08/`
- Reference edition (same native fr):
  `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-de-fr/`
  (KIT read; build in a scratch copy, never run in the edition dir).

## Translation conventions (explanation layer only)

Frozen byte-identical: Korean articles, exercise stems/options/matching
words, keys (except Q137–139), P8 band subtitle, section heads, P7 lesson
paragraphs, clinic wrong/right sentences (only the 3rd-element note
translated), P7 quotes (only the Chinese translation translated), reader
letter Korean text (only disclosures translated), captions, chart/table
rows, `— 제N면 —` separators.

Translated: bridges/glosses (Korean term kept, explanation in French),
vocab `words` lists (term kept, gloss in French), P7 `tb` explanations
after `=`, clinic notes (3rd element), P7 phrases' French translations,
masthead/tagline, type labels, exercise instructions, P8 key notes
(4th arg), Q137–139 keys, Q140 stem, Q150 open-question marker,
reader-letter disclosures, box subtitles. French forms follow the W50
ko-fr edition where they exist.

- Masthead: `Lucerna　HEBDOMADAIRE CORÉEN VOL.8　Texte coréen
  Explications en français`; footer `Page {n} sur {total}`; gloss prefix
  `Note — `; `_D5_READER = "latin"`.
- Type labels: 完成句子→Compléter, 单选→Choix multiple, 词汇配对→Apparier,
  句型转换→Transformer, 造句→Faire des phrases, 判断→Vrai ou faux,
  完形单选→Texte à trous, 翻译→Traduire, 写作→Écrire.
- Gloss format: `term = french · term = french` (no trailing 。).
- Notes: "对照第N版" → "Voir page N".
- `textmd.py` title: `VOL.8 · Korean text · French explanations` (bare title — `textmd.py` prepends `# ` itself; passing `# …` doubled it, FIX2).
  Answers appendix label template: `"Page {}"`.

Applied via `scratch-fanout-ko-fr-dec08/map.json` (277 rules, 475
replacements, counted against the pristine core sources with
`gen_map.py`; `apply_map.py` verifies all counts first, then writes —
any mismatch aborts with nothing written). Post-apply verification via
`gen_map_from_core.py` (counts against core-ko): every old string absent
from the edition, every new string present with the correct count; the
only 10 "mismatches" are same-new-string collisions, all explained
(`完成句子`+`填空` → `Compléter`; `语序：…`+`主语+…的语序` → same French
note). CJK-lookalike catches (verified by count, never by eye): P2 match
note Hangul `공제` (U+공, not Chinese `公`); P8 answers header Hangul `답`
(U+B2F5, not Chinese `答` U+7B54); missed rule `两部电影12月16日上映`
found by post-apply CJK scan and added. After the fixes, rendered-content
CJK in the 5 content files = only the 8 deliberate kept items (match-note
headwords `《第二个信号》`, `两部电影`, `冬至`, `FC首尔`, `李东炅`, `金泰君`,
`升降级附加赛次回合` and clinic note `「中」`).

## Build steps

Venv python (cairosvg lives only there):
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`

1. Scratch build copy at `scratch-fanout-ko-fr-dec08/build/` (content*.py,
   bslib4.py, svglib.py, run.py, render.py, textmd.py, check_core.py,
   check_gloss.py, dump_reg.py, assets/). Run `run.py` / gates ONLY in the
   scratch copy, NEVER in the edition dir (an in-place run rewrites the
   shipped SVGs). `dump_reg.py` copied from W50 ko-fr (dirname-based out
   path, safe); `append_answers.py` copied from
   `hidden_files/w50/ko-logs-preserved-2026-12-07/scratch-ko-fix6-dec06/`.
2. `run.py` (detached `nohup`, ~4.5 min; exceeds the ~180 s exec cap):
   require 0 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE, TOTAL 150.
   Final (run 4): TOTAL 150, 0 overflows, P8-keys flow ends 2529/2540.
   Levels A2 50 / B1 73 / B2 27; pages 10/18/18/18/18/18/12/38; types
   Compléter 48, Choix multiple 52, Apparier 16, Transformer 4,
   Faire des phrases 8, Vrai ou faux 4, Texte à trous 13, Traduire 4,
   Écrire 1; model chars 151. Matches core exactly.
3. Registry dump in the build copy → `scratch-…/registry.json`; compare vs
   the core registry (dumped from a core-source copy in scratch — core-ko
   itself never touched): pages identical, levels identical,
   **keydiff = [137, 138, 139, 150]**; Q137–139 are the expected French
   model translations (translation-exempt); Q140 key identical Korean;
   Q150 differs only because it is the open-question marker
   (`(开放题，范文如下)` → `(exercice ouvert — texte modèle ci-dessous)`),
   printed as `150. ✓ …` in both. Notes differ 150/150 (all translated,
   expected).
4. Render under the shared lock
   (`/home/hatch/workspace/weekly-git/tools/render.lock.d/`): claim ONLY
   atomically (noclobber) with an EXIT trap releasing only if this agent
   created it; 3-line owner.txt (`agent:`/`pid:`/`start:`); never touch
   another holder's lock; stale-lock removal only if owner.txt is > 30 min
   old (max of stated start and file mtime) AND the owner PID is verified
   dead; foreground 5-second tight poll allowed when 2-minute polling
   repeatedly misses. Check free memory ≥ 500 MB first. `render.py` per
   page, then `webpdf.py svg/ Lucerna-VOL8.web.pdf` (first arg is the SVG
   directory, not the print PDF). Driver: `scratch-…/render_driver.sh`.
   Render history this build: first render 2026-12-08 20:39–20:51 UTC
   (claimed attempt 486 at 20:39:05Z after polling through ko-en,
   zh-cn-es, zh-cn-ru, zh-cn-fr, ko-de; memory 1391 MB at claim);
   post-F3 re-render needed three driver runs — run 2 (21:06:57Z) killed
   by SIGTERM ~22:03Z at attempt 652, run 3 (22:05:26Z) killed by SIGTERM
   ~23:05Z at attempt 696, run 4 (23:05:49Z) claimed the lock at attempt
   75, 23:12:09Z (memory 991 MB at start) and completed 23:16:31Z
   (render.py exit 0, webpdf.py exit 0, copy exit 0, lock released by
   trap). The SIGTERM kills were runtime restarts; the driver re-queues,
   never touches another holder's lock.
5. Gates (logs in scratch dir): `freeze.py baseline` (core re-render),
   `freeze.py diff` core-svg vs edition-svg, `p8.py extract` +
   `p8.py compare --total 150`, `occlusion_audit.py`,
   `boxtitle_check.py` / `spill_sweep.py`, `pdftotext` print vs web,
   Latin word-break scan (`scan_latin_break.py`, W50 ko-fr fix6), D2
   re-test (cropped images), weekday re-verification (`date -d`,
   Asia/Seoul), all-8-cards visual read.
6. Export `.text.md` via `textmd.py` in the build dir (slug
   `2026-w51-ko-fr`, title `VOL.8 · Korean text · French explanations`),
   then `append_answers.py` with label template `"Page {}"` (validated).
   Exported from source, never extracted back from the PDF.
7. Copy final `svg/`, `cards/`, print PDF, web PDF into the edition dir.
   The edition dir ships: sources, `svg/`, `cards/`, print + web PDFs,
   `.text.md`, `registry.json`, `dump_reg.py`, `check_core.py`,
   `check_gloss.py`, `assets/`, `__pycache__`, `WEEKLY-KIT.md`,
   `ABSTRACT.txt`, `FIX-LOG.md`, `proofread-round1-self.md`
   (W50 ko-fr precedent ships the check scripts, registry and assets).

NEVER edit `.py` build sources with `muse.write`/`muse.edit` (they strip
bracketed text and flatten indentation); use exec Python replacements
only. NEVER pass a glob to `pdftotext`.

## Fixes made in this edition

1. **F1 — P8-D "Ordre: " label dropped** (run 1: 3× FLOW OVERFLOW
   [P8-keys], keys end y=2569 > bottom 2540). Dropped the `Ordre: ` label
   from the three P8-D word-order notes (Q133/Q134 `Sujet + temps + lieu +
   verbe`, Q135 `Sujet + temps + objet + verbe`; facts kept; W50 ko-fr
   precedent: tighten P8 key notes to 1 line). Run 2: still 2 overflows
   (Q149/Q150 clamped), keys end still 2569.
2. **F2 — Q111 + Q115 notes shortened** (root cause: P8 keys are drawn in
   SERIF (`Flow.para` default `kind="serif"`), not sans — the first width
   measurements used sans and undercounted wraps. `sim_keys.py` replicates
   the Flow packing exactly with serif and reproduced run 2 exactly.
   Flow.para pitch per para = size + nlines×size×lh + gap
   (13.3 + 15.43/line + 0.5).) Q111 note `Comme la grippe se propage,
   beaucoup de gens portent un masque` → `Comme la grippe se propage, on
   porte un masque` (386.7pt in serif); Q115 note `La liste de
   présélection des Oscars annoncée le 15 décembre, heure locale` →
   `Présélection des Oscars le 15 décembre, heure locale` (374.8pt); all
   facts kept. Simulator with F2: 0 overflows, col 3 ends 2529.5. Run 3:
   TOTAL 150, 0 overflows, P8-keys ended y=2529 (bottom 2540).
3. **F3 — 4 French box titles shortened** (occlusion audit: 2 TEXTX flags;
   boxtitle check: 4 DEFECT — French subtitles pushed the combined
   'Korean headword + U+3000 + French subtitle' string, drawn sans-bold
   23pt, past the box edge into adjacent Korean text). P1 'Les chiffres
   de la semaine' → 'Les chiffres' (saves 155.2pt; new slack ≈ +66px);
   P2 'Le calendrier de fin d'année' → 'Calendrier de fin d'année'
   (saves 27.7pt; new slack ≈ +12px); P2 'Se protéger de la grippe' →
   'Contre la grippe' (saves 81.6pt; new slack ≈ +62px); P6 "L'économie
   de la semaine" → "L'économie" (saves 155.2pt; new slack ≈ +70px).
   Measured with `svglib.text_w` sans/bold/23 on the full combined title;
   the boxtitle check measures true ink, ~18px narrower than advance
   width, so text_w deltas are conservative. Run 4: TOTAL 150, 0
   overflows, P8-keys ends 2529. Boxtitle re-run on the new SVGs:
   0 DEFECT, 0 OBSERVE (109 titles, 1065 body lines). Occlusion re-run:
   0 flags. Freeze diff re-run: added CJK 0 on every page. p8 re-run:
   150/150, CLEAN, keydiff=[137,138,139].
4. **Transcription catches** (CJK lookalikes, fixed by count not by eye):
   P2 match note Hangul `공제` (U+공, not Chinese `公`); P8 answers
   header Hangul `답` (U+B2F5, not Chinese `答` U+7B54); missed rule
   `两部电影12月16日上映` (content34.py:88) found by post-apply CJK scan
   and added. Five substring pairs disambiguated with quote+comma
   delimiters (`冬至12月22日` ⊂ `冬至12月22日上午5点50分`;
   `无人机案二审判处23年` ⊂ `…有期徒刑`; `在电影上映之前订票` ⊂ `要在电影
   上映之前订票`; `周五去溜冰场` ⊂ `河恩周五去溜冰场`; bare `单选` ⊂
   `完形单选` — content8 uses quoted `"单选",` / `"完形单选",` forms, MECH
   loop skips the bare forms for content8). Full record in `FIX-LOG.md`.

## Gates (final build, 2026-12-08)

- `run.py` (run 4): **TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE / BOX
  TITLE TOO WIDE**; P8-keys flow ends 2529/2540. Log `run4.log`.
- `freeze.py baseline`: **8/8 SVGs byte-identical** (core re-render; Pillow
  13.0.0 / FreeType 2.14.3; shipped core SVGs unchanged).
  Log `freeze-baseline.log`.
- `freeze.py diff` (re-run post-F3): **added CJK characters = 0 on every
  page** (TOTAL 0); added Latin strings 442 (the whole French explanation
  layer, expected). Removed-with-Hangul strings are all mixed
  explanation-layer strings whose Korean headwords survive in the added
  French versions; added-with-Hangul strings are re-split fragments of
  the same mixed strings. Net CJK multiset addition is 0.
  Logs `freeze-diff2.log`, `freeze-diff2.json`.
- `p8.py extract` + `compare` (re-run post-F3): noted set **150 of 150**;
  status **CLEAN** (missing=[], extra_count=0, uncertain=[]),
  **keydiff=[137, 138, 139]** (the expected French model translations).
  Logs `p8-extract2.log`, `p8-compare2.log`.
- `occlusion_audit.py` (re-run post-F3 on build/svg): **0 flags**
  (first run: 2 TEXTX flags — fixed by F3). Logs `occlusion.log`,
  `occlusion2.log`.
- `boxtitle_check.py` (re-run post-F3 on the edition svg/): **0 DEFECT,
  0 OBSERVE** (109 titles, 1065 body lines; first run: 4 DEFECT — fixed
  by F3). Logs `boxtitle.log`, `boxtitle3.log`. Note: a boxtitle re-run
  that still shows old defects may be reading STALE edition SVGs (the
  edition svg/ is only refreshed by the render driver's copy step) —
  copy build/svg/ into the edition svg/ before re-running SVG-reading
  gates, or run the gate on build/svg.
- `spill_sweep.py`: **0 SPILL, 410 OBSERVE** (all [observe] proximity
  notes, none a real overlap). Log `spill.log`.
- `check_core.py`: gloss fails **0**; P7 phrases **8/8 verbatim** (the 8
  phrases listed in the core KIT); orphan issues **0**; dates listed match
  the issue week (2026-12-14 Mon – 2026-12-20 Sun). Log `check_core.log`.
- `check_gloss.py`: **15 misses**, every one a subset of the core's 16
  misses (core run on core-ko the same day: 16 misses; the extra core
  miss is P4 `배출하다`, a dictionary-form artifact). All 15 adjudicated
  as pre-existing false positives: instruction lines
  (`빈칸에 알맞은 말을 넣으세요` ×5, `문장을 과거형으로 바꾸세요`,
  `말을 바른 순서로 놓아 문장을 만드세요`, `문장이 맞으면 맞다`), compound
  headwords whose components both occur on the page (`방청 신청` P5,
  `선제 중단`/`피해 규모`/`전년 동월` P6), pattern headwords (`-기 전에`/
  `-은 후에`/`-는 바람에` P7 — the patterns occur in the P7 lesson text;
  the checker misses on run-splits). Log `check_gloss.log`.
- Latin word-break scan (`scan_latin_break.py`, W50 ko-fr fix6): **A) 0
  kinsoku pull-down breaks; B) 2 candidates, both adjudicated false
  positives** — (1) p8 y=1370.5 'minutes'+'participants': Q40's complete
  word 'minutes' followed by a NEW key Q41, not a continuation (same
  class as W50's 'soir'+'b' exception); (2) p8 y=1739.8 'sociétés'+
  'cotées': clean word-boundary wrap ("La loi contre la baisse
  artificielle des cours vise les sociétés / cotées au PBR inférieur à
  0,8"), both whole words, not a mid-word break. No real mid-word Latin
  break. Log `latin-break.log`.
- D2 re-test (cropped images, `crop_d2.py` v2, crops in `scratch/d2/`):
  all four boundary sites clean (natural spacing, no gap/overlap at run
  junctions): P3 y=607.52 `서울광장, DDP, 보신각,`; P5 y=876.38
  `'Afterglow', 김지웅의`; P5 y=1318.33 `DAY6 스페셜` (`. DAY6 ` +
  `스페셜` runs); P8 y=1518.30 Q81 `DAY6 콘서트는`. D2 confirmed fixed on
  the new render. (The "DAY6 스페셜" site renders on P5, not P6 — the
  concert article is on the P5 youth page; P6 is the battery deep-read.)
- P8 last-line baseline (measured with PyMuPDF on the print PDF,
  `measure_p8.py`): page 8 rect 1462.5 × 2025.0 pt; SVG scale 1.333333;
  774 spans. Last CONTENT baseline: **y_pdf=1900.3 → y_svg=2533.7**, text
  '— Comme la grippe se propage, on porte un masque' (Q111 note 2nd line,
  F2-shortened); flow cursor said 2529; true baseline 2533.7 ≤ bottom
  2540 (6.3 units clearance). Absolute last baseline on the page is the
  footer (y_svg=2624.0, 'Page 8 sur 8'). **Min font in keys region:
  9.975pt ≥ 9.75pt floor** (matches core 9.975pt); P8 all distinct sizes
  min 9.975pt.
- Web PDF text layer: `pdftotext` print vs web **byte-identical, 53,789
  bytes > 0** (`print.txt`/`web.txt` in scratch).
- Weekday re-verification (`date -d`, Asia/Seoul): 2026-12-14 Monday,
  12-15 Tuesday, 12-16 Wednesday, 12-18 Friday, 12-19 Saturday, 12-20
  Sunday, 12-22 Tuesday, 12-24 Thursday, 12-25 Friday — all match the
  edition (ice rink Fri Dec 18, two films Wed Dec 16, Dongji Tue Dec 22,
  SBS Gayo Daejeon Thu–Fri Dec 24–25, issue week Mon Dec 14 – Sun Dec 20).
  Cross-checked inside the text: Dec 7 Monday, Dec 6 Sunday, Dec 11
  Friday, Dec 3 Thursday, Dec 8 Tuesday, Dec 2 Wednesday, Nov 29 Sunday,
  Nov 28 Saturday, Dec 9 Wednesday, Dec 12 Saturday — all consistent.
- Visual sweep: all 8 rendered cards read in full (see
  `proofread-round1-self.md`) — P1–P8 clean; shortened F3 box titles fit;
  P7 attributions tight against the quotes inside the column; P8 keys
  fill 3 columns ending at 150, no clipping, no footer overlap.
  Self-proofread conclusion: CLEAN, no defects. (One inherited core
  observation recorded there, not fixed: P8 Q130 option A "AAA를 봐요" is
  a placeholder in the core source, `content8.py:54` — core layer,
  byte-identical, not the fan-out's to change.)

## Final files (edition, 2026-12-08 ~23:16 UTC)

- Print PDF `Lucerna-VOL8.pdf`: 54,064,103 bytes,
  SHA-256 `ec105b3ef80f41b0ca939f8202dbbdd084c75385dfebb152e00f7f136dc198ad`
  (~54 MB like the core's 55 MB: JPEG-passthrough slimming never ran on
  this build path; print PDFs are never committed).
- Web PDF `Lucerna-VOL8.web.pdf`: 2,286,145 bytes,
  SHA-256 `97abf32538c2147ef28d214681f8bacba20c3aee463370e3cadd154c1ee9a4af`.
- Text `2026-w51-ko-fr.text.md`: 42,990 bytes, 1148 lines, 555 items,
  SHA-256 `399dfd86428e5ea8ea773abf1e3a5225010ce966d96ec8ece48b95af0a21ca5d`.
  Only CJK character in the file is the deliberate `「中」` (clinic note,
  line 919).
- ABSTRACT.txt: 419 bytes, single line, no ASCII double quotes,
  SHA-256 `0731ea01f6a78c30794217f58e828f74b7fe379b953841373b1dded9040ee63f`.
- SVG first-8-hex: P1 `8b14e227`, P2 `1f04a615`, P3 `645765d1`,
  P4 `e181ecfe`, P5 `70eceb96`, P6 `5d912657`, P7 `9598b57b`,
  P8 `36f48cc6`.
- Card sizes (1950×2700 PNG): p1 1,495,034; p2 1,134,624; p3 1,223,160;
  p4 1,009,003; p5 1,079,391; p6 992,760; p7 1,220,437; p8 1,388,624.

## TO-FILL (to fill at print time)

1. **Relegation playoff result (Dec 9 / Dec 12)** — P4 box carries the
   core's honest Korean placeholder line
   「승강 플레이오프 결과는 인쇄 시점에 채워요」 (no literal TO-FILL marker
   in print). Fill the result + winner at print time; the P4 box and the
   fixtures diagram stay valid either way.
2. **VOL.9 carry-overs** (not TO-FILL for this issue): SBS Gayo Daejeon
   results, Christmas, Dongji Dec 22, genuine reader letters / best P8
   writing.

## Notes

- **Not done here (per brief): no git (no commit/push/index.json/
  weekly-direct), no Discord, no publishing, no touching other editions/
  cores/W50/W49/W47. Completion ≠ final draft — an independent proofread
  round follows. NOT self-certified FINAL.**
- W50 promises honoured (SOP §10, from `hidden_files/w51/w50-promises.md`,
  Korean section): ice rink opens Fri Dec 18 (P1 calendar + brief, P3
  lead, P7 quote, P8 Q117/Q149); two films open Tue Dec 16 (P1 calendar +
  quiz Q10, P3 films section, P8 Q116); SBS Gayo Daejeon Dec 24–25
  preview only (P5 section + next-week preview, P7 preview box; results
  promised for VOL.9); Christmas (P3 Christmas photo + calendar box, P7
  preview); reader letters / best P8 writing — F-MAIL rule: only letters
  the user sends directly count; none arrived, so P7 prints a fresh
  editor's example letter (from 하은, ice rink + flu mask) + disclosure
  in Korean and French; promise carried to VOL.9.
- Print PDF is ~54 MB (JPEG passthrough never ran on this build path) —
  same observation as the core's FIX-LOG; not a defect, print PDFs are
  never committed.
- `registry.json`, `dump_reg.py`, `check_core.py`, `check_gloss.py` ship
  in this edition dir (W50 ko-fr precedent).
- Core leftovers removed from this edition dir: core `.text.md`
  (`2026-w51-ko-zh-cn.text.md`), core proofread reports
  (`proofread-round1.md`, `proofread-round2.md`, `proofread-round3.md`),
  core web PDF (`Lucerna-VOL8-web.pdf` — verified by SHA to be the
  core's, `d9a8c8c4…`; the edition web PDF is `Lucerna-VOL8.web.pdf`).
