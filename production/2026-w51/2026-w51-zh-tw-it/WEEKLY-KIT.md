# WEEKLY-KIT — 2026-w51-zh-tw-it

## Edition identity
- Slug: `2026-w51-zh-tw-it` — target Traditional Chinese (zh-tw) × reader native Italian (it)
- Issue week: Mon 2026-12-14 to Sun 2026-12-20. VOL.8.
- Masthead: `Lucerna 繁體中文週報 VOL.8 流星雨 雙片對決 馬拉松`
- Lead (unchanged from core): 雙子座流星雨極大期 (Geminidi peak, Dec 14).
- Topics (unchanged from core): 《沙丘：第三部》 vs 《復仇者聯盟：末日崛起》 (Dec 15/16);
  臺北馬拉松 (Dec 20, 06:30 start); 暖冬遲到、首波冷氣團未到; LINE 刪帳號倒數 (bind phone by
  Dec 31 23:59); 德國耶誕市集桃園 (Dec 18–20, Taoyuan Arts Plaza); HBL 複賽新竹 (Dec 14–27);
  台中耶誕嘉年華 (Dec 14–Jan 3); 莫內《睡蓮》來台北 (Fubon Art Museum, Dec 12–Apr 13 2027);
  演唱會季 (劉德華 20 場紅館、MIRROR 14 場、張杰 Kai Tak、陳奕迅 26 場); 福袋 (50嵐 / 萊爾富，
  頭獎台積電股票， 開獎 Feb 19 2027); 健康幣兌換； 黑面琵鷺台南過冬； 周杰倫年度回顧；
  藍莓實測； 芙莉蓮動漫展； 工展會.

## Source
- Core: `production/2026-w51/core-zh-tw/` — FINAL, build 10 (2026-12-08;
  fix build 8 = 冬至12月22日 + Hi-Life 福袋12月1日開賣; fix build 9 =
  spoonbill 四分之一 + text.md H1; fix build 10 = Hi-Life 10-share
  mechanism split + cash prize, see core `FIX-LOG.md`). This edition's
  build 7 re-applies exactly the build-6/7 core fixes; its target-language
  strings are byte-identical to core build 7 (verified by re-applying the
  228 fan-out translation keys to a fresh copy of core build 7 — see
  `FIX-LOG.md`). **Build 9** (previous build) re-applies exactly the core
  build-8 + build-9 target-string fixes (冬至12月22日, Hi-Life 12月1日開賣,
  spoonbill 四分之一 + keys B→C); its target-language strings are
  byte-identical to core build 9. **Build 10** (this build) re-applies
  exactly the core build-10 target-string fix (10-share split, para :32,
  fiche :123–128) with the Italian gloss :34 split in Italian; its
  target-language strings are byte-identical to core build 10. (The core
  build-9 text.md H1 double-hash fix is NOT applied here: the `.text.md`
  export header is the SHARED export template — a systemic observation,
  NOT a defect, per the cascade brief.) Core print PDF `Lucerna-VOL8.pdf`:
  12,315,130 bytes,
  SHA-256 `ebc735e36c97225c12de5697d9c2795d76f9f72e6e6ced42ee7d888c6fa43f6c`.
  Core web PDF `Lucerna-VOL8-web.pdf`: 2,421,652 bytes,
  SHA-256 `ffb21ae664c6ad0f96b5275ee293f37047b905e34fb3301e2b62768872af15ea`.
  Core text.md `2026-w51-zh-tw-en.text.md`: 55,414 bytes,
  SHA-256 `af99db90bff5cbdd3ca35882970f8276093234c97fcaf3ff454484f049919e00`.
- Reference model: W50 zh-tw-it (`production/2026-w50/2026-w50-zh-tw-it/`), read-only.
  Its translation pattern was followed throughout (see § Translation decisions).
- SOP: `hidden_files/w51/SOP-2026-w51.md`.

## Build
- Sources copied from the core, then translated by exact-literal replacement
  (228 keys, scripts in `hidden_files/w51/scratch-fanout-zh-tw-it-dec07/`:
  `dump_strings.py`, `translations.py`, `apply_translations.py`).
- Verification: re-applying the 228 keys to a fresh copy of the core produces
  byte-identical files (7 files); full diff review confirms only explanation-layer
  strings changed — no article text, stems, options, captions, quotes, model text,
  or keys changed. `bslib4.py` diff = exactly the 3 intended changes;
  `render.py` diff = exactly the 2 PDF-name changes; `run.py`, `checks.py`,
  `export_zhtw_textmd.py` = 0 changes. `svglib.py` = 0 changes through build 7;
  **build 8 adds the D2 trailing-space patch** (ported from
  `2026-w51-zh-tw-ko/svglib.py`, itself from core-ko — see `FIX-LOG.md`);
  `content7.py:141` = the 冬至12月22日 fix (build 8 only).
