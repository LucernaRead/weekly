# Relecture indépendante — tour 2 — 2026-w50-pt-fr

- **Édition :** 2026-w50-pt-fr (cible portugais, lecteur français, VOL.7, semaine 2026-12-07 – 2026-12-13)
- **Relecteur :** relecteur indépendant du tour 2 (dépêché par le coordinateur de reprise W50, attempt 4)
- **Date de la relecture :** 2026-11-30 (tour achevé dans la nuit UTC)
- **Objet :** re-render de fix1 (terminé 2026-11-30 23:21 UTC), après le tour 1 (`proofread-round1.md`, 2 problèmes mineurs m1/m2, 0 moyen) et leur correction par fix1
- **Référence :** SOP §8 (relecture en perspective de doute, sur le produit rendu) ; SOP locale, commit 1462daca, 323 lignes (git fetch en panne, tunnel coupé — la SOP locale fait foi)
- **Principe :** aucune modification des fichiers de l'édition, aucune re-renderisation, aucun verrou pris. Toutes les vérifications ci-dessous ont été refaites par le relecteur du tour 2 ; rien n'est repris du KIT ni du journal de fix1 sans re-contrôle.

## Conclusion : FINALISÉ — zéro problème

Un tour complet de relecture (SOP §8.4 : un tour entier sans aucun problème est requis pour la finalisation) s'est achevé avec **0 problème majeur, 0 moyen, 0 mineur**. L'édition est finalisée.

## Produits vérifiés (empreintes confirmées, identiques au brief)

| Produit | Taille | SHA256 |
|---|---|---|
| Print PDF `A-Lucerna-VOL7.pdf` | 13 534 102 o | `cfa9a2687dd15ca5a7624a6785901eeb90b4b8e442d7282d7da8a8a1623f75b1` |
| Web PDF `2026-w50-pt-fr.web.pdf` | 1 046 696 o (< 7 Mo) | `ea2039efde812bbc4a8ca327246b5b0396f17d16476818b8170c5d54d8391d99` |
| `.text.md` | 40 830 o, 1 037 lignes | `f03ab101df038998ebe35debed25bf6c7c59f957584d4dd9a5ac6bdf0b80bb9b` |
| `ABSTRACT.txt` | 495 o | `e518c5d1c9b0c692b424ec7112ef564b72345ef3a1a71821f19776897f640e05` |

Les deux PDF ont 8 pages chacun. Le texte `ABSTRACT.txt` est en français, sur une ligne, sans guillemets ASCII (0 occurrence), et énumère les vrais sujets du numéro (finale de la Coupe du Brésil Grêmio × Palmeiras le dimanche 6 décembre, 4ᵉ titre de Palmeiras en Libertadores, 38ᵉ journée du Brasileirão, 2ᵉ phase Fuvest/Unesp, 2ᵉ tranche du 13ᵉ mois, sapin d'Ibirapuera, salaire minimum prévu 2027 de 1 741 R$) avec « textes en portugais, explications en français, niveaux A2–B2, 150 exercices ».

## 1. Vérification de fix1 (sur le produit rendu)

### m1 — P5 « OS JOVENS EM NÚMEROS » : confirmé

Les trois lignes de l'encadré sont en portugais, mot pour mot, conformément à la décision du coordinateur (18:33 : l'encadré est du contenu gelé, on restaure le portugais, on ne traduit pas) :

- « A Fuvest tem cerca de 31,7 mil convocados para a 2ª fase. »
- « A Unesp tem 65.706 candidatos para 5.850 vagas. »
- « A CCXP26 foi de quinta, 3, a domingo, 6. »

Les versions françaises n'apparaissent que dans les notes de la P8 : Q67 (« L'Unesp compte 65 706 candidats pour 5 850 places. ») et Q68 (« La CCXP26 a eu lieu du jeudi 3 au dimanche 6. »), plus la note Q82. Zéro occurrence de « La Fuvest / L'Unesp / La CCXP26 » ailleurs dans les 8 SVG.

### m2 — Gloses françaises : confirmé

