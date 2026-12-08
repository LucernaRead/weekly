# Independent proofread — round 5 (build 6, correction build) — W51 zh-tw-en

- Edition: `2026-w51-zh-tw-en` (Traditional Chinese × English, VOL.8)
- Build: 6 (cascade fix of the Hi-Life 10-share mechanism, ported from core build 10)
- Proofreader: independent round 5, fresh from scratch; did not build this edition.
  Builder's self-proofread (`proofread-round4-self.md`) was not trusted; every
  gate below was re-run by me and every fact re-checked against sources.
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-en-b6-r5-dec08/`
- Date: 2026-12-08. SOP: `hidden_files/w51/SOP-2026-w51.md` §8.

## 1. SHA verification (measured by me, `sha256sum`)

| File | Bytes | SHA-256 measured | Claimed | Match |
|---|---|---|---|---|
| `Lucerna-VOL8-zh-tw-en.pdf` (print) | 12,086,284 | `1dd766bb9c0f4eae8edc75897309f7a01432beff91046678172e79e013a0a741` | same | YES |
| `Lucerna-VOL8-zh-tw-en-web.pdf` (web) | 2,197,620 | `e99ea2c891d835838d90ccbd0263f0c07c2bdf502cc246df434dda5d66d5426f` | same | YES |
| `2026-w51-zh-tw-en.text.md` | 55,248 | `29c34f871e6a2c8f302da9075501e3aba0db90f10cf515a5139d98df326c120e` | same | YES |
| `ABSTRACT.txt` | 326 | `cf268d49a3f0b1bbb2181c96d990c56af9354ae97a55d6dad871fa7d50baf7d2` | `cf268d49…` | YES |
| SVG hashes | — | p1 `868e1afe3fa7`, p2 `1c910397a8c9`, p3 `84bc443eea4f`, p4 `951b3dcfdd5f`, p5 `180e8660269d`, p6 `f96b786791ee`, p7 `ae14c6b44d0a`, p8 `413d499b93c5` | KIT §Delivered files | YES, all 8 |

Core build 10 reference SHAs in the KIT also verified against the core dir:
print `ebc735e36c97225c12de5697d9c2795d76f9f72e6e6ced42ee7d888c6fa43f6c`
(12,315,130 B), web `ffb21ae664c6ad0f96b5275ee293f37047b905e34fb3301e2b62768872af15ea`
(2,421,652 B). Both match.

## 2. Gates re-run by me (scratch copy, OUT repointed to scratch svg dir)

All tools run from the repo venv (`tools/venv/bin/python`); outputs in my scratch dir.

- **`run.py` (rerun from scratch copy):** rc=0, TOTAL 150, by level
  A2 44 / B1 74 / B2 32, by page P1 10 · P2 18 · P3 18 · P4 18 · P5 18 ·
  P6 18 · P7 12 · P8 38, by type 單選 67 · 完成句子 54 · 配對 16 ·
  完形單選 12 · 寫作 1. Zero FLOW OVERFLOW / HEAD TOO WIDE.
  Re-run SVGs are 8/8 byte-identical to the delivered SVGs
  (`run-r5.log`; `rerun/svg/`).
- **`checks.py` (ran it myself, rc=0):** all 8 P7 quotes exactly 2× each,
  SIMP_ONLY_HITS [], P4 dots `[188.0, 483.88, 1075.62, 1371.5]` = expected,
  P6 dots `[188.0, 385.25, 582.5, 977.0, 1371.5]` = expected.
  **CHECKS PASS** (`checks-r5.log`).
- **`freeze.py diff` build 5 → build 6 (my run, rc=0):** ONLY p5
  +33/−11 strings; p1–p4, p6–p8 +0/−0. Added CJK 46 chars, all inside the
  split wording (現金獎 line, 登錄/開卡 wording). (`freeze-diff-r5.log`,
  `freeze-diff-r5.json`.) Build-5 baseline used:
  `scratch-fix-zh-tw-en-10share-dec08/freeze-baseline-build5/svg/`.
- **`p8.py extract --total 150` (my run):** noted set = 150 of 150
  (parse: lines). (`p8-extract-r5.log`, `p8-extract-r5.json`.)
- **`p8.py compare` vs build 5 (my run):** CLEAN, missing [] extra_count 0
  uncertain [] **keydiff []**. (`p8-compare-b5-r5.log`.)
- **`occlusion_audit.py` vs core (my run, rc=0):** selftest OK (all 6 planted
  classes fired, clean controls silent); edition 0 flags; core 0 flags;
  NEW vs core: 0. (`occlusion-r5.log`.)
- **`boxtitle_check.py` (my run, rc=0):** 49 titles, 794 body lines,
  0 DEFECT, 0 OBSERVE, 0 marginal. (`boxtitle-r5.log`.)
- **`spill_sweep.py` (my run, rc=0):** 42 boxes, 158 candidates,
  **0 SPILL, 158 OBSERVE** — identical count and same non-spill class as
  build 5 (adjacent captions / exercise stems beside boxes, e.g. the
  P5 fiche-adjacent runs at x=538.5). (`spill-r5.log`.)
- **D2 eaten-space scan (my run, `d2_scan.py`):** 0 leading-space,
  251 trailing-space — identical total to build 5, structural
  (wrap fragments such as `12/14 `, `A. `, P8 key notes). (`d2-scan-r5.log`.)
- **PDFs (measured with the venv PyMuPDF):** both 8 pages, 1462.5×2025 pt;
  per-page min font [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt
  in both PDFs — identical to build 5 and the core; 0 spans below the
  9.75 pt W50 floor.
- **`pdftotext -layout` print vs web:** BYTE-IDENTICAL, 114,794 bytes each —
  exactly as the KIT claims. (Plain `pdftotext` without `-layout` differs by
  one blank line in the P1 masthead strip ordering — "香港" / "TAIWAN AND
  HONG KONG" block order; 50,616 vs 50,617 bytes. This is a webpdf.py text
  ordering artifact, not a content difference: I verified the FINAL core
  build 10 shows the same plain-pdftotext ordering difference. The
  established `-layout` gate passes byte-identically. Not a defect.)
- **`.text.md` export reproduced:** I re-ran `export_zhtw_textmd.py` from the
  delivered SVGs; output is byte-identical to the delivered file
  (SHA `29c34f87…`). Diff vs build-5 `text-build5.md` touches only the
  lucky-bag para/gloss rewrap and the new 現金獎 fiche line (93 diff
  lines, all P5). (The export script prints `len(text)` = 37,147 — a
  character count, not the 55,248-byte file size; the log line is
  mislabelled, the file itself is correct.)

## 3. P8 last baseline — measured by me from PDF span origins

PyMuPDF on the print PDF, page 8, last body spans before the footer:

- Last body baseline **1907.46 pt** = SVG **2543.28** (runs `工展會` /
  `has over 900 stalls.`, ex. 74 key note) — confirmed from the SVG side
  too (max body y = 2543.28, footer runs at y = 2624.0).
- Footer baseline **1968.0 pt** = SVG 2624.0.
- Clearance **60.54 pt** = 80.72 SVG units. Inside the 2560 line.
- Identical to build 5, as claimed. (1907.46 × 4/3 = 2543.28 exactly.)

## 4. The build-6 change, verified from the sources (not the brief)

`content56.py` para :32, gloss :34, fiche lines 126–128 only; p5 only.

- Para :32 (edition SVG, P5 col 2): 「萊爾富2027羊年福袋12月1日開賣，一袋249元、
  限量10萬袋。登錄序號抽台積電股票1張（2名，約231萬元）及現金1萬元（20名），
  2027年2月19日開獎；開卡立即抽台積電股票10股（300名），當場揭曉。」
  Byte-identical to core build 10 `content56.py:32` (grep: 1 occurrence in
  each file). Build-5 wording ("登錄序號可以抽台積電股票1張（2名，約231萬元）
  及10股（300名）") is gone from all SVGs and sources.
- Gloss :34: "Register the serial number for a draw of 1 TSMC share
  (2 winners) or NT$10,000 cash (20 winners), drawn Feb 19, 2027; opening
  the card is a separate instant draw for 10 TSMC shares (300 winners),
  revealed on the spot." — split in English, correct.
- Fiche (right column, box x=1439.5 y=1841.6 w=422.5 h=648): 開賣 12月1日 /
  限量 10萬袋 / 頭獎 台積電股票1張，2名 / **現金獎 1萬元，20名** /
  二獎 台積電10股，300名，開卡立即抽 / 登錄抽開獎 2027年2月19日 /
  English: "Lucky bags: NT$249, 100,000 bags. Top prize: 1 TSMC share
  (2 winners); NT$10,000 cash (20 winners). Registration draw Feb 19, 2027;
  instant draw at card opening: 10 shares (300 winners)."
  Box arithmetic exact: 1841.6 + 648 = 2489.6 = last English baseline
  2466.5 + 23.1 padding. The fiche renders fully inside the box on the
  P5 card (viewed); no spill.
- Stale-wording grep over all SVGs + sources (`可以抽台積電`,
  `及10股（300名）` as a single-draw phrasing): **no hits**.
- Untouched as claimed: para :33 (序號登錄12月9日到2027年2月17日，
  2027年2月19日開獎) — verified in `content56.py:33`; ex. 70 registry key
  **C** (「福袋頭獎是什麼？」C. 台積電股票1張; distractors A. 10股台積電 /
  B. 10萬元 remain valid — 10股 is now the instant-draw 二獎, cash is
  1萬元 not 10萬元); ex. 76 registry key **2月19日**
  (`content56.py:68`, 完成句子, note "The lucky-bag draw is Feb 19, 2027.");
  ex. 90 key C, ex. 97 key 四分之一, ex. 128 key C (build-5 spoonbill fix
  intact). P8 keys footer: 70. C, 76. 2月19日, 82. d, 90. C, 97. 四分之一,
  128. C — all consistent with the stems.

## 5. Fresh fact checks (sources fetched by me, 2026-12-08)

(a) **10-share split** — CONFIRMED.
`https://applealmond.com/posts/334947`: 「抽獎分為「序號登錄抽大獎」及
「開卡立即抽」兩種方式。」第一重登錄序號抽：台積電股票1張（2名）+
現金10,000元（20名），2027年2月19日15:00開獎，登錄 12/9–2/17；
第二重開卡立即抽：台積電股票10股（300名），與登錄抽出的整張股票
「是不同獎項」；FAQ Q3 confirms both. CTEE
(`https://www.ctee.com.tw/news/20261203701918-431401`) confirms the
same split and the 約231萬元 figure (TSMC 2,315元 × 1,000股).

