# Proofread round 1 (builder self-check, takeover) — 2026-w52-de-nl

Date: 2026-12-14/15. Builder self-proofread only — **not FINAL**;
independent proofread still required.

## Scope checked

- Core FINAL verdict (round 4) + four SHA recomputed: all match core
  KIT §7 (see WEEKLY-KIT.md). Core not modified.
- Takeover audit: previous builder's Dutch layer reviewed as a full
  core→edition source diff (content12/34/56/7/8, bslib4, dump_reg,
  render, verify); every translated string read against its German
  original. German core layer, keys, notes, captions byte-frozen.
- All 8 rendered cards viewed in full (P1–P8).
- All 150 answers: registry page/level/key/note identical to core
  150/150 (0 diffs); p8.py compare CLEAN, keydiff = [], note-set equal.
- Dates/weekdays with `date -d` (Europe/Berlin): 21 Dec Mon,
  23 Dec Wed, 24 Dec Thu, 27 Dec Sun, 29 Dec Tue, 31 Dec Thu,
  1 Jan Fri — as printed.
- Mechanical gates: run.py TOTAL 150 zero warnings; verify.py rc=0;
  freeze baseline 8/8 (previous builder) + diff (added CJK only
  5× U+3000); occlusion 0 flags; boxtitle 0 DEFECT; spill 0 SPILL;
  pdftotext print = web byte-identical (45,486 B); flate q80 render
  diff print worst 0.000087 / web worst 0.000332 (≤0.0005).

## Dutch explanation layer

- Glosses/bridges: German headword kept, Dutch explanation checked
  against the article (headwords occur in their articles, incl.
  die Arena, das Ritual, Provokantes, die Anpassung, geheim =
  niemand mag het weten, das Pfand = geld dat je voor de beker
  terugkrijgt, Grundform → grondvorm in both bridge lines).
- Clinic Euro item keeps both qualifiers (Na een getal krijgt Euro
  geen -s: ein Euro, fünf Euro. Maar: die Euros in spreektaal.) —
  shortening did not drop the qualifier.
- P1 Adventskranz caption frozen German, four flames visible in the
  printed crop; P3 Sternsinger sentence frozen German (20 and 27 =
  2027, stars = Star of Bethlehem).
- Furniture: footer/tagline/subtitle/top strip Dutch; `Uitleg — `
  prefix on all gloss boxes; `Pagina N van 8` 8/8; `Antwoorden op
  pagina 8` P2–P6; BLITZQUIZ caption Dutch; P8 band/MUSTER/ANTWORTEN
  bilingual as de-en pattern.
- Leftover-German sweep over text export (HINWEIS, Antworten auf,
  Ergänzen/Wählen/Lesen/Ordnen/Entscheiden Sie, Schreiben Sie zwei,
  Mehr dazu, Die Daten der Woche, Auswahl:, MUSTERTEXT,
  ALLE ANTWORTEN MIT): no hits. Remaining German is the frozen core
  layer (articles, stems, captions, heads, keys/notes).
- TO-FILL: exactly 10 literal markers, numbered 1–10 once each, in
  text.md and pdftotext; marker 10 sits verbatim inside the Dutch
  defer line. No result invented.
- ABSTRACT.txt: Dutch, one line, no ASCII double quotes, real topics
  + A2–B2 + 150 oefeningen.

## Fixes made in this takeover round (then rebuilt + gates re-run)

1. P7 phrase gloss "Pauze tot 8 januari." → "Pauze tot de herstart op
   8 januari." (bare Dutch "tot" is ambiguous about including the day;
   restart is 8 January).
2. P7 phrase gloss "Wie het niet aanvraagt" → "Wie het niet opvraagt"
   (abrufen = opvragen/opnemen, not aanvragen).
3. P7 clinic header "die leerlingen vaak maken" → "die taalleerders
   vaak maken" (Lernende are language learners, not school pupils).

## Visual

- P1: masthead/subtitle/tagline clean, top band no overlap, four
  Advent flames visible matching caption, word-of-week Dutch,
  BLITZQUIZ caption clear of exercises.
- P2–P6: Uitleg boxes, vocab boxes, charts (Jugendwort bars
  36,5/33,8/29,7; Mindestlohn 13,90/14,60) and tables clean;
  no overflow/overlap/footer intrusion.
- P7: toolbox/clinic/phrases Dutch explanations fit; defer line with
  TO-FILL 10 fits reader box; teaser intact.
- P8: Opties lines, badges, MUSTER box and keys all clear of the
  footer rule; answer floor 9.75 pt, last bbox bottom 1971.4 pt
  (as core/W51).

## Findings

None remaining after the three fixes above. Known inherited
shortfalls (as core): P8 answers 9.75 pt floor; P1 headline flow
1841 vs nominal 1828, visually clear of rule at 1844; no drop cap
on P1 lead.

Conclusion: builder self-check clean; **not self-certified FINAL**.
