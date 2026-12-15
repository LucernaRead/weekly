# Self-proofread round 1 — 2026-w52-nl-pt (builder, NOT FINAL)

Scope: full Portuguese explanation layer read from freeze-diff added
strings (458) + 8 cards viewed + registry/keys vs core. Dutch core
layer frozen (freeze diff removed set = Chinese explanation layer +
reflowed gloss fragments only; added CJK 9 = U+3000 separators).

Findings fixed this round (count-verified patches fix4/fix5, rebuilt,
all gates re-run):
1. P5 «ZO DOE JE MEE» items 1–4 and P6 fireworks box: missing space
   before parenthetical Portuguese gloss (Efteling(comprar…,
   Request(pedir…, Top 2000(cantar…, december(ver…,
   knalerwten(estrelinhas…)—, cakes(foguetes…)—). Spaced, dash spaced.
2. Keys 12/24 dropped the inclusive qualifier: «Férias de Natal até
   3 de jan.» → «…até 3 de jan. inclusive.» (core: tot en met
   zondag 3 januari). Shorten-drops-qualifier class.

Checked clean:
- kerstvakantie = férias de Natal throughout; no «feriado
  prolongado». feestdag = feriado only where core means public
  holiday.
- Qualifiers kept: entrada a partir das 16:00 (66), F1 à venda a
  partir dos 12 anos (90), sem bilhete da noite a 31 de dez. (81),
  proibição desde 1 de agosto (88/128), lojas fecham às 19:00 na
  véspera (15/21).
- Ordinals PT-PT: 23.ª vez, do 98.º para o 10.º; Câmara baixa
  (Tweede Kamer, 91), Senado (Eerste Kamer, 92/118).
- Band headers: Dutch titles frozen vs core, Portuguese subs native
  (Vida/Desporto/Jovens/A fundo/Língua/Teste e respostas…).
- Keys 137/138 Portuguese, stems 139/140 Portuguese with Dutch keys,
  150 Portuguese writing key — sanctioned keydiff [137,138] printed,
  [137,138,150] registry.
- ABSTRACT.txt: Portuguese, single line, 557 B, no ASCII double
  quotes; facts match issue (Glazen Huis 24 Dec, Top 2000 midnight,
  Jolene 98→10, gourmetten/kerststol, solstice, MD16, Thialf,
  Efteling, fireworks ban; A2–B2, 150 exercícios).
- Dates/weekdays date -d Europe/Amsterdam all match print.
- Cards P1–P8 viewed: no overflow/overlap, right edges clear of box
  frames (incl. P1 band sub, P6 chart note, P7 band sub).

Mechanical gates: run TOTAL 150 zero warnings; freeze added CJK 9
(U+3000 only); p8 CLEAN keydiff [137,138]; occlusion 0 flags NEW 0;
boxtitle 0 DEFECT; spill 0 SPILL; pdftotext print==web 52,184 B,
q80 text identical, render diff print 0.000083 / web 0.000140.

Verdict: builder self-check complete; independent proofread still
required. Not FINAL.
