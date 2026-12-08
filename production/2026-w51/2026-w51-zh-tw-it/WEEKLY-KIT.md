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
- Core: `production/2026-w51/core-zh-tw/` — FINAL, independent proofread round 3,
  Verdict: FINAL — 0 issues (build 5, 2026-12-07).
  Core print PDF `Lucerna-VOL8.pdf`: 12,309,881 bytes,
  SHA-256 `3af8b7bd90d57f927babdb5073c878782e3280d2bd8de578d91b94e08f42ca84`.
  Core web PDF `Lucerna-VOL8-web.pdf`: 2,414,336 bytes,
  SHA-256 `8f38234f08621c0e9e1141aa05fb554be0639f2be3787a10820d042ea1544507`.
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
  `export_zhtw_textmd.py`, `svglib.py` = 0 changes.
- Tools run with `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
  from `/home/hatch/workspace/weekly-git`.

## Measured totals (build 6, `run.py` — only P7-b1 changed vs build 4)
- TOTAL 150 exercises: A2 44 / B1 74 / B2 32; by page P1 10, P2 18, P3 18, P4 18,
  P5 18, P6 18, P7 12, P8 38; by type 單選 67 / 完成句子 54 / 配對 16 /
  完形單選 12 / 寫作 1.
- Flow ends: P1-lead 1640, P1-quiz 2130, P2-main 1763, P3-main 2357,
  P4-main 915, P4-ex 1919, P5-main 2259, P6-main 431, P6-ex 1966,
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
- `Lucerna-VOL8-zh-tw-it.pdf` — print PDF — 12,093,344 bytes, 8 pages,
  SHA-256 `7010978524da327634f7d436dcac9ed5a60193058cafb095ea9e8a03e5d9c29d`
  (rendered 2026-12-07 15:30–15:32 UTC, build 6).
- `Lucerna-VOL8-zh-tw-it-web.pdf` — web PDF (via `tools/webpdf.py`, real text
  layer) — 2,199,415 bytes, 8 pages, 50,787 text bytes,
  SHA-256 `3dfa4be18fb4ff079903c0f34a9ac2418d610342a95a8ef91964b5e3499d466a`.
  Font minima (both PDFs): [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62,
  9.75]. pdftotext print-vs-web: content identical; web has webpdf.py's
  standard 2 extra blank lines (same pattern as the FINAL core).
- `2026-w51-zh-tw-it.text.md` — 55,494 bytes, H1 "VOL.8 · Traditional Chinese text ·
  Italian explanations", 8 pages (re-exported build 6).
- `ABSTRACT.txt` — 342 bytes, Italian, one line.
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

## Reproducible build
1. `tools/venv/bin/python run.py` (from this dir) → `svg/*.svg`, TOTAL 150, zero warnings.
2. `tools/venv/bin/python checks.py` → CHECKS PASS.
3. Claim the render lock, `tools/venv/bin/python render.py` → `cards/*.png` +
   `Lucerna-VOL8-zh-tw-it.pdf`, release the lock.
4. `tools/venv/bin/python tools/webpdf.py svg Lucerna-VOL8-zh-tw-it-web.pdf`.
5. `tools/venv/bin/python export_zhtw_textmd.py svg 2026-w51-zh-tw-it.text.md
   "VOL.8 · Traditional Chinese text · Italian explanations"`.
