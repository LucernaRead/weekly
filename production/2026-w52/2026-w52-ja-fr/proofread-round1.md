# Proofread round 1 (builder self-proofread) — W52 ja-fr VOL.9

Date: 2026-12-14. Builder self-proofread, NOT FINAL. Read in full:
SOP.md, brief-fanout-builder.md, core-ja WEEKLY-KIT (FINAL round 4),
W51 ja-fr KIT (furniture/type-name precedent). Core four SHA
recomputed at start and end, matching dispatch exactly; core never
modified.

## Method

- Copied core-ja sources + assets to the edition dir; translated the
  explanation layer SC→FR via map.json/apply_map.py in scratch
  (231 pairs, 473 replacements, two-phase count check, zero-count
  abort). Japanese core literals untouched; TO-FILL bridges (5)
  byte-identical.
- Read the full French layer in text.md and on all 8 rendered cards;
  checked all 150 keys against stems/articles (p8.py CLEAN,
  keydiff [137,138,139,140] = P8 E translation keys in French, as
  required); dates/weekdays verified with `date -d` Asia/Tokyo
  (Dec 14 Mon, 20 Sun, 22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat,
  27 Sun, 31 Thu; Jan 2 Sat, 3 Sun — all match the French notes).
- Semantic traps checked explicitly: までに = `au plus tard`
  (Q19/Q42-frame/Q96/Q132/Q145-147, P7 clinic + frame); first-time
  (7 débuts au Kōhaku, Q36/Q137-note); order (libre des femmes
  26 / des hommes 27; 42 groupes 21 rouges + 21 blancs, 2 numéros
  spéciaux en plus); reported figure kept reported (Bondoro
  `selon la presse`); selection priority not guarantee (Q58);
  品薄 = stock faible (not rupture); 優勝 glossed `la victoire`;
  sentence-building notes show the Japanese originals and do not
  copy the core's inaccurate 主语＋宾语 labels (Thème は + nom +
  です; Lieu で + sujet + verbe; Sujet + temps + ゆず湯に + verbe).

## Issues found and fixed during build (fix1.py, scratch)

1. occlusion LINEX: P1 word-of-week French note wrapped to a second
   line crossing the y=1884 rule. Shortened to
   `Repêchage : une deuxième chance.`
2. boxtitle DEFECT ×3: `La semaine en chiffres` (+28.5 px),
   `Clinique des erreurs` (+9.5 px), `Structure de la semaine`
   (+45.8 px) overran their boxes. Shortened to `En chiffres`,
   `Erreurs à éviter`, `Modèle de phrase`.
After fixes: occlusion 0 flags / NEW 0; boxtitle 0 DEFECT;
spill 0 SPILL; run.py TOTAL 150 zero warnings; freeze baseline 8/8.

## Gates (final artifacts)

- freeze diff --strict-cjk: added CJK 62, all adjudicated
  (7 × U+3000 furniture + 55 Japanese kana/kanji quoted in original
  form in French P8 notes); zero Simplified Chinese added.
- p8.py compare CLEAN 150/150, keydiff [137,138,139,140].
- pdftotext print = web byte-identical 53,421 B; 8 pages both;
  pdffonts JP + Newsreader + UnifrakturMaguntia only, no SC.
- Web flate q80 render diff mean 0.000076 / max 0.000213 (≤0.0005).
- P8 answer max baseline y=2530.35, min font 13.3 px.
- ja-core-checks: kinsoku 0, golden PHRASE=1 ×8, TO-FILL=5,
  VOL.9=10, VOL.8=0.
- 8 cards viewed full-size + enlarged junction crops (P1 gloss,
  P7 error clinic, P8 answers): no overlap, no space collapse at
  CJK↔Latin junctions, no footer intrusion.

## Verdict

Zero remaining issues in this self-proofread round. Not
self-certified FINAL — independent proofread required (SOP §8).
No insert/commit/push performed.
