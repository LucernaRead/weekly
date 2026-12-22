FINAL

# Proofread round 3 (independent re-proof) — 2026-w53-en-ko

Independent full round on the rendered edition after the round-2 fixes
(8 cards viewed in full, P7 passive + P8 answers crops in scratch qc/,
.text.md read end to end, Korean explanation layer read page by page
against core-en). Zero defects. No edition file changed, nothing
published.

## Round-2 defects — closed

1. P7 GRAMMAR B2 the passive: 한 사람 = 0 in .text.md, build sources
   and pdftotext print layer; 행위자 ×3 in .text.md (lines
   1599/1601/1603), all three printed correctly on the P7 card
   (qc/crop-p7-passive.png): 「행위자가 중요하지 않을 때 써요」 /
   「수동태는 행위자가 아니라 사물을 먼저 놓아요」 / 「행위자가
   중요하지 않을 때 수동태를 써요」. 해요체 kept.
2. .text.md build-log lines: grep `saved,` = 0; full internal-semantics
   sweep 0 hits across every class — saved/exercises so far/TOTAL
   exercises, MODEL words, col3 ends, P8-keys, standalone serif/sans,
   colour hex codes, font names, flow tags, build file names,
   SOP/proofread/lint/scratch/registry terms, EXERCISE:/MATCH:, wrap
   markers; no consecutive duplicate lines.

## Verified clean (whole edition, this round)

- Four SHA recomputed, byte-identical to KIT/FIX-LOG: text 66,828 B
  85f7967fd61bfa68540d2ff0873d6e3045005e856b583bcd5e40af702d2f48c7;
  print 827,873 B
  cbbfedb487dc1730a69603353e2d5a1032905297d48c7c18852b43b4e8239560;
  web 699,321 B
  1f5f76cae2f1ec1194b382409d7ae4a7961878af447820bd7b26982f90c32f17;
  ABSTRACT 495 B
  58316f4150df19c48c039157d82850087318548188581e20715ed35abbd6fc40.
- Korean layer page by page: 해요체 throughout, 합니다/입니다 0 in
  .text.md and build sources; bridges all Korean (past-simple ×2
  P3/P4, present-continuous P5; bridge-residue grep Note:/Fill in/
  Match the words/Read the article/Options:/Choose the/Rewrite/
  Complete the = 0); gloss headwords (countdown, fireworks, vantage
  point, resolution, challenge, bank holiday, Hogmanay, the bells,
  first footing, ceilidh, fixture, transfer window, quarter-final,
  comeback, tie, vineyard, honour, citation, medal, service) all
  occur in the article body; qualifiers kept (at least → 적어도
  60시간, nearly nine in ten → 열 명 중 거의 아홉 명, about 5:46 →
  오전 5시 46분쯤, more than six months, only/just conditions in
  notes and Readers' Corner). Captions match images and credits on
  P1/P2/P3/P4/P5/P7. Furniture matches de-ko Korean-column precedent
  (badge 본문은 영어　해설은 한국어 — 한국인 독자를 위한 판, footer,
  제 n 면 / 총 8 면, gloss prefix 해설 —).
- Fonts KR only: pdffonts print = NotoSansCJKkr/NotoSerifCJKkr
  Regular+Bold (+ Newsreader/UnifrakturMaguntia); web =
  LucernaNotoSansCJKKR/LucernaNotoSerifCJKKR only; no SC/TC/JP face;
  emb/sub/uni yes/yes/yes throughout. KR glyph forms correct on cards.
- freeze.py diff (own run): added CJK 3,019 = Korean explanation
  layer; added Latin 165, each adjudicated (scratch
  freeze-adjudicate.log) — gloss headwords, quoted English examples,
  VOL.9/10/11, punctuation/rewrap fragments at Hangul boundaries,
  "3인칭" abbreviation fragments. Removed strings inspected: English
  explanation layer, furniture, captions, writing prompt, P8 note
  rewrap only; no headline, article, stem, option or key removed.
  English freeze zero drift.
- Seam scan (own run, bidirectional, SVG run coordinates, true ink):
  413 Hangul↔Latin/digit/punctuation junctions, minimum ink gap
  1.12 units = 0.84 pt, 0 below the 0.5 pt gate.
- occlusion_audit.py (own run): selftest OK (6 planted classes fired),
  0 flags. boxtitle_check.py: 29 titles, 470 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal. spill_sweep.py: 45 boxes, 261 candidates,
  0 SPILL. pdf_edge_scan.py: 8 pages, 0 TOUCH, 0 NEAR. Cards: no
  overflow, overlap or footer intrusion; badge/footer pairing visible
  every page; P8 answers crop shows 1–150 complete, clear of footer.
- p8.py compare (own run): CLEAN, noted 73/150 = core 73, missing=[],
  extra_count=0, uncertain=[], keydiff=[] (note-set equality).
- Answers three-way 150/150: printed P8 keys = core (keydiff []),
  .text.md appendix 150 entries, numbering continuous 1–150, levels
  A2 60 / B1 68 / B2 22, keys rechecked against stems, articles and
  chart (incl. 1,157, nearly nine in ten, £5m/£1m, at least 60 hours,
  31 days, 107th, match letters, cloze/dialogue sequences).
- TO-FILL: 8 boxes, byte-identical to core and in the same order
  (T1/T2 P1, T7 P1, T2 P3, T1 P4, T6/T7 P4, T3/T4 P4, T5 P5, T8 P6);
  nothing pre-written; no answer depends on a TO-FILL result.
  pdftotext print = web byte-identical, 53,680 B each, TO-FILL 8
  each; both PDFs 8 pages, 1462.5×2025 pt.
- Insert seed: excerpt verbatim from donor 2026-w53-en-de frontmatter
  in weekly-direct issues/ ("On Thursday, December 31, four cities
  count down to midnight. Auckland goes first: lights on the Sky
  Tower from 9 p.m., then fireworks at midnight, in summer.");
  exercises=150.
- Dates/weekdays `date -d` Europe/London: Dec 21 Mon, 25 Fri, 26 Sat,
  28 Mon, 29 Tue, 30 Wed, 31 Thu, Jan 1 Fri, 2 Sat, 3 Sun, 4 Mon,
  5 Tue — all match print, ABSTRACT and answers. ABSTRACT single
  line, no ASCII double quotes, topics/150/A2–B2 accurate. Golden
  sentences ×2 each in .text.md.

Observation (not a defect, shipped precedent): .text.md export drops
the interpolated page numeral in golden-sentence attributions
(「—— 이 호의 / 면에서 가져왔어요」) and P8 page separators — identical
in core-en and en-de exports; print carries the numerals correctly
(「이 호의 1면에서」 etc.). Narrow-column Hangul syllable breaks remain
the same wrap class/density as shipped W52 en-ko and W53 de-ko.

Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-reproof-en-ko/
(occlusion/p8/freeze/boxtitle/spill/edge logs, checks.log, checks2.py,
freeze-adjudicate.log, qc/ crops).
