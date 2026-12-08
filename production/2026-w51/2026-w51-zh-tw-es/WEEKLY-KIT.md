# Lucerna Weekly — VOL.8 Traditional Chinese × Spanish (W51 zh-tw-es)

## Edition identity

- **Pairing:** zh-tw × es — Traditional Chinese text, explanations in Spanish.
- **Issue week:** Monday 2026-12-14 to Sunday 2026-12-20 (VOL.8; from `production/volumes.json`, already allocated).
- **Slug:** `2026-w51-zh-tw-es`. Edition dir: `production/2026-w51/2026-w51-zh-tw-es/`.
- **Masthead:** Lucerna (no article — Chinese is article-less), UnifrakturMaguntia 147pt.
- **Top strip (P1):** left `VOL.8　繁體中文版`, centre `台灣　香港　TAIWÁN Y HONG KONG`, right `2026年12月14日至12月20日` (top strip translated into Spanish; core prints `TAIWAN AND HONG KONG`).
- **Edition line (P1, 27pt bold, OLIVE):** `繁體中文週報　VOL.8　流星雨　雙片對決　馬拉松` (same as core).
- **Badge line (P1, 16pt, GREY):** `繁體中文正文　西班牙語講解 — Texto en chino tradicional con explicaciones en español, para lectores hispanohablantes` (the reader-language name is the only new Chinese in this edition — see freeze adjudication below).
- **Format:** 8 pages (a multiple of 4), 1462.5×2025 pt (1950×2700 px), 4 columns, newsprint paper #fbfaf6. Same layout, images, charts and exercise registry as the zh-tw core.
- **Traditional Chinese is natively produced for the Taiwan/Hong Kong ecosystem.** It is not converted or transcoded from any Simplified edition; Simplified and Traditional are independent editions that are never translated into each other. No zh-cn text was copied or converted anywhere in this build.

## Fan-out method

- Core `production/2026-w51/core-zh-tw/` is frozen (independent proofread round 3: **Verdict: FINAL — 0 issues** on build-5 PDFs; print 12,309,881 B SHA `3af8b7bd…`, web 2,414,336 B SHA `8f38234f…`). This edition changes **only the explanation layer**: glosses, exercise notes, box second lines, P8 key notes, badge, footers and section labels are rewritten in Spanish; all Traditional Chinese target text, exercise stems, numbers, dates and facts are byte-identical to the core.
- Sources were rewritten with `apply_fanout.py` (353 exact-string replacements, `apply.log`), then fixed in the gates fix rounds (see "Fix record" below). The apply script and diffs live in scratch `hidden_files/w51/scratch-fanout-zh-tw-es-dec07/` (`apply_fanout.py`, `ed-diff-content*.txt`, `fix_overflow.py`, `fix_overflow2.py`). Content modules run only via the single one-process driver `run.py`, never standalone. Python build sources were never edited with a text editor — only via exec Python replacements.
- `.text.md` is exported from this edition's own SVG text layer (source-side, never from PDF) via `export_zhtw_textmd.py svg <out.md> "<H1>"` and contains the full P8 answer keys (Page 8 — Test and keys, keys 1–150 + 140-character model answer).

## Measured totals (registry, reproduced across reruns)

- **Total exercises: 150.**
- **By level:** A2 44 · B1 74 · B2 32 (registry).
- **By page:** P1 10 · P2 18 · P3 18 · P4 18 · P5 18 · P6 18 · P7 12 · P8 38.
- **By type:** 單選 67 · 完成句子 54 · 配對 16 · 完形單選 12 · 寫作 1 (registry).
- **MCQ key balance:** A 27 · B 25 · C 27.
- **Images per page:** P1 0, P2 1, P3 1, P4 1, P5 1, P6 0, P7 1, P8 1 — 6 photos total, same verified files as the core.
- **Charts (same as core):** P4 timeline dots [188.0, 483.88, 1075.62, 1371.5]; P6 timeline dots [188.0, 385.25, 582.5, 977.0, 1371.5] (`checks.py` PASS).
- **Per-page minimum font (PyMuPDF, print and web PDFs identical):** P1 12.0 · P2 11.62 · P3 11.62 · P4 11.62 · P5 11.62 · P6 12.75 · P7 11.62 · P8 9.75. Overall minimum 9.75pt (P8 answer keys at 9.75pt, SOP §1.1 floor); 0 spans below 9.75pt on either PDF.

