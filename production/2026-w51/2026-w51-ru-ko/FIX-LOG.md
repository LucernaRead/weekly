# FIX-LOG — 2026-w51-ru-ko

Edition: Russian target × Korean reader, VOL.8, week 14–20 December 2026.
Core: `core-ru/` (FINAL, round 3, 0 issues, print PDF SHA
`3ef3447b5379cea97028ddfe198b5c5b70a9e4afd455f43abad437d32803891b`).
Build: `hidden_files/w51/scratch-fanout-ru-ko-dec07/`.

## Fix 1 — P7 hline crosses the Korean disclosure (occlusion 7 LINEX → 0)

`occlusion_audit.py` run 1 flagged 7 `[LINEX]` on P7: the hline at
`fy-36` (y=1780) crossed the Korean disclosure line-2 ink (baseline
1792). Root cause: the W50 fix1 value `fy-36` does not transfer — in
W51 the Russian disclosure last baseline is y=1703 and the Korean
disclosure first baseline is y=1763.6, so the clear gap is ~1705..1749
(centre ~1728). Fix: `build/content7.py` hline `fy-36` → `fy-88`
(y=1728), recorded in `maps_ko.py`. Re-ran run.py + occlusion audit:
0 flags. (Also fixed in the map so a rebuild reproduces it.)

## Fix 2 — P2 box title overflow (boxtitle 3 DEFECT → 2, both inherited)

`boxtitle_check.py` run 1 flagged `P2 [TITLE] +19.7px '날짜'`: the head
`РОЖДЕСТВО: ДАТЫ　크리스마스 날짜` overflowed its box. Fix: shortened
the Korean gloss to `날짜` (`РОЖДЕСТВО: ДАТЫ　날짜`), in
`build/content12.py` and `maps_ko.py`. Re-ran run.py + boxtitle:
2 DEFECT, both identical in the core (`P1 [BODY] 2026 ` +16.7px,
`P5 [TITLE] КТО` +40.3px) — inherited core geometry, observed not
fixed (same as ru-es).

## Fix 3 — e.head/f.head section heads untranslated (found in visual proofread)

`apply_map.py` covered `.ex()` / `.match_set()` / `.gloss()` /
`.bridge()` + literals only — it never touched `.head()` calls, so 18
exercise/feature heads stayed Russian-only (e.g. `A　ПОНИМАНИЕ`,
`B　ГЛАГОЛЫ И ФОРМЫ`, `ПОГОДА НА НЕДЕЛЕ?`). The freeze-diff gates did
not catch it (the Russian strings are core-frozen, so nothing was
"removed"). Found by comparing the rendered P2 card against the W50
ru-ko pair precedent, which translates heads (Korean gloss after
U+3000). Fix: applied the 18 glosses from `maps_ko.py` HEADS_KO
(W50 glosses reused verbatim where they exist; fresh glosses for
W51-only heads: `크리스마스와 날짜`, `운동선수`, `문화`, `영화`,
`주말 보내기`, `17일의 다른 소식`, `보셨어요?`); sizes follow W50
(25, dropping to 23/20 where the gloss does not fit CW=422.5;
`КАЛЕНДАРЬ И ДИАГРАММА` to 18 — 20 still trips HEAD TOO WIDE in
P6-ex). One gloss shortened for fit: `C　СОЕДИНИТЕ ПРЕДЛОЖЕНИЯ` takes
`합치기`, not W50's `문장 합치기`. Re-ran run.py: 0 OVERFLOW /
0 HEAD TOO WIDE, TOTAL 150; all gates re-run green (see KIT).
A2/B1/B2 P7 clinic heads (`A2　ЗИМА В СЛОВАХ` etc.) stay Russian —
W50 precedent (topic heads, like article headlines).

## D2/D2b junction measurement (no port — measured, not a defect)

Task D2 watch: measured every adjacent-run placement on all 8 SVGs
(`placement_check.py`: 6240 adjacent start-anchored pairs; expected
delta = `_run_w` of the left run). Result: 0 pairs placed >1px short
of `_run_w`; smallest shortfall −0.63px (one `«` pair, sub-pixel
rounding); all other diffs ≥ −0.1px. The core `svglib.py` already
carries the W47 unkerned-sum fix, the 2026-11-12 ru-ko Hangul
whole-string fix, and the D1 leading-space fix — and this edition's
`svglib.py` is byte-identical to the core's. No D2b (per-glyph rounded
sum) port: placement already matches `_run_w` to <1px everywhere.
(The raw ink-gap scan also shows ~0px ink gaps at em-dash/quote
junctions, but those are the font's ink overhang — the space advance
IS in the placement, verified by the x-deltas — and identical junctions
exist in the frozen core text.) P8 legend has no `=` junction (page
tags are `— N쪽 —`); the `=`-class check is not applicable.

## Fix 4 — P6 palladium date correction (cascade from the live core, 2026-12-08)

The parent adopted the live core as FINAL, so the edition's P6
palladium sentence is corrected to match it (the independent
proofread round 1 listed this as the single known error in its §0).

- Exact change, `content56.py:130` only (verified verbatim against
  BOTH `core-ru/content56.py:130` and the published sibling
  `2026-w51-ru-nl/content56.py:130` before rebuilding — the two
  agree):
  - OLD: `Работа вышла 2 декабря в журнале Nature Communications.`
  - NEW: `О работе сообщили 2 декабря: она вышла в журнале Nature
    Communications 11 сентября.`
  - Facts: paper published 11 Sep 2026 (DOI
    10.1038/s41467-026-77431-1); 2 Dec is the Skoltech news day.
  - No other file touched; no other wording changed. (The sentence
    occurs exactly once in the edition: content56.py:130,
    text.md:471, once in each PDF text layer.)
