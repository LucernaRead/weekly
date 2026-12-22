NOT FINAL

# Independent proofread round 2 — 2026-w53-nl-ko (nl × ko, VOL.10)

Independent, sceptical, full round on the rendered edition (8 cards viewed
in full, P6 chart/F1-box and P8 answer crops in scratch qc/, Korean
explanation layer read page by page against the frozen Dutch core, all
150 answers re-checked). No edition files changed, nothing published.
Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-proof-nl-ko/
(qc/ crops qc-p6-chart.png, qc-p6-f1box.png, qc-p8-note79.png,
qc-p8-answers-mid.png, qc-p8-footer.png; gate logs alongside).

## Findings (5 instances, all in 2026-w53-nl-ko.text.md; print/PDF clean)

The .text.md export collected the `wrap(...)` height-measurement literals
from the content sources as if they were printed text. Print/PDF shows
each of these once (or, item 4, not at all); the website body (.text.md)
would show them twice / show an unprinted variant. Core-nl .text.md and
published nl-en .text.md each show the corresponding line once; W52
nl-ko .text.md has no such duplication. Internal-semantics grep classes
are all 0 (below), but this leak class is not covered by those greps.

1. P2 EN JIJ box, .text.md lines 313 and 317 — duplicated.
   Original (twice, with the EN JIJ header between the copies):
   «새해 전날 밤에 무엇을 먹어요 — 올리볼렌인가요, 다른 것인가요? 네덜란드어로 두 문장을 써서 보내 주세요!»
   Should be: once, under «EN JIJ?　여러분은요?» (as printed, P2 card;
   pdftotext count 1). Source: content12.py:207 wrap literal +
   content12.py:213 p.para literal.
2. P5 EN JIJ box, .text.md lines 1133 and 1137 — duplicated.
   Original (twice): «여러분의 1월 결심은 무엇인가요 — 두더지는 누구라고 생각해요? 네덜란드어로 두 문장을 써서 보내 주세요!»
   Should be: once, under the EN JIJ header (as printed, P5 card).
   Source: content56.py:52 wrap literal + content56.py:58 p.para.
3. P7 HET WOORD box, .text.md lines 1821 and 1825 — duplicated.
   Original (twice, PAS OP / HET WOORD headers between):
   «sterretjes = 스파클러: F1 소형 폭죽으로 일 년 내내, 12세부터 사용할 수 있어요.»
   Should be: once, in the HET WOORD box (as printed, P7 card).
   Source: content7.py:81 wrap literal + content7.py:87 p.para.
4. P7 BRIEVEN VAN LEZERS, .text.md line 1833 — unprinted variant leaked.
   Original: «편집부 예시 편지예요, 실제 편지가 아니에요. 편지와 글을 보내 주시면 VOL.11에 실을게요!»
   This sentence is not printed anywhere (it is only the wrap-measure
   literal at content7.py:93; the printed line, content7.py:101, is
   «예시 편지예요, 실제 편지가 아니에요. 보내 주시면 VOL.11에 실을게요!»).
   Should be: delete the line-1833 variant; keep the printed disclosure
   and the «마감까지 실제 독자 편지가 도착하지 않아…» defer line once each.
5. P8 answers head, .text.md lines 2271–2273 — stray fragment.
   Original: «— PAGINA» then «. ✓» before «## 정답».
   Should be: neither fragment (printed P8 has «— PAGINA 1 —» …
   «— PAGINA 8 —» inside the answer columns and «150. ✓ …»; the
   registry-generated .text.md answer list 1–150 itself is correct).

Fix is export-side only (exclude wrap-measure literals / dedupe, drop
the stray fragment), then re-export .text.md; text SHA will change and
a fresh full zero-finding round is required before insert (SOP §8.4).
No print, web PDF, ABSTRACT or Korean-layer change is implied by these
findings.

## Four SHA recomputed — all match the dispatch/KIT exactly

- text 66,828 B e5af6bca5da477320ac51ce3904874d3f3ea926a71731bd87d489c2fd392352e
- print 916,564 B e9ef90a04918e81dab61b5e52986bd57021aa3bc7307fc4a712d1f52837c472d
- web 763,045 B 93d06e5dcb2748cd36d2d7ea013b8e0fe86d59bacd6e837e9e75aa1c69d238db
- ABSTRACT 654 B 590733854aeddd2d35b878303964826c38d6627f4faa3c98640405440036f183
  (Korean, single line, no ASCII double quotes; dates/topics/150/A2–B2
  all match the issue.)

## Mechanical gates re-run by me

- occlusion_audit.py: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check.py: 37 titles, 505 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep.py: 26 boxes, 0 SPILL, 141 OBSERVE.
- p8.py compare: CLEAN, noted 150/150 both, missing=[], extra=0,
  uncertain=[], keydiff=[137, 138] (sanctioned translation keys).
  P8 note-set equality 150/150.
- freeze.py diff core→edition: added CJK 3,344 chars (Hangul 3,336 +
  U+3000×8, Korean explanation layer); added Latin strings 92, each
  adjudicated: all are Dutch run fragments split at Hangul boundaries
  (gloss headwords, answer-key fragments, «Pagina N», numbers,
  punctuation) — every word in them occurs in the core; no new Dutch
  core text. Source literal census (my AST count): Han literals in
  edition sources 0; plain/Dutch literals identical to core except
  core-only tagline and edition-only footer « / ». Dutch frozen.
