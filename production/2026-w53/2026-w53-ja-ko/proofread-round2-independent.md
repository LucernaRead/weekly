FINAL

# Proofread round 2 (independent) — 2026-w53-ja-ko VOL.10

Independent full round, suspicion perspective, on the rendered product
(8 cards viewed in full + P8 answers crop
scratch-proof-ja-ko/qc/p8-notes-crop.png). Zero problems in the
edition. No edition files modified, nothing published. (The 6
TO-FILL bridges remain by design, pending post-event fill +
re-proofread, as in core-ja; they are not pre-written.)

## Four SHA recomputed — all match the assignment / KIT
- text 37,430 B 6e2527c87032966170fd357db96698ce89317755df23de4eea3e39167621727a
- print 793,827 B 41b7215bcc379d745ec5b98d74a894e1595c81e273d388e996cf91c10c2a81b2
- web 1,603,772 B cf2dbfeaad879a79217155d77f53959aaa9b1666cb31f11885dd51b843e7dc36
- ABSTRACT 424 B 98cba839fc1ed5abfe3813eb7c68119c5c73404f46dd5b29c2e42e5948fa4bb4

## Japanese core frozen
- freeze.py baseline (core-ja): 8/8 SVGs byte-identical, core
  unchanged. Scratch-copy rebuild of this edition: 8/8 SVGs
  byte-identical to shipped, TOTAL 150, zero FLOW/HEAD/BOX/OPTION
  warnings (flow ends P1-quiz 2524/2540, P4-ex 2580/2580,
  P8-keys 2366/2540).
- freeze.py diff core→edition rc=0: added CJK 3,275 = Hangul 3,258
  (Korean explanation layer) + ideographic space 7 + 『私の今年の漢字』
  quoted title (の×2, 私, 漢, 『』), 予測 in its own gloss note
  (予, 測), 「」 — all adjudicated, no new Japanese core text.
  Added Latin strings 2 (`85. A — JTB `, `99. × — JTB ` run
  fragments at Hangul boundaries). Removed strings are the Chinese
  explanation layer / run fragments of Japanese terms inside the
  old Chinese notes, re-segmented. (KIT's 3,288 / Hangul 3,271 is
  the pre-fix count; the two disclosed round-1 shortenings remove
  13 Hangul — documentation note only, edition text unaffected.)
- Map audit: 262 entries / 465 replacements (sum of counts = 465),
  every replacement in the explanation layer; 0 old Chinese strings
  remain in edition sources; simplified-Chinese-distinctive
  characters in text.md 0 (近/国/迎/与 hits are Japanese core kanji).
  The 2 map entries not verbatim in final sources are exactly the
  two disclosed round-1 shortenings (P1 sources line, P2 lucky-bag
  gloss; P1 line shortened the same way in published ja-en).
- Registry vs core (scratch dump_reg both sides): n/page/level
  identical 150/150, numbering continuous 1–150; pages
  {1:10,2:18,3:18,4:18,5:18,6:18,7:12,8:38}, levels A2 48/B1 75/
  B2 27, types 빈칸 채우기 50, 객관식 51, 연결하기 12, 문장 만들기 8,
  참/거짓 11, 빈칸 객관식 13, 번역 4, 작문 1. Key diffs vs core:
  137–140 (Korean translation keys, adjudicated correct against
  stems) + 150 (open-task key in Korean); all other 145 keys
  identical to core. Every key re-verified against stem/article/
  chart (21×16=336, 21+21=42, 3,808+81=3,889, chart
  69.9/64.7/61.7/49.5/39.9, 68.5 in 1998). Model writing = 150
  chars (prompt 150–200), identical to core.
- p8.py compare CLEAN: noted 150/150 both, missing=[], extra=0,
  uncertain=[], keydiff=[137,138,139,140]. P8 printed notes 1–150
  all visible on the crop, Korean, no footer intrusion; registry /
  print P8 / text.md three-way agree 150/150. P8 answer max
  baseline y=2514.92, min answer font 13.3 px (9.98 pt by
  style_check).
- 8 golden phrases: PHRASE=1 each in SVG blob, verbatim from this
  issue's own articles, page numbers correct (1/1/2/3/4/5/6/7);
  reader letter is the editor's example with disclosure in
  Japanese + Korean, theme 『私の今年の漢字』 kept, identical to core.

## Korean explanation layer P1–P8 read in full
- 해요체 consistent throughout (bridges -세요, captions -예요/-어요,
  당신은요? singular ×4, 여러분 0 in sources/SVG/text/PDF);
  noun-phrase glosses mirror core gloss style. Native phrasing;
  terminology consistent (면 for page, 역전경주, 하쓰모데, 섣달그믐,
  세뱃돈, 복주머니, 원일, 산가니치, 도시코시 소바, 포치부쿠로).
