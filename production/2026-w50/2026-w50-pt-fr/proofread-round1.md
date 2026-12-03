# PROOFREAD — RONDE 1 (indépendante) — A Lucerna VOL.7 (2026-W50)

**Édition :** 2026-W50, semaine du 7 au 13 décembre 2026 · **VOL.7** · langue cible
portugais, lecteur français (fan-out de `2026-w50-pt-pt`)
**Correctrice :** indépendante (sans relation avec la construction) · **Date :** 2026-11-30
**Objet vérifié :** 8 cards PNG (`cards/`), PDF impression `A-Lucerna-VOL7.pdf`
(13 534 255 o, 8 p., sha256 `0e4e373f8845306b7f6249ac052ff61d70ccb4ad4a0249866550a45dcd62743f`),
PDF web `2026-w50-pt-fr.web.pdf` (1 046 852 o, 8 p., sha256
`6aeedbe7197a6b3806c457e7062475eab96687987d0462295fffc77c982ae49b`),
8 SVG (`svg/`), `2026-w50-pt-fr.text.md` (40 951 o, sha256
`7f0e052d5ff9337fb9dbc2e8f58d98167d4df3846fafe746db486ea06f367217`),
`ABSTRACT.txt` (495 o, sha256 `e518c5d1c9b0c692b424ec7112ef564b72345ef3a1a71821f19776897f640e05`),
KIT du constructeur. Les quatre sha256 concordent avec le KIT — les fichiers
vérifiés sont ceux rendus à 16:55 UTC.
**Méthode :** lecture intégrale du texte extrait des 8 SVG (ordre du document, avec
coordonnées) + `pdftotext` des deux PDF ; conférence visuelle des 8 cards un à un ;
diff `core-pt` vs `pt-fr` (texte + `freeze.py diff`) ; vérification des dates avec
`date` (America/Sao_Paulo) ; les 150 réponses re-dérivées une à une à partir des
énoncés, du texte et des tableaux (lettres ET notes) ; ré-exécution indépendante
des outils (`gates.py`, `p8.py`, `occlusion_audit.py`, `freeze.py`).
Aucun fichier de l'édition n'a été modifié — seul ce rapport.

## Conclusion

**NON FINALISÉ — 2 problèmes (0 moyen + 2 mineurs).**
Le constructeur doit corriger, re-renderiser l'édition entière et soumettre à un
nouveau cycle complet de révision (SOP §8.4 : tout achat → corriger la source →
re-renderiser → nouveau cycle intégral ; zéro problème dans un cycle entier =
finalisé). Les deux problèmes portent sur la couche d'explication française, pas
sur le noyau portugais gelé.

## Résumé des vérifications qui passent

- **Numérotation :** 1–150 continue, sans manque ni répétition (`p8.py extract
  --total 150` = 150/150 ; `compare` vs noyau CLEAN, missing=[] extra=0
  keydiff=[]). Répartition : P1 1–10 · P2 11–28 · P3 29–46 · P4 47–64 ·
  P5 65–82 · P6 83–100 · P7 101–112 · P8 113–150.
- **Réponses :** les 150 re-vérifiées une à une contre énoncé, texte et tableaux —
  **toutes correctes, lettres et notes**. Deux points qui méritent d'être dits :
  - Les exercices d'appariement ont été vérifiés sur l'ordre imprimé des définitions
    dans le SVG (et non sur l'export `.text.md`, qui juxtapose mots et définitions
    dans l'ordre d'impression — voir « Remarque » ci-dessous) : P4, définitions
    imprimées a. os jogos… / b. a queda… / c. o troféu… / d. quem dirige… →
    52→b, 53→a, 54→d, 55→c ✓ ; P8, a. o salário extra… / b. o troféu… /
    c. a luz… / d. a queda… → 141→b, 142→a, 143→c, 144→d ✓. Les notes P8
    (« rebaixamento = a queda (b) », « taça = o troféu (b) »…) concordent avec
    les énoncés.
  - Forme énoncé/note (leçon Q75) : pour chaque exercice à trou, la forme demandée
    par l'énoncé et celle donnée par la note ont été comparées — ex. 36
    (« vamos ver a árvore ___ . » → infinitif « acender », note « acender » ✓),
    ex. 75 (« Os ___ fecham » → pluriel « portões », note « portão = … » au
    singulier comme vedette de dictionnaire, selon la convention du noyau ✓),
    ex. 103 (« Que dia ___ (ser) » → « é » ✓), ex. 137–140 (réécritures ✓).
    Aucune incohérence énoncé/note.
