# Independent proofread round 1 — 2026-w51-zh-tw-es (2026-12-07)

- **Edition:** zh-tw × es, VOL.8, week 2026-12-14–2026-12-20. Slug `2026-w51-zh-tw-es`.
- **Proofreader:** independent (did not build this edition). Fresh round on the rendered product.
- **Product inspected:** print PDF `Lucerna-VOL8-zh-tw-es.pdf` (12,058,440 B, SHA-256 `9ec3787398688aaff5dcf4005c5ce9f14b6cf1da275d113894b1a48ca5b25a4f` — verified), web PDF `Lucerna-VOL8-zh-tw-es-web.pdf` (2,168,034 B, SHA-256 `d80194544f9e44aed9e9d8803f82acc8ffebb5e47f84f47d43b37dbda4db4e98` — verified), text export `2026-w51-zh-tw-es.text.md` (56,273 B, SHA-256 `b60124781672aad03472a9fde4c81ab1c36702f3e2c479c771af71b09be3534f` — verified), 8 SVGs + 8 full-page cards `cards/p1-front.png` … `cards/p8-test.png` (1950×2700).
- **Reference:** same pair last week `/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-es/`; source core (FINAL, read-only) `/home/hatch/workspace/weekly-git/production/2026-w51/core-zh-tw/`.
- **Scratch/logs:** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-es-dec07/` (`freeze-baseline.log`, `freeze-diff.json`, `p8-extract.json`, `p8-compare.json`, `occlusion.json`, `boxtitle.log`, `spill.log`, `checks.log`, `run-rerun.log`, `keycheck2.log`, `registry.json`, `registry-full.txt`, `diff-content*.txt`, `print.txt`, `web.txt`, `core-print.txt`, `core-web.txt`).
- **Method:** verified on the rendered product, not on builder claims. Re-ran every gate myself with the shared tools; diffed all five content modules + `bslib4.py` + `render.py` against the core line by line; parsed the full 150-exercise registry from source (AST, source order) and compared every printed P8 key against it; read all 150 keys against their stems/options/articles; viewed all 8 cards in full.

## Gates re-run (all by me, 2026-12-07)

| Gate | Result |
|---|---|
| `freeze.py baseline` (edition build dir) | 8/8 SVGs byte-identical on re-run, rc=0; my own `run.py` re-run reproduced the KIT-listed SVG hashes exactly |
| `freeze.py diff` vs core | rc=0; added CJK only 西班牙語, 34 chars total (p1 ×8, p2–p6 ×4, p7 ×3, p8 ×3 — badge/footer furniture); added Latin 517 strings (the translated explanation layer, expected) |
| `p8.py extract --total 150` | 150/150 noted |
| `p8.py compare` vs core | CLEAN, missing [] extra 0 keydiff [] |
| `occlusion_audit.py` (+ `--core`) | selftest OK (6 classes fired, clean controls silent); 0 flags; 0 NEW vs core |
| `boxtitle_check.py` | 49 titles, 743 body lines, 0 DEFECT, 0 OBSERVE |
| `spill_sweep.py` | 42 boxes, 158 candidates, 0 SPILL, 158 OBSERVE |
| `checks.py` | CHECKS PASS; P4 chart dots [188.0, 483.88, 1075.62, 1371.5], P6 [188.0, 385.25, 582.5, 977.0, 1371.5] — match |
| `run.py` registry | TOTAL 150, rc=0, zero warnings; P3-main ends 2357, P4-main ends 826 — exactly the core's values; P8-keys ends 2488 (bottom 2560) |
| Font minima (PyMuPDF, both PDFs) | [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt, identical print/web; overall min 9.75 pt, 0 spans below |

## 1. Target content byte-identical to the FINAL core — PASS

- Full source diffs `core-zh-tw/content*.py` vs edition `content*.py` read line by line (820 diff lines total). Every change is explanation-layer only: `f.gloss()` strings, exercise note args (4th arg of `.ex()`, incl. P8 key notes and `match_set` 4th-list notes), section heads, bylines, box-title second lines, `instr="Fill in"` → `"Completar"` / `"Match"` → `"Relacionar"`, P7 column paras/expls, error-clinic 3rd elements, sentence-frame text, readers'-corner disclosure (`lcn`), quote glosses + `p. N` → `pág. N`, P8 headings/notes, P1 top strip centre, badge line, footer (`bslib4.py`: only the footer badge string changed). `run.py`/`checks.py`/`export_zhtw_textmd.py` identical; `render.py` differs only in output filenames.
- Unchanged (byte-identical): all article paras, headlines, exercise stems (5th arg), `opts=[...]`, keys, captions + photo credits, box list items, `match_set` lefts/rights, D-passage, MODELO essay (140 chars, verified identical), quotes, editor's example letter (`lt`/`lt2`), `(開放題，範文如下)`.
- Spot-checks on the rendered product: Geminids peak Mon Dec 14 22:00, up to 150/hr, moonset 21:33, max 02:00 Dec 15; Dune 3 Dec 15 (Tue) vs Avengers Dec 16 (Wed); Taipei Marathon Sun Dec 20 06:30, 9,000 full / 19,000 half; German Christmas Market Taoyuan Dec 18–20, 73 stalls, 15 local shops; Monet 57 works / 53 artists, 400/500 NT$; lucky bag 249 NT$, 100,000 bags, draw Feb 19 2027; 31–32 °C, 14 °C threshold, Dec 8 30-year average; LINE deadline Dec 31 23:59. All present and unchanged.

## 2. Explanation layer fully in Spanish — PASS

- No English residue: grep of the edition SVGs for `Fill in`, `Match`, `True or false`, `Practice example`, `Over to you`, `This week`, `Word of the week`, `Quick quiz`, `Headline words`, `Did you get it`, `Work it out`, `By the numbers`, `Three questions`, `Error clinic`, `Sentence frame`, `Readers' corner`, `Phrases of the week`, `Next week`, `Test & keys`, `Answer keys`, `Say it in context`, `Read and answer`, `Language focus`, `Deep read`, `The big quiz` → zero hits (only `Verdadero` from `Verdadero o falso`, Spanish). The `Notes｜` gloss label occurs 18× — same as the core, by design. Remaining Latin is proper nouns / brand names / photo credits, same as core.
- No Chinese residue in explanations except intended taught terms (P7 word columns), exercise keys, and titles — all by design. No Spanish anywhere in target content (articles, stems, options, keys, captions, quotes, essay all byte-identical per §1).

