# Self-proofread round 1 — 2026-w51-ko-fr (builder self-read, NOT independent)

Date: 2026-12-08 ~23:2x UTC. Reader: fan-out builder (self-proofread).
Artifacts read: full `.text.md` (1148 lines, 555 items) in 4 chunks +
all 8 rendered cards (1950×2700 PNG) + P8 bottom crop at 1:1
(y 2250–2620) + 4 D2 boundary crops.

**Conclusion: CLEAN, no defects.** This is a self-read only — an
independent proofread round follows; NOT self-certified FINAL.

## French explanation layer — checked

- Glosses throughout: `공격 = attaque`, `-(으)면 = si`,
  `-기 전에 = avant de`, `-은 후에 = après`,
  `-는 바람에 = parce que… (sans s'y attendre)`, `주요 = principal`,
  `재가동 = reprise`, `의사환자 = cas suspects`, `방역 = prévention`,
  `개봉 = sortie`, `우승 = titre`, `자율주행 = conduite autonome`,
  `전류 = courant électrique`, `전기차 = voiture électrique`,
  `배터리 = batterie` — all correct and consistent with the articles.
- Box subtitles: 'Les chiffres', 'Calendrier de fin d'année',
  'Contre la grippe', 'Calendrier culturel', "L'économie", 'Jeunesse
  en chiffres' — all fit their boxes after F3 (verified on the cards).
- Exercise instructions: 'Entraînez-vous', 'Lisez la page 1 et
  choisissez la bonne réponse', 'Réponses page 8',
  'Associer les mots aux notes', 'Faire des phrases',
  'Ordre: sujet + temps + lieu + verbe' — correct; type labels
  (Compléter / Choix multiple / Apparier / Transformer / Faire des
  phrases / Vrai ou faux / Texte à trous / Traduire / Écrire) used
  consistently on every page and in the registry.
- P7 phrases + French translations (8/8 verbatim per check_core):
  'La grippe se propage vite.', "L'aperçu se termine le 18 décembre.",
  'La patinoire de la place de Séoul ouvre le vendredi 18 décembre.',
  'Deux films sortent le même jour.', 'Le FC Séoul, un titre après
  dix ans.', 'De nouvelles chansons sortent le 14 décembre.',
  "La batterie est le cœur de la voiture électrique." — all correct.
- P8 keys Q137–139 French model translations: 'Le 6 décembre est un
  dimanche.', 'Le taux de cas suspects de grippe est de 48,2.',
  'Deux films sortent le même jour.' — correct.
- Clinic notes, reader-letter disclosures ('Lettre d'exemple, pas une
  vraie lettre.' / 'Aucune vraie lettre ni aucun meilleur devoir de la
  page 8 au bouclage ; l'exemple reste, la promesse vaut pour le
  VOL.9.') — correct.
- Numbers consistent between articles, boxes, exercises and keys
  (15/7 sites, 48.2 flu rate, 110.4 ages 7–12, 74 points, 27,477
  spectators, 17 goals Yago, 23 years drone appeal, 30 years first
  instance, 2.5 milliards de wons Kim Tae-gun, 825 000 milliards de
  wons budget, 121,6 milliards de dollars exports, +2,7 % CPI).
- Only CJK character in `.text.md` is the deliberate `「中」` (clinic
  note, line 919).

## Weekday/date verification (re-checked with `date -d`, Asia/Seoul)

2026-12-14 Monday, 12-15 Tuesday, 12-16 Wednesday, 12-18 Friday,
12-19 Saturday, 12-20 Sunday, 12-22 Tuesday, 12-24 Thursday, 12-25
Friday — all match the edition (ice rink Fri Dec 18, two films Wed Dec
16, Dongji Tue Dec 22, SBS Gayo Daejeon Thu–Fri Dec 24–25, issue week
Mon Dec 14 – Sun Dec 20). Cross-checked inside the text: Dec 7 Monday,
Dec 6 Sunday, Dec 11 Friday, Dec 3 Thursday, Dec 8 Tuesday, Dec 2
Wednesday, Nov 29 Sunday, Nov 28 Saturday, Dec 9 Wednesday, Dec 12
Saturday — all consistent.

## Cards — visual read

- P1: clean; shortened 'Les chiffres' title fits its box; masthead,
  lead, numbers box, practice, contents, word of the week, battery
  photo + caption, quiz all fine.
- P2: clean; 'Calendrier de fin d'année' and 'Contre la grippe'
  titles fit; flu article, calendar, prevention box, December dates
  strip, exercises fine.
- P3: clean; 'Calendrier culturel' fits; ice rink, films, Dongji,
  Jeon Do-yeon Oscar race fine.
- P4: clean; FC Seoul title, KBO, playoff schedule strip fine; carries
  the core TO-FILL placeholder line
  '승강 플레이오프 결과는 인쇄 시점에 채워요' (by design — core content,
  not a defect).
- P5: clean; 'Jeunesse en chiffres' fits; concerts/new songs, SBS Gayo
  Daejeon preview box with French disclosure ('Le SBS Gayo Daejeon, les
  24 et 25 décembre: les résultats la semaine prochaine.') fine.
- P6: clean; table renders cleanly; shortened "L'économie" title fits
  with room.
- P7: clean; clinic des fautes 4 items with attributions tight against
  the quote inside the column; structure box; reader's letter with
  editor's-example disclosure in French; 8 phrases of the week with
  page refs; next-week box.
- P8: clean at full-page scale; keys fill 3 columns ending at 150;
  bottom crop (y 2250–2620) at 1:1 shows col 1 ends 38, col 2 ends 111
  ('111. 바람에 – Comme la grippe se propage, on porte un masque'),
  col 3 ends 150 ('150. ✓ Texte modèle dans la partie H de cette page
  (151 caractères)'); no clipping, no footer overlap.

## Adjudicated items (not defects)

- Latin-break scan B candidates ×2, both false positives (see KIT
  Gates): Q40 'minutes' + new key Q41; 'sociétés'/'cotées' clean
  word-boundary wrap.
- Spill sweep: 0 SPILL, 410 OBSERVE (proximity notes only).
- check_gloss: 15 misses, all pre-existing false positives (subset of
  the core's 16; see KIT Gates).
- D2 sites re-tested clean on the new render (4 crops in `scratch/d2/`).
- P4 TO-FILL placeholder is core content, not a defect.

## Inherited core observation (NOT fixed — core layer, not the fan-out's to change)

- P8 Q130 option A reads "AAA를 봐요" — a placeholder in the core
  source (`core-ko/content8.py:54`, byte-identical in this edition).
  Flagged for the coordinator / core team to decide; the fan-out must
  not change core-layer text.
