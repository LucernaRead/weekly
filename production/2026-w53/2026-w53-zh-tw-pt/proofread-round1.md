# Proofread round 1 (builder self-check) — W53 zh-tw-pt VOL.10

Builder self-proofread only — NOT FINAL. A fresh independent round is
still required before insert (SOP §8.4). Nothing published.

## Scope read in full

- All 8 rendered cards viewed page by page: no overflow, overlap,
  footer intrusion or truncated Portuguese; images and credits as core
  (P2 sunrise file photo, P3 harbour archive c.1920, P4 1907
  basketball, P5/P8 notes, P7 books).
- Portuguese layer read against the English core gloss layer item by
  item (glosses, furniture, heads, captions/credits, exercise
  instructions, all 150 answer notes, ABSTRACT): no English residue
  beyond proper names; qualifiers preserved (cerca de, no total,
  recomendados, oficiais, após publicação oficial, só se forem
  publicados).
- Changed-source-line set vs core is identical to the published
  zh-tw-de fan-out, except the WinterFest rail head (proper name
  kept, as de) — explanation scope neither wider nor narrower.
- All 150 answers re-derived via registry + P8 print + core compare
  (150/150, keydiff []); arithmetic spot-checked against core
  (999−360=639, 13 min 14 s=794 s, 30.900−29.500=1.400,
  30.900−20.008=10.892, 106 min=1 h 46 min, 10−3=7,
  28 dez.→22 jan.=25 dias, 30 dez.→3 jan.=4, 31 dez.→3 jan.=3).
  Writing model 136 chars (120–180), unchanged.
- Weekdays re-verified with `date -d` (Asia/Taipei): 25 dez. Fri,
  28 dez. Mon, 30 dez. Wed, 31 dez. Thu, 1 jan. Fri, 2 jan. Sat,
  3 jan. Sun, 4 jan. Mon, 5 jan. Tue, 21 jan. Thu, 22 jan. Fri,
  24 jan. Sun, 4 fev. Thu, 10 fev. Wed, 25 fev. Thu, 27 mar. Sat —
  all as printed (quinta-feira countdown night included).
- TO-FILL: 24 printed markers, same dates/distribution as core
  (2026-12-27 ×6, 2027-01-01 ×8, 2027-01-03 ×10 in sources incl.
  comments ×2); nothing invented.

## Findings fixed during build (then whole issue re-rendered)

1. P8 answer note 128 missed by the map (colon variant in P2 only)
   — translated; residual-English grep then 0.
2. P7 heads too wide (452.6 / 474.2 px vs 422.5 column) — shortened
   to Ano Novo / Saída e exames (416.5 px).
3. WinterFest rail head 421.8 px vs 378.5 box inner width — back to
   proper name alone, as zh-tw-de.
4. P6 main flow overflow by 1 px — name gloss shortened one line;
   flow now ends y=835 (bottom 860).
5. Brazilianism "linha do tempo" — replaced with "cronologia";
   full rebuild + all gates re-run.

## Retained, with reason

- freeze.py diff --strict-cjk reports 36 added CJK chars, all
  葡萄牙語 furniture (8 footers + P1 badge) replacing 英文講解;
  removed CJK is only that furniture plus footer 第/版/共
  (→ Página N de 8). Same adjudication as W52 zh-tw-pt (36 chars)
  and W53 zh-tw-de. No core text added, removed or altered.
- style_check palette extras (#34483A, #4D72B4, #4F765D, #7898CD,
  #84A283, #D7B257, #EDD17F, #F1E8D4) are chart/moth colours,
  byte-identical set in core.
- Print PDF >1 MB on CJK font subsets, as core/W52.
- spill_sweep 157 OBSERVE, 0 SPILL: adjacent-column/box neighbours,
  same class as core (140) and zh-tw-de (147); adjudicated non-spill
  on the cards.
