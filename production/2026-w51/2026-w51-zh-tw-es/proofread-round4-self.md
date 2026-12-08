# Self-proofread — W51 zh-tw-es build 9 (10-share mechanism fix)

- Date: 2026-12-08. Agent: fix-zh-tw-es-10share-dec08 (subagent, parent orchestrator).
- Source: core-zh-tw build 10 (independent proofread round 8: **Verdict: FINAL — 0 issues**).
  This correction ports the core's Hi-Life 10-share mechanism split only. Nothing else changed.
- Build 9 = correction build 8 + this fix. Edition build number (9) and core build number (10)
  are independent counters.
- Truth re-verified from source by this agent (applealmond.com/posts/334947, published
  2026-12-08): two separate mechanisms — 第一重 登錄序號抽: TSMC 1張 (2名) + 現金1萬元
  (20名), registration Dec 9–Feb 17, 2027, drawn Feb 19, 2027 15:00; 第二重 開卡立即抽:
  TSMC 10股 (300名), revealed at card opening, no registration, unrelated to Feb 19.
- Method: full read of all 8 rendered cards (cards/p1–p8.png, build-9 render) + registry/gate
  outputs + joined-text greps across SVGs, text.md, print and web PDF text.

## The fix (content56.py, 6 spots — mirror of core build 10)

