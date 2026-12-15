# SYNC-LOG — W52 nl-it fan-out

- Core: production/2026-w52/core-nl, FINAL (proofread-round3-independent,
  zero findings). Four SHA recomputed at start, all match dispatch:
  text 0d6a19436e56e4ec1042705b0ae423cb1ae6df8e2c8864d61865f72c108c0e40
  (49,537 B); print bcfa72d20dd3d09723cecc3f84f6c3c2f420d36112d1c714bba4b4f0bd31ccbe
  (2,245,521 B); web fcbff0771a7318386887cf22a387ffd8977b57659f56061439651f5b42c8a507
  (833,579 B); ABSTRACT 93bce39772fb265a945aa330058d9385d1b5e5ea5c17c452d844e8fbaca93176
  (506 B).
- Copied core sources to 2026-w52-nl-it; copied core-only documents
  (core .text.md, FIX-LOG, core proofread rounds) moved to scratch
  core-copies/, not deleted.
- Translation map: scratch map.json, 257 entries / 498 occurrences,
  two-phase count-verified apply (apply_map.py aborts without writing on
  any mismatch). Inventory follows the nl-en sibling; Italian written
  natively. Context-specific instr entries (Forma la frase / Traduci /
  Scrivi) precede the generic type-name entries so type names stay nouns
  and the content8 type comparison stays consistent.
- svglib.py: _D5_READER cjk -> latin; D2 trailing-space fix ported
  (patch_svglib.py). No CJK letters remain in visible text (0 Han in
  edition SVGs), so no CJK-Latin junctions remain to test; U+3000
  furniture separators render as separate runs.
- FIX-1 (run1 FLOW OVERFLOW P1-headline): shortened P1 bridge gloss and
  the four DE WEEK IN CIJFERS parentheticals. run2 zero warnings.
- FIX-2 (occlusion 5 flags, boxtitle 4 DEFECT): shortened top-strip
  centre, cijfers box title (In cifre), Sommario, Ricorda, Parola chiave,
  HET WOORD gloss, P7 letter-box Italian lines.
- FIX-3 (occlusion LINEX P7): letter-box Italian shortened again
  (Esempio redazionale, non una lettera vera. / Mandate lettere e testi
  per il VOL.10!). Occlusion then 0 flags.
- Dutch core layer byte-identical except sanctioned translation
  exercises: keys 137/138 in Italian, stems 139/140 in Italian with
  Dutch keys frozen, writing key label 150 in Italian (registry keydiff
  [137, 138, 150]; p8 printed-key diff [137, 138]).
- TO-FILL: 9 printed markers verbatim (T1, T2 x2, T3 x2, T4, T5, T6, T7)
  in text.md and SVG.
- No git operations; weekly-direct untouched; nothing published.
- Takeover 2 (2026-12-14): prior builder drained while waiting for the
  render lock after the footer-case + parenthetical-space fixes; cards
  and PDFs on disk were pre-fix renders. Re-ran run.py (TOTAL 150,
  zero warnings, SVG byte-deterministic), dump_reg, export (text.md
  hash unchanged), all gates (occlusion 0, boxtitle 0, p8 CLEAN
  150/150 keydiff [137,138], spill 0, freeze added CJK 9 = U+3000),
  re-rendered under render.lock.d (avail 1128 MB) + webpdf +
  flate_to_jpeg q80 print/web; pdftotext print==web 52,313 B;
  8 cards viewed. WEEKLY-KIT.md rewritten for this edition (was a
  core copy). Four SHA in KIT. No git; weekly-direct untouched.
- Fix round (2026-12-14, proofread-round2-independent finding 1):
  P1 DEZE WEEK agenda subline `Agenda van de week\u3000La settimana
  in agenda` ended x=1862.2 vs box right edge 1862.0 (pad -0.2).
  Italian shortened to `Date della settimana`: advance end 1839.1,
  ink right 1839.2, right padding 22.8. Same-class sweep (278
  box/band/shead lines, scratch-fix-nl-it/sweep_padding.py): all box
  lines pad >=21.6 after fix; sole other pad <18 is P6 core shead
  `VOOR WIE IS DIT BELANGRIJK?` pad 0.5 vs column rule end
  (core-identical string/size, frozen; FIX-LOG.md adjudication).
  Rebuilt run.py TOTAL 150 zero warnings, dump_reg, export; gates
  freeze added CJK 9 (U+3000), p8 CLEAN keydiff [137,138],
  occlusion 0, boxtitle 0 DEFECT, spill 0 SPILL; re-rendered cards/
  print/web under render.lock.d (avail 1014 MB) + flate_to_jpeg q80
  (q85 pre-authorized, not needed; render diff print 0.000083, web
  0.000140); pdftotext print==web 52,311 B; TO-FILL 9; 8 cards
  viewed, P1 agenda padding clear. New four SHA in WEEKLY-KIT.md /
  FIX-LOG.md. No git; weekly-direct untouched; not FINAL — fresh
  independent proofread round required.
