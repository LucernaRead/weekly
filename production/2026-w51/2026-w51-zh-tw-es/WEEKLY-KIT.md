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
- **MCQ key balance:** A 27 · B 27 · C 25.
- **Images per page:** P1 0, P2 1, P3 1, P4 1, P5 1, P6 0, P7 1, P8 1 — 6 photos total, same verified files as the core.
- **Charts (same as core):** P4 timeline dots [188.0, 483.88, 1075.62, 1371.5]; P6 timeline dots [188.0, 385.25, 582.5, 977.0, 1371.5] (`checks.py` PASS).
- **Per-page minimum font (PyMuPDF, print and web PDFs identical):** P1 12.0 · P2 11.62 · P3 11.62 · P4 11.62 · P5 11.62 · P6 12.75 · P7 11.62 · P8 9.75. Overall minimum 9.75pt (P8 answer keys at 9.75pt, SOP §1.1 floor); 0 spans below 9.75pt on either PDF.

## Delivered files

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-zh-tw-es.pdf` (print) | 12060939 | `71521d87325613b86731a788558621294e789a83c53c69e9dd89eb0a5b85645d` |
| `Lucerna-VOL8-zh-tw-es-web.pdf` (web, text layer) | 2170989 | `aef8efc3abf75009437430038cb38d4daa2885afeb626f282aaeb1bfa7dcd6ed` |
| `2026-w51-zh-tw-es.text.md` | 56325 | `3512ca7c7e8213a7acfc14c7291cdc49c468793978dfbcf137170687602e4878` |

- Rendered 2026-12-07 20:01–20:03 UTC (cascade build: print under the shared render lock, claimed 20:00:44Z and released cleanly; web PDF 20:03 UTC). 8 pages, VOL.8. See `FIX-LOG.md` for the cascade (core build-7 P5 dates + P3 Monet caption) and the pre-cascade SHAs.
- 8 SVGs in `svg/`, 8 full-page PNGs in `cards/` (`p1-front.png` … `p8-test.png`, 1950×2700). Web PDF < 7 MB.
- ABSTRACT.txt (Spanish reader-language abstract, single line): see file in this directory.

## SVG sources (sha256, for freeze reproduction — final build, 2026-12-07)

- `p1-front.svg` `ef88ff01a4e8752cf56ab5f992c4c23565d0dd13b413e1fc6d843a4634a639b6`
- `p2-life.svg` `6c75137faca67f5970e375af691aeefa48ec598570287790055ee18a5a622e20`
- `p3-culture.svg` `067533403852162878e75921b727146853dc1c352ca0e82a2f5059c69bc5f9ea`
- `p4-sport.svg` `6b00e33b34bc30ab0bfc7e74fc8e7ae4df6d24f1fa11289fc773dd5cdd6eb068`
- `p5-youth.svg` `a5f7c2a2276afa5a87ea0bbbba596362c81f501ff0645ab770c1f380b3e56a5f`
- `p6-deep.svg` `b9fefaf98f146a6b599f5088f42fb44ebeb12186221ba7fafc8eb6b5a464e41a`
- `p7-lang.svg` `541743e39528a8ec65afa85d019421adc98b3f3d5fd18b81ed60f7a3fbf0482f`
- `p8-test.svg` `965247914a8d4432240fe3cb9109fb4f1107efddfa4aa522c65a88d07adffac6`

## Gates (final build, 2026-12-07; logs in `hidden_files/w51/scratch-fanout-zh-tw-es-dec07/`)

| Gate | Result |
|---|---|
| `run.py` registry | TOTAL 150, rc=0, zero warnings (`run3.log`/`run4.log`) — flow ends all within bottoms; P3-main 2357 and P4-main 826 exactly the core's values |
| `checks.py` | CHECKS PASS, SIMP_ONLY_HITS [], chart dots match (`checks4.log`) |
| `freeze.py baseline` | 8/8 SVGs byte-identical on re-run (`freeze3.log`) |
| `freeze.py diff` vs core | rc=0; added CJK only 西班牙語 (34 chars total) — adjudicated, see below (`freeze-diff3.json`) |
| `p8.py extract --total 150` | 150/150 noted (`p8-extract3.log`) |
| `p8.py compare` vs core | CLEAN, missing [] extra 0 keydiff [] (`p8-compare3.log`) |
| `occlusion_audit.py` | rc=0, 0 flags, self-test 6 classes fired, clean controls silent (`occlusion2.log`) |
| `boxtitle_check.py` | 49 titles, 743 body lines, 0 DEFECT, 0 OBSERVE (`boxtitle2.log`) |
| `spill_sweep.py` | 42 boxes, 158 candidates, 0 SPILL, 158 OBSERVE (`spill2.log`) |
| print/web text (pdftotext) | non-blank lines identical as a multiset; raw order differs only for the P1 top-strip element — same artifact as the core's own print/web pair |
| P8 answer-zone min font | 9.75pt (keys), page min 9.75pt; 0 spans < 9.75pt on either PDF |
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

## Fix record (gates run 1 → final build)

Full logs in scratch `hidden_files/w51/scratch-fanout-zh-tw-es-dec07/` (`run.log`, `run2.log`, `run3.log`, `run4.log`, `fix_overflow.py`, `fix_overflow2.py`, `measure.log`).

- **P3-main / P4-main FLOW OVERFLOW:** Spanish glosses too long (P3 ended 2946, P4 ended 1280 and would have overlapped the chart). Shortened the 7 glosses to the core's line counts; both flows now end exactly at the core's values (2357 / 826).
- **P7 HEAD TOO WIDE ×3:** shortened heads to one Spanish word each.
- **P8-keys FLOW OVERFLOW:** shortened 12 two-line key notes to one line (16 occurrences); keys now end 2488 (72px margin).
- **P7-b1 17px past bottom:** trimmed one b1 para line; ends 1543.
- **boxtitle DEFECT (P5):** `福袋小檔　Ficha de la bolsa de la suerte` +68.5px → `福袋小檔　La bolsa de la suerte` (370.0px).
- **spill_sweep 3 SPILL:** P2 「你呢？」 Spanish para 3→2 lines; P5 lucky-bag Spanish summary 4→3 lines (both fixed-height hand-drawn boxes). 0 SPILL after.
- **Earlier diff-review fixes (before the first build):** P6 intro para restored (a shared note had hit inside the article para); missed notes translated (`雙子座流星雨12月14日晚上10點到極大。`, `富邦勇士開季4勝0敗。`, `臺北馬拉松12月20日早上6點半起跑。`, `全馬限額9,000人。`, `排一週的行程，先看時間軸。`).
- **Render-lock note:** the lock was held by `w51-core-zh-cn` (pid 45406) at the start, then by `fix-es-dec07` (pid 65655) during the webpdf step; both were left untouched. My own render claimed the lock at 13:57:05Z (pid 70977, 2219 MB available) and released it after verifying owner.txt still named my PID.
