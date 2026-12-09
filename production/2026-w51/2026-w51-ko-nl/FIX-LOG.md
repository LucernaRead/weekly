# FIX-LOG — W51 ko-nl fan-out (target ko, native nl), 2026-12-08

Core: `production/2026-w51/core-ko/` (round-3 FINAL, 0 issues). Fan-out only:
Korean core layer byte-identical; only the Dutch explanation layer translated.
232 map entries, old strings + counts verified identical to ko-en's map (0
mismatches). Build history below; final build is build 3.

## fix 0 — match-note left sides: Chinese → Hangul (before first build)

Core's P3/P4 match-set notes used Chinese words as the "word" side
(「《第二个信号》」, 「两部电影」, 「冬至」, 「FC首尔」, 「李东炅」, 「金泰君」,
「升降级附加赛次回合」). ko-en's final files use the Hangul forms, which match
the Korean article vocabulary, so the same 7 replacements were applied to
`content34.py` (exact-count asserted):

- 「《第二个信号》」→ `'두번째 시그널'`
- 「两部电影」→ `영화 두 편`
- 「冬至」→ `동지`
- 「FC首尔」→ `FC서울`
- 「李东炅」→ `이동경`
- 「金泰君」→ `김태군`
- 「升降级附加赛次回合」→ `승강 2차전`

