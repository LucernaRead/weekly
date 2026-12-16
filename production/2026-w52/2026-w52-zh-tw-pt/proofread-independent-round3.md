# PROOFREAD ROUND 3 (independent) — W52 zh-tw-pt

Verdict: **FINAL** — one full zero-finding round after the FIX-R2
repairs. Traditional Chinese text frozen vs core-zh-tw (FINAL);
Portuguese (European) explanation layer read sentence by sentence
against the core text and the core English notes (all 379 differing
source strings paired and checked), answers 1–150 checked, 8 cards
viewed page by page, ABSTRACT and KIT checked, gates rerun by hand.
No edition files changed; this report is the only write.

## Four SHA rechecked (match task/KIT fix section exactly)

- text 52,056 B
  `dd061a468cc8b6dc2db62733ebd50c80da206f75e17084f69a61e562314fa912`
- print 1,145,838 B
  `d179ba48b638b7afc5076ce1eb1f9ed13a45f4193602a5bbcf8140acc07006ed`
- web 913,956 B
  `e63d66ee4cd718b9c9b107bdccb84a69f0d90c4ce96bd2d47737fe67829af4cc`
- ABSTRACT 682 B
  `974cf5951ee282c1c34ecc00730a54c15ba462c55b3a9b812f72002eca05308b`
  (Portuguese, single line, no ASCII double quote)

## FIX-R2 nine findings + two sweep additions: all verified fixed

1. P2 weather rail: "Perspetiva de inverno (dez. a fev.): média
   acima do normal, chuva normal a acima da média, mas ainda pode
   haver vagas de frio." Qualifier back on rainfall, span and
   cold-snap modal restored.
2. P6 winter note: "Um inverno normal a mais quente do que a
   média…" — lower bound restored, agrees with answer 90.
3. P6 booking notes (x2): "Vagas separadas por apenas três dias
   úteis" / "…separadas por apenas três dias úteis" — interval
   sense restored.
4. Answers 60/126: "Entre 20 e 27 de dez. há sete dias de
   intervalo." / "Entre 22 e 25 de dez. há três dias de
   intervalo." Inclusive totals kept distinct (41: 45 dias;
   78: quatro dias; also 10-day bridge, 21–24 example).
5. P5 exam note: "Há exames no dia do solstício e ainda na
   véspera de Natal; depois, diretamente para a folga de Natal e
   as férias de inverno." Exam-sitting and Christmas break
   restored.
6. P7 gold phrases: "Ainda sem acabar o tangyuan, já chega a
   folga de Natal. (p. 1)"; "Na véspera de Natal, a maior lua
   cheia em oito anos. (p. 2)"; "Ainda sem acabar os exames, já
   chega a folga. (p. 5)". All 8 gold phrases re-read: qualifiers,
   scopes and page refs correct (incl. sweep addition "A maratona
   de Taipé parte no domingo às 6h30. (p. 4)").
7. P2 "E você?": "Dez dias de folga: ir ao estrangeiro ou voltar
   a casa?" All 4 And-you boxes re-read (P2/P3/P4/P5) plus P6
   three questions and P7 preview head "Na próxima semana
   (VOL.10)": scopes correct, person consistent (você throughout:
   E você? / Tire / Reserve / planeie / veja / Calcule /
   Percebeu?; no tu forms).
8. P4 HBL note: "no 1.º dia, a Nengren deu a volta na 2.ª parte a
   19 pontos de desvantagem e venceu a campeã em título Songshan,
   69-66." First-day/second-half frame and defending-champion
   scope restored.
9. Answer 61: "cerca de 28.000 corredores" — approximation
   restored; 約/總數 sweep: cerca de 28.000 (49/61/123), cerca de
   356.738 km, no exact-stated total elsewhere.

## Checked and clean (no finding)

- Family classes: Hong Kong holidays 25 + 27 (Natal + primeiro
  domingo depois do Natal, ABSTRACT; P1 folga 25–27 nos dois);
  連假 = dias de folga seguidos; NT$ = dólares taiwaneses (NT$) at
  first mention; Museu do Palácio in full (P3 x2, answer 34);
  八強 = oito equipas apuradas; HBL girls 27 Dec = encerramento do
  HBL feminino (timeline title, not a final); answer 66 full scope
  (primeiro cantor solo japonês a dar um concerto a solo no Taipei
  Dome); comboios adicionais; TRA = ferrovias convencionais de
  Taiwan vs comboio de alta velocidade; 公眾假期/法定假期 = feriado
  oficial; 自由座 = lugar não numerado / sem assento marcado (no
  clash with 免費座位 wrong option, Q111); 聖誕大餐 = ceia/banquete;
  Dune Taiwan/Hong Kong title contrast kept (Shaqiu vs Shaqiu
  Hanzhan, «Duna: terceira parte»); 福袋 = sacos da sorte; marathon
  limite de 9.000 at 6h30 vs half 19.000 at 7h00; Santa/WinterFest
  "aberto até à 1h30 na noite de 24 para 25" scoped to WinterFest;
  P7 B1 head Bilhetes/prova covers 訂票+考試 and fits its column;
  gift deadlines inclusive with both times (17h day 23 T-Cat, 17h
  day 22 7-ELEVEN); cold modal kept (podem descer até perto dos 14
  graus); European lexis and number/time formats throughout.
- Dates verified with `date -d` Asia/Taipei: 20 Sun, 21 Mon, 22
  Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 31 Thu, 1 Jan Fri,
  3 Jan Sun — all match printed weekdays.
- 150 exercises; KIT counts remeasured from a scratch-copy
  registry dump (edition dir untouched): total 150, A2 44 / B1 74
  / B2 32, by page 10/18/18/18/18/18/12/38, MCQ A27/B29/C23 —
  KIT accurate. Answer arithmetic rechecked (500+500, 10−3,
  1.280−180, 111−82, 82+74, 111+139, 1.800×2, inclusive/interval
  day counts).
- P8 note-set equal: p8 compare CLEAN, 150/150 noted, missing [],
  extra 0, keydiff [].
- TO-FILL 19 in SVG and text.md; date sequence verbatim identical
  to core (21,21,27,20,20,20,27,20,27,20,20,27,20,27,20,27,26,26,
  26 Dec).
- Freeze diff --strict-cjk: added CJK only 葡萄牙語 furniture (36
  chars, badge/footer), no CJK removed, target text frozen.
  checks.py PASS (8 quotes x2, SIMP_ONLY_HITS [], chart geometry).
- Occlusion audit rerun by hand (tools venv; internal positive
  control fired): 0 flags. Boxtitle 46 titles, 610 body lines,
  0 DEFECT/OBSERVE/marginal. Spill 0 SPILL (162 OBSERVE). 8 cards
  viewed in full: no overflow, overlap, footer intrusion, box-title
  misalignment or right-edge contact; badges on every exercise;
  instruction right ends inside columns; CJK↔Latin junctions show
  no touching (occlusion TEXTX 0).
- CJK fonts TC face only (print NotoSans/SerifCJKtc, web
  LucernaNoto*TC), no SC/JP face.
- Web PDF text layer present; pdftotext -layout print = web
  byte-identical (113,027 B each), both 8 pages 1462.5x2025 pts.
- text.md first line is the Portuguese title; page headings
  Portuguese. ABSTRACT: VOL.9, dates, 150 A2–B2, real topics,
  Hong Kong 25 + 27 correct.

FINAL. No insert/commit/push performed; weekly-direct untouched.
