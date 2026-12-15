NOT FINAL — W52 es-de (VOL.9, 2026-12-21–27) independent proofread round 2

## Deliverables inventory
Present: build sources (content12/34/56/7/8.py, bslib4.py, svglib.py, run.py,
render.py, dump_reg.py), assets/ (4 files), svg/ 8, cards/ 8 PNG,
La-Lucerna-VOL9-es-de.pdf (print, 8 pp), La-Lucerna-VOL9-es-de-web.pdf (web, 8 pp),
2026-w52-es-de.text.md, ABSTRACT.txt, SYNC-LOG.md, WEEKLY-KIT.md.
Missing / defective deliverables: see findings 1–2. No builder self-proof report
exists in the edition directory (only SYNC-LOG.md + WEEKLY-KIT.md + this report).

## Findings (4)
1. MISSING self-proof report: no proofread/self-check report file in the edition
   dir. SYNC-LOG.md is a sync note, not a full self-proof record (SOP §8.5).
2. WEEKLY-KIT.md is byte-identical to core-es/WEEKLY-KIT.md (cmp identical): it
   describes a Chinese explanation layer and a Spanish ABSTRACT and lists the
   core four SHA, not this edition's German layer / ABSTRACT / four SHA. The
   edition has no valid KIT of its own.
3. P8 answer note 103 mistranslates the Spanish example's tense:
   "103. escribiremos — escribir → escribiremos (wir schreiben)". escribiremos is
   future (core note: 我们将写信; stem «nosotros escribiremos a los Reyes»);
   "wir schreiben" is present. Should be "wir werden schreiben". Neighbouring
   notes 101/102 correctly keep the future (wird gezogen / ich werde essen).
4. Modality strengthened (se plantea precedent): P8 notes 65 "56 % gebraucht
   (Milanuncios)" and 128 "56 % schenken gebraucht" drop "se plantea" (is
   considering giving second-hand, P5 text + Q65/Q128 stems) and state it as
   done ("schenken"). Should keep the considering modality, e.g.
   "56 % erwägen Gebrauchtes".

Minor: SYNC-LOG claims registry keydiff [137, 138, 150]; p8.py compare reports
keydiff=[137, 138] (150 note differs only in wording, key identical).

## Gates re-run (all pass)
- occlusion_audit: selftest OK, 0 flags.
- boxtitle_check: 47 titles, 322 body lines, 0 DEFECT.
- spill_sweep: 38 boxes, 0 SPILL (157 OBSERVE).
- p8.py compare (core vs edition, total 150): CLEAN, missing=[], extra=0,
  uncertain=[], keydiff=[137, 138] (reader-language translation keys only);
  150/150 noted both sides — note-set equal, keys consistent with core.
- freeze diff: explanation layer replaced wholesale (expected); edition CJK
  hanzi = 0 (only ideographic spaces remain); no Chinese explanation residue.
- pdftotext print vs web: both 52,858 B, cmp identical; both PDFs 8 pages.
- style_check: paper #fbfaf6, badges 138 (A2 42/B1 71/B2 25), mismatches none,
  P8 min font 10.12 pt, CJK visible chars 0.
- 8 cards visually inspected (P1, P8 full size; P2–P7 sheet): no overflow,
  overlap, footer intrusion; images + credits present; badge/footer correct
  (SPANISCHE WOCHENZEITUNG VOL.9 / Seite N von 8).
- TO-FILL: 10 markers, set identical to core (P1x1 P2x2 P3x1 P4x4 P6x2).
- 29-N: proclamation stated not completed at 14 Dec close; no party seats
  printed as official results (P6 + Q91 note "14.12.: Proklamation offen").
- German number formats in explanation layer correct (400.000, 2,87 Mrd.,
  8,6 %, 42,7 %, 328.000); Spanish core formats untouched.
- ABSTRACT.txt: German, single line, 356 B, no ASCII double quote, names
  La Lucerna / VOL.9 / dates / topics / 150 exercises A2–B2 / German explanations.
- Dates verified with date -d (Europe/Madrid): 21 Mon, 22 Tue, 23 Wed, 24 Thu,
  25 Fri, 26 Sat, 27 Sun, 28 Mon, 31 Thu; 2027-01-01 Fri, 01-05 Tue, 01-06 Wed,
  03-22 Mon — all match printed weekdays.

## SHA-256 (self-computed)
Edition es-de:
- text 9286e4526344ff1ee3876425e5fd3e997a0987fc04b6907115d8b60354c9b119 (51,932 B)
- print 4aaaab5bbbc28c14b37f8d7388eb3c875799b4df4f6abb99a977deb451b2ea7a (466,166 B)
- web 321b49368a2bca667f63603dd24af3c5bd6bc80df00eb1f305878bf27f2a52bb (283,042 B)
- ABSTRACT ad327718e58e232acece5a2a11a8f31aa07fe7b575aa3c909902493ffbddcfd6 (356 B)
Core es re-verified unchanged, all four match the brief:
- text 57d9c792bc17a8eaffed6ba498c9e71b91292115230386fb1b37d2d1b20ede5f (53,052 B)
- print b0b9ba23aa110bccb6ee51c4ec0d2f7c37c8cfc45970235587d2abbd894a9c57 (2,429,198 B)
- web be76b5d67fc5e7172164686d1b8d77dd6e0e96989926e2cd90f0a84ef2927e86 (711,879 B)
- ABSTRACT 4d55d5eb1ba4064da3cf2415c33486a6e30af5c0bc7538f3248f7e995a1ae988 (244 B)

Verdict: NOT FINAL — fix findings 1–4, re-render, then a fresh full round.
No insert/commit/push performed; weekly-direct untouched.