## 3. All 150 exercises — PASS (keys) / see §5 for the one note-wording issue

- Registry parsed from source in source order: 150 registered. Counts: **A2 44 / B1 74 / B2 32**; by page **10 / 18 / 18 / 18 / 18 / 18 / 12 / 38** (printed exercise numbers per page in the SVGs confirm: P1 1–10, P2 11–28, P3 29–46, P4 47–64, P5 65–82, P6 83–100, P7 101–112, P8 113–150); by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1; MCQ key balance A 27 / B 27 / C 25.
- Every printed P8 key (from `p8.py extract`) matches its registered key: **150/150, no mismatches**. The only apparent mismatch is #150, whose registered key is the marker `(開放題，範文如下)` and whose printed key is `✓` — by design (`✓ = el modelo de redacción`), same as the core.
- I read all 150 keys against their stems/options/articles (full registry in scratch `registry-full.txt`). All keys are correct, including #1 B (22:00), #2 C (150/hr), #11 A (31–32 °C), #47 C (Dec 20), #59 C (3 events Dec 19: two basketball games + breakfast run), #71 周杰倫 (unchanged, per instruction), #108 A (Dec 31), #113 A (false — peak is at night, not daytime), #139 C (圓山河濱公園, verified against the D-passage), #150 ✓. Arithmetic verified: 32−17=15, 40+5=45, 500−400=100, 249×2=498, 10×5=50; date gaps 15→16 = 1 day, 16→20 = 4 days, 14→15 = 1 day, 14→20 = 6 days.

## 4. TO-FILL — PASS

- Exactly **1 occurrence** of `TO-FILL` in the SVGs, in `2026-w51-zh-tw-es.text.md`, in the print PDF, and in the web PDF: the P2 weather box `本週天氣　Tiempo（待補）`, gloss `Temperaturas diarias del 14 al 20 de dic.: TO-FILL tras el pronóstico semanal de la CWA.` Boxed, no Dec 14–20 temperatures stated anywhere — none invented (searched both PDFs and the text export).

## 5. Language — 1 ISSUE (see below); otherwise clean