- Rebuild (scratch `hidden_files/w51/scratch-fix-ru-ko-palladium/`):
  run.py in a scratch build copy only (rc=0, TOTAL 150, identical
  by-level/by-page/by-type stats, 0 OVERFLOW / 0 TOO WIDE); only the
  p6 SVG changed (`cab74b34…` → `5708772e…`, other 7 SVGs
  byte-identical); only that SVG copied into the edition; render.py
  in the edition dir under the render lock (claimed 06:30:26Z after a
  ~40 s wait for a concurrent holder; memory available 1331 MB at
  claim, ≥1031 MB throughout; lock released after webpdf) — only
  `p6-razbor.png` changed (808,345 → 812,760 B; other 7 cards same
  byte sizes as pre-fix). Fat print PDF 21,960,738 B slimmed in place
  (jpeg_passthrough A4×150 q80 → 2,980,283 B; font_dedup →
  749,365 B); slim text layer byte-identical to the fat render's.
  Web PDF rebuilt via `tools/webpdf.py` (rc=0). `.text.md`
  re-exported from the fixed sources.
- New products: print PDF 749,365 B, sha256
  `7b271ab691f4c02708105c87b597455cf5a66a37a7d492edfde1288d5c38b65d`;
  web PDF 3,054,923 B, sha256
  `6e72586d8a43806c6eb1d1f85f2081056038a8f9faec83a2919be59cae362d2a`
  (60,794 text bytes); text.md 67,718 B, sha256
  `1081a1759e74a8452ec4910e81963b3a51a37f07279a7dd0454e6e34406f3daf`;
  ABSTRACT.txt unchanged (320 B, sha256 `f35aba9f…842`).
- Gates re-run (all logs in the Fix-4 scratch dir): freeze baseline
  8/8; freeze diff vs the LIVE core (regenerated from current core
  sources, 8/8) adjudicated **PASS** (bad_removed=0, bad_added=0,
  a4_only=0; added CJK 2883, added Latin 60); gates.py 18/18 PASS;
  check_core GOLDEN 8, BAD 0, gloss fails 0, orphans [], collisions 0;
  p8 extract 150/150, compare vs live core **CLEAN**; occlusion 0
  flags; boxtitle 1 DEFECT + 1 OBSERVE (both inherited core geometry,
  unchanged); spill 0 SPILL (264 OBSERVE); D2 placement 6277 pairs,
  0 D2-class; D3 ink-gap scan: P6 delta confined to the re-wrapped
  sentence fragments, no new CJK↔Cyrillic junction; dump_cjk 311
  literals (all Korean layer — the KIT's 307 was a stale pre-Fix-3
  count); print vs web pdftotext byte-identical (60,794 B); P8 min
  font 9.75pt both PDFs; P8 last key baseline y=2557.45 re-measured
  two ways (SVG `<text y>` 2557.448; print-PDF span origin 1918.09pt),
  unchanged, inside the 2560 guide. P6 card viewed: the new sentence
  renders cleanly over 3 lines, no overflow/overlap.
- Verification of scope: `.text.md` diff vs the pre-fix export shows
  exactly ONE line changed (line 471, the sentence); print-PDF text
  diff old-vs-new shows only the sentence (new fragments `О работе
  сообщили`, `Communications 11 сентября.` each 1× in both PDF text
  layers; old fragments 0×); `content56.py` diff vs the live core
  now shows NO palladium-sentence difference (only the Korean map
  changes).
- KIT updated (§Source live-core SHAs, Build, §5 p6 hash, Gates,
  Proofread record). The round-1 FINAL predates this fix — a FRESH
  independent proofread (round 2) is required; the coordinator
  dispatches it separately. Builder self-check:
  `proofread-fix4-selfcheck.md` (NOT FINAL, NOT independent).

## Core changed under the build (NOT fixed here — needs a parent decision)

During this build the core `content56.py` P6 palladium sentence was
edited (18:37:49 UTC) and the core p6 SVG re-rendered (18:39:52 UTC)
by the `fix-ru-palladium-dec07` agent, which then re-rendered the core
print + web PDFs (18:57 UTC; new print PDF 17,000,688 B, SHA
`357c922b39951a4764acf2d756b82c8606f31021536616c9b2903e2b56af14f5`,
web SHA `832283a1ccbddcd9294d2677c3c3d9b801984ed42cb21b75d4523feb05a44eeb`).
The sentence changed from `Работа вышла 2 декабря в журнале Nature
Communications.` (the FINAL core as shipped: PDF SHA `3ef3447b…`,
text.md, KIT §3) to `О работе сообщили 2 декабря: она вышла в
журнале Nature Communications 11 сентября.` This edition matches the
FINAL core as shipped (freeze diff vs the FINAL core SVGs: PASS,
`diff-ru-ko.json` / `adjudicate.log` rc=0). Against the live core SVG
the freeze diff flags only that one sentence (bad_removed=5,
bad_added=1, a4_only=1 — the re-wrap fragment `Работа`). If the parent
adopts the new core as FINAL, this edition needs a P6-only rebuild
(re-copy `content56.py`, re-apply the map, re-run, re-render); until
then this edition is built from, and faithful to, the FINAL core named
in the task.

**Resolved 2026-12-08 by Fix 4 above:** the parent adopted the live
core; the P6-only rebuild was done (single-sentence replacement, not
a full re-copy + re-apply — the sentence was the only delta); the
freeze diff vs the live core now adjudicates PASS (0/0/0).
