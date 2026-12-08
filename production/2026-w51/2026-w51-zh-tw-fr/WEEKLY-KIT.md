# WEEKLY KIT — 2026-w51-zh-tw-fr (VOL.8, Dec 14–20, 2026)

Fan-out edition: target Traditional Chinese (zh-tw) × reader native French (fr).
Built from the FINAL zh-tw core (`production/2026-w51/core-zh-tw/`, proofread
round 6 (independent) Verdict FINAL, 0 issues, build 9). Do NOT commit or push from this directory;
insert/publish is the coordinator's step.

## Sources

- Core: `production/2026-w51/core-zh-tw/` — build-9 PDFs (print 12,312,748 B,
  SHA-256 `342d2ec75cdae854e5adb105bc5d2382da3b16f2e97ca4967602711556460ae5`;
  web 2,417,625 B, SHA-256 `8f5967aca8a47376e22525fe6fae22db0dd0bfd4b076eeb784c014d6954c4df8`).
- SOP: `hidden_files/w51/SOP-2026-w51.md`.
- Reference (read-only): W50 fan-out `production/2026-w50/2026-w50-zh-tw-fr/`
  (its WEEKLY-KIT.md, content\*.py, proofread-round\*.md).

## Translation rule (fan-out)

Translate ONLY the explanation layer into French. The Traditional Chinese
target content — articles, headlines, quotes, model text, all facts and
figures, exercise stems, keys, answers — is byte-identical to the core:
same stories, same 150 exercises, same keys, same answers.

Translated: masthead badge line, section-band English subtitles, bylines,
`f.gloss(...)` explanations, box-title English second parts, exercise-head
titles, `instr=` labels, exercise notes (4th arg of `ex()`), `match_set`
notes, the practice-example box, grey `p.para` explanation lines, the P7
language columns (teaching paras, heads, error-clinic notes, sentence
frame, readers'-corner disclosure, quotes-of-the-week glosses, VOL.9
preview), the P8 keys header / writing note / right note, the `bslib4.py`
footer, and the render filenames.

Kept as in W50 fr: box titles `Meteor file` → `Fiche météores`,
`This week` → `Cette semaine`, `Word of the week` → `Mot de la semaine`,
`This week's facts` → `Faits de la semaine`, `Weather` → `Météo`,
`Games` → `Matches`, `Results` → `Résultats`, `By the numbers` →
`En chiffres`, `Three questions` → `Trois questions`, `Film file` →
`Fiche films`, `Monet file` → `Fiche Monet`, `Concert file` →
`Fiche concerts`, `Wrapped file` → `Fiche Wrapped`, `Anime file` →
`Fiche anime`, `Lucky-bag file` → `Fiche lucky bag`, `Marathon file` →
`Fiche marathon`. Heads: `Quick quiz` → `Quiz éclair`, `Headline words`
→ `Mots des titres`, `Did you get it?` → `Tu as compris ?`, `Fill in` →
`Compléter`, `Work it out` → `Calcule`, `Read the chart`/`Read the timeline`
→ `Lire le graphique`/`Lire la frise`, `Deep-read quiz` → `Quiz de lecture`,
`True or false` → `Vrai ou faux`, `The big quiz` → `Le grand quiz`,
`Read and answer` → `Lire et répondre`, `Say it in context` →
`Dire dans le contexte`, `Writing` → `Écrire`. Bands: `Life` → `Vie`,
`Youth` → `Jeunesse`, `Deep read` → `Lecture approfondie`,
`Language focus` → `Langue`, `Test & keys` → `Test & corrigé`;
`Culture` and `Sport` stay English, per W50 fr. Badge line:
`繁體中文正文　法語講解 — Texte en chinois traditionnel avec explications
en français, pour les lecteurs francophones`. Footer:
`繁體中文正文　法語講解`, `Page {n} sur {total}`.