(b) **冬至 Dec 22, 2026** — CONFIRMED. December solstice Tue 22 Dec 2026,
04:50 Taiwan time (20:50 UTC Dec 21) — timejones Taipei/Tainan pages;
P7 VOL.9 preview 「冬至12月22日」 correct.

(c) **Hi-Life 249元福袋 on sale Dec 1** — CONFIRMED. Same applealmond
source: 「249元羊年福袋已於12月1日率先開賣」, 10萬袋; 發財卡 12/9.
P5 para/fiche/gloss all say 12月1日 / Dec 1. Correct.

(d) **Spoonbill 四分之一** — CONFIRMED. 2026 census (Taiwan Wild Bird
Federation / bird.org.tw): global 7,746, Taiwan 4,719, Tainan 2,034;
2,034 ÷ 7,746 = 26.3% ≈ one in four. P6 para, Notes ("About a quarter"),
數字一覽, ex. 90 (key C), ex. 97 (四分之一), ex. 128 (key C) all
consistent; distractor 三分之一 stays in ex. 90/128.

(e) **平安夜滿月 Dec 24** — CONFIRMED. Taipei Astronomical Museum via
travel.taipei: 12月24日平安夜迎來「自2018年以來的最大滿月」
(8 years), full moon 09:28. P7 preview 「平安夜8年最大滿月12月24日」
correct.

