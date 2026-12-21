FINAL

# Proofread round 2 (independent) — W53 nl-it, De Lucerna VOL.10

Date: 2026-12-21. Independent proofreader, fresh full round, zero
findings. Object: 2026-w53-nl-it (target nl × reader it), Dutch core
frozen from FINAL core-nl, Italian explanation layer. Read in full:
SOP.md, brief-proofreader.md, this edition's WEEKLY-KIT.md, core-nl
WEEKLY-KIT.md, builder proofread-round1.md and SYNC-LOG.md, and the
complete text export (1,999 lines, P1–P8, line by line). All 8 cards
viewed page by page, plus QC crops of the three overflow-fix sites
(P1 box titles / word-of-week gloss, P7 last golden sentence, P8
matching instruction) in scratch qc/ — all clean, no text on rules,
no clipping by the VOLGENDE WEEK band, "Abbina" inside its column.

## Four SHA (recomputed at start and at finish, identical, match dispatch/KIT)
- text 2026-w53-nl-it.text.md 53,079 B
  6a9abd65f25e2a5e6df10390e291144a77d40b4f1cfea6f77c2aede929bfb05b ✓
- print De-Lucerna-VOL10.pdf 875,236 B
  590316296caf0a53463cc725f1642852b3364e77a913e8e50510a198f36df6da ✓
- web De-Lucerna-VOL10-web.pdf 463,948 B
  03fb11658bbd07453313de772b60f97ce7a9b8b9554de119fb52db107bfbc29a ✓
- ABSTRACT.txt 624 B
  9b4a87e61fefd25f481916c4bfffd30e4b12abcbc2df852fe64ddfe6172118a9 ✓

## Mechanical gates (re-run by proofreader, shared tools, scratch-proof-nl-it-ind/)
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity OK.
- freeze.py diff: added CJK 9, every one U+3000 (P1 ×2, P2–P8 ×1);
  no added CJK letters; added Latin 446 strings = Italian layer.
  CJK letters in text export 0; content sources CJK 0; no Chinese
  residue in the explanation layer.
- p8.py compare: CLEAN, 150/150 noted both sides, missing=[],
  extra=0, keydiff=[137, 138] (sanctioned). Note-set equality holds.
- occlusion_audit.py: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check.py: 25 titles, 234 body lines, 0 DEFECT, 0 OBSERVE.
- spill_sweep.py: 26 boxes, 0 SPILL, 64 OBSERVE (adjudicated on the
  cards: neighbouring-column/box furniture, no true spill).
- style_check.py rc=0: 8 pages, min font P1–P7 11.62 pt, P8 10.12 pt,
  CJK visible 0, badges 144 (150 minus the two 4-item matching
  groups), badge mismatches none.
- pdf_edge_scan.py: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web: byte-identical, 53,821 B each (>0).
  Both PDFs 8 pages, 1462.5×2025 pt.
- pdffonts print and web: every font embedded + subset + ToUnicode
  (Newsreader, UnifrakturMaguntia, Noto Sans/Serif CJK SC subsets
  carrying U+3000/symbols only).

## Content verification (full, not sampled)
- Explanation layer entirely Italian (furniture, band subs, glosses,
  instructions, type labels, answer notes, golden translations);
  Dutch remains only as core text/stems/captions and gloss heads.
  Badge TESTI IN OLANDESE / SPIEGAZIONI IN ITALIANO visible on P1;
  footer and Pagina {n} di 8 correct on all pages. No internal-
  structure semantics on reader pages (no SOP/proofread/scratch/
  repo language; TO-FILL markers are the sanctioned core slots).
- 150 exercises continuous 1–150, levels A2 46 / B1 72 / B2 32,
  pages 10/18/18/18/18/18/12/38. Every key re-derived against its
  stem/article/chart: all correct. Answer keys vs core identical
  except the sanctioned [137, 138, 150]: 137/138 keys Italian and
  faithful; stems 139/140 Italian, keys Dutch and correct
  (Nieuwjaarsduik sentence; burgemeester/ontheffing sentence);
  150 key Italian, model essay in section H counted at 90 words.
- Arithmetic: 98−10=88, 30+15=45, last hour 9 songs (9→1), half lot
  15 of 30, chart bars proportional (30/15 mln, source labelled).
- Dates/weekdays TZ=Europe/Amsterdam date -d: 24 Dec Thu, 25 Dec
  Fri, 27 Dec Sun, 28 Dec Mon, 29 Dec Tue, 30 Dec Wed, 31 Dec Thu,
  1 Jan Fri, 2 Jan Sat, 3 Jan Sun, 4 Jan Mon, 8 Jan Fri, 10 Jan Sun
  — every printed weekday matches.
- TO-FILL: 8 printed markers, sequence and wording byte-equivalent
  to core (T1, T2, T3, T4, T2, T5, T6, T1), no results pre-written.
- Golden sentences 8/8 verbatim in the issue (each occurs in its
  article and again on P7); Italian translations faithful, page
  attributions correct.
- Glossed Dutch words all occur in the articles. Captions/credits
  match the 8 images (archiefbeeld where archival; CC0/PD credits
  as core). ABSTRACT.txt: Italian, single line, no ASCII double
  quotes, names the issue's real topics, A2–B2, 150 esercizi.
- W52 promises carried as in core KIT (slots where results postdate
  build; reader-letter example + disclosure on P7, promise to
  VOL.11; no letters invented).

## Findings
None. Zero problems in this full independent round.

No source files changed, no git, nothing published. Report only.
