# Proofread round 1 — 2026-w51-fr-ja (build r4)

**Verdict: FINAL — 0 issues.**

Self-proofread on the final r4 rendered product (2026-12-10 ~03:40–04:00 UTC):
8 cards at full resolution, the P8 keys block at 2×, the P1 mot_gloss and P4
head_chiffres fix sites cropped, the `.text.md` export, and the web PDF text
layer. All 8 pages read in full; every Japanese string on every page checked
against the French source and the core.

## Pages checked

- **P1**: masthead, band, kicker, badge, headline, gloss boxes, LE MOT DE LA
  SEMAINE, LE BUDGET EN TROIS PHRASES, EN BREF, QUIZ ÉCLAIR, footer, page
  line. The mot_gloss fix (gap +16) verified by crop: the rule is clearly
  above 「予算のように、クリスマス前に。」 with space. Head 「予算」 fits.
- **P2**: dates table (7 days, weekday + note each), exercises 11–25, gloss
  boxes, LE SAVIEZ-VOUS ?, ET VOUS ?, Bouisset image + caption. Clean.
- **P3**: culture article, LES MOTS DE LA FÊTE, ZOOM, DATES À RETENIR, POUR
  OU CONTRE ?, À VOUS ! 「正しい？　間違い？」 verified by crop (small-scale
  read had looked like 「間違えい？」 — source and crop both confirm
  「間違い？」). Clean.
- **P4**: sport article, LES CHIFFRES DU SPORT head fits (crop verified, no
  gloss), MICRO-DRILLS, LES MOTS DU SPORT, commentator phrases, À SUIVRE.
  Clean.
- **P5**: Star Academy article, gloss box 「éliminé : 去らなければならない」
  verified in source (small-scale read had looked like 「ならい」 — source
  confirms 「ならない」). TV words, ACHETER MALIN, cinema, débat. Clean.
- **P6**: budget deep dive, LE CALENDRIER, chart_note 「12月9日の上院採決と
  12月17日の決定はあとで埋めます」 verified in source (small-scale read had
  looked like 「上院決決」 — source confirms 「上院採決」); this is a core-fr
  item, carried identically by fr-en and fr-it, filled after 2026-12-20 —
  not a defect. Comparison, micro-drills, opinion phrases, subjunctive.
  Clean.
- **P7**: grammar points (passé composé, futur simple, superlatif, futur de
  prévision, il est prévu que + subjonctif, si + conditionnel), BOÎTE À
  OUTILS, phrases of the week, error clinic, reader letters, next week.
  Clean.
- **P8**: sections A–H, MODÈLE, RÉPONSES keys block read at 2× in full.
  All 5 kinsoku fix sites verified visually: #58 「4-3（」 now breaks with
  「（」 at line start; #87, #114, #128, #134 likewise clean; #150 intact
  （自由問題 – 配点は作文の枠内に、モデルは隣の枠にあります）.
  No line ends with 「（」. Clean.

## Text layer / export

- `.text.md`: 53,506 bytes, 550 entries, 150 exercises, answers 1–150 all
  present, item 150 intact, no TO-FILL / 2026-w51 / W51 / TODO, badge +
  footer present.
- Web PDF text layer byte-identical to print (54,006 bytes each).
- `checks.py`: PASS (8 golden sentences at core counts, badge 1, footer 8,
  forbidden 0, page lines 1 each).

## Gates (all on build r4)

- `run.py`: rc=0, TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE.
- `freeze.py baseline`: 8/8 SVGs byte-identical.
- `freeze.py diff` vs core-fr: added CJK 3,736 chars (the Japanese layer),
  added Latin 278 strings adjudicated as French terms/fragments from that
  layer; 0 real leaks.
- `p8.py extract --total 150`: 121/150 printed notes (design value).
  `p8.py compare`: CLEAN (missing=[], extra_count=0).
- `occlusion_audit.py`: 0 flags (selftest 6 classes all fired).
- `three_way_check.py`: THREE_WAY PASS (registry vs core 149/150, only #150
  translated label; registry vs printed keys 150/150 parsed, 149/150 exact,
  only #150 short label; key-in-article 150 checked, 0 missing; ex. 71
  `Dune` unchanged).
- Japanese fonts (print + web PDFs): 24 JP faces, 0 SC/KR/TC faces.
- Kinsoku sweep: 0 violations on 1,678 visual lines (8 pages).
- Simplified-only character scan: 0 leftovers (2,413-char
  OpenCC-s2t + not-JIS set; cross-check with the pt-zhtw 245-char set gave
  11 hits, all valid Japanese shinjitai — 万 会 体 内 参 国 学 当 断 来 点 —
  false positives for a JA edition).
- Web PDF r4: 853,940 B; 7/7 images DCTDecode, 0 Flate; render diff (PyMuPDF
  100 dpi, MAE) worst 0.000206 ≤ 0.0005; P8 min font 11.25 pt print and web;
  8 pages; < 7 MB.

## Known core items (not defects)

- `chart_note` (P6): the Senate vote of 9 December and the decision of
  17 December "will be filled in later" — core-fr item, one of the 9
  TO-FILL items, filled after 2026-12-20. Same in fr-en and fr-it.
- P7 reader-letters note: no reader letters had arrived at print time; the
  text is the editors' example — core item, standard.

## Fix record (build r1 → r4)

- r1: 1 HEAD TOO WIDE (P1-budget head gloss too long) → gloss shortened to
  「予算」, size 23 → 20.
- r3: 2 occlusion flags → P1 gloss gap +10 → +16; P4 head_chiffres gloss
  dropped (French only).
- r4: 5 kinsoku violations in P8 keys → in-map lengthen/shorten fixes
  (n_micro4b +戦, n_chart6 +大統領選, n_cloze5 +す, n_read3 ために→為に,
  n_d4 drop では). All verified simulation-first, then by the real rebuild
  + sweep + visual check.
