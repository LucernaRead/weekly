# Lucerna Weekly — VOL.8 Traditional Chinese × Dutch (W51 zh-tw-fanout-nl)

## Edition identity

- **Pairing:** zh-tw × nl — Traditional Chinese text, explanations in Dutch.
- **Issue week:** Monday 2026-12-14 to Sunday 2026-12-20 (VOL.8; from `production/volumes.json`, already allocated).
- **Slug:** `2026-w51-zh-tw-nl`. Edition dir: `production/2026-w51/2026-w51-zh-tw-nl/`.
- **Masthead:** Lucerna (no article — Chinese is article-less), UnifrakturMaguntia 147pt.
- **Top strip (P1):** left `VOL.8　繁體中文版`, centre `台灣　香港　TAIWAN EN HONGKONG`, right `2026年12月14日至12月20日` (same as core).
- **Edition line (P1, 27pt bold, OLIVE):** `繁體中文週報　VOL.8　流星雨　雙片對決　馬拉松` (same as core).
- **Badge line (P1, 16pt, GREY):** `繁體中文正文　荷蘭語講解` — the reader-language name is the only new Chinese in this edition (see freeze adjudication below).
- **Format:** 8 pages (a multiple of 4), 1462.5×2025 pt (1950×2700 px), 4 columns, newsprint paper #fbfaf6. Same layout, images, charts and exercise registry as the zh-tw core.
- **Traditional Chinese is natively produced for the Taiwan/Hong Kong ecosystem.** It is not converted or transcoded from any Simplified edition; Simplified and Traditional are independent editions that are never translated into each other. No zh-cn text was copied or converted anywhere in this build.

## Fan-out method

- Core `production/2026-w51/core-zh-tw/` (FINAL; core print 12,315,130 B SHA
  `ebc735e36c97225c12de5697d9c2795d76f9f72e6e6ced42ee7d888c6fa43f6c`, web 2,421,652 B
  SHA `ffb21ae664c6ad0f96b5275ee293f37047b905e34fb3301e2b62768872af15ea`; independent
  round-8 proofread with 0 issues). This edition changes **only the explanation layer**:
  glosses, exercise notes, box second lines, P8 key notes, badge, footers and section
  labels are rewritten in Dutch; all Traditional Chinese target text, exercise stems,
  numbers, dates and facts are byte-identical to the core.
- Sources were copied from the core and patched in place (`apply_nl.py`, exact-count
  assertions per replacement; pristine core `.py` backup in the scratch dir), following
  the W50 zh-tw-nl translation conventions (Dutch heads keep their English second half;
  `f.gloss()` and `ex()` notes in Dutch; stems/options/keys stay Chinese; P7 `lt3` =
  the original Chinese `lcn` as its own grey para, `lcn` Dutch, `lh` formula gains the
  `lt3` term + `+30`). Content modules run only via the single one-process driver
  `run.py`, never standalone.
- `.text.md` is exported from this edition's own SVG text layer (source-side, never from
  PDF) and contains the full P8 answer keys (Page 8 — Test and keys, keys 1–150 + the
  140-character model answer).
- **Carried over unchanged:** P2 weather-box TO-FILL (CWA 1-week forecast not out until
  ~Dec 13; no temperatures invented); ex. 71 key `周杰倫` (the 周杰倫 vs MrBeast ambiguity
  noted in core round 3 is not a defect); F-MAIL editor's example + disclosure (P7).

## Measured totals (registry, reproduced across reruns)

- **Total exercises: 150.**
- **By level:** A2 44 · B1 74 · B2 32 (registry).
- **By page:** P1 10 · P2 18 · P3 18 · P4 18 · P5 18 · P6 18 · P7 12 · P8 38.
- **By type:** 單選 67 · 完成句子 54 · 配對 16 · 完形單選 12 · 寫作 1 (registry).
- **MCQ key balance (registry, 79 MCQs: 單選 67 + 完形單選 12): A 27 / B 25 / C 27**
  — balanced; no option-order change. (Build 9: ex. 90 + ex. 128 B→C moved two keys
  B/C; was A 27 / B 27 / C 25.)
- **Images per page:** P1 0, P2 1, P3 1, P4 1, P5 1, P6 0, P7 1, P8 1 — 6 photos total, same verified files as the core.
- **Charts (same as core):** P4 timeline dots `[188.0, 483.88, 1075.62, 1371.5]`; P6 timeline dots `[188.0, 385.25, 582.5, 977.0, 1371.5]` (`checks.py` PASS).
- **Per-page minimum font (PyMuPDF, print and web PDFs identical):** P1 12.0 · P2 11.62 · P3 11.62 · P4 11.62 · P5 11.62 · P6 12.75 · P7 11.62 · P8 9.75. Overall minimum 9.75pt (P8 answer keys at 9.75pt, SOP §1.1 floor); 0 spans below 9.75pt on either PDF.

