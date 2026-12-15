# Proofread round 2 (independent) — 2026-w52-ko-it

Verdict: NOT FINAL — 6 findings (1 systemic). Korean core frozen; Italian
explanation layer has the defects below. Do not insert until fixed and a
full zero-finding round is run.

## Findings

1. **연휴 systematically mistranslated as "giorni di festa"** (should be
   giorni di riposo consecutivi; not festivi/ponte). Core defines 연휴 as
   쉬는 날이 이어지는 기간 and only 25 Dec is 법정 공휴일; Sat/Sun are
   weekend rest days, not official holidays — the gloss even contrasts
   공휴일 = giorno festivo ufficiale on the same line. Occurrences:
   P1 gloss + word box ("giorni di festa consecutivi"), P2 et-vous
   ("nei giorni di festa di Natale"), P2 date card 27 Dec ("ultimo giorno
   di festa"), Q23 note ("Tre giorni di festa da venerdì"), P5 et-vous
   ("nei giorni di festa"), Q106 note ("Giorni di festa da venerdì a
   domenica"), P7 quotes ("Nei giorni di festa di Natale…", "I giorni di
   festa vanno da venerdì a domenica"), Q117 note ("Ultimo giorno di
   festa"), Q140 Italian stem ("tre giorni di festa"), Q141 note
   ("periodo di giorni di festa consecutivi"), Q149 note ("Tre giorni di
   festa"), ABSTRACT ("tre giorni di festa"). Fix all to giorni di riposo
   (consecutivi) forms, incl. Q140 stem and ABSTRACT.
2. **지수 first-hosting scope dropped** (Q74 and Q112 notes): "Per 지수 è
   la prima conduzione di fine anno" drops 연말 가요 축제 (year-end music
   festival) from the stems (Q74 연말 가요 축제 진행이 처음인 사람; Q112
   option A 연말 가요 축제 진행), broadening the claim to any year-end
   hosting. Should be e.g. "prima conduzione di un festival musicale di
   fine anno".
3. **P6 flu caliber imprecise in banner + ABSTRACT**: banner "Influenza,
   record in 7 anni" and ABSTRACT "influenza ai massimi da sette anni"
   drop the subject — ricoveri (1.738 in 223 sentinel hospitals), highest
   since Jan 2020 week 2 (1.956, still higher), not influenza in general
   and not a record. Q110 note ("Ricoveri per influenza al massimo dal
   2020") is the correct caliber; banner/ABSTRACT should match it.
4. **의사환자 분율 denominator dropped** (Q90 note): "Casi sospetti più
   alti a 7-12 anni: 125,9" loses the rate denominator (ogni 1.000
   pazienti ambulatoriali) that Q89/Q95/Q127 notes keep; Q96 note
   likewise reduces 분율 to "Casi sospetti in aumento…". Restore
   tasso/proporzione + denominator.
5. **연장 전반 3분 notes lose "primo tempo"** (Q48 "Gol decisivo di
   아이데일 al 3' supplementare"; Q62 "gol decisivo al 3° minuto
   supplementare"): core is extra-time first half, minute 3; Italian is
   also unidiomatic. Should be "al 3° minuto del primo tempo
   supplementare".
6. **ABSTRACT opening unidiomatic**: "Natale di venerdì e tre giorni di
   festa" — should be "Natale cade di venerdì…" (plus finding 1's
   riposo fix).

Minor gloss note (not counted): 고위험군 = "gruppo a rischio" drops
"alto" (gruppo ad alto rischio would be exact).

## Verified clean

- Four SHA recomputed, match dispatch/KIT: text
  e1143f40dcc413e697e521ebbec944838e2408aaefff643fc54449abebf88bd9
  40,840B; print
  0e100dbbf8e82ccf718bd0a515ec13fbec29b77cd2c7d9973c002e366a568c4c
  587,728B; web
  732dc1cb6c221bcf64da56d316ecc7ee36e79e78092ac631998f462a0ecee702
  1,193,962B; ABSTRACT
  606f2c9337ea5ed04dc0de13eec905cb64309029a25cb3faa37533e987ca467f 418B.
  Core four SHA also recomputed and match dispatch.
- Korean frozen: source diff vs core-ko touches only explanation layer
  (glosses, furniture, notes, Q137–139 Italian keys, Q140 Italian stem,
  footer, Nota prefix, _D5_READER=latin); 150 questions/keys unchanged,
  TO-FILL 7 same order/wording in text.md and PDF.
- 공휴일 = giorno festivo ufficiale; 처음/처음으로 = per la prima volta
  throughout (안유진 5° anno ordinal distinct); entro il 23 dicembre
  (inclusive, deadline vs 25 Dec departure distinguished); 접종률 =
  copertura vaccinale with %; P3 confirm box future + both nights
  ("Racconteremo le due serate…"); film/song tenses correct (usciti /
  in uscita / uscita); 생방송 = diretta TV / diretta consistently;
  Han-river market 13:00–21:00 in frozen Korean, no conflicting Italian
  time; no con dei-type partitive errors; Italian number format in
  notes (1.738, 54,1, 68,4%); box titles complete (In cifre / La
  struttura shortenings keep Korean titles); KIT is this edition's own
  and its measurements reproduce.
- Gates rerun personally: occlusion_audit 0 flags (selftest fired);
  boxtitle 102 titles 0 DEFECT/OBSERVE/marginal; p8 compare CLEAN,
  note-set 150=150, keydiff=[137,138,139]; freeze diff added CJK 75
  (all Hangul quoted in Italian notes, added Han 0), added Latin 458;
  scratch rebuild TOTAL 150 (A2 50/B1 73/B2 27; pages 10/18/18/18/18/
  18/12/38), 8 SVGs byte-identical to shipped; pdftotext print=web
  byte-identical (52,966B raw; layout also identical); 8 pages each;
  pdffonts KR faces only, no SC; Han ideographs 0, U+FFFD 0;
  CJK↔Latin junctions only core-legitimate (광주FC, K리그1, KBS홀/와/의),
  no eaten spaces; check_core gloss fails 0, P7 quotes 8/8 verbatim,
  orphan 0; check_gloss 11 false positives (instruction strings +
  hyphen headwords, same class as core).
- 8 cards viewed individually: no overflow/overlap/footer intrusion;
  every section head and stem checked (no ko-pt P8 stem-press class);
  images/captions/credits match.
- Dates via date -d: 21 Mon … 27 Sun Dec 2026; 9 Wed, 11 Fri, 12 Sat,
  18 Fri, 31 Thu Dec; 1 Jan 2027 Fri — all match print.
- ABSTRACT: Italian, single line, no ASCII double quotes (content
  defects are findings 1/3/6).
