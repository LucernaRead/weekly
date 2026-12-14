# Proofread round 1 (builder self-check, NOT FINAL) — W52 fr-es VOL.9

Builder self-check only; does not count as the independent round per SOP §8.
Awaiting independent proofread.

## Scope checked
- Core core-fr FINAL (round 3, zero issues); core four SHA recomputed at start and
  end, all match dispatch. French core layer untouched: content*.py byte-identical
  to core (cmp), only expl.py + svglib _D5_READER latin + render.py PDF name differ.
- Explanation layer: all 309 expl.py keys read in Spanish against the French core
  values; furniture/badge/gloss prefix `Nota — ` follow W51 fr-es. Frozen French
  reformulation stems stem_e1–e5 byte-identical.
- 8 cards viewed page by page: no overflow, overlap, footer intrusion or tofu;
  Spanish accents (á é í ó ú ñ ¿ ¡) render correctly; badge and footer pairing
  visible on P1 and every page (`Página N de 8`).
- Exercises: TOTAL 150 (10/15/18/18/17/18/12/42; A2 51 B1 76 B2 23); registry vs
  core differs only in note fields (145) and #150 writing key; p8.py compare CLEAN,
  noted 121/150 both, keydiff=[150].
- TO-FILL: 10 literal markers preserved (text.md 10, SVG 10, pdftotext 10), same
  slots/dates as core KIT table.
- Dates/weekdays: `TZ='Europe/Paris' date -d` — 2026-12-21 Monday, 2026-12-25
  Friday, 2026-12-27 Sunday, matching the Spanish date lines.
- Gates: run.py zero warnings; freeze baseline 8/8; freeze diff added CJK 17 ×
  U+3000 only; occlusion_audit 0 flags; boxtitle_check 0 DEFECT (after 2 fixes);
  spill_sweep 0 SPILL; pdftotext print/web byte-identical 48,879 B before and
  after JPEG passthrough; print q80 render diff worst 0.000137, web q85 worst
  0.000141 (q80 web was 0.000524, over the 0.0005 gate — q85 recorded in KIT).
- P8 answer min font 11.25 pt; last content bbox bottom 1914.4 pt / 2025 pt.
- ABSTRACT.txt: single Spanish line, no ASCII double quotes.

## Fixes made during build
1. boxtitle P4 title `LES MOTS DU SPORT　DEPORTE` +2.5 px over → `MOTS DU SPORT　DEPORTE`.
2. boxtitle P5 word-list line `une séance — una película a una hora precisa`
   +38.5 px over → `une séance — una sesión de cine`.
Both in expl.py only; rebuilt and re-gated green. No content*.py change.

## Retained / notes for independent proofreader
- Web PDF compressed at q85, not q80 (render-diff gate; see KIT Measurements).
- P1 badge line is long (W51 form) and ends close to the right column; occlusion
  audit 0 flags and visually clear.
- `MICRO-DRILLS` headings kept as in core/W51/fr-en.
- Headings `EL DEPORTE EN CIFRAS`, `NAVIDAD EN TRES FRASES`, `MERCADOS Y CINE`
  are Spanish-only (width), following the fr-en shortening pattern.

Verdict: builder self-check complete, no open builder-side issues found.
NOT FINAL — independent proofread required.
