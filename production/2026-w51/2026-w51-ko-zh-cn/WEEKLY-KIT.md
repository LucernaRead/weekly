# WEEKLY-KIT — 2026-w51-ko-zh-cn

Edition: Korean target × Chinese (Simplified) reader, VOL.8, week
14–20 December 2026. Slug `2026-w51-ko-zh-cn`.

**Status:** built, rendered, all gates green; self-proofread round 1
returned **0 findings** (`proofread-round1-self.md`); **not final** —
independent proofread follows. No commit, no push, no Discord.

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-ko/`
  (round-3 FINAL, 0 issues, 2026-12-07). Core print PDF 55,071,970 B,
  sha256
  `2ad68b31ffb3bfb6a144a0d2c4a3c00de798e6b8a6bcef8054d4879ae33b8108`;
  core web PDF 2,587,465 B, sha256
  `d9a8c8c41c9b936cccdf3d4fe3d02044f3ff240b31c6ddf6296c2bdcdf350e12`;
  core text.md 39,859 B, sha256
  `25270e7aaa0ee6e0747683708e95055cb245985fb2b5427f06470f95fb4f32bc`;
  core ABSTRACT.txt 348 B, sha256
  `d49197cf824d75839722d3456cd048278e5e1ab13c7897375dd176658159b633`.
- Reference: W51 en-zh-cn fan-out (its KIT, build sequence, gate set) —
  the same-native precedent; and the ko-en fan-out scratch for the
  ko-family patterns (`apply_map.py`, `render_driver.sh`, `dump_reg.py`).
- SOP: `hidden_files/w51/SOP-2026-w51.md`. Trend pool:
  `hidden_files/w51/trend-ko.md` (16 items, research 2026-12-07).
- Scratch (this build):
  `hidden_files/w51/scratch-fanout-ko-zh-cn-dec08/` (inventory.py,
  cjk-inventory.txt, map.json, apply_map.py + log, build.log,
  dump-reg.log, registry.json, freeze-baseline.log + freeze-baseline/,
  freeze-diff.json/.log, export.log, render_driver.sh, render.log,
  print.txt / web.txt / print-layout.txt / web-layout.txt, p8-extract.json
  / p8-compare.json + logs, occlusion.json/.log, boxtitle/ + log,
  spill/ + log, check_core.log, check_gloss.log, p8-baseline.log,
  qc/ crops + contact sheets).

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green
  `#37402f`, olive `#46581f`, goose-yellow `#f6e08e`; Noto Serif CJK KR
  (Korean), Newsreader (Latin); no gold / red-brown / near-black.
- Masthead: `Lucerna` (UnifrakturMaguntia) — Korean has no article, so
  no article is added (SOP §1). Footer: 「Lucerna　韩语周报 VOL.8
  LUCERNA KOREAN WEEKLY　正文韩语　讲解简体中文」; page line
  「第N版／共8版」; gloss prefix 「译注｜」.
- 8-page ladder (§4): P1 표지 / P2 생활 / P3 문화 / P4 스포츠 / P5 청년 /
  P6 깊이 읽기 / P7 말 공부 / P8 시험과 답.
- 150 exercises, unified continuous numbering, P8 answers generated from
  the registry (§5). P8 writing key prints as `150. ✓ …` by design
  (header: "带 ✓ 的为范文题").
- Images: Public Domain / CC0 only (§6), licences verified via the
  Wikimedia Commons API on 2026-12-07 (see `assets/CREDITS.md`, core).
- Print PDF: CairoSVG full render. Web PDF: `tools/webpdf.py`, text
  layer present (pdftotext bytes > 0, identical to print).

## Per-page contents

