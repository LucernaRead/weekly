# Independent proofread — round 3 — W51 zh-tw-ko build 8

Date: 2026-12-08. Proofreader: independent round-3 agent (did not build or fix
this edition). Scope: full SOP §8 independent proofread from scratch of
build 8 (Hi-Life 福袋 12/1 + spoonbill 四分之一 cascade fixes on build 7).
Edition dir: `production/2026-w51/2026-w51-zh-tw-ko/`. Scratch/logs:
`hidden_files/w51/scratch-proof-zh-tw-ko-r3-dec08/` (`run-r3.log`,
`checks-r3.log`, `registry-r3.txt`, `freeze-baseline-r3.log`,
`freeze-diff-r3.json/.log`, `p8-extract-r3.log`, `p8-compare-r3.log`,
`occlusion-r3.log`, `boxtitle-r3.log`, `spill-r3.log`, `print-r3.txt`,
`web-r3.txt`, `p8-measure-r3.log`, `p8-keymap-r3.log`, `p8-footer-r3.log`,
`keycheck-r3.log`, `textmd-repro2-r3.md`, `svg-build8.sha256`).

## 0. Correction to the brief (read first)

The brief (and `FIX-LOG.md` §BUILD 8, `WEEKLY-KIT.md` §3.4, and the
builder's self-proofread `proofread-cascade-build8-dec08.md`) label the P8
spoonbill MCQ key change as **"ex. 122"**. That number is wrong. The
spoonbill P8 MCQ is registry **ex. 128**; ex. 122 is the Monet ticket-price
MCQ ("莫內展全票幾元？", key C, unchanged since build 6). Evidence:
`registry-r3.txt:156` — `128 P8 B2 單選 key='C' note='전 세계 저어새의 약
4분의 1이…'`, vs line for 122 — `122 P8 B1 單選 key='C' note='모네전 정가는
NT$500이다.'`; SVG joined text: `128. C — 전 세계 저어새의 약 4분의 1이…`
and `90. C — …`, `97. 四分之一 — …`; the core's own FIX-LOG says ex. 128
throughout (`core-zh-tw/FIX-LOG.md:383,418,439,456,461,500`). The fix itself
is applied at the right place (ex. 128) in every layer — only the exercise
number in the edition's fix record is mislabelled. This is a documentation
error in `FIX-LOG.md`/`WEEKLY-KIT.md`, not an edition defect; it does not
block FINAL, but the coordinator should correct the label (122 → 128 in
`FIX-LOG.md:582`, `WEEKLY-KIT.md` §3.4, and the build-8 self-proofread) so
a future verifier checks the right key. The verdict below counts edition
defects; this observation is recorded here and in §9.

A second untraceable brief figure: "build 7 measured 1911.9 pt" for the P8
last baseline. No `1911.9` occurs anywhere in the edition record (grep over
the whole edition dir). Round-2 independent measured **1917.5 pt**, and my
fresh measurement reproduces 1917.5 pt exactly (see §6). The brief's 1911.9
cannot be confirmed; the measured value is 1917.5 pt.

## 1. SHAs — all match the brief exactly

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-zh-tw-ko.pdf` (print) | 13,537,320 | `498349ab060f17f96e3d84971c00e18afcce08aecbcf1bdacda906683f362a5b` |
| `Lucerna-VOL8-zh-tw-ko-web.pdf` | 2,397,567 | `95635f81a3f83ad8a123ff22b8bcb8a78128120d7680fe3de1d73ab9f359b69b` |
| `2026-w51-zh-tw-ko.text.md` | 61,943 | `4b703eddd0977370758bb439bc0a95c81d20c7e397bc47d8744556a0cac7e996` |
| `ABSTRACT.txt` | 303 | `963c73927dbd9820c4fc221eda273264ecb8bbaa9baca527091802dec7b17c08` |

Print/web `pdftotext -layout` byte-identical (98,932 bytes each).
ABSTRACT is the unchanged Korean single line, practice framing.

SVG hashes vs `WEEKLY-KIT.md` §5 — all 8 match exactly (recomputed by me,
`svg-build8.sha256` in scratch):

- p1 `daa737b1…`, p2 `6e1f34d2…`, p3 `8e09223b…`, p4 `13a79f95…`,
  p5 `3e5998d5…`, p6 `b40e5491…`, p7 `17badd9b…`, p8 `8514ca91…`
  (full hashes in `svg-build8.sha256`).

Diff vs build-7 SVG copies (build-8 scratch dir, byte-compared by me):
**only p5, p6, p8 changed; p1–p4, p7 byte-identical.** The p5 diff is
exactly three single-character changes `9` → `1` (article date, gloss
date, fiche date). The p6 diff is `三分之一` → `四分之一` ×2 (para, fiche)
plus gloss `3` → `4`. The p8 diff is keys 90 B→C + note `3` → `4`,
key 97 `三分之一` → `四分之一` + note, key 128 B→C + note — and nothing
else (key-label diff across the whole P8 key list: only 90 and 128 changed).

## 2. Fix 1 — Hi-Life 福袋 on-sale date 12月9日 → 12月1日: VERIFIED

Source (`content56.py`): `:32` para
「萊爾富2027羊年福袋12月1日開賣，一袋249元、限量10萬袋。」; `:34` gloss
「라이프마트 2027년 양의 해 럭키백은 12월 1일 판매 시작, …」; `:123` fiche
「開賣：12月1日，一袋249元」. Untouched: `:33` registration
「序號登錄12月9日到2027年2月17日，2027年2月19日開獎。」

Counts (re-run by me, both PDFs + SVG + export):

| String | Print | Web | SVG p5 | text.md (flat) |
|---|---|---|---|---|
| `12月1日開賣` | 1 | 1 | 1 | 1 |
| `12月9日開賣` | 0 | 0 | 0 | 0 |
| `開賣：12月1日` (fiche) | 1 | 1 | 1 | 1 |
| `序號登錄12月9日到2027年2月17日` | 1 | 1 | — | 1 |
| `2027年2月19日開獎` | 1 | 1 | — | — |
| `12월 1일 판매 시작` (gloss) | wrapped ll.430–431* | same | 1 (joined) | 0† |

\* In the `-layout` dump the gloss wraps as 「…12월 1」 / 「일 판매 시작…」
(`print-r3.txt:430-431`); the date is intact. † The export stores Korean
per-syllable, so the joined Korean date reads 0 in `.text.md` — PDF text is
authoritative, as briefed.

Every remaining `12月9日` in the print text is a different, correct fact:
registration `序號登錄12月9日到2027年2月17日` ×1 and WTT
`WTT香港總決賽12月9日到13日` ×1 (plus Korean gloss `12월 9일부터 13일까지`
×1). No stray Dec-9 on-sale date anywhere.

Fresh-checked (2026-12-08 sources): applealmond.com table —
羊年福袋 NT$249, **12/1**, 10萬袋; 發財卡 NT$100, 12/9, 100萬張; 3C福袋
NT$799, 12/9; 序號登錄 2026/12/9 00:00–2027/2/17 23:59; 開獎 2027/2/19
15:00. CTEE 2026-12-03: TSMC 1張 (2名, NT$2,315 → 約231萬元), 10股
300名. The edition matches all of it.

## 3. Fix 2 — Spoonbill fraction 三分之一 → 四分之一: VERIFIED

Source: `content56.py:147` para 「全球約四分之一的黑面琵鷺選擇在台南過冬。」;
`:149` gloss 「전 세계 저어새의 약 4분의 1이 타이난에서 겨울을 난다。」;
`:190` ex. 90 key `"B"` → `"C"` (note 4분의 1); `:210` ex. 97 key
`"三分之一"` → `"四分之一"` (note 4분의 1); `:231` fiche
「黑琵：全球約四分之一在台南過冬」; `content8.py:49` P8 B2 單選
(ex. **128**, see §0) key `"B"` → `"C"` (note 4분의 1). Distractor
`B. 三分之一` stays in both MCQ stems (`content56.py:191`,
`content8.py:50`).

Counts (re-run by me):

| String | Print | Web | SVG p6 | SVG p8 | text.md (flat) |
|---|---|---|---|---|---|
| `四分之一` | 5 | 5 | 3 | 2 | 5 |
| `三分之一` | 2 (both MCQ B distractors) | 2 | 1 | 1 | 2 |
| `4분의 1` | 4 | 4 | 1 (gloss) | 3 (keys 90/97/128) | 0† |
| `3분의 1` | 0 | 0 | 0 | 0 | 0 |

† Same per-syllable export storage as §2; PDF/SVG authoritative.

Keys: ex. 90 **C**, ex. 97 **四分之一**, ex. 128 **C** — in the registry
(`registry-r3.txt:118,125,156`), the P8 SVG key list, and both PDF text
layers (`128. C — 전 세계 저어새의 약 4분의 1이…`). MCQ key balance
(單選 + 完形單選): A 27 / B 25 / C 27 — matches FIX-LOG.

Fresh-checked: HKBWS 2026 International Black-faced Spoonbill Census
(released 2026-03-20): global **7,746**, Taiwan **4,719** (60.9%),
Tainan **2,034** → 2,034 ÷ 7,746 = **26.3% ≈ 四分之一**. The 1/3 figure
is the superseded 2025 census (global 7,081; Tainan 2,439 ÷ 7,081 = 34.4%).

## 4. 冬至 intact, WTT untouched

- `冬至12月22日` ×1 in print/web text; `冬至12月21日` ×0 everywhere
  (source, SVG p7 joined, both PDFs, export flat — export stores it
  per-character: 下週：冬至 / 12 / 月 / 22 / 日).
- `平安夜8年最大滿月12月24日` ×1, untouched. P7 preview line (card p7
  viewed): 「下週：冬至12月22日、平安夜8年最大滿月12月24日、HBL複賽後續，
  還有你們的來信和第8版最佳作文。下週見！」
- WTT `12月9日到13日` (`content34.py:160`, finals Dec 9–13, Kai Tak) ×1 —
  a different correct fact, untouched.
- Fresh-checked: CWA calendar tables / Taipei Astronomical Museum 2026
  almanac — 冬至 2026-12-22 04:50 Taiwan time (2026-12-21 20:50 UTC);
  Dec 22 is Tuesday (no weekday stated in the preview).

## 5. D2 guard intact + D2 junction scan

Re-measured char-level with PyMuPDF in **both** PDFs (identical):
key-52 line, T ink ends **463.2 pt**, space glyph present, 홍 starts
**465.6 pt** — gap **2.37 pt**. `WTT 홍콩` ×2, `WTT홍콩` ×0 in the print
text layer. P8 SVG `홍콩` x = 620.8, unchanged. (Note: this fitz version
stores `chars` on spans, not lines — my script reads them from spans.)

D2 junction scan of the full print text (Latin letter directly abutting a
Hangul syllable): exactly the **10 legitimate abutments** — IMAX관 ×6,
IMAX가 ×1, MIRROR는 ×1, MrBeast가 ×1, F란 ×1. `T홍` absent. No collapsed
space anywhere.

## 6. P8 last baseline — MEASURED from PDF span origins (not the flow cursor)

The KIT/FIX-LOG line "min 106.5 pt, max 1968.0 pt" is the page-wide span
min/max (masthead baseline 106.5 pt; footer text baseline 1968.0 pt), not a
last-key measurement. Measured by me from PDF span origins (both PDFs
identical; `p8-measure-r3.log`, `p8-keymap-r3.log`):

- P8 keys flow in **4 columns** (x = 66 / 404 / 742 / 1080 pt):
  keys 1–39, 40–78, 79–117, 118–150.
- Key 150's own baseline: y = **1713.8 pt**.
- Lowest key-content baseline on P8: y = **1917.5 pt** (key 117's note,
  3rd column, 9.75 pt). — Identical to round-2 independent's measurement.
- Footer rule line: y = **1947.0 pt** (drawing rect, verified by me).
  Footer text baseline: y = **1968.0 pt**.
- Gap: lowest key baseline → footer rule = **29.5 pt**; → footer text =
  **50.5 pt**. Key glyph descenders end ~1920 pt, still ~27 pt clear of the
  footer rule. **No footer intrusion.**

Font minima (PyMuPDF, both PDFs): per-page
[12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt;
0 spans below 9.75 pt — identical to KIT and to the core.

## 7. Gates — all re-run by me from scratch

| Gate | Result |
|---|---|
| `run.py` | RC=0, **TOTAL 150** (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1); **0 FLOW OVERFLOW / HEAD TOO WIDE**. Regenerated SVGs byte-identical to build 8 (deterministic). |
| `checks.py` (edition-local) | **PASS**, RC=0 — 8 P7 quotes exactly 2×; SIMP_ONLY_HITS []; chart dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`). |
| `freeze.py baseline` | RC=0, **8/8** SVGs byte-identical; core SVGs unchanged by the run. |
| `freeze.py diff --strict-cjk` vs core build 9 | rc=1 (expected for a Korean-layer edition), adjudicated **PASS** — TOTAL added CJK **5,039**, **0 non-Hangul** (408 distinct, all Hangul syllables; top 이 217, 다 185, 일 182); 54 added Latin strings, all Korean-note fragments (LINE, NT$, TSMC, MIRROR, TPBL, HBL, INFINITY VISION, VOL.9, P8 key-note prefixes). Per-page totals identical to build 7/8 (`freeze-diff-r3.json` == `freeze-diff8.json` on every page). |
| `p8.py extract --total 150` | **150/150**. |
| `p8.py compare` vs core build 9 | **CLEAN**, missing=[], keydiff=[]. |
| `occlusion_audit.py` | Selftest OK (all 6 planted classes fired), **0 flags**. |
| `boxtitle_check.py` | 57 titles, 1587 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal**. |
| `spill_sweep.py` | 42 boxes, 214 candidates, **0 SPILL**, 214 OBSERVE (log identical to build 8's adjudicated non-spill set). |
| Export re-run | `export_zhtw_textmd.py` reproduces the shipped `.text.md` **byte-identically** (SHA `4b703edd…`). (Note: the script prints a character count labelled "bytes" — 33,823 chars vs 61,943 UTF-8 bytes — a cosmetic log quirk, not a defect.) |

## 8. Full end-to-end read

- **All 150 keys vs registry:** extracted from the flat `.text.md` and
  compared with my fresh `run.py` registry dump — **150/150 present,
  0 mismatches** (`keycheck-r3.log`). Key list in both PDF text layers
  likewise complete (150 key lines found by PyMuPDF on P8).
- **Arithmetic re-checked:** 249+249=498, 10×5=50, 500−400=100,
  32−17=15, 40+5=45, 9,000+19,000=28,000; Dec 15→16 = 1 day,
  Dec 14→15 = 1, Dec 14→20 = 6 days, Dec 16→20 = 4 days; Andy Lau
  4+4+4+4+4 = 20 shows; Dec 19 timeline events = 3 (2 games + breakfast
  run, ex. 59 key C); model essay exactly **140 chars** (requirement
  120–180; key 150's "(140자)" note agrees).
- **Weekdays** (`date -d`, Asia/Taipei): Dec 14 Mon, Dec 15 Tue, Dec 16 Wed,
  Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 30 Wed, Dec 31 Thu,
  Jan 3 2027 Sun, Jan 4 2027 Mon, Feb 17 2027 Wed, Feb 19 2027 Fri,
  Dec 22 Tue, Dec 24 Thu, Dec 9 Wed, Dec 13 Sun, Dec 12 Sat, Dec 1 Tue —
  all as printed. No weekday is stated for the 冬至 preview date or the
  WTT final day, so no weekday claim is at risk there.
- **Facts:** the two cascade facts fresh-checked above (§2–§3); 冬至
  fresh-checked (§4). The remaining facts were fresh-checked by round 2 on
  2026-12-08 and are unchanged by build 8 (only p5/p6/p8 SVGs changed, and
  only at the fix strings — §1); I re-read every article, fiche, quote and
  key in the full print text and found no other factual claim that
  contradicts the round-2 record.
- **Cards — all 8 viewed in full** (`cards/*.png`): p1-front, p2-life,
  p3-culture, p4-sport, p5-youth, p6-deep, p7-lang, p8-test — all in frame,
  no overflow, no overlap, no footer contact. P5 shows 12月1日開賣 in the
  article, gloss and fiche, with registration/draw intact. P6 shows
  四分之一 in the article, gloss and fiche, and ex. 90's options
  (B. 三分之一 distractor kept). P7 shows the 冬至12月22日 preview and all
  8 quotes with page refs. P8 shows ex. 128's stem and the full key list
  (90. C, 97. 四分之一, 128. C visible), key 52 reading `WTT 홍콩`.
  P2 weather box TO-FILL (待補) present as specified — the fill round's
  item, unchanged.
- **Export header:** `# VOL.8 · Traditional Chinese text · Korean
  explanations` + `## Page N — …` headings is the shared export template
  (W50 zh-tw-ko uses VOL.7 with the same shape; W51 zh-tw-ja uses VOL.8
  with "Japanese explanations"). Systemic, not a defect.

## 9. Observations (not edition defects, do not block FINAL)

1. **"ex. 122" mislabel** (see §0): `FIX-LOG.md:582`, `WEEKLY-KIT.md` §3.4
   and the build-8 self-proofread call the P8 spoonbill key change
   "ex. 122"; it is ex. **128**. The edition is correct everywhere; only
   the fix record's number is wrong. Recommend correcting the label.
2. **Brief figure untraceable:** "build 7 measured 1911.9 pt" for the P8
   last baseline appears nowhere in the edition record; the measured value
   is 1917.5 pt (round 2 and this round agree).
3. **Export log quirk:** `export_zhtw_textmd.py` prints `len(text)`
   (characters) labelled "bytes" (33,823 vs 61,943 UTF-8 bytes). Cosmetic
   only; the export itself reproduces byte-identically.
4. P2 weather box TO-FILL remains the fill round's open item (unchanged
   by this build, as specified).

## 10. Issues

None. 0 issues.

**Verdict: FINAL — 0 issues.**
