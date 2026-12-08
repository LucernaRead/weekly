# FIX-LOG — 2026-W51 ko-de fan-out (builder fixes during the build)

All fixes below were found by the builder's own gates / visual checks and
verified by re-running the same gate. Nothing here changes the core layer;
every fix touches only the German explanation layer (or the build tooling).

## F1 — P8-keys overflow (build 1 → build 3)

- Found: build 1 run.py — `!! FLOW OVERFLOW [P8-keys] col 3 y=2531 need 16
  bottom 2540`; keys ended y=2569, 29px past the bottom.
- Cause: 14 German key notes wrapped to 2 lines (the Chinese notes were
  1 line; the German translations are longer).
- Fix: shortened the 14 notes to one line each (measured at 13.3pt in the
  keys column):
  - Q32 → `Jeon Do-yeon: Blue Dragon für »Mögliche Liebe«`
  - Q57–60 past-tense notes unified to the `→` form (`이기다 → 이겼어요`,
    `넣다 → 넣었어요`, `확정하다 → 확정했어요`, `시작하다 → 시작했어요`)
  - Q68 → `Hanyang-Betrug, erwischt am 29. November`
  - Q76 → `»Love Is Blind« am 6. Dezember auf Platz 1`
  - Q79–82, Q133–135 word-order notes: dropped the `Wortstellung: ` prefix
    (`Subjekt + Objekt + Verb`, etc.)
  - Q105 → `Karten prüfen, bevor die Vorschau endet`
  - Q140 note → `Siehe Nr. 130`
- Verified: build 3 run.py — P8-keys ended col 3 y=2351 (bottom 2540),
  identical to the core; simulator predicted 2351.0 exactly. True
  last-line baseline from the print PDF: 2514.9 SVG units, identical to
  the core.

## F2 — P7 teaser crossed the footer (build 1 → build 3)

- Found: build 1 run.py — P7 col3 ends 1860.84 (core 1718.32); teaser
  ends 2602.84, past the footer rule (~2580).
- Cause: German letter-box lines wrapped long — lcn2 was 5 lines
  (Chinese 2), lcn 2 lines, frame wcn 2 lines, clinic line 3 2 lines.
- Fix: shortened the four lines (wrap-measured at 19.5/20pt sans in
  378.5px):
  - Clinic line 3 → `»열리다« statt »열다«.` (1 line)
  - Frame wcn → `Muster »müssen«; Frage: »~아야 해요?«` (1 line)
  - Letter lcn → `Beispiel der Redaktion, kein echter Brief.` (1 line)
  - Letter lcn2 → `Hinweis: Keine echten Briefe, keine besten Texte.
    Beispiel bleibt; Bitte gilt für VOL.9.` (3 lines)
- Verified: build 3 run.py — P7 col3 ends 1718.32 (identical to core),
  teaser ends 2460.32; photo ends 1631.8, 35px clearance above it, same
  as core. Visually confirmed on the P7 card.

## F3 — Six German box titles overflowed their boxes (build 3 → build 4)

- Found: build-3 gates — boxtitle_check.py 6 DEFECT (109 titles);
  occlusion_audit.py 3 TEXTX flags (same root cause).
  - P1 `Diese Woche in Zahlen` over +57.9px (overlapped `오스카`)
  - P1 `Inhalt dieser Ausgabe` over +20.2px
  - P2 `So schützt du dich vor Grippe` over +87.2px
  - P3 `Kulturkalender Dezember` over +57.8px (overlapped `영화`)
  - P5 `Jugend in Zahlen: Dezember` over +82.8px (overlapped the
    invitation line `auf Koreanisch und schick sie uns.`)
  - P6 `Wirtschaft in Zahlen` over +38.9px
- Cause: the German titles are much longer than the Chinese titles they
  replaced; the boxes are single-column (available inner width ≈404.5px)
  and the titles are set at 23pt bold sans.
- Fix: shortened the German titles (widths measured with svglib.text_w,
  same code path as the renderer; all land with ≥24px slack):
  - `Diese Woche in Zahlen` → `Wochenzahlen`
  - `Inhalt dieser Ausgabe` → `In dieser Ausgabe`
  - `So schützt du dich vor Grippe` → `Schutz vor Grippe`
  - `Kulturkalender Dezember` → `Kultur-Dezember`
  - `Jugend in Zahlen: Dezember` → `Jugend in Zahlen`
  - `Wirtschaft in Zahlen` → `Wirtschaft`
  Applied via scratch/delta_titles.py (count-verified, 1 occurrence
  each); gen_map.py / map.json updated to the same short titles so a
  fresh core copy + apply_map.py reproduces the fixed sources.
- Verified: build 4 — boxtitle_check.py 0 DEFECT / 0 OBSERVE (109
  titles, 1048 body lines); occlusion_audit.py 0 flags (selftest OK);
  spill_sweep.py 0 SPILL. All six titles visually confirmed on the
  cards. P8 SVG byte-identical between build 3 and build 4
  (sha256 f12ff7ee… — titles do not touch P8).

## F4 — Map-regeneration no-op (build 2; build tooling, not the edition)

- Found: build 2 flow numbers were byte-identical to build 1
  (P8-keys still 2569, P7 col3 still 1860.84) although the map had been
  regenerated with the F1/F2 shortenings.
- Cause: gen_map.py simulated replacement counts against the edition
  dir (already translated) instead of the core, so the regenerated
  map.json embedded expected count 0 for all 256 pairs and apply_map.py
  verified 0==0 and replaced nothing.
- Fix: gen_map.py now simulates against core-ko; map.json regenerated
  (256 pairs, zero-count []); edition dir recreated from a fresh core
  copy (build-1 sources preserved at
  scratch/backup-build1-ko-de-dec08); map re-applied (256 entries,
  all counts verified against the fresh core sources).
- Verified: build 3 showed the F1/F2 fixes landing (P7 col3 1718.32,
  P8-keys 2351). Recorded as a process lesson in the KIT: a rebuild
  whose flow numbers are unchanged from the previous build is a red
  flag, not a pass.

## F5 — export_text_fanout.py stub lacked Flow.y / Flow.ci (build 3)

- Found: export run failed with `AttributeError: 'Flow' object has no
  attribute 'y'` at content8.py:114 (`pix, piy = COLX[3], f.y + 16`).
- Cause: the export stub's Flow class had no `y` (or `ci`, printed at
  content8.py:119) attribute; the en-de stub never hit this because its
  content8.py does not read `f.y`.
- Fix: stub Flow.__init__ sets `self.y = top` and `self.ci = 0`
  (coordinates unused by the text export).
- Verified: export re-ran clean — text.md 55,055 bytes, 150 exercises,
  registry keydiff vs core [137, 138, 139, 150] as designed.
