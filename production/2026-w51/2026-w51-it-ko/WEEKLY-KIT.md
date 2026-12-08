# WEEKLY-KIT — 2026-w51-it-ko (Italian target × Korean reader)

Fan-out of FINAL core-it (round 3 independent proofread, build 4). Italian
target content byte-identical to core; Korean native layer (translations,
glosses, answers) written for this edition. VOL.8, issue week 2026-12-14–
2026-12-20. 8 pages, 150 exercises.

## 1. Sources

- Core: `production/2026-w51/core-it/` (FINAL, round 3). Print PDF
  `La-Lucerna-VOL8.pdf` 10,973,810 B, sha256
  `a5f1560a6b6486067905c15860789840b0574a013431303209eda5140942132f`.
  Web PDF 955,186 B, sha256
  `f7389316fee6e4d7749f9614b22316178b7d2b1c1c3d21f4eb7686d7e2c12777`.
  Text `2026-w51-it.text.md` 45,580 B, sha256
  `22e9312ea9b6a860ad9616190b16277dcde0783c004d23a7dff05a4f1e38f771`.
- Build base: sibling `2026-w51-it-en` (same core, English layer, all gates
  passed) — only the explanation-layer strings were swapped English → Korean.
  Korean conventions follow the direct pair precedent W50 it-ko.
- Content counts (== core): by page P1 10, P2 18, P3 18, P4 18, P5 18, P6 18,
  P7 12, P8 38; by level A2 46 / B1 71 / B2 33; by type 문장을 완성하세요 62,
  객관식 61, 단어 짝짓기 12, 문장 만들기 7, 참 거짓 판단 3, 오류 찾기 4, 쓰기 1.
  Model text (P8 H) 87 words.
- Scratch:
  `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-it-ko-dec07/`
  (maps, inventory, build/render/freeze/p8/occlusion/boxtitle/spill logs,
  junction measurement, print/web pdftotext).

## 2. Build

- Translation: inventory diff core-it vs it-en = 368 changed line pairs, 227
  distinct new English literals; maps `map_ko.json` (EN→KO) + `map_it.json`
  (IT→KO grammar notes/box titles/separator) applied with per-entry count
  verification (all counts OK, leftover EN literals: none, U+FFFD: none).
- `svglib.py`: D2/D2b fix ported verbatim from W51 en-ko (unkerned
  trailing-space advance); `_D5_READER = "cjk"`.
- Build 1: `tools/run_build.py --steps run` (tools/venv, Pillow 13.0.0).
  TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE / OPTION TOO WIDE / MATCH RIGHT.
  Flow ends: P1-quiz 2521/2540, P5-ex 2547/2580, P8-keys 2499/2552,
  P7 col3 ends 1559.5 (LETTERE box, 0.5 px from the 1560 flow bottom —
  visually clear of the FRASI rule at 1686), P7 B1 flow 1121.465.
- Render: lock claimed under `tools/render.lock.d` (token `it-ko-w51-build1`,
  memory available at claim 1959 MB, gate ≥500), `render.py` in the edition
  dir → 8 cards + print PDF 14,855,223 B + web PDF 1,318,222 B, lock released.
- Print slimming: `jpeg_passthrough.py` (A4×150 q80) 14,855,223 → 4,209,188 B
  (7 images swapped/downscaled), then `font_dedup.py` (per-page CJK subsets
  merged: Sans Bold 8→1, Sans Regular 8→1, Serif Bold 1→1, Serif Regular
  7→1; pages remapped 8/8) 4,209,188 → **385,151 B**. Dedup verified:
  pdftotext identical to the pre-dedup slim PDF, and print p. 1 rendered
  and viewed — all Korean glyphs correct (no blank/wrong CJK).
- **Build 2 (round-2 fix, 2026-12-07):** `content7.py` 5 note strings
  `subjunctive` → `접속법`, `conditional` → `조건법` (keys 105–107, 109–110);
  `run_build.py --steps run` TOTAL 150, 0 overflows, only p8 SVG changed;
  text re-exported 47,959 B; re-render under lock (token `it-ko-w51-fix-r2`,
  claimed 22:18:25Z, memory 1236 MB) → print 14,855,148 B + web 1,318,166 B;
  passthrough → 4,209,113 B, font_dedup (print only) → **385,075 B**;
  pdftotext identical pre/post dedup; print pp. 7–8 rendered and viewed.
  Full re-gate green; see FIX-LOG.md items 7–11 and `proofread-round3.md`.
