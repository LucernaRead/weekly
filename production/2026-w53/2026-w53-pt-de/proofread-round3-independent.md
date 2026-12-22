NOT FINAL

# proofread-round3-independent — 2026-w53-pt-de (VOL.10, 2026-12-28–2027-01-03)

Independent full re-proofread after the round-2 fix (new proofreader, sceptical
pass, whole edition, not only the 6 fixed spots). No edition files changed;
only this report and QC artefacts under `qc/round3/`. 1 problem, in the German
explanation layer, plus 1 ambiguity for the coordinator. The 6 round-2 fixes
are all correctly in place; Portuguese core, stems, options and keys verified
frozen.

## Problem

1. **P1 gloss bridge, réveillon gloss shifts the night by one day.**
   Printed: `réveillon — Feier in der Nacht zum 31. Dezember`.
   Should be e.g. `Feier in der Nacht zum 1. Januar` or
   `Silvesterfeier am 31. Dezember`.
   Evidence: core gloss is `réveillon — a festa da noite de 31 de dezembro`
   (the night of 31 December, i.e. 31 Dec → 1 Jan; the whole edition dates the
   Réveillon to Thursday 31st evening/midnight). German `die Nacht zum X` is
   the night leading into X (`Nacht zum Sonntag` = Saturday night into
   Sunday), so `Nacht zum 31. Dezember` reads as the night of 30 → 31
   December — one day early, and it teaches the wrong date for the word the
   whole issue is built on. Compare the correct dating elsewhere on the same
   page (`der Jahreswechsel um Mitternacht am 31.`) and note 1/7
   (`Der Réveillon ist am Donnerstag, 31. Dezember`).

## Ambiguity (coordinator to adjudicate, not counted above)

- **P3 and P8 captions, `empfängt` + celebration.** P3: `Am Donnerstag, dem
  31., empfängt derselbe Platz am Fluss die Feier «VIVA 2027!».` P8: `Am
  Donnerstag, 31., empfängt derselbe Strand den Réveillon.` Both calque core
  `recebe a festa` / `recebe o Réveillon`, the same verb class round 2
  rejected for the P5 cinema halls (`empfangen die Kinosäle … den Film`,
  fixed to `zeigen`). Against flagging: a place personified as welcoming a
  celebration/new year (`die Stadt empfängt das neue Jahr`) is idiomatic
  German, unlike halls receiving a film. If the coordinator wants the calque
  gone anyway, `ist derselbe Platz … Schauplatz der Feier` /
  `feiert derselbe Strand den Réveillon` would do it.

## Round-2 fixes verified (all 6, old strings zero residue)

- P1 masthead centre line `JEDE WOCHE AUF PORTUGIESISCH　ERKLÄRUNGEN AUF
  DEUTSCH`, centred, clear gaps to `VOL. 10　ZEHNTE AUSGABE` and
  `28. DEZEMBER 2026 BIS 3. JANUAR 2027` on the rendered card; no
  text–text collision. `TEXTE UND ERKLÄRUNGEN` 0 occurrences.
- Note 83 `«Starker» El Niño: 49 % Wahrscheinlichkeit.` (`Starkes` 0).
- P5 caption `des Washoe Theaters in Montana: Am Feiertag zeigen die
  Kinosäle Brasiliens den neuen Animationsfilm.` (`empfangen die Kinosäle` 0).
- P3 E VOCÊ? box `fünf Nächte in Salvador, Sand in Fortaleza oder Fluss in
  Lissabon`; box rewrapped, PALAVRAS DA VIRADA box shifted down, no overflow
  or overlap on the card.
- Note 55 `janela = Transferfenster (Spielerwechsel) (d)`
  (`Zeitraum der Verpflichtungen` 0).
- Note 81 `Falsch: In Portugal beginnt der Unterricht am 4. Januar, in
  Brasilien im Februar.` (wraps after `Januar,`; subjectless old form 0).

## Verified clean

- **Four SHA (recomputed, match FIX-LOG/KIT/brief exactly):** text 52,035 B
  0b8d32cb597293f4b4cda8b18799a6989ced390f15dcc38fb7f8219fbf0fdc42;
  print 882,298 B
  1135ac1d71a0056f3e0d43e4e6fa931a350a66e6d48d4ab290329f519545b79c;
  web 383,892 B
  71f504dcc6717e074240226be8921791f61296ce7e8848051ff897ce545ba6a7;
  ABSTRACT 613 B
  2c81b2411a4cd518f825e37291ec42df7815e39b0e6a0476eda400a8770c4fb0.
- **Full read, all 8 pages:** Portuguese body spelling/accents/agreement/
  conjugation/punctuation clean, no repeated words or truncated sentences;
  German layer read string-by-string against core (full source diff core vs
  edition: only explanation-layer strings differ) — cases, gender/number
  agreement and compounds checked throughout, glossed words all occur in the
  body, no Portuguese explanation residue beyond frozen core furniture
  (bylines, section heads, TOC, quote sources — same scope as pt-en).
  The three build-time translation-map collisions (P5 fact box ENEM/Portugal
  sentences, P8 Marina opening, Q134 key vs Q146 note) show no residue and
  no glued seams in the rendered text.
