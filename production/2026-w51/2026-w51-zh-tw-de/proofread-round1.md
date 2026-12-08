# Proofread round 1 — 2026-w51-zh-tw-de (Traditional Chinese × German, VOL.8)

Builder: fanout-zh-tw-de-dec07 (completion). Date: 2026-12-07. Status: FINAL — round 1 PASS (see §5 and Verdict).

## 0. What this round covers

Full read of the build-6 SVGs (all 8 pages, 150 exercises), all 150 P8 keys vs the registry, TO-FILL carry-over, F-MAIL carry-over, ex. 71 key, translation completeness of the explanation layer, and all gates re-run fresh on build 6. The core (`core-zh-tw`, FINAL) was not modified; target content is byte-identical to the core except for the explanation layer (see freeze adjudication, §4).

## 1. Findings — fixed in this round

### F1 (P5) — English box label left untranslated
- **Location:** P5, 練習例子 box title: `練習例子　Practice example`.
- **Defect:** the explanation-layer label was still English. P2's identical label is `Übungsbeispiel`; W50 zh-tw-de has `Übungsbeispiel` on both P2 and P5.
- **Fix:** `content56.py:35` → `練習例子　Übungsbeispiel`. Rebuilt (build 6); only `p5-youth.svg` changed (sha256 diff verified).

### F2 (P5) — English fish name inside a German note
- **Location:** P5 blueberry gloss: `… 7 günstige Alternativen: Saury (秋刀魚), Trauben, Brokkoli, …`.
- **Defect:** `Saury` is English, not German, inside an otherwise German sentence.
- **Fix:** `content56.py:26` → `Makrelenhecht (秋刀魚)` (standard German name for Pacific saury, *Cololabis saira*). Same build-6 rebuild; layout re-gated (occlusion 0, spill 0, boxtitle 0 — §4).

No other findings. In particular: no leftover English labels anywhere else (swept all box/section labels: `Practice example` was the only English remnant); no untranslated Chinese in the explanation layer beyond cited target-language proper nouns (film/book titles, place and team names, e.g. 《沙丘》, 綠川, 領航猿 — same pattern as W50).

## 2. Checks that passed with no findings

- **150 keys vs registry:** `run.py` TOTAL 150 (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1). `p8.py extract` 150/150; `p8.py compare` vs core CLEAN, missing=[] extra=0 keydiff=[].
- **Ex. 71 key unchanged:** `71. 周杰倫 — Jay Chou führt die lokalen Charts an.` (edition extract key 71 = 周杰倫, matches core).
- **TO-FILL carried over (1 marker, P2 weather box):** core `TO-FILL after the CWA weekly forecast.` → edition `TO-FILL nach der Wochenprognose des CWA.` No temperatures invented; the Chinese box text （待補） and the 12月14–20日逐日氣溫 line are unchanged from the core.
- **F-MAIL (P7 Leserecke) carried over:** example letter `lt` and deferral disclosure `lt2` byte-identical to the core (Chinese target text); reader note `lcn` in German: `Ein Beispielbrief der Redaktion, kein echter Brief. Das Versprechen gilt jetzt für VOL.9.`
- **Weekday/date consistency (verified with `date -d`):** 12/14 Mon, 12/15 Tue, 12/16 Wed, 12/18 Fri, 12/19 Sat, 12/20 Sun, 12/30 Wed, 12/31 Thu — all match the edition's weekday labels.
- **Model answer length (P8 key 150):** the F-section model text is 140 characters including punctuation, matching the `140 Zeichen` note.
- **Cross-checks spotted while reading:** LINE deadline 31. Dez., 23:59 Uhr consistent on P2/P8 (keys 13, 19, 108, 124); marathon 20. Dez. 6:30 Uhr, 9,000/19,000, ~28,000 consistent on P4/P6/P8; Monet 57 Originale / 53 Künstler, NT$400/500 consistent on P3/P8; 福袋 NT$249, 100,000 Stück, Ziehung 19. Feb. 2027 consistent on P5/P8; Andy Lau 20 Shows ab 18. Dez. consistent on P3/P8.

## 3. Notes (not defects)

- P5 gloss cites `Saury` — fixed (F2). P3/P5 German notes cite Chinese proper nouns in the original script (e.g. `《沙丘》, 《復聯5》, 綠川, 柳川, 工展會`) — these are target-language names quoted in German explanations, expected for this pair (same as the W50 Korean-citation precedent).
- P7 `下期預告` line `平安夜8年最大滿月12月24日` is core target content, reproduced unchanged; not re-verified against external sources in this round (core is FINAL).
- The P2 weather box still carries （待補） / TO-FILL: this is the core's own pending box, carried over as instructed, not a defect of this edition.

## 4. Gates (build 6, re-run fresh; logs in `hidden_files/w51/scratch-fanout-zh-tw-de-dec07/`)