Effect: P8 added CJK 24 Hangul characters in the freeze diff (same count as
ko-en's precedent); P1–P7 added CJK 0. `build_map_nl.py` / `map.json` updated
to match.

## fix 1 — trims after first build overflowed (P8 keys + P7 teaser)

First build: TOTAL 150, counts match core, but P8-keys FLOW OVERFLOW
(ended y=2569 vs bottom 2540) and P7 teaser ended 2626.88 (past footer
baseline 2624 / footer line 2596).

- ILI note (5 occurrences, REG notes only): `Het aantal griepachtige
  patiënten is 48,2 per 1.000 polikliniekbezoekers.` →
  `Het ILI-cijfer is 48,2 per 1.000 mensen.` (content12.py ×3, content8.py ×2)
- P7 clinic notes: `Met een eindmedeklinker gebruik je 「을」/「은」.` →
  `Eindmedeklinker: gebruik 「을」/「은」.`; `Een ijsbaan “wordt geopend” —
  gebruik 「열리다」.` → `Een ijsbaan “wordt geopend”: 「열리다」.`;
  `Voorbeeldbrief van de redactie, geen echte brief.` → `Voorbeeldbrief —
  geen echte brief.`
- All trims verified 1-line via `svglib.wrap` before applying.

Result (build 2): P7 FIXED (col3 1776.32, teaser 2518.32 — exactly ko-en's
values). P8 still overflowed (2569) — column-break waste reshuffled, so the
end did not move despite the saved lines.

## fix 2 — P8 overflow: 16 registry-note trims (after build 2)

Diagnosis: `Flow.para(split=False)` costs 13.3px + 15.43px per wrapped line +
0.5 gap per para, so a 1-line answer costs ~29.2px. Content ≈ 158 paras ×
13.8 + ~180 lines × 15.43 ≈ 4,877px vs 4 × 1,212px = 4,848px capacity (~29px
over). Q143–150 were drawn overlapping at y=2553.30 in col 3 (flow clamped
at bottom). A flow simulator replicating `Flow.para(split=False)` reproduced
the build end exactly (col 3, y=2569.23, 7 overflows), then drove the trim
set: all 16 candidates wrap-tested 1-line with `svglib.wrap` at 13.3pt /
422.5px before applying; simulated end with all applied: col 3 y=2515.8,
0 overflows.

Applied (source strings, exact-count asserted; `build_map_nl.py` / `map.json`
regenerated to match, still 232 entries):

- Q5 + Q114 (shared string, 2×): `Aflevering 4 van “The Second Signal”
  wordt uitgezonden op 14 december.` → `Aflevering 4 van “The Second Signal”:
  14 december.`
- Q28: `공제 = inkomen en uitgaven tot en met 31 december tellen mee c` →
  `공제 = inkomen en uitgaven tot 31 december tellen mee c` (also printed as
  a P2 match-set right item — shortening only helps there)
- Q30: `“The Second Signal” wordt uitgezonden op maandag en dinsdag om
  22.00 uur.` → `“The Second Signal”: maandag en dinsdag om 22.00 uur.`
- Q51: `De return van de promotie/degradatie-play-off is in het Gwangju
  World Cup Stadium.` → `De return is in het Gwangju World Cup Stadium.`
- Q55: `De return van de promotie/degradatie-play-off is op 12 december.` →
  `De return is op 12 december.`
- Q59: `De verleden tijd van 확정하다 is 확정했어요` → `Verleden tijd van
  확정하다: 확정했어요`
- Q68: `De fraudeur bij het Hanyang-essayexamen werd gepakt op 29 november.`
  → `Hanyang-fraudeur gepakt op 29 november.`
- Q74: `De aanmelding voor publiek bij SBS Gayo Daejeon sloot op 2
  december.` → `Publieksaanmelding SBS Gayo Daejeon sloot op 2 december.`
- Q85: `De andere 8 locaties bereiden zich voor om een voor een te
  hervatten.` → `De andere 8 locaties hervatten een voor een.`
- Q86: `De cyberaanval werd bevestigd in de vroege uren van 6 december.` →
  `Cyberaanval bevestigd in de vroege uren van 6 december.`
- Q87: `De wet tegen koersdruk geldt voor beursbedrijven met een PBR onder
  0,8.` → `Wet tegen koersdruk: beursbedrijven met PBR onder 0,8.`
- Q90: `De export in november bereikte een maandrecord van $121,6 miljard.`
  → `Export november: maandrecord van $121,6 miljard.`
- Q98: `Een stop in de batterijlevering kan autofabrieken stilleggen.` →
  `Een batterijstop kan autofabrieken stilleggen.`
- Q111: `Veel mensen dragen een mondkapje omdat de griep zich verspreidt.`
  → `Veel mensen dragen een mondkapje door de griep.`
- Q112: `Mensen dragen een mondkapje omdat de griep zich verspreidt.` →
  `Mensen dragen een mondkapje door de griep.`
- Q130: `Ze gaat zaterdag naar het Dongji-evenement in Unhyeongung.` →
  `Zaterdag naar het Dongji-evenement in Unhyeongung.`

Notes trimmed are answer notes only: they affect P8 answers + `.text.md`,
never the P1–P7 exercise bodies (except Q28, printed as a P2 match item).
No Korean key, stem, fact, or number was changed.

Result (build 3): P8-keys ends y=2516 (bottom 2540), 0 FLOW OVERFLOW /
HEAD TOO WIDE; Q143–150 no longer overlap (Q150 baseline y=2499.88,
separator 2516.68). P7 unchanged (teaser 2518.32).

## fix 3 — gate regressions from Dutch text being too long (after build 2)

Core is 0 flags / 0 SPILL / 0 DEFECT on all three gates; build 2 showed 8
occlusion flags, 2 spills, 2 boxtitle defects — all caused by Dutch strings
longer than the core's Chinese ones:

- P1 box title `숫자로 보는 이번 주　Deze week in cijfers` — boxtitle
  over +24.9px (core −18.0). → `…　Week in cijfers` (ink 429.2 → 374.6px).
- P6 box title `이번 주의 경제 숫자　De economie deze week in cijfers` —
  boxtitle over +169.9px, and the overflowing ink overlapped the feature
  headline `영화 두 편 — 12…` (7 TEXTX flags) + 39% covered by a later rect
  (1 COVER flag). → `…　Economiecijfers` (ink 574.2 → 389.8px). (ko-en used
  the same short-title convention: `Figures` / `Economy figures`.)
- P2 calendar strip (Dec dates, size 19 sans, width 378.5): two Dutch lines
  wrapped to 2 lines and spilled +8.76px below their boxes, overlapping the
  next row's Korean text (`eindigt` over `문장으로`, `Unhyeongung` over
  `일에` / `끝나요`). → `18 december: eindejaarsvooruitblik eindigt`
  (dropped `de`, 1 line) and `19 december: Dongji in Unhyeongung` (dropped
  `-evenement`, 1 line); both wrap-tested 1-line before applying.

Result (build 3): occlusion **0 flags**, spill **0 SPILL** (407 OBSERVE),
boxtitle **0 DEFECT** (0 OBSERVE). All three gates re-run on build 3.
