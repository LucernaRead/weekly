# WEEKLY-KIT — A Lucerna VOL.7 · Fan-out PT, lecteur FR · 2026-W50

Édition : `2026-w50-pt-fr` (langue cible pt, langue du lecteur fr).
Semaine de parution : lun. 2026-12-07 – dim. 2026-12-13. VOL.7.
Noyau : `production/2026-w50/core-pt/` (édition `2026-w50-pt-pt`).
Empreinte du noyau (vérifiée avant le fan-out) :
impression `A-Lucerna-VOL7.pdf` 13 532 846 octets, sha256
`b3577f8f46e997d11287c471ed8866eede8cbcab5f1bc8892367583489de987e` ;
web `2026-w50-pt-pt.web.pdf` 1 045 401 octets, sha256
`74ae2fd6bc37b03b9c78e4403766ebaf24d56b185ab24cc4b0564f30febcf029` ;
texte `2026-w50-pt-pt.text.md` 40 625 octets, sha256
`be2907ca178ca1509288c3a0444c728547544587fef80b9a174586c42fc49132`.
Texte en langue cible, chiffres, faits et corrigés sont GELÉS depuis
le noyau — seule la couche d'explication est réécrite en français,
nativement (jamais traduite depuis le chinois simplifié, jamais
traduite par machine).
Construction : `hidden_files/w50/scratch-pt-fanout-A/` (transform50.py +
tables_fr50.py + make_gates50.py + freeze_adjudicate2.py +
export_text50.py, machinerie du fan-out PT de W49 adaptée pour W50).

## Livrables

- PDF impression : `A-Lucerna-VOL7.pdf`, 13 534 102 octets, 8 pages,
  sha256 `cfa9a2687dd15ca5a7624a6785901eeb90b4b8e442d7282d7da8a8a1623f75b1`
  (après fix1, voir § « Correction fix1 (ronde 1) » ; avant fix1 :
  13 534 255 octets, sha256
  `0e4e373f8845306b7f6249ac052ff61d70ccb4ad4a0249866550a45dcd62743f`).
- PDF web : `2026-w50-pt-fr.web.pdf`, 1 046 696 octets, 8 pages,
  48 494 octets de texte, sha256
  `ea2039efde812bbc4a8ca327246b5b0396f17d16476818b8170c5d54d8391d99`
  (avant fix1 : 1 046 852 octets, sha256
  `6aeedbe7197a6b3806c457e7062475eab96687987d0462295fffc77c982ae49b`).
- Texte : `2026-w50-pt-fr.text.md`, 40 830 octets, 1037 lignes,
  sha256 `f03ab101df038998ebe35debed25bf6c7c59f957584d4dd9a5ac6bdf0b80bb9b`
  (avant fix1 : 40 951 octets, sha256
  `7f0e052d5ff9337fb9dbc2e8f58d98167d4df3846fafe746db486ea06f367217`).
- Cartes : `cards/` p. 1–8 PNG, 1950×2700.
- ABSTRACT.txt : une ligne en français, sans guillemets ASCII,
  495 octets,
  sha256 `e518c5d1c9b0c692b424ec7112ef564b72345ef3a1a71821f19776897f640e05`.
- Emplacements TO-FILL ×7 (12 occurrences : p. 1×2, p. 4×6, p. 5×4)
  transmis tels quels ; la ronde de remplissage est le 2026-12-06,
  pas cette tâche.

## Correction fix1 (ronde 1) — 2026-11-30

Ronde 1 (`proofread-round1.md`) : 2 achats mineurs, 0 moyen. Log complet :
`hidden_files/w50/scratch-pt-fr-fix1/FIX1-LOG.md`.
- **m1** (P5 « OS JOVENS EM NÚMEROS ») : décision du coordinateur — l'encadré
  est gelé, les trois lignes restent PT. Les deux lignes Unesp/CCXP26 restaurées
  en PT via la table `NOTE_ONLY` (remplacement positionnel, 4e argument de
  `.ex()` seulement) ; notes Q67/Q68 restent françaises.
- **m2** : gloses directes — « árvore — le sapin (de Noël) », « vela — la bougie »,
  « acender — allumer », « estreia — la première », « inventa — invente »,
  « título — le titre » ; consigne « Reliez chaque mot à sa définition » (P2/P4/P8).
- **Défaut introduit puis réparé :** la consigne (295,3 px sur une ligne) débordait
  du cadre P2 et chevauchait le texte voisin P4/P8 (gates 16/17, occlusion 2).
  `bslib4.py match_set` enveloppe désormais la consigne sur 2 lignes
  (« Reliez chaque mot à sa » 202,0 px + « définition » 88,5 px).
- **Produits finaux (re-rendu 23:21 UTC) :** print 13 534 102 o, sha256
  `cfa9a2687dd15ca5a7624a6785901eeb90b4b8e442d7282d7da8a8a1623f75b1` ; web
  1 046 696 o, sha256 `ea2039efde812bbc4a8ca327246b5b0396f17d16476818b8170c5d54d8391d99` ;
  texte 40 830 o, sha256 `f03ab101df038998ebe35debed25bf6c7c59f957584d4dd9a5ac6bdf0b80bb9b`.