| # | Where | Old (build 8) | New (build 9) |
|---|---|---|---|
| 1 | para :32 | 登錄序號可以抽台積電股票1張（2名，約231萬元）及10股（300名）。 | 登錄序號抽台積電股票1張（2名，約231萬元）及現金1萬元（20名），2027年2月19日開獎；開卡立即抽台積電股票10股（300名），當場揭曉。 |
| 2 | gloss :34 (Spanish) | Con el código se sortean 1 acción de TSMC (2 ganadores) y 10 acciones (300 ganadores); el sorteo es el 19 de feb. de 2027. | Con el código se sortean 1 acción de TSMC (2 ganadores) y 10.000 NT$ en efectivo (20 ganadores); el sorteo es el 19 de feb. de 2027. Al abrir la tarjeta se sortean al instante 10 acciones de TSMC (300 ganadores). |
| 3 | fiche :126 | (absent) | 現金獎：1萬元，20名 |
| 4 | fiche :127 | 二獎：台積電10股，300名 | 二獎：台積電10股，300名，開卡立即抽 |
| 5 | fiche :128 | 開獎：2027年2月19日 | 登錄抽開獎：2027年2月19日 |
| 6 | fiche Spanish summary :131 | Sorteo: 19 de feb. de 2027. | Sorteo del registro: 19 de feb. de 2027. |
| 7 | fiche box height :119 | 470 | 580 (core build 10 used 570; this edition's longer Spanish summary still spilled '2027.' +2.9 px below the box at 570 — spill_sweep found 1 SPILL; 580 clears it, 0 SPILL) |

## Untouched and re-verified

- Ex. 70 (福袋頭獎是什麼？, key C 台積電股票1張, note "El primer premio es 1 acción
  de TSMC.") and ex. 76 (福袋2027年___開獎。, key 2月19日, note "El sorteo de las
  bolsas es el 19 de feb. de 2027.") — untouched, both still correct: the Feb 19 draw
  is the registration draw.
- Para :33 (序號登錄12月9日到2027年2月17日，2027年2月19日開獎) — untouched.
- Match set ("Bolsa de la suerte — 249 NT$, primer premio: acción de TSMC.") — no
  mechanism claim, untouched.
- Earlier core fixes intact: 冬至12月22日 (P7 teaser, 1×; 12月21日 0×), 平安夜8年最大滿月
  12月24日 (1×, unchanged), Hi-Life 福袋12月1日開賣 (para + gloss + fiche, 1× each;
  12月9日開賣 0×), spoonbill 四分之一 5× (para, fiche, ex. 90 stem option C, ex. 97
  fill key, ex. 128 stem option C); 三分之一 2× — both MCQ distractor option B only.
  `Una cuarta parte` 3× (gloss + keys 90/128); `Un tercio` / `un tercio` 0×.
- P5 CASCADE LESSON check (Spanish notes re-grepped for the same facts): no other Spanish
  note carries the 10-share mechanism, Hi-Life dates, 冬至 or spoonbill facts — the gloss
  :34, the fiche summary :131 and the three key notes are the only carriers, all fixed
  or already correct. No stale wording left in the native-language layer.
- MCQ key balance recounted from the registry (79 MCQs): **A 27 / B 25 / C 27** — no key
  changed in this fix (ex. 90/128 B→C moves were build 8). KIT §3 "Measured totals"
  still said A 27 / B 27 / C 25 (stale since build 8); fixed in this build.

## Card-by-card visual read (all 8, build-9 render)

- P1: clean. Masthead, top strip, meteor lead, 本週大事, 本週一詞, quiz 1–10. No overflow.
- P2: clean. Weather box still TO-FILL (unchanged, open). No overflow.
- P3: clean. Monet caption AIC 1906 ("圖中這幅並非富邦美術館展出的版本") intact.
- P4: clean. Timeline chart dots correct; WTT Dec 9–13 intact.
- P5: THE FIX PAGE. New para, gloss and 6-line fiche all read correctly; fiche box
  (580) contains the full Spanish summary incl. final "2027." line; footer clear;
  exercises 65–82 + match set 79–82 inside the page; no overlap, no cut-off.
- P6: clean. Spoonbill 四分之一 in para/gloss/fiche; timeline chart correct.
- P7: clean. Teaser 冬至12月22日 / 平安夜滿月12月24日; ex. 106 福袋249元 correct.
- P8: clean. Keys end inside the page (last key-note baseline 1907.46 pt = SVG
  2543.28 px < 2560; footer 1968.0 pt, clearance 60.54 pt, identical both PDFs).
  Spot-checked keys: 70 C, 76 2月19日, 90 C, 114 A, 123 C, 128 C, 137 249 — all match
  their stems.

## Gates (build 9, logs in scratch-fix-zh-tw-es-10share-dec08/)

- run.py: TOTAL 150 (A2 44 / B1 74 / B2 32; pages 10/18/18/18/18/18/12/38;
  單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1), rc=0, 0 overflow;
  P5-main ends 2507 (bottom 2560).
- checks.py (edition): CHECKS PASS; SIMP_ONLY_HITS []; chart dots exact.
- freeze baseline: 8/8 SVGs byte-identical (edition sources reproduce shipped SVGs).
- freeze diff build 8 → build 9: p1–p4, p6–p8 +0/−0; p5 +29/−9 strings, +46 CJK
  (the fix text + reflow fragments only); 6 added Latin strings are the new Spanish
  gloss reflow lines.
- p8 extract: 150/150 noted. p8 compare vs core build 10: CLEAN, missing [] extra 0
  keydiff [].
- occlusion audit: selftest OK (6 classes fired, clean controls silent); 0 flags;
  core 0 flags; NEW vs core 0.
- boxtitle: 49 titles, 753 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal.
- spill sweep: 42 boxes, 163 candidates, 0 SPILL, 163 OBSERVE (at 570: 1 SPILL, the
  '2027.' line +2.9 px below the fiche box; fixed by 570 → 580).
- D2 eaten-space scan: 0 leading-space / 206 trailing-space runs (ASCII-space method),
  identical to build 8; the 28 full-width-space leading hits are intentional \u3000
  separators in furniture.
- Font minima (PyMuPDF, both PDFs): [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62,
  9.75] pt; 0 spans below 9.75 pt.
- Print/web text: `-layout` diff is exactly the one pre-existing P1 masthead spacing
  column (same as cascade + build 8); plain diff is the same P1 top-strip reorder.
  No new divergence. Old-vs-new PDF text diff: only the P5 fix passages + `-layout`
  column reflow shifts on unchanged P5 lines.
- TO-FILL in SVGs: 1 (P2 weather box, unchanged).

## Process note

- The first scratch run wrote through to the edition SVG dir because the edition's
  content modules hardcode an absolute OUT path (the OUT repointing step was missed
  on the first run). Only p5 changed (b80bc9ea → 74b1120f, the 570-box version); the
  other 7 SVGs were byte-identical (verified by hash). The run was then re-done in a
  properly isolated scratch copy (OUT repointed to __file__-relative svg/), which
  reproduced the same p5 deterministically; the final 580-box p5 (ddd8e033…) was
  copied into the edition dir and freeze baseline 8/8 re-verified after the copy.
  No other file was touched by the write-through (PDFs/text.md were not yet rendered).

## Verdict: FINAL — 0 issues

Build 9 corrects the 10-share mechanism error in the article, the Spanish gloss, the
fiche (Chinese + Spanish) and the fiche box size, with no key, stem, date or other fact
changed, all gates green, and all 8 cards visually verified.
