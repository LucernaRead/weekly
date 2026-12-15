# Proofread round 2 (independent) — W52 fr-pt VOL.9

FINAL — whole round, zero problems.

Independent proofreader, sceptical pass, read-only. SOP
(/home/hatch/workspace/weekly-direct/SOP.md) and brief-proofreader.md read in
full first. Edition: target fr, reader pt (European Portuguese), week
2026-12-21–2026-12-27, 8 pages, A2–B2.

## Scope actually checked

- All visible text P1–P8 read line by line (2026-w52-fr-pt.text.md, 2,013 lines)
  and all 8 cards viewed at full size: no overflow, overlap, footer intrusion,
  clipped heading, tofu, or caption/image mismatch. Image credits as core
  (Colmar Tangopaso PD; Strasbourg rue des Orfèvres Valentin R. CC0;
  Serre Chevalier PD; Les Menuires Markfox2 PD, caption states archive photo).
- Explanation layer: all 309 expl.py keys compared pair-by-pair against core-fr
  expl.py. Portuguese is European (encomendas, saldos, ceia, tronco de Natal,
  râguebi, desporto, equipa, prémio, inquérito); no Brazilian forms, no residual
  French explanation (French retained only as frozen core text, target-language
  examples, and bilingual furniture heads). Glossed words all occur in the text.
  Known defect classes specifically hunted and not found: mistranslated target
  examples, contradiction with the P7 clinic corrections (notes 105–108 agree:
  élu→élue, commencent, pourraient, 25 décembre), deadline semantics (no
  inclusive/exclusive até error; the only até is "Até ao mercado de Natal" for
  jusqu'au), first-vs-order confusion (primeira dauphine/dama de honor, primeira
  votação/volta all in order), same-string mapping errors in answer notes and
  fact boxes (581/340/132/62 %/7 cadeaux, 31 candidates, 1 884 inscrits, poll
  order and dates all match the articles), modality strength (tem de ser for
  the price rule, podem mudar, ainda não realizado / já se sabe for
  prévu/décidé all preserve the French force).
- 150 exercises: numbering continuous 1–150, by page 10/15/18/18/17/18/12/42,
  levels A2 51 / B1 76 / B2 23. Registry dumped from a scratch copy (never run
  in the edition dir) and diffed against core: only 145 note fields and the
  #150 writing key differ; every other key byte-identical to the FINAL core.
  All 150 keys rechecked against stems/articles/chart (dates, sums 340+132+33,
  percentages, match times 14 h / 18 h 05 / 21 h 05, poll figures). Scratch
  rebuild produced SVGs byte-identical to the shipped svg/ (zero warnings).
- Frozen French: content12/34/56/7/8.py, bslib4.py, run.py cmp-identical to
  core; only expl.py, svglib.py _D5_READER cjk→latin, and render.py PDF name
  differ. stem_e1–e5 byte-identical.
- TO-FILL: 10 literal markers, verbatim as core (8 items; 2026-12-16 ×1,
  12-17 ×1, 12-20 ×3 incl. two line-split, 12-21 ×1, 12-27 ×3, 12-28 ×1) in
  text.md, SVG, and pdftotext print output.
- Dates/weekdays re-verified with TZ='Europe/Paris' date -d: 2026-12-12 Sat,
  12-19 Sat, 12-21 Mon, 12-24 Thu, 12-25 Fri, 12-26 Sat, 12-27 Sun,
  12-31 Thu, 2027-01-01 Fri, 01-02 Sat, 01-03 Sun, 01-04 Mon, 01-06 Wed,
  2027-04-18 Sun, 2027-05-02 Sun — all agree with print, Portuguese layer
  included.
- ABSTRACT.txt: Portuguese, single line, no ASCII double quotes, 318 B;
  topics, 150 exercícios, níveis A2 a B2, and week dates all match the issue.

## Mechanical gates re-run by this proofreader

- freeze.py diff core→edition: added CJK = 17 chars, all U+3000 furniture
  separators, no CJK glyphs; removed strings are the French explanation layer.
- p8.py compare: CLEAN, noted 121/150 both, missing=[] extra=0, keydiff=[150]
  (translated writing label only).
- occlusion_audit: selftest fired all 6 classes; edition 0 flags.
- boxtitle_check: 39 titles, 287 body lines, 0 DEFECT.
- pdftotext print vs web byte-identical (48,901 B); both PDFs 8 pages.

## Four SHA (recomputed, match dispatch and KIT)

- 2026-w52-fr-pt.text.md — 48,340 B — dea38dcd76283658c3918824e6897949b0c749aa49d81c3f4b257c09cced74f3
- La-Lucerna-VOL9-fr-pt.pdf — 835,204 B — c934161754ca2369f9e69631915ceb75714f1a611474c9aa659600d4c287258e
- La-Lucerna-VOL9-fr-pt.web.pdf — 412,855 B — ee6507aab6463a3727c9c81849bc9e6883f07a72ab3a81a56e990a9fa4f4562d
- ABSTRACT.txt — 318 B — 03f3c02686b9c8e1bc9fc6fb96f599dbfdbd4c88a0392381246d903248540179

Core four SHA also recomputed and unchanged (text 5a437053…8760 48,082 B;
print c12a1c46…ad7 830,538 B; web d9731dd1…099 393,579 B; ABSTRACT
f2734450…da3a 338 B).

## Verdict

FINAL. Zero problems in this whole round; no file changed by this proofreader
except this report.
