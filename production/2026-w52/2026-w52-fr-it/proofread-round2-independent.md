NOT FINAL — W52 fr-it (VOL.9) independent proofread, round 2 (1 finding)

Independent proofreader (fresh, sceptical round), 2026-12-14. Scope per
brief-proofreader.md + dispatch: SOP read in full; edition WEEKLY-KIT.md +
builder proofread-round1.md + SYNC-LOG.md read. All visible text read in full
(2026-w52-fr-it.text.md, 8 pages); all 309 expl.py values read side-by-side
against core-fr; all 150 answers rechecked against stems/articles/charts;
dates checked with TZ='Europe/Paris' date -d; all 8 cards viewed page by
page; mechanical gates re-run by me. run.py / dump_reg.py run only in scratch
copies (/tmp/fr-it-proof/), never in the edition dir. No files modified
except this report; no insert/commit/push; weekly-direct untouched except
reading SOP.md as dispatched.

## Finding (1)

1. P6, calendar box sub-line (expl.py chart_sub, printed under
   "LE CALENDRIER　Natale e la settimana"):
   - Printed: "Programma previsto, può cambiare — non confonderlo con dei risultati."
   - Problem: "con dei risultati" — the partitive article (dei) cannot follow
     the preposition "con" in standard Italian; the phrase is ungrammatical.
     Core French: "Programme prévu, susceptible de changer — ne pas
     confondre avec des résultats."
   - Should be: "Programma previsto, può cambiare — non confonderlo con i
     risultati." (or "… — non sono risultati.")
   - Evidence: visible on cards/p6-politique.png and in
     2026-w52-fr-it.text.md ("Programma previsto, può cambiare — non
     confonderlo con dei risultati."); the meaning (planned programme ≠
     known results) is otherwise preserved, so this is a grammar fix in
     expl.py only, then re-render and a fresh full round.

No other findings. In particular the telegraphic gloss shorthand (e.g.
"chalet nelle vie", "una proiezione precisa", "bilancio di Natale") reads as
the same compressed furniture style as the core and the W51 same-pair
precedent and was not counted as error; the unprinted registry note
n_neg3 ("ne...pas = no") does not appear on the rendered pages (Q37 carries
no printed note) and is not a reader-facing finding.

## Four SHA — recomputed by me, all match dispatch and KIT

Edition:
- 2026-w52-fr-it.text.md — 47,869 B — 011e8060a8dcf572f0f55d549afe914261daa708c9b218606ddeef96a5e4ca2b ✓
- La-Lucerna-VOL9-fr-it.pdf (print) — 830,401 B — e4bd1d241158f71453dec9f34a3d0f3d600356b4bdd97a104d1f0ab73f4c3578 ✓
- La-Lucerna-VOL9-fr-it.web.pdf — 408,088 B — dd63ee8a6486a9bf5d22fe1f7cfd3bc8232e3f88cf6ec743ca474d8bbb3c82c4 ✓
- ABSTRACT.txt — 311 B — 9bb85ae9093c5cdafbe495b03fd4a7062deb43f48f3baf351914ca0340cdfef4 ✓

Core-fr (FINAL round 3), also recomputed, all match dispatch:
text 5a437053…8760 48,082 B; print c12a1c46…ad7 830,538 B;
web d9731dd1…099 393,579 B; ABSTRACT f2734450…da3a 338 B. ✓

## French core layer — frozen

- content12.py, content34.py, content56.py, content7.py, content8.py,
  bslib4.py, run.py, dump_reg.py: byte-identical to core-fr (cmp clean).
  svglib.py differs only in _D5_READER "cjk"→"latin"; render.py only in the
  print PDF name. expl.py: 309 keys, key set identical to core;
  stem_e1–stem_e5 byte-identical (frozen French reformulation stems); the
  other 10 identical values are note_wrap, MICRO-DRILLS ×2,
  LA SEMAINE PROCHAINE VOL.10, and language-neutral grammar notation
  (nous/tu/vous → allons/vas/allez, jamais + ne ×2,
  Les vacances → commencent) — none is residual French explanation.
