# Proofread round 1 (builder self-pass) — 2026-w52-en-fr, VOL.9

NOT a FINAL certification. Independent proofreading still required.

## Scope checked
- Core identity: core-en FINAL round3; four core SHA-256 recomputed and
  matched dispatch before starting; freeze.py baseline reproduced core
  SVGs 8/8 byte-identical, core files unchanged after.
- Full visible text P1–P8 (text export + SVG diff): every removed string
  vs core audited — furniture, gloss/bridge fragments, instruction labels,
  Readers' Corner paras, P8 note fragments only. No article, headline,
  stem, caption or key text removed or altered. Added strings are the
  French explanation layer (286 Latin strings; added CJK only U+3000 x8).
- French layer read in full: furniture/badge/footer, bridges, glosses
  (glossed words verified present in the English text: fixture, leftovers,
  solstice, daylight, bank holiday, contender, stream, pantomime, roster,
  warm-up, fancy dress, blackout, wicket, permanent), exercise type/instr
  labels, all 150 registry notes, AND YOU?, Readers' Corner + disclosure,
  ANSWERS header (75 count matches printed noted set), ABSTRACT.
- Answers: registry keys/levels vs core 149/150 identical, Q150 label
  translated only; p8.py compare CLEAN, noted set 75/150 equal to core,
  keydiff=[150]. MCQ spread A12 B14 C10 D9 unchanged. Model 90 words.
  Golden sentences each occur exactly twice in text export.
- TO-FILL: 7 markers present, unchanged (T1 x2, T2 x2, T3/T4, T5, T6);
  no answer depends on them.
- Dates/weekdays verified with date -d (Europe/London): Dec 21 Mon,
  25 Fri, 26 Sat, 27 Sun, 28 Mon, Jan 3 Sun. VOL.9 count 10 = core.
- Geometry: occlusion_audit 0 flags (selftest fired), boxtitle 0 DEFECT,
  spill 0 SPILL; run.py zero overflow/too-wide warnings; all 8 cards
  visually inspected — no overflow, overlap, footer intrusion, or image/
  credit change. P8 answers max baseline SVG y=2558.8, footer rule 2596.
- PDFs: 8 pages both; pdftotext print/web byte-identical 45,990 B; web
  text layer present; q80 render diff web mean 0.000165 / max 0.000294,
  print mean 0.000089 / max 0.000203 (gate 0.0005).

## Findings (all fixed before final render)
- F1: first build P8-keys flow ended y=2571 > 2560 (French notes longer).
  Printed notes shortened without meaning change (fix1_shorten_notes.py);
  final flow 2532/2560, noted set and keys unchanged.
- F2: "une pièce de famille drôle" -> "une pièce familiale drôle";
  "Wham! était numéro un" -> "Wham! étaient numéro un".
- F3: first render driver killed by runtime restart while queueing for
  the render lock (never claimed it); re-ran cleanly, own lock only.

## Retained as-is (with reason)
- Band/box/section heads, captions, bylines, P7 language paras, golden
  attributions, example letter, dark-band right text stay English —
  target content per W51 en-fr precedent.
- Arrow grammar notes ("play → plays") and match notes ("fixture c") stay
  as in core/W51; they are notation, not prose.
- "Options :" / "Niveaux :" French spacing before colon, as W51.

## Verdict
Self-pass clean after F1–F2 fixes; all mechanical gates green. Ready for
independent proofreading. NOT FINAL.