## Delivered files

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-zh-tw-nl.pdf` (print) | 11705431 | `48fcdb52c3822a84df53bc60935bdc03a090c61879422f8e9b29e975eefa1e08` |
| `Lucerna-VOL8-zh-tw-nl-web.pdf` (web, text layer) | 2119785 | `ec963ca2c69a6e95d4a01bf1c2f03d173faa4b0e42dc07490833183021d46362` |
| `2026-w51-zh-tw-nl.text.md` | 56099 | `f00fb73526d9acb8d997ceaff90776248758f7a2c692295dc51fc5f78988ed14` |

- 8 SVGs in `svg/`, 8 full-page PNGs in `cards/` (`p1-front.png` … `p8-test.png`, 1950×2700). Web PDF < 7 MB.
- ABSTRACT.txt (Dutch, single line, no trailing newline): see file in this directory.
- `proofread-round1.md`: self-proofread round 1, verdict PASS, 0 issues remaining.
- `proofread-round3.md`: self-proofread round 3 (cascade fix), verdict PASS, 0 issues remaining.
- `proofread-round5.md`: self-proofread round 5 (build 8, dongzhi fix), verdict PASS, 0 issues remaining.
- `proofread-round7-self.md`: self-proofread round 7 (build 10, Hi-Life 10-share split), verdict PASS, 0 open findings.

## SVG sources (sha256, first 16 — build 10, 2026-12-08; only p5 changed vs build 9)

| Page | SHA-256 (first 16) |
|---|---|
| p1-front | `9ae9baa07f03149e` |
| p2-life | `3c0c13744fdea872` |
| p3-culture | `020d8b8bdf0b6c73` |
| p4-sport | `067ef868cf69d34d` |
| p5-youth | `033cedcb2482b329` |
| p6-deep | `137ceca9b804e0b1` |
| p7-lang | `d464ce9cf82fa56a` |
| p8-test | `28ce6c484d7e7020` |

## Gates (build 10, 2026-12-08; logs in `hidden_files/w51/scratch-fix-zh-tw-nl-10share-dec08/`)

| Gate | Result |
|---|---|
| `run.py` | rc=0, TOTAL 150; 0 `FLOW OVERFLOW` / `HEAD TOO WIDE` warnings; P3-main ends y=2357 (core's end), P5-main 2507 (≤2560), P7-b1 1543 (≤1560), P8-keys 2301 (≤2560); P8 last key baseline MEASURED at PDF span origin y=1907.0 pt, footer 1968.0 pt — 61 pt gap (identical to build 9; P8 SVG byte-identical) |
| `checks.py` | PASS (8 quotes exactly 2×, SIMP_ONLY_HITS [], chart dots as above) |
| `freeze.py baseline` | 8/8 SVGs byte-identical (build 10) |
| `freeze.py diff` (vs build-9 SVGs) | exactly the changed items: p5 +28/−8 strings, +46 CJK, +5 Latin (Dutch gloss rewrap); p1–p4/p6–p8 +0/−0. Only p5 SVG changed (`033cedcb2482b329`) |
| `p8.py extract` | 150/150 |
| `p8.py compare` (vs core P8, build 10) | CLEAN, `missing=[] extra_count=0 uncertain=[] keydiff=[]` |
| `occlusion_audit.py` | 0 flags |
| `boxtitle_check.py` | 49 titles, 837 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal |
| `spill_sweep.py` | 0 SPILL, 172 OBSERVE (168 in build 9; +4 are reflow re-appearances of the same adjudicated edge-proximity classes after the longer P5 para/gloss pushed the flow down) |
| D2 scan (Latin+CJK junctions) v2 | print 1,366 / web 1,366 junctions, identical sets; 798 NOSPACE / 568 UNMATCHED; **0 SPACE verdicts** (delta vs build 9 is exactly the new split wording: 28 junctions added, 19 removed, all p5) |
| PDF text layer | print/web `pdftotext -layout` 110,131 B each, whitespace-normalised identical (same single-line masthead spacing artifact as round 1); plain `pdftotext` 51,335 / 51,336 B; all 150 key markers found in the extracted text of both PDFs |

## Visual QA (round-1 run)

All 8 `cards/*.png` viewed: no overlaps, no text outside boxes, no missing content,
no clipped lines. P2 `En jij?` and P4 `En jij?` grey paras sit inside their boxes;
P7 error clinic / sentence frame / readers' corner all fit; P8 keys end well above
the footer. Footers read `Lucerna　繁體中文週報 VOL.8　繁體中文正文　荷蘭語講解　Pagina N van 8` on all pages.

## Fix record (2026-12-07)

- **Fit 1** (`fix_fit1.py`): P3 glosses shortened to terse forms (P3-main overflow fixed,
  ends 2357 = core); P7 heads → `A2　Meteoren`, `B2　Marathon` (were too wide);
  B1 para tail trimmed (P7-b1 1543).
- **Keys 1** (`fix_keys1.py`): 27 two-line P8 key notes compressed (facts unchanged);
  keys flow 2589 → 2301 (simulator predicted 2300.7).
- **Occlusion fix:** P2 `En jij?` grey para shortened to
  `Warme winter: goed of niet? LINE al gekoppeld? Schrijf het ons!` (was 4 lines,
  covering the weather box; occlusion 0 after).
- **Spill fix:** P4 `En jij?` grey para shortened to
  `Aanmoedigen of meelopen? Welke wedstrijd wil je zien?` (was spilling 14.8 px past
  the box bottom; spill 0 after).
- **Round-1 proofread fixes:** `hoofdlamp` → `hoofdlantaarn` (P3 gloss, key 39 note,
  key 127 note); `zwartkopplepelaars` → `zwartmaskerlepelaars` (P6 gloss, the standard
  Dutch name for 黑面琵鷺). All gates re-run green after each fix.
- **Round-1 independent proofread fix (2026-12-07, fix agent):** `zwartmaskerlepelaars` (invented word) → `kleine lepelaars` in the P6 gloss, and `zwarte lepelaars` → `kleine lepelaars` in keys 91/98 notes. `hoofdlantaarn` kept; P5 dates untouched (core-fix cascade to follow). All gates re-run green; see `FIX-LOG.md`. The nl translation chain (`apply_nl.py` + `fix_keys1.py` in the fan-out scratch) was updated consistently so the cascade re-fan-out inherits the corrected name.
- Stale core PDFs (`Lucerna-VOL8.pdf`, `Lucerna-VOL8-web.pdf`, copied in by `cp -a`)
  removed from the edition dir after SHA-verifying they were the core's files.
- **Cascade fix (2026-12-08, fix agent `cascade-zh-tw-nl-dec08`):** core build-7
  fixes carried over — P5 dates (Bocchi 11月13日起, Leslie 展到2027年1月4日,
  Hi-Life 12月9日開賣, in para + Dutch gloss + file box each), Monet caption
  (`content34.py:96-97`, AIC 1906, not the Fubon exhibit), P6 band header
  `Zwarte lepelaars` → `Kleine lepelaars` (`content56.py:138` +
  `apply_nl.py:235` in the fan-out scratch). Gloss/keys 91/98 stay
  `kleine lepelaars`. Dutch-notes sweep per coordinator correction: only the
  two P5 glosses carried a stale date (date token only, no rewording); no
  Dutch note mentions the Leslie end date; other Dutch Dec dates are
  different correct facts (健康幣 Dec 1, WTT Dec 13, Geminiden Dec 14).
  Only p3/p5/p6 SVGs changed; p1/p2/p4/p7/p8 byte-identical. Self-proofread
  round 3 (`proofread-round3.md`): PASS, 0 issues; all gates re-run green;
  see `FIX-LOG.md` cascade section.

## Reproducible build

Venv: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Work in the edition dir. Render lock: claim with one `&&`-chained command installing a
trap that releases only if you created the lock; if `mkdir` fails, sleep 120 s and
re-check, never touch the lock dir; remove a stale lock only if `owner.txt` is >30 min
old AND the owner PID is verified dead; only render with `free -m` available ≥ 500 MB.
This build's render: lock acquired 15:49:30Z after 31 waits (W51 fan-out render queue),
899 MB available; `render.py` rc=0, `webpdf.py` rc=0, export rc=0; lock released 15:53:57Z.
Cascade build's render (2026-12-08): lock acquired 08:31:31Z after waiting through
holders cascade-zh-tw-fr, w51-correct-zh-tw-it, fanout-it-pt, cascade-zh-tw-ko
(none touched); 964 MB available; `render.py` rc=0, `webpdf.py` rc=0, export rc=0;
lock released 08:35:35Z.
Build-8 render (2026-12-08): lock acquired 09:35:36Z after waiting through holders
followup-fix-zh-tw-fr (pid 47736, alive) and es-ja-w51 (pid 58058, alive) — none
touched; 799 MB available; `render.py` rc=0, `webpdf.py` rc=0, export rc=0;
lock released 09:40:05Z.
Build-9 render (2026-12-08): lock acquired 11:31:13Z after waiting through holders
fix-es-pt-stranger-dec08 (pid 56738), cascade-zh-tw-it-dec08 (pid 59817) and
es-zh-tw-stranger-fix-dec08 (pid 63901) — all alive, none touched; 1,670 MB
available; `render.py` rc=0, `webpdf.py` rc=0, export rc=0; lock released 11:33Z.

```
cd /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-tw-nl
<venv>/python run.py                    # builds svg/*.svg, prints registry stats
<venv>/python checks.py                # quotes 2x, SIMP_ONLY_HITS, chart dots
<venv>/python /home/hatch/workspace/weekly-git/tools/freeze.py baseline --build . --core-svg svg --out <scratchdir>/freeze-baseline  # expect 8/8
<venv>/python /home/hatch/workspace/weekly-git/tools/p8.py extract --p8 svg/p8-test.svg --total 150  # expect 150/150
<venv>/python /home/hatch/workspace/weekly-git/tools/p8.py compare --core-p8 /home/hatch/workspace/weekly-git/production/2026-w51/core-zh-tw/svg/p8-test.svg --edition-p8 svg/p8-test.svg --total 150  # expect CLEAN
<venv>/python /home/hatch/workspace/weekly-git/tools/occlusion_audit.py svg
<venv>/python /home/hatch/workspace/weekly-git/tools/boxtitle_check.py .
<venv>/python /home/hatch/workspace/weekly-git/tools/spill_sweep.py .
# render (lock gated, see above):
<venv>/python render.py                # cards/*.png + Lucerna-VOL8-zh-tw-nl.pdf
<venv>/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL8-zh-tw-nl-web.pdf
<venv>/python export_zhtw_textmd.py svg 2026-w51-zh-tw-nl.text.md "VOL.8 · Traditional Chinese text · Dutch explanations"
```

Gate outputs archived in the scratch dir (`run-build1..6.log`, `checks-build1/6.log`,
`freeze-baseline/`, `freeze-baseline-final/`, `freeze-diff6.log`, `p8-extract3.log`,
`p8-compare6.log`, `occlusion4.log`, `boxtitle6.log`, `spill3.log`, `render-driver.log`,
`render-build1.log`, `webpdf-build1.log`, `export-build1.log`, `svg-text.txt`,
`p8-text.txt`, `sim-keys-build2.log`). Cascade-build gate outputs in
`hidden_files/w51/scratch-cascade-zh-tw-nl-dec08/` (`run-cascade.log`,
`checks-cascade.log`, `gates/`, `render-driver.log`, `render-cascade.log`,
`webpdf-cascade.log`, `export-cascade.log`, `proof-p3/p5/p6.txt`).
Build-8 (dongzhi) gate outputs in
`hidden_files/w51/scratch-fix-zh-tw-nl-dongzhi-dec08/` (`run-build8.log`,
`checks-build8.log`, `freeze-baseline/`, `gates/freeze-diff.json`,
`p8-extract8.log`, `p8-compare8.log`, `occlusion8.log`, `boxtitle8.log`,
`spill8.log`, `render-driver.sh`, `render-driver.log`, `render-build8.log`,
`webpdf-build8.log`, `export-build8.log`, `d2-build8.log`, `proof-p7.txt`,
`print-layout.txt`, `web-layout.txt`).

## Delivery note

Not committed, not pushed (per task: build only). One open item for the coordinator:
the P2 weather-box TO-FILL (daily temperatures 14–20 Dec) is filled by the core's fill
round once the CWA 1-week forecast is published (~Dec 13); this edition carries the
same marker and needs the same fill.

## DONGZHI FIX — 冬至12月21日 → 12月22日 (build 8, 2026-12-08)

Fix agent: `fix-zh-tw-nl-dongzhi-dec08`. Scratch:
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-zh-tw-nl-dongzhi-dec08/`.
Basis: round-4 independent proofread FINAL of the cascade build + a sibling
edition's proofread finding the same UTC-date error. **Current build is 8**
(cascade build was 7, matching core build 7; this fix increments to 8, matching
the parallel core build 8). No commit, no push. Core untouched.

### What changed (1 edit, 1 file)

| File:line | Before | After |
|---|---|---|
| `content7.py:148` (P7 VOL.9 preview) | 下週：冬至**12月21日**、平安夜8年最大滿月12月24日、… | 下週：冬至**12月22日**、平安夜8年最大滿月12月24日、… |

Note: the task brief cited line 141; the string is actually at line 148
(file shifted since the brief was written). Grep-confirmed the only occurrence.

### Why

The solstice instant is 2026-12-21 20:50 UTC = 2026-12-22 04:50 Taiwan time.
CWA monthly astronomy page: 「2026年臺灣時間12月22日4時50分為「冬至」」;
Taipei Astronomical Museum 2026 almanac likewise Dec 22 04:50. The 21st was
the UTC date — wrong for a Taiwan/Hong Kong readership. No weekday is stated,
so only the date token changes.

### Adjacent string verified, NOT changed

「平安夜8年最大滿月12月24日」 is correct: full moon Dec 24, 09:28 Taiwan
time, ~356,738 km from Earth, largest full moon since 2018 (CWA: 「年度最大
滿月2026-12-24」; Taipei Astronomical Museum: 「自2018年以來的最大滿月」;
2018→2026 = 8 years). Left untouched.

### Sweep

Whole-edition grep (all `content*.py`, all 8 SVGs, `.text.md`, both PDF text
layers): `12月21日` 0×; `冬至` 1× only, now `冬至12月22日`. No other instance
of the UTC-date error existed. The target string matches the corrected core
(core build 8 carries the same `冬至12月22日`).

### No regression (cascade-fix build, re-verified in build 8)

- `Zwarte lepelaars` / `zwarte lepelaars` / `zwartmaskerlepelaars` /
  `zwartkopplepelaars` 0× (only `zwarte thee` ×2, unrelated).
- P6 band header `Kleine lepelaars` present (`content56.py:138`) and visible
  on the P6 card; gloss `kleine lepelaars` (`content56.py:149`) and keys 91/98
  notes correct, visible on the P6/P8 cards.
- P5 Dutch glosses correct (`content56.py:30` "vanaf 13 november", `:34`
  "sinds 9 december"); P5 dates and Monet caption (1906) intact, P5 card viewed.
- Only p7 SVG changed (`d464ce9cf82fa56a`); p1/p2/p3/p4/p5/p6/p8 byte-identical
  to the round-4-FINAL build.

### Rebuilt outputs (new SHAs)

| File | Before (cascade build) | After (build 8) |
|---|---|---|
| Print PDF `Lucerna-VOL8-zh-tw-nl.pdf` | 11,703,781 B, SHA-256 `f3c7da12b971f1342d85fd28e126fae2d94ad6419e66b38821c9badf36be5fdd` | **11,703,781 B, SHA-256 `f2ffc9111090150432f928a5958e34b9b32c3771a0014b5fe3fee32733566a61`** |
| Web PDF `Lucerna-VOL8-zh-tw-nl-web.pdf` | 2,116,529 B, SHA-256 `94c1c4b92d56ed654963e365828fae17970b27f479485175c53e959d11b91260` | **2,116,525 B, SHA-256 `16a13218f7900663a2f11f9754b82b6093da2ee66cb5d421fe3d10613030c958`** |
| Text `2026-w51-zh-tw-nl.text.md` | 55,824 B, SHA-256 `6158447c89312e3a469e13e3c2c20ee118356d1db29a9cf9b9999a9d33481fa7` | **55,824 B, SHA-256 `0b8460167b4328940e44bc91c036013c96faf39593590106652e3bc9a2b274fa`** |

Render: lock claimed 2026-12-08T09:35:36Z (waited through holders
followup-fix-zh-tw-fr and es-ja-w51, both alive, none touched), 799 MB
available; `render.py` rc=0, `webpdf.py` rc=0, export rc=0; lock released
09:40:05Z.

### Gate results (all re-run after the fix)

- **run.py: rc=0, TOTAL 150**; 0 `FLOW OVERFLOW` / `HEAD TOO WIDE`; P3-main
  ends y=2357, P5-main 2259, P7-b1 1543 (≤1560), P8-keys 2301 (≤2560).
- **checks.py: PASS** (8 quotes exactly 2×, SIMP_ONLY_HITS [], chart dots exact).
- **Freeze baseline: 8/8, rc=0.**
- **Freeze diff `--strict-cjk` (adjudicated):** only furniture CJK added
  (荷/蘭/語); 589 added Latin strings = the Dutch translation — identical to
  the cascade build.
- **P8 extract: 150/150, rc=0. P8 compare: CLEAN.**
- **Geometric occlusion audit: 0 flags**, rc=0 (selftest OK).
- **boxtitle_check: 0 DEFECT, 0 OBSERVE** (49 titles, 828 body lines), rc=0.
- **spill_sweep: 0 SPILL** (42 boxes, 168 OBSERVE — same 168 as cascade build,
  adjudicated non-spill), rc=0.
- **D2 scan v2: print 1,357 / web 1,357 junctions, identical sets;
  797 NOSPACE / 560 UNMATCHED; 0 SPACE verdicts** — identical to cascade build.
- **Print/web text: identical after whitespace normalisation.** Both
  `pdftotext -layout` outputs 109,645 B; raw byte-diff is the same single
  masthead spacing line as round 1. Plain `pdftotext` 51,089 / 51,090 B,
  identical after blank-line normalisation. Font minima per page unchanged
  ([12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt);
  0 spans below 9.75 pt on either PDF.
- **P8 last baseline (measured):** lowest key span origin on the print PDF
  y=1907.0 pt (2542.7 px); footer baseline y=1968.0 pt — 61 pt gap.
- **Fixed string verified in SVG text, both PDF text layers (reading order)
  and `.text.md`:** `冬至12月22日` ×1 in each; `冬至12月21日` 0× everywhere.
  P7 card shows 「下週：冬至12月22日、平安夜8年最大滿月12月24日、…」.
- **Cards viewed (P5/P6/P7):** no overflow, overlap, cut-off, or footer
  intrusion. P5 dates, P6 band header + gloss, P7 teaser all correct.

### Self-proofread round 5

`proofread-round5.md` (self round by the fix agent): **PASS, 0 issues.**
P7 read in full from the print PDF; P1/P2/P3/P4/P5/P6/P8 content byte-identical
to the round-4-FINAL build (SVG hashes unchanged) and P5/P6/P7 cards viewed.
A fresh independent proofread still follows per SOP §8 rule 4 before FINAL.
Open item unchanged: P2 weather-box TO-FILL (CWA forecast ~Dec 13), carried by
the core's fill round.

## CASCADE FIX — Hi-Life 12月1日開賣 + spoonbill 四分之一 (build 9, 2026-12-08)

Fix agent: `cascade-zh-tw-nl-dec08`. Scratch:
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-cascade-zh-tw-nl-dec08/`.
Basis: core-zh-tw build 9 (independent proofread round 6 FINAL, 0 issues).
**Current build is 9** (build 8 carried the 冬至 fix; this fix increments to 9,
matching the parallel core build 9). No commit, no push. Core untouched.

### What changed (9 edits, 2 files)

**Defect 1 — Hi-Life 福袋 on-sale date (3 spots, `content56.py`):** the
2027 羊年福袋 went on sale Dec 1, not Dec 9 (applealmond.com table: 福袋
249元 12/1 開賣; 發財卡 100元 12/9; CTEE 2026-12-03). Registration
Dec 9–Feb 17 and the Feb 19 draw are separate facts and stay unchanged.

| File:line | Before | After |
|---|---|---|
| `content56.py:32` (P5 para) | 萊爾富2027羊年福袋**12月9日開賣** | 萊爾富2027羊年福袋**12月1日開賣** |
| `content56.py:34` (P5 Dutch gloss) | `zijn sinds 9 december te koop` | `zijn sinds 1 december te koop` |
| `content56.py:123` (P5 fiche) | 開賣：**12月9日**，一袋249元 | 開賣：**12月1日**，一袋249元 |

**Defect 2 — spoonbill 黑面琵鷺 share (6 spots, `content56.py` + `content8.py`):**
the article claimed ~1/3 of the world's black-faced spoonbills winter in
Tainan — that is the superseded 2025 census. 2026 census (HKBWS, released
Mar 20, 2026): global 7,746, Taiwan 4,719, Tainan 2,034 → 26.3% ≈ 四分之一.
The distractor option B (三分之一) in both MCQs STAYS — only the keys change.

| File:line | Before | After |
|---|---|---|
| `content56.py:147` (P6 para) | 全球約**三分之一**的黑面琵鷺選擇在台南過冬 | 全球約**四分之一**的黑面琵鷺選擇在台南過冬 |
| `content56.py:149` (P6 Dutch gloss) | `Ongeveer een derde van alle kleine lepelaars …` | `Ongeveer een kwart van alle kleine lepelaars …` |
| `content56.py:190` (P6 B2 單選 key) | key `B`, note `Een derde overwintert in Tainan.` | key `C`, note `Een kwart overwintert in Tainan.` |
| `content56.py:210` (P6 B2 完成句子 key) | key `三分之一`, note `Een derde overwintert in Tainan.` | key `四分之一`, note `Een kwart overwintert in Tainan.` |
| `content56.py:231` (P6 fiche) | 黑琵：全球約**三分之一**在台南過冬 | 黑琵：全球約**四分之一**在台南過冬 |
| `content8.py:49` (P8 B2 單選 key) | key `B`, note `Een derde overwintert in Tainan.` | key `C`, note `Een kwart overwintert in Tainan.` |

Options untouched: `content56.py:191` and `content8.py:50` still offer
`A. 二分之一 · B. 三分之一 · C. 四分之一` (B now a distractor).
Spoonbill rendering stays `Kleine lepelaars` (band header `:138`,
gloss, keys 91/98) — only the fraction changes.

### Adjacent strings verified, NOT changed

- `content56.py:33` registration `序號登錄12月9日到2027年2月17日，2027年2月19日開獎` — correct, untouched.
- `content7.py:148` `冬至12月22日、平安夜8年最大滿月12月24日` — build-8 fix intact, untouched.
- `content34.py:160` WTT `12月9日到13日` — a different correct fact, untouched.

### Sweep (whole edition: sources + 8 SVGs + `.text.md` + both PDF text layers)

- `12月1日開賣` ×1 (flat count); `12月9日開賣` 0×.
- `四分之一` ×5 (flat PDF text: P6 para ×1, P6 B2-90 option C ×1, P6 fiche
  ×1, P8 B2-128 option C ×1, P8 key 97 ×1);
  `三分之一` ×2 — the two MCQ distractors only (P6 B2-90 option B, P8 B2-128
  option B).
- `een derde` / `Een derde` 0×; `Een kwart` ×3 (P6 gloss, P8 keys 90/128).
- `冬至12月22日` ×1; `冬至12月21日` 0×.
- Target strings match the corrected core (core build 9 carries the same
  `12月1日開賣` and `四分之一` values).

### Rebuilt outputs (new SHAs)

| File | Before (build 8) | After (build 9) |
|---|---|---|
| Print PDF `Lucerna-VOL8-zh-tw-nl.pdf` | 11,703,781 B, SHA-256 `f2ffc9111090150432f928a5958e34b9b32c3771a0014b5fe3fee32733566a61` | **11,703,776 B, SHA-256 `989c37d68b719db4c37cea9d2cf0d537ec16811bfba1cb589061a7f18b0a6e46`** |
| Web PDF `Lucerna-VOL8-zh-tw-nl-web.pdf` | 2,116,525 B, SHA-256 `16a13218f7900663a2f11f9754b82b6093da2ee66cb5d421fe3d10613030c958` | **2,116,525 B, SHA-256 `54b49e3cb1f78c76aad80f77af501c60fa3550dc2a5c9929ef55734fc9915c49`** |
| Text `2026-w51-zh-tw-nl.text.md` | 55,824 B, SHA-256 `0b8460167b4328940e44bc91c036013c96faf39593590106652e3bc9a2b274fa` | **55,824 B, SHA-256 `be5d3813781275b6252d82338a27a832c7471dacfaef3ed39a7606e99f7e3bfe`** |

ABSTRACT.txt unchanged (SHA `084c0e87b0305708a253895835fcaa331ae24e49ac65cb321619bbf261e7ef3f`).

Render: lock claimed 2026-12-08T11:31:13Z (waited through holders
fix-es-pt-stranger-dec08, cascade-zh-tw-it-dec08, es-zh-tw-stranger-fix-dec08 —
all alive, none touched), 1,670 MB available; `render.py` rc=0, `webpdf.py`
rc=0, export rc=0; lock released 11:33Z.

### Gate results (all re-run after the fix)

- **run.py: rc=0, TOTAL 150**; 0 `FLOW OVERFLOW` / `HEAD TOO WIDE`; P3-main
  ends y=2357, P5-main 2259, P7-b1 1543 (≤1560), P8-keys 2301 (≤2560).
- **checks.py: PASS** (8 quotes exactly 2×, SIMP_ONLY_HITS [], chart dots exact).
- **Freeze baseline: 8/8, rc=0.**
- **Freeze diff (vs build-8 SVGs):** exactly the changed items — p5 +3/−3,
  p6 +3/−3, p8 +4/−4; p1–p4/p7 +0/−0. Only p5/p6/p8 SVGs changed
  (`4c076aee0b42701e`, `137ceca9b804e0b1`, `28ce6c484d7e7020`); p1–p4/p7
  byte-identical to build 8.
- **P8 extract: 150/150, rc=0. P8 compare (vs core build-9 P8): CLEAN**
  (`missing=[] extra_count=0 uncertain=[] keydiff=[]`), rc=0.
- **Geometric occlusion audit: 0 flags**, rc=0 (selftest OK).
- **boxtitle_check: 0 DEFECT, 0 OBSERVE** (49 titles, 828 body lines), rc=0.
- **spill_sweep: 0 SPILL** (42 boxes, 168 OBSERVE — same 168 as build 8,
  adjudicated non-spill), rc=0.
- **D2 scan v2: print 1,357 / web 1,357 junctions, identical sets;
  797 NOSPACE / 560 UNMATCHED; 0 SPACE verdicts** — identical to build 8.
- **Print/web text: identical after whitespace normalisation.** Both
  `pdftotext -layout` outputs 109,645 B; raw byte-diff is the same single
  masthead spacing line as round 1. Plain `pdftotext` 51,089 / 51,090 B,
  identical after blank-line normalisation. Font minima per page unchanged
  ([12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt);
  0 spans below 9.75 pt on either PDF.
- **P8 last baseline (measured from PDF span origins):** lowest key span
  origin y=1907.0 pt; footer baseline y=1968.0 pt — 61 pt gap (unchanged
  from build 8).
- **Fixed strings verified in SVG text, both PDF text layers and `.text.md`:**
  `12月1日開賣` ×1, `12月9日開賣` 0×; `四分之一` ×5, `三分之一` ×2
  (distractors only); `冬至12月22日` ×1, `冬至12月21日` 0×.
- **Cards viewed (P5/P6/P8):** no overflow, overlap, cut-off, or footer
  intrusion. P5 shows `12月1日開賣` (para + fiche) and `sinds 1 december`
  (gloss), registration `12月9日到2027年2月17日` kept. P6 shows
  `四分之一` (para + fiche), `een kwart` (gloss), B2 90 options with
  `三分之一` as distractor B. P8 keys 90/128 read `C — Een kwart
  overwintert in Tainan.`, key 97 `四分之一 — Een kwart …`; keys end well
  above the footer.

### Self-proofread note

No new proofread round was run by this fix agent (task scope: two core fixes
only; core build 9 itself passed independent proofread round 6 FINAL with
0 issues). The two defects were fixed in-edition only, verified against the
fixed core build 9 sources, and all gates re-run green. A fresh independent
proofread still follows per SOP §8 rule 4 before FINAL.
Open item unchanged: P2 weather-box TO-FILL (CWA forecast ~Dec 13), carried by
the core's fill round.

## CASCADE FIX — Hi-Life 10-share mechanism split (build 10, 2026-12-08)

Fix agent: `fix-zh-tw-nl-10share-dec08`. Scratch:
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-zh-tw-nl-10share-dec08/`.
Basis: core-zh-tw build 10 (independent proofread round 8 FINAL, 0 issues).
**Current build is 10** (build 9 dropped from FINAL counts only because of this
10-share error). No commit, no push. Core untouched.

### The error

The edition said the serial-number registration draw covers both prizes
(`content56.py:32` para: "登錄序號可以抽台積電股票1張（2名，約231萬元）及10股（300名）";
Dutch gloss :34: "of 10 aandelen (300 winnaars); de trekking is op 19 februari 2027";
fiche: "二獎：台積電10股，300名" + "開獎：2027年2月19日"). Re-verified from the
source before editing (applealmond.com/posts/334947, crawled 2026-12-08 12:45 UTC):
TWO separate mechanisms. 第一重 登錄序號抽 = 台積電股票1張 (2名) + 現金1萬元 (20名),
registration Dec 9–Feb 17, 2027, drawn Feb 19, 2027 15:00. 第二重 開卡立即抽 =
台積電股票10股 (300名), revealed at card opening, NO registration, unrelated to
Feb 19 ("與登錄序號抽出的整張台積電股票是不同獎項", L76).

### What changed (4 edits, `content56.py` only — mirrors core build 10)

| File:line | Before | After |
|---|---|---|
| `content56.py:32` (P5 para) | 登錄序號可以抽台積電股票1張（2名，約231萬元）及10股（300名）。 | 登錄序號抽台積電股票1張（2名，約231萬元）及現金1萬元（20名），2027年2月19日開獎；開卡立即抽台積電股票10股（300名），當場揭曉。 (core verbatim) |
| `content56.py:34` (P5 Dutch gloss) | `Met het serienummer maak je kans op 1 aandeel TSMC (2 winnaars) of 10 aandelen (300 winnaars); de trekking is op 19 februari 2027.` | `Met het serienummer maak je kans op 1 aandeel TSMC (2 winnaars) en 10.000 dollar contant (20 winnaars); de trekking is op 19 februari 2027. Bij het openen van de kaart maak je meteen kans op 10 aandelen TSMC (300 winnaars).` |
| `content56.py:126–128` (P5 fiche) | 二獎：台積電10股，300名 / 開獎：2027年2月19日 | 現金獎：1萬元，20名 (added) / 二獎：台積電10股，300名，開卡立即抽 / 登錄抽開獎：2027年2月19日 (core verbatim) |
| `content56.py` fiche box | `p.rect(rx, by4, CW, 470, ...)` | `p.rect(rx, by4, CW, 570, ...)` (same as core build 10; measured: box y=1841.6, bottom=2411.6, Dutch grey para ends y=2388.5 — 23.1 px inside) |

Untouched as required: para :33 (registration para), ex. 70 (key C 台積電股票1張),
ex. 76 (key 2月19日). The Dutch grey para under the fiche is kept — it mirrors core's
untouched English line (top prize + its Feb 19 draw only, still true). No key changed
anywhere (p8 compare keydiff=[]).

### Dutch-layer sweep (P5 cascade lesson)

All Dutch notes/gloss boxes grepped for the same facts (10-share mechanism, Hi-Life
dates, 冬至, spoonbill): the only stale Dutch wording was the P5 gloss :34 (fixed
above). `een derde` 0×; `Een kwart` ×3 (keys 90/97/128 notes) + P6 gloss
"een kwart" ✓; 冬至12月22日 / 平安夜滿月12月24日 ✓ (P7 preview, untouched).

### Earlier core fixes verified intact

- 冬至12月22日 ×1; 冬至12月21日 0×.
- Hi-Life 249元福袋 12月1日開賣 ×1; 12月9日開賣 0×.
- spoonbill 四分之一 ×5; 三分之一 ×2 (the two MCQ distractors only).
- 平安夜滿月12月24日 — unchanged, correct.

### Rebuilt outputs (new SHAs)

| File | Before (build 9) | After (build 10) |
|---|---|---|
| Print PDF `Lucerna-VOL8-zh-tw-nl.pdf` | 11,703,776 B, SHA-256 `989c37d68b719db4c37cea9d2cf0d537ec16811bfba1cb589061a7f18b0a6e46` | **11,705,431 B, SHA-256 `48fcdb52c3822a84df53bc60935bdc03a090c61879422f8e9b29e975eefa1e08`** |
| Web PDF `Lucerna-VOL8-zh-tw-nl-web.pdf` | 2,116,525 B, SHA-256 `54b49e3cb1f78c76aad80f77af501c60fa3550dc2a5c9929ef55734fc9915c49` | **2,119,785 B, SHA-256 `ec963ca2c69a6e95d4a01bf1c2f03d173faa4b0e42dc07490833183021d46362`** |
| Text `2026-w51-zh-tw-nl.text.md` | 55,824 B, SHA-256 `be5d3813781275b6252d82338a27a832c7471dacfaef3ed39a7606e99f7e3bfe` | **56,099 B, SHA-256 `f00fb73526d9acb8d997ceaff90776248758f7a2c692295dc51fc5f78988ed14`** |

ABSTRACT.txt unchanged (SHA `084c0e87b0305708a253895835fcaa331ae24e49ac65cb321619bbf261e7ef3f`).

Render: lock claimed 2026-12-08T13:01:01Z (waited through holders
fix-zh-tw-ru-10share-dec08, cascade-fix-zh-tw-ko-10share-dec08,
cascade-zh-tw-pt-b7-dec08, fix-zh-tw-es-10share-dec08 — all alive, none touched),
1,218 MB available; `render.py` rc=0, `webpdf.py` rc=0 (2,119,785 B, 51,336 text
bytes), export rc=0; lock released 13:01:56Z, owner matched.

### Gate results (all re-run after the fix)

- **run.py: rc=0, TOTAL 150**; 0 `FLOW OVERFLOW` / `HEAD TOO WIDE`; P3-main ends
  y=2357, P5-main 2507 (≤2560), P7-b1 1543 (≤1560), P8-keys 2301 (≤2560).
- **MCQ key balance (registry): A 27 / B 25 / C 27** — matches core build 9/10 KIT;
  the build-8 B→C moves at ex. 90 and ex. 128 are reflected. (This edition's KIT
  had no balance line; one is added with build 10.)
- **checks.py: PASS** (8 quotes exactly 2×, SIMP_ONLY_HITS [], chart dots exact).
- **Freeze baseline: 8/8, rc=0.**
- **Freeze diff (vs build-9 SVGs):** ONLY p5 changed (+28/−8 strings, +46 CJK,
  +5 Latin from the Dutch gloss rewrap); p1–p4/p6–p8 +0/−0.
- **Freeze diff vs core build-10 SVG:** STRICT-CJK FAIL is the standing fan-out
  adjudication — only added CJK are 荷/蘭/語 (P1 badge "繁體中文正文　荷蘭語講解");
  added Latin strings are the Dutch explanation layer.
- **P8 extract: 150/150, rc=0. P8 compare (vs core build-10 P8): CLEAN**
  (`missing=[] extra_count=0 uncertain=[] keydiff=[]`), rc=0.
- **Geometric occlusion audit: 0 flags**, rc=0 (selftest OK).
- **boxtitle_check: 0 DEFECT, 0 OBSERVE** (49 titles, 837 body lines), rc=0.
- **spill_sweep: 0 SPILL** (42 boxes, 172 OBSERVE — 168 in build 9; +4 are reflow
  re-appearances of the same adjudicated edge-proximity classes), rc=0.
- **D2 scan v2: print 1,366 / web 1,366 junctions, identical sets; 798 NOSPACE /
  568 UNMATCHED; 0 SPACE verdicts.** Delta vs build 9 is exactly the new split
  wording (28 junctions added, 19 removed, all p5).
- **Print/web text: identical after whitespace normalisation.** Both
  `pdftotext -layout` outputs 110,131 B; raw byte-diff is the same single masthead
  spacing line as round 1. Plain `pdftotext` 51,335 / 51,336 B. Font minima per page
  unchanged ([12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt);
  0 spans below 9.75 pt on either PDF.
- **P8 last baseline (measured from PDF span origins):** lowest key span origin
  y=1907.0 pt (key 38); footer baseline y=1968.0 pt — 61.0 pt gap (identical to
  build 9; P8 SVG byte-identical).
- **Fixed strings verified in both PDF text layers (PyMuPDF reading order):** all 17
  checks PASS in print AND web — both split para clauses, both Dutch gloss clauses,
  all three fiche lines, para :33, and all negatives (no old serial-draw-both, no
  old gloss, no old fiche run-on, no 12月21日, no 12月9日開賣). Note: the first
  `pdftotext -layout` + whitespace-strip run failed 5 long-string checks — a
  check-method artifact (`-layout` interleaves the three P5 columns), not a content
  defect; reading-order extraction passes all 17. Long-string verification must use
  reading-order extraction; `-layout` is kept for the print/web identity gate only.
- **Cards viewed (all 8):** no overflow, overlap, cut-off, or footer intrusion.
  P5 shows the split para + Dutch gloss + 6-line fiche + Dutch grey para inside the
  enlarged fiche box; ex. 70 key C, ex. 76 key 2月19日 correct. P6 shows
  四分之一 + een kwart intact. P7 shows 冬至12月22日 + 平安夜滿月12月24日 intact.
  P8 keys 70. C / 76. 2月19日 / 90. C / 97. 四分之一 / 128. C correct; keys end
  well above the footer.

### Self-proofread

`proofread-round7-self.md` (NEW filename) — **PASS, 0 open findings.** A fresh
independent proofread still follows per SOP §8 rule 4 before FINAL.
Open item unchanged: P2 weather-box TO-FILL (CWA forecast ~Dec 13), carried by
the core's fill round.
