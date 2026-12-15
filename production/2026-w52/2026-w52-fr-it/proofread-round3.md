FINAL — W52 fr-it (VOL.9) independent proofread, round 3 (zero findings)

Fresh independent proofreader (sceptical, full round), 2026-12-14. SOP
(/home/hatch/workspace/weekly-direct/SOP.md) and brief-proofreader.md read
in full; edition WEEKLY-KIT.md, proofread-round1.md (builder self-check),
proofread-round2-independent.md, FIX-LOG.md, SYNC-LOG.md read. All visible
text read in full (2026-w52-fr-it.text.md, 8 pages); all 309 expl.py values
read side-by-side against core-fr; all 150 answers rechecked against stems,
articles and the P6 calendar; all 8 cards viewed page by page; mechanical
gates re-run by me. run.py/dump_reg.py run only in a scratch copy
(/tmp/fr-it-r3), never in the edition dir. No files modified except this
report; no insert/commit/push; weekly-direct untouched except reading SOP.

## Prior defect — independently confirmed fixed, no same-class residue

P6 chart_sub now prints "Programma previsto, può cambiare — non
confonderlo con i risultati." on cards/p6-politique.png, in text.md and in
pdftotext of both PDFs; "con dei" occurs nowhere. Same-class sweep of all
expl.py string literals: preposition + partitive/articulated article
(con/per/tra/fra/a/in/su/da/di + dei/delle/degli/dello/della/del) = 0 hits;
unfused di/a/da/in/su + il/lo/la/i/gli/le = 0 hits. Remaining con/per +
article are grammatical ("con il comparativo" ×2, "con i risultati",
"PER I LETTORI ITALIANI", "per la vincitrice").

## Four SHA — recomputed by me, all match dispatch and KIT

Edition:
- 2026-w52-fr-it.text.md — 47,867 B — d05261997a1e6228864100f1c21ab3ab6830317528a4b7abd49ed590578edc91
- La-Lucerna-VOL9-fr-it.pdf (print) — 830,401 B — fd2a515a3b8bcaf2d7a7c73e17f1b255d7bc2d86dd381c230495e226df184c01
- La-Lucerna-VOL9-fr-it.web.pdf — 408,094 B — 7592b715ce4a55688968bbbf999d01ab2c4720be8d0c2f6b6e9429f888dc052d (q85, recorded in KIT)
- ABSTRACT.txt — 311 B — 9bb85ae9093c5cdafbe495b03fd4a7062deb43f48f3baf351914ca0340cdfef4

Core-fr, also recomputed, unchanged vs dispatch:
text 5a43705333a8aa4332a1b8a04b9629e6cc3ec08cf7e58ca8a044a896d7cb8760
48,082 B; print
c12a1c4652985b057e76843af38f3aa6ec2a8919edcfe0244a137ac844ec4ad7
830,538 B; web
d9731dd18103f7d9c96506e151340375e9d3aa520343e44bbadb411425b30099
393,579 B; ABSTRACT
f2734450f7a031c0bb89d7d78ec2454c370c47b363d1e642c87f8606d18bda3a 338 B.

## French core layer — frozen

content12/34/56/7/8.py, bslib4.py, run.py, dump_reg.py byte-identical to
core-fr (cmp clean); svglib.py differs only in _D5_READER "cjk"→"latin";
render.py only in the print PDF name. expl.py: 309 keys, key set identical
to core; stem_e1–stem_e5 byte-identical (frozen French reformulation
stems); other identical values are note_wrap, MICRO-DRILLS ×2,
LA SEMAINE PROCHAINE VOL.10 and language-neutral grammar notation — no
residual French explanation. Identical French source strings map to
identical Italian strings throughout (same-string mapping sweep: no
divergent mapping). Scratch rebuild: TOTAL 150 (A2 51 / B1 76 / B2 23; by
page 10/15/18/18/17/18/12/42), zero FLOW OVERFLOW / HEAD TOO WIDE warnings;
regenerated 8 SVGs byte-identical to shipped svg/.

