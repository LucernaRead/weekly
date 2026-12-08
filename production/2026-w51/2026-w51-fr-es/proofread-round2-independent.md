# Independent proofread — round 2 — 2026-w51-fr-es

**Edition:** 2026-w51-fr-es (French target text, Spanish reader explanations), Lucerna Weekly VOL.8, week 14–20 December 2026.
**Proofreader:** independent agent (fresh, skeptical view; second independent round, after the boxtitle fix F3). **Date:** 2026-12-07.
**Scope:** the RENDERED product — cards, PDFs, text export — not just the sources. Core for comparison: `production/2026-w51/core-fr/` (FINAL, round 4, 0 issues). W50 same-pair reference: `production/2026-w50/2026-w50-fr-es/`.
**Method:** every gate re-run by me from scratch in `hidden_files/w51/scratch-proof-fr-es-r2-dec07/`; every SHA measured by me; all 8 cards viewed (overviews + 100% crops); the three boxtitle fixes measured with PIL true-ink on the rendered cards and viewed at 100%. The round-1 independent report (`proofread-round1-independent.md`, 3 boxtitle defects) was used only as a pointer to what to re-check — every number below is my own fresh measurement. The fix agent's `FIX-LOG.md` claims were treated as unverified until re-measured.

## 1. Products — SHAs measured by me (all match FIX-LOG.md / WEEKLY-KIT.md §3 exactly)

| Product | Size | SHA-256 |
|---|---|---|
| `La-Lucerna-VOL8-fr-es.pdf` (print) | 14,716,406 B | `e42b34d35c62ce7b7a3c0c95e06128174e7e4ebdb35092e21848f947fc2ba067` |
| `La-Lucerna-VOL8-fr-es.web.pdf` (web) | 1,321,059 B | `7becdc9075d88b5cb3a3c2bec753e6bee7769919eb6283e633d52ceca1ac4e41` |
| `2026-w51-fr-es.text.md` | 51,947 B | `18443a099898721faebd6d8445af1ad6668be2bc8e8f0f7da1169f35b1848265` |
| `ABSTRACT.txt` | 345 B | `304ad1d80d3a55ecbb34936183d5d17ad746a7d809e6aa072650c1893befbfed` |

Both PDFs: 8 pages, 1462.5 × 2025 pts. SVG hashes (scratch-regenerated = edition shipped = KIT §5, all 8) verified: p1 `4152b8de…`, p2 `c5263ad6…`, p3 `f5604407…`, p4 `02cba485…`, p5 `8d0653d8…`, p6 `0f0b55b5…`, p7 `07efe5fd…`, p8 `b717c6a7…` (full hashes in `svg-hashes-scratch.txt`).

## 2. The three boxtitle fixes — all verified fresh, on the rendered cards

### Fix F3a — P3 [BODY], word list `LES MOTS DE LA FÊTE`, `expl.py:153` — PASS

- Source: `expl.py:153` now reads `un blockbuster — una película de éxito`. SVG node: `x=1461.5, y=987.1, fs 21.5`, box right edge 1862.0.
- My PIL true-ink measurement on the rendered P3 card: ink ends **x=1837, 25 px inside** the box (fix log said 1836 / 26 px — a 1 px measurement difference, immaterial). Full-box scan: **no ink at all past x=1862** anywhere in the box (y 572–1024).
- Viewed at 100% (`qc/p3-blockbuster-r2.png`, red line = box edge): `éxito` ends well inside the cream box.
- Non-regression guard, checked explicitly: `expl.py:51` (`g3` golden-sentence gloss) still reads `un blockbuster: una película de gran éxito.` — deliberately untouched, as instructed. `.text.md:351` (g3 line) still carries the old string; `.text.md:425` carries the new gloss. Diff of `.text.md` vs the pre-fix export (`scratch-fix-fr-es-boxtitle-dec07/2026-w51-fr-es.text.md.pre-fix`) is exactly that one line (425c425).

### Fix F3b — P4 [TITLE], `LES CHIFFRES DU SPORT　CIFRAS`, `expl.py:70` — PASS

- Source: `content34.py:176` now sets the title at **21 pt** (was 23 pt). SVG node: `CIFRAS x=1765.7, y=663.45, fs 21 bold` — **exactly the W50 same-pair precedent** (W50 `p4-sport.svg`: `CIFRAS x=1765.7, fs 21`).
- My PIL measurement on the rendered P4 card: ink ends **x=1849, 13 px inside** the box — matches the fix log exactly. No ink past x=1862 in the whole box (y 623–923).
- Viewed at 100% (`qc/p4-cifras-r2.png`): `CIFRAS` complete inside the cream box.