- Tools run with `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
  from `/home/hatch/workspace/weekly-git`.

## Measured totals (build 10, `run.py` — only P5-main moved vs build 9;
the longer para/gloss pushed it 2259 → 2507; all other flow ends identical)
- TOTAL 150 exercises: A2 44 / B1 74 / B2 32; by page P1 10, P2 18, P3 18, P4 18,
  P5 18, P6 18, P7 12, P8 38; by type 單選 67 / 完成句子 54 / 配對 16 /
  完形單選 12 / 寫作 1.
- MCQ key balance (registry, 79 MCQs: 單選 67 + 完形單選 12): **A 27 /
  B 25 / C 27** — balanced; identical to core build 9/10 and to this
  edition's build 9 (recounted from the live REG this build; ex. 90 = C,
  ex. 128 = C, ex. 70 = C, ex. 76 = 2月19日). This edition's KIT had no
  key-balance record before build 10; the build-9 B→C moves (spoonbill
  :190 / P8 :49) are reflected in this count.
- Flow ends: P1-lead 1640, P1-quiz 2130, P2-main 1763, P3-main 2357,
  P4-main 915, P4-ex 1919, P5-main 2507, P6-main 431, P6-ex 1966,
  P7-a2 1411, P7-b1 1517, P7-b2 1520 (bottom 1560), P7 image ends 1664.45,
  P7 col3 ends 1778.4, P7 teaser ends 2516.4, P8-ex 856, P8 writing strip ends 1280.2,
  P8-keys 2344 (bottom 2560). MODEL chars 140.
- Zero FLOW OVERFLOW / HEAD TOO WIDE (build 4).

## Gates
- `run.py`: TOTAL 150, zero warnings. PASS.
- `checks.py`: PASS (8 quotes exactly 2×, SIMP_ONLY_HITS [], chart dots exact:
  P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`).
- `freeze.py baseline`: 8/8 SVGs byte-identical on re-run. PASS.
- `freeze.py diff --strict-cjk` vs core: reported TOTAL added CJK 32 (per-page sum).
  Adjudicated — global net-added CJK set is {義 +3, 利 +9, 語 +9, 勇 +1, 士 +1}:
  利/語 +9 = the 9 badge occurrences of 「義大利語講解」 (8 footers + masthead);
  義 +3 (not +9) because 6 義 were removed when 「冷氣團的定義…」 notes became Italian
  (P2 ×2, P6 ×2, P8 ×2); 勇/士 +1 = my P4 notes repeat 勇士 3× vs core 2×,
  characters already in the core. The per-page 「大」 +1s net to −8 globally
  (same per-page accounting artefact as W50). No new CJK character introduced.