Team names: 富邦勇士 → Fubon Braves; 戰神 → Mars (Taipei Mars);
領航猿 → Pilots; 獵鷹 → GhostHawks; 特攻 → DEA; 國王 → Kings;
海神 → Aquas; 攻城獅 → Lioneers; 洋基工程 → Yankee Engineering.
People: 劉德華 → Andy Lau; 張杰 → Jason Zhang (not Jay Chou);
陳奕迅 → Eason Chan; 周杰倫 → Jay Chou; 劉若英 → Rene Liu;
盧廣仲 → Crowd Lu; 玖壹壹 → Nine One One. 萊爾富 → Hi-Life.
工展會 kept as 工展會 with the gloss "La foire de l'industrie (工展會)".

English kept inside target content on purpose: the concert title
`About Life` (Andy Lau tour), `IMAX`, `INFINITY VISION`, `WTT`, `TPBL`,
`HBL`, `LINE`, `Spotify Wrapped`, `YouTube Recap`, `Frieren`, `Bocchi`,
`DoReMi`, `ETtoday`, `MrBeast`, `50嵐` (brand), and the band words
`Culture`/`Sport` (W50 precedent).

## Carried over unchanged

- Ex. 71 key stays 周杰倫 (core round-3 proofreader ruled the MrBeast
  ambiguity NOT a defect; key unchanged).
- P2 weather box stays TO-FILL exactly as in the core (CWA 1-week forecast
  not out until ~Dec 13; no Dec 14–20 temperature stated anywhere).
- F-MAIL: the core prints the editor's example letter + disclosure (no real
  letter arrived). Carried over in French framing; no reader letter invented.
- P2 weather box 480→506 px and P4 games box 932→958 px (boxes below
  shifted +26 px), W50 precedent for French paras wrapping one line longer.

## Build

`run.py` build 8 (Hi-Life 10-share mechanism split, cascade of core build 10;
build 7 was Hi-Life re-verification + spoonbill fraction; builds 1–6 see
below). Registry: TOTAL 150; by level
A2 44 / B1 74 / B2 32; by page P1 10, P2 18, P3 18, P4 18, P5 18, P6 18,
P7 12, P8 38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 /
寫作 1. MCQ key balance A 21 / B 19 / C 27 (單選 ex() calls; two B→C moves,
ex. 90 + ex. 128, matching the core; recount from the live registry in build
8 — unchanged, no key moved; 單選+完形 A 27 / B 25 / C 27, matching the
core build-9 KIT figure). All flows end at the core's exact values except
P5-main, which has always run longer than the core's (French glosses: core
build 10 P5-main ends 1763, this edition 2507; build 7 already ended 2259 —
the KIT's earlier "P5-main 2259 = core value" line was wrong) — P5-main
2259 → 2507 in build 8 from the para (+2 lines) + gloss (+1 line) growth
and the column reflow it triggers; P3-main 2357, P4-main 826, P7-b1 1383,
P8-keys 2272 unchanged; zero FLOW OVERFLOW / HEAD TOO WIDE.
P8 last content baseline MEASURED (not flow cursor): print-PDF span origin
y = 1906.62 pt (2542.2 px in SVG, agreeing); footer spans at 1968.00 pt;
gap 61.38 pt — no footer intrusion. (Build 8 re-measured identical:
last content span origin 1906.62 pt, footer spans 1968.00 pt, gap 61.38 pt.)

