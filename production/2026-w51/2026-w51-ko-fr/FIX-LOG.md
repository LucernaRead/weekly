# FIX-LOG — W51 ko-fr fan-out (VOL.8), builder fixes

Date: 2026-12-08. Fan-out builder: fanout-ko-fr-dec08. Source core: `core-ko`
(round-3 FINAL, 0 issues). All fixes are in the French explanation layer
only; the Korean core layer stays byte-identical. No commit/push (builder
never commits).

Build / render sequence (full log in
`scratch-fanout-ko-fr-dec08/run*.log`, `render.log`):

- Run 1: TOTAL 150, but **3× FLOW OVERFLOW [P8-keys]**, keys end y=2569 >
  bottom 2540. → F1.
- Run 2: still 2 overflows (Q149/Q150 clamped), keys end still 2569.
  Root cause found: P8 keys are drawn in SERIF, not sans (see F2). → F2.
- Run 3: **TOTAL 150, 0 overflows, P8-keys ends 2529** (bottom 2540).
- Gates round 1 (on run-3 products): occlusion 2 TEXTX flags, boxtitle
  4 DEFECT — all French box titles too wide. → F3.
- Run 4: **TOTAL 150, 0 overflows, P8-keys ends 2529**. All gates re-run
  green (see KIT).
- Render 1 (pre-F3, 2026-12-08 20:39–20:51 UTC): print PDF 54,064,278 B,
  `f23d1aa31af11ce6ffbedad52cded69d7e70a7c272864fdcf0c06b326bd51756`;
  web PDF 2,286,319 B,
  `8eaa0a5eeb306dd6e0c1b7c2dd18cbe9e59792c4a0526b44d3ad1df3ef60e607`.
  Superseded by the post-F3 render.
- Render 2 (post-F3): driver killed by SIGTERM ~22:03Z at attempt 652
  (runtime restart), never claimed the lock.
- Render 3 (post-F3): driver killed by SIGTERM ~23:05Z at attempt 696
  (runtime restart), never claimed the lock.
- Render 4 (post-F3, 23:12:09–23:16:31Z): lock claimed at attempt 75;
  render.py exit 0, webpdf.py exit 0, copy exit 0. Final products:
  print PDF 54,064,103 B,
  `ec105b3ef80f41b0ca939f8202dbbdd084c75385dfebb152e00f7f136dc198ad`;
  web PDF 2,286,145 B,
  `97abf32538c2147ef28d214681f8bacba20c3aee463370e3cadd154c1ee9a4af`;
  `.text.md` 42,990 B,
  `399dfd86428e5ea8ea773abf1e3a5225010ce966d96ec8ece48b95af0a21ca5d`.

## F1 — P8-D "Ordre: " label dropped

Cause: the French P8-D word-order notes ran 2 lines each at the keys
column width, pushing the keys column 29 units past the bottom (end 2569
vs 2540).

Fix (`content8.py` via `fix_f1.py`): dropped the `Ordre: ` label from the
three P8-D word-order notes (Q133/Q134 `Sujet + temps + lieu + verbe`,
Q135 `Sujet + temps + objet + verbe`); facts kept. W50 ko-fr precedent:
tighten P8 key notes to 1 line.

Verification: run 2 still showed 2 overflows (Q149/Q150 clamped) — the
label drop alone was not enough; the real cause was F2. The F1 change
stays (it is correct on its own merits and matches the W50 precedent).

## F2 — Q111 + Q115 key notes shortened (serif measurement)

Cause: P8 keys are drawn in SERIF (`Flow.para` default `kind="serif"`),
not sans. The first width measurements used sans and undercounted wraps.
`sim_keys.py` replicates the Flow packing exactly with serif and
reproduced run 2 exactly (overflows Q149, Q150; col 3 ends 2569.2).
Flow.para pitch per para = size + nlines×size×lh + gap
(13.3 + 15.43/line + 0.5).

Fix (`content8.py` via `fix_f2.py`):

- Q111 note: `Comme la grippe se propage, beaucoup de gens portent un
  masque` → `Comme la grippe se propage, on porte un masque`
  (386.7pt in serif). Fact kept (mask-wearing because flu spreads).
- Q115 note: `La liste de présélection des Oscars annoncée le 15 décembre,
  heure locale` → `Présélection des Oscars le 15 décembre, heure locale`
  (374.8pt). Facts kept (Oscar shortlist, Dec 15, local time).

Verification: simulator with F2: 0 overflows, col 3 ends 2529.5.
Run 3: TOTAL 150, 0 overflows, P8-keys ends 2529. P8 last-line baseline
measured on the final print PDF with PyMuPDF: true last content baseline
y_svg=2533.7 (Q111 note 2nd line, the F2-shortened line), ≤ bottom 2540
(6.3 units clearance). Min font in keys region 9.975pt ≥ 9.75pt floor
(matches core).