- **Portes re-rendues sur les produits finaux :** `gates.py` **17/17 PASS** ;
  `occlusion_audit.py` **0 drapeau** (NOUVEAU vs noyau 0) ; `p8.py extract`
  **150/150**, `compare` **CLEAN** ; `freeze.py baseline` **8/8 byte-identiques**,
  `diff` CJK +3 (U+3000), latin +389 ; adjudicate **REAL MISSING 0** ;
  print vs web `pdftotext` **48 494 octets, diff 0** ; P8 police min. **9,75 pt** ;
  TO-FILL **12** ; `core-pt` intact (11/11 sha256 OK).
- **Non finalisé :** SOP §8.4 — une ronde 2 complète reste à faire avant
  finalisation.

## Comptes rendus des contrôles

- `run.py` : sortie 0, TOTAL 150, par niveau A2 48 / B1 71 / B2 31,
  par page 10/18/18/18/18/18/12/38, par type Complétez la phrase 74 /
  Choix multiple 49 / Vocabulaire 12 / Construction de phrases 7 /
  Vrai ou faux 3 / Réécrivez 4 / Écriture 1, texte modèle 85 mots,
  0 FLOW OVERFLOW. (Exécuté dans une copie scratch du code de
  construction de l'édition ; les 8 SVG de la copie sont
  byte-identiques aux SVG de l'édition. Une première tentative dans le
  répertoire de l'édition sous le verrou de rendu a été tuée par
  SIGTERM pendant l'attente du verrou ; rien n'a été écrit.)
- `gates.py` : **17/17 PASS**, FAILURES: none (contrôle des citations
  p. 7 : les 8 citations comptent 2× ; mots-vedettes du glossaire
  conservés au rendu : 0 manquant ; lignes du bandeau p. 1 dans 1820 :
  {330: 1479.0, 372: 878.1} ; collisions sur même ligne de base 0 ;
  base max. de la zone des citations p. 7 : 2136.67, hors du cadre
  d'aperçu).
- `occlusion_audit.py` : auto-test OK (6 classes plantées déclenchées,
  contrôles propres silencieux) ; **0 drapeau** (noyau 0 drapeau ;
  NOUVEAU vs noyau 0).
- `p8.py extract --total 150` : ensemble noté = **150 sur 150**.
  `p8.py compare` vs noyau : **CLEAN**, missing=[] extra=[] keydiff=[].
- `freeze.py baseline` (auto-reproduction) : **8/8 SVG byte-identiques**.
- `freeze.py diff` noyau vs édition : caractères CJK ajoutés 3, tous
  U+3000 (séparateurs de mobilier) ; 389 chaînes latines ajoutées —
  toute la couche d'explication traduite (mobilier, consignes, notes,
  notes de réponses p. 8) + 3 secondes lignes de la consigne enveloppée
  (P2/P4/P8, fix1). Les chaînes retirées sont cette même couche
  d'explication en portugais ; aucune chaîne gelée du noyau n'a été
  retirée.
- Test décisif du gel PT (`adjudicate_fr_fix1.py`, re-rendu après fix1) :
  385 chaînes gelées rendues dans le noyau ; **REAL MISSING 0**. Les 4
  chaînes absentes sont les quatre invites `E você?`, chacune une question
  portugaise gelée suivie d'une clause de consigne traduite (clé ETVOUS →
  français) : la moitié question est présente verbatim, seule la fin de
  consigne a été traduite, exactement selon la règle du fan-out.
  Dual-use 3 (CCXP26, Unesp, Natal — faits gelés ET notes françaises).
- Couche de texte impression/web : 8 pages chacune, 48 494 octets de
  texte chacune, texte normalisé (espaces) **byte-identique**.
- Police minimale de la zone des réponses p. 8 : **9,75pt** (PyMuPDF,
  les deux PDF p. 8 ; min 9,75, max 34,5). Le plancher SOP §1.1 est
  9,75pt ; l'édition utilise la valeur plancher (notes de réponses de
  content8.py à 13 unités SVG, réduites de 13,5 dans le noyau, car les
  notes traduites sont plus longues que les portugaises).
- Contrôle visuel : les 8 cartes vues (p. 1–8). Mobilier en français
  partout (bandeau, pied de page, ligne de page, consignes, glossaire,
  coin des lecteurs, corrigé) ; texte portugais, chiffres, faits et
  corrigés inchangés ; images + crédits 5/5 ; aucun débordement,
  aucun chevauchement, aucun portugais égaré dans la couche
  d'explication.

## Remarques

- Le séparateur p. 8 reste PT (`— Página n —`), selon le précédent W49.
- Le premier rendu de l'édition ES a heurté Disk quota exceeded (le
  disque partagé était à son quota d'environ 105G) ; le rendu a été
  relancé après avoir libéré 74M d'ancien scratch de gel W47
  (`tools/scratch/freeze-core-de-pre` + `freeze-core-de-post`, tous deux
  de simples copies build-copy + SVG ; leurs JSON de verdict ont été
  conservés). Cette édition n'a pas été touchée (rendue avant
  l'incident de quota).
