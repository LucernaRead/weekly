# Self-proofread round 1 — 2026-w51-pt-nl

**Reader:** builder (self-proofread, NOT independent proofread).
**Scope:** full read of `2026-w51-pt-nl.text.md` (1,333 lines, 150 exercises)
+ visual check of all 8 cards + print-PDF text scan (byte-identical print
vs web).
**Verdict:** CLEAN after the 1 fix below. This report does NOT certify FINAL;
independent proofread is the coordinator's call.

## Method
- Read the whole .text.md in order (P1–P8 + answers 1–150), checking every
  Dutch gloss, box title, instruction, E VOCÊ? line, P7 clinic/frame/
  letters/disclosure, golden sentences, P8 keys/notes against the Portuguese
  source and the core's Portuguese notes.
- Ran all mechanical gates on the final build (logs in
  `scratch-fanout-pt-nl-dec08/`): `run.py`, `gates_core.py` (13/17 pass;
  the 4 failures are the gate's hard-coded Portuguese furniture strings —
  re-checked in Dutch by `gates_nl.py`, 4/4 PASS, top-strip gap 721.7px),
  `p8.py extract` (150/150) + `compare` (CLEAN, keydiff=[]),
  `freeze.py diff` (added CJK only U+3000 separators; added Latin is the
  Dutch translation, as expected for a fan-out),
  `occlusion_audit.py` (selftest OK, 0 flags), `three_way_check.py`
  (registry vs core 150/150; registry vs printed keys 149/150 with only the
  documented Q150 ✓ exception; key-in-article 64 checked, 0 missing),
  print vs web `pdftotext` identical (48,769 bytes, simple and `-layout`).
- Viewed all 8 cards: overflow, overlap, truncation, orphan, wrong image,
  footer intrusion.

## Issues found and fixed
1. **P8 bridge wrapped to 3 lines, no room for the P8 image.**
   Dutch bridge `...de modeltekst heeft 100 woorden, zie hieronder.`
   wrapped to 3 lines vs the Portuguese 2, pushing the P8 exercises flow to
   y=978.87 so the Copacabana image assert failed. Shortened via the map to
   `Open vraag (zonder één juist antwoord); de modeltekst hieronder heeft
   100 woorden.` (2 lines, same meaning). Rebuilt: P8 exercises end
   y=949.15 (exactly core), image ends ~1243.3, keys end y=2403. Full
   detail in `FIX-LOG.md`.

## Checked and passed (no change)
- **Numbers/dates:** all 150 answers spot-checked against the articles
  (82 / 75 / 50,4% / 49,6% / 8.193 / 65.706 / 5.850 / R$ 691 / 34% /
  € 60,22 / € 22,42 / 363 mil / 21 nov / 24 jan 2027 / 19 nov / 3 dez).
  Fuvest figure is the corrected **8.147** (core build-2 fix carried over);
  0 × `8.747` in sources, text.md, SVGs, both PDFs.
- **Dutch glosses:** all 25 gloss items correct Dutch (estreia = de eerste
  vertoning van een film; parcela = een deel van de betaling; desconto =
  het bedrag dat van het loon wordt afgetrokken; vestibular = het
  toelatingsexamen voor de universiteit; redação = het opstel; convocado =
  de kandidaat die naar de volgende fase mag; vaga = de studieplek;
  chamada = de lijst met geslaagden; internação = een ziekenhuisopname;
  linhagem = een virusvariant; adesão = hoeveel mensen zich laten
  vaccineren; reforço = een nieuwe dosis van het vaccin; óbito = het
  geregistreerde sterfgeval; penta = vijf keer kampioen; artilheiro =
  topscorer; cair = degraderen naar de Série B; goleada = een ruime
  overwinning).
- **Instructions:** all Dutch (Zinnen aanvullen / Meerkeuze / Vul in /
  Zinnen vormen / Herschrijven / Combineer de woorden / Waar of niet waar /
  Beoordeel / Lees de tekst … / Gebruik de woorden …); no Portuguese
  instruction leaked through.
- **P7 clinic:** A2/B1/B2 Dutch explanations correct; verb-form notes
  (venceu/marcaram/descontou; chegar/ganhar/for/tiver) quote the right
  Portuguese forms; the «em»/«na» date rule and Papai Noel × Pai Natal
  contrast are right.
- **P7 letters/disclosure:** Portuguese example kept verbatim, Dutch label
  `Voorbeeld van de redactie — geen echte brief.` + Dutch disclosure with
  the VOL.9 carry-over — matches the core's disclosure; no invented reader
  letter.
- **Golden sentences (P7):** 8/8 correct, with right page refs.
- **Q150:** prints `150. ✓ Modeltekst hieronder (100 woorden)` — the ✓
  branch works (map carries the pt-de lesson); `p8.py compare` keydiff=[].
- **Cards P1–P8:** no overflow, overlap, truncation or orphan; photos
  correct (Washoe Theater, Roberto Carlos show, library, Copacabana);
  Dutch captions + credits on all 5 photo pages; footers `Pagina N van 8`
  on all pages; P8 keys end well above the footer; P8 min font 10.125pt
  (same as core).
- **Abstract:** `ABSTRACT.txt` in Dutch, one line, real topics + 150
  exercises (A2–B2) + answers on page 8.

## TO-FILL (inherited from core, unchanged)
- **#1 — Prêmio Multishow 2026 winners (Dec 9).** Core prints the
  placeholder `[TO-FILL: vencedores do Prêmio Multishow 2026, 9 de
  dezembro]` on P3; result not yet known at build time. Coordinator
  decision needed on fill timing.

## Files
- This report: `proofread-round1-self.md` (edition dir).
- Fix logged in `FIX-LOG.md`.
- Gate logs: `scratch-fanout-pt-nl-dec08/` (`run.log`, `render.log`,
  `gates.log`, `gates_nl.py`, `p8-extract.log`, `p8-compare.log`,
  `freeze-diff.log`, `occlusion.log`, `three-way.log`, `export-text.log`,
  `print.txt`, `web.txt`).
