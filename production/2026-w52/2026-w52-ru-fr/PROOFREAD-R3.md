FINAL — complete fresh independent proofread round, zero findings.

# Proofread R3 (independent) — 2026-w52-ru-fr (VOL.9, target ru, reader fr)

Fresh sceptical pass after the byline re-render. Read in full: SOP
(`/home/hatch/workspace/weekly-direct/SOP.md`),
`/home/hatch/workspace/weekly-git/AGENTS.md`, generic brief
(`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/brief-proofreader.md`),
this edition's WEEKLY-KIT.md / FIX-log.md / SYNC-LOG.md, the full
`2026-w52-ru-fr.text.md` line-diffed against core-ru, and all 8 cards
viewed full-page. No file modified except this report; no
insert/commit/push; `/home/hatch/workspace/weekly-direct` untouched.

## Previous defect: fixed, verified independently

- Byline per page, print and web identical (pdftotext, page by page):
  p1 «Rédaction de Lucerna / Niveau : A2», p2 A2, p3 «A2 → B1»,
  p4 «Rédaction sportive de Lucerna / Niveau : B1», p5 B1, p6 B2.
  Old long form: «De la rédaction» 0 hits, «Niveau de lecture» 0 hits
  in both PDFs. Short byline also visible on cards p1/2/3/5/6,
  sportive on p4.
- Stronger check (the round-2 method): SVG `<text>` character
  multiset vs pdftotext, whitespace ignored, per page — exact match
  on all 8 pages for BOTH print and web (p1 3,257; p2 4,171;
  p3 3,979; p4 3,855; p5 3,872; p6 3,596; p7 3,349; p8 7,280
  non-space chars; empty diff both directions). PDFs/cards are no
  longer stale; no equivalence argument is needed or used.

## Four SHA recomputed (match dispatch and KIT exactly)

- text `2026-w52-ru-fr.text.md` 69,674 B
  `c7433b618c7ee01c7fca08e9f16b35cddf1c33bd14be2f84e243496dfe564f3a`
- print `Lucerna-VOL9-ru-fr.pdf` 779,075 B
  `95caef36ce089124ec2903f145c79ac878fa70a52ab1ef1e50152893ad8f00ae`
- web `Lucerna-VOL9-ru-fr.web.pdf` 599,439 B
  `5398d4787678c0c02db1c5469fc69296c6bba070f3968bc2d78c22b72ec468ae`
- `ABSTRACT.txt` 598 B
  `ffe95888893cc162b825affd64aac5e343232dcf3d0252dd1f58165e33ad5317`

## Mechanical gates re-run by me

- `occlusion_audit.py svg` (venv python, real run, no --selftest
  flag; built-in positive control fired): selftest OK, 0 flags.
- `boxtitle_check.py .`: 80 titles, 807 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal. Headings 95 excluding title = core 95;
  heading diff vs core is only added French furniture suffixes.
- `spill_sweep.py .`: 39 boxes, 173 candidates, 0 SPILL.
- `p8.py compare --total 150`: core 150 noted, edition 150 noted,
  CLEAN, missing=[] extra_count=0 keydiff=[] (note-set equal).
- `check_core.py .`: golden 8×2, BAD 0, gloss fails 0, orphan
  line-starts [], same-baseline collisions 0.
- `freeze.py diff`: added CJK only U+3000 ×51 (furniture separator);
  removed/added strings audited line-by-line — explanation layer only.
- PDFs: print 8 pages, web 8 pages, 1462.5×2025 pt each.
  pdftotext print = web byte-identical, 64,662 B each
  (sha256 71f690313a6b9ab9f6751d63d49e9e54ea3eeb250b4803d0af507e0d7254fc08);
  web text layer present and complete. Fonts embedded subsets
  (Newsreader / Noto Sans / Noto Serif / UnifrakturMaguntia /
  Noto Sans+Serif CJK SC).
- Cyrillic↔Latin word gaps (PDF bbox, same-line junctions):
  12 junctions, 0 negative, minimum +2.35 pt. No eaten spaces;
  serif Cyrillic spacing on cards matches the frozen core layout.
- Weekdays via `date -d` (Europe/Moscow): 21 Dec 2026 Mon …
  27 Sun, 30 Wed, 31 Thu; 1 Jan 2027 Fri, 7 Thu, 10 Sun, 11 Mon;
  6 Feb 2027 Sat. All date/weekday pairings in text and keys agree.

## Content checks (full round, not byline only)

- 8 cards viewed full-page (p1–p8): no overflow, overlap, footer
  invasion, box-title or right-edge clipping; captions match images
  (St Basil p1, Bolotnaïa rink p2, Morozko/Bilibine 1932 p7, with
  CC0/PD credits). Section heads match core with French suffixes.
- French explanation layer read sentence-by-sentence against the
  Russian core (full line diff): instructions, glosses (each glossed
  Russian word occurs in the text), captions, furniture
  («TEXTES EN RUSSE / EXPLICATIONS EN FRANÇAIS», footer
  «HEBDOMADAIRE RUSSE VOL.9 … Page N sur 8» on all 8 pages).
  No residual Russian explanation; no shorten-dropped qualifier
  found — scope/denominator/modality/total/deadline anchors kept:
  «jusqu'au 10 janvier inclus» (Q146), «à partir de 9 h» (Q55),
  «jour de repos déplacé» (P2 box, Q111), «plus de 400 événements»
  (Q23), «environ 1 300» (Q51), first-vs-sequence and tense kept
  (e.g. «les patineurs ont concouru», «se termine le 22 décembre»
  scheduled present for the core's dated note).
- French number format: space thousands throughout the French layer
  (1 200, 1 250, 5 000, 1 300), ordinals 1er / 20e → 9e; decimal
  commas only where both languages use them.
- 150 exercises: register numbering 1–150 continuous, measured
  A2 41 / B1 84 / B2 25; answer key complete 1–150; all keys
  re-derived from stems/text/chart, incl. matching groups
  25–28 (d b c a), 39–42 (b c a d), 57–60 (b d c a), 75–78 (b d a c),
  141–144 (b a d c); chart 357/458/610/811, 610−357=253
  (≈41 % of 610, text «больше 40 процентов»); model essay measured
  84 words (within 80–100).
- TO-FILL: 19 markers, verbatim identical strings in identical
  order/positions as core-ru (P1 ×2, P2 ×2, P3 ×4, P4 ×10, P5 ×1),
  kept in Russian.
- ABSTRACT.txt: French, single line, no ASCII double quote, 598 B;
  VOL.9, topics, A2–B2 and 150 exercises all true to the issue.
- KIT is this edition's own; counts above measured by me match KIT
  (150, 41/84/25, 80 titles, 39 boxes, 64,662 B text, SHA/sizes);
  no equivalence claim remains (FIX-log records the clean re-render
  and explicitly that no equivalence argument was used).

## Verdict

FINAL. One complete independent proofread round with zero findings:
byline defect fixed and verified on print, web and cards; Russian
core frozen; French layer faithful; 150/150 keys; TO-FILL 19
verbatim; all mechanical gates green.