- **Gel du noyau :** `freeze.py diff` noyau vs édition — CJK ajoutés 3, tous U+3000
  (séparateurs de mobilier) ; 394 chaînes latines ajoutées, toutes de la couche
  d'explication française ; les chaînes retirées sont cette même couche en
  portugais + les deux lignes P5 citées dans l'achèvement m1. Aucune chaîne de
  contenu portugais gelée n'a été retirée ni modifiée. `freeze.py baseline`
  (reproduction du noyau) : **8/8 SVG byte-identiques** ; intégrité du noyau
  vérifiée avant et après (8 fichiers re-hashés, inchangés).
- **Texte impression = web :** `pdftotext` des deux PDF identique (diff 0 lignes) ;
  **48 649 octets** chacun ; couche de texte présente dans les deux ; web PDF
  1 046 852 o < 7 Mo ; 8 p. dans les deux ; pied « Page N sur 8 » en 8/8.
- **P8 police minimale :** **9,75 pt** mesurés (PyMuPDF, PDF web p. 8 ; min 9,75,
  max 34,5) — exactement le plancher SOP §1.1 (≥ 9,75).
- **Manchette P1 :** 34 caractères sans espace (≤ 56). **Texte modèle ex. 150 :**
  85 mots selon le critère déclaré du KIT (sans le tiret isolé ; 86 avec lui,
  84 sans lui et sans le « × ») — dans 80–100 dans tous les comptages
  (recompté indépendamment).
- **Dates et jours de semaine dans le corps :** tous conférés avec `date`
  (America/Sao_Paulo) — 28 nov sam · 29 nov dim · 30 nov lun · 2 déc mer ·
  3 déc jeu · 5 déc sam · 6 déc dim · 7 déc lun · 8 déc mar · 9 déc mer ·
  10 déc jeu · 11 déc ven · 12 déc sam · 13 déc dim · 15 déc mar · 16 déc mer ·
  17 déc jeu · 18 déc ven · 20 déc dim · 21 déc lun · 25 déc ven · 26 déc sam ·
  3 jan 2027 dim · 6 jan 2027 mer · 26 jan 2027 mar · 27 jan 2027 mer ·
  11 fév 2027 jeu. « Qui 10 — faltam 15 dias para o Natal » ✓ (10 → 25 déc =
  15 jours). La note 11 (« le 20 tombe un dimanche ») est vraie : 20 déc = dimanche.
- **Arithmétique du minimum :** 1.621 × 1,0493 × 1,023 = 1.740,04 → R$ 1.741 ✓ ;
  120/1.621 = 7,40 % ✓ (re-calculé).
- **Faits du noyau :** inchangés (gel vérifié) ; la vérification externe repose sur
  les rondes 1–2 du noyau (Libertadores, rodada 37, tableau, GP du Qatar, PLOA
  2027/PLN 24/2026, prix de la finale de la Coupe, réapplication de l'Enem,
  Fuvest, Unesp, 13 capitales, arbre de l'Ibirapuera, Sosa 52', première de
  « Vingadores: Doutor Destino », Réveillon, Encontro de Natal). Un fait
  resté non vérifié par le noyau a été vérifié dans cette ronde : le solstice
  d'été — **21 déc 2026, 20:50 UTC = 17h50 à São Paulo (UTC−3)** ✓
  (USNO / solarposition.org / starwalk.space) — « o verão começa na segunda,
  21, às 17h50 » est exact.
- **TO-FILL (7 items A–G, 12 marqueurs) :** tous présents verbatim, sans score,
  vainqueur ni date pré-écrits — P1 ×2, P4 ×6 (corps ×2 + tableau ×4),
  P5 ×4 ; comptés 12 dans le SVG et 12 dans chaque PDF.
- **P7 « FRASES DA SEMANA » :** 8/8 citations littérales des textes de cette
  édition, avec la bonne page (vérifiées phrase à phrase contre P1–P6).
- **Glossaires :** P2–P6, 5 items par page (25 total), tous les headwords
  apparaissent dans le texte ; les appariements 25–28, 52–55, 70–75, 97–100,
  141–144 sont corrects (voir ci-dessus).
- **Images :** 5/5 PD/CC0 avec légende et crédit ; coupes vérifiées visuellement
  (Honthorst sans coupe de visages ; Lusíadas 1572 ; bibliothèque ; Rua 25 de
  Março 1894). P8 : image + légende terminent avant la règle RÉPONSES.