| Gate | Result |
|---|---|
| `run.py` | TOTAL 150, rc=0 (`run-build6.log`); build 6 changed only `p5-youth.svg` vs build 5 |
| `checks.py` | CHECKS PASS, SIMP_ONLY_HITS [] (`checks-build6.log`) |
| `freeze.py baseline` (core) | 8/8 SVGs byte-identical, core untouched (`freeze-baseline3.log`, run on build 5; core not touched since) |
| `freeze.py diff --strict-cjk` | rc=1 — ADJUDICATED PASS (see below; `freeze-diff6.json/log`) |
| `p8.py extract --total 150` | 150/150 (`p8-extract6.json/log`) |
| `p8.py compare` vs core | CLEAN, missing=[] extra=0 keydiff=[] (`p8-compare6.json/log`) |
| `occlusion_audit.py` | selftest OK, **0 flags** (`occlusion6.json/log`) |
| `spill_sweep.py` | **0 SPILL**, 159 OBSERVE (`spill6.log`) |
| `boxtitle_check.py` | 49 titles, 803 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal** (`boxtitle6.log`) |

**Freeze adjudication (rc=1, same as W50):** multiset-counted added CJK = 20 (德/語 badge + footer name; 《/》 ×2 each on P6/P8 from line re-flow). Set-level check: **edition CJK charset − core CJK charset = ∅** — zero truly new CJK characters; all 20 are characters already present in the core. Removed 22 CJK chars are the replaced Chinese explanation layer, expected. Added Latin strings (547) are the German explanation layer itself, expected for a fan-out.

**Stale-log note:** the previous builder's logs (`checks-build3`, `freeze-diff`, `occlusion`, `spill`) showed 1 COVER flag + 3 SPILLs; those were stale — they predate build 4 (13:43), which shortened the P2 F-MAIL text (`LINE-Konto verknüpft? Schreib uns!`, now fitting its box). Fresh build-5/6 gates show 0 flags / 0 SPILL.

## 5. Render / PDF / visual verification — DONE (2026-12-07 15:18–15:23 UTC)

- Render lock claimed 15:18:08Z (pid 31963, memory available 1,419 MB ≥ 500 MB gate), released via trap after render; `render.py` rc=0, `webpdf.py` rc=0.
- Print PDF `Lucerna-VOL8-zh-tw-de.pdf`: **12,077,455 B**, SHA-256 `42777329304b977143a5a508bbed427398373c0ab1694472a208f258668f69d6`.
- Web PDF `Lucerna-VOL8-zh-tw-de-web.pdf`: **2,188,968 B** (< 7 MB), SHA-256 `1dc5f2712f5b41a4ebb104a235fae77956bbc05676831c8309f97f60b454d438`. webpdf reports 50,847 text bytes.
- **8 pages each.** Per-page minimum font (PyMuPDF), print and web identical: P1 12.0 · P2 11.62 · P3 11.62 · P4 11.62 · P5 11.62 · P6 12.75 · P7 11.62 · P8 9.75; overall minimum **9.75pt** (P8 answer keys, SOP §1.1 floor); 0 spans below 9.75pt on either PDF.
- **`pdftotext` print vs web identity:** both 109,484 B; whitespace-normalized character multiset identical (26,982 chars each).
- **`.text.md` export** (`export_zhtw_textmd.py`, from SVG text layer): `2026-w51-zh-tw-de.text.md`, 55,394 B, SHA-256 `ceaf92945493af882a408636fa7d8dc4db811ae30fdca2f1f1f948266687d93c`. vs print-PDF text layer (blank-normalized multiset): pdf-only chars are just the `Lucerna` masthead/footer wordmark (stripped by the exporter per DE precedent); md-only chars are markdown structure (`#`, `## Page N — …`) + the H1 title line; **zero CJK or digit differences** apart from the heading digits (VOL.8, Page 1–8).
- **Visual check of all 8 rendered cards** (contact sheet + all 8 cards at half size + full-res close-ups of both round-1 fix regions): masthead, headlines, columns, images, boxes and P8 keys all in place; **no overflow, overlap, cut-off text, or occlusion** on any page. Fix regions verified at full resolution: P5 `練習例子　Übungsbeispiel` box fits; P5 blueberry gloss `Makrelenhecht (秋刀魚)` fits inside its column. P2 weather box (TO-FILL) and P2 `你呢？` box (`LINE-Konto verknüpft? Schreib uns!`) both fit inside their boxes. P4/P6 timeline charts render with dots and date labels in place.

## Verdict

**PASS** — Round 1 complete: 2 findings, both fixed in source, rebuilt (build 6), re-gated green, rendered, and visually verified. No open findings. Files: print + web PDFs, 8 cards, `.text.md`, `ABSTRACT.txt`, `WEEKLY-KIT.md` all in the edition dir.