- **P1 표지 (A2, 10 ex.)** — Lead: 「LG 공장이 멈췄어요」 (LG Energy
  Solution cyberattack confirmed Sun Dec 6 dawn; all production
  pre-emptively halted; 7 of 15 facilities resumed by Mon Dec 7
  afternoon; 8 more preparing sequential resumption; LG CNS-managed
  cloud also showed intrusion suspicion; customers Tesla/GM). Numbers
  box (15 / 7 / 48.2 / 3.7 / 16). Week calendar Dec 14–20 (Signal ep 4
  Dec 14, ep 5 + Oscar shortlist Dec 15, two films Dec 16, rink + tax
  preview end Dec 18, Unhyeongung Dongji + sleep competition Dec 19–20).
  Contents; word of the week 「재가동」; battery photo + 「이번 주에
  확인할 일」 + brief box; lightning quiz (7–10). Exercises: 6 completion
  + 4 quiz.
- **P2 생활 (A2, 18 ex.)** — Flu surge (week 48, Nov 23–29: ILI rate
  48.2/1,000 outpatients, 6 consecutive rises, ~3.7× threshold 12.9;
  hospitalizations 1,356, 5 consecutive rises, ~2× last season peak 708;
  ages 7–12 highest 110.4; 65+ are 65%+ of hospitalizations;
  A(H1N1)pdm09; 65+ vaccination ~75%, lower than last year; free
  vaccination 6 months–14 yrs, pregnant, 65+ until Apr 30, 2027) +
  year-end tax preview (HomeTax, ends Fri Dec 18; period Oct 28–Dec 18;
  actual settlement after Jan 2027 simplified service; tax period ends
  Dec 31; pension savings/IRP, hometown donation before Dec 31;
  '13월의 월급'). Flu photo col 3; prevention box; 연말 달력 box; date
  strip (Dec 18/19/20/22). A 5 MC + B 5 completion + C 4 completion +
  D match 4.
- **P3 문화 (A2→B1, 18 ex.)** — Seoul Winter Festival (Dec 11–Jan 31,
  2027, 52 days, theme '판타지아 서울'; new: Seoul Plaza ice rink opens
  Fri Dec 18, fee 1,000 KRW; Seoul Light DDP main media facade Dec 17–31;
  K-dance finals Sat Dec 19 DDP; winter sleep competition Sun Dec 20
  18:00 DDP Art Hall 1, 300 participants) + tvN '두번째 시그널' eps 4–5
  Mon Dec 14 / Tue Dec 15 22:00 (Kim Eun-hee; Kim Hye-soo/Lee Je-hoon
  return; Ahn Jae-hong/Cho Woo-jin join; Cho Jin-woong footage
  controversy, AI replacement considered not applied; 8 episodes) + two
  films Wed Dec 16 (Avengers: Doomsday × Dune: Part Three, both 12+,
  ~150 min; Avengers first since Endgame 2019, Robert Downey Jr. as
  Doctor Doom; Dune is Villeneuve trilogy finale; same-day Korean SF
  '밤을 기다리는 사람들' 61 min; Netflix '더 드라마' Dec 16, '레이 건'
  Dec 18) + Jeon Do-yeon Oscar race ('가능한 사랑': Blue Dragon Best
  Actress Nov 25, 3rd overall; NY Film Critics Circle Best Actress Dec 1,
  first Asian actor; Korea's submission for 99th Academy Awards
  International Feature; 15-film shortlist announced local time Tue Dec
  15) + Dongji preview (solstice Tue Dec 22 05:50, lunar 11/14
  mid-Dongji; Unhyeongung event Sat Dec 19 11:00–16:00; patjuk,
  saealsim). Christmas photo col 3. A 5 MC + B 5 completion + C 4
  completion + D match 4.
