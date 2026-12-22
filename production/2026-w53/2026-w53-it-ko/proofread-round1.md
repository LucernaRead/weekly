# proofread-round1 — 2026-w53-it-ko (builder self-check)

Builder self-proofread only. This is NOT an independent proofread
and NOT a FINAL verdict. A fresh full independent proofread is
still required before any publication.

## Scope checked

- Korean explanation layer read in full at source level (517
  Hangul-bearing strings, deduplicated list in scratch
  korean-strings.txt): furniture, glosses, bridges, instructions,
  captions, chart, P7 tools, P8 notes 1–150, ABSTRACT.
  해요체 throughout; numbers keep Italian decimal comma /
  thousands style as printed (57,78유로, 20.000개, 3.442미터).
- Denominator check: 91% note reads `연휴 전체에 떠나는 사람의
  91%는 이탈리아에 남아요` (holidays as a whole, not only
  Capodanno travellers), matching core.
- Italian layer: frozen; changed-line set equals intended
  explanation lines only; registry keys/bodies/options diff vs
  core = only #150 label; freeze diff adjudicated (see KIT §6).
- Dates/weekdays verified Europe/Rome; TO-FILL 11 preserved,
  nothing pre-written; reader-letter disclosure preserved.
- All mechanical gates green (KIT §6); 8 cards + P8 note crop
  inspected visually.

## Defects found and fixed during build (builder round)

Global string-map collisions where a Korean note string also
matched core Italian text; all fixed with quoted-context map
entries, sources rebuilt, whole issue re-rendered, gates rerun:

1. `a mezzanotte si alza il bicchiere` hit P1 word box + P7 word
   box (core sentences restored verbatim).
2. `piccole e rotonde come monete` hit P2 article paragraph.
3. `La Stelvio è lunga 3.442 metri` hit P4 article paragraph.
4. `La Serie A riprende sabato 2 gennaio` hit P4 article.
5. `Tre film nuovi escono il 1 gennaio` hit Riordina key #46
   (key restored; p8 keydiff went [46] → []).

After fixes: map re-applied to fresh core copies reproduces
edition sources byte-identical; keys 150/150 (except #150 label);
bodies/options AST diff 0.

## Remaining

- Independent proofread (fresh, full) — not done.
- No other open builder issue. Nothing published.
