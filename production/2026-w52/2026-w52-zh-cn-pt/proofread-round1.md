# Proofread round 1 (builder self-check) — 2026-w52-zh-cn-pt

Scope: full read of the Portuguese explanation layer against the frozen
Simplified Chinese core (P1–P8), furniture, captions, P7 teaching paras,
error clinic, quotes, preview, P8 notes; fact/qualifier sweep; gates.

Findings fixed during build:
1. Exercise B head too wide on P2–P6 (HEAD TOO WIDE x5) — shortened to
   W51 pt forms (Lê e escolhe / Completar / Liga as palavras); rerun clean.
2. P7 teaser ended y=2569.8 (past 2560 content bottom) — shortened four
   Portuguese column-3 strings; teaser now ends y=2514.28.
3. boxtitle DEFECT P1 calendar date line +48.7px and spill x2 (press-time
   line wrapping out of its box) — shortened both strings; boxtitle
   0 DEFECT, spill 0 SPILL, occlusion 0 flags on rerun.

Qualifier/fact checks (all preserved):
- 法定假日 = feriado oficial (Q14/Q115/Q148 notes, P7 clinic, with
  China continental where the core has 大陆）.
- 12月24日起 = a partir de 24 de dezembro (Q4/Q9/Q122, P6 chart note);
  298 até 23 de dezembro, inclusive (Q9/Q122); 截至12月10日 = até
  10 de dezembro (Q30/Q125); 近70部 = quase 70; 破/超 = mais de.
- Opening 16 Dec 10h00, 298 yuan to 23 Dec, 328 yuan from 24 Dec,
  Dongzhi 22 Dec, vivo S70 from 3399 yuan, on sale 18 Dec — as core.
- Keys Q2=16 Q4=328 Q7=C Q9=B Q113=A Q116=A Q121=A Q122=B verified in
  the printed P8 answers; p8 compare keydiff=[].
- TO-FILL-1..9 each exactly once in text.md, verbatim with deadlines.
- Portuguese number forms: 1,25 milhões; 6,3 milhões; 2,8 km; 62,5;
  10 053 centenas de milhões; 3 284 yuans; dates 22 de dezembro;
  times 10h00/19h00/04h50. Person: tu-forms throughout (E tu?).
- Red lines: no Chinese domestic politics, no international politics
  (word sweep 政治/选举/政府/战争/外交 = 0).
- Remaining English: Level (band furniture, W51 precedent), Photo:
  credit lines, proper names (Dongzhi, Harbin, CBA, vivo).

Not a FINAL certification; independent proofreading still required.

## Takeover addendum (2026-12-15, builder self-check continued)

Predecessors were killed by restart drain while waiting for the render
lock / mid-compression; translation, cards and print intermediates were
already on disk and verified byte-consistent with the SVGs before reuse.
Takeover re-read the full Portuguese layer (text.md Latin sweep + 8 cards
viewed page by page) against the frozen core and fixed 2 phrasings:
"Diz sobre o tempo:" -> "Fala do tempo:", "Experimenta tu:" -> "Tenta tu:"
(content7.py, count-verified), then reran run.py (TOTAL 150, zero
warnings), dump_reg, all gates and the full render pipeline under the
render lock. Person: tu-forms throughout, no você, per W51 zh-cn-pt
precedent; European forms (telemóveis, estância, bilheteira, equipa,
Pequim, afluência) consistent, no Brazilian forms found. Gates, sizes
and four SHAs: see WEEKLY-KIT.md Measurements. Still not a FINAL
certification; independent proofreading required.