- Text export: stub-based `export_it_ko.py` from the production source
  (150 exercises, 662 recorded strings). ABSTRACT.txt: one line, Korean,
  practice framing, no masthead name, no ASCII double quotes.
- Disk-quota block (2026-12-07 ~21:31 UTC): the first dry-run failed writing
  its log with "Disk quota exceeded" (df 108G used / 42G avail — quota, not
  df-full). Writes worked again minutes later (df fell to ~109G used);
  transient peak, no files deleted, no other agent's scratch touched.

## 3. Gate table

| Gate | Result |
|---|---|
| run.py TOTAL | **150** (0 FLOW OVERFLOW / HEAD TOO WIDE / OPTION TOO WIDE / MATCH RIGHT) |
| checks.py | **PASS** (FOOTER 8, TO-FILL 8, FORBIDDEN 2026-w51/W51/TODO/cover all 0, PAGELINE 1 each, 8 golden FRASI quotes at expected counts [1,2,1,1,1,1,1,1]) |
| freeze baseline (self-reproduction) | **8/8 byte-identical** |
| freeze diff core-vs-edition | adjudicated (§5) |
| p8.py extract | **150/150** |
| p8.py compare vs core | **CLEAN, keydiff=[]** |
| occlusion_audit.py | **0 flags** (selftest OK) |
| boxtitle_check.py | **0 DEFECT, 0 OBSERVE** (32 titles, 336 body lines) |
| spill_sweep.py | **0 SPILL** (29 boxes, 135 OBSERVE) |
| print PDF size | **385,075 B < 1 MB** (build 2; build 1 was 385,151 B) |
| web PDF text layer | 48,790 text bytes, 8 pages (build 1: 48,808) |
| pdftotext print vs web | **byte-identical, plain (48,790 B) and -layout (103,672 B)** |
| P8 min answer font | **9.75 pt** (both PDFs, PyMuPDF p. 8) |
| P8 last baseline (key 150) | **2483.66** (guide 2560; max non-footer text 2536.40; footer rule 2596; SVG `<text y>` = PDF span origin 1862.746 pt × 2700/2025) |
| D2 junctions | 170 measured, **0 at ≤1 px** (§6) |
| Visual inspection | all 8 cards + dense zooms (§7) |

## 4. Facts

- P1 Dunesday (Dune – Parte Tre + Avengers: Doomsday, Wed 16 Dec Italy,
  Fri 18 Dec US); P2 Caro Natale €17.8bn +8.4%; P3 Sanremo 2027 (Sarà
  Sanremo Fri 11 Dec, De Martino; 6 Giovani finalists + songs; 23 Big
  TO-FILL); P4 Serie A MD14 (Lazio 36, Roma 33, Inter 33, Milan 33, Como 29,
  Frosinone 24, Juventus 24; Lazio only unbeaten); P5 Alex Fontana wins
  X Factor (27, Secondigliano, team Jake La Furia, «Vivian», final Thu 3 Dec
  Assago); P6 Manovra (~€26bn, 157 articles, ~6,558 amendments/~700
  segnalati, Irpef 33% to €55,000, health fund €146.3bn +€3.4bn vs 2026);
  P7 Lingua (futuro semplice / congiuntivo / periodo ipotetico; ERRORI TIPICI;
  LA PAROLA «la tredicesima»; LETTERE = editor's example, no real letters
  arrived); P8 Valutazione (38 ex, sections A–H).
- Weekdays verified with `date -d` (Europe/Rome): 1 Dec Tue, 3 Dec Thu,
  5 Dec Sat, 6 Dec Sun, 7 Dec Mon, 11 Dec Fri, 14 Dec Mon, 15 Dec Tue,
  16 Dec Wed, 17 Dec Thu, 18 Dec Fri, 19 Dec Sat, 20 Dec Sun, 25 Dec Fri.

## 5. Freeze-diff adjudication

- Added CJK 3,148 chars — all Hangul + U+3000 + full-width parens （）;
  **no Han ideographs added** (Korean explanation layer only).
- Added Latin 269 strings — explanation-layer fragments (Italian words quoted
  inside Korean notes, "VOL.8", "(Pagina N)" refs); same class as it-en.
- Removed: ko removed ⊇ en removed (nothing it-en removed is kept here).
  Ko-only removed = 64 fragments, all explained: P8 key-note translations
  (grammar notes "spendiamo — spendere: noi spendiamo…", "Soggetto + verbo…",
  "— PAGINA N —" separators), P7 B1 note fragment "sia, porti, vinca.",
  P1 gloss fragment "budget.", model-text reflow fragments, U+3000 run
  fragments. Longest removed overall 79 chars (P1 quiz bridge, translated to
  Korean); **no removed string >100 chars, no article text removed**.