- **ABSTRACT.txt :** une ligne en français, sans guillemets ASCII, 495 o, avec
  les thèmes réels de l'édition (finale de la Coupe, tetra, rodada 38,
  Fuvest/Unesp, 2e tranche du 13e, sapin de l'Ibirapuera, minimum R$ 1.741),
  « 150 exercices », « niveaux A2–B2 ». Aucun fait hors de l'édition.
- **Couche d'explication en français partout ailleurs :** bandeau, pied de page,
  ligne de page, consignes, glossaires, coin des lecteurs, corrigé — vérifiés
  page par page ; les questions « E você? » restent en portugais par règle
  (moitié question gelée + consigne traduite), le séparateur P8 reste PT
  (« — Página n — », précédent W49), les titres de sections d'exercices restent
  PT (structure gelée), le slogan « TODA SEMANA EM PORTUGUÊS » reste PT —
  tous conformes à la conception du fan-out.
- **Corrections de la ronde 1 du noyau (14/14) :** confirmées présentes dans le
  rendu fan-out (cadre P3 complet sur une ligne « árvore · vela · acender ·
  estreia · inventa · Natal » ; formule multiplicative du minimum P6 ;
  paires jour-date corrigées ; « aos 52 minutos, no segundo tempo » ;
  « empatar → empatou » ; « Da redação da Lucerna » ; « vamos ver a árvore » ;
  titres de section avec leurs items ; « Palmeiras, 74 pontos » dans OS NÚMEROS ;
  ex. 14 B simplifié ; « na pintura da página 3 » ; « coroa do Advento »
  introduite en P3 ; sections P8 renommées).
- **Sans politique internationale :** balayage du texte intégral — aucune mention
  de guerres, géopolitique, diplomatie ou politique partisane ; le GP d'Abou
  Dhabi n'entre que comme course. Sans anniversaire comme thème.
- **Promesses du VOL.6 (W49) :** toutes tenues (voir ronde 2 du noyau) ; le
  coin des lecteurs déclare honnêtement qu'aucune vraie lettre n'est arrivée
  et que la promesse passe au VOL.8.