- P3 Note : « árvore — le sapin (de Noël) · vela — la bougie · acender — allumer · estreia — la première · inventa — invente. »
- P1 : « título — le titre »
- P8, notes 34–38 : nouvelles gloses françaises présentes.
- Zéro résidu des anciens calques dans les 8 SVG : « la plante décorée », « la lumière de l'Avent », « faire commencer », « le prix du vainqueur », « Associez les paires » — 0 occurrence partout.

### m2 — Consigne repliée sur deux lignes : confirmé aux trois endroits

« Reliez chaque mot à sa / définition » se replie bien sur deux lignes, sans débordement ni contact avec le texte voisin :

- P2 (x=1635.5, y=1975/1999)
- P4 (x=734.5, y=1770/1794)
- P8 (x=1185.0, y=776.7/800.7)

Vérifié visuellement sur les 8 cartes et par les portes mécaniques (gates 17/17, occlusion 0 — voir §2). C'est le défaut introduit par le premier rendu de fix1 (21:17 : gates 16/17 FAIL + occlusion 2 TEXTX) ; il est clos par la re-renderisation.

## 2. Portes mécaniques — toutes re-exécutées par le relecteur du tour 2

Journaux dans `hidden_files/w50/scratch-pt-fr-proof2/` (`gates-rerun.log`, `p8-extract.log` + `.json`, `p8-compare.log` + `.json`, `occlusion.log`, `freeze-diff.log` + `.json`, `freeze-baseline.log`, `svg-extract.txt`, `print.txt`, `web.txt`, `freeze-removed.txt`).

| Porte | Résultat |
|---|---|
| `gates.py` (édition) | **17/17 PASS**, FAILURES: none |
| `p8.py extract --total 150` | **150/150** notées |
| `p8.py compare` (core vs édition) | **CLEAN** — missing=[], extra_count=0, keydiff=[] |
| `occlusion_audit.py` | selftest OK (les 6 classes plantées déclenchent, contrôles propres silencieux) ; **0 flag** (core 0 ; NEW vs core 0) |
| `freeze.py diff` | CJK ajoutés 3, tous U+3000 (séparateurs de mobilier) ; latin ajoutés 389 (conforme au +3 de fix1 vs tour 1 = seconde ligne de la consigne repliée sur P2/P4/P8). Par page : P1 +18/−15, P2 +29/−28, P3 +28/−30, P4 +30/−28, P5 +30/−30, P6 +23/−23, P7 +43/−41, P8 +192/−180 |
| `freeze.py baseline` (reproduction du core) | **8/8 SVG byte-identiques** ; SVG du core inchangés avant/après |
| Couche texte print vs web (`pdftotext`) | **48 494 o chacun, diff 0** ; couche texte présente dans les deux |
| P8, taille minimale de police (PyMuPDF, web PDF p. 8) | **9,75 pt** (391 spans ; max 34,5) — exactement le plancher de la SOP §1.1 |
| TO-FILL | **12** marqueurs dans les SVG (P1 ×2, P4 ×6, P5 ×4), mot pour mot, sans scores/gagnants/dates pré-remplis |
| Core intact | empreintes print/web/text et des 8 SVG du core identiques à celles du KIT ; core non touché |

## 3. Lecture intégrale du contenu — zéro nouveau problème