Lesson: all P8 key width/wrap measurements must use serif.

## F3 — 4 French box titles shortened

Cause: a box title is ONE string 'Korean headword + U+3000 + French
subtitle' drawn sans-bold 23pt; the French subtitles pushed total ink
past the box edge into adjacent Korean text. First gates round:
occlusion audit 2 TEXTX flags (`[TEXTX] p1-pyoji.svg 'Les chiffres de la
semaine' — ink overlaps '오스카' by 38.4x9.4px`; `[TEXTX] p6-gipi.svg
"L'économie de la semaine" — ink overlaps '영화' by 34.4x11.1px`) and
boxtitle check 4 DEFECT (P1 'Les chiffres de la semaine' over +88.9px;
P2 "Le calendrier de fin d'année" over +15.5px, regression vs core
-18.0px; P2 'Se protéger de la grippe' over +19.2px, regression vs
core; P6 "L'économie de la semaine" over +84.9px).

Fix (`content12.py`, `content56.py` via `fix_f3.py`; measured with
`svglib.text_w` sans/bold/23 on the full combined title; the boxtitle
check measures true ink, ~18px narrower than advance width, so text_w
deltas are conservative):

- P1 'Les chiffres de la semaine' → 'Les chiffres' (saves 155.2pt;
  new slack ≈ +66px).
- P2 'Le calendrier de fin d'année' → 'Calendrier de fin d'année'
  (saves 27.7pt; new slack ≈ +12px).
- P2 'Se protéger de la grippe' → 'Contre la grippe' (saves 81.6pt;
  new slack ≈ +62px).
- P6 "L'économie de la semaine" → "L'économie" (saves 155.2pt;
  new slack ≈ +70px).

Verification: run 4 TOTAL 150, 0 overflows, P8-keys ends 2529. Boxtitle
re-run on the new SVGs: 0 DEFECT, 0 OBSERVE (109 titles, 1065 body
lines). Occlusion re-run: 0 flags. Freeze diff re-run: added CJK 0 on
every page. p8 re-run: 150/150, CLEAN, keydiff=[137,138,139]. Cards
viewed: all four shortened titles fit their boxes with room.

Lesson: a boxtitle/occlusion re-run that still shows old defects may be
reading STALE edition SVGs (the edition svg/ is only refreshed by the
render driver's copy step) — copy build/svg/ into the edition svg/
before re-running SVG-reading gates, or run the gate on build/svg.

## T1 — CJK lookalike transcription catches

Cause: Hangul and Han characters that look identical to the eye. The
generator's count check catches what eyes miss — verify by count, never
by eye.

- P2 match note: source Hangul is `공제` (U+공), not Chinese `公제`.
  Fixed via `fix_gongje.py`.
- P8 answers header: source uses Hangul `답` (U+B2F5), not Chinese `答`
  (U+7B54). Fixed via `fix_dap.py`.
- Missed rule found by post-apply CJK scan: `content34.py:88`
  `"两部电影12月16日上映"` had no rule. Added via `fix_liangbu.py`, map
  regenerated, applied (1 replacement).

Verification: after the fixes, rendered-content CJK in the 5 content
files = only the 8 deliberate kept items (match-note headwords
`《第二个信号》`, `两部电影`, `冬至`, `FC首尔`, `李东炅`, `金泰君`,
`升降级附加赛次回合` and clinic note `「中」`).

## T2 — Substring-pair disambiguation

Cause: five short source strings are substrings of longer ones; a naive
literal replacement would corrupt the longer string.

Fix (`fix_substrings.py`): quote+comma delimiters —
`冬至12月22日` ⊂ `冬至12月22日上午5点50分`;
`无人机案二审判处23年` ⊂ `…有期徒刑`; `在电影上映之前订票` ⊂
`要在电影上映之前订票`; `周五去溜冰场` ⊂ `河恩周五去溜冰场`; bare
`单选` ⊂ `完形单选` (content8 uses quoted `"单选",` / `"完形单选",`
forms; MECH loop skips the bare forms for content8).

Verification: `gen_map_from_core.py` post-apply — every old string absent
from the edition, every new string present with the correct count; the
only 10 "mismatches" are same-new-string collisions, all explained
(`完成句子`+`填空` → `Compléter`; `语序：…`+`主语+…的语序` → same French
note).

## Map accounting

`map.json`: 277 rules, 475 replacements (31 dropped zero-count mechanical
labels). `translations.py` updated for F1 + F2 + F3 so the map stays an
accurate record; `map.json` regenerated from core each time.