- **Portes mécaniques (ré-exécution indépendante, sorties archivées en
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-fr-proof1/`) :**

| Porte | Résultat |
|---|---|
| `gates.py` (édition) | **17/17 PASS**, FAILURES: none (`gates-rerun.log`) |
| `p8.py extract --total 150` | **PASS** — noted set 150/150 (`p8-extract.log`) |
| `p8.py compare` (noyau vs édition) | **CLEAN** — missing=[] extra_count=0 keydiff=[] (`p8-compare.log`) |
| `tools/occlusion_audit.py svg --core <noyau>/svg` | **PASS** — selftest OK (6 classes déclenchées, contrôles propres silencieux), **0 drapeau** (noyau 0 ; NOUVEAU vs noyau 0) (`occlusion.log`) |
| `tools/freeze.py diff` | CJK ajoutés 3 (U+3000) ; latin ajouté 394, tout explicatif ; voir § ci-dessus (`freeze-diff.log`, `freeze-diff.json`) |
| `tools/freeze.py baseline` (noyau) | **8/8 SVG byte-identiques** ; noyau inchangé (`freeze-baseline.log`) |
| print vs web `pdftotext` | **48 649 octets chacun, diff 0** |
| P8 police minimale (PyMuPDF, web PDF p. 8) | **9,75 pt** (≥ 9,75, plancher SOP §1.1) |
| 150 questions | **150/150 vérifiées** une à une (lettres et notes) |

## Achats

### MINEUR

**m1 — P5 : l'encadré « OS JOVENS EM NÚMEROS » mélange portugais et français
— une ligne sur trois est restée en portugais.**
- Position : P5, encadré « OS JOVENS EM NÚMEROS » (colonne de droite).
- Évidence : le rendu montre trois lignes dans le même encadré —
  « A Fuvest tem cerca de 31,7 mil convocados para a 2ª fase. » (portugais),
  « L'Unesp compte 65 706 candidats pour 5 850 places. » (français),
  « La CCXP26 a eu lieu du jeudi 3 au dimanche 6. » (français).
  Le `freeze.py diff` confirme : les deux lignes PT de l'Unesp et de la CCXP26
  ont été retirées et remplacées par leurs versions françaises, tandis que la
  ligne de la Fuvest n'a pas été touchée. Les trois lignes sont le même type
  de contenu (un chiffre + une étiquette) ; rien ne justifie un traitement
  différent.
- Correction : traduire la première ligne en français, p. ex. « La Fuvest
  compte environ 31 700 candidats convoqués pour la 2e phase. » — ou, si
  l'encadré est censé être du contenu gelé, remettre les lignes 2–3 en
  portugais. Un traitement uniforme est requis dans les deux cas.

**m2 — Gloses françaises calquées mot à mot sur les paraphrases portugaises
(P3 Note + P1) ; consigne d'appariement peu idiomatique.**
- Position : P3, encadré « Note » (et notes P8 34–38, générées depuis le même
  glossaire) ; P1, glose « título » ; consignes P2/P4/P8 « Associez les paires ».
- Évidence : les gloses françaises traduisent littéralement les paraphrases
  portugaises du noyau au lieu d'être rédigées nativement en français :
  - « árvore — la plante décorée de Noël » (noyau : « a planta enfeitada de
    Natal ») — un sapin de 57 m n'est pas « une plante » ;
  - « vela — la lumière de l'Avent » (noyau : « a luz do Advento ») — « vela »
    est une bougie, pas « la lumière » ;
  - « acender — faire commencer la lumière » (noyau : « fazer a luz começar »)
    — formulation non idiomatique en français ;
  - « estreia — la première projection d'un film » ; « inventa — crée quelque
    chose de nouveau » — périphrases là où le mot direct existe ;
  - P1 : « título — le prix du vainqueur du championnat » (noyau : « o prêmio
    de quem vence o campeonato ») — « título » (titre de champion) n'est pas
    « le prix ».
  - Consigne : « Associez les paires » n'est pas la formulation courante pour
    un exercice d'appariement.
- Correction : gloses directes — « árvore — le sapin (de Noël) » ; « vela —
  la bougie (de l'Avent) » ; « acender — allumer » ; « estreia — la première
  (d'un film) » ; « inventa — invente » ; « título — le titre (de champion) » ;
  consigne « Reliez chaque mot à sa définition ». Les notes P8 34–38 reprenant
  les mêmes gloses, la correction du glossaire les corrige aussi.

## Remarque (pas un achat)

- **Export `.text.md` des exercices d'appariement :** l'export juxtapose chaque
  mot avec la définition située au même rang dans la liste imprimée (et non
  avec la définition que la lettre désigne) — p. ex. « 52. o rebaixamento — b.
  os jogos de uma semana do campeonato ». Lu tel quel, cela semble inversé ;
  l'ordre imprimé dans le SVG et les notes P8 prouvent que les clés sont
  correctes (voir § « Réponses »). Ne pas « corriger » l'export ni les clés
  sur cette seule base.

## Non vérifié de façon indépendante dans ce cycle

Les faits du noyau déjà couverts par les rondes 1–2 du noyau n'ont pas été
re-vérifiés de l'extérieur une seconde fois (détails du film « Amadeo »,
programmation jour par jour de la CCXP26, règle de l'IR du 13º, dates de
l'INSS, calendrier scolaire de SP, points Haas 31 × Audi 29, rencontres de la
rodada 38, arbre du Villa-Lobos, détails du Natal Iluminado) : le texte gelé
est byte-identique au noyau vérifié, donc ces items relèvent des rondes du
noyau. Une seule exception a été re-vérifiée ici (solstice, voir § ci-dessus).
Rien de ceci n'est un achat — c'est une limite déclarée de cette ronde.

## Registre de la révision

- Texte intégral extrait des 8 SVG (ordre du document, avec coordonnées) et
  des 2 PDF et lu en intégralité ; 8 cards vus un à un.
- Toutes les dates/tous les jours de semaine conférés avec `date` ;
  toutes les 150 réponses re-dérivées ; arithmétique du minimum et comptage
  du texte modèle re-calculés ; solstice vérifié en externe.
- Outils ré-exécutés par la correctrice (sortie du constructeur non
  réutilisée) ; sorties en
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-fr-proof1/`
  (`gates-rerun.log`, `p8-extract.log`, `p8-compare.log`, `occlusion.log`,
  `freeze-diff.log`, `freeze-diff.json`, `freeze-baseline.log`,
  `freeze-removed.txt`, `freeze-added-p1-p7.txt`, `freeze-added-p8.txt`,
  `svg-extract.txt`, `text-diff.txt`, `print.txt`, `web.txt`).
- Ressources : aucune re-renderisation faite par la correctrice (lecture +
  outils seulement) ; verrou de rendu non utilisé. Aucun code de construction
  modifié — seul ce rapport.