- **P4 스포츠 (B1, 18 ex.)** — FC Seoul K League 1 champions (74 pts,
  22W 8D 8L, first title in 10 years since 2016, 7th overall; awards Mon
  Dec 7: Best 11 seven Seoul players, manager Kim Ki-dong, young player
  Son Jung-beom; MVP Ulsan Lee Dong-gyeong 13G 13A, 3 titles incl. most
  assists; top scorer Ulsan Yago 17G; Final A: Seoul 74, Daejeon 59,
  Ulsan 57, Gangwon 55 (50 GF), Jeonbuk 55 (49 GF), Incheon 52; Final B:
  Jeju 7th 54, Anyang 8th 53, Pohang 9th 45, Gimcheon 10th 44, Bucheon
  11th 33, Gwangju 12th 29) + relegation playoff (leg 1 Wed Dec 9 Seoul
  E-Land home, leg 2 Sat Dec 12 Gwangju World Cup Stadium; result
  placeholder line, TO-FILL #1) + coronation Nov 28 (Seoul 4–1 Daejeon,
  27,477 spectators, Son Jung-beom 2 goals) + KBO (KIA Kim Tae-gun, 37,
  3-year 25B KRW FA deal Mon Dec 7; Jeon Sang-hyeon 4-year 56B non-FA
  deal same day). Fixtures diagram: 4 boxes (Dec 5 / 6 / 9 / 12). Soccer
  photo col 3. A 5 MC + B 5 completion + C 4 past-tense conversions +
  D match 4.
- **P5 청년 (B1, 18 ex.)** — Jungkook featured on Code Kunst 'Love Is
  Blind' (Prankstar double title, released Thu Dec 3 18:00, ~6 hours
  standing recording, #1 Korea YouTube trending Sun Dec 6) + Mon Dec 14
  releases (Seventeen Jeonghan × Yamada Ryosuke 'Afterglow', Kim Ji-woong
  first EP 'NOISE IN BLUE'; Chuu Christmas single 'Christmas Tree' Tue
  Dec 8) + year-end concerts Dec 18–20 (DAY6 'The Present' KSPO Dome;
  Jaurim 'MIDNIGHT EXPRESS 2026-2027' Olympic Hall; Wave to Earth
  Hwa-jeong Gym, Dec 18 extra show added after sell-out; Kyuhyun Asia
  tour Jangchung; Lee Chan-won 'Chance Thanksgiving' KINTEX) + SBS Gayo
  Daejeon preview (Dec 24–25, 30th anniversary, first 2-day edition, 44
  teams, fan applications closed Dec 2 23:59) + Hanyang University essay
  AI cheating (caught Sun Nov 29, arrest warrant Wed Dec 2 Seoul Eastern
  District Court; mini camera/phone/storage device; also admitted AI
  cheating at Sungkyunkwan Nov 22 and Gachon pharmacy Nov 29; method:
  phone hidden in restroom, AI-solved answers memorized) + 2027 fortune
  searches surging. A 5 MC + B 5 completion + C 4 completion + D 4
  sentence-making.
- **P6 깊이 읽기 (B2, 18 ex.)** — 「배터리가 멈추면, 무엇이 멈출까요?」
  (LG deep read + LG status table: 15 total / 7 resumed Dec 7 PM / 8
  preparing) + stock-price-suppression prevention law (passed Wed Dec 2,
  PBR <0.8 listed firms, applies from Jan 2028, 1-year grace) + 2027
  budget 825 trillion KRW (4.1 trillion above government draft) + Nov
  exports $121.6B (monthly record) + Nov CPI +2.7% YoY + drone appeal
  (Seoul High Court Fri Dec 4, Yoon Suk-yeol and Kim Yong-hyun each 23
  years; 1st instance 30 years, reduced; Cho Hee-dae impeachment push
  same day). A 5 table-reading MC + B 5 MC + C 4 completion + D 4
  true/false.
- **P7 말 공부 (A2/B1/B2, 12 ex.)** — A2 `-(으)면` (condition), B1
  `-기 전에 / -은 후에` (order), B2 `-는 바람에` (unexpected cause);
  error clinic (15곳 중에 spacing; 독감를→독감을; 스케이트장이
  열었어요→열렸어요; 금요일는→금요일은); frame `~아야/어야 해요`;
  reader corner with editor's example letter (from 하은, about the ice
  rink + flu mask) + disclosure in Korean and Chinese (no real letter
  arrived; promise carried to VOL.9); rink 1893 photo; 8 本周金句, all
  verbatim from this issue's own articles; next-week preview VOL.9 (SBS
  Gayo Daejeon results, Christmas, Dongji Dec 22, letters/best writing).
  4+4+4.
