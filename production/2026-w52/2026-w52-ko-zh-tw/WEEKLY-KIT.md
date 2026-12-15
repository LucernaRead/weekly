# WEEKLY-KIT — 2026-w52-ko-zh-tw (VOL.9)

Edition: Korean target × Traditional Chinese reader, issue
2026-12-21 (Mon) – 2026-12-27 (Sun), VOL.9, 8 pages. Fan-out of
core-ko round-3 FINAL (2026-12-14), ko family last edition. Builder
self-proofread round 1 complete (`proofread-round1.md`); **not
final** — independent proofread follows. No insert, no commit, no
push, weekly-direct untouched.

## Source / core verification

Core four SHA recomputed before and after work, matching dispatch:
text 39,888 B cd5d874757e20fedde99efbab9fa42847d0923f518ef88490987cc37b962f1ef;
print 725,160 B 13fff154091eda55fbbd9ada58011da399c8a573bb76b862c12d28349d8db958;
web 1,494,217 B ac66fdc60cffc3306ece7fa757b86e25b67e755af794c26f333e48b7c02f68e6;
ABSTRACT 320 B 491789d0e15820131185c8e086c2ac6e005faadc0554f2aa454f3810d5565dd1.
TO-FILL 7 markers carried verbatim (same dates/order as core KIT
items 1–6); 150 exercises.

Korean core frozen verbatim: Hangul multiset per page identical
core vs edition SVG text (1292/1362/1328/1080/1287/1069/1023/1293,
diff empty). Explanation layer rewritten natively in Traditional
Chinese (Taiwan usage), not converted from the Simplified edition
(ko-zh-cn referenced for structure/defect list only): 261 map
entries / 357 replacements, count-verified two-phase (scratch
`build_map.py` + `map.json` + `apply_map.py`), plus ABSTRACT
rewritten natively and the svglib changes below.

## Spec

- 1950×2700, SOP §1.1 colours; masthead `Lucerna` (no article);
  footer 「Lucerna　韓語週報 VOL.9　LUCERNA KOREAN WEEKLY　正文韓語
  講解繁體中文」; page line 「第N頁／共8頁」; gloss prefix 「譯註｜」.
- Dual CJK font layering: Korean runs Noto Serif/Sans CJK KR,
  Traditional-Chinese explanation runs Noto Serif/Sans CJK TC
  (TTC KR=1, TC=3), Latin Newsreader. SVG family census: KR serif/
  sans + TC serif/sans + Newsreader + UnifrakturMaguntia only.
  pdffonts both PDFs: KR + TC faces, 0 SC, 0 JP.
- 150 exercises (P1 10, P2–P6 18 each, P7 12, P8 38; A2 50 / B1 73 /
  B2 27), answers from registry on P8, model 158 chars. Types:
  完成句子 48, 單選 52, 詞彙配對 16, 句型轉換 4, 造句 8, 判斷 4,
  完形單選 13, 翻譯 4, 寫作 1.
- Contents as core-ko (Christmas Friday 3-day 연휴, SBS 가요대전
  30th first two nights 12-24~25 44 teams, 동지 12-22, 광주FC
  survival, OTT/season songs, KDCA week-49 flu deep read + chart,
  P7 -에/-부터-까지/처음으로·-이래, P8 test + answers).
- P7 B1 head 「B1　'-부터 -까지' — 기간　期間」 matches the period
  column content (coordinator correction 2026-12-14); no
  預訂與考試 in any column head.

## Defect-class sweep (counts in edition sources + ABSTRACT)

- 연휴 = 連休 x16 (incl. ABSTRACT, Q140 三天連休, gloss
  連休（連續休息日）); 假期 0, 橋假 0. 공휴일 = 國定假日.
- 首次 scope: SBS歌謠大戰首次連辦兩晚 x5 (+1 with full
  12月24日、25日兩晚 in Q31 note, +ABSTRACT); 智秀首次主持年末
  歌謠慶典 x2; 首次辦兩天 0.
- 의사환자 분율: 每1,000名門診患者 x5 (54.1 x3, 125.9, 7-week);
  每千人 0.
- 접종률: object-population share stated (對象人群 x4, gloss
  接種率（對象人群占比）).
- 연장 전반 = 加時上半場 x2.
- Flu: P6 banner + ABSTRACT + P7 note carry 住院患者1,738人，
  2020年1月第2週1,956人以來最高; 七年最多/紀錄 0 in Chinese layer.
- Deadline inclusivity: 含當日 x9; 最遲…（含當日）截止 x2.
- Tense/modality: confirm box 將在演出結束後報導 (future, full
  two-night dates); 已於 x8 (上映/播出/發行/舉行/開放/發布);
  新片預定12月23日上映 (scheduled, not asserted).
