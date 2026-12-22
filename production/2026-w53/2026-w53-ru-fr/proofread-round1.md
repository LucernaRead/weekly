# Proofread round 1 — builder self-check, 2026-w53 ru-fr (VOL.10)

Builder self-check only. This is NOT an independent proofread and NOT FINAL.
Independent proofread with zero findings is still required before publish.

## What was checked

- Full French explanation layer read against the Russian core: glosses, bridges,
  captions, bylines, exercise instructions, registry notes, P7 error clinic and
  golden-phrase notes, P8 answer notes (150/150 notes and keys checked against
  core via p8.py compare CLEAN and registry dump TOTAL 150).
- Russian stems, options, match sets, keys, headlines, side boxes, model text
  (89 words) and golden quotes frozen verbatim; matching/cloze stems Russian,
  stem dates not translated.
- Source qualifiers retained («По российским СМИ, декабрь 2026 г.»,
  «environ 5,2 millions», P6 federal-figures qualifier, «jusqu'au 10 janvier inclus»).
- Weekdays verified with date -d (Europe/Moscow): 2026-12-28 Mon, 12-31 Thu,
  2027-01-01 Fri, 01-03 Sun, 01-04 Mon, 01-07 Thu, 01-09 Sat, 01-10 Sun,
  01-11 Mon, 01-14 Thu.
- All 8 final cards viewed full-page; enlarged crops viewed for seam-risk areas
  (P1 masthead and word box, P5 queries box, P7 clinic, P8 match notes).
  No overflow, overlap, footer invasion, clipped bilingual titles, or
  Cyrillic/Latin ink touching on the final render.
- Seam geometry scan bidirectional: 116 Cyrillic<->Latin boundaries, 0 flags
  under 2 px, minimum ink gap 3.15 px (P8 match notes).
- .text.md read through exercise/gloss lines; internal-semantics grep 0;
  TOC page numbers, stems and golden-phrase sources complete; TO-FILL 10 verbatim.

## Defects found and fixed in this round

1. P7 occlusion LINEX from French clinic/disclosure wrapping — shortened.
2. Boxtitle overflows EN CHIFFRES / DANS LA PRESSE / CLINIQUE DES ERREURS — shortened.
3. Standalone «sans» tripping .text.md internal grep — reworded to «chômé».
4. P1 badge line overlapped by moth icon on rendered card — line removed.
5. French colon-before-Cyrillic seams tight on rendered cards — reworded.

## Remaining

- TO-FILL 10 carried verbatim from core (see WEEKLY-KIT.md); fill before print.
- Independent proofread round required; builder does not self-certify FINAL.
