# Self-proofread round 1 — W52 zh-tw-pt (builder, not FINAL)

Full read of every Portuguese explanation string (351 Latin strings
extracted from sources), all 8 cards viewed page by page, dates
verified with `date -d` Asia/Taipei (20 Sun, 22 Tue, 24 Thu, 25 Fri,
26 Sat, 27 Sun, 31 Thu, 1 Jan Fri, 3 Jan Sun).

## Findings fixed during build

1. P3 flow overflow (2573 > 2560): P3 glosses/notes shortened;
   flow ends 2324, matching core/es.
2. P7 HEAD TOO WIDE x2: B1 head `Bilhetes/prova` (covers 訂票+考試,
   414.4px ≤ 422.5 column), B2 `Dois vocabulários` (400.5px).
3. Semantic sweep (family defect classes + zh-tw-it round-2 list):
   - 連假 = três dias de folga seguidos / dias de folga, never
     feriados/festa for the weekend; 公眾假期 = feriado oficial.
   - ABSTRACT: Hong Kong = Natal (25) + primeiro domingo depois
     do Natal (27), not Boxing Day / dia seguinte.
   - Deadlines inclusive with both times: até às 17h do dia 23
     (T-Cat) e até às 17h do dia 22 (7-ELEVEN); NT$ glossed as
     dólares taiwaneses at first mention.
   - Cold: mínimas podem descer até perto dos 14 graus (modal +
     下探 kept); winter outlook normal a mais quente do que a
     média (both P2 rail and P6 note).
   - 故宮博物院 = Museu do Palácio in full everywhere.
   - Santa/WinterFest to 1h30 na noite de 24 para 25 de dez.
   - 八強 = oito equipas apuradas; HBL girls 27 Dec =
     encerramento do HBL feminino, not final.
   - Exams span solstice + Christmas Eve in gloss.
   - Answer 66 scope in full: primeiro cantor solo japonês a dar
     um concerto a solo no Taipei Dome.
   - 訂票戰 = enfrenta duas vagas; 加班車 = comboios adicionais
     da folga; 28 = adicionais para a saída após a contagem
     decrescente (not noturnos); 台鐵 = ferrovias convencionais
     de Taiwan (TRA) vs comboio de alta velocidade (no TGV).
   - 自由座 = lugar não numerado / sem assento marcado (no clash
     with 免費座位 wrong option).
   - Notes not weakened: reservas desde 26 de nov. às 00h00;
     907 comboios em cinco dias.
   - 聖誕大餐 = banquete/ceia (not almoço); Dune title + Taiwan/
     Hong Kong contrast kept; 福袋 = sacos da sorte included;
     marathon limit 9.000 at 6h30 vs half 19.000 at 7h00.
   - Portuguese number formats: 9.000, 4,8 milhões, 356.738 km,
     6h30/9h28/4h50/17h/1h30, 1.º de jan.; page refs p. 1–p. 6.
   - Photo credits in Portuguese (autor desconhecido — domínio
     público etc.); fact-box labels and box titles complete in
     text.md (46 titles, boxtitle 0).
4. pdftotext -layout print vs web differed by one masthead space;
   shortening the two P1 glosses flipped the layout grid back —
   single-page test identical, full PDFs re-rendered and rechecked.

## Gates (final build)

- run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE.
- checks.py PASS (8 quotes 2x, SIMP_ONLY_HITS [], chart geometry).
- freeze baseline 8/8 core SVGs byte-identical; freeze diff
  --strict-cjk: added CJK only 葡萄牙語 furniture (36 chars:
  badge P1 x2, footer P1–P8), same adjudication as W51/es.
- p8 compare CLEAN: 150/150 noted, missing [], extra 0, keydiff [].
- occlusion 0 flags (positive control fired); boxtitle 46 titles
  0 DEFECT/OBSERVE/marginal; spill 0 SPILL (160 OBSERVE).
- TO-FILL 19 in SVG and text.md, same dates/order as core.
- CJK↔Latin junction ink scan (occlusion ink boxes): 1602
  junctions, min -0.15px, 6 negative — identical statistics to
  core; no new junction defect from the Portuguese layer.
- 8 cards viewed in full: no overflow/overlap/footer intrusion.

Not self-certified FINAL; independent proofread to be assigned.