- **P8 시험과 답 (all, 38 ex.)** — A 연표 8, B 일반 8, C mini-reading 4
  (하은이's week story), D 造句 4, E 翻译 4 (Q137–139 KO→ZH, Q140 ZH→KO),
  F match 4, G dialogue cloze 5 (학교에서), H writing 1 「12월 18일
  금요일, 나의 하루」 + model text (151 chars, within the 150–200 range).

## Translation scope

- **Identity fan-out.** The ko core was built with Simplified Chinese as
  its explanation layer, so there was nothing to translate into zh-cn:
  map.json holds 0 entries. Verified by inventory (`inventory.py`,
  `cjk-inventory.txt`): 464 CJK literals in the build sources, 0
  Traditional-only characters, 0 Latin explanation furniture. The only
  `Page ` hit is the shared exporter's internal section label in
  `textmd.py`, also present in the en-zh-cn reference text.md.
- Translated (already Chinese in the core, kept byte-identical): masthead
  furniture (「韩语周报 VOL.8」「正文韩语　讲解简体中文」), gloss prefix
  「译注｜」, exercise type names (完成句子/单选/词汇配对/完形单选/造句/
  句型转换/判断/翻译/写作), instructions (填空/改写/把词和说明配对/
  把词和释义配对), match-set labels, quiz instructions, Readers' Corner
  promise + disclosure, P8 ANSWERS header / page separators / 「选项：」,
  footer left/right, P1 kicker + learners' line, P7 golden-sentence
  Chinese glosses, P8 key Chinese notes.
- Kept Korean (byte-identical to core): section heads, band subtitles,
  box titles, article paras, captions + credits, TO-FILL placeholder
  line, P7 language-column paras, golden-sentence attributions, example
  letter body, model text, cloze/dialogue passages, writing instruction.
- **ABSTRACT.txt rewritten** in Simplified Chinese (was Korean in the
  copied core file) — see FIX-LOG.md F2. 422 bytes, 1 line, 0 ASCII
  double quotes; contains masthead, target language, A2–B2, 150
  exercises, real topics only.

## TO-FILL (inherited from the core, none filled)

1. **Relegation playoff result (Dec 9 / Dec 12)** — P4 box carries the
   honest Korean placeholder line 「승강 플레이오프 결과는 인쇄 시점에
   채워요」 (no literal TO-FILL marker in print). Fill the result +
   winner at print time; the P4 box and the fixtures diagram stay valid
   either way.
2. **VOL.9 carry-overs** (not TO-FILL for this issue): SBS Gayo Daejeon
   results, Christmas, Dongji Dec 22, genuine reader letters / best P8
   writing.

## W50 promises honoured (SOP §10, via the core)

From `hidden_files/w51/w50-promises.md` (Korean section, 5 items),
all honoured in the core and carried byte-identical into this edition:

1. Ice rink opens Fri Dec 18 (Seoul Plaza) — P1 calendar + brief, P3
   lead section, P7 quote, P8 Q117/Q149.
2. Two films open Tue Dec 16 (Avengers: Doomsday × Dune: Part Three) —
   P1 calendar + quiz Q10, P3 films section, P8 Q116.
3. SBS Gayo Daejeon Dec 24–25 — preview only: P5 가요제 section +
   next-week preview, P7 preview box. Results promised for VOL.9.
4. Christmas — P3 Christmas photo + 크리스마스 달력 box, P7 preview.
5. Reader letters / best P8 writing — F-MAIL rule: only letters the user
   sends directly count; none arrived, so P7 prints a fresh editor's
   example letter (from 하은, ice rink + flu mask) + disclosure in Korean
   and Chinese; promise carried to VOL.9.

## Build / repro commands

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-ko-zh-cn
# translation map (identity) + path repointing
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-ko-zh-cn-dec08/apply_map.py
# build SVGs (venv python; ~6 min under load)
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
# registry dump
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
# text export (same invocation as the core KIT)
/home/hatch/workspace/weekly-git/tools/venv/bin/python textmd.py . 2026-w51-ko-zh-cn 2026-w51-ko-zh-cn.text.md "Lucerna 韩语周报 VOL.8 — LG 사이버 공격 · 독감 · 두번째 시그널"
# render (memory + lock gated: free -m ≥500 MB; mkdir tools/render.lock.d,
# write owner.txt, render, remove owner.txt + rmdir immediately after)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
# web PDF + text layer
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL8-web.pdf
```

Render was driven by
`scratch-fanout-ko-zh-cn-dec08/render_driver.sh` (5 s tight foreground
poll, 480 attempts; run 1 exhausted without claiming, run 2 claimed
21:50:50Z). Memory gate passed at both claims (855 MB / 913 MB
available). Lock released by the driver's own trap; no other holder's
lock was touched. See FIX-LOG.md F5.

## Measurements (this build, 2026-12-08 20:07–22:02 UTC)

- run.py: rc=0, zero warnings, TOTAL 150 exercises, MODEL 151 chars.
  Flow ends (identical to the core's): P1-headline 1761/1828,
  P1-weekend 2094/2290, P1-quiz 2491/2540; P2-feature 716/1540, P2-ex
  2342/2580; P3-feature 1081/1560, P3-ex 2234/2580; P4-feature 897/1180,
  P4-ex 2053/2580; P5-feature 1106/1560, P5-ex 2225/2580; P6-feature
  948/1180, P6-ex 2282/2580; P7 a2 1056, b1 1145, b2 1145 (bottom 1560;
  photo top 1180 — 35px clearance), col3 ends 1718.32, photo ends
  1631.8, teaser ends 2460.32; P8-ex 531/1252, P8-keys 2351/2540.
  0 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- TOTAL 150. By page: 1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38.
  By level: A2 50 / B1 73 / B2 27. By type: 完成句子 48, 单选 52,
  词汇配对 16, 完形单选 13, 造句 8, 句型转换 4, 判断 4, 翻译 4, 写作 1.
- P8 model: 151 chars. P8 answer min font: **9.975pt** (floor 9.75pt,
  measured on the print PDF with PyMuPDF, 1,339 spans — identical count
  to the core; answer-zone 897 spans min also 9.975pt, median 9.975pt).
- **P8 true last baseline: 2514.92 px = 1886.19 pt** (measured from the
  P8 SVG `<text y>` maxima below the footer hline, confirmed from the
  print PDF span origins: 1886.19140625 pt; footer hline at 2580 px =
  1935 pt → **48.8 pt clear**). Not a flow cursor, not a bbox-bottom.
- Print PDF `Lucerna-VOL8.pdf`: 55,071,970 bytes, sha256
  `2ad68b31ffb3bfb6a144a0d2c4a3c00de798e6b8a6bcef8054d4879ae33b8108`
  — **byte-identical to the core print PDF**.
- Web PDF `Lucerna-VOL8-web.pdf`: 2,587,458 bytes (< 7 MB), sha256
  `86ea0f9da646ae7f764e11dc9da7b34a90eb35a248d50206c142ee41b82f0f2c`
  — 7 bytes smaller than the core's web PDF; the difference is inside a
  subsetted-font stream (fontTools nondeterminism), text layer unaffected
  (see FIX-LOG.md F3).
- Text export `2026-w51-ko-zh-cn.text.md`: 555 items, pages 1–8, 39,859
  bytes, sha256
  `25270e7aaa0ee6e0747683708e95055cb245985fb2b5427f06470f95fb4f32bc`
  — **byte-identical to the core text.md**.
- ABSTRACT.txt: 422 bytes, sha256
  `79900d17efca58b0603d502de1957e49d00ff613cebda4b33a9233fb767e718c`
  (rewritten in Simplified Chinese; core's was 348 B Korean).
- Text layer: pdftotext print vs web byte-identical (51,185 bytes raw;
  92,509 bytes `-layout`).

## Gates (this build, 2026-12-08 — all on the rebuilt artifacts)

- `tools/freeze.py baseline` (core rebuild): **8/8** byte-identical.
  Hashes: p1-pyoji `4e7d08a03c43cd75`, p2-saenghwal `f5cf1c3c2c1bddb9`,
  p3-munhwa `cbecb01837d50171`, p4-seupocheu `be58f05faf13ba1e`,
  p5-cheongnyeon `2f6c09f4b6779949`, p6-gipi `b9587b1add706ce9`,
  p7-mal `c93ea30aab69b5f3`, p8-siheom `383464e8d6210b96`. Core
  integrity: shipped core SVGs unchanged by the run.
- Edition SVGs vs core SVGs: **8/8 byte-identical** (same hashes).
- `tools/freeze.py diff` (core → edition, `--strict-cjk`): **+0/−0 on
  every page; added CJK 0; added Latin 0**; rc=0.
- `tools/p8.py extract`: noted set **150 of 150**. `compare` (core P8 vs
  edition P8): **CLEAN** (missing=[], extra=0, keydiff=[]).
- Registry three-way check: edition registry vs core `reg.json`:
  **0 diffs, 150/150** (page/level/type/key/note identical).
- `tools/occlusion_audit.py`: **0 flags** (selftest OK: all 6 planted
  classes fired, clean controls silent).
- `tools/boxtitle_check.py`: **101 titles, 1073 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal.**
- `tools/spill_sweep.py`: **56 boxes, 406 candidates, 0 SPILL,
  406 OBSERVE.**
- `check_core.py`: rc=0; gloss fails **0**; P7 phrases **8/8 verbatim**;
  orphan issues **0**; dates verified (12-14 Mon, 12-15 Tue, 12-16 Wed,
  12-17 Thu, 12-18 Fri, 12-19 Sat, 12-20 Sun, 12-06 Sun, 12-07 Mon,
  12-03 Thu, 12-02 Wed, 12-04 Fri, 12-22 Tue, 12-24 Thu, 12-25 Fri,
  12-09 Wed, 12-11 Fri, 12-31 Thu — all re-checked with `date -d`,
  Asia/Seoul).
- `check_gloss.py`: 16 misses — identical to the core's 16 adjudicated
  false positives, same three classes: instruction-line strings ×8
  ('빈칸에 알맞은 말을 넣으세요' ×5, '문장을 과거형으로 바꾸세요',
  '말을 바른 순서로 놓아 문장을 만드세요', '문장이 맞으면 맞다');
  dictionary-form vs inflected form ×1 ('배출하다' — prose has
  배출했어요); wrap-split ×7 ('방청 신청', '선제 중단', '피해 규모',
  '전년 동월', '-기 전에', '-은 후에', '-는 바람에' — every one
  verified present as a contiguous character sequence in reading order
  on its page).
- Text layer: pdftotext print vs web byte-identical (51,185 bytes raw;
  92,509 bytes `-layout`).
- Leakage scan: 0 hits for `TO-FILL` / `TODO` / `FIXME` / `VOL.7` /
  `W50` / `2026-w50` / `VOL.6` / `W49` / `2026-w49` in SVG text nodes,
  in print/web extracted text, in `.text.md`, and in `ABSTRACT.txt`.
  (Raw-byte `W50` substrings inside base64 image data only — not text,
  not visible.)
- D2 (mandatory): trailing-space fix inherited from the core's
  `svglib.py` unchanged; re-verified on this edition's own rendered
  cards (crops in scratch `qc/`): P3 `DDP, 보신각,` space visible; P5
  `'Afterglow', 김지웅의 첫 EP` space visible; P5 `DAY6 스페셜` space
  visible; P8 key Q81 `DAY6 콘서트는` space visible. See FIX-LOG.md F4.
- Visual sweep: all 8 rendered cards read (contact sheets P1–P4,
  P5–P8 in scratch `qc/`) — no overflow, overlap, truncation, orphan,
  wrong image, or footer intrusion; P7 B1/B2 columns end well above the
  rink photo; P7 golden-sentence attributions in-column, tight to their
  quotes. (Pixels are the core's round-3-verified renders; this sweep
  re-confirms on this edition's own cards.)

## Trend / fact sources

All facts from the trend pool (research 2026-12-07):
`goals/lucernaread-social-media-operations/hidden_files/w51/trend-ko.md`
(16 items, ranked). No scores, winners, or grade cuts invented; fixtures
and releases are written as scheduled (예정/목표). Tense judged at
build/press time (Dec 7): events ≤ Dec 7 in past tense; Dec 8–20 as
scheduled/future (예정). Same source list as the core KIT (LG
cyberattack, flu surge, '두번째 시그널', films Dec 16, FC Seoul /
K League, Jeon Do-yeon Oscar race, year-end tax preview, Seoul Winter
Festival, year-end concerts, Hanyang AI cheating, drone appeal /
Cho Hee-dae, stock law / budget, Jungkook / Dec 14 releases, KBO Kim
Tae-gun, 2027 fortune searches, Dongji preview).

## Images

Same six images as the core (byte-identical, reused): `battery.jpg`
(P1, CC0, Sevenethics), `flu.jpg` (P2, Public domain, CDC / F. A.
Murphy 1976), `christmas.jpg` (P3, CC0, Striker9498), `soccer.jpg`
(P4, Public domain, Bain News Service), `rink1893.jpg` (P7, Public
domain, William Notman & Son 1893), `ski.jpg` (P8, CC0, Kalatpadai).
All licences verified via the Wikimedia Commons API on 2026-12-07
(see `assets/CREDITS.md`). Captions honestly describe each photo and
label file photos 「자료 사진」.

## Proofread record

- Self-proofread round 1: `proofread-round1-self.md` in this directory.
  Full read of the 1,129-line text export + 8-card visual sweep + D2
  crops. **0 findings.** Non-defect observations (inherited from core
  round 3, recorded there): P1 quiz Q9 distractor C 「100.5명」 is the
  sanctioned stale-value distractor; P8 C Q127 「AAA를 봐요」 and P8 G
  Q145 「수능」 are marginal distractors; P6 table 「국내외」 odd wording,
  not factually wrong; P1 tagline awkward but intentional; 65% sentence
  is a verified lower-bound claim; print PDF is fat (55 MB, slimming
  runs only via the `run_build.py` wrapper — coordinator decision).
- Fixes made in this round: ABSTRACT.txt rewritten in Simplified
  Chinese (FIX-LOG.md F2). No content fixes.
- Independent proofread: **required before FINAL** — not done here.
  The core's proofread files (`proofread-round1/2/3.md`) in this
  directory are the CORE's records, kept for provenance; they do not
  certify this edition.

## Files

- `2026-w51-ko-zh-cn.text.md` (39,859 B)
- `ABSTRACT.txt` (422 B)
- `Lucerna-VOL8.pdf` (55,071,970 B)
- `Lucerna-VOL8-web.pdf` (2,587,458 B)
- `WEEKLY-KIT.md` (this file)
- `FIX-LOG.md`
- `proofread-round1-self.md`
- `svg/` (8 SVGs), `cards/` (8 PNGs), `assets/` (6 images + CREDITS.md)
- Build sources: `content12.py`, `content34.py`, `content56.py`,
  `content7.py`, `content8.py`, `bslib4.py`, `svglib.py`, `run.py`,
  `render.py`, `dump_reg.py`, `textmd.py`, `check_core.py`,
  `check_gloss.py`
- Core proofread records (kept, provenance only):
  `proofread-round1.md`, `proofread-round2.md`, `proofread-round3.md`

## Not done here (per brief)

No commit, no push, no fan-out beyond this edition, no Discord.
Completion ≠ final draft — an independent proofread round follows.
