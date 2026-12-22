# Proofread round 1 — W53 fr-ja builder self-check (NOT FINAL)

Builder self-check only; independent proofreading still required before
FINAL (SOP §8.4). No self-certification.

## Scope checked

- Core FINAL verdict and four SHA recomputed before building; all match
  core KIT. No new core issue found; core not modified.
- Full visible text read page by page (text.md + 8 cards): French core
  unchanged (content sources cmp-identical to core; registry
  n/page/level/type 150/150, key diff only #150 writing label, note
  diffs 142 Japanese notes). Explanation layer all Japanese; French
  remaining on reader surface is core text, headwords, exercise stems,
  matching definitions and some box titles, as in W52 fr-ja.
- All 150 keys checked against stems via registry comparison with core
  (keys identical except #150 label) and P8 printed-note set equal to
  core (p8.py CLEAN, 121/150, keydiff=[150]).
- Gloss headwords present in body text (inherited core gloss set;
  Japanese glosses checked against the French terms they annotate).
- Dates/weekdays verified with `TZ='Europe/Paris' date -d` for every
  printed date pair (28 Dec Mon – 3 Jan Sun, 4/6/9/10/15/28 Jan,
  1/2 Feb, 18 Apr, 2 May 2027).
- TO-FILL 14 markers, same order/dates as core, none pre-written, no
  answer depends on them.
- 8 cards viewed in full; P8 answers and P1 gloss zoom crops checked
  (scratch qc/); seam scan 764 CJK<->Latin/digit joins, 0 flags.

## Fixes during build (re-rendered after)

- P3 box title LES MOTS DE LA GALETTE + Japanese suffix overflowed the
  page edge (occlusion EDGE + boxtitle DEFECT): suffix dropped, as some
  W52 fr-ja box titles are French-only.
- Vocab lines shortened to clear boxtitle DEFECTs: la pâte feuilletée
  gloss, un jeu vidéo gloss, un monde ouvert gloss.
- After fixes: run.py TOTAL 150 zero warnings; occlusion 0 flags;
  boxtitle 0 DEFECT/OBSERVE/marginal; spill 0 SPILL.

## Gates (final build)

freeze baseline 8/8, diff rc=0; p8 CLEAN 121/150; occlusion 0;
boxtitle 0/0/0; spill 0 SPILL; pdftotext print/web/raw byte-identical
50,764 B; render diff worst print 0.000023 / web 0.000240 (<=0.0005);
pdffonts JP CJK faces only, no SC/TC/KR. Detail in WEEKLY-KIT.md.

## Retained as-is

- French matching definitions (a–d) and some French-only box titles:
  core/W52 fr-ja design, not explanation-layer leftovers.
- Gloss second-line indent from fullwidth separators: core layout.

Status: self-pass complete, ready for independent proofread. NOT FINAL.