- Spanish throughout the explanation layer is grammatical and fact-accurate, with one exception (the issue below).
- 8 golden sentences verbatim: all 8 quotes byte-identical to the core in source and present in the print PDF text (`雙子座流星雨今晚到極大`, `《沙丘》星期二先上，《復聯》星期三接著來`, `臺北馬拉松星期日早上六點半起跑`, `暖冬還沒走，首波冷氣團還沒來`, `劉德華星期五在紅館開唱`, `莫內《睡蓮》來台北了`, `福袋一袋249元，頭獎是台積電股票`, `先看時間軸，再排一週的行程`), with `pág. N` glosses.
- Investigated and cleared: 主燈 rendered as `el árbol` / `El árbol principal de Taichung` (#39, #127 notes; P3 gloss). Verified against Taichung city reports (Youth Daily News / WalkerLand, Dec 2026): the 17 m 「童話奇想曲」 main lantern at the old Taichung station **is** a giant Christmas tree (火車站前主耶誕樹). `El árbol` is correct — not a defect.

## 6. Layout — PASS

- All 8 cards viewed in full: no overflow, overlap, cut-off text, or occlusion. P1 masthead/top strip/badge/lead/quiz 1–10 clean; P2 weather box + 「你呢？」 Spanish 2 lines inside its box; P3 glosses inside their boxes, exercises end inside the page; P4 glosses clear of the timeline chart, chart dots in place; P5 `福袋小檔　La bolsa de la suerte` title fits, Spanish summary 3 lines inside the box; P6 timeline + exercises 83–100 inside; P7 three columns with one-word heads (Meteoros / Precios / Carreras), error clinic, sentence frame, readers' corner, 8 quotes, VOL.9 preview; P8 sections A–F, writing task + 140-char model essay, keys 1–150 in 4 columns ending inside the page. Consistent with the gates (occlusion 0, boxtitle 0 DEFECT, spill 0 SPILL).

## 7. Gates — PASS (see table above)

## 8. F-MAIL — PASS

- No real reader letter arrived. The editor's example letter is carried over byte-identical (opening `編輯好：`, sign-off `台北小讀者（編輯範例）`, same in core and edition SVGs); only the disclosure note is translated: `Una carta de ejemplo de la redacción, no una carta real. La promesa pasa ahora a VOL.9.` No letter invented.

## Red lines — PASS

- No international politics anywhere in the content. No internal labels/codes/week numbers/`cover`/language-country kickers on reader-facing pages: grep of print PDF, web PDF, and text export for `2026-w51`, `W51`, `w51`, `cover`, `COVER`, `zh-tw`, `SOP`, `proofread`, `lint`, `TODO`, `FIXME`, Ukraine/烏克蘭, war/戰爭, Putin/普京, Israel/以色列, Palestine/巴勒斯坦 → zero hits. (The text export's `# VOL.8 · Traditional Chinese text · Spanish explanations` / `## Page N — …` headings are the established export format, identical in the W50 reference export.)
- ABSTRACT.txt is a single Spanish line with the approved practice framing (`150 ejercicios de A2 a B2, con los temas de la semana como material: …`), no masthead name, no `Lucerna`.
- Print/web text identical as a multiset (pdftotext). The P1 top-strip element ordering artifact is the same artifact as the core's own FINAL print/web pair, not a new defect: edition print delays 香港 to line 16 (after Lucerna/週報) while web keeps it at line 6 with 台灣; core print delays the date line to 18 and `TAIWAN AND HONG KONG` to 20 while web has them at 8/10. Same class, content identical as a multiset in both pairs.

## Issue

### Issue 1 — 複賽 mistranslated as "semifinales" in 3 P8 key notes

- **Locations (all in the P8 answer-key zone, — Página 4 — column; source `content34.py` note args):**
  - #51 (P4 B1 單選, key B 新竹; `content34.py:197`): printed note `51. B – HBL masculina: semifinales del 14 al 20 de dic.`
  - #57 (P4 B1 完成句子, key 新竹; `content34.py:210`): printed note `57. 新竹 – Las semifinales masculinas de la HBL se juegan en Hsinchu.`
  - #64 (P4 B1 配對, key d; `content34.py:231`): printed note `64. d – HBL – semifinales masculinas del 14 al 20 de dic. en Hsinchu.`
- **What is wrong:** the Chinese source is 男子組複賽 (HBL men's second round). The HBL men's stages are 資格賽 → 預賽 → 複賽 → 準決賽 → 總決賽 (official 109HBL秩序冊: 複賽 winners advance to 準決賽; 115學年度 schedule: 男生組複賽 12月14日–12月20日 新竹縣立體育館, while 女生組複賽暨男生組準決賽 is 1月12日–1月17日). 準決賽 is the semifinal; 複賽 is the second round. The notes therefore teach the Spanish reader a wrong fact: that the Dec 14–20 Hsinchu games are the semifinals, when the semifinals are in January. The keys themselves (B / 新竹 / d) are correct; only the notes' wording is wrong. The P4 gloss itself renders it correctly without the word (`HBL en Hsinchu: masculinas del 14 al 20 de dic., femeninas del 19 al 27.`), so the notes are also inconsistent with the gloss.
- **Correct text:**
  - #51: `HBL masculina: segunda ronda del 14 al 20 de dic.`
  - #57: `La segunda ronda masculina de la HBL se juega en Hsinchu.`
  - #64: `HBL — segunda ronda masculina del 14 al 20 de dic. en Hsinchu.`
- **Source:** core `content34.py:197, 210, 231` (Chinese notes: `HBL男子組複賽12月14日到20日在新竹。` / `HBL男子組複賽在新竹開打。` / `男子組複賽12月14日到20日在新竹`); HBL stage structure per the official 109HBL秩序冊 and the 115學年度 schedule (basketball.biji.co).

## Verdict

**Verdict: NOT FINAL — 1 issue.**
