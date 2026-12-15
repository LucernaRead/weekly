# FIX-LOG — W52 core-ko, round-2 findings (2026-12-14)

Scope: exactly the 3 findings in proofread-round2-independent.md; no
other content changed. Source edited → rebuilt/re-rendered under
tools/render.lock.d (atomic mkdir claim + owner.txt, MemAvailable
1,228MB ≥ 500MB, own lock released) → print slimming chain
flate_to_jpeg q80 + font_dedup per KIT → all gates re-run.
Not published, no commit/push, index.json untouched.

## 1. P5 Q76 answer key 7 → 6

Stem 「'기프트' 7회는 12월 2___일에 나와요」 — blank is the units digit
of 26일. content56.py registry answer "7" → "6" (note unchanged).
P8 printed key now 「76. 6 — 《礼物》12月26日第7集」 (verified in
pdftotext of the slim print PDF).

## 2. P6 placeholder meta-text → honest sentence + literal TO-FILL markers

「50주 수치는 인쇄 시점에 채워요」 → 「50주 수치는 아직 발표 전이에요
[TO-FILL 2026-12-18].」 (content56.py P6; due date = expected KDCA
week-50 publication, Friday after the 12-11 week-49 release).

The other five KIT TO-FILL items had no literal marker; added
`[TO-FILL <due date>]` at each reader-facing placeholder, wording
otherwise unchanged, aligned one-to-one with KIT TO-FILL 1–6
(7 markers total; item 6 sits on both P3 film and P5 OTT surfaces):

| KIT | Surface | Marker |
|---|---|---|
| 1 가요대전 results/times | P3 rail 「공연 뒤에 전해요 [..]. 방송 시각은 SBS 공식 편성표로 확인하세요」 | [TO-FILL 2026-12-25] |
| 2 KDCA week-50 | P6 「50주 수치는 아직 발표 전이에요 [..]」 | [TO-FILL 2026-12-18] |
| 3 V리그/KBL matchups | P4 「대진과 시각은 리그 공식 일정으로 확인하세요 [..]」 | [TO-FILL 2026-12-25] |
| 4 ski reopening | P4 「다시 여는 날은 각 리조트 공지로 확인하세요 [..]」 | [TO-FILL 2026-12-20] |
| 5 KBS 연예대상 MCs | P3 「진행은 신동엽, 성시경, 나연으로 보도됐어요 [..]」 | [TO-FILL 2026-12-26] |
| 6 film/OTT dates | P3 「'앵그리버드 3'가 개봉 예정이에요 [..]」 + P5 「마지막 시즌이에요 [..]」 | [TO-FILL 2026-12-25] ×2 |

## 3. text.md P2 flu-photo credit restored from source

Root cause in textmd.py, two parts: (a) the is_prose `_path_slash`
guard rejected 「사진: CDC/F. A. Murphy — …」 (letter-flanked slash)
while the other five credits passed; (b) bare-function calls set
`method=None`, so a caption-specific test could never fire. Fix:
`is_caption_prose` (whitelisted call site, length-only) +
`method = node.func.id` for bare calls. Print text unchanged.
Re-exported: text.md now carries all 6 photo credits, P2 line
「사진: CDC/F. A. Murphy — Public domain (Wikimedia Commons) · 자료 사진」
identical to print.

## Gates re-run (all green)

- run.py: TOTAL 150 (A2 50 / B1 73 / B2 27; P1 10, P2–P6 18, P7 12,
  P8 38), zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE,
  model 158 chars.
- occlusion_audit svg: selftest OK, 0 flags.
- boxtitle_check: 104 titles, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep: 52 boxes, 0 SPILL (403 OBSERVE).
- p8.py extract: noted set 150/150.
- check_core: gloss fails 0, P7 quotes 8/8 verbatim, orphan 0.
- pdftotext print = web byte-identical, 50,578 B (>0); 7 TO-FILL
  literals present, 「인쇄 시점」 meta sentence gone, Q76 key as above.
- pdffonts: print = Noto Serif/Sans CJK kr + Noto Sans CJK sc
  (Regular+Bold) + Newsreader + UnifrakturMaguntia; web same families
  Lucerna-renamed (KR + SC). No JP/TC faces.
- Cards p3/p6 viewed: markers sit cleanly in flow, no overflow.

## New deliverables

- text 2026-w52-ko-zh-cn.text.md: 39,888 B,
  sha256 cd5d874757e20fedde99efbab9fa42847d0923f518ef88490987cc37b962f1ef
  (was 39,660 B / 71971f56…)
- print Lucerna-VOL9.pdf: 725,160 B,
  sha256 13fff154091eda55fbbd9ada58011da399c8a573bb76b862c12d28349d8db958
  (was 724,239 B / a01f38a2…)
- web Lucerna-VOL9-web.pdf: 1,494,217 B,
  sha256 ac66fdc60cffc3306ece7fa757b86e25b67e755af794c26f333e48b7c02f68e6
  (was 1,493,491 B / b7d25ac8…)
- ABSTRACT.txt: 320 B, unchanged,
  sha256 491789d0e15820131185c8e086c2ac6e005faadc0554f2aa454f3810d5565dd1

WEEKLY-KIT.md updated (TO-FILL markers, measurements, hashes,
proofread record). Next: fresh independent proofread round before
FINAL/fan-out; TO-FILL fills per KIT due dates.