- **Texte intégral lu :** l'extraction complète des SVG (1 844 lignes, 8 pages, avec coordonnées) et l'intégralité de `.text.md` (1 037 lignes). `.text.md` correspond au rendu ; son annexe Réponses liste 150/150, cohérente avec les notes P8. Artefact d'export connu (déjà noté au tour 1, non un défaut) : `.text.md` juxtapose les mots des exercices d'association avec les définitions de même rang (ex. « 52. o rebaixamento — b. os jogos… ») ; l'ordre imprimé des SVG et les notes P8 prouvent les clés correctes (52→b, 53→a, 54→d, 55→c ; 141→b, 142→a, 143→c, 144→d).
- **150 questions re-dérivées une par une** (énoncé + texte + tableaux, lettres et notes, y compris la cohérence énoncé/note, piège de type Q75) : toutes les 150 correctes. Points vérifiés : Q1 « quarta » (4 titres 1999/2020/2021/2026) ; Q36 infinitif « acender » ; Q75 pluriel « portões », note donnant le lemme singulier « portão » (convention du core, déjà notée au tour 1) ; Q76 « começará » ; Q103 « é » ; Q137–140 réécritures ; Q148 réponse A (798) — la prémisse (billets R$189–798) vient de l'énoncé/dialogue lui-même, et a été vérifiée en externe (voir §4).
- **Notes P8 toutes en français**, vérifiées note par note, y compris les 8 items sujets aux fuites dans l'édition sœur pt-zh/pt-ko : Q20 (« cai — cair, présent, forme ele: cai »), Q36 (« acender = allumer »), Q40 (« acendeu — acender, passé, forme ela: acendeu »), Q41 (« abriu »), Q43 (« acendeu »), Q74 (« chamada = la liste des admis »), Q76 (« começará — commencer, futur: começará »), Q95 (« acompanha — acompanhar, présent: acompanha »). Aucun portugais dans aucune note P8, sauf les mots-titres et formes-réponses cités, ce qui est le design.
- **Audit indépendant de la liste freeze-removed** (sans faire confiance à l'adjudicate2 de fix1) : les 316 chaînes retirées ont été lues une par une. Toutes sont du portugais de la couche explication uniquement : mobilier (« SEMANÁRIO PORTUGUÊS », « Página N de 8 », « TEXTOS/EXPLICAÇÕES EM PORTUGUÊS »), consignes (« Complete », « Ligue a palavra à definição », « Leia o texto… »), gloses PT (P1 título, notes P3/P4/P5/P6) et les notes PT de la P8 (les 150 remplacées par leurs versions françaises). Aucun contenu gelé du core retiré. Les lignes de l'encadré P5 n'ont pas été retirées, à juste titre. Les moitiés de questions « E você? » restent en portugais mot pour mot, seule la queue de consigne étant traduite (règle de fan-out). La définition P8 « c. a luz que se acende no Advento » reste dans l'édition comme texte du core ; seule sa glose de note a changé.
- **Dates et jours de semaine** : tous vérifiés avec `date` en America/Sao_Paulo — 28 nov sam, 29 nov dim, 30 nov lun, 2 déc mer, 3 déc jeu, 5 déc sam, 6 déc dim, 7 déc lun, 8 déc mar, 9 déc mer, 10 déc jeu, 11 déc ven, 12 déc sam, 13 déc dim, 15 déc mar, 16 déc mer, 17 déc jeu, 18 déc ven, 20 déc dim, 21 déc lun, 25 déc ven, 26 déc sam, 3 jan 2027 dim, 6 jan 2027 mer, 26 jan 2027 mar, 27 jan 2027 mer, 11 fév 2027 jeu. « Qui 10 — faltam 15 dias para o Natal » ✓ (10 → 25 déc = 15 jours) ; note Q11 « le 20 tombe un dimanche » ✓.
- **Arithmétique re-vérifiée** : 1.621 × 1,0493 × 1,023 = 1.740,04 → R$ 1.741 ✓ ; 120/1.621 = 7,40 % ✓. Texte modèle Q150 : 85 mots selon le comptage déclaré du KIT (86 avec le tiret isolé, 84 sans tiret ni « × ») — dans la fourchette 80–100.
- **P7 « FRASES DA SEMANA »** : 8/8 citations littérales de ce numéro, avec les bonnes étiquettes de page (vérifiées phrase par phrase contre P1–P6).
- **Glossaires** : 5 items par page P2–P6 (25 au total) ; tous les mots-titres figurent dans le texte.
- **Images** : 5/5 PD/CC0 avec légendes et crédits (P1 Mané Garrincha/Luis Dantas ; P3 Honthorst ; P5 bibliothèque/Gary Todd CC0 ; P7 Lusíadas 1572 ; P8 Rua 25 de Março/Antonio Ferrigno 1894). Aucun problème de recadrage de visage.
- **Politique internationale** : balayage complet du texte — 0 occurrence (guerre, Ukraine, Russie, Venezuela, géopolitique, etc.). Pas d'anniversaire comme thème. Le coin des lecteurs P7 déclare honnêtement qu'aucune vraie lettre n'est arrivée et reporte la promesse au VOL.8. Promesses du VOL.6 honorées (par les tours du core). Titre 34 caractères hors espaces (≤ 56). P1 « A SEMANA, DIA A DIA » et références croisées cohérentes (ex. « Sex 11 — o último dia das provas da Fuvest » = dernier jour des épreuves spécifiques du 8–11 déc).
- **Contrôle visuel des 8 cartes** (PNG p1–p8, chacune regardée) : aucun débordement, chevauchement, intrusion de pied de page, franchissement de cadre. Les consignes P2/P4/P8 se replient dans leur colonne sans toucher le texte voisin ni les items en dessous. Encadré numérique P5 tout en portugais. Bloc de réponses P8 tient au-dessus du pied de page.

## 4. Vérification externe des faits (recherche web, 2026-11-30)

Sources nommées ; toutes confirmées contre des sources en direct :

- **Fuvest 2027** : 2ᵉ phase 6–7 déc 2026 ; 31 682 convoqués (« 31,7 mil » ✓) ; jour 1 : 10 questions discursives de portugais + rédaction ; jour 2 : 12 questions spécifiques ; portails 12h–13h, 4h par jour ; épreuves spécifiques 8–11 déc ; 1ʳᵉ liste 26 jan 2027 ; 1ʳᵉ phase 1ᵉʳ nov 2026 avec **80** questions à choix multiple (réduites de 90 — le « 80 questões » du journal est correct) ; Fortaleza ville d'épreuve pour la première fois ; lieux publiés le 20 nov. (Sources : communiqués Fuvest / presse brésilienne.)
- **Unesp 2027** : 65 706 candidats pour 5 850 places ; résultat 1ʳᵉ phase + lieux de la 2ᵉ phase le 7 déc ; 2ᵉ phase 13–14 déc, 36 discursives + rédaction, mêmes 35 villes ; résultat final 27 jan 2027.
- **CCXP26** : 3–6 déc 2026, São Paulo Expo ; Elijah Wood 3–4 déc ; panel 25 ans du Seigneur des Anneaux ven 4 déc ; Stallone + Samuel L. Jackson sam 5 déc (Paramount+) ; panel Marta / Coupe du monde féminine dim 6 déc ; samedi complet.
- **Salaire minimum 2027** : R$ 1 741 dans la PLOA 2027 (PLN 24/2026), envoyée au Congrès le 31 août 2026 ; 1621 × 1,0493 × 1,023 = 1740,04 → 1741 ; INPC 4,93 %, gain réel 2,3 % (PIB 2025), +7,4 % ; valeur officielle par décret en décembre ; INPC de novembre dernier apport. Le journal le présente à juste titre comme une prévision, non un fait.
- **Finale de la Libertadores** : Palmeiras 1–0 Estudiantes, 28 nov 2026, Estadio Centenario, Montevideo, Sosa 52' (17h locale), 4ᵉ titre après 1999/2020/2021.
- **GP du Qatar, 29 nov 2026** : Antonelli (Mercedes) vainqueur, déjà champion du monde ; Bortoleto (Audi) 10ᵉ — confirme la prémisse de Q64 « em 10º no Catar » et Q63 ; Câmara (Haas) 16ᵉ ; GP d'Abou Dhabi le 6 déc, finale de la saison.
- **Spotify Wrapped 2026** : aucune date officielle annoncée au 30 nov 2026 (Spotify a seulement dit « drops soon » le 30 nov) ; les cinq derniers lancements (2021–2025) tous des mercredis entre le 29 nov et le 4 déc (1ᵉʳ déc 2021, 30 nov 2022, 29 nov 2023, 4 déc 2024, 3 déc 2025) ; mer 2 déc 2026 est la prédiction de la presse, explicitement étiquetée comme un pari dans le journal (« é aposta, não anúncio ») ; comptage du 1ᵉʳ jan à mi-novembre, date limite non divulguée officiellement.
- **13ᵉ mois / IR** : Lei 15.270/2025 — 13ᵉ jusqu'à R$ 5 000 : zéro retenue d'IR « em regra » (réducteur jusqu'à R$ 312,89) ; réduction partielle R$ 5 000,01–7 350 ; INSS toujours dû (7,5 %–14 %) ; 1ʳᵉ tranche due le 30 nov, 2ᵉ le 18 déc 2026 car l'échéance légale du 20 déc tombe un dimanche.
- **Finale de la Coupe du Brésil** : Grêmio × Palmeiras, dim 6 déc, Mané Garrincha, match unique ; billets R$ 189 à R$ 798 (vente dès le 23 nov, Bilheteria Digital, reconnaissance faciale) — confirme la prémisse de Q148 et la réponse A (798). **Heure :** le journal indique 16h partout (P1, P4, tableau P5) ; la CBF a confirmé 16h le 23 nov — l'annonce initiale de 17h avait été corrigée. Le 16h du journal correspond à l'heure officielle confirmée. (Sources : OneFootball / CBF, Remessa Online, brasileirao.com.br.)
- **Brasileirão** : Flamengo champion (10ᵉ titre), 81 points ; Palmeiras 2ᵉ, 74 points ; Coritiba 2–2 Flamengo, 37ᵉ journée, 29 nov, Couto Pereira ; remise du trophée le 2 déc au Maracanã contre la Chapecoense. (Sources : GF Esporte, Agência CH, Vavel.)
- **Enem reaplicação** : 15–16 déc 2026 (mar/mer) ; résultats des demandes publiés par l'Inep le 27 nov. (Sources : Inep / Agência Brasil.)
- **Cinéma, 17 déc 2026** : « Vingadores: Doutor Destino » et « Duna: Parte Três » sortent le même jour au Brésil (17 déc ; 18 déc aux États-Unis) — confirme la rubrique « A PRÓXIMA SEMANA » de P7. (Sources : AdoroCinema, Omelete.)
- **Solstice d'été** : déjà vérifié en externe au tour 1 (21 déc 2026, 20:50 UTC = 17h50 São Paulo) ; le journal indique « segunda, 21, às 17h50 » ✓.

## 5. Nouveaux problèmes trouvés au tour 2

Aucun.

| Gravité | Nombre |
|---|---|
| Majeur | 0 |
| Moyen | 0 |
| Mineur | 0 |

## 6. Non re-vérifié en externe à ce tour

Ces points reposent sur les tours 1–2 du core ; le core est byte-identique au core vérifié (voir §2) :

- GP d'Abou Dhabi le 6 déc à 10h Brasília (date de la finale confirmée via la couverture du Qatar ; 10h = créneau standard 17h locale) ; qualifications le 5 déc à 11h.
- Unesp Médecine : places élargies 90 → 105.
- Honthorst, « A Adoração do Menino » (1619–1620) ; Lusíadas 1572 ; Ferrigno 1894 (faits standard d'histoire de l'art).
- Liste des 13 capitales du feriado de Nossa Senhora da Conceição (13 noms comptés : Aracaju, Belo Horizonte, Boa Vista, Belém, Cuiabá, João Pessoa, Macapá, Maceió, Manaus, Recife, Salvador, São Luís, Teresina).
- Hauteurs des arbres 57 m (Ibirapuera) / 55 m (Villa-Lobos) / 23 m (Viaduto do Chá) ; détails du film « Amadeo » ; dates du Natal Iluminado ; Réveillon 13 scènes / 70+ attractions.
- Pourcentages du modèle de relégation (étiquetés comme projections de modèle, non comme faits, dans le texte) ; Haas 31 × Audi 29.

## 7. Traçabilité

- Tour 1 : `proofread-round1.md` (m1, m2) ; fix1 : `hidden_files/w50/scratch-pt-fr-fix1/FIX1-LOG.md` ; KIT : `WEEKLY-KIT.md` — tous lus intégralement avant la relecture.
- Journaux du tour 2 : `hidden_files/w50/scratch-pt-fr-proof2/` (`gates-rerun.log`, `p8-extract.log/.json`, `p8-compare.log/.json`, `occlusion.log`, `freeze-diff.log/.json`, `freeze-baseline.log`, `svg-extract.txt`, `print.txt`, `web.txt`, `freeze-removed.txt`, `proof2-progress.log`).
- Aucun fichier de l'édition modifié ; aucune re-renderisation ; aucun verrou ; pas d'insert/commit/push/Discord.
