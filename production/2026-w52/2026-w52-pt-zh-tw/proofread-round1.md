# Proofread round 1 (builder self-check) — 2026-w52-pt-zh-tw

NOT FINAL. A fresh independent proofreading round follows (SOP §8.4).

## Scope checked

- Core four SHA re-verified before work (match dispatch; core untouched):
  text `9becced3…138d0` 51,695 B; print `ee624410…6f06` 960,965 B;
  web `19e2a549…1a0` 400,870 B; ABSTRACT `76ad746e…25d` 407 B.
- Explanation layer written natively in Traditional Chinese (Taiwan
  usage) from the Portuguese core gloss; no Simplified source used or
  converted. Simplified-only character scan over sources + ABSTRACT:
  0 hits.
- All 150 answer notes read against stems/core text: dates, weekdays
  (date -d: 21 Mon, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 29 Tue, 31 Thu,
  1 Jan Fri, 4 Jan Mon), percentages (44.6/40.5, 0.4, 35, 79+19=98,
  60 points, 76%), money (R$ 6,00 basic single bet = minimum stake;
  R$ 103,7 bilhões = 1,037億雷亞爾; over R$ 1 bilhão = 超過10億雷亞爾),
  probability 1 em 50.063.860.
- Qualifiers kept when shortening (defect class): 約 (cerca de),
  超過 (mais de), 預估 (estimado/projeta), 許多州 (em muitos estados),
  平均四份 (em média quatro), 不累積到下一期 (não acumula),
  免費不用買票 (gratuito = sem pagar ingresso).
- pt-family terms: feriado prolongado = 連假 (three days Fri–Sun);
  ano letivo = 學年; gratuito = 免費; aposta simples = 基本單注
  （最小投注金額 R$ 6,00), never a vague 簡單投注.
- Gloss headwords all occur in their page articles (P1 bridge 6;
  P2–P6 gloss boxes 5 each = 25).
- Two same-string collisions context-scoped so Portuguese core
  originals survive: Q134 key `O Natal é na sexta, 25.` vs Q146 note;
  P5 fact `Em Portugal, as aulas voltam na segunda, 4 de janeiro.`
  vs Q68 note. Registry keys unchanged (p8 keydiff=[]).
- Leakage scan: `Vamos praticar` / `A manchete` subtitle / `Nota —`
  absent from edition sources (P7 quote gloss `A manchete da primeira
  página.` stays Portuguese, family convention); TO-FILL exactly 2,
  verbatim from core.
- Band heads (8 pages) byte-identical to core (diff of p.band calls).
- ABSTRACT.txt: Traditional Chinese, single line, no ASCII double
  quotes; topics and 學葡萄牙語 search phrase present.

## Findings fixed during build

1. `A NOTÍCIA　A manchete` and `AGORA VOCÊ　Vamos praticar` subtitles
   initially left Portuguese — translated (頭條新聞 / 一起練習),
   recorded as fix2 on top of map.json (197 entries / 427
   replacements; total 199 / 429).
2. svglib: core SC face replaced with TC face (it-zh-tw port: TC
   index, kinsoku wrap, D2/D2b/D2c trailing-space + CJK-run advance)
   plus kern-off CJK measurement (fr-zh-tw port).

## Mechanical gates (pre-render)

run.py TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE; head_check PASS;
freeze baseline 8/8 byte-identical, diff added CJK 3,216 chars;
p8 compare CLEAN (150/150, missing=[], extra=0, keydiff=[]);
occlusion 0 flags (NEW 0); boxtitle 0 DEFECT; spill 0 SPILL.

## Takeover verification (2026-12-14/15, builder self-check, NOT FINAL)

- Re-ran run.py: TOTAL 150 (10/18/18/18/18/18/12/38; A2 48 B1 71 B2 31;
  model 86 words), zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