- No Chinese explanation residue (see map audit above); Japanese
  remains only as core text, headwords and quotes. Match-note ＝
  terms kept Japanese, glosses Korean.
- Gloss headwords all present in the printed text (往路 18, 復路 10,
  区間 16, 予選会 3, 大みそか 17, 帰省 10, 指定席 4, 参拝者 3,
  初売り 9, 福袋 15, 一般参賀 12, 曲目 12, 司会 2, 初出場 6,
  煩悩 3, 僧侶 2, 候補 4, 補欠 4, 実業団 3, 開幕 14, 準々決勝 2,
  準決勝 7, 相場 2, 目安 2, 忌み数 4, 貯金 2, 使い道 2, 推し 3,
  予測 17, 実績 8, 寄附 11, 決済 5, 割合 3).
- Qualifiers retained: 약 300만 명 (約…と言われます), 약 6시 50분
  (ごろ), JTB 숫자는 예측이에요. 실적이 아니에요 (予測/実績, notes
  85/98/99), 연인원 3,889만 명 (延べ), 신청서는 1월 10일까지
  도착해야 해요 (必着), 9일 연휴인 사람도 있어요, 많은 회사가
  1월 4일에 일을 시작해요 (多い).
- Furniture = W52 ja-ko same slot (VOL.9→10) + de-ko Korean-column
  precedent: footer `Lucerna　일본어 주간지 VOL.10　텍스트는 일본어
  해설은 한국어`, page line `제 {n} 면 / 총 8 면` 8/8, gloss prefix
  `해설 — `, `정답은 8면에 있어요`, P8 separator `— 제 {N} 면 —`,
  band subtitles Korean every page (badge pairing visible).

## Fonts, seams, geometry (all self-run)
- pdffonts print: Noto Sans/Serif CJK JP + KR only (plus
  Newsreader/UnifrakturMaguntia); web: Lucerna-prefixed JP + KR
  likewise. No SC/TC face anywhere; every font
  embedded/subset/ToUnicode = yes/yes/yes on both PDFs. Dual
  JP+KR layer verified; JP/KR glyph forms correct on all 8 cards.
- Seam scan bidirectional (Hangul↔non-Hangul, SVG run coordinates,
  true-ink bearings): 540 junctions, minimum ink gap 1.13 SVG
  units (0.85 pt), none below the 0.5 pt gate.
- Kinsoku: visual-line-start hits [] (ja-core-checks self-run;
  TO-FILL=6, VOL.10=10, VOL.9=0).
- occlusion_audit.py self-run: selftest OK, 0 flags, NEW vs core 0.
  boxtitle_check: 48 titles, 613 body lines, 0 DEFECT/OBSERVE/
  marginal. spill_sweep: 35 boxes, 177 candidates, 0 SPILL.
  style_check rc=0 (badges 141, mismatches none). pdf_edge_scan:
  8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web byte-identical 53,386 B (cmp clean);
  both PDFs 8 pages, 1462.5×2025 pt. Images CC0 as core, captions
  match pictures (microphone/osechi/Kiyomizu/Tokyo Tower).

## Markers, excerpt, dates, abstract
- TO-FILL 6 markers verbatim, same order as core (P1 Hakone
  winners; P3 Kōhaku order/result; P3 Record Taisho; P4 Hakone
  overall/seed; P4 New Year Ekiden; P4 university rugby semis),
  none pre-written. Counts: text.md 6, pdftotext print 6, web 6.
- .text.md internal-semantics grep all classes 0 (standalone
  serif/sans, colour codes, font names, SOP/proofread/lint/scratch/
  registry/FLOW/hidden_files terms; the one `.py` hit is the
  standard export header line, same as published ja-en).
- Excerpt donor verbatim: weekly-direct
  issues/2026-w53/2026-w53-ja-en frontmatter excerpt
  `箱根駅伝の往路は、1月2日に行われます。朝8時に東京の大手町を出て、箱根の芦ノ湖まで走ります。`
  matches KIT seed character for character and occurs in the
  edition text; exercises=150, vol=10.
- Weekdays verified TZ='Asia/Tokyo' date -d: Dec 28 Mon, 29 Tue,
  30 Wed, 31 Thu, Jan 1 Fri, 2 Sat, 3 Sun, 4 Mon, 10 Sun, 11 Mon
  — all match print + ABSTRACT.
- ABSTRACT.txt: native Korean single line, no ASCII double quotes,
  exercise frame (…을 소재로 한 연습 150문제, A2–B2 수준으로 일본어
  읽기를 배우는 한국어 독자를 위한 판), dates 2026년 12월 28일–
  2027년 1월 3일, topics all from this issue.

Scratch (logs, crops): /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-proof-ja-ko/
