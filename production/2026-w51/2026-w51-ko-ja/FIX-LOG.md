# FIX-LOG — W51 Korean / Japanese reader (VOL.8), fan-out build + resume rebuild

Date: 2026-12-08. Build agent: fanout-ko-ja-dec08 (map + render 1, died
22:03 UTC in the runtime restart drain); resume agent: resume-ko-ja-dec08
(re-render + gates + this log). Source: core-ko (round-3 FINAL, 2026-12-07).
This edition was built by map application only — no build source was
hand-edited except the two count-verified whole-literal fixes below (Fix 1,
Fix 2). All other text changes went through `map.json` (231 entries) +
count-verified `apply_map.py`. No commit/push (builder never commits).

## What was already on disk at resume (22:10 UTC)

- Map + SVG build done; render 1 (19:04–19:08 UTC, lock-gated): 8 cards +
  print PDF 60,178,268 B; web PDF + text.md 19:12 UTC.
- `proofread-round1/2/3.md` present but **byte-identical to core-ko's**
  (cmp-verified) — stale core copies, **deleted** by the resume agent.
- `FIX-LOG.md` present but **byte-identical to core-ko's** (it records the
  core's own fix round: print 55,071,970 B, SHA `2ad68b31…`) — stale core
  copy, **deleted**; replaced by this file.
- `WEEKLY-KIT.md` present but **byte-identical to core-ko's** — stale core
  copy; replaced by the adapted ko-ja KIT in this resume (sibling ko-en /
  ko-zh-tw both carry adapted KITs, not core copies).
- NO `proofread-round1-self.md` yet — written by the resume agent (see
  `proofread-round1-self.md`).

## What the resume agent did

- Re-ran `run.py` from the current (post-fix) sources: rc=0, 0 FLOW OVERFLOW
  / HEAD TOO WIDE, TOTAL 150 (A2 50 / B1 73 / B2 27), model 151 chars.
- Re-rendered under the waiter protocol (own driver
  `scratch-resume-ko-ja-dec08/render_driver.sh`, agent `resume-ko-ja-dec08`):
  lock claimed 22:30:05Z (after waiting behind `fanout-ko-pt-dec08` and
  `resume-zh-cn-nl-fixF1`; neither lock touched), render.py rc=0 22:34:11Z,
  webpdf.py rc=0 22:36:08Z, lock released 22:36:08Z. Memory 1,643 MB
  available at driver start (≥500 MB gate).
- Rebuilt the text export (`textmd.py` + `append_answers.py`): 1,447 lines,
  555 items, pages 1–8, + 150-item Answers appendix.
- Re-ran ALL gates independently on the rebuilt artifacts (see Gates below
  and `proofread-round1-self.md`).

## New artifacts (this build — render 2, the only current render)

- Print PDF `Lucerna-VOL8.pdf`: 60,178,127 bytes,
  SHA-256 `5118027a7a481f60aa020ff5933e6ad1160299b1a2ee9125a412ff663f215038`
  (render 1 was 60,178,268 B — 141 B smaller: the two box-title shortenings
  in Fix 1 / Fix 2).
- Web PDF `Lucerna-VOL8-web.pdf`: 2,769,958 bytes,
  SHA-256 `9d053485f65d0bb72b0a5d50756114266850637d8f401c8f2d0b30eab8440969`
  (render 1 was 2,770,153 B).
- Text export `2026-w51-ko-ja.text.md`: 1,447 lines, 555 items, pages 1–8,
  53,073 bytes,
  SHA-256 `7f2115482e9940ee804e1992182a92dfec9ccab24f9419105318aeae45e95033`
  (render 1 was 53,082 B).
- ABSTRACT.txt: 397 bytes,
  SHA-256 `79694d28b8fb5f5ae981820f2960c6364414532cabce9ab9c24fa55a6113306a`
  (unchanged from the dead builder's build; Japanese, single line, no ASCII
  double quotes).
- pdftotext print vs web: byte-identical (54,725 bytes raw; 97,944 bytes
  `-layout`).

## Fix 1 — core typo in the explanation layer: gloss `유예 猝期、暂缓` → `猶予・延期`