- Model text (H, 87 words) verified present in full in the P8 SVG
  (line-split across wrap, all words present).

## 6. D2 cross-script junctions

- Method: `measure_junctions.py` (adapted from en-ko v2, U+3000-aware;
  per-row blank-run gap between glyph clusters on the rendered cards;
  light-on-dark band inversion). 170 junctions: 50 U+3000 + 120
  regular-space, all cross-script.
- **0 junctions at ≤1 px. Minimum U+3000 gap 7 px; minimum regular-space
  gap 3 px** (13 pt word space — normal typography, not a defect).
- 6 band-head junctions (p2–p7, y=142, dark band) not measurable by the
  pixel script (band background); verified visually via 2× zooms — clear gap
  (see §7).

## 7. Visual inspection

All 8 cards viewed at full size, plus zooms of dense areas (P1 box vs quiz
rule, P4 classifica box, P6 chart, P7 col-3 boxes, P8 keys) and 2× band-head
zooms (P2 VITA, P6 APPROFONDIMENTO). No overlaps, no clipped text, no
wrong glyphs, no missing images. P7 LETTERE box ends 1559.5 with a clear gap
to the FRASI rule. P8 keys end well above the footer rule.

## 8. Artifacts (SHA-256, lowercase)

- Print PDF `Lucerna-VOL8-it-ko.pdf`: **385,075 B**,
  `5715330cb5c92454743b8587349e0de3735f169f0254522cbd3b7619212ee59d`
- Web PDF `Lucerna-VOL8-it-ko.web.pdf`: **1,318,166 B**,
  `9436b81805952cf97561679730166233ab08be300a5c901994ee5f10ba0aa5aa`
- Text `2026-w51-it-ko.text.md`: **47,959 B**,
  `8d6df3f0bf601ede106e5f35cc9de4374add668ca8eae1e5536482a3dc9191fe`
- `ABSTRACT.txt`: **373 B**,
  `2fed491d22fb28953ef8a59aae3b87e16e32c10f4dff77e981ccbd8304beca20`
- SVG SHAs: p1 `ba6d23c9a4944d4be2c36114b618f54675bbdf109bf6ad1b4d1e4d44340d7b3d`,
  p2 `9a7791033074a6ee94cb5a7666815456fe7086b49abc3cd325939d3971e99a83`,
  p3 `93ad0d27efadd2ea791e2d98457cfd4ddfcf5677ba55050c2f920129adff1625`,
  p4 `aa91462bc8339c9d32560c67daf601e608b2bdac7dce4edea93747c3fd8edf2d`,
  p5 `707f9bdea7df082dfe99e0bd30c5209de95fcceb5fb5b845cc4ac2a0ad97fa1d`,
  p6 `25b9d7b1a3751dd4a345dfe53b23275e63e3c181a5c499c1a3a14e7d9309f0f9`,
  p7 `6df392688203cd09eae6e32159cb956c0457a0fac817cc97f22a7386425a6557`,
  p8 `af5e9b9d202a9f667f4eaa9e989637aab962a280b89b63dbbda236309bc72b6c`
  (build 2; p1–p7 unchanged from build 1, only p8 changed)

## 9. TO-FILL (8 markers, 5 items — unchanged from core)

1. Sanremo 2027: 23 Big + Giovani winner (P3; announced Fri 11 Dec, Rai 1).
2. Serie A MD14 Mon 7 Dec games, Venezia–Sassuolo 18:30, Fiorentina–Cagliari 20:45 (P4).
3. Champions League MD6, 8–9 Dec (P4).
4. Serie A MD15 results, 11–14 Dec (P4).
5. Manovra commission votes, 16 Dec (P6).

Fill round must run after each event; no results invented.

## 10. Notes

- No git operations, no push; nothing under production/2026-w50/, issues/,
  covers/, or index.json touched.
- Proofread: `proofread-round1.md` — **FINAL — 0 issues.** Round 2 found
  1 issue (untranslated `subjunctive`/`conditional` in P8 keys 105–110);
  fixed in build 2, self-proofread `proofread-round3.md` —
  **FINAL — 0 issues.** Independent round 4 follows per SOP §8.
- Fixes: `FIX-LOG.md`.
