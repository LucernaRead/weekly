# Self-proofread, round 1 — 2026-W51 ko-de (builder, NOT FINAL)

Builder self-pass on the rendered product (cards, print PDF, text.md),
2026-12-08. Independent proofreading still to come — this is not a FINAL
certification. Method: (1) all gates (boxtitle / occlusion / spill /
freeze / p8 / three-way / font minima) green; (2) all 8 cards opened and
read in full; (3) every German-bearing line of the text.md read in full
(548 lines, extracted to scratch/german-lines.txt: glosses, captions,
invitations, clinic/frame/letter lines, quote translations, all 150
answer notes).

## Conclusion: CLEAN — no defects found, none remain open

Three defects were found during the build (P8-keys overflow, P7 teaser
crossing the footer, six overflowing box titles); all three were fixed
and re-verified — see FIX-LOG.md (F1–F3).

## What was checked

- German grammar/spelling across all 548 lines: consistent decimal
  commas (48,2; 110,4), thousands separators (1.000; 1.356), date forms
  (18. Dezember; 24.–25. Dezember), name spellings (Jeon Do-yeon, Lee
  Dong-gyeong, Kim Tae-gun, Jungkook, DAY6). Spot-checked long compounds:
  Wiederinbetriebnahme, Shortlist-Kandidat, Anmeldeschluss, Haftbefehl,
  Verbleib, Vertragsabschluss, Krönungsspiel, Wendepunkt,
  Schadensausmaß, Berufungsverfahren, Strafmilderung, Steuervorschau.
  No errors found.
- Q137–139 German keys ("Der 6. Dezember ist ein Sonntag.",
  "Die Grippe-Verdachtsrate beträgt 48,2.", "Zwei Filme starten am
  selben Tag.") and Q140 key (Korean, by design) + note ("Siehe
  Nr. 130") — correct; note refers to Q130 (Saturday Dongji event),
  which matches the Q140 sentence.
- Q57–60 past-tense notes in the unified `→` form; Q79–82 / Q133–135
  word-order notes without the `Wortstellung: ` prefix — consistent
  with the P8-keys shortening (F1).
- P7: clinic lines (one line each, e.g. "»중« braucht ein Leerzeichen.",
  "»열리다« statt »열다«."), frame ("Muster »müssen«; Frage:
  »~아야 해요?«"), letter disclosure ("Beispiel der Redaktion, kein
  echter Brief." / "Hinweis: Keine echten Briefe, keine besten Texte.
  Beispiel bleibt; Bitte gilt für VOL.9.") — all correct German,
  all one line as measured.
- P7 quotes: 8 translations checked against the Korean originals
  ("7 von 15 sind wieder geöffnet. (S. 1)", "Die Grippe breitet sich
  schnell aus. (S. 2)", "Die Vorschau endet am 18. Dezember. (S. 2)",
  "Die Eisbahn am Seoul Plaza öffnet Freitag, 18. Dezember. (S. 3)",
  "Zwei Filme starten am selben Tag. (S. 3)", "FC Seoul ist Meister
  nach zehn Jahren. (S. 4)", "Neue Songs erscheinen am 14. Dezember.
  (S. 5)", "Die Batterie ist das Herz des E-Autos. (S. 6)") — all
  correct. 18 December 2026 is a Friday (checked).
- Captions translated to German incl. credits ("Foto:", "Archivfoto");
  P1 battery photo, P3 Christmas tree, P4 football, P5 invitations,
  P7 hockey, P8 ski photo — all correct on the cards.
- Masthead: kicker "KOREANISCHE WOCHENZEITUNG · VOL.8 · LG-ANGRIFF ·
  GRIPPE · SIGNAL" fits at spacing 2.0; badge "KOREANISCHER TEXT —
  DEUTSCHE ERKLÄRUNGEN — DIE AUSGABE FÜR DEUTSCHSPRACHIGE LESER"
  fits; footer "Seite {n} von 8" correct on all 8 cards.
- D2 spots crop-verified on the rendered cards: P3 "DDP, 보신각",
  P5 "'Afterglow', 김지웅의", P5 "DAY6 스페셜", P8 key Q81
  "DAY6 콘서트는 KSPO 돔에서 열려요." — clean boundaries, correct
  spacing, no overlap. (The "DAY6 스페셜" spot is on P5, not P6 —
  the concerts article is the P5 feature.)
- Cards read in full (8/8): no overflow, overlap, truncation, orphan,
  wrong image, or footer intrusion. P8 keys end above the footer rule
  (true last-line baseline 2514.9 units, footer rule ~2580).
- Core layer: registry vs core 146/150 with diffs only the four
  designed keys; freeze diff adjudicated (see KIT); no article text,
  stem, headline or key removed. P4 placeholder line present verbatim
  ("승강 플레이오프 결과는 인쇄 시점에 채워요").

## Open items (not defects)

- TO-FILL T1 (relegation playoff result, Dec 9/12) — carried over from
  the core, open at press time.
- MCQ key distribution A27 / B22 / C3 (n=52) — inherited unchanged
  from the core; a fan-out must not alter answer keys. Noted for the
  coordinator, not a defect of this edition.
- Independent proofread (round 2+) still to come.
