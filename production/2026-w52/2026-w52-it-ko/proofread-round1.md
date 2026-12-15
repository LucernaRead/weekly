# Builder self-proofread round 1 — 2026-w52-it-ko VOL.9

Builder self-check, 2026-12-14. **Not FINAL** — independent proofread
still required per SOP §8.

Scope: all content sources read in full (content12/34/56/7/8,
bslib4 furniture); all 150 registry keys/notes read and checked
against stems and core registry (keys identical to core; #150 label
translated); dates/weekdays verified with `date -d` Europe/Rome
(21 Mon – 27 Sun Dec 2026, 31 Thu, 2 Jan Sat); all 8 cards visually
inspected + P7/P8 zooms; mechanical gates rerun (see WEEKLY-KIT §6).

Findings (both fixed in build 2, gates rerun green):
1. P7 FRASI page refs still Italian «(Pagina N)» → «(N면)».
2. P8 answer keys: CJK↔Latin junction spaces visually collapsed at
   13 px (Hangul run kerned measure vs CairoSVG per-glyph rounding).
   Fixed in svglib (D2c: CJK-class runs advance by per-glyph rounded
   sum); zoom-verified clear after rebuild.

Retained as-is (with reason):
- Italian gloss word lists, bylines («Livello: A2»), exercise section
  heads and chart labels stay Italian — target-language furniture,
  same as core and W51 it-ko; Korean glosses added to box/section
  heads where width allowed.
- TO-FILL 11 markers unfilled, verbatim from core.
- Reader letters: editors' example + Korean disclosure (no real
  letter arrived; F-MAIL rolls to VOL.10).

Korean layer check: no English explanation remnants (SVG scan:
"the/and" hits are inside base64 image data only); no
subjunctive/conditional English grammar terms (접속법/조건법 used);
numbers in notes in Korean format (42.0%, 181.60유로, 약 6,558개).
