# proofread-round1 (builder self-proofread) — 2026-w52-ja-pt

Date: 2026-12-14. Scope: full Portuguese explanation layer
(254 map entries / 495 replacements) checked string-by-string
against the Japanese target text and the core Chinese layer;
all 150 P8 answer notes vs keys and facts; furniture, band/box
titles, gloss pairs, clinic/frame/letter, type/instruction names;
dates/weekdays verified with `date -d` in Asia/Tokyo
(Dec 20 Sun, 22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun,
28 Mon, 31 Thu; Jan 2 Sat, 3 Sun, 4 Mon — all match the layer).
This is a self-proofread, not a FINAL certification; independent
proofread still required.

## Conclusion

No remaining defects found. 150 exercises, TO-FILL 5 preserved
verbatim in the same order/places, Japanese frozen (freeze
--strict-cjk added CJK = 0; p8 CLEAN, keydiff only the expected
Portuguese translation keys 137–140). All 8 cards viewed at full
size plus enlarged junction crops; no overflow, overlap, or
negative CJK↔Latin gap.

## Defect classes checked

- P1 trend-box footer full meaning: "Fontes e datas nos artigos;
  valores não exatos" (sources + dates + figures), fits the box
  (verified on card + crop; occlusion 0).
- Note 96 まで range noun kept: "Até abril de 2027, já se
  conhecem 4.144 subidas" (abril present).
- までに deadline inclusive everywhere: Q19 note "Envia o cartão
  até 27 de dezembro, inclusive"; P7 clinic "(até, inclusive)";
  P7 frame "até à data indicada, inclusive". Never bare
  "antes de".
- First time vs sequence: 紅白首次7组 "7 estreias no Kōhaku" (Q36,
  P3); 第22代 "o 22.º título de campeão" (Q4); 第95回 "95.ª
  edição" (Q52).
- Tense: Chiikawa "estreou em julho / estreou a 24 de julho"
  (past, correct); Bondoro "lançados em março de 2024 / saiu em
  março de 2024"; no past tense for the Dec 25 films in the
  Portuguese layer.
- em direto caliber: only for the M-1 live broadcast (Q5 "A final
  começa às 18:30, em direto"); Kōhaku note says "começa a ser
  transmitido às 19:20" (no live claim); ekiden live not claimed.
- Portuguese number format in the explanation layer: 12.663 /
  45.473 / 218.570 / 17.076 / 11.606 / 20,8% / 2,7 vezes /
  21,0975 km / 42,195 km / 19,38 mil milhões de ienes / 13,28
  milhões de espectadores / mais de 30 milhões / cerca de 560
  milhões / 10 milhões de ienes / 570 mil luzes / 4.144 /
  20.368. Answer keys stay in frozen core format (45,473 /
  20.8 / 21.0975); notes pair them explicitly, e.g. note 88
  "45,473 — 「嵐」: 45.473 votos", note 54 "21.0975 — Ekiden
  feminino: 21,0975 km", note 93 "20.8 — 「嵐」: 20,8%".
- Quotes: Japanese terms in the Portuguese layer use 「…」
  (「推し」, 「嵐」, 「までに」, 「言語化」); «…» only around
  Latin («Touch», «Rikuryū», «O meu kanji deste ano»); scan of
  text.md found no «+CJK. No ASCII double quotes.
- Box titles complete and fitting: boxtitle_check 0 DEFECT;
  e.g. "今週のフレーム　Estrutura semanal", "数字で見る今週
  A semana em cifras", "Frases da semana (citadas tal e qual)".
- CJK↔Latin gaps: enlarged crops of P1 trend footer and P7
  clinic show positive gaps at 「までに」 / 「だ」 / 「です」
  junctions; no ink overlap. Occlusion 0.
- Same-string consistency: one map entry per source string
  (254 unique olds); recurring furniture/instruction labels
  identical everywhere (completa / escolha múltipla / constrói
  uma frase / verdadeiro ou falso / traduz / escrita /
  relacionar). Note: instruction "relacionar" keeps the W51
  infinitive label; type name also "relacionar".
- Spelling register: European Portuguese forms used consistently
  in this edition (prémio, cerimónia, patinagem, secção, ecrã-free
  vocabulary, tu imperatives "Escreve… envia-as"); diacritics
  á é í ó ú ã õ ç verified on cards (Página, Exercícios, Japão,
  solstício, votação). Residual-Chinese scan of content sources:
  only Japanese 来週 remains. No double spaces in text.md.
- Kōhaku: Q31 note "42 grupos no total: 21 vermelhos + 21
  brancos; 2 especiais à parte"; key A = 42 unchanged.
- Glossed words occur in the article text on the same page;
  P7 gloss bridge wrap no longer splits 見上げる.
- TO-FILL 5 verbatim, same order; no invented facts.

## Fixes made during self-proofread (via map + re-apply from core)

1. P1 quiz instruction: U+3000 separator → full stop
   ("Lê a primeira página e escolhe. Respostas na página 8.").
2. P7 gloss bridge shortened ("冬至 solstício") so the wrap keeps
   見上げる intact.
3. Footer third U+3000 → em dash, freeze added-CJK 1 → 0.

## Gates

See WEEKLY-KIT.md: freeze baseline 8/8, freeze --strict-cjk
PASS (added CJK 0), p8 CLEAN keydiff [137,138,139,140],
occlusion 0, boxtitle 0, spill 0, head PASS, TO-FILL 5,
pdftotext print = web byte-identical (53,304 B), both PDFs
8 pages, JP faces only (no SC), web flate q80 diff 0.000076.