PDFs (rendered under the shared render lock, `tools/render.lock.d`).
Render note: the 14:00 UTC runtime restart killed the zh-tw-de builder
while it held the lock (claimed 13:59:59Z, holder pid dead); the lock
went stale and blocked all renders until ~14:30, when it was cleared
per the coordinator's stale rule (>30 min old + pid dead). This
edition's render driver waited through the stale period (never touching
another holder's lock), acquired the lock 15:44:26Z and released it
15:48:50Z after render.py RC=0, webpdf.py RC=0, export RC=0.
Cascade build-5 render: first attempt interrupted by a runtime service
restart (~07:47Z, lock claimed 07:47:51Z but run.py never started —
SVG hashes verified unchanged afterwards); re-claimed the lock
07:48:52Z, released ~08:01Z after run.py RC=0, render.py RC=0,
webpdf.py RC=0, export RC=0. Only p3-culture.svg and p5-youth.svg
changed vs build 4
(p3 `93135368e88f3118fcd21f49d3591d496c2be3afa6b9b462f248b0be0a50baca` →
`ebd5a7b49aa03891917045033514b04ef57a1b47585f69cbc8639cbc851b3be7`;
p5 `9a750358776cde7fc4358b2a71fea9dc747091bf0f4e1f42ad85cba69e25915b` →
`fd7365b015265b342b44517534763837c20cc4006375f8923464abeb2c642e5f`).
Build-6 render: lock contended (ko, then es-de, then es-pt holders);
claimed 09:21:07Z by the live render shell (pid 47736, owner.txt
naming that pid), released 09:31:21Z after run.py RC=0, render.py
RC=0, webpdf.py RC=0, export RC=0. Free memory 963 MB at claim
(≥500 MB gate). One earlier claim attempt by a short-lived shell
(09:14:00Z, pid 32404) was superseded 1 s later by another agent's
claim; the build-6 driver therefore claims with a long-lived shell
whose pid stays alive for the whole render (script
`scratch-cascade-zh-tw-fr-dec08/build6-render.sh`). Only
p5-youth.svg and p7-lang.svg changed vs build 5
(p5 `fd7365b015265b342b44517534763837c20cc4006375f8923464abeb2c642e5f` →
`23c6385f68078ccdc96d45e22724bed7634cd433a8b18bbeab456b0a6ff7df29`;
p7 `4a656565137c6d85d60965a9627876f4a4eba7ce08c4dc419c98b3fb11b559a5` →
`5ca08cfb4cdb5491133e6f1bc645be3e75b88c71f5de671c0dfdb13abaee32d8`);
all other 6 SVGs byte-identical.
Build-7 render: lock contended (es-ko, then zh-tw-it, zh-tw-nl, zh-tw-ko
holders in sequence); claimed 11:44:16Z by the live render shell
(pid 60269, owner.txt naming that pid), released 11:47:46Z after run.py
RC=0, render.py RC=0, webpdf.py RC=0, export RC=0. Free memory 1410 MB
at claim (≥500 MB gate). Only p5-youth.svg, p6-deep.svg and p8-test.svg
changed vs build 6
(p5 `23c6385f68078ccdc96d45e22724bed7634cd433a8b18bbeab456b0a6ff7df29` →
`244090e8e238fec7de043ebe4dad3773c73909fe0fa34a36a4a7f0478870bcd2`;
p6 `b037f998784b8b2f1ba7085885c1f7994accad78a43c5fbf1df142da6bb653a6` →
`ddec7c9cd68d6e50c707446414bbde28123c6506bed0d61642f59d9e5fb898c5`;
p8 `8d8d9ffb69fd5f658a1a300ca7a5b565ca957a7d945a01b3dc73bb69f70254cd` →
`fccc53358ef147027b799675e4a767d42477d7a8f783299081a70d45b34de077`);
all other 5 SVGs byte-identical (p7 unchanged — 冬至 already 12月22日).
Build-8 render: lock contended (zh-tw-pt, then zh-tw-es holders in
sequence; each checked alive, none touched); claimed 13:02:56Z by the live
render shell (pid 42657, owner.txt naming that pid, agent
fix-zh-tw-fr-10share-dec08-build8), released 13:04:12Z after run.py RC=0,
render.py RC=0, webpdf.py RC=0, export RC=0. Free memory 1076 MB at claim
(≥500 MB gate). Driver:
`scratch-fix-zh-tw-fr-10share-dec08/build8-render.sh` (long-lived shell,
5 s foreground poll). Only p5-youth.svg changed vs build 7
(p5 `244090e8e238fec7de043ebe4dad3773c73909fe0fa34a36a4a7f0478870bcd2` →
`a2c8bb0569b5225eb4090726989ed74c7a1a50f77125e4cbfa49db78b761b45e`);
all other 7 SVGs byte-identical.

- Print: `Lucerna-VOL8-zh-tw-fr.pdf` — 12,060,436 B,
  SHA-256 `9ccc6662f7b4e76b26c19dcac38769f5f76270646af2198886809a4bbb1ea691`