- Scratch rebuild of the edition: TOTAL 150 (A2 51 / B1 76 / B2 23; by page
  10/15/18/18/17/18/12/42), zero FLOW OVERFLOW / HEAD TOO WIDE warnings;
  regenerated 8 SVGs byte-identical to shipped svg/.
- freeze.py diff core→edition (re-run by me): added CJK = 14 chars, all
  U+3000 fullwidth furniture separators, no CJK glyphs; added strings are
  the Italian explanation layer/furniture only, removed strings the French
  explanation layer only. No French article sentence, stem or fact changed.
- Registry core vs edition (dump_reg.py in scratch copies): 150 each;
  differing fields only note (144) and key at #150 only (translated writing
  label). All other answer keys, levels, pages, types identical to core.

## Italian explanation layer

All 309 values read against the French core; full visible text read page by
page; 8 cards viewed (no overflow, overlap, footer intrusion, tofu; images
Colmar / Serre Chevalier / Strasbourg rue des Orfèvres / Les Menuires with
credits as core; badge TESTI IN FRANCESE　SPIEGAZIONI IN ITALIANO — L'EDIZIONE
PER I LETTORI ITALIANI on P1, Pagina N di 8 on all 8 pages). Furniture,
gloss boxes, bridges, instructions (Completate/Riscrivete/Collegate/
Correggete), date lines, grammar points, courrier comment/disclosure, P8
section labels and printed answer notes are Italian throughout; French kept
only as target-language text, gloss headwords and paired section titles.
Glossed words occur in the printed text. Deadline/planned-vs-known semantics
are accurate (prévu: in programma, non ancora fatto / décidé: il risultato è
noto; il prezzo barrato deve essere il più basso degli ultimi trenta
giorni; il est prévu que + indicativo stated correctly, gp7/n_d5/n_gp7),
subject only to Finding 1 above.

## Answers, dates, TO-FILL

- All 150 answers rechecked individually against stems, articles and the P6
  calendar (incl. 581/340/400/62 %, 7 vs 9 cadeaux, 18 h Strasbourg,
  21 h 50 solstice, 6 janvier soldes, 31 candidates, 1 884 inscrits,
  comparatives, conditionnel, reformulations 135–139, dialogue 145–149,
  writing 150): all correct; numbering continuous 1–150, levels/pages as
  registry.
- p8.py compare (re-run by me): CLEAN, noted 121/150 both, missing=[],
  extra_count=0, uncertain=[], keydiff=[150].
- Dates/weekdays with TZ='Europe/Paris' date -d: 21–27 Dec 2026 = Mon–Sun;
  27 Nov Fri, 12–13 Dec Sat–Sun, 19 Dec Sat, 31 Dec Thu, 1 Jan 2027 Fri,
  2–3 Jan Sat–Sun, 4 Jan Mon, 6 Jan Wed, 18 Apr 2027 Sun, 2 May 2027 Sun —
  all match the French text and the Italian date lines.
- TO-FILL: 10 markers, byte-identical list (including line-break variants)
  in core and edition text.md; 10 in svg/, 10 in pdftotext; same slots/dates
  as core (P2 2026-12-20; P3 2026-12-28; P4 2026-12-20/16/20/21/27;
  P6 2026-12-17 and chart-note 2026-12-27; P8 Q111 2026-12-27).

## Mechanical gates (re-run by me)

- occlusion_audit.py on edition svg/: selftest OK, 0 flags.
- boxtitle_check.py: 38 titles, 279 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal.
- pdftotext print vs web: byte-identical (48,407 B each); both PDFs 8 pages.
- ABSTRACT.txt: single line (one trailing newline), Italian, no ASCII double
  quotes; contains title topics, 150 esercizi, A2–B2, 21–27 dicembre 2026.
- Web PDF q85 (render diff 0.000141) is pre-authorized per dispatch and
  recorded in KIT; not a finding.

## Verdict

NOT FINAL — 1 finding (P6 chart_sub grammar, above). Fix in expl.py only,
re-render, then a fresh full independent round.