## Delivered files

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-zh-tw-es.pdf` (print) | 12062535 | `0ec71350687b82e03f8fd8a4fd254410f0d6360397320ba2bcaae9ea971a1220` |
| `Lucerna-VOL8-zh-tw-es-web.pdf` (web, text layer) | 2174303 | `b3382948c66965bc6132ef9c6ceba64af3f0b502c8b7acca73e3ce81d8b6e2e2` |
| `2026-w51-zh-tw-es.text.md` | 56639 | `54953ea54ef5507521186ef7bb1e1ab03348408b4f2a25834c9eaf76454d9432` |

- Rendered 2026-12-08 13:00–13:01 UTC (fix build 9: print under the shared render lock, claimed 13:00:08Z and released cleanly; web PDF 13:01 UTC). 8 pages, VOL.8. See `FIX-LOG.md` for the fix build 9 (core build-10 Hi-Life 10-share mechanism split) and the pre-fix SHAs; the correction build 8 (2026-12-08) is documented below it.
- 8 SVGs in `svg/`, 8 full-page PNGs in `cards/` (`p1-front.png` … `p8-test.png`, 1950×2700). Web PDF < 7 MB.
- ABSTRACT.txt (Spanish reader-language abstract, single line): see file in this directory.

## SVG sources (sha256, for freeze reproduction — fix build 9, 2026-12-08)

- `p1-front.svg` `ef88ff01a4e8752cf56ab5f992c4c23565d0dd13b413e1fc6d843a4634a639b6`
- `p2-life.svg` `6c75137faca67f5970e375af691aeefa48ec598570287790055ee18a5a622e20`
- `p3-culture.svg` `067533403852162878e75921b727146853dc1c352ca0e82a2f5059c69bc5f9ea`
- `p4-sport.svg` `6b00e33b34bc30ab0bfc7e74fc8e7ae4df6d24f1fa11289fc773dd5cdd6eb068`
- `p5-youth.svg` `ddd8e033b3cd4175534579b5866c9ad21faa267faaa0e998523b3ea1f3686727`
- `p6-deep.svg` `bda8da3c50e1af2cc2133248afccc17b9d3f99177031d54303d2abaafc9dd014`
- `p7-lang.svg` `e9832eb91448d06d3f3934c400b6009ccef9b23fc693332825ef49d48a0dad0c`
- `p8-test.svg` `c77201aca2df5ee3fbc920ce88e6583dcd6f0f7b5fd47c803b51fd1224228ea9`

## Gates (fix build 9, 2026-12-08; logs in `hidden_files/w51/scratch-fix-zh-tw-es-10share-dec08/`)

| Gate | Result |
|---|---|
| `run.py` registry | TOTAL 150, rc=0, zero warnings (`run-fix.log`) — P3-main 2357 and P4-main 826 exactly the core's values; P5-main 2507 (was 2259 — longer para + gloss, still within bottom 2560), P6-main 457, P6-ex 1966, P7 teaser 2478.23, P8-keys flow 2516 |
| `checks.py` | CHECKS PASS, SIMP_ONLY_HITS [], chart dots match (`checks-fix2.log`) |
| `freeze.py baseline` | 8/8 SVGs byte-identical on re-run (`freeze-fix2.log`) |
| `freeze.py diff` build 8 → build 9 | rc=0; p1–p4, p6–p8 0/0; p5 +29/−9 (10-share split: new para/gloss/fiche + reflow). Added CJK: 46 (the fix text); added Latin: 6 (new Spanish gloss reflow lines) (`freeze-diff-fix2.json`) |
| `p8.py extract --total 150` | 150/150 noted (`p8-extract-fix2.log`) |
| `p8.py compare` vs core build 10 | CLEAN, missing [] extra 0 keydiff [] (`p8-compare-fix2.log`) — no key changed |
| `occlusion_audit.py` | rc=0, 0 flags, 0 NEW vs core, self-test 6 classes fired, clean controls silent (`occlusion-fix2.log`, `occlusion-selftest.log`) |
| `boxtitle_check.py` | 49 titles, 753 body lines (+9 fix lines), 0 DEFECT, 0 OBSERVE, 0 marginal (`boxtitle-fix2.log`) |
| `spill_sweep.py` | 42 boxes, 163 candidates, 0 SPILL, 163 OBSERVE (`spill-fix2.log`) — at fiche box 570 there was 1 SPILL ('2027.' +2.9 px below the box); 570 → 580 clears it |
| D2 eaten-space scan | 0 leading-space / 206 trailing-space runs (ASCII-space method; identical to build 8; the 28 full-width-space leading hits are intentional \u3000 furniture separators) (`d2-fix.log`) |
| print/web text (pdftotext) | `-layout` diff is exactly the one pre-existing P1 masthead spacing column, same as the cascade + build-8 pairs; plain diff is the same P1 top-strip reorder — no new divergence |
| P8 answer-zone min font | 9.75pt (keys), page min 9.75pt; 0 spans < 9.75pt on either PDF; per-page minima [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt, identical on both PDFs |
| P8 last baseline (PDF span origins, NOT flow cursor) | 1907.46 pt = SVG 2543.28 px < 2560 (last key-note span, Monet note, unchanged); footer at 1968.0 pt, clearance 60.54 pt (`fonts-p8baseline.log`) |
| MCQ key balance | A 27 / B 25 / C 27 (recounted from the registry, 79 MCQs; unchanged by this fix — the KIT §3 line saying A 27 / B 27 / C 25 was stale since build 8 and is fixed now) |
| TO-FILL occurrences in SVG | 1 (P2 weather box), same as core |

- **Freeze diff adjudication:** the only added CJK characters are the reader-language name in the badge furniture (`西/班/牙/語` — p1 ×2, p2–p6 ×1, p7–p8 ×1 short of 西 which the core already has there; the badge must name the reader language in Chinese). Added Latin strings are the translated explanation layer itself, expected for a fan-out. Removed CJK strings were verified to be explanation-layer only (all removed CJK strings of length ≥3 are substrings of core explanation strings, or gloss first-lines carrying the `Notes｜` prefix). The core's own text is untouched.
- **Print/web text adjudication:** raw pdftotext order differs only for the P1 top-strip element (`香港` at line 17 in print vs line 7 in web; web text has 1 extra blank line). The core's own FINAL print/web pair shows the same class of artifact (its date line + `TAIWAN AND HONG KONG` reorder, web +2 blank lines). Content is identical as a multiset on both.

## Translation decisions

- **What translates:** `f.gloss()` strings, exercise note args (4th arg of `.ex()` — also the P8 key notes), section heads (Chinese + English → Chinese + Spanish), bylines, box titles' second lines, P7 language columns (`a.para`/`a.expl`, keeping Chinese words inline), error-clinic 3rd elements, sentence-frame explanation, readers'-corner disclosure note (`lcn`), quotes glosses + `p. N` → `pág. N`, P8 headings/notes, `instr="Fill in"` → `"Completar"`, `instr="Match"` → `"Relacionar"`, footer badge, P1 top strip centre, P1 badge line. P1 word-of-week para translated fully into Spanish.
- **What stays (byte-identical):** article paras, headlines, stems (5th arg), `opts=[...]`, keys, captions + photo credits, box list items (Chinese), `lt`/`lt2` letter text (editor's example letter + deferral disclosure — only `lcn` translates), MODELO essay, D-passage, `(開放題，範文如下)`.
- **P1 badge line:** `繁體中文正文　西班牙語講解 — Texto en chino tradicional con explicaciones en español, para lectores hispanohablantes`. Footer in `bslib4.py`: `繁體中文正文　西班牙語講解`. Top strip centre: `台灣　香港　TAIWÁN Y HONG KONG`.
- **Team names** in Spanish glosses/notes use the established English names from the W50 precedent: Braves, Kings, Aquas, Lioneers, Pilots (領航猿), GhostHawks (獵鷹), Mars (戰神), DEA (特攻); 洋基工程 kept in Chinese (no confident English name). 張杰 kept in Chinese in the P3 gloss. Proper nouns kept in Chinese inside Spanish text where they are taught terms or titles: 《沙丘》, 《復聯5》, 50嵐, 工展會, 火流星, P7 word terms.
- **P7 sentence frame:** Chinese example sentence kept, explanation translated per W50: `「越晚，流星越多。」La estructura 越……越…… significa «cuanto más…, más…». Haz tu propia frase: ___越___，___越___。`
- **P7 heads** shortened to one Spanish word to fit the 422.5px column: `Meteoros` / `Precios` / `Carreras` (328 / 349 / 315px).
- **P2 weather box** stays TO-FILL exactly as in the core (CWA 1-week forecast not out until ~Dec 13; no Dec 14–20 temperature stated anywhere — none invented). Its English gloss para translates to Spanish, keeping `TO-FILL` intact. Box title: `本週天氣　Tiempo（待補）`.
- **Ex. 71 key stays 周杰倫** (round-3 proofreader noted minor ambiguity vs MrBeast but ruled NOT a defect).
- **F-MAIL rule:** no real reader letter arrived; the editor's example letter + disclosure are carried over in Spanish framing; no letter invented.
- **Spanish is longer than Chinese** — glosses and notes were shortened to fit the fixed layout (see Fix record): P3/P4 glosses cut to the core's line counts, 12 P8 key notes cut to one line, P5 lucky-bag title and summary shortened, P2 「你呢？」 para shortened. No facts were dropped; dropped words were redundant with the Chinese lines directly above (e.g. "(2 ganadores)", "a LINE").

## TO-FILL carried over

- P2 weather box (`本週天氣　Tiempo（待補）`): daily Dec 14–20 temperatures + the Spanish gloss line `TO-FILL tras el pronóstico semanal de la CWA.` — to be filled when the CWA 1-week forecast is published (~Dec 13). 1 occurrence in SVG, same as core.

## Visual QA (self-proofread round 1, 2026-12-07)

- All 8 rendered cards viewed in full — see `proofread-round1.md`. No defects remaining on the final render. Key spot-checks: #1 B, #2 C, #11 A, #47 C, #59 C, #71 周杰倫, #108 A, #113 A, #139 C, #150 ✓ — all match their stems.

## Fix record (gates run 1 → fix build 9)

- **Fix build 9 (2026-12-08, core build 10 10-share mechanism split ported):** Hi-Life two
  mechanisms split in para :32 (登錄序號抽 1張 + 現金1萬元, 2027年2月19日開獎；開卡立即抽
  10股, 當場揭曉), Spanish gloss :34 (registration draw vs instant draw), fiche :126–128
  (cash line added, 二獎 labelled 開卡立即抽, draw line relabelled 登錄抽開獎) + Spanish
  fiche summary :131 (`Sorteo del registro`), fiche box 470 → 580 (570 still spilled the
  '2027.' line +2.9 px; 580 clears it, 0 SPILL). No key/stem/date changed; ex. 70 (key C
  1張) and ex. 76 (key 2月19日) untouched. MCQ balance recounted A 27 / B 25 / C 27
  (KIT §3 stale line fixed). Untouched and re-verified: 冬至12月22日, 平安夜滿月12月24日,
  福袋12月1日開賣, 四分之一, Bocchi 11月13日, Leslie/工展會 2027年1月4日, P3 Monet caption
  AIC 1906. Self-proofread: `proofread-round4-self.md` — **Verdict: FINAL — 0 issues**.
  Full detail in `FIX-LOG.md` (fix build 9 section); logs in scratch
  `hidden_files/w51/scratch-fix-zh-tw-es-10share-dec08/`.

- **Correction build 8 (2026-12-08, core build 9 fixes ported):** 冬至 12月21日→12月22日 (content7.py:141, P7 teaser); Hi-Life 福袋開賣 12月9日→12月1日 (content56.py:32 para, :34 Spanish gloss `el 9 de dic.`→`el 1 de dic.`, :123 fiche); 黑面琵鷺 三分之一→四分之一 in all 6 locations (content56.py:147 para, :149 Spanish gloss `un tercio`→`una cuarta parte`, :190 B2 單選 key B→C, :210 B2 完成句子 key 三分之一→四分之一, :231 fiche; content8.py:49 P8 B2 單選 key B→C) — distractor option B (三分之一) stays in both MCQs. Spanish key notes updated to `Una cuarta parte de las espátulas inverna en Tainan.` Side effect: P6 Spanish gloss reflows 7→8 lines (P6-main 431→457, still within bottom 860); MCQ key balance A 27 / B 25 / C 27. Untouched and re-verified: registration Dec 9–Feb 17, draw Feb 19, 平安夜滿月 Dec 24, Bocchi 11月13日, Leslie/工展會 2027年1月4日, P3 Monet caption AIC 1906. Full detail in `FIX-LOG.md` (correction build 8 section); logs in scratch `hidden_files/w51/scratch-corr-zh-tw-es-dec08/`.

Full logs in scratch `hidden_files/w51/scratch-fanout-zh-tw-es-dec07/` (`run.log`, `run2.log`, `run3.log`, `run4.log`, `fix_overflow.py`, `fix_overflow2.py`, `measure.log`).

- **P3-main / P4-main FLOW OVERFLOW:** Spanish glosses too long (P3 ended 2946, P4 ended 1280 and would have overlapped the chart). Shortened the 7 glosses to the core's line counts; both flows now end exactly at the core's values (2357 / 826).
- **P7 HEAD TOO WIDE ×3:** shortened heads to one Spanish word each.
- **P8-keys FLOW OVERFLOW:** shortened 12 two-line key notes to one line (16 occurrences); keys now end 2488 (72px margin).
- **P7-b1 17px past bottom:** trimmed one b1 para line; ends 1543.
- **boxtitle DEFECT (P5):** `福袋小檔　Ficha de la bolsa de la suerte` +68.5px → `福袋小檔　La bolsa de la suerte` (370.0px).
- **spill_sweep 3 SPILL:** P2 「你呢？」 Spanish para 3→2 lines; P5 lucky-bag Spanish summary 4→3 lines (both fixed-height hand-drawn boxes). 0 SPILL after.
- **Earlier diff-review fixes (before the first build):** P6 intro para restored (a shared note had hit inside the article para); missed notes translated (`雙子座流星雨12月14日晚上10點到極大。`, `富邦勇士開季4勝0敗。`, `臺北馬拉松12月20日早上6點半起跑。`, `全馬限額9,000人。`, `排一週的行程，先看時間軸。`).
- **Render-lock note:** the lock was held by `w51-core-zh-cn` (pid 45406) at the start, then by `fix-es-dec07` (pid 65655) during the webpdf step; both were left untouched. My own render claimed the lock at 13:57:05Z (pid 70977, 2219 MB available) and released it after verifying owner.txt still named my PID.