- **Frozen Portuguese:** AST comparison of ex()/match_set() calls core vs
  edition (141 calls): level/key/stem diff 0; matching right-hand items,
  cloze/dialogue stems, options and answer keys remain Portuguese.
  Levels A2 47 / B1 72 / B2 31 = 150; per page 10/18/18/18/18/18/12/38;
  numbering continuous 1–150; badges, TOC Pág. 2–8, cross-references
  (Páginas 4 e 6; Página 1–7 quote sources) and `Seite n von 8` 8/8 correct.
- **150 answers rechecked** against stems/text/chart: arithmetic
  49+32=81, 49−32=17, 1.743−1.621=122, 1.621×1,0489×1,025=1.742,77,
  51,79+48,21=100, 90+5+5=100; model text recounts to exactly 90 words.
- **Facts/dates:** weekdays verified with `date -d` (America/Sao_Paulo):
  28 Mon, 29 Tue, 30 Wed, 31 Thu, 1 Fri, 2 Sat, 3 Sun, 4 Mon, 5 Tue, 6 Wed,
  7 Thu, 11 Mon, 18 Mon, 19 Tue, 23 Sat, 25 Mon, 29 Fri. Fresh web checks
  corroborate Copacabana (13 stages, 70+ shows, Palco Rio 18h line-up,
  12 min fireworks, 19 barges, ~2.5M expected, Passaporte R$ 15,80),
  Salvador five nights 30/12–3/1, Fortaleza two nights with silent fireworks
  ≥11 min, Paulista 14h shows/16 min silent fireworks, Mega concurso 3100
  (estimated over R$ 1 billion, R$ 6,00, bets to 31/12 22h, draw 1/1 11h,
  1 in 50.063.860, 90/5/5), minimum wage R$ 1.621 → R$ 1.743 (INPC 4,89% +
  2,5%, R$ 1.742,77 rounded, decree still pending), 42-hour week from
  16/12 with two rest days, El Niño Jan–Mar «forte» 49% / «muito forte» 32%
  (NOAA/CPC via INMET/CPTEC/Funceme), São Silvestre 101st/15 km/55,000/
  7h25–8h08 starts, Benfica × Sporting Tue 29/12 matchday 16, BBB 27 from
  Mon 11/1 with Casas de Vidro 8–10/1. Qualifiers retained in the German
  layer, each exactly once where required: `erwartet die Stadtverwaltung
  etwa 2,5 Millionen`, `auf über R$ 1 Milliarde geschätzt` (note 117),
  `Suchen, keine Buchungen` (note 13), P6 source line with qualifier
  half-sentence (`regras e perspectivas`) intact. Number formats
  R$ 1.743 / R$ 15,80 / 51,79 % / 50.063.860 correct throughout.
- **ABSTRACT:** German, single line, no ASCII double quotes, contains
  `150 Übungen zu den Themen dieser Woche`, A2–B2, qualifiers retained
  (`etwa 2,5 Millionen … erwartet`, `auf über R$ 1 Milliarde geschätzt`),
  R$ 1.743 correct. excerpt in KIT verbatim vs donor pt-en frontmatter;
  exercises=150.
- **Visual (all 8 cards read individually):** no overflow, overlap or footer
  intrusion; images match captions with credits (P1/P2/P7 CC0 Wilfredor,
  P3 Dirk Stoop public domain, P5 Historic American Buildings Survey,
  P8 Instituto Moreira Salles); P1 masthead no collision; P7 VOL.11 preview
  title line unbroken.
- **Mechanical gates (rerun by proofreader):** occlusion_audit 0 flags
  (selftest fired all 6 planted classes); boxtitle_check 20 titles,
  0 DEFECT/0 OBSERVE; spill_sweep 0 SPILL (64 OBSERVE); p8 compare CLEAN,
  note-set 150/150, keydiff []; freeze baseline rc=0 (8/8 core SVGs
  byte-identical, core integrity OK); freeze diff added CJK 7, all U+3000
  furniture spaces, added Latin 424 (German layer); pdftotext print vs web
  byte-identical (53,091 B; -layout 112,006 B); pdffonts all emb/sub/uni
  yes; 8 pages both PDFs.
- **.text.md internal-semantics grep 0** for standalone serif/sans, hex
  colour values, font names, build-log/registry fragments, saved,/exercises
  so far/TOTAL exercises/MODEL words, flow tags (incl. P*-col*), wrap
  literals, SOP/proofread/lint/scratch. Cloze/dialogue stems, quote sources
  with page numbers, TOC Pág. 2–8 all present.
- **TO-FILL:** 14 markers / 13 items, identical to core KIT list
  (P1×1, P2×1, P3×2, P4×6, P5×1, P6×3), none pre-filled.
