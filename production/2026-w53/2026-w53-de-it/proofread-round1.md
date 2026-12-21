# Proofread round 1 (builder self-check, NOT FINAL) — 2026-w53-de-it

Date: 2026-12-21. Builder self-proofread only; a fresh full independent
round is still required before FINAL (SOP §8.4).

## Scope checked
- Full visible text (2026-w53-de-it.text.md) read against core-de:
  German core layer frozen (changed-line counts vs core identical to
  the de-en sibling in every source file; registry n/page/level/key/
  note diffs 0/150; p8 compare CLEAN keydiff=[]).
- Italian explanation layer read in full: bridges/glosses (German term
  kept), vocab lists, P7 toolbox/clinic/phrase glosses, etvous boxes
  (formal Lei), furniture/badge (TESTI IN TEDESCO / SPIEGAZIONI IN
  ITALIANO on masthead, tagline and all 8 footers), type/instr labels.
- All 8 cards viewed individually; P2 re-viewed after fix.
- Weekdays with `date -d` Europe/Berlin; TO-FILL 10 markers verbatim,
  nothing pre-written; ABSTRACT one line, no ASCII double quotes.

## Findings and fixes (each: fix → full rebuild → all gates re-run)
1. P7 occlusion LINEX: Italian toolbox wrapped 2 lines taller than
   core, word box crossed the SÄTZE rule. Shortened two glosses to
   core line count ("Es steht noch aus. = Risultato in attesa.",
   "Meiner Meinung nach ... = Secondo me"). Occlusion 0 flags after.
2. P2 etvous "È libero" assumed masculine reader; changed to
   gender-neutral "È in ferie tra Natale e Capodanno?".

## Retained as-is
- German heads/box titles/captions/matching definitions/keys/notes
  stay German, mirroring the de-en/W52 de-it convention.
- "Cloze" type label kept from W52 de-it convention.
- P8 answers at 9.75 pt floor, bottom white space — inherited from core.

## Gates (final build)
run TOTAL 150 zero warnings; verify rc=0; freeze baseline 8/8,
diff added CJK 6 (all U+3000); p8 CLEAN; occlusion 0; boxtitle
0/0; spill 0 SPILL / 89 OBSERVE; pdftotext print=web 46,206 B
byte-identical; JPEG q80 render diff worst 0.000081 print /
0.000370 web (≤0.0005); pdffonts all embedded/subset/unicode.

Conclusion: builder self-check clean after the two fixes above.
NOT FINAL — independent proofread still required.
