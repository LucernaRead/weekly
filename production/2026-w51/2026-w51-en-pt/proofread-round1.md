# Proofread round 1 — 2026-w51-en-pt (builder self-pass, 2026-12-07)

Full round on the rendered product: the exported text.md read end to
end (1343 lines, all 150 exercises + answers), all 8 rendered cards
viewed (P1–P8 PNG, 1950×2700), all mechanical gates re-run on the
final artifacts. Method: Portuguese explanation layer checked against
the W50 same-pair precedent and the W51 en-es sibling inventory;
target-language content checked byte-identical to the FINAL core-en
(source diff: 254 removed / 260 added lines, every removed line
explanation-layer only; registry keydiff vs core [150] only).

## Checks performed

- **Text read-through (text.md, P1–P8 + Answers 1–150):** all Portuguese
  glosses, bridges, instructions, type names (Completar a frase /
  Escolha múltipla / Reescrever / Ligar as palavras / Leitura de
  gráfico / Completar a frase de ouro / Condicional / Passiva /
  Corrigir o erro / Texto com lacunas / Paráfrase / Diálogo / Redação),
  instr labels (Preencher / Reescrever / Corrigir / Ligar as palavras),
  Readers' Corner paras + disclosure, P8 "Opções:" and ANSWERS subtitle
  read in full. Portuguese is consistent European Portuguese
  (tu-forms: "Lê…", "Escreve…", "a tua página"; "3.ª pessoa";
  "sex./sáb./dom." abbreviations; "mil milhões" for billions).
  No English explanation string left untranslated; no Portuguese
  string in target content (articles, stems, keys, captions, model
  text, example letter, TO-FILL boxes).
- **Keys:** registry vs core 149/150 (only Q150's translated writing
  label differs, legitimate). Ex. 71 key 'accounts' unchanged.
  P8 compare vs core: EXTRA_ONLY, missing=[], extra=[38, 41]
  (Portuguese notes "êxito b" / "bordão c" print at 7–8 chars; the
  core's English notes are 13 chars and do not — same adjudicated
  acceptance as the W51 en-es sibling). Key-in-article check 150/150.
- **TO-FILL:** all 6 boxes present verbatim (T1–T6); P2 weather
  paragraph byte-identical to core; no temperature invented.
- **F-MAIL:** editor's example + disclosure carried over; no reader
  letter invented; promise rolled to VOL.9.
- **Cards viewed (8/8):** masthead/kicker/learners line, gloss boxes,
  exercise furniture, Readers' Corner, P8 battery + writing + MODEL +
  ANSWERS flow. No overflow, overlap, clip, or footer intrusion on
  any page. P8 keys flow ends 2493/2560, ~100 units clear of the
  footer rule; last line "140. The schools close…" sits well above
  the footer on the card.
- **Gates (final artifacts):** freeze baseline 8/8; freeze diff rc=0
  (added CJK only U+3000 ×9; added Latin 275, all Portuguese
  explanation layer); p8 extract 76/150; occlusion 0 flags (selftest
  OK); boxtitle 0 DEFECT (22 titles, 194 body lines); spill 0 SPILL
  (36 boxes, 154 candidates); print/web text layers byte-identical
  (46,593 B); font minima 11.25pt whole-doc and P8 zone.
- **D2 watch item:** rendered glyph gaps measured at 23 EN/PT
  junctions on the print PDF (PyMuPDF char bboxes): all gaps normal,
  3.65–11.66 SVG units (a normal space is ~5 units at 20.5pt). The 6
  first-pass NOT FOUNDs are all explained, none a defect: 2 are
  line-wrap points ("has/have +" / "be +" end the line, "particípio"
  starts the next — visible on the P7 card); 2 are the ≤12-char P8
  note rule (Q100's long note does not print, same as core); 2 are
  answers-flow wraps ("113." / "150. pergunta aberta:" end the line,
  continuation follows). No space missing on any card; no render-path
  fix needed.
- **Reader-facing sweep:** no internal labels, language codes, week
  numbers, "cover", or process language on any reader page; excerpt
  in English (shared across natives); title contains no masthead name;
  ABSTRACT.txt is Portuguese practice framing, one line, no quotes.
- **Three-way (b) note:** PyMuPDF parse finds 141/150 printed keys;
  Q92 is a parse artifact, not a content gap — the raw text shows
  "92." followed by a line break before "Buffett's successor is…" in
  BOTH this edition and the core print PDF, and the answers list
  prints "92. B". p8.py's SVG parse (the exact text CairoSVG renders)
  finds all 150 keys present with correct values.

## Findings

None. 0 issues found; nothing fixed (no fix was needed — the build
was clean from the first render).

**Verdict: FINAL — 0 issues.**