- Web: `Lucerna-VOL8-zh-tw-fr-web.pdf` — 2,174,261 B,
  SHA-256 `b8641c6e50a0fb866691cdd3d17b1b3c478898552458bedcd6d8e13e67711151`
- Text export: `2026-w51-zh-tw-fr.text.md` — 55,995 B,
  SHA-256 `6430f79c0de0ca1ad9143ab97c1f3193addc28084a2e6e7f519c1f2462aeef4f`
  (via `export_zhtw_textmd.py svg 2026-w51-zh-tw-fr.text.md "VOL.8 ·
  Traditional Chinese text · French explanations"`)
- ABSTRACT.txt unchanged (307 B,
  SHA-256 `ddb30e443f369881ebd92092cdf7c26803c3a6de1e59b9edc2e15fd595529048`).
- Build-7 SHAs (superseded, kept in `FIX-LOG.md` build-7 addendum):
  print `5d840d6a7ce766438a79f9ab5d231a6f9c6490ac3f387cb0634591bd4335b07f`
  (12,058,774 B), web
  `c71e7a5d3004837e66057d665286b83243babf1272a4ccc82fc0b145348fec91`
  (2,170,860 B), text
  `5f4087cde190378c55f6c7b5da95ecdce3b0c8f1dddb7f75a1b49e14af847643`
  (55,742 B).
- Build-5 SHAs (superseded, kept in `FIX-LOG.md` cascade section):
  print `272420099bbe9840ff1d79371cc7a3d5d9856f32b416145f670934a72716df17`
  (12,058,803 B), web
  `6da43aacd3bc65e1c691ec65bc0b9597a2b763a22c9ce702f803d744981ca390`
  (2,170,878 B), text
  `1e6b940650169d6dd435d3fa3e0497f40fb6ec9f093a073368d001aac6a59e8d`
  (55,742 B).

## Gates (final build 8, all run with `tools/venv/bin/python`)

- `run.py`: RC=0, zero warnings, TOTAL 150. P5-main ends col 2/2 y=2507
  (bottom 2560); all other flows at build-7 values.
- `checks.py`: CHECKS PASS — 8 quotes exactly 2×, SIMP_ONLY_HITS [],
  chart dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`,
  P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`).
- `freeze.py baseline`: 8/8 SVGs byte-identical on re-run (core build-10 p5
  `db78c2ecc31f9375` reproduced; core SVGs re-hashed unchanged afterwards).
- `freeze.py diff --strict-cjk` vs core build 10: RC=1, adjudicated PASS —
  added CJK = 16, all 法/語 (the `法語講解` badge + footer on every page,
  same as builds 4–7); added Latin 495 (+1 vs build 7, gloss rewrap). No
  Chinese target text changed beyond the intended split (para + fiche lines
  byte-identical to core build 10, verified by grep + no-space-concat counts).
- `p8.py extract --total 150`: 150/150 noted.
- `p8.py compare` vs core build 10: CLEAN, missing=[] extra_count=0
  uncertain=[] keydiff=[] — all 150 printed keys identical to the core
  (ex. 70 C / 76 2月19日 / 90 C / 97 四分之一 / 128 C).
- `occlusion_audit.py`: 0 flags (selftest OK).
- `boxtitle_check.py`: 49 titles, 755 body lines, 0 DEFECT, 0 OBSERVE
  (body lines 748 → 755 from the longer para/gloss/fiche lines).
- `spill_sweep.py`: 42 boxes, 161 candidates, 0 SPILL, 161 OBSERVE
  (build 7's 159 plus 2 reflow shifts of the same adjudicated class:
  next-section headers, side neighbours, photo credits — adjudicated
  non-spill by the tool's font-size/gap test; diff vs build 7 shows only
  y-shifts).
- D2 eaten-space scan (v2, adapted from the zh-tw-it D2 script):
  print/web PDFs 1362 small-gap (<2 pt) Latin–CJK adjacencies each,
  identical sets; 0 SPACE — no space-intended junction eaten (build 7:
  1353; +9 from the new para/gloss/fiche junctions, all NOSPACE/UNMATCHED).
  Same verdict profile as the core (0 SPACE). Clean.
