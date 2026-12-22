# Proofread round 1 (builder self-check) — 2026-w53-pt-fr

Builder self-proofread, NOT FINAL. An independent round follows.

## Scope read
All 8 cards viewed one by one; French explanation layer read in full
(furniture, bridges, glosses, captions, prompts, P7 bridges, disclosure,
all 150 answer notes via dump_reg + P8 card); Portuguese core checked
against core-pt by freeze diff + AST keys/stems (unchanged).

## Findings and fixes (all fixed in-map, rebuilt, re-rendered)
1. Build 1: FLOW OVERFLOW P1-headline / P2-feature / P4-main and P8 image
   assert (f.y=960.9, img_h<130) — French bridge/gloss/prompts too long.
   Shortened P1 vocabulary bridge, P2 and P4 glosses, P2/P4 `Et vous ?`
   prompts, P8 open-question bridge.
2. Build 2: FLOW OVERFLOW [P8-keys] y=2589 > bottom 2560 — shortened 15
   French answer notes (Q13, 29, 50, 51, 81, 82, 87, 91, 92, 97, 104, 116,
   117, 123, 130); keys flow ends y=2458, zero warnings.
3. Qualifier check: P1 caption carries «la mairie attend environ
   2,5 millions» (core: prefeitura espera cerca de); Q117/ABSTRACT
   «estimé à plus d'un milliard de reais»; P2 gloss + Q13 «des recherches,
   pas des réservations». French thousands separator `1 743` throughout
   the explanation layer; core `R$ 1.743` untouched.

## Checks with no findings
- Keys 150/150 and stems identical to core (AST); matching/cloze stems and
  matching rights stay Portuguese; TO-FILL 14 markers verbatim.
- Gloss headwords all present in the Portuguese text; dates/weekdays
  verified with `date -d`; P8 note set 150/150, compare CLEAN.
- Occlusion 0 flags; boxtitle 0 DEFECT; spill 0 SPILL; pdftotext print/web
  byte-identical; `.text.md` free of internal semantics (font names,
  colour values, build fragments; «sans» hits are the French word).
- French read-through: accents, « » spacing, decimal commas, `1er`,
  weekday names (jeudi 31, vendredi 1er, samedi 2, lundi 4/11/18,
  mardi 29/5) all consistent with the Portuguese core facts.

## Verdict
Self-check CLEAN after the two fix rounds. Not self-certified FINAL.
