# SYNC-LOG — 2026-w53-zh-tw-pt

Fan-out of FINAL core `core-zh-tw` (independent proofread round 4,
FINAL). Traditional Chinese core layer frozen verbatim; explanation
layer rewritten natively in European Portuguese. No
Simplified↔Traditional conversion; zh-cn edition not consulted.

## Conventions

- Reader addressed as "tu" (Percebeste?, E tu?, Põe o despertador,
  Consulta a tua sala, Como fazes as revisões?); instructions keep the
  W52 zh-tw-pt infinitives Completar / Relacionar.
- European Portuguese vocabulary: contagem decrescente (countdown),
  pequeno-almoço, bilhetes, equipa, ecrã, desporto, basquetebol,
  prémios, espetáculo, grátis, cronologia. No Brazilian forms
  (no equipe/esporte/tela/linha do tempo).
- Furniture after W52 zh-tw-pt (VOL.9→10) and W53 zh-tw-de/it:
  badge 繁體中文正文　葡萄牙語講解　Texto em chinês tradicional,
  notas em português; gloss prefix Notas｜; footer
  Lucerna　繁體中文週報 VOL.10　繁體中文正文　葡萄牙語講解 +
  Página {n} de 8; P8 separators — Página {n} —.
- Dates/times Portuguese style: 31 de dez., 1 de jan., às 20h27,
  19h, 6h28; numbers with dot thousands / comma decimals in the
  Portuguese layer (30.900 NT$, 4,745 por cento, 2,61 milhões,
  1,3 km). Chinese core numerals untouched.
- Qualifiers kept: cerca de / cerca das (about), no total
  (23 embarcações no total), locais recomendados, números oficiais,
  após publicação oficial, só se forem publicados (Mayday film
  figures), classificação segundo o anúncio oficial da liga.
- 本薪 = salário base; 基本工資 (old name) = «salário básico»;
  最低工資 = salário mínimo — three terms kept distinct.
- Caption credits translated (Foto: … — CC0 / Domínio público);
  proper names (Taipei 101, WinterFest, GSAT, Ultimate Song Chart,
  Mayday, TPBL, P. LEAGUE+) kept; Taipé / Nova Taipé exonyms.
- Excerpt for insert: copy verbatim from published donor
  zh-tw-de/zh-tw-it frontmatter (exercises 150):
  "12月31日星期四午夜，台北101放360秒煙火，香港維港放15分鐘。一個午夜，兩座城市用兩種煙火迎接2027年；倒數結束，台灣和香港一起放三天連假。"

## Method

Scratch map (259 literal pairs, 346 replacements) + apply_map.py
(two-phase, every count verified sequentially on in-memory copies,
abort writing nothing on mismatch; longest-first). Post-map fixes,
each count-asserted ×1: missed P8 note "Spring Festival tickets
Jan 4-5."; P7 heads shortened after HEAD TOO WIDE (Ano Novo /
Saída e exames); WinterFest rail head back to the proper name alone
(box-width overflow); P6 name gloss shortened by one line
(FLOW OVERFLOW by 1 px); "linha do tempo" → "cronologia".
Build sources edited only via exec Python scripts.