Weekday audit (my own `date -d`, Asia/Taipei): Dec 14 Mon, Dec 15 Tue,
Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 22 Tue,
Dec 24 Thu, Dec 30 Wed, Dec 31 Thu, 2027-02-19 Fri. All weekday claims
in the edition agree (P1 12/14 週一, P3 12/15 週二 / 12/16 週三 /
12/18 週五 / 12/20 週日, P4 12/20 週日, P8 D 12/14 週一 / 12/20 週日,
P2 LINE 12/31 週四, 50嵐 12/30 週三). The P8 reading passage I first
misread at card scale as 「12月14日（週日）」 in fact reads
「12月14日（週一）」 — verified in the SVG runs and `content8.py:73`.

## 6. Full text proofread (all 8 pages)

I read the full visible text (SVG text layer, `full-text-r5.txt` in my
scratch dir) end to end and viewed all 8 rendered cards
(`cards/p1-front.png` … `p8-test.png`) myself. Spot-verified keys against
stems for every exercise family; p8 extract + compare (above) covers the
printed keys mechanically.

- P1: lead (Geminids peak Dec 14 22:00, ZHR 150, moonset 21:33, Phaethon),
  film duel, meteor file, This week, Word of the week, ex. 1–10 — all
  consistent; keys 1.B 2.C 3.A 4.B 5.150 6.法厄同 7.極大期 8.IMAX 9.18
  10.2 correct.
- P2: warm winter (31–32°C, 14°C threshold, 30-yr average Dec 8, no first
  cold air mass as of Dec 7), LINE deadline Dec 31 23:59, 健康幣 Dec 1 /
  1,000 / 15,000+ / ~96萬 / ~29.9萬, 50嵐 Dec 30 +5 (珍珠紅茶 40→45).
  Headline has no stray 「了。」 (build-3 fix intact). Weather box
  TO-FILL present — known core open item, see §8.
- P3: film duel, Monet caption corrected (「美國芝加哥藝術學院藏。圖中這幅
  並非富邦美術館展出的版本。」 + Art Institute of Chicago credit),
  concerts, Taichung carnival, Taoyuan German market (73 booths, 15 local,
  中正路1188號). Ex. 29–46 keys correct.