- Registry (dump_reg.py run in scratch copies, never in edition dir):
  150/150, n/page/level identical to core (pages 10/18/18/18/18/18/12/38;
  A2 46 / B1 72 / B2 32; types 문장 완성 64, 객관식 45, 빈칸 채우기 13,
  단어 짝짓기 8, 문장 만들기 8, 옳고 그름 판단 7, 번역 4, 쓰기 1);
  keydiff exactly [137, 138, 150] (137/138 Korean translation keys,
  139/140 Korean stems with Dutch keys frozen, 150 Korean writing key —
  all sanctioned); notes differ only as Korean translations (4 identical
  are formula/Dutch: 87, 105, 106, 107).
- Answers three-way 150/150: registry = .text.md answer list (key+note,
  0 diffs) = printed P8 (every key/note present in pdftotext, normalized;
  150 printed as ✓). Arithmetic re-checked (98−10=88, 30+15=45, 9 songs
  9→1, half lot 15).
- pdftotext print == web byte-identical, 55,270 B; both 8 pages,
  1462.5×2025 pt. P8 last baseline y=2548.7, footer rule 2596,
  clearance 47.3 units; answer min font 13.5 units = 10.12 pt.
- pdffonts: print NotoSansCJKkr/NotoSerifCJKkr Regular+Bold only (plus
  Newsreader/UnifrakturMaguntia); web LucernaNotoSansCJKKR/
  LucernaNotoSerifCJKKR subsets only; every font emb/sub/uni yes/yes/yes;
  no SC/TC/JP face on either PDF. KR glyph forms correct on cards.
- Seam scan bidirectional (SVG runs, ink bearings): 613 Hangul↔Latin/
  digit/punctuation junctions, minimum ink gap 1.11 units (0.83 pt),
  none below the 0.5 pt gate, none negative. The two formerly negative
  P8 junctions (notes 79/109, beginnen) now render clean (crop
  qc-p8-note79.png viewed); P6 F1/F2 parenthesis junctions
  (knalerwten(스파클러, cakes(로켓) ink gap 1.15/1.16 units, crop viewed,
  no overlap.
- .text.md internal-semantics grep, every class 0: standalone
  serif/sans lines, colour hex, font names (Newsreader/Noto/Unifraktur/
  CJK faces), build-log strings, SOP/proofread/lint/scratch/registry/
  freeze/occlusion terms, source-file names (.py/.svg/.png/assets),
  Han characters, internal slug/week, placeholder/TODO, cover/
  frontmatter/index.json. (The wrap-literal leak above is the exception
  these classes do not catch.)
- TO-FILL: 8 printed markers, sequence T1 T2 T3 T4 T2 T5 T6 T1 in
  .text.md, print and web, identical order to core, wording equal to
  core markers, nothing pre-written; reader-letter example + disclosure
  retained as core, no letters invented.

## Korean layer, furniture, facts

- 해요체 throughout sentences/instructions (no 합니다/입니다/한다/이다
  endings; notes terse per precedent); no residual Chinese/other-language
  explanation. Badge «네덜란드어 본문, 한국어 해설 — 한국어 독자를 위한 판»,
  footer «De Lucerna　네덜란드어 주간지 VOL.10　네덜란드어 본문　한국어 해설»
  + «{n} / 8 페이지» visible every page, matching W52 nl-ko furniture and
  the W53 de-ko Korean-column precedent (gloss 해설 —, bridge 설명｜).
- Gloss headwords all occur in the Dutch body (P1 설명｜ 4, P2–P6 해설 —
  5 each, incl. de kwartfinale; checked against body text).
- Qualifiers/number scope kept: 1월 3일까지(3일 포함), 크리스마스 방학,
  공휴일 (1 Jan only), Top 2000 제28회 / 23번째 1위, F1만 허용 +
  lightest-kind list + 일 년 내내/12세부터 (golden sentence and P7 box),
  한 장/반 장 lottery contrast in notes 14/83/84/128, 816.194 Dutch
  number form, 1,50유로인 가게의 예 (one-bakery scope), 언론 보도에
  따르면 for the NOS Jaaroverzicht, 14%는 시청자 추측이지 증거가 아니에요,
  권고이지 금지가 아니에요. P6 chart caption now carries 유로 twice
  («1등 3,000만 유로, 반 장 1,500만 유로…», crop viewed).
- Golden sentences (P7) verbatim from this issue's articles, page refs
  correct, Korean translations faithful incl. F1 list and 12세부터.
- Dates/weekdays TZ=Europe/Amsterdam date -d: 16 Dec Wed, 24 Thu,
  25 Fri, 27 Sun, 28 Mon, 29 Tue, 30 Wed, 31 Thu, 1 Jan Fri, 2 Sat,
  3 Sun, 4 Mon, 8 Fri, 10 Sun — all match print, ABSTRACT and answers.
- Excerpt seed = donor 2026-w53-nl-en frontmatter verbatim (checked
  against weekly-direct issues file); exercises=150. Model essay
  90 words. Images archiefbeeld captions + CC0/PD credits as core,
  captions match pictures on all 8 cards; no overflow, overlap or
  footer intrusion anywhere.

Verdict: NOT FINAL — 5 .text.md export instances above; everything
else in this full round is clean.