The core's P6 gloss reads `유예 猝期、暂缓`. `猝期` is wrong Chinese — there
is no such word; the gloss means "deferment" and should be `延期`. The dead
builder fixed it in-map during the fan-out (map entry: old side
`통과 通过 · 유예 猝期、暂缓 · 전년 동월 去年同月。` → new side
`통과 通過 · 유예 猶予・延期 · 전년 동월 前年同月。`), so the edition's
`content56.py:144` already reads `유예 猶予・延期`. The resume agent verified
it in the PRINTED output, not just the source: the full gloss
`통과 通過 · 유예 猶予・延期 · 전년 동월 前年同月。` is present in the print
text layer (whitespace-insensitive match), visible in the P6 card gloss box,
and `猝期` occurs 0 times in the print text.

**The core itself was NOT touched.** This is a core-layer typo (in the core's
explanation layer, which the core's round-3 proofread missed), so it is
flagged here for the coordinator: the core's `content56.py` still carries
`猝期`, and any other fan-out built from this core without the fix would
reproduce it. (ko-en fixed it in its English translation; ko-zh-tw fixed it
in its Traditional translation.)

## Fix 2 — two boxtitle DEFECTs found by the dead builder's gate run, fixed in-map

`boxtitle_check.py` on the render-1 SVGs found 2 DEFECTs (see
`scratch-fanout-ko-ja-dec08/boxtitle.log`):

- P2 `'독감 예방 수칙　インフルエンザ予防の心得'` over +31.9px right
  → `'インフルエンザ予防法'` (shorter; same meaning).
- P3 `'12월 문화 달력　12月の文化カレンダー'` over +1.6px right
  → `'12月文化カレンダー'` (drop `の`; same W50 ko-ja fix shape).

Applied by the dead builder via count-verified whole-literal replacement
(`fix_boxtitle.py`, count 1 each, abort on mismatch — no text-editor edits).
The render-1 PDFs/text.md were built BEFORE this fix and were therefore
stale; the resume agent's render 2 is the first render containing the fix.
Verified in render 2: `boxtitle_check.py` 0 DEFECT (see Gates); both fixed
titles present in the print text layer (`インフルエンザ予防法` ×1,
`12月文化カレンダー` ×1) and the old forms 0 times; both titles fit their
boxes in the P2/P3 cards (visual sweep).

## D2 fix — carried over from the core, verified (not re-applied)

The core's D2 fix (trailing-space run advanced by unkerned width in
`svglib.py` `Page.text()`, 2026-12-07) is already in the copied `svglib.py`.
Verified in the render-2 print text:

- `서울광장, DDP, 보신각,` (space after `DDP,`) and `'Afterglow', 김지웅의 첫 EP`
  (space after the comma) both present; zero `,[Hangul]` adjacency in the
  print text.
- P3 card: `서울광장, DDP, 보신각,` reads with a clear space; P5 card:
  `'Afterglow', 김지웅의 첫 EP` reads with a clear space.

## Adjudications (check artifacts, not content defects)

1. **key-in-article misses Q137 / Q138** (`key_in_article.py`, article body
   only, token-aware, numeric keys not skipped): 84 checked, 2 misses.
   Both are 翻訳 (translation) items whose keys are Japanese sentences
   translating Korean article sentences — the key cannot occur verbatim in a
   Korean article by design. Korean sources verified present in the article
   body: Q137 ← P1 `12월 6일 일요일 새벽에 LG에너지솔루션이 외부 사이버
   공격을 확인했어요`; Q138 ← P2 `독감 의사환자 분율은 외래환자 1,000명당
   48.2명이에요`. Q139 passes (its Japanese key sentence also appears in a
   P3 explanation line). Q42 `1000` passes: the article writes the fee as
   `1,000원` and the check normalises commas (same adjudication as ko-zh-tw).
2. **check_gloss 15 fails** (`check_gloss_ko_ja.py`, adapted from the core):
   identical in kind to the core's own 16 fails — 10 are exercise-instruction
   sentences the crude parser mistakes for gloss headwords (same 10 fail in
   the core); the 5 real headwords (`방청 신청`, `선제 중단`, `피해 규모`,
   `전년 동월`, `-기 전에`/`-은 후에`/`-는 바람에`) were each independently
   verified present as contiguous sequences in reading order on their pages.
   0 real misses.
3. **freeze-diff "unexpected" Latin strings (15)**: single tokens `SBS`,
   `LG`, `FC` (all occur in core prose — re-flow splits of the same strings)
   and P8 key fragments (`47. A — FC`, `PBR0.8`, `KSPO`, `=KIA`, … — the
   Latin tokens inside translated P8 keys; every token occurs in core prose).
   All removed strings are the zh-cn explanation layer or re-flow splits.
   **UNEXPLAINED ADDED 0, UNEXPLAINED REMOVED 0.**
