FINAL

# Independent proofread round 3 — 2026-w53-nl-ko (nl × ko, VOL.10)

Independent, sceptical, full round on the rendered edition: 8 cards
viewed in full, Korean explanation layer read page by page against the
frozen Dutch core, all 150 answers re-checked, export layer re-swept
whole-book. No edition files changed, nothing published. Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-reproof-nl-ko/`
(qc/ crops qc-p2-water.png, qc-p6-f1box.png, qc-p7-golden.png,
qc-p8-answers-left/mid/right.png; gate logs alongside).

## Round-2 five export instances — all closed, whole-book re-sweep clean

1. P2 EN JIJ prompt: now exactly 1×, .text.md line 315, under
   «EN JIJ?　여러분은요?» (313), as printed.
2. P5 EN JIJ prompt: exactly 1×, line 1133, under the EN JIJ header
   (1131), as printed.
3. P7 sterretjes gloss: exactly 1×, line 1819, in the HET WOORD box
   (header 1817), as printed.
4. P7 unprinted variant «편집부 예시 편지예요…편지와 글을 보내 주시면…»:
   0 occurrences. Printed disclosure «예시 편지예요, 실제 편지가
   아니에요. 보내 주시면 VOL.11에 실을게요!» 1× (1829); defer line
   «마감까지 실제 독자 편지가 도착하지 않아 예시 편지를 실어요.
   VOL.11에 실을게요.» 1× (1825).
5. P8 fragments «— PAGINA» / «. ✓»: both 0; PAGINA substring 0;
   «## 정답» at line 2263, answer list 1–150 intact.

Same-class re-sweep, whole book: wrap-literal census 4 literal wrap
args in content*.py — the 3 printed prompts/gloss occur exactly 1×
each in .text.md, the unprinted variant 0×; all other wrap args
non-literal. JoinedStr (f-string) constants: no standalone leaked
line («— PAGINA », «. ✓ », svg paths, model-essay fragments absent;
the only JoinedStr constants found in text are the printed
«모범 글은 이 면 H 구역에 있어요 (» / «단어)» of answer 150).
Duplicate lines >40 chars: 5 pairs, all printed repeats also in
core/nl-en (bylines A2/B1, two photo credits ×2, P2+P7 stem
«Op oudejaarsdag eten we ___ met poedersuiker.» ×2). No export dupes.

## Four SHA recomputed — all match dispatch/KIT exactly

- text 66,289 B e167d720fcaaa3b091899c87e98c6b130ddfba0cac21f2b0d0af72da4239581a
- print 916,564 B e9ef90a04918e81dab61b5e52986bd57021aa3bc7307fc4a712d1f52837c472d
- web 763,045 B 93d06e5dcb2748cd36d2d7ea013b8e0fe86d59bacd6e837e9e75aa1c69d238db
- ABSTRACT 654 B 590733854aeddd2d35b878303964826c38d6627f4faa3c98640405440036f183
  (Korean, single line, no ASCII double quotes; topics/dates/150/
  A2–B2 match the issue.)

## Mechanical gates re-run by me

- occlusion_audit.py: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check.py: 37 titles, 505 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep.py: 26 boxes, 0 SPILL, 141 OBSERVE.
- p8.py compare: CLEAN, noted 150/150 both, missing=[], extra=0,
  uncertain=[], keydiff=[137, 138] (sanctioned translation keys).
  P8 note-set equality 150/150.
- freeze.py diff core→edition: added CJK 3,344 chars (Hangul 3,336 +
  U+3000×8, Korean explanation layer); added Latin strings 92
  (tool count), every alphabetic word in them occurs in the core
  text — run fragments split at Hangul boundaries, no new Dutch.
  Source literal census (my AST count): Han literals in edition
  sources 0; plain/Dutch literals identical to core except core-only
  tagline and edition-only footer « / ». Dutch core frozen, zero drift.
- Registry (dump_reg.py in scratch copies, never in edition dir):
  150/150, n/page/level identical to core (pages
  10/18/18/18/18/18/12/38; A2 46 / B1 72 / B2 32; types 문장 완성 64,
  객관식 45, 빈칸 채우기 13, 단어 짝짓기 8, 문장 만들기 8,
  옳고 그름 판단 7, 번역 4, 쓰기 1); keydiff exactly [137, 138, 150]
  (137/138 Korean translation keys, 139/140 Korean stems with Dutch
  keys frozen, 150 Korean writing key — sanctioned); notes differ
  only as Korean translations (4 identical formula/Dutch: 87, 105,
  106, 107).
- Answers three-way 150/150: registry = .text.md answer list
  (level/type/key+note, 0 diffs) = printed P8 (every key and note
  present in pdftotext, whitespace-normalized; 150 printed ✓ + 90단어).
  Arithmetic re-checked: 98−10=88, 30+15=45, half lot 15, last hour
  9 songs (9→1).
- pdftotext print == web byte-identical, 55,270 B; both 8 pages,
  1462.5×2025 pt. Answer min font 13.5 SVG units = 10.12 pt.
- pdffonts: print NotoSansCJKkr/NotoSerifCJKkr Regular+Bold only
  (plus Newsreader/UnifrakturMaguntia); web LucernaNotoSansCJKKR/
  LucernaNotoSerifCJKKR subsets only; every font emb/sub/uni
  yes/yes/yes on both; no SC/TC/JP face anywhere. KR glyph forms
  correct on all 8 cards.
- Seam scan bidirectional (SVG runs sorted by position, unkerned
  drawn widths, true ink bearings): 613 Hangul↔Latin/digit/
  punctuation junctions, minimum ink gap 1.11 units (0.83 pt), none
  below the 0.5 pt gate, none negative. Tightest junctions
  (P6 knalerwten(스파클러 / cakes(로켓, P2 겨울 수영: 1월, P8 answer
  notes) crop-viewed: no overlap, no eaten space.
- .text.md internal-semantics grep, every class 0: standalone
  serif/sans lines, colour hex, font names, build-log strings
  (incl. saved, / exercises so far / FLOW OVERFLOW), SOP/proofread/
  lint/scratch/registry/freeze/occlusion/boxtitle/spill terms,
  source-file names (.py/.svg/.png/assets), Han characters,
  internal slug/week, placeholder/TODO, frontmatter/index.json/
  cover, wrap(, f-string braces.
- TO-FILL: 8 printed markers, wording equal to core markers,
  sequence T1 T2 T3 T4 T2 T5 T6 T1 in .text.md (identical to core
  .text.md) and identical extraction order in print/web/core print;
  nothing pre-written; reader-letter example + disclosure retained
  as core, no letters invented.

## Korean layer, furniture, facts

- 해요체 throughout sentences/instructions (no 합니다/입니다/한다/이다
  endings; notes terse per precedent); no residual Chinese or
  other-language explanation. Badge «네덜란드어 본문, 한국어 해설 —
  한국어 독자를 위한 판», footer «De Lucerna　네덜란드어 주간지
  VOL.10　네덜란드어 본문　한국어 해설» + «{n} / 8 페이지» on all
  8 pages (pdftotext-verified per page), matching W52 nl-ko furniture
  and the W53 de-ko Korean-column precedent (gloss 해설 —, bridge 설명｜).
- Gloss headwords (P1 설명｜ 4, P2–P6 해설 — 5 each, incl.
  de kwartfinale) all occur in the Dutch body.
- Qualifiers/number scope kept: 1월 3일까지(3일 포함), 크리스마스 방학,
  공휴일 (1 Jan only), Top 2000 제28회 / 23번째 1위, F1만 허용 +
  lightest-kind list + 일 년 내내/12세부터 (golden sentence and P7
  box), 한 장/반 장 lottery contrast in notes 14/83/84/128, 816.194
  Dutch number form, 1,50유로인 가게의 예 (one-bakery scope),
  언론 보도에 따르면 for the NOS Jaaroverzicht, 14%는 시청자
  추측이지 증거가 아니에요, 권고이지 금지가 아니에요. P6 chart
  caption carries 유로 twice («1등 3,000만 유로, 반 장 1,500만
  유로…», crop viewed).
- Golden sentences (P7, 8) verbatim from this issue's articles
  (each occurs in the body as well as P7), page refs correct,
  Korean translations faithful incl. F1 list and 12세부터.
- Dates/weekdays TZ=Europe/Amsterdam date -d: 16 Dec Wed, 24 Thu,
  25 Fri, 27 Sun, 28 Mon, 29 Tue, 30 Wed, 31 Thu, 1 Jan Fri, 2 Sat,
  3 Sun, 4 Mon, 8 Fri, 10 Sun — all match print, ABSTRACT, answers.
- Excerpt seed = donor 2026-w53-nl-en frontmatter verbatim (checked
  against weekly-direct issues file, KIT copy identical);
  exercises=150. Model essay 90 words (registry log). Images
  archiefbeeld captions + CC0/PD credits as core, captions match
  pictures on all 8 cards; no overflow, overlap or footer intrusion.

Verdict: FINAL — zero findings in this full round.