- Gates re-run: p8 compare CLEAN 150/150 missing=[] extra=0 keydiff=[]
  (note-set equal); occlusion 0 flags; boxtitle 20 titles/278 lines
  0 DEFECT; spill 31 boxes 0 SPILL/73 OBSERVE; freeze diff added CJK
  3,216; kinsoku 0; Simplified-only scan 0; band heads identical to core;
  TO-FILL exactly 2 verbatim (text.md + pdftotext print).
- Rendered under render.lock.d (atomic mkdir, tight poll, claimed
  2026-12-15T01:02:41Z, available 1,193 MB, own lock released):
  print raw 7,206,252 B → flate q80 → font_dedup 1,290,464 B
  (worst render diff 0.000159); web raw 1,954,347 B → flate q85
  905,789 B (worst diff 0.000118 ≤ 0.0005; q80 candidate 891,483 B
  worst 0.000469). pdftotext print vs web byte-identical
  (52,732 B plain, 108,002 B -layout). 8 pages both PDFs.
- pdffonts: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK TC
  subsets (no SC face); CJK→Latin junctions 400, min 1.000 em, 0 <0.95.
  P8 min answer font 10.125 pt; last answers baseline 1914.4 pt.
- 8 cards viewed: no overflow/overlap/footer intrusion/tofu; badge
  pairing 葡萄牙語正文/繁體中文講解 on P1 + every footer; qualifiers and
  terms visible in place （連假/學年/免費不用買票/基本單注/預估）.
- Four SHA: text a711f7aa…0716 (52,437 B); print dd570b40…22d
  (1,290,464 B); web 3f7b5627…e57 (905,789 B); ABSTRACT 6bb0216e…a7
  (428 B). WEEKLY-KIT.md + SYNC-LOG.md written (this edition's own).
- No insert/commit/push; weekly-direct untouched. Independent
  proofread round still required (SOP §8.4) — not FINAL.

## R2-fix takeover verification (2026-12-15, builder self-check, NOT FINAL)

- PROOFREAD-R2 findings: (1) P8 Marina passage first two sentences printed in Traditional
  Chinese (frozen-text violation); (2) text.md first line bare slug. Predecessor fixer had
  already restored the Portuguese passage and the masthead/VOL.9/theme title line before
  being drained waiting for the render lock; verified in source (content8.py) and text.md,
  notes 129/130 remain Traditional Chinese. Same-class scan (map entries vs frozen
  strings): only the two Marina sentences ever leaked; remaining hits are word-of-week
  gloss lines (explanation layer). No other frozen string carries CJK.
- Gates re-run: run.py TOTAL 150 zero warnings; p8 compare CLEAN 150/150 missing=[]
  extra=0 keydiff=[]; occlusion 0 flags; boxtitle 20 titles/278 lines 0 DEFECT; spill
  31 boxes 0 SPILL; freeze diff added CJK 3,195. Dates date -d verified (21 Mon, 24 Thu,
  25 Fri, 26 Sat, 27 Sun, 29 Tue, 31 Thu, 1 Jan Fri, 4 Jan Mon). TO-FILL exactly 2 verbatim.
  ABSTRACT single line, no ASCII double quotes (428 B, unchanged).
- Clean re-render under lock (attempt 1,111,519, available 1,387 MB, own lock released):
  print 1,290,412 B (q80+dedup, worst diff 0.000159); web 891,415 B (q80, worst diff
  0.000469 <= 0.0005). pdftotext print=web byte-identical; 8 pages both PDFs; pdffonts
  Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK TC, no SC face. 8 cards viewed:
  no overflow/overlap/footer intrusion/tofu; P8 Marina passage fully Portuguese.
- Four SHA: text ef076977...cba8 (52,519 B); print e25b7b0b...87e0c (1,290,412 B);
  web 6ac94234...81f (891,415 B); ABSTRACT 6bb0216e...a7 (428 B).
- No insert/commit/push. Fresh independent proofread round required — not FINAL.