- P4: marathon Dec 20 06:30, 9,000/19,000/~28,000, breakfast run Dec 19,
  Braves/TPBL/HBL/WTT schedule; timeline dots verified by checks.py;
  ex. 59 key C (Dec 19 = 3 events: two basketball games + breakfast run)
  correct; ex. 60 key B (4 days) correct.
- P5: split wording renders correctly in Chinese para, English gloss and
  both fiche languages (see §4); fiche box contains all lines; ex. 65–82
  keys correct; Frieren Nov 24–Jan 3 / DoReMi Dec 4 / Bocchi Nov 13 /
  工展會 Dec 12–Jan 4 dates correct.
- P6: warm-winter numbers, spoonbill 四分之一 (see §5d), timeline;
  ex. 83–100 keys correct.
- P7: A2/B1/B2 word columns, error clinic (3 real mistakes, corrections
  correct), 越……越…… frame, readers' corner (editor's example letter +
  deferral disclosure, correctly labelled), 8 quotes verbatim from this
  issue's articles (checks.py: each exactly 2×), VOL.9 preview
  (冬至12月22日 / 平安夜8年最大滿月12月24日 — see §5b/e).
- P8: sections A–F, all 150 keys present with a short note each
  (extract 150/150); writing model 140 chars (run.py: MODEL chars 140);
  last baseline measured in §3. Ex. 113–150 keys re-checked against stems
  (e.g. 113.A, 114.A, 115.B, 116.A, 117.A, 118.B, 124.A, 128.C, 139.C,
  140.C, 141.C, 142.A, 143.C, 144.B, 145.A, 146.B, 147.B, 148.A, 149.B,
  150.✓) — all correct.

## 7. KIT §5 MCQ key balance — recounted by me

From the registry (in-process rerun, `bslib4.REG`) and independently from
the P8 printed keys (`p8-extract-r5.json`): 79 MCQs,
**A 27 / B 25 / C 27**. Matches the builder's claim and the KIT; unchanged
from build 5. (A grep over single-line `f.ex` calls alone gives 51 — it
misses multi-line calls; the registry count is authoritative.)

## 8. FIX-LOG integrity — verified by me

- Current `FIX-LOG.md`: **31,325 B**, as claimed.
- First 21,125 bytes are **byte-identical** to the freeze build-copy
  (`freeze-baseline-build6/build-copy/FIX-LOG.md`) — `cmp` clean.
- The remaining 10,200 bytes are **byte-identical** to
  `fixlog-build6-append.md` in the fix scratch dir — `cmp` clean.
  21,125 + 10,200 = 31,325. The wipe-and-restore therefore lost nothing.
- History complete with no gaps: cascade fix (core build 6 + build 7) →
  correction build 5 (冬至 / 福袋 Dec 1 / spoonbill) → cascade fix build 6
  (10-share split), each with pre-edit verification, fix detail, re-render
  gates and old→new SHAs. Build numbering is explicit (build 5 recorded
  as the correction after the unnumbered cascade fix).
- Note (observation, not a defect): the wipe/restore incident itself is not
  mentioned anywhere inside `FIX-LOG.md` — the file's content is complete
  and verified, but the incident left no trace in the log. No action
  needed for this edition's verdict.

## 9. Round-3 observations carried over (NOT issues, do not fix)

- **Shared `.text.md` export header** (week slug, "production source
  manuscript (build-dir sources)", build source file names, "from the
  exercise registry", "## Page P1" headings): the shared `export_text.py`
  template, byte-identical in every sibling and already in all published
  editions. Settled adjudication — a systemic template observation, NOT a
  defect for this edition. I did not rewrite the header and it does not
  block this verdict.
- **P2 weather box TO-FILL** (Dec 14–20 daily temperatures, marked 待補):
  known core open item, to be filled after the CWA forecast ~Dec 13.
  Printed as-is by design; not a defect.
- **《復聯5》 "系列重啟後的第一部"** (P3 para): loose wording, as noted in
  round 3; the English gloss does not repeat it ("a series first outside
  IMAX"). Observation only, per the task brief.

## 10. Files produced by this round

- This report: `proofread-round5-independent.md` (edition dir).
- Scratch (logs + rerun + full-text dump):
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-en-b6-r5-dec08/`
  — `run-r5.log`, `checks-r5.log`, `freeze-diff-r5.log/.json`,
  `p8-extract-r5.log/.json`, `p8-compare-b5-r5.log/.json`,
  `occlusion-r5.log/.json`, `boxtitle-r5.log`, `spill-r5.log`,
  `d2-scan-r5.log`, `full-text-r5.txt`, `export-r5.log`, `text-r5.md`,
  `rerun/` (re-run sources + 8/8 byte-identical SVGs).

No commit, no push, no lint, no other edition or the core touched. No Discord.

**Verdict: FINAL — 0 issues.**
