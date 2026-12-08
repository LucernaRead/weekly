# Self-proofread round 1 — 2026-w51-zh-tw-it (2026-12-07)

## Scope
Full round on the build-4 SVGs + source diff vs the FINAL core.
The visual check of the 8 rendered cards is PENDING (render blocked — see § Render blocker);
everything checkable without the render is done below.

## Checks done
1. **150 keys vs stems**: `p8.py extract` 150/150; `p8.py compare` vs core p8 CLEAN,
   keydiff=[]. The core is FINAL (round 3 verified all 150 keys), and the printed
   keys here are identical to the core's. PASS.
2. **Italian throughout the explanation layer**: all 228 translation keys applied;
   re-apply to a fresh core copy is byte-identical; full diff review confirms only
   explanation-layer strings changed. PASS.
3. **No Chinese residue in explanations**: scan of all SVG text nodes — 0
   Latin-dominant nodes contain a non-whitelisted CJK character (whitelist = proper
   nouns/terms kept inline: 周杰倫， 劉德華， 張杰， 陳奕迅， 劉若英， 健康幣， 50嵐，
   萊爾富， 芙莉蓮， 工展會， 流星雨／極大期／輻射點／火流星， 漲價／福袋／兌換／刪帳號，
   封路／起跑／限額／金標籤， 勇士， 領航猿）. PASS.
4. **No Italian in target content**: source diff shows zero changes to articles,
   headlines, stems, options, captions, quotes, model text. The only Latin added
   to the SVGs is the 565 Italian explanation strings + masthead/footer furniture.
   PASS.
5. **Facts unchanged from core**: stems/options/articles/quotes/model text byte-identical
   (source diff); chart dots exact (checks.py PASS); ex. 71 key unchanged (周杰倫）.
   PASS.
6. **TO-FILL intact**: P2 weather box still （待補） + Italian TO-FILL gloss, verified
   in `svg/p2-life.svg` and in `2026-w51-zh-tw-it.text.md`. No Dec 14–20 temperature
   stated anywhere. PASS.
7. **Reader-facing rules**: text.md shows clean furniture (VOL.8, 繁體中文版， 台灣 香港,
   "Taiwan e Hong Kong", "Pagina N di 8"); no internal labels, no language codes,
   no SOP/process terms in reader-facing text. PASS.
8. **Gates**: run.py zero warnings; checks.py PASS; freeze baseline 8/8;
   freeze diff adjudicated (see KIT); p8 150/150 + CLEAN; occlusion 0 flags;
   boxtitle 0/0; spill 0 SPILL / 163 OBSERVE (adjudicated non-spill). PASS.

## Defects found and fixed
1. **P3-main FLOW OVERFLOW (build 1)**: Italian P3 glosses ran long (g1 6, g2 6, g3 7,
   g4 7 lines vs core 5/5/4/4), pushing the final match_set 386 px past the page
   bottom. Fixed by shortening all four glosses (g1/g2 to 5 lines, g3/g4 to 4 lines;
   facts kept, only phrasing tightened). Build 3: P3-main ends 2357 = core value.
2. **P2 你呢？ box spill (build 3)**: Italian grey para ran 3 lines, last line
   14.8 px below the fixed 250 px box. Fixed by shortening to 2 lines
   ("…collegato il telefono a LINE? Scrivicelo!").
3. **P5 lucky-bag box spill (build 3)**: Italian grey para ran 3 lines, last line
   11.5 px below the fixed 470 px box. Fixed by growing the box 470 → 496 px
   (last box on P5, empty space below) to preserve the TSMC prize fact.
   Spill sweep after fixes: 0 SPILL.
4. **Freeze diff adjudication (not a print defect)**: per-page added-CJK total 32;
   global net-added set is {義 +3, 利 +9, 語 +9, 勇 +1, 士 +1} — badge characters
   plus count artefacts of characters already in the core (see KIT § Gates).

## Still to do (after the render)
- View all 8 cards (`cards/*.png`) visually: layout, no overlap, no clipped text,
  P7 strip/teaser clearance (teaser ends 2516.4), P8 keys clearance (ends 2344),
  P2 weather box + P5 lucky-bag box borders, P3 gloss blocks.
- Verify PDFs: 8 pages each, font minima, print-vs-web pdftotext identical,
  record bytes + SHA-256 in the KIT file table.

## Render blocker
- Render lock `tools/render.lock.d/` is held by `fanout-zh-tw-de-dec07`, pid 71857,
  started 2026-12-07T13:59:59Z. The pid is DEAD (no `/proc/71857`, no de process
  running) — stale since the ~14:00 UTC service restart. The lock was never touched
  (only its creator may remove it). The render + visual card check await the
  coordinator clearing this stale lock.

## Verdict
**NOT READY for independent proofread yet** — all SVG-level gates pass and all
defects found so far are fixed, but the print/web PDFs and the visual card check
are blocked on the stale render lock.

---

## Render complete + visual card check (build 6, 2026-12-07 ~15:38 UTC)

### Render
- Stale lock (pid 71857) was never touched by this agent: at 14:30 UTC owner.txt
  had already changed to `fix-zh-cn-r2-dec07` pid 13854 (claimed 14:30:29Z) — the
  guarded claim correctly refused. Waited in the queue (fix-zh-cn-r2 →
  w51-zh-tw-en-fanout → fix-ko-dec07 → w51-core-de-r3-fix → core-nl-w51);
  claimed the lock by atomic `mkdir` only when the dir was free, 14:57:43 UTC
  (pid 23718, 1790 MB available), rendered, released 14:59:52 UTC by trap.
  Re-render after the build-6 fixes: claimed 15:30:12 UTC (pid 39733,
  2110 MB available), released 15:32:28 UTC by trap. No other agent's lock
  was ever removed.
- Print PDF `Lucerna-VOL8-zh-tw-it.pdf`: 12,093,344 bytes, 8 pages,
  SHA-256 `7010978524da327634f7d436dcac9ed5a60193058cafb095ea9e8a03e5d9c29d`.
- Web PDF `Lucerna-VOL8-zh-tw-it-web.pdf` (tools/webpdf.py): 2,199,415 bytes,
  8 pages, 50,787 text bytes,
  SHA-256 `3dfa4be18fb4ff079903c0f34a9ac2418d610342a95a8ef91964b5e3499d466a`.
- Font minima (PyMuPDF, both PDFs): [12.0, 11.62, 11.62, 11.62, 11.62, 12.75,
  11.62, 9.75] — matches the KIT exactly; P8 minimum 9.75 ≥ 9.75 required.
- pdftotext print-vs-web: 50,785 vs 50,787 bytes; sorted diff is exactly 2 extra
  blank lines in the web PDF — the same pattern the FINAL core shows
  (48,972 vs 48,974 bytes, same 2 blank lines), i.e. webpdf.py's normal
  behaviour, not a content difference. Content lines identical.

### Gates re-run on build 6 (all green)
- run.py: TOTAL 150, zero warnings; only flow value changed vs build 4 is
  P7-b1 1543 → 1517 (one fewer expl line). All other flow ends identical.
- checks.py: PASS (chart dots exact). p8 extract 150/150, compare CLEAN,
  keydiff=[]. Occlusion 0 flags. Boxtitle 49 titles, 817 body lines,
  0 DEFECT, 0 OBSERVE. Spill 0 SPILL, 158 OBSERVE (adjudicated non-spill).
- Freeze diff vs core: added CJK 32, per-page sets identical to the build-4
  adjudication (no new CJK character). text.md re-exported: 55,494 bytes
  (was 55,588; −94 from the shortened glosses/expl). TO-FILL intact.
- Only p2-life.svg and p7-lang.svg changed vs build 4 (sha256-verified);
  the other 6 SVGs are byte-identical.

### Defects found by the visual card check and fixed (build 5 → 6)
5. **P2 widow "了。" (build 4)**: the last line of the 健康幣 article's final
   para ("…都已經漲過了。") had wrapped to the top of column 2, floating alone
   above the Note box. Cause: the two Italian P2 glosses ran 3 + 2 lines longer
   than the core's, pushing the article ~130 px down. Fix (explanation layer
   only, target text untouched): shortened gloss 1
   ("A Taiwan dicembre inizia caldo: … la prima è l'8 dicembre; … segnale di
   freddo intorno al 14.") and gloss 2 ("Account LINE solo-Facebook, … senza
   link esterni."), recovering 2 lines (~52 px). Verified: "了。" now at
   (88.0, 2538.78) — last line of its paragraph at the bottom of column 1;
   column-2 top starts cleanly with the Note box.
6. **P7 lone "." (build 4)**: the B1 expl "Quattro parole di fine anno: …,
   刪帳號." wrapped so the final "." sat alone on its own line. Fix: expl
   shortened to "Parole di fine anno: 漲價, 福袋, 兌換, 刪帳號." — now one
   line, period attached. Facts unchanged.
- Adjudicated NON-defects (same class as the core's own layout, verified
  byte-identical to the core): P3 "出。/週。" column-top continuation, P4
  "竹開打…" continuation, P6 "冷，…/覺。" continuation; P7 within-paragraph
  2–3-char final lines ("流星。", "標籤。", "帳號。") — the core has the same
  pattern throughout ('7版。', '場', '看', '唱', …).
- translations.py in the scratch dir updated with the 3 fixed strings
  (gloss 1, gloss 2, B1 expl) so the translation table matches the sources.

### Visual card check (all 8 cards viewed, build 6)
- P1: clean — masthead, lead, side boxes, quiz; no overflow/overlap.
- P2: clean after fix — orphan gone, 你呢？ box (2-line Italian para inside
  the box), weather box （待補） + TO-FILL gloss intact, no spill.
- P3: clean — P3-main ends 2357 (core value), gloss blocks fit.
- P4: clean — timeline chart, boxes, exercises 47–64; no overlap.
- P5: clean — lucky-bag box holds all 3 Italian lines with clearance,
  TSMC prize fact present; ex. 71 key unchanged (周杰倫）.
- P6: clean — timeline, exercises 83–100; no overflow.
- P7: clean after fix — expl on one line; teaser strip + 下期預告 clear.
- P8: clean — all 150 keys, writing model text, keys end 2344, clear of footer.

## Verdict
**Verdict: READY FOR INDEPENDENT PROOFREAD** — all SVG gates green, both PDFs
built and verified (8 pages each, font minima as specified, print/web text
identical modulo webpdf.py's standard 2 blank lines), all 8 cards visually
checked with the 2 defects found in that check fixed and re-verified.