- Print-vs-web `pdftotext`: raw sorted-multiset diff is exactly 1 extra
  blank line in the web text (1203 vs 1202 blank lines — masthead
  reading-order artifact, same as builds 4–7); `-layout` sorted
  multisets byte-identical (RC=0).

## Fix rounds (before render)

1. **Overflow (build 1 → build 2).** French glosses/paras/notes ran longer
   than Chinese: P3-main +589 px, P4-main +454 px, P7-b1 +249 px,
   P8-keys +317 px; two P7 heads too wide. Fix: rewrote the P3/P4 glosses
   tersely to match the Chinese line count exactly (measured with
   `bslib4.wrap` at the gloss-box inner width), tightened the P7 B1 column
   paras to the Chinese line counts, shortened the two P7 heads
   (`Mots des météores` → `Mots météores`, `Mots des prix` → `Mots prix`),
   and shortened 32 two-line P8 key notes to one line each. Result:
   every flow ends at the core's exact value.
2. **Spill (build 2 → build 3).** `spill_sweep` 3 SPILL: the P2/P4
   「你呢？」 grey paras (3 lines + 3-line serif para) spilled 14.8 px
   below their 250 px boxes; the P2 weather-box ABOVE flag was a knock-on
   of the same spill. Fix: compressed both French grey paras to 2 lines
   (W50 precedent). Result: 0 SPILL.