- `p8.py extract`: 150/150 noted. PASS.
- `p8.py compare` vs core p8: CLEAN, missing=[], extra_count=0, keydiff=[]. PASS.
- `occlusion_audit.py svg`: selftest OK, 0 flags. PASS.
- `boxtitle_check.py .`: 49 titles, 817 body lines, 0 DEFECT, 0 OBSERVE. PASS.
- `spill_sweep.py .`: 0 SPILL, 158 OBSERVE — all adjudicated non-spill (text lines
  belonging to adjacent boxes, ±37–58 px from box edges; same pattern as the
  core's 152 OBSERVE). PASS.
- Build 6 (visual-check fixes, see proofread-round1.md §5–6): all gates re-run
  green — run.py TOTAL 150 zero warnings, checks.py PASS, freeze diff added
  CJK 32 (same adjudicated set), p8 150/150 + CLEAN, occlusion 0 flags.
- Build 7 (correction, see `FIX-LOG.md`): all gates re-run green — run.py
  TOTAL 150 zero warnings, checks.py PASS, freeze baseline 8/8, freeze diff
  added CJK 32 (same adjudicated set as build 6, unchanged), p8 150/150 +
  CLEAN, occlusion 0 flags, boxtitle 49 titles / 818 body lines / 0 DEFECT /
  0 OBSERVE, spill 0 SPILL / 158 OBSERVE. SVG hashes vs build 6: only
  p3-culture (`762efd32…` → `c6bfb056…`) and p5-youth (`2d85b116…` →
  `99440483…`) changed; p1/p2/p4/p6/p7/p8 byte-identical. (The build-6
  hashes are the freeze-baseline copies, verified to carry the stale errors:
  p3 wrong-Monet 1×, p5 Bocchi-12月4日 2×.)
- Build 8 (D2 patch + 冬至 fix, see `FIX-LOG.md`): all gates re-run green —
  run.py TOTAL 150 zero warnings, checks.py PASS, freeze baseline 8/8,
  freeze diff added CJK 32 (same adjudicated set as build 6/7, unchanged),
  p8 150/150 + CLEAN, occlusion 0 flags, boxtitle 49 titles / 818 body
  lines / 0 DEFECT / 0 OBSERVE, spill 0 SPILL / 158 OBSERVE. Print-vs-web
  pdftotext byte-identical (111,655 bytes each); font minima unchanged
  [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75]. P8 last baseline
  MEASURED: SVG text y = 2328.24 px (`150.` key line), PDF span origin
  1746.18 pt (exact ×0.75); lowest key baseline key 116 at 1917.96 pt,
  29.04 pt above the footer rule. SVG hashes vs build 7: ALL 8 changed
  (D2 shifts every trailing-space run; p7 also carries the 冬至 fix):
  p1-front `3dc2adc8…` → `9a4e9693…`, p2-life `d40e5827…` → `4186470e…`,
  p3-culture `c6bfb056…` → `38cb2730…`, p4-sport `16ebc12e…` →
  `d729ad33…`, p5-youth `99440483…` → `b0359270…`, p6-deep `5b0c46fd…` →
  `00b633d5…`, p7-lang `487510bf…` → `83b5512d…`, p8-test `1c177741…` →
  `5afbfd87…` (full hashes in `FIX-LOG.md`). Full self-proofread round 4
  (build 8, `proofread-round4.md`): 0 issues.
- Build 9 (Hi-Life + spoonbill cascade, see `FIX-LOG.md`): all gates re-run
  green — run.py TOTAL 150 zero warnings, checks.py PASS, freeze baseline
  8/8, freeze diff vs core build 9 added CJK 32 (same adjudicated set as
  build 6/7/8, unchanged), p8 150/150 + CLEAN, occlusion 0 flags, boxtitle
  49 titles / 818 body lines / 0 DEFECT / 0 OBSERVE, spill 0 SPILL /
  158 OBSERVE. Print-vs-web pdftotext byte-identical (111,660 bytes each);
  font minima unchanged [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62,
  9.75]. P8 last baseline MEASURED: SVG text y = 2328.24 px (`150.` key
  line), PDF span origin 1746.18 pt (exact ×0.75); lowest key baseline key
  116 at 1917.96 pt, 29.04 pt above the footer rule — identical to build 8.
  D2 re-measurement: all 5 junctions stay fixed (P5 gloss 3.39 pt; P8 k56
  2.34, k112 2.41, k114 2.41, k148 2.37 pt); whole-edition sweep 1,374
  small-gap adjacencies (build 8: 1,374), 0 SPACE. Freeze diff vs build 8
  (reconstructed build-8 SVGs, hash-verified 8/8): exactly the changed
  items — p5 4 strings (Hi-Life), p6 8 (spoonbill), p8 8 (spoonbill keys);
  p1/p2/p3/p4/p7 0 changed strings. SVG hashes vs build 8: ONLY p5-youth
  (`b0359270…` → `6d7ca7ff…`), p6-deep (`00b633d5…` → `18e76988…`),
  p8-test (`5afbfd87…` → `3836f2f2…`) changed; p1/p2/p3/p4/p7
  byte-identical (full hashes in `FIX-LOG.md`). Fresh independent
  proofread still required per SOP §8 rule 4 (coordinator dispatches it);
  this build is NOT FINAL until that round returns zero issues.
- Build 10 (Hi-Life 10-share split, see `FIX-LOG.md`): all gates re-run
  green — run.py TOTAL 150 zero warnings (P5-main 2259 → 2507, all other
  flow ends identical to build 9), checks.py PASS, freeze baseline 8/8,
  freeze diff vs build 9 ONLY p5 (+28/−8 strings; p1–p4/p6–p8 0/0),
  p8 150/150 + CLEAN vs build 9 (keydiff=[]), occlusion 0 flags, boxtitle
  49 titles / 827 body lines / 0 DEFECT / 0 OBSERVE, spill 0 SPILL /
  162 OBSERVE (build 9: 158; +4 from the longer para/gloss rewrap, all
  adjudicated non-spill). Print-vs-web pdftotext byte-identical (112,021
  bytes each); font minima unchanged [12.0, 11.62, 11.62, 11.62, 11.62,
  12.75, 11.62, 9.75]. P8 last baseline MEASURED: SVG text y = 2328.24 px
  (`150.` key line), PDF span origin 1746.18 pt (exact ×0.75); lowest key
  baseline key 116 at 1917.96 pt, 29.04 pt above the footer rule — identical
  to build 9. D2 re-measurement: all 5 junctions stay fixed (P5 gloss
  3.39 pt; P8 k56 2.34, k112 2.41, k114 2.41, k148 2.37 pt); whole-edition
  sweep 1,383 small-gap adjacencies (build 9: 1,374; +9 from the new P5
  text), 0 SPACE. MCQ key balance (registry recount): A 27 / B 25 / C 27,
  unchanged. SVG hashes vs build 9: ONLY p5-youth (`6d7ca7ff…` →
  `d9210a53…`) changed; p1/p2/p3/p4/p6/p7/p8 byte-identical (full hashes in
  `FIX-LOG.md`). Full self-proofread round 5 (build 10,
  `proofread-round5-self.md`): 0 issues. Fresh independent proofread still
  required per SOP §8 rule 4 (coordinator dispatches it); this build is
  NOT FINAL until that round returns zero issues.

## Translation decisions
- Only the explanation layer is Italian: exercise instructions, explanations,
  glosses, P7 language columns, answer notes, masthead/badge, reader-facing
  furniture (bands, heads, box titles, chart titles, footers). Target content
  (articles, headlines, quotes, model text, all facts and figures) is byte-identical
  to the core.
- Conventions (per W50): dates "il 14 dicembre"; thousands with "." (1.000, 100.000);
  元 → dollari; Chinese proper nouns/terms kept inline (周杰倫, 劉德華, 張杰, 陳奕迅,
  劉若英, 健康幣， 50嵐, 萊爾富， 芙莉蓮， 工展會， 流星雨／極大期／輻射點／火流星，
  漲價／福袋／兌換／刪帳號， 封路／起跑／限額／金標籤， 勇士）; 雙子座流星雨 → Geminidi;
  法厄同 → 3200 Fetonte; 冷氣團 → ondata di freddo; 黑面琵鷺 → spatola dalla faccia nera;
  紅館 → Hong Kong Coliseum (short "al Coliseum" in the tight P3 gloss);
  富邦美術館 → Fubon Art Museum; 亞博 → AsiaWorld-Expo; 啟德 → Kai Tak;
  演藝學院 → Hong Kong Academy for Performing Arts; 圓山河濱公園 → parco fluviale di Yuanshan;
  綠川／柳川 → Lüchuan/Liuchuan; 維園 → Victoria Park; 台積電 → TSMC.
- P8 key notes written short (target ≤~60 chars) to fit the 13 pt keys flow.
- Ex. 71 key kept as in the core (周杰倫 — round-3 proofreader ruled the MrBeast
  ambiguity NOT a defect).
- F-MAIL: editor's example letter + disclosure carried over in Italian framing;
  no reader letter invented. P7 readers' corner: letter stays Chinese, disclosure
  (`lt2`) and grey note (`lcn`) in Italian.

## Fit fixes (Italian longer than Chinese)
1. P3 glosses shortened to fit the flow (build 1 overflowed P3-main by 386 px):
   g1 6→5 lines, g2 6→5, g3 7→4, g4 7→4. Final P3-main ends 2357 — exactly the
   core value. Shortening kept all counts/dates; g3 drops the Academy venue name
   and "Hong Kong" before Coliseum (the article carries the full facts).
2. P2 你呢？ box grey para shortened to 2 lines (dropped "al tuo account"):
   "L'inverno mite ti piace o no? Hai già collegato il telefono a LINE? Scrivicelo!"
   (The box cannot grow — the weather box starts 18 px below it.)
3. P5 lucky-bag (福袋小檔） box height 470 → 496 px (+26 px): the grey para needs
   3 lines in Italian and the box is the last one on P5 with empty space below.
   This preserves the TSMC prize fact in the Italian summary. Spill sweep then
   0 SPILL (was 3).
4. P2 widow "了。" (build 6, found in the visual card check): the last line of the
   健康幣 article's final para had wrapped to the top of column 2. Fixed by
   shortening glosses 1 + 2 (gloss 1: "A Taiwan dicembre inizia caldo: … la
   prima è l'8 dicembre; … segnale di freddo intorno al 14."; gloss 2:
   "Account LINE solo-Facebook, … senza link esterni."), recovering 2 lines;
   "了。" now ends its paragraph at the bottom of column 1 (y=2538.78).
5. P7 lone "." (build 6, visual card check): the B1 expl wrapped so the final
   "." sat alone on its own line. Fixed by shortening the expl to
   "Parole di fine anno: 漲價, 福袋, 兌換, 刪帳號." (one line). P7-b1 flow end
   1543 → 1517; all other flow ends unchanged.

## TO-FILL carried over
- P2 weather box: Dec 14–20 daily temperatures, marked （待補）, with the Italian
  TO-FILL gloss ("Temperature giornaliere 14–20 dicembre: TO-FILL dopo le
  previsioni settimanali del CWA."). CWA 1-week forecast not out until ~Dec 13;
  no Dec 14–20 temperature is stated anywhere. Verified present in `svg/p2-life.svg`
  and in `2026-w51-zh-tw-it.text.md`.

## Files
- `Lucerna-VOL8-zh-tw-it.pdf` — print PDF — 12,097,551 bytes, 8 pages,
  SHA-256 `66c7fce7f5da78da1ee7d051d26dcecae08d7d4bb4ecf806aa9cdc60f7c44fd8`
  (rendered 2026-12-08 13:07 UTC, build 10 — Hi-Life 10-share split;
  supersedes the build-9 print PDF, 12,095,896 bytes,
  `902f258737f3cd27cf89fd02fa5f2c153316759e8fd1594fe719f9f1f24af469`).
- `Lucerna-VOL8-zh-tw-it-web.pdf` — web PDF (via `tools/webpdf.py`, real text
  layer) — 2,205,858 bytes, 8 pages, 51,106 text bytes,
  SHA-256 `45314b7cc70d80c93bf954dc3461942c8883a5eed593bb0ce23731f3415db2ac`
  (built 2026-12-08 ~13:08 UTC, build 10; supersedes build-9 web PDF,
  2,202,496 bytes, `fc8313bacd17b5a49e1e0e1f9cb12fb7bc6eaca579b95ea7c62cfd35a745ae91`).
  Font minima (both PDFs): [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62,
  9.75]; 0 spans below 9.75 pt. pdftotext `-layout` print-vs-web:
  byte-identical (112,021 bytes each).
- `2026-w51-zh-tw-it.text.md` — 55,833 bytes, H1 "VOL.8 · Traditional Chinese text ·
  Italian explanations", 8 pages (re-exported build 10),
  SHA-256 `79bab8c840181252bd78779114c3b09eb666ba74476c86134ec1c3ee7d4fca8d`.
- `ABSTRACT.txt` — 342 bytes, Italian, one line (unchanged by the correction),
  SHA-256 `052d3699844296b4c2891dd284c2ca5f38ac52c4db269d6feb7dd1ce2e125638`.
- `proofread-round1.md` — self-proofread round 1 + render-complete section;
  **Verdict: READY FOR INDEPENDENT PROOFREAD** (2026-12-07).
- Build sources: `content12/34/56/7/8.py`, `bslib4.py`, `svglib.py`, `render.py`,
  `run.py`, `checks.py`, `export_zhtw_textmd.py`, `assets/` (6 images + moth SVG).
- Gate logs: `hidden_files/w51/scratch-fanout-zh-tw-it-dec07/` (`run-build4.log`,
  `checks-build1.log`, `freeze-baseline.log`, `freeze-diff.log`, `p8-extract.log`,
  `p8-compare.log`, `occlusion.log`, `boxtitle.log`, `spill-build4.log`).

## Render status — DONE (build 6, 2026-12-07 ~15:38 UTC)
- First render 14:57–14:59 UTC (build 4): lock claimed by atomic `mkdir` when
  free (the stale pid-71857 lock had already been replaced by fix-zh-cn-r2
  at 14:30:29Z, so it was never touched), released by trap. Visual check of
  the 8 cards found 2 defects (see proofread-round1.md §5–6): P2 widow "了。"
  and P7 lone ".".
- Build 6 fixes: P2 glosses shortened (gloss 1 → 7 lines, gloss 2 → 6 lines;
  "了。" back in column 1 at y=2538.78), P7 B1 expl shortened to one line.
  Gates re-run green; re-render 15:30–15:32 UTC, web PDF 15:38 UTC.
  Only p2-life.svg and p7-lang.svg changed vs build 4 (sha256-verified).
- Memory was fine throughout (1790–2110 MB available, ≥500 MB required).
- Gate logs: `hidden_files/w51/scratch-fanout-zh-tw-it-dec07/` (`run-build6.log`,
  `checks-build6.log`, `freeze-diff-build6.log`, `p8-extract-build6.log`,
  `p8-compare-build6.log`, `occlusion-build6.log`, `boxtitle-build6.log`,
  `spill-build6.log`, `render.log`, `webpdf-build6.log`, `claim-render.log`).
- Build-7 correction logs:
  `hidden_files/w51/scratch-correct-zh-tw-it-dec08/` (`verify_sources.py` +
  `verify_sources.log`, `run-build7.log`, `checks-build7.log`,
  `freeze-baseline-build7.log`, `freeze-baseline-build7/`,
  `freeze-diff-build7.log`, `p8-extract-build7.log`, `p8-compare-build7.log`,
  `occlusion-build7.log`, `boxtitle-build7.log`, `spill-build7.log`,
  `claim_render_build7.sh`, `claim-render-build7.log`, `render-build7.log`,
  `webpdf-build7.log`, `textmd-build7.log`, `print-build7.txt`,
  `web-build7.txt`, `svg-sha-build6.txt`, `svg-sha-build7.txt`,
  `svg-sha-true-build6.txt`).

## Correction build 7 — DONE (2026-12-08 ~08:12 UTC)
- Build 6 was STALE when published: rendered 2026-12-07 15:30–15:32 UTC,
  before the core fixes (core fix build 6 P5 dates ~18:02 UTC, fix build 7
  P3 Monet caption ~18:42 UTC Dec 7). The published build-6 PDFs carried
  two errors: Bocchi start `12月4日起` (correct: Nov 13, 2026) and the
  Monet caption `真跡正在富邦美術館展出` (correct: the pictured canvas is
  the AIC 1906 Water Lilies, not the Fubon-exhibited version).
- Correction build 7: edition sources were already fixed at 19:11 UTC Dec 7
  (`content56.py` P5 dates + `content34.py:96-97` Monet caption, matching
  core build 7 — verified, see `FIX-LOG.md`); full re-render from the fixed
  sources, all gates re-run green, full self-proofread round 2 (0 issues,
  `proofread-round2.md`), P3/P5/P8 cards visually checked.
- Render lock: claimed 08:01:36Z as `w51-correct-zh-tw-it-dec08` after
  16× 5 s polls (previous holder `cascade-zh-tw-fr-dec08`); memory 925 MB
  available; `render.py` RC=0; lock released 08:06:06Z (owner-checked).
  Web PDF built ~08:12 UTC, RC=0. No other holder's lock was touched.
- The on-disk SVGs before this build already carried the fixed strings (the
  19:11 UTC Dec 7 sync had re-run run.py), so this build's run.py reproduced
  them byte-identically; the stale part was the build-6 PDFs, now replaced.

## Fix build 8 — DONE (2026-12-08 ~09:54 UTC)
- Independent round 3 (`proofread-round3-independent.md`) returned NOT FINAL
  on build 7: 5 issues, one defect class — D2 eaten spaces (a space exists in
  the source but CairoSVG strips the trailing space of a `<text>` run, so
  Latin and CJK glue together). This edition's `svglib.py` had the D1
  leading-space fix but not the D2 trailing-space patch.
- Fix build 8: ported the D2 patch from `2026-w51-zh-tw-ko/svglib.py` (itself
  from core-ko) into this edition's `svglib.py` — advance by the unkerned
  width for runs ending with a space; no source text changed (all five spaces
  already existed in the sources). Full re-render + all gates re-run green +
  full self-proofread round 4 (0 issues, `proofread-round4.md`). The 5 gaps
  re-measured (fitz char bboxes, print PDF): P5 gloss 0.23 → 3.39 pt; P8 k56
  1.36 → 2.34 pt; k112 0.76 → 2.41 pt; k114 1.36 → 2.41 pt; k148 1.39 →
  2.37 pt (same-page controls k106/k15 now 2.36/2.36 pt; 13 pt nominal space
  advance 2.38 pt). Whole-edition sweep (adapted `d2-scan2`, fitz char
  bboxes): 1,374 small-gap (<2 pt) Latin–CJK adjacencies (build 7: 1,379 —
  exactly the 5 fixed junctions dropped out); 0 SPACE verdicts; the 19
  remaining UNMATCHED letter-junctions are the same NOSPACE-intended brand
  names as build 7 (IMAX, LINE, Threads, PTT, ETtoday, DoReMi, MrBeast,
  YouTube). The patch also fixed 6 further same-class junctions (spaces now
  extract: P1 note `dicembre, 《復仇者聯盟`, P3 note `dic). 張杰`, P5 note
  `Taiwan. 周杰倫`, P8 k8/k31 `vanno a 《沙丘》`, P8 k127
  `principale 「童話奇想曲」`).
- Coordinator scope addition (same build): P7 VOL.9 preview 冬至12月21日 →
  冬至12月22日 (`content7.py:141`). The solstice instant is 2026-12-21
  20:50 UTC = 2026-12-22 04:50 Taiwan time (CWA calendar data; Taipei
  Astronomical Museum 2026 almanac; independently verified by web search
  2026-12-08). The adjacent 平安夜8年最大滿月12月24日 is correct and
  unchanged. The string is inherited verbatim from core build 7; a core fix
  is being done in parallel — this edition's target string now reads
  冬至12月22日. Verified: 冬至12月22日 1× in each PDF text layer;
  冬至12月21日 0× everywhere (both PDFs, `.text.md`, all 8 SVGs).
- Render lock: claimed 09:48:51Z as `fix-zh-tw-it-d2-dec08` (pid 4109) after
  ~65 min of 5 s foreground polls (lock churned through ~12 holders:
  cascade-zh-tw-ko, fanout-es-de/it-zh-cn/it-ru/it-zh-tw/es-nl, es-pt,
  es-en, fix-zh-tw-ja-dongzhi, followup-fix-zh-tw-fr, es-ja, fix-zh-tw-nl-
  dongzhi, cascade-zh-tw-pt, fanout-it-zh-tw); memory 1,708 MB available
  (≥500 MB required); `run.py` RC=0, `render.py` RC=0, `webpdf.py` RC=0,
  export RC=0 (09:49–09:54 UTC). NOTE on the lock: at 09:53:33Z, while this
  build was still rendering, the lock dir was re-claimed by
  `cascade-zh-tw-pt-dec08` — the owner.txt pid (4109) is the claiming
  shell's pid, which exits as soon as the claim exec returns, so another
  agent's pid-based stale check read the holder as dead. The build still
  completed RC=0 on all steps (each edition renders its own files; no
  shared outputs), and all build-8 outputs were verified afterwards
  (hashes, gates, proofread round 4). The lock was NOT removed by this
  agent — at release time owner.txt named `cascade-zh-tw-pt-dec08`, so it
  was left alone (owner-mismatch rule). Lock protocol observation for the
  coordinator: pid-based stale detection is unreliable for exec-claimed
  locks; a heartbeat or agent-liveness check would be safer.
- Build-8 logs: `hidden_files/w51/scratch-fix-zh-tw-it-d2-dec08/`
  (`build8.log`, `build8-run.log`, `build8-render.log`,
  `build8-webpdf.log`, `build8-textmd.log`, `gates-*.log`,
  `freeze-baseline-b8/`, `measure5-build7/-build8.log`,
  `ink_gap-build7.log`, `d2-scan.py`, `d2v2-print-build8.json`,
  `sweep-build8-letters.log`, `print8.txt`, `web8.txt`,
  `build7-hashes.txt`, `build8-hashes.txt`, `crop8-*.png`, `view8-*.png`).

## Fix build 9 — DONE (2026-12-08 ~11:27 UTC)
- Cascade of the two core build-8/9 fixes (core build 9 passed independent
  proofread round 6 FINAL, 0 issues; this cascade ungated): Hi-Life 福袋
  12月9日開賣 → 12月1日開賣 (para :32, Italian gloss :34, fiche :123;
  registration Dec 9–Feb 17 + Feb 19 draw unchanged) and spoonbill
  三分之一 → 四分之一 (para :147, gloss :149, B2 單選 key B→C :190,
  B2 完成句子 key :210, fiche :231, P8 B2 單選 key B→C :49; distractor
  option B stays). 冬至12月22日 verified intact (12月21日 0×); 平安夜
  12月24日 unchanged. Full re-render + all gates re-run green + D2
  re-measurement + P8 baseline re-measured (see `FIX-LOG.md`).
  SVG hashes vs build 8: ONLY p5/p6/p8 changed; p1–p4/p7 byte-identical.
  Fresh independent proofread still required per SOP §8 rule 4
  (coordinator dispatches it); this build is NOT FINAL until that round
  returns zero issues.
- Render lock: claimed 11:20:44Z as `cascade-zh-tw-it-dec08` (pid 59817,
  live `sleep 7200`) after ~2.7 min of 5 s foreground polls; memory 1,082 MB
  available; `run.py`/`render.py`/`webpdf.py`/export all RC=0 (11:20–11:26
  UTC); lock released 11:26:40Z after owner verification.
- Build-9 logs: `hidden_files/w51/scratch-cascade-zh-tw-it-dec08/`
  (`build9-run.log`, `build9-render.log`, `build9-webpdf.log`,
  `build9-textmd.log`, `gates-*.log`, `freeze-baseline-b9/`,
  `freeze-diff-core.json`, `freeze-diff-b8.json`,
  `freeze-diff-b8-vs-b9-strings.txt`, `rebuild-b8-src/`,
  `rebuild-b8-out/`, `rebuild-b8-hashes.txt`,
  `gates-freeze-baseline-b8repro.log`, `measure5-build9.json/.log`,
  `measure-p8baseline-build9.json/.log`, `measure_p8baseline.py`,
  `d2-scan.py`, `d2-scan-build9.log`, `d2v2-print.json`, `d2v2-web.json`,
  `d2v2-core-print.json`, `print9.txt`, `web9.txt`, `build8-hashes.txt`,
  `build9-hashes.txt`, `build9-hashes-svg.txt`).

## Fix build 10 — DONE (2026-12-08 ~13:08 UTC)
- Cascade of the core build-10 fix (core build 10 passed independent
  proofread round 8 FINAL, 0 issues): Hi-Life 10-share mechanism split.
  Build 9 was dropped from FINAL counts only because of this error — the
  edition said the serial-number registration draw covers both prizes.
  Truth re-verified this build against WalkerLand, CTEE 2026-12-03,
  blocktempo, vocus: 第一重 登錄序號抽 = 台積電股票1張 (2名) + 現金1萬元
  (20名), registration Dec 9–Feb 17 2027, drawn Feb 19 2027 15:00;
  第二重 開卡立即抽 = 台積電股票10股 (300名), revealed at card opening,
  NO registration, unrelated to Feb 19.
- Changes (`content56.py` only): para :32 → core build-10 split verbatim
  (登錄序號抽1張 + 現金1萬元， 2027年2月19日開獎；開卡立即抽10股，當場揭曉）;
  Italian gloss :34 split in Italian (registration draw: 1 azione TSMC +
  10.000 dollari in contanti, estrazione 19 febbraio 2027; opening the bag
  reveals at once whether 10 azioni TSMC were won); fiche: new line
  「現金獎：1萬元，20名」, 二獎 → 「台積電10股，300名，開卡立即抽」,
  開獎 → 「登錄抽開獎：2027年2月19日」; fiche box 496 → 588 (+92,
  measured 61.7/line; bottom padding 15.1, matching build 9's 14.5).
  Para :33, ex. 70 (key C 1張）, ex. 76 (2月19日） untouched — no key
  changed. Italian-notes cascade grep: only gloss :34 stated the mechanism
  wrongly; P7 quote, P8 key 70/76 notes, grey fiche para verified correct.
  KIT §5 MCQ key balance recorded for the first time (registry recount:
  A 27 / B 25 / C 27, unchanged from build 9). Earlier fixes verified
  intact: 冬至12月22日, 福袋12月1日開賣， spoonbill 四分之一， 平安夜
  12月24日, Bocchi 11月13日起， Monet AIC caption. Full re-render + all
  gates re-run green + D2 re-measurement + P8 baseline re-measured (see
  `FIX-LOG.md`). SVG hashes vs build 9: ONLY p5 changed; p1–p4/p6–p8
  byte-identical. Full self-proofread round 5 (`proofread-round5-self.md`):
  0 issues. Fresh independent proofread still required per SOP §8 rule 4
  (coordinator dispatches it); this build is NOT FINAL until that round
  returns zero issues.
- Render lock: claimed 13:07:17Z as `fix-zh-tw-it-10share-dec08` (pid 37958,
  live `sleep 7200`) after 142× 5 s foreground polls (holders:
  `fix-zh-tw-ru-10share-dec08`, then `fix-zh-tw-ja-10share-dec08`);
  memory 941 MB available; `run.py`/`render.py`/`webpdf.py`/export all RC=0
  (13:07–13:08 UTC); lock released 13:07:56Z after owner verification.
- Build-10 logs: `hidden_files/w51/scratch-fix-zh-tw-it-10share-dec08/`
  (`baseline-b9/` + `baseline-b9-svg-hashes.txt`, `recount_keys.py`,
  `run-build10.log`, `run-build10b.log`, `gates-checks.log`,
  `gates-freeze-baseline.log`, `freeze-baseline-b10/`,
  `gates-freeze-diff-b9.log`, `freeze-diff-b9-b10.json`,
  `gates-p8-extract.log`, `p8-extract.json`, `gates-p8-compare.log`,
  `p8-compare.json`, `gates-occlusion.log`, `gates-boxtitle.log`,
  `gates-spill.log`, `claim_render_build10.sh`, `claim-render-build10.log`,
  `render-build10.log`, `webpdf-build10.log`, `textmd-build10.log`,
  `print10.txt`, `web10.txt`, `d2-scan.py`, `d2-scan-build10.log`,
  `d2v2-print.json`, `d2v2-web.json`, `d2v2-core-print.json`,
  `measure5.py`, `measure5-build10.json/.log`, `measure_p8baseline.py`,
  `measure-p8baseline-build10.json/.log`, `svg-sha-build10.txt`).

## Reproducible build
1. `tools/venv/bin/python run.py` (from this dir) → `svg/*.svg`, TOTAL 150, zero warnings.
2. `tools/venv/bin/python checks.py` → CHECKS PASS.
3. Claim the render lock, `tools/venv/bin/python render.py` → `cards/*.png` +
   `Lucerna-VOL8-zh-tw-it.pdf`, release the lock.
4. `tools/venv/bin/python tools/webpdf.py svg Lucerna-VOL8-zh-tw-it-web.pdf`.
5. `tools/venv/bin/python export_zhtw_textmd.py svg 2026-w51-zh-tw-it.text.md
   "VOL.8 · Traditional Chinese text · Italian explanations"`.
