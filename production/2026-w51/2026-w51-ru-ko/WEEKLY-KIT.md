# WEEKLY-KIT — 2026-w51-ru-ko

Edition: Russian target × Korean reader, VOL.8, week 14–20 December
2026. Slug `2026-w51-ru-ko`. No commit, no push (parent handles insertion).

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-ru/`
  (FINAL, round 4, 0 issues). Core print PDF 17,000,688 B, sha256
  `357c922b39951a4764acf2d756b82c8606f31021536616c9b2903e2b56af14f5`;
  core web PDF 2,454,831 B, sha256
  `832283a1ccbddcd9294d2677c3c3d9b801984ed42cb21b75d4523feb05a44eeb`;
  core text 70,266 B, sha256
  `9702c3d5ef2a2db21c512e2b000b29066c5b05687db90a77bef16f135df8d0be`.
  Lead: Russian Figure Skating Championships, Chelyabinsk 17–20 Dec.
  (Core print/web SHAs updated by Fix 4, 2026-12-08: the core was
  re-rendered 2026-12-07 18:57 UTC with the corrected palladium
  sentence; this edition now matches the live core.)
- Reference: W50 ru-ko fan-out (its KIT + FIX1-LOG.md) — the pair
  precedent for which strings are translated; W51 sibling ru-es
  (KIT + `apply_map.py`, `adjudicate_w51.py`, `inventory.py` — machinery
  reused and adapted for ko).
- SOP: `hidden_files/w51/SOP-2026-w51.md`.
- Scratch (this build):
  `hidden_files/w51/scratch-fanout-ru-ko-dec07/` (apply_map.py,
  maps_ko.py, inventory.py/.json/.txt, build/ [translated sources +
  svg/ from run5], run1–run5.log, gates.log, gates4.log,
  freeze-baseline/diff logs, adjudicate*.log, p8-extract/compare,
  occlusion.log, boxtitle.log, spill.log, textmd.log, cjk.log,
  junction.log, placement.log, render.log, render2.log, webpdf2.log,
  FIX-LOG.md, proofread-round1.md).
- Sibling template: `2026-w51-ru-es/WEEKLY-KIT.md` (file layout and
  gate commands).

## Build

- Copied the FINAL ru core sources (content12/34/56/7/8.py, bslib4.py,
  svglib.py, run.py, render.py, ru_textmd.py, check_core.py,
  dump_cjk.py, assets/) unchanged, then applied the Korean explanation
  map with `apply_map.py` (AST span replacement for `.ex()` /
  `.match_set()` / `.gloss()` / `.bridge()` args — notes replaced ONLY
  in note position — + literal replacements with verified counts for
  furniture lines + УПРАЖНЕНИЯ two-line blocks): 392 AST replacements
  (68+93+101+48+82), all literals matched, no unmapped notes.
  Changed lines vs core (diff added+removed): content12 149 /
  content34 164 / content56 180 / content7 98 / content8 120 /
  bslib4 13 / run.py 2 / render.py 4. TO-FILL counts identical per file
  (content12 2, content34 6, content56 1, content7 0, content8 0).
  Only the explanation layer changed (verified by freeze diff
  adjudication, see Gates). `NOTE_RIGHT = RIGHT - 10` added to
  bslib4.py (ported from W51 ru-es) and used for the P1 quiz note, P2
  words note and the 5 УПРАЖНЕНИЯ right notes.
- Fix 3 (after self-proofread round 1 found it): 18 `.head()` section/
  feature heads translated per the W50 precedent (gloss after U+3000;
  sizes follow W50: 25, dropping to 23/20/18 where the gloss does not
  fit CW=422.5). See FIX-LOG.md.
- Fix 4 (2026-12-08, cascade): P6 palladium sentence corrected to the
  live-core wording (see FIX-LOG.md). Only `content56.py:130` changed;
  P6 SVG/card/PDFs/text re-built, all gates re-run green. New product
  SHAs below; the round-1 FINAL predates this fix — a fresh
  independent proofread (round 2) is pending.
- run.py (in scratch build copy — never in the edition dir), final
  run5: rc=0, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE, TOTAL 150, model
  essay 86 words. By level A2 41 / B1 84 / B2 25 (matches core). By page
  10/18/18/18/18/18/12/38. By type: 문장 완성하기 54 / 하나 고르기 55 /
  짝짓기 20 / 문장 만들기 12 / 다시 쓰기 4 / 바꿔 말하기 4 / 작문 1.
  Fix-4 re-run (`scratch-fix-ru-ko-palladium/build`, run-fix.log):
  rc=0, identical stats (TOTAL 150, same by-level/by-page/by-type,
  0 OVERFLOW / 0 TOO WIDE); only the p6 SVG changed
  (`5708772e…`, all other 7 SVGs byte-identical).
  Flow ends (run5): P1-headline col 2/2 y=1539; P1-quiz y=2521;
  P2-ex y=2290; P3-ex y=1794; P4-ex y=1990; P5-ex col 2/3 y=2589
  (bottom 2580 — cursor overshoot, last ink baseline 2552.22, see
  Notes); P6-main col 1/2 y=1153; P6-ex y=2130; P7-a2 y=1127 / b1
  y=1154 / b2 y=1124; P7 col3 ends 1828.34; P8-ex y=929; P8-keys col
  3/3 y=2175 (NOT the acceptance measure — last key baseline 2557.45,
  see Gates); P8 Morozko DRAWN (ends 2516.49) — same conditional code
  as the core, drawn here only because shorter Korean notes leave room
  (core keys end ~2359, skips it; same as W50 ru-ko).
- Render (under the render lock, in the scratch build copy; lock
  claimed 19:37:41Z, print done 19:39, memory available 1660 MB ≥
  500 MB gate; the first webpdf run was killed mid-run by a service
  restart at ~19:40 — the stale own lock (owner PID verified dead)
  was removed and webpdf re-run under a fresh claim 19:41:13–19:43:22,
  rc=0): 8 cards (1950×2700 PNG) + `Lucerna-VOL8-ru-ko.pdf` (print)
  + `Lucerna-VOL8-ru-ko-web.pdf` (via `tools/webpdf.py`, real text
  layer).
- Fix-4 re-render (2026-12-08, lock claimed 06:30:26Z after a ~40 s
  wait for a concurrent holder; memory available 1331 MB at claim,
  ≥1031 MB throughout; lock released after webpdf): only the p6 SVG
  was copied in; `render.py` re-ran in the edition dir (rc=0) — the
  other 7 cards are byte-identical in size to the pre-fix render and
  only `p6-razbor.png` changed (808,345 → 812,760 B). The fat print
  PDF (21,960,738 B) was then slimmed in place per the run_build
  pipeline: `jpeg_passthrough.py` (A4×150 PPI q80) → 2,980,283 B,
  then `font_dedup.py` → 749,365 B; slim text layer verified
  byte-identical to the fat render's (60,794 B). Web PDF rebuilt via
  `tools/webpdf.py` (rc=0). All render/slim/webpdf logs in
  `hidden_files/w51/scratch-fix-ru-ko-palladium/`.
- Print PDF: `Lucerna-VOL8-ru-ko.pdf` — 749,365 B, sha256
  `7b271ab691f4c02708105c87b597455cf5a66a37a7d492edfde1288d5c38b65d`.
  (SLIM: JPEG passthrough + A4×150 q80 + CJK font dedup, text layer
  byte-identical to the 21,960,738 B CairoSVG render. The pre-fix
  edition carried the fat render, 21,960,718 B, sha256
  `e4b6e8d3efc980346a453dc43a212d3c600ae9ac754d35e8b15e88d78d1eab60`.)
- Web PDF: `Lucerna-VOL8-ru-ko-web.pdf` — 3,054,923 B, sha256
  `6e72586d8a43806c6eb1d1f85f2081056038a8f9faec83a2919be59cae362d2a`
  (60,794 text bytes).
- Text export: `2026-w51-ru-ko.text.md`, 67,718 B, sha256
  `1081a1759e74a8452ec4910e81963b3a51a37f07279a7dd0454e6e34406f3daf`
  (150 exercises, 290 blocks; exported from the build sources, not from
  the PDF; ex. 71 key `трилогия` unchanged; TO-FILL 10 occurrences).
  (Pre-fix: 67,670 B, sha256
  `ddc95c52f9c6f00c53e62db22ea03e307f91e0fc74a34c8f188fa4f119a3e123`.)
- ABSTRACT.txt: Korean, one line, practice framing, no ASCII double
  quotes (320 B, sha256
  `f35aba9fad6e370e5ba514aa6ee2b397afd9ba03985a488aa2ee53c2bc017842`).

## §5 Freeze hashes (edition SVGs, final run5)

- p1-pervaya: `11a966a2490b7838995d14f0e4d50f1a164df68f0bf95a1d1a7c7268a42fa0d9`
- p2-zhizn: `56d444d7fd425b30e794f7ee1e246ca5ee12336e21de41b41b101c54ada986f9`
- p3-kultura: `7315be3457f78f5982425517c2d689a618da2c473122a63a06901e33bd451597`
- p4-sport: `2476adaff3a97823d32f45f4e43da8d6e59066e5f51abfc836c6d5e3708a2077`
- p5-molodezh: `e400cb542829e343759ab8b5ce4e507bc1344e94611a60b8edc47702d0f8d5ac`
- p6-razbor: `5708772ec943159547049864b6721292c6cac1932e9875487b5130608fc88585`
  (Fix 4: was `cab74b34d7faf65a8aca114ad47e7a7db5805c7a0e5fc7c9aded8eb74eca1cdb`)
- p7-yazyk: `a52e54ef946d8279b9add42d3a6efee8a6912eb59b3f5734883291d774188749`
- p8-test: `2643063fcd42d60375f4b09c4847e46ad75859447c2b74360be49a4ce948f05a`
- Verified: `freeze.py baseline` 8/8 SVGs byte-identical on
  reproduction from the edition sources (freeze-baseline4.log;
  Fix-4 re-verified 2026-12-08 in
  `scratch-fix-ru-ko-palladium/freeze-edition-baseline.log`).

## Gates (final render, 2026-12-07)

- run.py: rc=0, TOTAL 150 (see Build).
- freeze.py baseline: 8/8 SVGs byte-identical (reproduction from the
  edition sources; core integrity re-verified).
- freeze.py diff core vs edition, adjudicated with
  `adjudicate_w51.py` (mechanical rules from the translation map +
  `maps_ko.py` HEADS_KO): vs the FINAL core SVGs (as shipped):
  **PASS** — bad_removed=0, bad_added=0, a4_only=0
  (`diff-ru-ko.json` / `adjudicate.log`). Vs the live core SVG (after
  the 18:37 core P6 edit — see FIX-LOG.md): only that one sentence
  differs (bad_removed=5, bad_added=1, a4_only=1 — the re-wrap
  fragment `Работа`); added CJK 2883, added Latin 61 (wrap-split P8
  fragments etc.).
- Fix 4 (2026-12-08): freeze diff vs the LIVE core SVGs (regenerated
  from the current core sources, `freeze-core-baseline.log` 8/8):
  **PASS** — bad_removed=0, bad_added=0, a4_only=0
  (`scratch-fix-ru-ko-palladium/diff-live.json` /
  `adjudicate-live.log`). The palladium sentence delta is gone; added
  CJK 2883, added Latin 60 — the same totals as the pre-fix build
  (the −1 Latin is the re-wrap fragment `Nature Communications.`
  that no longer differs).
- p8.py extract: 150/150 noted; compare vs core **CLEAN**,
  missing=[] extra_count=0 uncertain=[] keydiff=[].
- occlusion_audit.py: 0 flags (selftest OK, all 6 classes fired on
  planted flags, clean controls silent).
- gates.py (edition checks, adapted from W51 ru-es): 18/18 PASS, rc=0
  (footer VOL.8, letter + letter 2, disclosure, headline 42 chars ≤56,
  P1 checks, residue incl. VOL.7, TO-FILL == 10, P6 chart labels
  34/27/21/18%, gloss items 21, P7 quotes 8 all verified,
  readers-corner disclosure, page-frame crossings 0, same-baseline
  collisions 0; P1 top-strip gap 354.9px ≥ 40; P8 morozko drawn).
  Fix-4 re-run 2026-12-08 (`scratch-fix-ru-ko-palladium/gates-fix.log`):
  18/18 PASS, rc=0, identical values.
- `checks.py` in the task's gate list = this edition's `gates.py`
  (no separate checks.py exists in tools/ or the sibling editions).
- pdftotext print vs web: byte-identical (60,794 B each; was 60,747 B
  pre-fix — the +47 B is the longer sentence).
- P8 min font: 9.75pt (both PDFs, PyMuPDF spans; matches core).
  Fix-4 re-measured 2026-12-08 on the slim print + web PDFs: 9.75pt.
- P8 keys LAST BASELINE y=2557.45 on the rendered P8 card
  (key 82 `«Чебурашка 3» выходит 1 января`, col 2) — NOT the flow
  cursor 2175; footer hline 2596, ~39px clear; inside the 2560 guide.
  Fix-4 re-measured 2026-12-08 two ways: SVG `<text y>` max non-footer
  baseline 2557.448; print-PDF span origin 1918.09pt → svg y=2557.45.
  P8 SVG is byte-identical to pre-fix, so this is unchanged.
- dump_cjk.py: 311 CJK literals (all Korean layer). (The 307 in the
  pre-fix KIT was a stale pre-Fix-3 count; 311 verified 2026-12-08
  on the edition sources and on the proofreader's post-Fix-3 build
  copy; the +4 are Fix 2/3 head-gloss literals.)
- boxtitle_check.py (supplementary, not a task gate): 2 flags, IDENTICAL
  in the core — P1 `[BODY] 2026 ` +16.7px, P5 `[TITLE] КТО` +40.3px;
  inherited core geometry, observed not fixed (see Proofread record).
  Fix-4 re-run 2026-12-08: same 1 DEFECT + 1 OBSERVE.
- spill_sweep.py: 0 SPILL (263 OBSERVE). Fix-4 re-run: 0 SPILL
  (264 OBSERVE — +1 candidate from the re-wrapped sentence).
- D2 junction measurement (`placement_check.py`, SVG-level): 6240
  adjacent start-anchored run pairs, 0 placed >1px short of `_run_w`;
  smallest shortfall −0.63px (one `«` pair, sub-pixel rounding). No
  D2/D2b port — the core svglib already carries the W47 unkerned-sum
  fix, the 2026-11-12 ru-ko Hangul fix and the D1 leading-space fix,
  and this edition's svglib.py is byte-identical to the core's. P8
  legend has no `=` junction (page tags are `— N쪽 —`).
  Fix-4 re-run 2026-12-08 (`placement-fix.log`): 6277 pairs, 0 D2-class
  (+5 pairs from the re-wrapped sentence). D3 ink-gap scan
  (`junction_check.py`, `junction-fix.log`): 2601 sub-4px gaps — the
  same font ink-overhang class as the pre-fix scan (2574; the prior
  log predates Fix 3, so its non-P6 lines are stale); the P6 delta is
  confined to the re-wrapped sentence fragments (Russian↔Russian,
  gaps −0.6..+0.4px) — no new CJK↔Cyrillic junction from this fix.

## Translation decisions

Translated into Korean (W50 pair precedent): explanation layer only —
types (Дополните→문장 완성하기, Выберите→하나 고르기,
Сопоставьте→짝짓기, Составьте→문장 만들기, Перепишите→다시 쓰기,
Перефразируйте→바꿔 말하기, Сочинение→작문), instr values, gloss/
bridge strings (Hangul-transliterated headword + `: ` + Korean gloss),
ex notes (Cyrillic headword + `: ` + Korean; verb pairs transliterated
with `→`; match notes as `Russian(Korean) — x`; gloss prefix `해설 — `),
section/feature heads (Fix 3: Korean gloss after U+3000, sizes per
W50), navigation heads, furniture (footer `Lucerna　러시아어 주간지
VOL.8　텍스트는 러시아어　해설은 한국어`, page line `제 {n} 면 / 총
{total} 면`, P8 page tags `— {pg}쪽 —`, P8 title `ОТВЕТЫ　정답 — 면별로
정리돼 있어요. 번호를 찾으세요`, right note `각 문제마다 짧은 해설이
있어요. ✓는 작문이에요`), captions (3: P1 St Basil's, P2 Bolotnaya
rink, P7 Pushkin), credits kept Russian, P1 masthead line 17 →
`러시아어 주간지　VOL.8　СПОРТ　КИНО　ЗИМА`, line 18 → `러시아어
텍스트　한국어 해설 — 한국어 독자를 위한 판` (visible pairing badge),
"A ВЫ?" box keeps the Russian etvous + added Korean para (W50 pattern),
P7 letters keep Russian lt1/lt2/disc + added `disc_ko`, ex. 150 key
kept Russian (W50), note f-string translated, `if e_["type"] ==
"Сочинение"` → `"작문"`. Width-forced shortenings (5 Korean glosses,
in `maps_ko.py`): `КАК ПРОВЕСТИ ВЕЧЕР　저녁`,
`КОРНЕВ: ТРИ ЗОЛОТА　금메달 3` (375.3/377 — tight, verified on card),
`ОВЕЧКИН: ЦИФРЫ　숫자`, `ИГРЫ И «АЛИСА»　게임·알리사`,
`НЕДЕЛЯ 14.12–20.12　14–20일`. P8 head D `D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ
문장 만들기` measures 421.3/422.5 — kept as in W50. KEEP_NOTES
(untranslated): `«Мельница»`, `Григоровича`, `Мацуев`, `Вильнёва`,
`Челябинск`. `render.py` print PDF renamed to
`Lucerna-VOL8-ru-ko.pdf`.

Kept Russian (byte-identical to core): all article text, headlines,
box titles (except the appended glosses above), P7 language-column
paras, quote strings, letters lt1/lt2, model essay, TO-FILL bodies, P8
keys (Russian key parts), `Страница N` page tags in quotes, A2/B1/B2
P7 clinic heads (W50 precedent: topic heads). Weekday/date claims
re-checked with `date -d` (Europe/Moscow + Asia/Seoul): all correct;
the single Korean weekday claim (ex. 113: 12월 14일, 월요일) verified.

## Notes (cursor vs ink — read before misreading the logs)

- P5-ex flow cursor y=2589 vs bottom 2580 looks over, but the last ink
  baseline is y=2552.22 (ex. 82 body tail), ink bottom ≈2558, footer
  hline 2596 — ~38px clear. The 2589 cursor is para-gap bookkeeping
  overshoot, not ink (confirmed on the rendered card).
- P8-keys flow cursor 2175 is likewise NOT the last baseline; the
  real last key baseline is 2557.45 (see Gates).
- Min right margin 7.7px (gates check): worst element is the P5
  `КТО` run ending x=1902.3 — the inherited box-title overhang above;
  next is P1 `.` at 1891.8. Inside the page (edge 1950).
- Junction spacing: 6240 adjacent run pairs measured, 0 placed short
  of `_run_w` (see Gates/D2).

## TO-FILL ×10 (carried over verbatim, none filled)

- Grand Prix Final results (P1 lead).
- First Channel Cup scores (P4 table ×3: Беларусь — Казахстан,
  «Россия 25» — Беларусь, «Россия 25» — Казахстан; + tournament
  results in the table).
- First Channel Cup results + all scores (P4 closing para).
- KHL derby «Динамо» — «Спартак» result (P4 closing para).
- «Ёлки 13» box office, first week (P5).
- Moscow weather 14–20 Dec (P1 weather box).
- «Щелкунчик» Navka show reviews/box office, first week (P3).

## Standing rules honoured

- F-MAIL: no real letters; the editor's examples + disclosure are
  printed, in Korean framing; no reader letter invented.
- P2 weather TO-FILL ×10 carried over verbatim, boxed, unfilled —
  never invent temperatures or results.
- No commit, no push (parent handles insertion).

## Proofread record

- Self-proofread round 1: `proofread-round1.md` in this directory.
  Full read of the .text.md (884 lines) + visual check of all 8 cards.
  **Verdict: FINAL — 0 issues.** Observations (inherited core geometry,
  not defects): P5 `КТО` title +40.3px and P1 `2026 ` +16.7px
  (boxtitle_check, identical in core); P5-ex / P8-keys cursor-vs-ink
  notes above; D2 placement 6240/0.
- Independent proofread round 1: `proofread-round1-independent.md`.
  **Verdict: FINAL — 0 issues**, excluding the known error it listed
  separately in §0: the P6 palladium sentence carried the OLD wording.
  That error is now fixed by Fix 4 — so the round-1 FINAL predates
  the fix and a FRESH independent proofread (round 2) is required.
- Fixes: see `FIX-LOG.md` (Fix 1: P7 hline fy-88; Fix 2: P2 head gloss
  shortened; Fix 3: 18 heads translated; Fix 4: P6 palladium date
  correction — cascade from the live core; D2 measured, no port).
- Builder self-check (Fix 4): `proofread-fix4-selfcheck.md` in this
  directory. Builder self-check only — NOT FINAL, NOT independent.
- Independent proofread round 2: pending (coordinator dispatches
  separately; this edition is ready for it).