4. **p8 compare keydiff=[137, 138, 139]**: the three KO→JA translation keys
   (sentence keys translated into the reader language); Q150 prints as
   `150. ✓ …` in both. Legitimate, same class as ko-zh-tw's [138, 139].
5. **spill sweep 418 OBSERVE, 0 SPILL**: all OBSERVE entries are the same
   non-spill candidate class as the core/ko-zh-tw runs (text above boxes,
   e.g. P7 `型の解説` lines above the B1/B2 box); 0 SPILL.

## Gates (resume build, all re-run on the render-2 artifacts)

- `run.py`: rc=0, 0 warnings (no FLOW OVERFLOW / HEAD TOO WIDE); TOTAL 150
  (A2 50 / B1 73 / B2 27); model text 151 chars. Log `run3.log`.
- `tools/freeze.py diff` (core vs edition SVGs): per-page +21/−24, +40/−36,
  +30/−26, +25/−23, +44/−39, +27/−28, +58/−54, +222/−212; TOTAL added CJK
  2,953 (all Japanese explanation layer); added Latin strings 15 — all
  adjudicated above. **UNEXPLAINED ADDED 0, UNEXPLAINED REMOVED 0.**
- `tools/p8.py extract`: noted set **150 of 150**. `compare` (this P8 vs
  core P8): **CLEAN** (missing=[], extra_count=0, uncertain=[]),
  keydiff=[137, 138, 139] (legitimate translation diffs, see above).
- 150-item three-way check (`three_way_check.py`): (a) registry keys vs
  core **146/150**, diff=[137, 138, 139, 150] — exactly the legitimate
  translation diffs; (b) registry vs printed keys (p8 extract) **150/150**,
  mismatch=[]; Q150 printed as `✓` (by design: writing task);
  (c) noted set **150/150**.
- `key_in_article.py`: 84 checked, 2 misses — both adjudicated translation
  keys (see above); all numeric keys pass.
- `tools/occlusion_audit.py`: **0 flags** (selftest OK: all 6 planted
  classes fired, clean controls silent).
- `boxtitle_check.py`: 101 titles, 1,088 body lines, **0 DEFECT, 0 OBSERVE,
  0 marginal**.
- `spill_sweep.py`: 56 boxes, 418 candidates, **0 SPILL, 418 OBSERVE**.
- Text layer: pdftotext print vs web **byte-identical** (54,725 B raw;
  97,944 B `-layout`). Both > 0.
- P8 true last baseline (PyMuPDF span origins, print PDF): **1887.41 pt =
  2516.55 px**; footer hline 1935.0 pt — **47.6 pt clear**. P8 answer-zone
  min font **9.975 pt** (n=869 spans).
- `checks_ko_ja.py` (adapted from the core): gloss occurrence fails **0**;
  P7 phrases **8/8 verbatim**; orphan scan **0** issues; dates all correct
  weekdays (Dec 14 Mon … Dec 20 Sun, plus Dec 6 Sun, Dec 7 Mon, Dec 3 Thu,
  Dec 2 Wed, Dec 4 Fri, Dec 22 Tue, Dec 24 Thu, Dec 25 Fri, Dec 9 Wed,
  Dec 11 Fri, Dec 31 Thu).
- `check_gloss_ko_ja.py`: **15 fails — all adjudicated false positives**
  (see above).
- Old-side sweep on the print text: `韩语周报`, `讲解简体中文`, `损失、受害`,
  `先行中断`, `去年同月`, `猝期` — **0 occurrences each**.
- Visual sweep: all 8 rendered cards read in full — 0 findings (see
  `proofread-round1-self.md`).

## Render-lock notes (resume build)

- Lock was held by `fanout-ko-pt-dec08` (pid 1795, claimed 22:20:21Z) then
  `resume-zh-cn-nl-fixF1` (pid 33140, claimed 22:26:43Z) while this build
  waited — never touched either. My lock: claimed 22:30:05Z via `mkdir`
  (5 s tight foreground polling), render.py rc=0 22:34:11Z, webpdf.py rc=0
  22:36:08Z, released cleanly 22:36:08Z. Memory 1,643 MB available at claim
  (≥500 MB gate).
- Note for the coordinator: the dead builder's render driver
  (`scratch-fanout-ko-ja-dec08/render_driver.sh`) was killed mid-render by
  the 19:57 UTC runtime restart (cards 19:54 written, print PDF never
  written); it re-ran and waited for the lock until the 22:03 UTC drain
  killed the builder. Render 2 above supersedes render 1 entirely.
