# Self-proofread round 6 — W51 zh-tw-pt build 7 (cascade of core build 10)

Agent: `cascade-zh-tw-pt-b7-dec08`. Scope: whole-edition read of the build-7
print text (`pdftotext -layout`, 116,474 bytes) + flattened SVG text + all 8
rendered cards viewed. This is a SELF check by the fix agent, NOT an
independent proofread — a fresh independent round still follows per SOP §8.

## The fix (Hi-Life 10-share mechanism, core build 10)

Source re-verified by this agent, not trusted from the brief:
applealmond.com/posts/334947 (crawled 2026-12-08 12:45 UTC) — L42 「抽獎分
為『序號登錄抽大獎』及『開卡立即抽』兩種方式」; L44–56 第一重：台積電
1張 (2名) + 現金10,000元 (20名), registration to Feb 17, drawn Feb 19
15:00; L58–76 第二重：開卡立即抽，台積電10股 (300名), L76 「與登錄序
號抽出的整張台積電股票是不同獎項」. Confirmed independently by WalkerLand
(2026-12-04), CTEE 2026-12-03, blocktempo, vocus unboxing.

Verified verbatim in the flattened SVG text of build 7:
- para :32 split: 「登錄序號抽台積電股票1張（2名，約231萬元）及現金1萬元
  （20名），2027年2月19日開獎；開卡立即抽台積電股票10股（300名），當場
  揭曉。」 — FOUND.
- PT gloss :34 split: 「Com o código sorteia-se 1 ação da TSMC (2 prémios)
  e 10 000 dólares em dinheiro (20 prémios); o sorteio é a 19 de fevereiro
  de 2027. Abrir o cartão dá logo a hipótese de ganhar 10 ações
  (300 prémios); o resultado sai na hora.」 — FOUND.
- fiche: 「現金獎：1萬元，20名」 / 「二獎：台積電10股，300名，開卡立即
  抽」 / 「登錄抽開獎：2027年2月19日」 — all FOUND.
- Conflated wording gone: 「登錄序號可以抽台積電股票1張」 ABSENT;
  「及10股」 0× in print text (both PDFs); 「開獎：2027年2月19日」 occurs
  exactly 1×, only as the substring of 「登錄抽開獎：2027年2月19日」.
- PT grey fiche line unchanged, per the core's reasoning: it names only the
  top prize and its Feb 19 draw (「Grande prémio: 1 ação da TSMC. Sorteio:
  19 de fevereiro de 2027.」), which stays true.

## P5 cascade lesson — Portuguese notes/greps

Whole-edition grep of the PT explanation layer for the same facts:
- 10-share mechanism: only content56.py :32/:34/:126–128 carried it; all
  fixed above. content8.py P8 notes carry no mechanism claim (key 70 note is
  only price/limit; key 76 note 「O sorteio dos sacos da sorte é a 19 de
  fevereiro de 2027.」 states the registration draw date, which is correct).
- Hi-Life dates, 冬至, spoonbill: no stale wording in any PT note/gloss.
  No self-contradiction remains between the Chinese text and the PT layer.

## Earlier core fixes verified intact (not regressed)

- 冬至12月22日 1× in print text (P7 preview, content7.py:141); 「12月21
  日」 0× anywhere in the edition sources or print text. 平安夜8年最大滿月
  12月24日 intact, untouched.
- Hi-Life 福袋 12月1日開賣: para :32 + fiche 「開賣：12月1日」; 「12月9日
  開賣」 0×. Remaining 「12月9日」 only WTT finals Dec 9–13 + registration
  Dec 9–Feb 17, 2027 (both correct).
- Spoonbill 四分之一 5× in print text (para, gloss 「um quarto」, P6 ex.
  90 option C, P6 fill-in key, fiche); 「全球約三分之一」 0×; 「三分之一」
  only the 2 MCQ distractor options (content56.py:192, content8.py:50).

## Keys re-verified in print text (P8)

70. C (頭獎 1張) · 76. 2月19日 · 90. C (四分之一) · 97. 四分之一 ·
114. A (福袋 249元，不是231元) · 128. C (四分之一). p8.py compare vs core:
CLEAN, keydiff=[]. No key changed in this build.

## Layout (viewed, all 8 cards)

- P5: para/gloss/fiche read the split wording; fiche box 470 → 570 holds the
  added 現金獎 line and the wrapped 二獎 line with clean bottom padding;
  grey PT line inside the box. Ex. 70 (registry) stem + options intact,
  ex. 76 fill-in intact. No overflow, overlap, or footer intrusion.
- P1–P4, P6–P8: byte-identical SVGs to build 6; viewed, no change, no defect.
  P6 spoonbill 四分之一, P7 冬至12月22日 confirmed on the cards.
- P8 last baseline MEASURED from PDF span origins: 1918.0 pt = 2557.3 SVG
  units; footer 1968.0 pt; clearance 50.0 pt. Identical to build 6.

## Counts (build 7 vs build 6, whole print text)

- Only P5 differs (freeze diff build 6 → build 7: p1–p4, p6–p8 +0/−0;
  p5 +27/−8 strings, exactly the split fragments + the PT gloss rewrap).
- D2 eaten-space scan: byte-identical space-run sets (314 leading / 586
  trailing in each build — tspan-split artifacts, no new run introduced).
- Junction scan: 484 spaced junctions, min 3 px, below-4px count exactly 1
  (the marginal key 79, unchanged); tracked junctions unchanged
  (key 103 7 px, key 56 6 px, key 141 5 px, P5 gloss 8 px).

## Verdict

**Build 7 self-check: 0 open findings.** The 10-share mechanism error is
fixed in the Chinese text, the Portuguese gloss, and the fiche, with no key
changed and no other fact touched. Independent proofread still follows.