## Italian explanation layer

All 309 values verified against the French core, with attention to the
dispatched defect classes: example glosses (pont/réveillon/bûche/essai/
dauphine/séance etc. all accurate, glossed words occur in the printed
text); deadline/planned-vs-known semantics (prévu = in programma, non
ancora fatto; décidé = il risultato è noto; il prezzo barrato deve essere
il più basso degli ultimi trenta giorni; il est prévu que + indicativo
stated correctly in gp7/n_d5/n_gp7 — no modal weakening, no entro-type
deadline shift); first-vs-order (prima dauphine / primo turno / prima
pagina all correct); Italian preposition+article fusion (sweep above,
clean); Italian number/time format in the reader layer (21.50, 21.05,
18.05, alle 18, ore 18, 80–100 parole — consistent; French-layer figures
such as 1 884 / 62 % remain in the frozen French text and its answer
notes, as in core); furniture/badge/footer (TESTI IN FRANCESE
SPIEGAZIONI IN ITALIANO — L'EDIZIONE PER I LETTORI ITALIANI on P1;
Pagina N di 8 and the Italian footer on all 8 pages). Instructions,
bridges, grammar points, courrier comment/disclosure, P8 labels and
printed answer notes are Italian throughout; French is kept only as
target text, gloss headwords and paired section titles. The telegraphic
gloss shorthand matches the core's compressed furniture style and the W51
same-pair precedent and is not error.

## Answers, dates, TO-FILL

All 150 answers rechecked individually (incl. 581/340/400/62 %, 7 vs 9
cadeaux, 18 h Strasbourg, 21 h 50 solstice, 6 janvier soldes, 31
candidates, 1 884 inscrits, comparatives, conditionnel, reformulations
135–139, dialogue 145–149, writing 150): all correct; numbering
continuous 1–150, levels/pages as registry. p8.py compare (re-run):
CLEAN, noted 121/150 both, missing=[], extra_count=0, uncertain=[],
keydiff=[150] (translated writing label only).

Dates/weekdays with TZ='Europe/Paris' date -d: 21–27 Dec 2026 = Mon–Sun;
27 Nov Fri, 12–13 Dec Sat–Sun, 19 Dec Sat, 31 Dec Thu, 1 Jan 2027 Fri,
2–3 Jan Sat–Sun, 4 Jan Mon, 6 Jan Wed, 18 Apr 2027 Sun, 2 May 2027 Sun —
all match the French text and the Italian date lines.

TO-FILL: 10 markers, identical ordered list in core and edition text.md
(2026-12-20, 2026-12-28, 2026-12-20, 2026-12-16, 2026-12-20, 2026-12-21,
2026-12-27, 2026-12-17, 2026-12-27, 2026-12-27); 10 in pdftotext; same
slots/dates as core and KIT.

## Mechanical gates (re-run by me)

- occlusion_audit.py on edition svg/: selftest OK (6 classes fired),
  0 flags.
- boxtitle_check.py: 38 titles, 279 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal.
- freeze.py diff core→edition: added CJK = 14 chars, all U+3000
  fullwidth furniture separators, no CJK glyphs; added strings are the
  Italian explanation layer/furniture only, removed strings the French
  explanation layer only.
- pdftotext print vs web byte-identical (48,405 B each); both PDFs
  8 pages.
- ABSTRACT.txt: single line (one trailing newline), Italian, no ASCII
  double quotes; contains the week's topics, 150 esercizi, A2–B2,
  21–27 dicembre 2026.
- 8 cards viewed: no overflow, overlap, footer intrusion or tofu; images
  Colmar / Serre Chevalier / Strasbourg rue des Orfèvres / Les Menuires
  with credits as core; P6 calendar sub-line reads "con i risultati".
- Web PDF q85 is recorded in KIT with its render-diff justification;
  not a finding.

## Verdict

FINAL — one complete independent round, zero findings.