3. **Bands (build 3 → build 4).** Text-layer proof caught three section-band
   first args never translated (`Life`, `Youth`, `Deep read` — the
   fan-out script had no band first-arg replacements; only the band
   subtitles were translated). Fix: `Vie` / `Jeunesse` /
   `Lecture approfondie` per W50 fr. False alarms checked in the same pass:
   `About Life` is the Andy Lau tour title (target content, kept);
   `Culture`/`Sport` stay English per W50 fr; there is no `賽果　Results`
   box in W51 (W50's box does not exist here), so `Résultats` 0 is correct.
4. **Cascade fix (build 4 → build 5).** Core build-6/build-7 errors found
   by other editions' independent proofreads, cascaded here 2026-12-08
   (full log: `FIX-LOG.md`, cascade section). P5 dates in `content56.py`:
   Bocchi start 12月4日 → 11月13日 (para L28, Fiche L114); Leslie
   「風華70・設計共鳴」 end 12月13日 → 2027年1月4日 (L29); Hi-Life
   lucky-bag on-sale 12月1日 → 12月9日 (para L32, Fiche L123). Monet
   caption in `content34.py:96-97`: dropped the false "on display at
   Fubon" claim, kept the AIC 1906 identification. All six strings copied
   byte-identical from core build 7; French explanations untouched per
   cascade scope (see FIX-LOG.md known residual). Only p3/p5 SVGs changed.
5. **French-notes dates + dongzhi (build 5 → build 6).** Coordinator
   follow-up: the two P5 French Notes boxes still printed the old dates
   (the build-5 known residual), and the ko independent proofread found
   the P7 teaser 冬至 date wrong (UTC date, not Taiwan date). Fix:
   `content56.py:30` Bocchi gloss `à partir du 4 déc.` → `13 nov.`
   (DoReMi `à partir du 4 déc.` in the same gloss is correct, untouched);
   `content56.py:34` Hi-Life gloss `en vente depuis le 1er déc.` →
   `9 déc.`; `content7.py:141` teaser `冬至12月21日` → `冬至12月22日`
   (平安夜12月24日 correct, untouched; no weekday stated). Leslie:
   no French note mentions its date — nothing to change. Only
   p5/p7 SVGs changed. Full log: `FIX-LOG.md`, build-6 addendum.
6. **Hi-Life re-verification + spoonbill (build 6 → build 7).** Core
   build 9 (independent round 6 FINAL, 0 issues) re-verified Hi-Life
   against fresh sources (applealmond.com table, CTEE 2026-12-03, vocus,
   Dcard): the lucky-bag on-sale date is 12月1日, not 12月9日 — 12月9日
   is the registration start. The build-5 change to 12月9日 (from a
   WalkerLand activity-period reading) was wrong, so it is reverted in
   the Chinese text and the French gloss follows it back. And the
   spoonbill fraction is corrected to the 2026 census (HKBWS, Mar 20,
   2026: global 7,746, Taiwan 4,719, Tainan 2,034 = 26.3% ≈ 四分之一);
   the 1/3 figure is the superseded 2025 census. Fix: `content56.py:32`
   para `12月9日開賣` → `12月1日開賣`; `:34` gloss `9 déc.` →
   `1er déc.`; `:123` Fiche `開賣：12月9日` → `開賣：12月1日`;
   `:147` para `三分之一` → `四分之一`; `:149` gloss `un tiers` →
   `un quart`; `:190` P6 MCQ key B→C + note `Un tiers` → `Un quart`
   (distractor B `三分之一` stays); `:210` fill key `三分之一` →
   `四分之一` + note `Un tiers` → `Un quart`; `:231` Fiche `三分之一`
   → `四分之一`; `content8.py:49` P8 MCQ key B→C + note `Un tiers` →
   `Un quart` (distractor B stays). Registration (Dec 9–Feb 17) and
   Feb 19 draw untouched. 冬至 already 12月22日 (build 6) — verified
   still correct, untouched; Bocchi 11月13日 and Leslie 2027年1月4日
   verified intact. Only p5/p6/p8 SVGs changed. Full log: `FIX-LOG.md`,
   build-7 addendum.

7. **Hi-Life 10-share mechanism split (build 7 → build 8).** Core build 10
   (independent round 8 FINAL, 0 issues) re-verified Hi-Life against the
   applealmond post (2026-12-08) + CTEE 2026-12-03: TWO separate mechanisms —
   第一重 登錄序號抽 (1張 TSMC ×2名 + 現金1萬元 ×20名, register Dec 9–Feb 17,
   2027, drawn Feb 19, 2027 15:00) and 第二重 開卡立即抽 (10股 TSMC ×300名,
   revealed at card opening, no registration, unrelated to Feb 19). The
   build-7 text said the registration draw covers both prizes — wrong.
   Fix: `content56.py:32` para rewritten byte-identical to core build 10
   (登錄序號抽…1張（2名，約231萬元）及現金1萬元（20名），2027年2月19日開獎；
   開卡立即抽台積電股票10股（300名），當場揭曉); `:34` French gloss split
   and kept terse (6 lines, measured with `bslib4.wrap`): 「Numéro enregistré
   : 1 action TSMC (2 gagnants) et 10 000 NT$ en espèces (20 gagnants),
   tirage le 19 fév. 2027 ; à l'ouverture, 10 actions TSMC (300 gagnants),
   tirage immédiat.」; `:123–128` Fiche gains 「現金獎：1萬元，20名」,
   「二獎：台積電10股，300名，開卡立即抽」 and 「登錄抽開獎：2027年2月19日」,
   French note → 「Tirage d'enregistrement le 19 fév. 2027.」; fiche box
   470 → 570 (same as core build 10; box bottom 2411.6, footer line 2596).
   P5-main flow 2259 → 2507 (para +2 lines, gloss +1 line + column reflow);
   no overflow. Untouched: para `:33`, ex. 70 (key C 1張), ex. 76 (key
   2月19日), 冬至12月22日, 平安夜12月24日, 12月1日開賣, spoonbill 四分之一.
   French notes elsewhere checked for the same facts (content7.py ex. 106,
   quote gloss; content8.py ex. 114/123/137) — none stale, none changed.
   Only p5-youth.svg changed. Full log: `FIX-LOG.md`, build-8 addendum.
   Scratch: `hidden_files/w51/scratch-fix-zh-tw-fr-10share-dec08/`.

## Self-proofread round 1

See `proofread-round1.md`. Defects found and fixed before render: the
three fix rounds above (overflow, spill, untranslated bands). Text-layer
checks: no leftover English furniture (modulo the intentional keeps listed
above); all French furniture present (bands, heads, box titles, keys header,
footers `Page N sur 8` ×8); TO-FILL intact (1 occurrence, weather box);
`法語講解` ×9 (badge + 8 footers); all 150 printed key lines present,
1 line each, matching the registry (30 apparent mismatches were
whitespace-only SVG text nodes dropped by the reconstruction script —
verified against the raw SVG); keys identical to the FINAL core
(`p8 compare` keydiff=[]); sampled key-vs-stem checks (keys 1, 2, 3,
marathon date, timeline count, ex. 71) all correct.

## Self-proofread round 2 (cascade build 5, 2026-12-08)

Full round on the rebuilt PDFs: read all 8 pages' visible text end-to-end
(`2026-w51-zh-tw-fr.text.md`, 7,395 lines) and viewed the re-rendered
P3/P5 cards. Verdict: **0 issues.**
- All six cascade fixes present in the rendered pages (P5 para + both
  Fiches; P3 caption, 3 lines, no overflow); all four old strings absent
  from every SVG and both PDF text layers; DoReMi 12月4日起 untouched.
- All 150 printed keys re-verified against their stems and article text
  (keys 113–150 read in full; 1–112 spot-verified in the same pass):
  no mismatches. Weekdays re-checked against the calendar (12/12 Sat,
  12/14 Mon, 12/15 Tue, 12/16 Wed, 12/17 Thu, 12/18 Fri, 12/19 Sat,
  12/20 Sun, 12/30 Wed, 12/31 Thu). Arithmetic re-checked (32−17=15,
  40+5=45, 249+249=498, 10×5=50, 500−400=100, 9,000+19,000≈28,000).
- P8 last content baseline measured 1906.62 pt (2542.2 px), footer at
  1968.00 pt — no intrusion. P3/P5 cards viewed: no overflow, overlap,
  or footer intrusion.
- Known residuals (NOT fixed — out of cascade scope, for the coordinator):
  (a) the two P5 French Notes boxes still carry the old dates
  (`Bocchi … à partir du 4 déc.`, Hi-Life `depuis le 1er déc.`),
  now contradicting the corrected Chinese text on the same page
  — FIXED in build 6 (see Fix rounds 5);
  (b) P2 weather box still TO-FILL (core open item, unchanged).

## Self-proofread round 3 (build 6, 2026-12-08)

Full round on the rebuilt PDFs: read all 8 pages' visible text end-to-end
(`2026-w51-zh-tw-fr.text.md`, 7,395 lines) and viewed the re-rendered
P5/P7 cards. Verdict: **0 issues.**
- All three build-6 fixes present in the rendered pages, in both layers:
  P5 gloss Bocchi `à partir du 13 nov. à Kai Tak` (Chinese target
  `11月13日起` matches); Hi-Life `en vente depuis le 9 déc.` (Chinese
  `12月9日開賣` matches); P7 teaser `冬至12月22日` (平安夜12月24日
  intact). All three old strings absent from every SVG and both PDF
  text layers: Bocchi `à partir du 4 déc.` 0×, Hi-Life `1er déc.` 0×
  (the two remaining `1er déc.` hits are P2/P8 Health Coins lines,
  unrelated), `冬至12月21日` 0×. DoReMi `à partir du 4 déc.` kept (1×).
- All 150 printed keys re-verified against their stems and article text
  (keys 113–150 read in full; 1–112 spot-verified in the same pass):
  no mismatches. Weekdays re-checked against the calendar (12/12 Sat,
  12/14 Mon, 12/15 Tue, 12/16 Wed, 12/17 Thu, 12/18 Fri, 12/19 Sat,
  12/20 Sun, 12/30 Wed, 12/31 Thu); no weekday is stated for any of
  the three changed dates. Arithmetic re-checked (32−17=15, 40+5=45,
  249+249=498, 10×5=50, 500−400=100, 9,000+19,000≈28,000).
- P8 last content baseline re-measured 1906.62 pt (2542.2 px), footer at
  1968.00 pt — no intrusion. P5/P7 cards viewed: corrected dates in
  place, no overflow, overlap, or footer intrusion.
- Known residual: P2 weather box still TO-FILL (core open item,
  unchanged).

## Self-proofread round 4 (build 7, 2026-12-08)

Focused round on the rebuilt PDFs: the three changed pages (P5/P6/P8)
read end-to-end in the print text layer and all four cards concerned
(P5, P6, P7, P8) viewed; P1–P4 byte-identical SVGs, so no content change
there to re-read. Verdict: **0 issues.**
- All nine build-7 changes present in the rendered pages, in both layers:
  P5 para + Fiche `12月1日開賣` / `開賣：12月1日`, gloss `1er déc.`;
  P6 para + gloss + Fiche `四分之一` / `un quart`, ex. 90 options keep
  B `三分之一` as distractor, ex. 97 fill stem intact; P8 question 128
  keeps B `三分之一` as distractor, keys list `90. C`, `97. 四分之一`,
  `128. C` — all with `Un quart` notes. P7 teaser still
  `冬至12月22日、平安夜8年最大滿月12月24日` (card viewed, no overflow).
- Old strings absent from every SVG and both PDF text layers:
  `12月9日開賣` 0×, `開賣：12月9日` 0×, `en vente depuis le 9 déc.` 0×,
  `冬至12月21日` 0×, `Un tiers`/`un tiers` 0×. Remaining `12月9日` ×2
  are WTT finals Dec 9–13 and the Hi-Life registration start (both
  correct); remaining `三分之一` ×2 are the two MCQ distractors (correct
  as distractors). Bocchi `11月13日` ×2 and Leslie `2027年1月4日` ×3
  intact; registration `12月9日到2027年2月17日` and `2027年2月19日開獎`
  intact.
- Raw sorted print-text diff build 6 → build 7 shows exactly the nine
  intended line changes plus one pure reflow (`100 000 sacs` re-wrapped
  in the Hi-Life gloss — same words, no content change).
- P8 last content baseline re-measured 1906.62 pt (2542.2 px), footer at
  1968.00 pt, gap 61.38 pt — no intrusion. P5/P6/P8 cards viewed:
  corrected strings in place, no overflow, overlap, or footer intrusion.
- Known residual: P2 weather box still TO-FILL (core open item,
  unchanged).

## Self-proofread round 5 (build 8, 2026-12-08)

File: `proofread-round4-self.md` (the 4th self-proofread file; build-7
round 4 lives in this KIT only). Focused round on the rebuilt PDFs: P5 read
end-to-end in the print text layer and all 8 cards viewed; P1–P4/P6–P8
byte-identical SVGs re-viewed to confirm nothing else moved. Verdict:
**0 issues.**
- All build-8 changes present in the rendered pages, in both layers: P5
  para + Fiche split wording with the 現金獎 line, gloss
  `Numéro enregistré … tirage immédiat`, fiche draw line
  `登錄抽開獎：2027年2月19日` + French `Tirage d'enregistrement`;
  registration para `12月9日到2027年2月17日` intact; ex. 70 key C, ex. 76
  key 2月19日 intact; P8 keys `70. C`, `76. 2月19日`, `90. C`,
  `97. 四分之一`, `128. C`.
- Old strings absent from every SVG and both PDF text layers:
  `及10股（300名）。` 0×, `Tirage le 19 fév.` 0×, `12月9日開賣` 0×,
  `冬至12月21日` 0×, `Un tiers`/`un tiers` 0×. Remaining `12月9日` ×2
  are WTT finals Dec 9–13 and the Hi-Life registration start (both
  correct); remaining `三分之一` ×2 are the two MCQ distractors (correct
  as distractors). Bocchi `11月13日` ×2 and Leslie `2027年1月4日` ×3
  intact; 冬至 `12月22日` ×1, 平安夜 `12月24日` ×1.
- Raw sorted print-text diff build 7 → build 8 shows exactly the intended
  line changes plus 10 blank lines from the P5 reflow; -layout diff is
  confined to P5 rows.
- P8 last content baseline re-measured 1906.62 pt (2542.2 px), footer at
  1968.00 pt, gap 61.38 pt — no intrusion. All 8 cards viewed: corrected
  strings in place, no overflow, overlap, or footer intrusion.
- Known residual: P2 weather box still TO-FILL (core open item,
  unchanged).
