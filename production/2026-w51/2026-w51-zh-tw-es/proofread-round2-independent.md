# Independent proofread round 2 (post-cascade) — 2026-w51-zh-tw-es (2026-12-07)

- **Edition:** zh-tw × es, VOL.8, week 2026-12-14–2026-12-20. Slug `2026-w51-zh-tw-es`.
- **Proofreader:** independent (did not build this edition, did not run the cascade). FULL fresh proofread from scratch on the cascade build — not a check of the fix only, and no conclusion taken from the cascade agent.
- **Product inspected:** print PDF `Lucerna-VOL8-zh-tw-es.pdf` (12,060,939 B, SHA-256 `71521d87325613b86731a788558621294e789a83c53c69e9dd89eb0a5b85645d` — measured by me, matches KIT §5), web PDF `Lucerna-VOL8-zh-tw-es-web.pdf` (2,170,989 B, SHA-256 `aef8efc3abf75009437430038cb38d4daa2885afeb626f282aaeb1bfa7dcd6ed` — measured by me, matches KIT §5), text export `2026-w51-zh-tw-es.text.md` (56,325 B, SHA-256 `3512ca7c7e8213a7acfc14c7291cdc49c468793978dfbcf137170687602e4878` — measured by me, matches KIT §5), 8 SVGs (hashes all match KIT §5, re-verified after my runs) + 8 full-page cards `cards/p1-front.png` … `cards/p8-test.png` (1950×2700; rendered 20:00–20:01 UTC, i.e. the cascade render).
- **Reference:** FINAL core `/home/hatch/workspace/weekly-git/production/2026-w51/core-zh-tw/` (build 7, independent round 4 FINAL, 0 issues); same pair last week `/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-es/` (format reference: H1/ABSTRACT conventions match).
- **Scratch/logs:** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-es-r2-dec07/r2/` (`freeze-baseline.log/.json`, `run.log`, `checks.log`, `freeze-diff.log/.json`, `p8-extract.log/.json`, `p8-compare.log/.json`, `occlusion-selftest.log`, `occlusion.log/.json`, `boxtitle.log`, `spill.log`, `registry-r2.py`, `registry-r2.json`, `registry-edition.json`, `registry-core.json`, `print.txt`, `web.txt`, `print-plain.txt`, `web-plain.txt`, `diff-layout.txt`, `diff-plain.txt`, `monet-br-4x.png`). Note: the parent scratch dir already contained files from the earlier pre-cascade round 2 (same session, persistent); all gates below were re-run by me into the fresh `r2/` subdir — no pre-existing log was relied on.
- **Note on the file this overwrites:** the previous `proofread-round2-independent.md` in this directory was the PRE-cascade round 2 (it inspects the old PDFs: print 12,058,440 B, SHA `618d063b…`). This report replaces it with the post-cascade verification.
- **Method:** verified on the rendered product, not on builder claims. Re-ran every gate myself with the shared tools (venv python only); re-checked both cascade fixes against fresh web sources; parsed the full 150-exercise registry from source with my own AST script (source order, match_set expanded) and compared every printed P8 key against it; read all 150 keys against stems/options/articles; viewed all 8 cards in full. `run.py` was run ONLY inside the freeze scratch copy — never in the edition dir; shipped SVG hashes verified unchanged after my runs (identical to KIT §5).

## Gates re-run (all by me, 2026-12-07)

| Gate | Result |
|---|---|
| `run.py` (freeze scratch copy) | **TOTAL 150**, rc=0, 0 FLOW OVERFLOW / HEAD TOO WIDE; A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1; P3-main ends 2357, P5-main 2259, P8-keys flow 2516 (bottom 2560) |
| `freeze.py baseline` (edition build dir, scratch copy) | **8/8 SVGs byte-identical**, rc=0; shipped SVGs unchanged by the run |
| `freeze.py diff` vs core | rc=0; added CJK **34 chars total** (only 西班牙語 furniture: p1 ×8, p2–p6 ×4, p7 ×3, p8 ×3); added Latin 518 strings (the translated explanation layer, expected) |
| `checks.py` (edition) | **CHECKS PASS**; SIMP_ONLY_HITS []; 8 golden sentences 2× each; P4 chart dots [188.0, 483.88, 1075.62, 1371.5], P6 [188.0, 385.25, 582.5, 977.0, 1371.5] — match |
| `p8.py extract --total 150` | **150/150 noted** |
| `p8.py compare` vs core | **CLEAN**, missing [] extra 0 keydiff [] |
| `occlusion_audit.py` (+ `--core`) | selftest OK (6 classes fired, clean controls silent); **0 flags; 0 NEW vs core** |
| `boxtitle_check.py` | 49 titles, 743 body lines, **0 DEFECT, 0 OBSERVE**, 0 marginal |
| `spill_sweep.py` | 42 boxes, 158 candidates, **0 SPILL**, 158 OBSERVE |
| Font minima (PyMuPDF, both PDFs) | [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt, identical print/web; overall min 9.75 pt, **0 spans below 9.75 pt** |
| P8 last baseline (SVG text nodes, NOT flow cursor) | last key-note baseline **y = 2543.28 < 2560** (the #37 note row; max non-footer text y = 2543.28; y = 2624 rows are the footer band, by design) |
| TO-FILL | **×1** in SVGs (P2 only), ×1 in text export, ×1 in print PDF, ×1 in web PDF |

## 0. Cascade fix (a) — P5 three dates — VERIFIED from fresh sources, all 7 spots

Fresh sources checked by me today (not taken from the cascade log):

- **Bocchi 展 11月13日起:** Klook official listing "Dates: November 13, 2026 to December 13, 2026", Location: SOGO Kai Tak Store The Twins – 9/F (klook.com/activity/243263); The Beat Asia corroborates Nov 13–Dec 13, 2026, SOGO Kai Tak. The old 12月4日 was DoReMi's start, mis-copied.
- **張國榮「風華70・設計共鳴」展到 2027年1月4日:** HKDI official news 30.10.2026, "'Leslie・Grace at 70 Exhibition' Extended Until 4 January 2027", opening hours 12 September 2026 to 4 January 2027 (hkdi.edu.hk news_id=913).
- **萊爾富福袋 12月9日開賣:** WalkerLand 2026-12-04 (萊爾富-provided): 「於2026年12月9日起在全台門市開賣」「活動期間：2026年12月9日至2027年2月14日」「序號最後登錄時間：2027年2月17日23:59止」; 工商時報 + blocktempo corroborate Dec 9 / Feb 14 / Feb 17. 249元 / 限量10萬袋 / 頭獎台積電股票1張（2名）/ 10股（300名） all match the edition.
- **2月19日開獎 (untouched, must stay):** the Hi-Life official event page (hilife.com.tw, eventid=27redpacket) is image-based — its text layer carries no draw date, and the WalkerLand/myhousing text I could reach states Dec 9 / Feb 14 / Feb 17 only. I could therefore NOT re-confirm "Feb 19" from a reachable text source. It is inherited unchanged from the FINAL core (registry vs core: 0 diffs; ex. 76 key `2月19日` untouched by the cascade) and is consistent with the activity window (registration closes Feb 17, draw follows). This is a limit of my re-verification, NOT a finding — nothing in the edition contradicts it, and the task brief cites the official activity image for it.

All 7 spots in the edition carry the new dates (verified in source, joined SVG text, text export, print PDF and web PDF, and seen on the rendered P5 card):

| # | Where | New text (verified) |
|---|---|---|
| a1 | `content56.py:28` para | 《孤獨搖滾！》動畫展**11月13日**起在啟德雙子匯。 |
| a1 | `content56.py:30` gloss | «Bocchi the Rock!» **desde el 13 de nov.** en Kai Tak. |
| a1 | `content56.py:114` 動漫展小檔 | 孤獨搖滾：**11月13日**起，啟德雙子匯 |
| a2 | `content56.py:29` para | 張國榮紀念展「風華70・設計共鳴」展到**2027年1月4日**。 |
| a3 | `content56.py:32` para | 萊爾富2027羊年福袋**12月9日**開賣 |
| a3 | `content56.py:34` gloss | Las bolsas de la suerte 2027 de Hi-Life **salen a la venta el 9 de dic.** |
| a3 | `content56.py:123` 福袋小檔 | 開賣：**12月9日**，一袋249元 |

- **Old dates 0 residual** (sources, joined SVG text, joined text export, print + web PDF text): 「孤獨搖滾！」動畫展12月4日起 ×0; 展到12月13日 ×0; 福袋12月1日開賣 ×0; `真跡正在富邦美術館展出` ×0. The only `el 1 de dic.` occurrences (×2, both PDFs) are the Health Coins gloss `desde el 1 de dic.` — correct and untouched (Health Coins redemption starts Dec 1).
- **Untouched correct dates confirmed present:** DoReMi 展 12月4日起 (para + gloss `desde el 4 de dic. en el mismo lugar` + 動漫展小檔); 工展會 12月12日到2027年1月4日 (para + 小檔); 大館聖誕樹 12月1日到2027年1月3日; 序號登錄 12月9日到2027年2月17日, 2027年2月19日開獎 (para + ex. 76 key `2月19日` + 福袋小檔「開獎：2027年2月19日」+ Spanish summary `Sorteo: 19 de feb. de 2027`).
- **No exercise key depends on the three changed dates:** grep-verified — P5 keys cover Wrapped dates (12月2–3日), 藍莓 likes, Frieren location, 工展會門票 10元, 福袋 price 249 / 頭獎 TSMC, fill-ins 周杰倫/窮/芙莉蓮/900/249/2月19日（開獎日，不變）; the match set carries no Bocchi/Leslie/福袋開賣 date.

## 0b. Cascade fix (b) — P3 Monet caption — VERIFIED from fresh sources + 4× image check

Fresh sources checked by me today:

- **Pictured canvas = Art Institute of Chicago *Water Lilies*, 1906:** AIC record (artic.edu/artworks/16568): 1906, oil on canvas, **89.9 × 94.1 cm**, ref **1933.1157**, "Inscribed lower right: Claude Monet 1906", CC0 Public Domain, on view Gallery 243; "Clusters of water lilies at bottom left and top right frame a watery path" matches the pictured image.
- **Exhibited work = Toledo Museum of Art *Water Lilies*, c. 1922:** Toledo eMuseum (emuseum.toledomuseum.org/objects/54776): about 1922, **200.7 × 213.4 cm**, object **1981.54**, status "On Loan"; Fubon show "A Century of Modern Art: Monet to Matisse" **Dec 12, 2026 – Apr 13, 2027**, 57 works by 53 artists (travel.taipei official listing; anthology-art.org).
- **Signature check (4×):** `assets/monet.jpg` (1000×961) bottom-right quadrant upscaled 4× (`r2/monet-br-4x.png`, viewed by me): the inscription reads clearly **"Claude Monet 1906"** in reddish-brown script at lower right — consistent with the AIC record, and with a 1906 near-square canvas, not the 2 m+ Toledo version.
- **New caption in place** (source `content34.py:96-97`, SVG, text export, both PDFs, seen on the P3 card under the image): 「莫內《睡蓮》，1906年，美國芝加哥藝術學院藏。圖中這幅並非富邦美術館展出的版本。」/ "Claude Monet, Water Lilies (1906), Art Institute of Chicago — Public domain (Wikimedia Commons)".
- **Old sentence 0 residual:** 「真跡正在富邦美術館展出」×0 in sources, joined SVG text, text export, print PDF and web PDF (FIX-LOG.md's own historical quotation is the only occurrence in the directory, as expected).
- **Ex. 66 note — naming clarification:** the note the task calls "ex.66" is the exercise whose source is `content34.py:66` — exercise **#37** (B1 完成句子, key 睡蓮, stem 莫內《___》來台北了。), note «Nenúfares» de Monet se expone en el Museo Fubon. It is retained verbatim (registry vs core: 0 diffs) and is still TRUE: it refers to the Toledo *Water Lilies* (c. 1922), which IS exhibited at Fubon Dec 12, 2026 – Apr 13, 2027 — a different painting from the pictured AIC canvas. The printed P8 key row reads `37. 睡蓮 — «Nenúfares» de Monet se expone en el Museo Fubon.` The P3 article itself is also unaffected and true: 富邦美術館12月12日開展《現代藝術百年：莫內到馬諦斯——托雷多美術館珍藏展II》，展期到2027年4月13日，57件真跡、53位藝術家。

## 0c. Round-1 fix — HOLDS

- `semifinales` = **0** in `content34.py`, in `svg/p8-test.svg`, in the text export, in the print PDF text, and in the web PDF text.
- `segunda ronda` = **3×** in each of the same five places: #51 `HBL masculina: segunda ronda del 14 al 20 de dic.`, #57 `La segunda ronda masculina de la HBL se juega en Hsinchu.`, #64 `HBL — segunda ronda masculina del 14 al 20 de dic. en Hsinchu.` — keys B / 新竹 / d unchanged and correct. (Re-verified from the HBL 115學年度 schedule structure in the pre-cascade round 2; the men's 複賽 is Dec 14–20 in Hsinchu and the 準決賽/semifinal is in January, so "segunda ronda" is right.)

## 1. Target content byte-identical to the FINAL core (except the two cascade fixes) — PASS

- My own AST registry comparison (edition vs core, all 150 items): **0 diffs** in level/type/key/stem. The only source-level deltas vs the core are the explanation layer (Spanish glosses/notes/heads/bylines/box second lines, `instr="Completar"`/`"Relacionar"`, P7 columns, error-clinic, sentence frame, readers'-corner disclosure, quote glosses + `pág. N`, P8 headings/notes, P1 top strip centre, badge line, footer) plus the two cascade fixes above.
- `freeze.py diff` vs core: added CJK is only 西班牙語 (34 chars); added Latin 518 strings are the translated explanation layer. No Spanish anywhere in target content; no Chinese residue in explanations except intended taught terms, exercise keys and titles.
- No English residue in the explanation layer (grep of SVGs + PDFs + text export for `Fill in`, `Match`, `True or false`, `Test & keys`, `Answer keys`, weekday names, etc. → zero hits). Spanish furniture present throughout (band heads PORTADA/Vida/Cultura/Deporte/Jóvenes/Lectura a fondo/Lengua/Test y respuestas; box titles; P8 keys header; footers; badge line; top strip `TAIWÁN Y HONG KONG`).
- Spot-checks on the rendered product: Geminids peak Mon Dec 14 22:00, up to 150/hr, moonset 21:33, max 02:00 Dec 15; Dune 3 Dec 15 (Tue) vs Avengers Dec 16 (Wed); Taipei Marathon Sun Dec 20 06:30, 9,000 full / 19,000 half; German Christmas Market Taoyuan Dec 18–20, 73 stalls, 15 local shops; Monet 57 works / 53 artists, 400/500 NT$; lucky bag 249 NT$, 100,000 bags, draw Feb 19 2027; 31–32 °C, 14 °C threshold, Dec 8 30-year average; LINE deadline Dec 31 23:59. All present and unchanged.
- Weekdays re-checked with `date -d` (Asia/Taipei): Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 30 Wed, Dec 31 Thu. All weekday claims check out (《沙丘》星期二先上 Dec 15, 《復聯》星期三接著來 Dec 16, 臺北馬拉松星期日早上六點半起跑 Dec 20, 劉德華星期五在紅館開唱 Dec 18, 12月30日（週三）50嵐漲價, 12月31日（週四）LINE deadline).
- 8 golden sentences verbatim: all 8 present in the print PDF text with `pág. N` glosses.

## 2. All 150 exercises — PASS

- Registry parsed from source by my own AST script (source order, match_set expanded): 150 registered; A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1; MCQ key balance A 27 / B 27 / C 25.
- Every printed P8 key (from `p8.py extract`) matches its registered key: **150/150, no mismatches**. The only apparent mismatch is #150, whose registered key is the marker `(開放題，範文如下)` and whose printed key is `✓` — by design (`✓ = el modelo de redacción`), same as the core. `p8.py compare` vs core is CLEAN with keydiff [].
- I read all 150 keys against their stems/options/articles (registry in `r2/registry-edition.json`). All correct, including the option-level checks I re-ran explicitly: #31 C 《沙丘》 (IMAX to Dune), #32 A 57件, #33 B 20場, #34 C 12月14日 (Taichung carnival), #47 C 12月20日, #48 A 06:30, #49 B 2.8萬人, #50 C 4勝0敗, #51 B 新竹, #52 A 啟德體藝館, #59 C 3場, #65 A 12月2日到3日, #66 B 超過6萬人, #67 C 旺角創興廣場, #68 B 10元, #69 A 249元, #70 C 台積電股票1張, #83 A 流星雨極大 (earliest of the three options), #85 C 馬拉松 (latest), #86 A 6天, #87 B 31到32度, #88 C 14度以下, #89 A 12月8日, #90 B 三分之一, #91 C 七股、學甲, #92 A 先看時間軸, #102 A 小行星3200法厄同, #104 C 不用，肉眼就能看, #108 A 12月31日, #109 C 上午6點半, #111 B 9,000人, #125 C 上午6:30, #126 C 6天, #127 C 17公尺, #128 B 三分之一; arithmetic verified: 32−17=15, 40+5=45, 500−400=100, 249×2=498, 10×5=50; date gaps 15→16 = 1 day, 16→20 = 4 days, 14→15 = 1 day, 14→20 = 6 days. Core fixes #114 A (福袋231元 is false — 249元) and #134 20 (marathon Dec 20) both present and correct in print.

## 3. TO-FILL — PASS

- Exactly **1 occurrence** of `TO-FILL` in the SVGs, in `2026-w51-zh-tw-es.text.md`, in the print PDF, and in the web PDF: the P2 weather box `本週天氣 Tiempo（待補）`, gloss `Temperaturas diarias del 14 al 20 de dic.: TO-FILL tras el pronóstico semanal de la CWA.` Boxed, no Dec 14–20 temperatures stated anywhere — none invented (the only °C figures are the early-Dec 31–32 °C and the 14 °C threshold, both from the core).

## 4. Layout — PASS

- All 8 cards viewed in full by me: no overflow, overlap, cut-off text, or occlusion. P1 masthead/top strip/badge/lead/quiz 1–10 clean; P2 weather box + 「你呢？」 Spanish 2 lines inside its box; P3 new Monet caption under the image, glosses inside their boxes, exercises end inside the page; P4 glosses clear of the timeline chart, chart dots in place; P5 all three new dates in the articles, both Spanish glosses and both small files, Spanish summary 3 lines inside the 福袋 box; P6 timeline + exercises 83–100 inside; P7 three columns with one-word heads (Meteoros / Precios / Carreras), error clinic, sentence frame, readers' corner, 8 quotes, VOL.9 preview; P8 sections A–F, writing task + 140-char model essay, keys 1–150 in 4 columns ending inside the page with the footer clear. Consistent with the gates (occlusion 0, boxtitle 0 DEFECT, spill 0 SPILL). (Multi-column flow continuations such as P2 "月、茶湯會11月…" and P3 "出。香港演唱會市場…" are the same sentence flow as in the FINAL core, not defects.)

## 5. F-MAIL — PASS

- No real reader letter arrived. The editor's example letter is carried over byte-identical (opening `編輯好：`, sign-off `台北小讀者（編輯範例）`, same in core and edition SVGs); only the disclosure note is translated: `Una carta de ejemplo de la redacción, no una carta real. La promesa pasa ahora a VOL.9.` No letter invented.

## 6. Print/web text adjudication — CONFIRMED pre-existing, out of scope (independent re-verification)

The cascade agent's claim was re-checked by me from scratch, and it holds exactly:

- `pdftotext -layout`: my new print/web pair differs in **exactly ONE line** — line 7, P1: the masthead wordmark "Lucerna" sits one `-layout` column further right in the web PDF (subset-font metrics) than in print. Pages P2–P8 are **byte-identical** between print and web; whitespace-stripped whole-document text is identical (27,533 chars); character content and order are identical on all 8 pages.
- **P1 SVG is byte-identical before/after the cascade** (`ef88ff01a4e8752c…`, cascade `svg-before.txt` vs my fresh hash). Only p3/p5 changed; the other 6 SVGs are unchanged vs pre-cascade.
- **Proof it predates the cascade:** the cascade's rebuilt pre-cascade web PDF (`old-web.txt`, 2,168,031 B — the exact pre-cascade size) has the same line-7 spacing as the new web PDF; the old-vs-new web diff (66 lines) is confined to P3/P5 — the intended caption/date changes plus same-class single-column spacing shifts from the regenerated subset fonts. My own new print text is byte-identical to the cascade's `print.txt` (rc=0).
- **Plain mode:** my plain diff is `6a7,8 / 11a14 / 16,17d18` — only the KIT-documented P1 top-strip reorder (香港 line 7 vs 17 + blank lines) — and it is **byte-identical to the pre-cascade plain diff** (round-1 scratch `print.txt`/`web.txt`, pre-cascade pair). Since the new plain diff touches only P1 and the P1 SVG is byte-identical pre/post cascade, this follows necessarily.
- No action: fixing the one `-layout` column would mean touching P1 or the shared `webpdf.py`/font pipeline — out of scope for this cascade, as adjudicated.

## Red lines — PASS

- No international politics anywhere in the content. No internal labels/codes/week numbers/`cover`/language-country kickers on reader-facing pages: grep of print PDF, web PDF, and text export for `2026-w51`, `W51`, `w51`, `cover`, `COVER`, `zh-tw`, `SOP`, `proofread`, `lint`, `TODO`, `FIXME`, 烏克蘭/Ukraine, 戰爭, 普京/Putin, 以色列/Israel, 巴勒斯坦/Palestine → zero hits. (The text export's `# VOL.8 · Traditional Chinese text · Spanish explanations` / `## Page N — …` headings are the established export format, identical in the W50 reference export; W50 H1 is `# VOL.7 · Traditional Chinese text · Spanish explanations`.)
- Title free of the masthead name: P1 edition line is `繁體中文週報 VOL.8 流星雨 雙片對決 馬拉松`.
- ABSTRACT.txt is a single Spanish line with the approved practice framing (`150 ejercicios de A2 a B2, con los temas de la semana como material: …`), no masthead name, no `Lucerna`.

## Process note (transparency, no effect on the verdict)

- I ran `run.py` ONLY inside the freeze scratch copy, never in the edition dir; shipped SVG hashes before/after my runs are identical to KIT §5. No edition file was edited by me (this report file is the only write into the edition dir, as tasked); no commit, no push, no render lock claimed.
- Verification limit (stated in §0a, not a finding): the Feb 19, 2027 draw date could not be re-confirmed from a reachable text source — the Hi-Life official page is image-based and the secondary text sources state Dec 9 / Feb 14 / Feb 17 only. It is inherited unchanged from the FINAL core and consistent with the activity window.

## Verdict

**Verdict: FINAL — 0 issues.**
