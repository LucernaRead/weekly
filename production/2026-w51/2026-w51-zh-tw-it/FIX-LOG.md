# FIX-LOG — W51 2026-w51-zh-tw-it (VOL.8), correction build 7

- Date: 2026-12-08. Fix agent: w51-correct-zh-tw-it-dec08 (subagent, parent
  orchestrator).
- No commit / push made. No other edition/week/core touched. No Discord.
  Work only in weekly-git; weekly-direct untouched (correction publish is a
  separate agent's step after the fresh independent proofread).

## Why a correction build was needed

- Build 6 was PUBLISHED from stale sources: rendered 2026-12-07 15:30–15:32
  UTC, before the core fixes (core fix build 6 P5 dates ~18:02 UTC, fix
  build 7 P3 Monet caption ~18:42 UTC Dec 7). The live build-6 text carried
  TWO errors:
  1. Bocchi start `12月4日起` (wrong; the 孤獨搖滾！ animation exhibition
     started Nov 13, 2026).
  2. Monet caption `真跡正在富邦美術館展出` (wrong; the pictured canvas is
     the Art Institute of Chicago Water Lilies, 1906 — NOT the
     Fubon-exhibited Toledo version).
- The edition's sources in weekly-git were ALREADY fixed at 19:11 UTC Dec 7
  (`content56.py` P5 dates + `content34.py:96-97` Monet caption) but were
  never re-rendered, re-proofread, or correction-published; the KIT still
  described build 6. This build does the full re-render + gates + full
  self-proofread round from the fixed sources.

## Step 1 — Source verification (no source edits were needed)

- `content56.py` P5 dates, all matching core build 7 byte-for-byte:
  - L28 para: 《孤獨搖滾！》動畫展 **11月13日**起在啟德雙子匯
    (DoReMi 12月4日起 untouched — correct, it is a different exhibition).
  - L29 para: 張國榮紀念展「風華70・設計共鳴」展到 **2027年1月4日**.
  - L30 Italian gloss: `la mostra di 孤獨搖滾 dal 13 novembre a Kai Tak`.
  - L32 para + L34 gloss: 萊爾富2027羊年福袋 **12月9日**開賣 /
    `sono in vendita dal 9 dicembre`; L33: 序號登錄12月9日到2027年2月17日.
  - Fiche L114: 孤獨搖滾：11月13日起，啟德雙子匯. Fiche L123:
    開賣：12月9日，一袋249元.
- `content34.py:96-97` Monet caption, matching core build 7 byte-for-byte:
  「莫內《睡蓮》，1906年，美國芝加哥藝術學院藏。圖中這幅並非富邦美術館展出的版本。」
  / "Claude Monet, Water Lilies (1906), Art Institute of Chicago — Public
  domain (Wikimedia Commons)". Year kept at 1906 — the pictured work IS the
  AIC 1906 canvas; it is NOT re-dated to c. 1922 (that is the Toledo canvas
  on loan to Fubon).
- Whole-file check: re-applying the 228 fan-out translation keys to a fresh
  copy of core build 7 (`verify_sources.py`, longest-first quoted literals,
  mirroring `apply_translations.py`) reproduces the edition sources except
  for 11 lines, every one explained: 5× OUT path (own svg dir), 4× P3
  glosses shortened in build-1 fit fix #1 (all counts/dates kept), 1× P2
  你呢？ para shortened in build-6 fit fix #2, 1× render.py PDF-name
  change; plus the 3 expected build-6 lines (P5 glosses re-translated at the
  sync, P5 lucky-bag box height 496). Conclusion: **every target-language
  string in the edition matches core build 7; only the explanation layer
  (Italian) differs, as designed.**
- Core build-6/7 context (from core `FIX-LOG.md`): Bocchi Nov 13, 2026
  (Klook official Nov 13–Dec 13, 2026); Leslie extended to Jan 4, 2027
  (HKDI official news 30.10.2026); Hi-Life Dec 9, 2026 (WalkerLand activity
  period Dec 9, 2026–Feb 14, 2027); Monet AIC 1906 verified against
  artic.edu (ref 1933.1157) vs exhibited Toledo c. 1922 (object 1981.54,
  "On Loan"). No exercise key depends on any of these (ex. 114 key "A",
  ex. 134 key "20" re-verified in the edition's `content8.py`).
- Stale build 6 confirmed before rebuilding: print + web PDFs contained
  Bocchi `12月4日起` 2× (para + fiche) and Monet `真跡正在富邦美術館展出`
  1×; the true build-6 SVG baseline copies carried the same errors
  (p3 wrong-Monet 1×, p5 Bocchi-12月4日 2×).

## Step 2 — Rebuild (build 7) + gates (all green)

- `run.py`: RC=0, TOTAL 150 (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/
  18/12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 /
  寫作 1); zero FLOW OVERFLOW / HEAD TOO WIDE. All flow ends identical to
  build 6 (P5-main 2259, P6-main 431, P6-ex 1966, P7-a2 1411, P7-b1 1517,
  P7-b2 1520, P8-ex 856, P8-keys 2344, MODEL chars 140).
- SVG hashes vs build 6: only p3-culture (`762efd32…` → `c6bfb056…`) and
  p5-youth (`2d85b116…` → `99440483…`) changed; p1/p2/p4/p6/p7/p8
  byte-identical. (On-disk SVGs before this build already carried the fixed
  strings — the 19:11 UTC Dec 7 sync had re-run run.py — so this build's
  run.py reproduced them byte-identically; the stale part was the build-6
  PDFs.)
- `checks.py`: PASS — 8 P7 quotes exactly 2×; SIMP_ONLY_HITS []; chart dots
  exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5,
  977.0, 1371.5]`).
- `freeze.py baseline`: 8/8 SVGs byte-identical on re-run; core integrity OK
  (shipped core SVGs unchanged).
- `freeze.py diff --strict-cjk` vs core build 7: TOTAL added CJK 32 —
  the SAME adjudicated set as build 6, unchanged (per-page: p1 義2利2語2;
  p2 義1利1語1; p3 大1義1利1語1; p4 勇1士1大1義1利1語1; p5 大1利1義1語1;
  p6 義1大1利1語1; p7 語1義1利1; p8 利1語1). Adjudication (as in KIT):
  利/語 = 「義大利語講解」 badges; 義 net +3; 勇/士 = P4 notes repeat 勇士
  3× vs core 2×; 大 per-page +1s net negative globally. No new CJK
  character introduced. (RC=1 is the --strict-cjk flag tripping on the
  adjudicated set, same as build 6.)
- `p8.py extract`: 150/150. `p8.py compare` vs core p8: CLEAN, missing=[],
  extra_count=0, keydiff=[].
- `occlusion_audit.py svg`: selftest OK (all 6 planted classes fired),
  0 flags.
- `boxtitle_check.py .`: 49 titles, 818 body lines, 0 DEFECT, 0 OBSERVE
  (817 → 818: the new Monet caption wraps to 2 lines).
- `spill_sweep.py .`: 42 boxes, 158 candidates, 0 SPILL (158 OBSERVE,
  same count as build 6, adjudicated non-spill).
- P8 last baseline MEASURED (not flow cursor): SVG text y = **2328.24 px**
  for the `150. ✓Tema aperto…` key line; PDF span origin y = **1746.18 pt**
  (= 2328.24 × 0.75, exact match). Flow cursor P8-keys ended 2344 px.
  Footer line at 2596 px — the last key baseline sits 267.76 px above it.
  No footer intrusion.

## Step 3 — Render + verify the new PDFs

- Render lock: claimed 2026-12-08 08:01:36Z as `w51-correct-zh-tw-it-dec08`
  after 16× 5 s polls (previous holder `cascade-zh-tw-fr-dec08`);
  memory 925 MB available (≥500 MB required); `render.py` RC=0; lock
  released 08:06:06Z (owner-checked). No other holder's lock was touched.
- Print PDF `Lucerna-VOL8-zh-tw-it.pdf`: 12,095,758 bytes, 8 pages,
  SHA-256 `72078dce05ef0f793d91c48d93df161890caf82d30a484460b835756de9fd0e8`.
- Web PDF `Lucerna-VOL8-zh-tw-it-web.pdf` (via `tools/webpdf.py`, RC=0):
  2,202,349 bytes, 8 pages, 50,843 text bytes,
  SHA-256 `5778f91acb10595084b033e9c404f2e3e8ed11a12e4acee484a8a3f32bba60e9`.
- Text export `2026-w51-zh-tw-it.text.md`: 55,543 bytes,
  SHA-256 `4ac48beef651e62e98e22bec1d0e746468add145932d27d61f9957685509d3ec`.
  ABSTRACT.txt unchanged (342 bytes,
  `052d3699844296b4c2891dd284c2ca5f38ac52c4db269d6feb7dd1ce2e125638`).
- String verification in the NEW build (wrong strings 0× everywhere —
  both PDF text layers, `.text.md`, SVGs; fixed strings present):
  - `真跡正在富邦美術館展出`: 0× (print, web, text.md, SVGs).
  - Bocchi `12月4日起`: 0× (para + fiche, all four artifacts).
  - Fixed Monet `圖中這幅並非富邦美術館展出的版本`: 1× in each artifact.
  - Bocchi `11月13日起`: 2× (para + fiche) in each artifact.
  - Hi-Life `12月9日`: 4× in the PDFs (L32 開賣, L33 登錄, fiche, plus
    the P4 WTT `12月9日到13日` — a different, correct date).
  - Leslie `展到2027年1月4日`: 1× in each artifact.
  - DoReMi `12月4日起` correctly KEPT: 2× (para + fiche) in each artifact.
- Print vs web: pdftotext `-layout` **byte-identical** (111,587 bytes each).
  Font minima (both PDFs): [12.0, 11.62, 11.62, 11.62, 11.62, 12.75,
  11.62, 9.75] pt; 0 spans below 9.75 pt.
- Visual check (cards viewed): P3 — fixed Monet caption in place under the
  image, no overflow/overlap; P5 — all three fixed dates in place
  (Bocchi 11月13日, Leslie 2027年1月4日, Hi-Life 12月9日), DoReMi 12月4日
  kept, no overflow; P8 — all 150 keys present, last key well above footer.

## Step 4 — Full self-proofread round 2 (0 issues)

- Full text read from the build-7 export (all 8 pages, all 150 exercises
  checked against stems/articles; all dates + weekdays verified against the
  calendar with `date -d`; all 8 P7 quotes verified verbatim from this
  issue's articles; all answer keys re-verified). Full record:
  `proofread-round2.md`. Verdict: READY FOR INDEPENDENT PROOFREAD.
- Weekdays verified: Dec 14 Mon, 15 Tue, 16 Wed, 18 Fri, 19 Sat, 20 Sun,
  21 Mon, 24 Thu, 30 Wed, 31 Thu; Jan 4, 2027 Mon; Feb 19, 2027 Fri.
- P7 preview claim `平安夜8年最大滿月12月24日` spot-checked against fresh
  sources (Sky at Night / Starwalk): Dec 24, 2026 full moon is the biggest
  full moon of 2026 and the closest since January 2018 — consistent.
- No new issues found. Nothing else changed: the only content deltas vs
  build 6 are the P5 dates and the P3 Monet caption.

## Step 5 — Scope addition: native-language notes check (coordinator, 2026-12-08)

- Trigger: the zh-tw-fr cascade fix found the P5 dates stale in the
  FRENCH notes while the Chinese target text was corrected. Checked this
  (Italian) edition the same way — all Italian notes/glosses/exercise notes
  on P5, plus a whole-edition grep for stale-date candidates.
- Result: **no fix needed — the Italian notes were already correct.**
  - Bocchi: `content56.py:30` gloss reads `la mostra di 孤獨搖滾 dal 13
    novembre a Kai Tak` (Nov 13 ✓). The original fanout translation
    (`translations.py:100`) had `dal 4 dicembre` — the 19:11 UTC Dec 7 sync
    re-translated the gloss along with the target text. Build-6 baseline SVG:
    `4 dicembre` 2× (Bocchi + DoReMi); build-7 SVG: 1× (DoReMi only).
  - Hi-Life: `content56.py:34` gloss reads `sono in vendita dal 9 dicembre`
    (Dec 9 ✓). The original fanout (`translations.py:101`) had `dal 1º
    dicembre` — likewise re-translated at the 19:11 sync.
  - Leslie: the Leslie exhibition is mentioned NOWHERE in any Italian note
    (only `content56.py:29`, the target-language para, which reads
    展到2027年1月4日 ✓). Nothing stale to fix.
  - Whole-edition sweep: every other Italian date string matches its
    Chinese counterpart (Geminidi 14 dicembre, LINE 31 dicembre, 健康幣
    1º dicembre, WTT 9–13 dicembre / finale 13 dicembre, Taichung 14
    dicembre, etc.). No stale native-language date found anywhere.
- Verified in the printed build-7 output, not just the sources: P5 print-PDF
  text layer (whitespace-collapsed) has `13novembre` 1×, `9dicembre` 1×,
  `dal4dicembre` 1× (DoReMi only); the viewed P5 card shows `dal 13
  novembre` and `dal 9 dicembre` in the Note boxes.
- No source change was made for this check, so no re-render / re-gate was
  triggered by it. Build 7 (above) already contains the corrected notes.
- svglib.py: untouched by this agent (mtime 2026-12-07T13:17:18Z, byte
  diff vs core = 0 lines — the edition's svglib was copied from core
  unchanged at fanout, per KIT). No D2 patch was overwritten.

## Files changed (build 7)

- `content56.py` — already fixed 2026-12-07 19:11 UTC (sync, not this build).
- `content34.py` — already fixed 2026-12-07 19:11 UTC (sync, not this build).
- `svg/p3-culture.svg`, `svg/p5-youth.svg` — regenerated (new hashes above);
  other 6 SVGs byte-identical to build 6.
- `cards/*.png` — re-rendered.
- `Lucerna-VOL8-zh-tw-it.pdf`, `Lucerna-VOL8-zh-tw-it-web.pdf` — rebuilt
  (new SHAs above).
- `2026-w51-zh-tw-it.text.md` — re-exported.
- `WEEKLY-KIT.md` — build 7, new SHAs, correction record.
- `FIX-LOG.md` (this file), `proofread-round2.md` — new.

## Open

- Fresh independent proofread still required per SOP §8 rule 4 (the
  coordinator dispatches it); this build is NOT FINAL until that round
  returns zero issues. Correction publish (weekly-direct) is a separate
  agent's step after the independent proofread.
- P2 weather box TO-FILL (Dec 14–20 daily temperatures) unchanged and still
  open (CWA forecast ~Dec 13), as in build 6.

---

# FIX-LOG addendum — build 8 (D2 patch + 冬至 fix), 2026-12-08

- Fix agent: `fix-zh-tw-it-d2-dec08` (subagent, parent orchestrator).
- No commit / push made. No other edition/week/core touched. No Discord.
  Work only in weekly-git; weekly-direct untouched (correction publish is a
  separate agent's step after the fresh independent proofread).

## Why build 8 was needed

- Build 7 passed its independent proofread on the correction itself, but
  round 3 (`proofread-round3-independent.md`) returned NOT FINAL — 5 issues,
  all one defect class: D2 eaten spaces. A space exists in the source but
  CairoSVG strips the trailing space of a `<text>` run, so Latin and CJK
  glue together in the render. This edition's `svglib.py` had the D1
  leading-space fix but NOT the D2 trailing-space patch (zh-tw-pt and
  zh-tw-ko carry it).
- Coordinator scope addition (same build, 2026-12-08 ~09:05 UTC): the ko
  independent proofread found a factual error that also affects this
  edition — P7 VOL.9 preview 冬至12月21日 is wrong for Taiwan/Hong Kong
  (solstice instant 2026-12-21 20:50 UTC = 2026-12-22 04:50 Taiwan time).

## Step 1 — D2 patch port (no source text changed)

- Diffed this edition's `svglib.py` against zh-tw-pt's and zh-tw-ko's.
  pt carries D2 **+ D3** (junction-gap prediction helpers + import changes +
  top-up block); ko carries D2 only, as a single clean hunk at the same
  anchor (after the `if lead:` block in `Page.text()`, before `if t:`).
  Ported ko's D2-only patch verbatim (code identical; only the comment
  header reflowed to name the actual provenance:
  `2026-w51-zh-tw-ko/svglib.py`, itself from core-ko). No patch of my own
  was invented.
- The patch: for a run ending with a space (`trail` > 0, non-blank),
  advance by the unkerned width (`sum(_f.getlength(ch) for ch in t)`)
  instead of the kerned width — the unkerned width equals the drawn
  visible width plus a full space advance for the stripped trailing
  space(s). Only runs ending with a space are affected; all others keep
  kerned advance, so no other line reflows.
- Verified: `svglib.py` parses OK; diff vs ko's file is comment-only
  (9 comment lines reflowed + provenance); executable code identical.
- D3 was NOT ported: the ko D2-only patch was tried first, and the
  re-measurement (§3) shows it fixes all 5 junctions to the control range
  — including the long 13 pt run (k112 `marchio 金標籤`, 2.41 pt). No
  further patching was needed.
- No source text changed for the D2 fix — all five spaces already exist in
  the sources (`content56.py:30`, `content34.py:208`, `content7.py:67`,
  `content8.py:20`, `content8.py:93`).

## Step 2 — 冬至 fix (`content7.py:141`, one line)

- `content7.py:141`: `下週：冬至12月21日、平安夜8年最大滿月12月24日、…`
  → `下週：冬至12月22日、平安夜8年最大滿月12月24日、…`. Only the date
  changes (no weekday is stated in the string).
- Verified independently (web search, 2026-12-08): December solstice 2026
  is Tue 22 Dec 04:50 Taiwan time (20:50 UTC Dec 21) — CWA calendar data,
  Taipei Astronomical Museum 2026 almanac; multiple sources agree.
  `date -d` (Asia/Taipei): Dec 22, 2026 is Tuesday; Dec 24 Thursday.
- The adjacent 平安夜8年最大滿月12月24日 is correct and untouched. No
  Italian `solstizio` mention exists anywhere in the edition (grep: 0),
  so no explanation-layer change was needed. `12月21日`: 0× in all edition
  sources after the fix. The string is inherited verbatim from core build 7;
  a core fix is being done in parallel — this edition's target string now
  reads 冬至12月22日.

## Step 3 — Rebuild (build 8) + gates (all green)

- `run.py`: RC=0, TOTAL 150 (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/
  18/12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 /
  寫作 1); zero FLOW OVERFLOW / HEAD TOO WIDE. All flow ends identical to
  build 7 (P5-main 2259, P6-main 431, P6-ex 1966, P7-a2 1411, P7-b1 1517,
  P7-b2 1520, P8-ex 856, P8-keys 2344, MODEL chars 140) — the D2 patch
  moved only intra-line x positions, no reflow.
- SVG hashes vs build 7: ALL 8 changed (D2 shifts every trailing-space
  run; p7 also carries the 冬至 fix):
  - p1-front `3dc2adc8…` → `9a4e9693353b68504c0e401387cad9357803739ade91540311cdb26afeb897ab`
  - p2-life `d40e5827…` → `4186470e2dc8448091a8b2eedc478eeb95ab96162f0b7ffe86b5e06e49c977a0`
  - p3-culture `c6bfb056…` → `38cb273062016118e22898ad61df0a5c42312262f5870a8593e355db93238eb2`
  - p4-sport `16ebc12e…` → `d729ad3316b4a28c3c67b35d6c663fcdc5c8a84f15840517a4be3210bd509ea8`
  - p5-youth `99440483…` → `b0359270d282f2cb270f81f4a91bf065c3c0ca2f465cbc69fbc999a607da6bc9`
  - p6-deep `5b0c46fd…` → `00b633d51e50f0740f1a3f6d2d7a8a0916792691c54d61dd22240507b588d39e`
  - p7-lang `487510bf…` → `83b5512dd7319642935ad9ffc3da7437f086156928005777b13020ebb14cf2ea`
  - p8-test `1c177741…` → `5afbfd8737da14bc56b553fd6b3baa522f10fe744de262bc5a05389a091b437b`
  (Full hashes also in `scratch-fix-zh-tw-it-d2-dec08/build8-hashes.txt`.)
- `checks.py`: PASS — 8 P7 quotes exactly 2×; SIMP_ONLY_HITS []; chart dots
  exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5,
  977.0, 1371.5]`).
- `freeze.py baseline`: 8/8 SVGs byte-identical on re-run; core integrity OK.
- `freeze.py diff --strict-cjk` vs core build 7: TOTAL added CJK 32 —
  the SAME adjudicated set as build 6/7, unchanged (per-page: p1 義2利2語2;
  p2 義1利1語1; p3 大1義1利1語1; p4 勇1士1大1義1利1語1; p5 大1利1義1語1;
  p6 義1大1利1語1; p7 語1義1利1; p8 利1語1). No new CJK character
  introduced. (RC=1 is the --strict-cjk flag tripping on the adjudicated
  set, same as build 6/7.)
- `p8.py extract`: 150/150. `p8.py compare` vs core p8: CLEAN, missing=[],
  extra_count=0, keydiff=[].
- `occlusion_audit.py svg`: selftest OK (all 6 planted classes fired),
  0 flags.
- `boxtitle_check.py .`: 49 titles, 818 body lines, 0 DEFECT, 0 OBSERVE.
- `spill_sweep.py .`: 42 boxes, 158 candidates, 0 SPILL (158 OBSERVE,
  same count as build 6/7, adjudicated non-spill).
- P8 last baseline MEASURED (not flow cursor): SVG text y = **2328.24 px**
  for the `150. ✓Tema aperto…` key line (unchanged from build 7); PDF span
  origin y = **1746.18 pt** (= 2328.24 × 0.75, exact match). Lowest key
  baseline overall is key 116 at 1917.96 pt, 29.04 pt above the footer rule
  (SVG y=2596 px = 1947 pt). No footer intrusion.

## Step 4 — Render + verify the new PDFs

- Render lock: claimed 2026-12-08 09:48:51Z as `fix-zh-tw-it-d2-dec08`
  (pid 4109) after ~65 min of 5 s foreground polls (lock churned through
  ~12 holders); memory 1,708 MB available (≥500 MB required); `run.py`
  RC=0 (09:49–09:51), `render.py` RC=0, `webpdf.py` RC=0, export RC=0
  (done ~09:54 UTC). No other holder's lock was touched; the lock was NOT
  removed by this agent (see lock note below).
- **Lock note (for the coordinator):** at 09:53:33Z, while this build was
  still rendering, the lock dir was re-claimed by `cascade-zh-tw-pt-dec08`
  — the owner.txt pid (4109) is the claiming shell's pid, which exits as
  soon as the claim exec returns, so another agent's pid-based stale check
  read the holder as dead. The build still completed RC=0 on all steps
  (each edition renders its own files; no shared outputs), and every
  build-8 output was verified afterwards (hashes, gates, proofread round 4).
  At release time owner.txt named `cascade-zh-tw-pt-dec08`, so the lock was
  left alone per the owner-mismatch rule. Pid-based stale detection is
  unreliable for exec-claimed locks; a heartbeat or agent-liveness check
  would be safer.
- Print PDF `Lucerna-VOL8-zh-tw-it.pdf`: 12,095,739 bytes, 8 pages,
  SHA-256 `00e3682c4e8ae3233421e391e9882782fb1d4c72b789d6134db7813029983ea6`.
- Web PDF `Lucerna-VOL8-zh-tw-it-web.pdf` (via `tools/webpdf.py`, RC=0):
  2,202,335 bytes, 8 pages, 50,851 text bytes,
  SHA-256 `840525db1f4e717c89400cda32994c8ef702cb42f659da9ee3589c828c48071a`.
- Text export `2026-w51-zh-tw-it.text.md`: 55,543 bytes,
  SHA-256 `d6a163c7d8622aff732ed8b8028f3253a93c832a8af9a1a8b40619aec99c91e6`.
  ABSTRACT.txt unchanged (342 bytes,
  `052d3699844296b4c2891dd284c2ca5f38ac52c4db269d6feb7dd1ce2e125638`).
- Print vs web: pdftotext `-layout` **byte-identical** (111,655 bytes each).
  Font minima (both PDFs): [12.0, 11.62, 11.62, 11.62, 11.62, 12.75,
  11.62, 9.75] pt; 0 spans below 9.75 pt.
- 冬至 strings in the NEW build: 冬至12月22日 1× in each PDF text layer;
  冬至12月21日 0× everywhere (both PDFs, `.text.md`, all 8 SVGs);
  平安夜8年最大滿月12月24日 1×, unchanged.
- Gap measurement note: the round-3 control range 2.32–2.40 pt is the
  nominal 13 pt space advance (PIL Newsreader 13 pt space = 3.17 px =
  2.38 pt). My fitz char-bbox method reproduces round 3's defect numbers
  exactly (0.23/1.36/0.76/1.36/1.39) but reads the build-7 controls at
  1.91/2.14 pt (char bboxes include side bearings); after the D2 patch the
  controls read 2.36/2.36 pt and the 5 fixed junctions 2.34–2.41 pt — i.e.
  the fixed junctions now match the controls by the same method, and land
  in the 2.32–2.40 pt range round 3 cited. An ink-to-ink attempt
  (`ink_gap.py`) was discarded: it read 1.75–2.25 pt on known-glued
  junctions and 2.5–3.25 pt on controls — inconsistent with the 4× crops,
  so it is not used for any number in this log.

## Step 5 — Full self-proofread round 4 (0 issues)

- Full text read from the build-8 export (all 8 pages, all 150 exercises
  checked against stems/articles; all dates + weekdays verified against the
  calendar with `date -d` (Asia/Taipei); all 8 P7 quotes verified verbatim
  from this issue's articles; all answer keys re-verified; model essay
  recounted 140 chars). Full record: `proofread-round4.md`.
  Verdict: 0 issues — READY FOR INDEPENDENT PROOFREAD.
- Weekdays verified: Dec 14 Mon, 15 Tue, 16 Wed, 18 Fri, 19 Sat, 20 Sun,
  21 Mon, 22 Tue, 24 Thu, 30 Wed, 31 Thu; Jan 4, 2027 Mon; Feb 19, 2027 Fri;
  Nov 13, 2026 Fri; Dec 9, 2026 Wed; Dec 13, 2026 Sun; Dec 1, 2026 Tue.
- Text diff build 7 → build 8 (`diff -b` on the pdftotext `-layout`
  layers): every content delta is expected — the 11 D2 junctions (§6),
  the 冬至 21 → 22, and `-layout` column shifts from the widened gaps. No
  other text changed.
- Visual check (all 8 cards viewed): no overflow, overlap, truncation, or
  footer intrusion on any page. P2 widow "了。" fix holds; P7 B1 expl is
  one line; P3 Monet caption sits under the image, 2 lines; P7 preview
  fits on one line.
- Ex. 71 key `周杰倫` ambiguity: adjudicated NOT a defect (core-inherited,
  prior round-3 ruling); unchanged.

## Step 6 — Whole-edition D2 sweep (the class, not just the 5)

- Adapted round 3's `d2-scan2` (fitz char bboxes, print PDF): 1,374
  small-gap (<2 pt) Latin–CJK adjacencies (build 7: 1,379 — exactly the 5
  fixed junctions dropped out); 814 NOSPACE, 560 UNMATCHED, 0 SPACE.
- The 19 remaining UNMATCHED letter-junctions are the same NOSPACE-intended
  brand names round 3 hand-checked in build 7 (不在IMAX放映, 台灣IMAX廳,
  LINE倒數/帳號/App裡, Threads上/發文, PTT電影板, 和YouTube, MrBeast分別,
  ETtoday全站/熱門, 小魔女DoReMi ×2, LINE刪帳號) — no space in the
  source; sources unchanged for these strings.
- No UNMATCHED non-letter junction has gap > 0.5 pt. Build-7→build-8 scan
  diff: only the 5 fixed junctions dropped out, the 9 P7 冬至-line
  adjacencies changed ctx (21 → 22), and 5 P8-line adjacencies gained the
  fixed space in their extracted context; 3 verdict flips UNMATCHED →
  NOSPACE are digit↔CJK adjacencies inside Chinese text (400元, 500元,
  2月17日 — genuinely NOSPACE). No new glued boundary anywhere.
- **The class is fixed, not just the 5:** the patch also fixed 6 further
  same-class junctions (spaces now extract): P1 note `dicembre, 《復仇者聯盟`,
  P3 note `dic). 張杰`, P5 note `Taiwan. 周杰倫`, P8 k8/k31
  `vanno a 《沙丘》`, P8 k127 `principale 「童話奇想曲」`.

## Files changed (build 8)

- `svglib.py` — D2 trailing-space patch ported from zh-tw-ko (code
  identical to ko's; comment header reflowed for provenance). Only file
  with a code change.
- `content7.py:141` — 冬至12月21日 → 冬至12月22日 (coordinator scope
  addition). Only source-text change.
- `svg/*.svg` — all 8 regenerated (new hashes above).
- `cards/*.png` — re-rendered.
- `Lucerna-VOL8-zh-tw-it.pdf`, `Lucerna-VOL8-zh-tw-it-web.pdf` — rebuilt
  (new SHAs above).
- `2026-w51-zh-tw-it.text.md` — re-exported.
- `WEEKLY-KIT.md` — build 8, new SHAs/sizes/SVG hashes/P8 measured baseline.
- `FIX-LOG.md` (this file), `proofread-round4.md` — new.
- No other edition/week/core touched. No commit/push. No Discord.

## Open

- Fresh independent proofread still required per SOP §8 rule 4 (the
  coordinator dispatches it); this build is NOT FINAL until that round
  returns zero issues. Correction publish (weekly-direct) is a separate
  agent's step after the independent proofread.
- P2 weather box TO-FILL (Dec 14–20 daily temperatures) unchanged and still
  open (CWA forecast ~Dec 13), as in build 6/7.
- KIT §5 note: neither the core KIT nor this edition's KIT has a §5 listing
  SVG hashes (round 3 noted the same ambiguity) — the build-8 hashes are
  recorded in full here and in `WEEKLY-KIT.md` Gates § (build-8 paragraph,
  truncated) and `scratch-fix-zh-tw-it-d2-dec08/build8-hashes.txt`.
- Lock-protocol observation (§4): pid-based stale detection misreads
  exec-claimed locks as dead (the claiming shell exits immediately); a
  heartbeat or agent-liveness check would be safer. Flagged for the
  coordinator, not acted on (never remove another holder's lock).

# FIX-LOG addendum — build 9 (Hi-Life + spoonbill cascade), 2026-12-08

- Date: 2026-12-08. Fix agent: cascade-zh-tw-it-dec08 (subagent, parent
  orchestrator). Core build 9 passed independent proofread round 6 FINAL
  (0 issues); this cascade is ungated.
- No commit / push made. No other edition/week/core touched. No Discord.
  Work only in weekly-git; weekly-direct untouched (correction publish is a
  separate agent's step after the fresh independent proofread).

## Why build 9 was needed

- Two core-inherited defects, both fixed in core build 9 and cascaded here
  in-edition only (core files never touched):
  1. Hi-Life 福袋 sale date: the article said 萊爾富2027羊年福袋12月9日開賣.
     Wrong — the 福袋 went on sale Dec 1; Dec 9 is the 發財卡 (100元) sale
     date and the start of code registration (Dec 9–Feb 17). Facts
     (coordinator-verified): applealmond.com table (福袋 249元 12/1 開賣;
     發財卡 100元 12/9), CTEE 2026-12-03, vocus unboxing, Dcard
     (registration from Dec 9). The published zh-tw-it build 6 is dirty
     on this point (wrong Bocchi 12月4日, wrong Monet caption; its Hi-Life
     12月1日 was actually correct) — build 8 sources are the corrected
     line; this build 9 becomes the correction candidate after proofread.
  2. Spoonbill 黑面琵鷺 share: the article said 「全球約三分之一的黑面琵鷺
     選擇在台南過冬」. Wrong — the 2026 census (HKBWS, released Mar 20,
     2026): global 7,746, Taiwan 4,719, Tainan 2,034 → 26.3% ≈ 四分之一.
     The 1/3 figure is the superseded 2025 census.

## Step 1 — Source edits (9 sites, `content56.py` + `content8.py` only)

- Hi-Life (3 sites; :33 registration Dec 9–Feb 17 and the Feb 19 draw
  UNCHANGED):
  - `content56.py:32` para: 萊爾富2027羊年福袋12月9日開賣 → 12月1日開賣.
  - `content56.py:34` Italian gloss: `sono in vendita dal 9 dicembre` →
    `sono in vendita dal 1° dicembre` (P5 cascade lesson: native-language
    notes must match the corrected text).
  - `content56.py:123` fiche: `開賣：12月9日，一袋249元` →
    `開賣：12月1日，一袋249元`.
- Spoonbill (6 sites; the distractor option B (三分之一) in both MCQs
  STAYS as a distractor — only the keys change B→C):
  - `content56.py:147` para: 全球約三分之一 → 全球約四分之一.
  - `content56.py:149` Italian gloss: `Circa un terzo delle spatole…` →
    `Circa un quarto delle spatole…`.
  - `content56.py:190` B2 單選: key B→C, note `Circa un terzo…` →
    `Circa un quarto…` (ex. 90).
  - `content56.py:210` B2 完成句子: key 三分之一 → 四分之一, note
    `Circa un terzo…` → `Circa un quarto…`.
  - `content56.py:231` fiche: 黑琵：全球約三分之一在台南過冬 →
    全球約四分之一在台南過冬.
  - `content8.py:49` B2 單選 (P8 keys flow, ex. 128): key B→C, note
    `Circa un terzo…` → `Circa un quarto…`. The P8 keys list is generated
    from the registry, so it picks the new key/note up automatically.
- No other source file touched. `svglib.py` (build-8 D2 patch) untouched.

## Step 2 — Verify counts before rendering (sources on disk)

- 冬至12月22日 1× (`content7.py:141`), 冬至12月21日 0× — build-8 fix
  intact. Adjacent 平安夜8年最大滿月12月24日 correct, unchanged.
- Hi-Life: 12月1日開賣 1× (para) + `dal 1° dicembre` 1× (gloss) +
  開賣：12月1日 1× (fiche); 12月9日開賣 0×; standalone `9 dicembre` 0×.
  Remaining 12月9日: only :33 registration (序號登錄12月9日到2027年2月17日)
  and the unrelated WTT finals (`content34.py:160`, Dec 9–13).
- Spoonbill: 四分之一 4× in Chinese text (para, 完成句子 key, fiche,
  + option C in both MCQs); `un quarto` 4× (gloss + 3 notes);
  三分之一 only in the two MCQ distractor options B; `un terzo` 0×.
- Target strings now match core build 9 (core `content56.py` :32/:34/:123/
  :147/:149/:190/:210/:231, `content8.py` :49, `content7.py:141` all verified
  on disk before editing).

## Step 3 — Rebuild (build 9) + gates (all green)

- Render lock: claimed 11:20:44Z as `cascade-zh-tw-it-dec08` (pid 59817,
  a live `sleep 7200` — the long-lived sleeper pid, not a short-lived
  shell) after ~2.7 min of 5 s foreground polls (the lock churned through
  fix-es-pt-stranger-dec08, whose sleeper pid died, then
  fix-es-ko-note14-dec08, which held it until 11:20:44Z); memory 1,082 MB
  available (≥500 MB required). `run.py` RC=0, `render.py` RC=0,
  `webpdf.py` RC=0, export RC=0 (11:20–11:26 UTC). Lock released 11:26:40Z
  after owner.txt verified to name pid 59817 (own pid); the sleeper was
  killed after release.
- `run.py`: TOTAL 150, zero warnings (A2 44 / B1 74 / B2 32; by page
  10/18/18/18/18/18/12/38; by type 單選 67 / 完成句子 54 / 配對 16 /
  完形單選 12 / 寫作 1). All flow ends identical to build 8 (P1-lead 1640,
  P1-quiz 2130, P2-main 1763, P3-main 2357, P4-main 915, P4-ex 1919,
  P5-main 2259, P6-main 431, P6-ex 1966, P7-a2 1411, P7-b1 1517, P7-b2 1520,
  P8-ex 856, P8 writing strip ends 1280.2, P8-keys 2344). MODEL chars 140.
- SVG hashes vs build 8: ONLY p5-youth (`b0359270…` → `6d7ca7ff…`),
  p6-deep (`00b633d5…` → `18e76988…`), p8-test (`5afbfd87…` →
  `3836f2f2…`) changed; p1/p2/p3/p4/p7 byte-identical (full hashes in
  `WEEKLY-KIT.md` and `scratch-cascade-zh-tw-it-dec08/build9-hashes.txt`).
- `checks.py`: PASS (8 quotes exactly 2×, SIMP_ONLY_HITS [], chart dots
  exact: P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25,
  582.5, 977.0, 1371.5]`).
- `freeze.py baseline`: 8/8 SVGs byte-identical on re-run; core integrity OK.
- `freeze.py diff` vs core build 9 (`--strict-cjk`, RC=1 as adjudicated):
  TOTAL added CJK 32 — byte-identical per-page numbers to builds 6/7/8
  (same adjudicated set: 義 +3, 利 +9, 語 +9, 勇 +1, 士 +1; the per-page
  大 +1s net to −8 globally, same accounting artefact as W50). No new CJK
  character introduced.
- `p8.py extract`: 150/150 noted. `p8.py compare` vs core build 9 p8:
  CLEAN, missing=[], extra_count=0, keydiff=[].
- `occlusion_audit.py svg`: selftest OK, 0 flags.
- `boxtitle_check.py .`: 49 titles, 818 body lines, 0 DEFECT, 0 OBSERVE.
- `spill_sweep.py .`: 0 SPILL, 158 OBSERVE (same adjudicated set as build 8).
- Print-vs-web pdftotext `-layout`: byte-identical (111,660 bytes each;
  build 8: 111,655 — the +5 is exactly the two fixes: `1°` vs `9` +1,
  `quarto` vs `terzo` +1 ×3 notes/gloss, `1` vs `9` +0 net digits).
  Font minima unchanged [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62,
  9.75]; 0 spans below 9.75 pt (both PDFs).

## Step 4 — Freeze diff vs build 8 (exactly the changed items)

- Build-8 edition SVGs were overwritten by the rebuild, so build 8 was
  reconstructed: the 9 edits were reverted in a scratch copy
  (`scratch-cascade-zh-tw-it-dec08/rebuild-b8-src/`), rebuilt via
  `freeze.py baseline`, and the produced SVGs hash-match the recorded
  build-8 hashes 8/8 (full SHA-256; recorded in
  `scratch-fix-zh-tw-it-d2-dec08/build8-hashes.txt`, verified on disk
  before this rebuild). The reconstruction is therefore faithful.
  (`freeze-baseline-b8/svg` in the build-8 scratch dir is the CORE build-7
  reproduction, NOT the edition build 8 — the earlier `freeze.py diff`
  run against it is a core-vs-edition diff, not a build8-vs-build9 diff;
  it is kept in `gates-freeze-diff-b8.log` for the record but is NOT the
  build8-vs-build9 evidence.)
- Text-multiset diff, reconstructed build 8 → build 9 (full list in
  `freeze-diff-b8-vs-b9-strings.txt`): p1/p2/p3/p4/p7 **0 changed strings**;
  p5 **4** (gloss line `sono in vendita dal 9` → `dal 1°`; two single-char
  digit runs `9` → `1` — the para at y=623.32 and the fiche at y=1939.6,
  x/y-identical); p6 **8** (spoonbill para line, gloss re-wrapped over 2
  lines, fiche — 三分之一 → 四分之一); p8 **8** (keys 90 + 128 B→C with
  `Circa un terzo` → `Circa un quarto`, the same two notes in the keys
  list, and 完成句子 key 三分之一 → 四分之一). Nothing else changed.
- NOTE on the earlier `freeze.py diff` vs core build 7 (`gates-freeze-diff-
  b8.log`): p5 totals (+80/−125) are identical to build 8's core diff, p6
  moved +38/−49 → +40/−51 and p8 +277/−758 → +278/−759. The p5
  non-movement is exact arithmetic, not a missed change: the two 9→1 swaps
  only re-balance the single-char digit multiset against the core (core p5
  has '1' ×17, '9' ×4; edition build 8 has '1' ×13, '9' ×3 → removed '1'
  ×4 + '9' ×1; edition build 9 has '1' ×15, '9' ×1 → removed '1' ×2 +
  '9' ×3 — both sum to 5 removed, 0 added), and the gloss line swaps one
  added Latin string (`sono in vendita dal 9` → `dal 1°`) for another.
  The string-level diff above is the authoritative build8→build9 evidence.

## Step 5 — D2 re-measurement (build-8 fix preserved)

- The 5 junctions re-measured (fitz char bboxes, build-9 print PDF —
  `measure5-build9.json`): P5 gloss La Fiera|gong 3.39 pt (build 8: 3.39);
  P8 k56 2.34 pt (2.34); k112 2.41 pt (2.41); k114 2.41 pt (2.41); k148
  2.37 pt (2.37). Controls k106/k15 2.36/2.36 pt. All five stay fixed.
- Whole-edition D2 sweep (adapted `d2-scan2`, `d2-scan-build9.log`):
  1,374 small-gap (<2 pt) Latin–CJK adjacencies on print AND web
  (build 8: 1,374); 814 NOSPACE, 560 UNMATCHED, 0 SPACE. The 19 UNMATCHED
  letter-junctions are the same NOSPACE-intended brand names as build 8;
  no UNMATCHED non-letter junction has gap > 0.07 pt. Scan diff
  build 8 → build 9: ONLY the Hi-Life date contexts (12月9日 → 12月1日,
  para + fiche) — the spoonbill/Italian changes are CJK-only or
  Latin-only text and cannot appear in a Latin–CJK adjacency scan.
- P8 last baseline MEASURED (not flow cursor — `measure_p8baseline.py`,
  `measure-p8baseline-build9.json`): SVG text y = **2328.24 px** for the
  `150.` key line; PDF span origin y = **1746.18 pt** (= 2328.24 × 0.75,
  exact match); all 150 key spans found. Lowest key baseline overall is
  key 116 at 1917.96 pt, 29.04 pt above the footer rule (1947 pt) —
  identical to build 8.

## Step 6 — Render + verify the new PDFs (defect strings in artifacts)

- Print PDF text layer (`print9.txt`): 冬至12月22日 1×, 冬至12月21日 0×;
  12月1日開賣 1× (para; fiche `開賣：12月1日，一袋249元` on its own line),
  12月9日開賣 0×; 序號登錄12月9日 1× (registration, correct);
  平安夜8年最大滿月12月24日 1×; 四分之一 5×; 三分之一 2× — both are
  the MCQ distractor options B (p6 + p8); `un quarto` 4×, `un terzo` 0×;
  `sono in vendita dal 1°` present (gloss wraps before `dicembre`).
  Web PDF text layer (`web9.txt`): identical counts.
- `.text.md` (per-run export, so dates split across runs — joined-runs
  check): 12月1日開賣 1×, 冬至12月22日 1×, 12月9日開賣 0×; 四分之一 5×,
  三分之一 2× (distractors only); `un quarto` 4×, `un terzo` 0×.
- SVGs (all 8): 冬至12月21日 0×, 12月9日開賣 0×, `un terzo` 0×;
  三分之一 2×, both the distractor option-B runs (p6-deep, p8-test).

## Files changed (build 9)

- `content56.py` — 8 edit sites (Hi-Life ×3, spoonbill ×5).
- `content8.py` — 1 edit site (spoonbill P8 key B→C + note).
- `svg/*.svg` — p5/p6/p8 regenerated (new hashes above); p1–p4/p7
  byte-identical.
- `cards/*.png` — re-rendered.
- `Lucerna-VOL8-zh-tw-it.pdf`, `Lucerna-VOL8-zh-tw-it-web.pdf` — rebuilt
  (full SHAs in `WEEKLY-KIT.md` Files § and in
  `scratch-cascade-zh-tw-it-dec08/build9-hashes.txt`).
- `2026-w51-zh-tw-it.text.md` — re-exported.
- `WEEKLY-KIT.md` — build 9, new SHAs/sizes/SVG hashes/P8 measured baseline.
- `FIX-LOG.md` (this file) — new.
- No other edition/week/core touched. No commit/push. No Discord.

## Open

- Fresh independent proofread still required per SOP §8 rule 4 (the
  coordinator dispatches it); this build is NOT FINAL until that round
  returns zero issues. Correction publish (weekly-direct) is a separate
  agent's step after the independent proofread.
- P2 weather box TO-FILL (Dec 14–20 daily temperatures) unchanged and still
  open (CWA forecast ~Dec 13), as in build 6/7/8.
- Build-9 logs: `hidden_files/w51/scratch-cascade-zh-tw-it-dec08/`
  (`build9-run.log`, `build9-render.log`, `build9-webpdf.log`,
  `build9-textmd.log`, `gates-*.log`, `freeze-baseline-b9/`,
  `freeze-diff-core.json`, `freeze-diff-b8.json`,
  `freeze-diff-b8-vs-b9-strings.txt`, `rebuild-b8-src/`,
  `rebuild-b8-out/`, `rebuild-b8-hashes.txt`,
  `gates-freeze-baseline-b8repro.log`, `measure5-build9.json/.log`,
  `measure-p8baseline-build9.json/.log`, `measure_p8baseline.py`,
  `d2-scan.py`, `d2-scan-build9.log`, `d2v2-print.json`, `d2v2-web.json`,
  `d2v2-core-print.json`, `print9.txt`, `web9.txt`, `build8-hashes.txt`,
  `build9-hashes.txt`, `build9-hashes-svg.txt`).

# FIX-LOG addendum — build 10 (Hi-Life 10-share mechanism split), 2026-12-08

- Task: cascade fix agent `fix-zh-tw-it-10share-dec08` (parent orchestrator).
  Core build 10 passed independent proofread round 8 FINAL, 0 issues.
  Build 9 was dropped from FINAL counts only because of this 10-share
  error. No commit / push / lint run. No other edition or the core touched.
  No Discord. Build-9 baselines preserved in
  `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-zh-tw-it-10share-dec08/baseline-b9/`
  (SVGs + cards + both PDFs + text.md + ABSTRACT.txt + SVG hashes).

## Step 0 — Build-9 SHA verification (before changing anything)

- Verified on disk, all four match the brief exactly: print `902f2587…`
  12,095,896 B; web `fc8313ba…` 2,202,496 B; text `5f0b9e1e…` 55,549 B;
  ABSTRACT `052d3699…` 342 B. No mismatch — proceeded.
- Baseline SVGs hashed before any edit; the pre-edit recount run
  reproduced them byte-identically (build-9 state confirmed).

## Truth (re-verified from source this build, not trusted from the brief)

- WalkerLand 2026-12-04, CTEE 2026-12-03, blocktempo, vocus — all agree:
  TWO separate mechanisms. 第一重 登錄序號抽 = 台積電股票1張 (2名) +
  現金10,000元 (20名), registration Dec 9–Feb 17 2027, drawn Feb 19 2027
  15:00. 第二重 開卡立即抽 = 台積電股票10股 (300名), revealed at card
  opening, NO registration, unrelated to Feb 19. (WalkerLand: 「第一重序號
  抽獎：抽台積電股票1張（共2名）、現金10,000元（共20名）。第二重開卡立即
  抽：台積電股票10股（共300名）」; CTEE: 「第一重登錄序號抽2張台積電，
  第二重還有開卡即可立即抽中台積電股票10股限300名」.)

## Step 1 — Changes (content56.py only; 4 locations, mirroring core build 10)

1. `content56.py:32` para → core build-10 target text verbatim:
   「登錄序號抽台積電股票1張（2名，約231萬元）及現金1萬元（20名），
   2027年2月19日開獎；開卡立即抽台積電股票10股（300名），當場揭曉。」
2. `content56.py:34` gloss (Italian reader layer): same split in Italian —
   「Registrando il codice si partecipa all'estrazione di 1 azione TSMC
   (2 vincitori) e di 10.000 dollari in contanti (20 vincitori), estrazione
   il 19 febbraio 2027; aprendo la busta si scopre subito se si sono vinte
   10 azioni TSMC (300 vincitori).」
3. `content56.py:126` fiche: new line 「現金獎：1萬元，20名」 between 頭獎
   and 二獎; 二獎 line → 「二獎：台積電10股，300名，開卡立即抽」.
4. `content56.py:127` fiche: 「開獎：2027年2月19日」 → 「登錄抽開獎：
   2027年2月19日」. The label is 登錄抽開獎 because the Feb 19 draw covers
   BOTH 第一重 prizes (頭獎 + 現金獎) and still excludes the instant 二獎.
- NOT changed: para :33 (registration Dec 9–Feb 17, Feb 19 draw — correct);
  ex. 70 (registry, key C 台積電股票1張 — 頭獎 is still 1張); ex. 76
  (fill-in 2月19日 — registration draw date, correct); the Italian grey
  fiche para (names only the top prize + its Feb 19 draw — still true, same
  as core build 10, which also left its English grey para unchanged).
- NOT touched: 冬至 Dec 22, Hi-Life 福袋 Dec 1, spoonbill 四分之一,
  平安夜滿月 Dec 24, Bocchi Nov 13, Monet AIC caption, or any other fact.
- Fiche box: first estimate 620 overshot (bottom padding 47.1 vs build 9's
  14.5); re-measured from the SVG (fiche baselines 1939.6–2277.8, spacing
  61.7; grey para last baseline 2414.5) and set 588 — bottom padding 15.1,
  matching build 9. Box bottom 2429.6, footer baseline 2624.0.

## Step 2 — Italian reader-native notes cascade (P5 lesson)

- Grepped all `content*.py` + P8 keys for the same facts (10-share
  mechanism, Hi-Life dates, 冬至， spoonbill). Only gloss :34 stated the
  mechanism wrongly; fixed above. P7 quote 「福袋一袋249元，頭獎是台積電
  股票」 → "Il primo premio della busta è un'azione." states no mechanism.
  P8 key 70 note "Il primo premio è 1 azione TSMC." correct. P8 key 76
  note "Estrazione delle buste: 19 febbraio 2027." correct (registration
  draw). No Italian note mentions the cash prize or the instant draw
  wrongly. No self-contradiction left.

## Step 3 — MCQ key balance (KIT §5)

- Recounted from the live registry (`recount_keys.py`, same runpy loop as
  `run.py`): 79 MCQs (單選 67 + 完形單選 12), balance **A 27 / B 25 /
  C 27** — identical to core build 9/10 and to this edition's build 9.
  Ex. 90 = C, ex. 128 = C, ex. 70 = C, ex. 76 = 2月19日. This edition's
  KIT had no key-balance record before; recorded in KIT §5 this build.
  The build-9 B→C moves (spoonbill :190 / P8 :49) are reflected in it.

## Step 4 — Rebuild (build 10) + gates (all green)

- `run.py`: TOTAL 150 (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/
  12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1);
  zero FLOW OVERFLOW / HEAD TOO WIDE. Only P5-main moved (2259 → 2507,
  bottom 2560); all other flow ends identical to build 9.
- `checks.py`: PASS — 8 quotes exactly 2×; SIMP_ONLY_HITS []; chart dots
  exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5,
  977.0, 1371.5]`). This edition HAS a checks.py; the PASS above is real.
- `freeze.py baseline`: 8/8 SVGs byte-identical.
- `freeze.py diff` build 9 → build 10: ONLY p5 (+28/−8 strings, CJK
  1196 → 1240, +46 CJK chars; added strings are exactly the split
  fragments — 「現金獎：」, 「登錄抽開獎：」, 「名），當場揭曉。」,
  「獎；開卡立即抽台積電股票」, 「萬元）及現」 etc.; removed strings are
  the conflated fragments — 「及」, 「名）。」, 「萬袋。登錄序號可以」 etc.);
  p1–p4, p6–p8 0/0. Added Latin strings: 5 (unexpected 5) — all fragments
  of the rewritten Italian gloss (re-wrap), adjudicated as the intended fix.
- `p8.py extract`: 150/150. `p8.py compare` build 9 → build 10: CLEAN,
  missing=[], extra_count=0, keydiff=[] — no key changed anywhere.
- `occlusion_audit.py svg`: selftest OK, 0 flags. `boxtitle_check.py .`:
  49 titles, 827 body lines, 0 DEFECT, 0 OBSERVE (body lines 818 → 827
  from the longer para/gloss/fiche). `spill_sweep.py .`: 42 boxes,
  162 candidates, 0 SPILL (162 OBSERVE, build 9: 158 — +4 from the longer
  para/gloss rewrap, all adjudicated non-spill text lines of adjacent boxes).
- D2 eaten-space scan (same script as build 9, on the new PDFs): print
  1,383 small-gap (<2 pt) Latin–CJK adjacencies (build 9: 1,374 — +9 from
  the new P5 text); 0 SPACE verdicts. The 5 fixed junctions re-measured
  identical to build 9 (P5 gloss 3.39 pt; P8 k56 2.34, k112 2.41, k114 2.41,
  k148 2.37 pt; controls k106/k15 2.36/2.36 pt).
- P8 last baseline MEASURED from PDF span origins (PyMuPDF, print PDF):
  SVG text y = 2328.24 px (`150.` key line), PDF span origin 1746.18 pt
  (exact ×0.75); lowest key baseline key 116 at 1917.96 pt, 29.04 pt above
  the footer rule — identical to build 9. Font minima per page unchanged:
  [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt; 0 spans below
  9.75 pt.
- Render (lock-gated): lock held by `fix-zh-tw-ru-10share-dec08`, then
  `fix-zh-tw-ja-10share-dec08`; claimed 13:07:17Z as
  `fix-zh-tw-it-10share-dec08` (pid 37958, live `sleep 7200`) after 142×
  5 s foreground polls; memory available 941 MB; `render.py` RC=0;
  `webpdf.py` RC=0 (WROTE 2,205,858 bytes, 51,106 text bytes); export
  RC=0; lock released 13:07:56Z after owner verification (owner.txt named
  my pid, re-read in the same command that removed it).
- Print PDF `Lucerna-VOL8-zh-tw-it.pdf`: 12,097,551 bytes, SHA-256
  `66c7fce7f5da78da1ee7d051d26dcecae08d7d4bb4ecf806aa9cdc60f7c44fd8`.
- Web PDF `Lucerna-VOL8-zh-tw-it-web.pdf`: 2,205,858 bytes, SHA-256
  `45314b7cc70d80c93bf954dc3461942c8883a5eed593bb0ce23731f3415db2ac`.
- Both PDFs: 8 pages; pdftotext `-layout` byte-identical between print and
  web (112,021 bytes each; build 9: 111,660).
- Text export `2026-w51-zh-tw-it.text.md`: 55,833 bytes, SHA-256
  `79bab8c840181252bd78779114c3b09eb666ba74476c86134ec1c3ee7d4fca8d`
  (diff vs build 9 is exactly the para/gloss rewrap fragments + the new
  現金獎 fiche line + 二獎/登錄抽開獎 lines). ABSTRACT.txt unchanged
  (342 bytes, SHA-256
  `052d3699844296b4c2891dd284c2ca5f38ac52c4db269d6feb7dd1ce2e125638`).
- SVG hashes vs build 9: ONLY p5-youth changed (`6d7ca7ff…` →
  `d9210a53…`); p1/p2/p3/p4/p6/p7/p8 byte-identical (full hashes in
  `scratch-fix-zh-tw-it-10share-dec08/svg-sha-build10.txt`).

## Whole-edition grep results (defect class + earlier fixes, both PDFs flattened)

- 「及10股」 0× (conflation gone); 「登錄序號可以抽」 0×; split para 1×;
  「現金獎：1萬元，20名」 1×; 「登錄抽開獎：2027年2月19日」 1×.
- 「冬至12月22日」 1×; 「冬至12月21日」 0×; 「福袋12月1日開賣」 1×;
  「福袋12月9日開賣」 0×; 「四分之一」 5×; 「三分之一」 only the 2
  distractor options; 「平安夜8年最大滿月12月24日」 1× (unchanged);
  Bocchi 「11月13日起」 1× / 「12月4日起」 0×; Monet caption
  「圖中這幅並非富邦美術館展出的版本」 1×.

## Visual check: all 8 cards viewed

- P5 para/gloss/fiche read the split wording with the 現金獎 line, 二獎
  wrap ("開卡立 / 即抽"), 登錄抽開獎 line, and the Italian grey para
  inside the taller box with clean bottom padding; ex. 70 stem + options
  intact, ex. 76 fill-in intact; P5-main flow ends with whitespace below
  the match_set, no footer intrusion. P1/P2/P3/P4/P6/P7/P8 read clean:
  P3 Monet caption correct; P6 spoonbill 四分之一 + ex. 90/97 correct;
  P7 VOL.9 preview 冬至12月22日 / 平安夜12月24日 correct; P8 keys 70. C /
  76. 2月19日 / 90. C / 97. 四分之一 / 128. C correct; no
  overflow/overlap/footer intrusion on any viewed page.

## Self-proofread (this build): `proofread-round5-self.md` — 0 issues found

- Verdict: 0 issues found — ready for independent proofread (SOP §8 rule 4).
- KIT updated to build 10 (§1 core build-10 SHAs, §3 measured totals +
  MCQ key balance, §4 gates, §5 Files SHAs/sizes, §12 Fix build 10).

## Open

- Fresh independent full proofread round from scratch still required per
  SOP §8 rule 4 (a new proofreader verifies this build from scratch).
  P2 weather box TO-FILL (Dec 14–20 daily temperatures after the CWA
  forecast ~Dec 13) is unchanged and still open.
- No commit / push / lint made by this agent (per task scope).
