# Independent proofread round 2 — W52 zh-tw-fr (VOL.9)

Verdict: NOT FINAL — 2 defects.

Independent re-check (suspicious pass; self-proofread round 1 not trusted):
full content diff core-zh-tw vs this edition line by line, all 8 cards
viewed, mechanical gates re-run by me. Traditional Chinese core text,
150 stems/options/keys, numbers/dates and the 19 TO-FILL markers are
frozen (see gates below); the French layer is otherwise clean. The two
items below block FINAL.

## Defects

1. **P7 B1 column head drops both 訂票 and 考試 (observation item —
   adjudicated defect).**
   - Location: `content7.py:36`, printed P7 B1 head.
   - Current: `B1　訂票考試的話　Mots voyage`
   - Problem: the Chinese head is 「訂票考試的話」 (words for booking
     tickets and exams) and the column teaches 疏運、拼假、交換禮物、
     期末考； its own French expl line says « … échange de cadeaux,
     examens finaux ». « Mots voyage » keeps neither booking nor exams
     and is narrower than even the core English head "Travel words".
     Same defect class as zh-tw-es « Reservas » dropping 考試， here
     dropping both halves.
   - Fix (measured with the edition's own `text_w`, head size 25,
     column width CW = 422.5): `B1　訂票考試的話　Billets-examen`
     measures 417.0 ≤ 422.5, so it passes HEAD TOO WIDE with both
     senses kept. (`Billet, examen` = 407.7 also fits; `Billets et
     examens` = 454.7 and `Billets, examens` = 431.2 do not.)

2. **P4 HBL gloss: 八強 mistranslated as eight boys.**
   - Location: `content34.py:150`, P4 HBL gloss (Notes box).
   - Current: « … Filles du 19 au 27 déc. Huit derniers garçons :
     [TO-FILL 2026-12-20]. Parcours des filles : [TO-FILL 2026-12-27]. »
   - Problem: Chinese is 「男子組八強名單」 and core English "Boys
     last eight" — the last eight *teams*. « Huit derniers garçons »
     reads as the eight last boys (individual players), wrong unit.
   - Fix: « Huit équipes restantes : [TO-FILL 2026-12-20]. » (context
     already establishes garçons; re-render and confirm no overflow).

## Observation adjudication

- P7 B1 head: defect, item 1 above (not a mere shortening — both
  semantic halves lost; a fitting replacement exists, measured).
- Compact « grande vitesse » for 高鐵 (chart line, notes 87/93/95/125/
  137, « Grande vitesse ou chemin de fer ? »): elliptical but
  unambiguous in context and correctly avoids the SNCF brand TGV.
  Accepted, not a defect.
- « 19 000 semi » (P4 gloss) and « Même plein, l'emploi du temps des
  fêtes demande du sommeil » (P5 gloss): compressed/awkward but
  sense-preserving. Accepted.

## Verified clean (known defect classes, each checked)

- Deadlines inclusive: « arrivée au plus tard le 24 déc., envoyer au
  plus tard le 23 déc. à 17 h par T-Cat, ou le 22 déc. par 7-ELEVEN »
  (au plus tard distributes over both dates).
- 公眾假期 = « jour férié officiel » everywhere (P2 gloss, note 16,
  P7 B2 expl, note 109); Dec 25–27 = « trois jours de congé », never
  « jours fériés » (26–27 are Sat/Sun — date -d Asia/Taipei verified:
  Dec 20 Sun, 22 Tue, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 31 Thu,
  Jan 1 Fri, Jan 3 Sun).
- 跨年加班車 = « 28 trains supplémentaires après le compte à
  rebours » (note 99), not tardifs. « premier chanteur solo japonais
  au Dôme » (note 66) keeps scope. 高鐵 = train à grande vitesse /
  grande vitesse, no TGV anywhere. Photo credits French (« auteur
  inconnu — domaine public », « Photo : … » x5).
- tu-address consistent (Tu as compris ?, À toi, Calcule, Marche,
  vois d'abord, lis les barres, redoutes-tu); no vous anywhere.
  Modal/order kept (peut porter, peut-être près de 14; tangyuan,
  lumières, puis concert; premier soir; d'abord). Error-clinic notes
  agree with corrections. French number format: 9 000 / 19 000 /
  28 000 / 1 280 HK$ / 4,8 millions / 356 738 km / 6 h 30 / 17 h /
  1er janv. Same-string mapping consistent.
- No residual English explanation: string-literal scan vs core shows
  identical Latin strings are only docstrings/log lines; Culture/Sport
  bands are French words too. text.md box titles all present in French
  (Fiche solstice/lumières/scène/marathon/examens/deux dômes,
  Résultats, En chiffres, Trois questions, Faits de la semaine,
  Exemple guidé, Clinique des erreurs, Coin des lecteurs, Corrigé).
  ABSTRACT French, single line, no ASCII double quote, VOL.9/A2-B2/150.
- KIT is this edition's own; freeze numbers re-measured, not copied.

## Mechanical gates (re-run by me)

- Four SHA re-computed, match dispatch and KIT exactly:
  text 15b827fe…a39d 51,574 B; print 4912d4ff…48df 1,142,145 B;
  web 7dfe6e25…132f 910,283 B; ABSTRACT 36f80426…ce67 610 B.
  Core four SHA also re-verified (be28c8dc… / 392ed9bb… / cbd34458… /
  b866c129…, sizes as dispatched).
- occlusion_audit svg: 0 flags (positive control fired).
  boxtitle: 46 titles, 0 DEFECT / 0 OBSERVE / 0 marginal.
  spill_sweep: 0 SPILL (155 OBSERVE).
- p8 compare: core 150 noted, edition 150 noted, missing [],
  extra 0, keydiff [] — CLEAN.
- freeze diff --strict-cjk: added CJK only 法語 furniture, 18 chars
  total (P1 x2 badge+footer, P2–P8 x1 footer); no other added CJK,
  i.e. target text frozen. (Strict mode exits 1 on those 18 by
  design; adjudicated furniture, same as zh-tw-es.)
- TO-FILL: 19 in text.md, sequence identical to core item by item
  (21,21,27,20,20,20,27,20,27,20,20,27,20,27,20,27,26,26,26).
- Scratch rebuild (copy outside edition dir, run.py + checks.py):
  TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE, checks PASS
  (SIMP_ONLY_HITS [], chart geometry exact), all 8 rebuilt SVGs
  byte-identical to shipped SVGs. Scratch deleted after.
- PDFs: 8 pages each, 1462.5 x 2025 pts; pdftotext -layout print vs
  web byte-identical, 110,801 B each. pdffonts: TC faces only
  (NotoSerifCJKtc / NotoSansCJKtc print, LucernaNoto*TC web) +
  Newsreader/DejaVu/Unifraktur; no SC/JP face.
- 8 cards viewed in full: no overflow, overlap, footer intrusion,
  tofu, or CJK↔Latin join defect (Mr.Children, HBL, WTT, NT$ joins
  clean); badge + footer + « Page N sur 8 » on every page.

Fix items 1–2, re-render, then a fresh full independent round is
required before FINAL.