### Fix F3c — P4 [TITLE], `LES MOTS DU SPORT　DEPORTE`, `expl.py:71` — PASS

- Source: `content34.py:181` now sets the title at **21 pt** (was 23 pt). SVG node: `DEPORTE x=1719.0, y=989.45, fs 21 bold`.
- My PIL measurement: ink ends **x=1828, 34 px inside** the box — matches the fix log exactly. No ink past x=1862 in the whole box (y 949–1365).
- Viewed at 100% (`qc/p4-deporte-r2.png`): `DEPORTE` complete inside the cream box, final `E` clear of the edge.

### Standing gates

- `boxtitle_check.py` (run by me on the edition dir, twice): **35 titles, 285 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal** — exactly the post-fix figures claimed. (Pre-fix round 1 measured 39 titles / 281 body lines / 3 DEFECT; the two 21 pt titles now classify as body lines, as the fix log states.)
- `spill_sweep.py`: **32 boxes, 118 candidates, 0 SPILL** (118 OBSERVE, informational only).

## 3. Gates — all re-run independently

| Gate | Result |
|---|---|
| `run.py` (scratch copy, venv python) | exit 0; zero `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`; TOTAL 150 (A2 51 / B1 76 / B2 23; by page 10/15/18/18/17/18/12/42). Flow ends match KIT: P2-ex 2540/2560, P6-ex 2555/2560, P8-keys 2155/2560 |
| `freeze.py` baseline | **8/8 SVGs byte-identical** (rebuilt from edition sources in scratch vs shipped SVGs) |
| Freeze-diff adjudication (my own script) | PASS — 748 pure-content literals, **0 count mismatches**; digit runs core 1274 vs edition 1275, only diff +1 `2` (the `PÁGINA 2` furniture heading, `expl.py:64`); added CJK only U+3000 ×18 |
| `p8.py extract` | **121/150** noted (design value) |
| `p8.py compare` vs core (`--total 150`) | CLEAN — `missing=[]`, `extra_count=0`, `keydiff=[150]` (#150 is the translated writing label) |
| `occlusion_audit.py` | **0 flags**; selftest 6 classes all fired, clean controls silent; core 0 flags, NEW vs core 0 |
| `checks.py` (scratch build copy) | PASS — 8 golden sentences, badge, footer VOL.8 ×8, no TO-FILL/week codes/`cover`/TODO, `Página N de 8` on all 8 pages |
| Print vs web text layer | byte-identical in both `pdftotext -raw` (51,404 B each) and default mode (52,189 B each) |
| Three-way key check (my own script) | PASS — (a) registry vs core 149/150, only #150 differs (translated writing label `Pregunta abierta — puntos en el recuadro; modelo en el recuadro de enfrente`); ex. 71 key `Dune` in both; (b) registry vs printed P8 keys **150/150 exact**; (c) key-in-article 50 checked, 0 missing |
| Junctions (Fr↔Es U+3000) | **313 measured, 0 touching / 0-gap, 0 under 5 px, min 14.45 px, median 17.1 px** — exact reproduction of round 1; 14 skipped are line-wrap boundaries, not defects |
| File identity vs core | `content56/7/8.py`, `bslib4.py`, `run.py` cmp-identical to core; `content34.py` differs by exactly lines 176/181 (the F3 fix); `content12.py` differs by exactly line 127 (documented `head_budget3` 23 → 22 pt pre-patch); `render.py` differs only by BASE path + PDF name; `svglib.py` differs only by `_D5_READER` `cjk` → `latin`; `expl.py`: 309 keys, 0 missing, 0 extra; 14 true fallbacks to core values (stems, `n_futur2/3/4`, `n_g2`, `n_neg1/2`, `note_wrap`, `head_micro`, `head_micro6`) |

Note on my adjudication script: its summary line printed `ADJUDICATE CHECK` because of a sign slip in my own PASS condition (I tested the digit-run difference in `(0, 1)` but the difference is −1, i.e. one extra `2` in the edition). The underlying numbers are the known, explained PASS: 0 literal mismatches, +1 `2` from the `PÁGINA 2` furniture heading. The label was my script's bug, not a gate failure; I verified the numbers by hand rather than trusting the label.

## 4. P8 last baseline and P6-ex (measured on the rendered cards, NOT flow cursors)

- **P8 last baseline:** last ink row on the rendered P8 card is **y = 2548** (KIT said 2548 — confirmed exactly), inside the 2560 guide. Motto `Regarder un match, c'est déjà apprendre le français.` bbox bottom 1912.5 pt in the PDF; footer baseline 2624; 76 units of clean clearance. P8 min font **11.25 pt** in both PDFs (PyMuPDF).
- **P6-ex 2555/2560 is NOT an overflow:** last ink row on the rendered P6 card is **y = 2513**. The 2555 figure is the flow cursor, not ink. Tight (core design) but green.

## 5. Builder fixes F1/F2 and pre-patch still in place (viewed on the rendered cards)

- **F1 — P7 `CAJA DE HERRAMIENTAS`:** fits its column (P7 overview viewed). PASS.
- **F2 — P5 `MOTS DE LA TÉLÉ　TELE`:** fits inside its box (P5 overview viewed). PASS.
- **Pre-patch `content12.py:127` `head_budget3` 23 → 22 pt:** present in source (diff vs core shows exactly this one line); the P2 band renders without overflow. PASS.

## 6. Core round-4 fixes intact

- **Star Academy `Dix-sept élèves` (17, not 10):** present on the rendered P5 card (`qc/p5-star-r2.png`). PASS.
- **Grand oral postponed to Fri 15 Jan 2027:** present on the rendered P5 card at 100% (`qc/p5-grandoral-r2.png`): `le lundi 7 décembre à La Villette, à Paris, a été reporté au vendredi 15 / janvier 2027`. PASS.

## 7. Carry-over and identity items — all confirmed

- **TO-FILL ×9 verbatim from core** (KIT §9 list): no literal `TO-FILL` in any SVG or in `.text.md` (grep 0 everywhere); the nine future-tense pointers are present as prose (`Les résultats seront dans ce numéro.` etc.). Three sentences that differ from core in a per-node comparison are explanation-layer strings (present in core `expl.py`) whose Spanish translations appear in the edition (e.g. `El voto del Senado del 9 de diciembre y la decisión del 17 de diciembre se completarán.`); the freeze adjudication (0 pure-content mismatches over 748 literals) is the authority that no frozen target text was dropped. No invented results.
- **P2 date table verbatim:** the 14–20 Dec day/date entries match core's French wording; only the Spanish explanations differ (as designed).
- **Ex. 71 key `Dune` unchanged** (three-way check (a)).
- **F-MAIL:** editor's example + disclosure carried over (P7 bottom viewed).
- **Spanish footer + `Página N de 8` on all 8 pages** (checks.py PASS + card views).
- **CJK:** text nodes contain only U+3000 (327× in SVG, 351× in `.text.md`). A whole-file scan also finds `三色蛾` once — inside the moth logo's `<title>Lucerna 三色蛾</title>` artwork element, byte-identical in core; not rendered reader-facing text, not a fan-out change.
- **ABSTRACT.txt:** Spanish, single line, practice framing, 150 exercises, A2–B2, 14–20 Dec 2026; SHA matches KIT.
- **All 150 keys present** in the answers section (three-way check 150/150).
- **KIT §4 now lists `boxtitle_check.py` + `spill_sweep.py` as standing gates** — confirmed in the KIT text.

## 8. Visual check — all 8 cards viewed

Overviews at 780 px of all 8 cards + 100% crops: the three boxtitle fix areas (§2), P8 bottom (motto/footer clearance), P5 Star Academy + grand-oral passage, P1 badge, P2 date table, P7 bottom/F-MAIL + VOL.9 teaser. No overflow, overlap, truncation, or orphan lines seen anywhere. P1 badge, footers `Página N de 8`, F-MAIL editor's example + disclosure, VOL.9 teaser all present.

Process note: my registry dump ran the content files with cwd set to the edition dir (rather than a scratch copy) to extract `bslib4.REG`. The run reproduced byte-identical SVGs — I re-hashed all 8 edition SVGs immediately afterwards and they still match KIT §5 exactly, and `git status` shows no tracked modification in either the edition or the core dir. No edition file was changed by my proofread; `run.py` itself was run only in the scratch copy.

Scratch artifacts: `hidden_files/w51/scratch-proof-fr-es-r2-dec07/` (`run-proof.log`, `freeze-proof.log`, `freeze-diff-proof.log` / `freeze-diff-r2.json`, `adjudicate-proof.log`, `adjudicate_r2.py`, `p8-extract-proof.log` / `p8-extract-r2.json`, `p8-compare-proof.log` / `p8-compare-r2.json`, `occlusion-proof.log` / `occlusion-r2.json`, `checks-proof.log`, `boxtitle-proof.log` / `boxtitle/2026-w51-fr-es.json`, `spill-proof.log` / `spill/2026-w51-fr-es.json`, `junctions-proof.log` / `junctions-r2.json`, `three-way-proof.log`, `three_way_check_r2.py`, `dump_reg_r2.py`, `registry.json`, `core-registry.json`, `print-raw.txt` / `print.txt` / `web-raw.txt` / `web.txt`, `build-copy/`, `freeze-r2/`, `qc/`).

**Verdict: FINAL — 0 issues.**