- 생방송 = 直播; Han River market 13:00–21:00 x3 (Q38, match
  note, ABSTRACT). 고위험군 = 高危族群.
- Numbers: 1,738 / 1,956 / 1,000名 / 13:00–21:00, dates unspaced.
- text.md box titles complete (558 items, pages 1–8).

## Build / repro

Python `/home/hatch/workspace/weekly-git/tools/venv/bin/python`;
render under `tools/render.lock.d` atomic claim + owner.txt,
MemAvailable 1,354MB at claim, own lock released (first render
killed by a service restart mid-cards; full render re-run).

    cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ko-zh-tw
    python run.py
    python dump_reg.py <scratch>/reg.json
    python textmd.py . 2026-w52-ko-zh-tw 2026-w52-ko-zh-tw.text.md "Lucerna 韓語週報 VOL.9 — 크리스마스 · 가요대전 · 동지"
    python render.py
    python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <scratch>/web-raw.pdf
    python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw.pdf> <print-jpeg.pdf>
    python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-jpeg.pdf> Lucerna-VOL9.pdf
    python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw.pdf> Lucerna-VOL9-web.pdf

svglib.py changes: (1) TC layering for Han runs in serif and sans
(serif_tc/sans_tc, TTC index 3); (2) run advance + text_w use
unkerned per-char widths with an advance cache (CairoSVG draws
unkerned; PIL/raqm kerned width under-advanced the next run at
CJK boundaries).

## Gates (final build)

- run.py rc 0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE. Flow ends P8-keys 2366/2540.
- freeze.py baseline 8/8 byte-identical, core SVGs unchanged;
  diff: added strings all explanation-layer rewrites/rewraps,
  added Latin 24 adjudicated (SBS splits, rewrap fragments).
- p8.py extract 150/150; compare CLEAN, missing=[], extra=0,
  keydiff=[137, 138, 139] (translation keys only).
- occlusion_audit 0 flags (selftest fired), NEW vs core 0.
- boxtitle_check 104 titles, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep 52 boxes, 0 SPILL.
- Boundary ink scan (unkerned per-char, 3,068 CJK boundaries):
  worst ink gap -0.17pt; advance gaps ~0.
- check_core gloss fails 0, P7 quotes 8/8 verbatim, orphan 0;
  check_gloss 11 instruction-line/hyphen false positives (same
  classes as core). Dates verified (check_core date list).
- PDFs 8 pages, 1462.5×2025pt; pdftotext print = web
  byte-identical (51,412 B > 0); TO-FILL 7 in extracted text.
- Web JPEG q80 render diff max 0.000278 ≤ 0.0005 (no q85 needed);
  print slim diff max 0.000083. Print 802,591 B (<1MB).
- P8 answer min font 9.98pt; last answer baseline 1897.76pt
  (2530.3px), 37.2pt clear of footer rule.
- Visual: all 8 cards viewed; no overflow/overlap/truncation/
  footer intrusion; P6 banner and P7 B1 head （期間） fit.

## Deliverable hashes

- text 2026-w52-ko-zh-tw.text.md: 40,056 B,
  sha256 4954f90f047bf16d0a655d48ddab00001f257054c5cd20320ce5c53829c15453
- print Lucerna-VOL9.pdf: 802,591 B,
  sha256 2f4fa5ab63522f5eb4f0134e6f6a3d1cd78183a12cf6c707947ea5ec43581fea
- web Lucerna-VOL9-web.pdf: 1,580,733 B,
  sha256 530dddf304cf30e9339e60f39c28d287e50f6a38e5ecf3f48e53ae1d88a76fc7
- ABSTRACT.txt: 423 B, single Traditional-Chinese line, no ASCII
  double quotes,
  sha256 6442536498a643b723b2c88e7325145856981b24a6e3ebbb22350f8527770a5f

## TO-FILL (carried, 7 markers / 6 items)

1. 가요대전 results/times [TO-FILL 2026-12-25] P3 rail.
2. KDCA week-50 flu [TO-FILL 2026-12-18] P6.
3. Christmas V리그/KBL matchups [TO-FILL 2026-12-25] P4.
4. Ski reopening dates [TO-FILL 2026-12-20] P4.
5. KBS 연예대상 MCs [TO-FILL 2026-12-26] P3.
6. Film/OTT dates [TO-FILL 2026-12-25] P3 + P5.

Images: same 6 PD/CC0 as core (assets/CREDITS.md). Core proofread
records kept for provenance; they do not certify this edition.
