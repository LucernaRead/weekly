# WEEKLY-KIT — 2026-w52-ko-zh-cn (VOL.9)

Edition: Korean target × Simplified Chinese reader, issue
2026-12-21 (Mon) – 2026-12-27 (Sun), VOL.9, 8 pages. Fan-out of
core-ko round-3 FINAL (2026-12-14). Builder self-proofread round 1
complete (`proofread-round1.md`); independent round 4
(`proofread-round4-independent.md`) NOT FINAL on P7 B1 head;
fix takeover 2026-12-14 applied (see FIX-LOG.md); **not final** —
fresh full independent proofread follows. No insert, no commit, no push, weekly-direct
untouched.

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
diff empty). Only the Chinese explanation layer was swept/rewritten
(57 map entries / 61 replacements, count-verified two-phase;
scratch `map.json` + `apply_map.py`), plus ABSTRACT rewritten
natively and the svglib unkerned-advance fix below.

## Spec

- 1950×2700, SOP §1.1 colours; masthead `Lucerna` (no article);
  footer 「Lucerna　韩语周报 VOL.9　LUCERNA KOREAN WEEKLY　正文韩语
  讲解简体中文」; page line 「第N版／共8版」; gloss prefix 「译注｜」.
- Font layering: Korean runs Noto Serif/Sans CJK KR, Chinese
  explanation runs Noto Sans CJK SC (TTC KR=1, SC=2), Latin
  Newsreader. pdffonts both PDFs: KR + SC faces present, no JP/TC.
- 150 exercises (P1 10, P2–P6 18 each, P7 12, P8 38; A2 50 / B1 73 /
  B2 27), answers from registry on P8, model 158 chars.
- Contents as core-ko (Christmas Friday 3-day 연휴, SBS 가요대전
  30th first two nights 12-24~25 44 teams, 동지 12-22, 광주FC
  survival, OTT/season songs, KDCA week-49 flu deep read + chart,
  P7 -에/-부터-까지/처음으로·-이래, P8 test + answers).

## Defect-class sweep (counts in edition sources)

- 연휴 = 连休（连续休息日）; 假期 0, 桥假 0; Q140 三天连休.
- 首次 scope: 首次连办两晚 family x6 in PDF (P7 quote, Q31,
  Q43 match, Q109, Q139 key, Q143 match), of which only Q31
  carries full 12月24日、25日 dates (首次连办12月24日、25日两晚);
  ABSTRACT separately 首次于12月24日、25日连办两晚;
  智秀首次主持年末歌谣庆典 x2; 首次办两天 0. Q29 note 两晚.
- 의사환자 분율: 每1,000名门诊患者 x5 (54.1 x3, 125.9, 7-week);
  每千人 0.
- 접종률: object-population share stated (对象人群 x4, gloss
  接种率（对象人群占比）).
- 연장 전반 = 加时上半场 x2.
- Flu: P6 banner + ABSTRACT + P7 notes carry 住院患者1,738人，
  2020年1月第2周1,956人以来最高; 七年最多/纪录 0 in Chinese layer.
- Deadline inclusivity: 含当日 x9; 最迟…（含当日）截止 x2.
- Tense: confirm box 将在演出结束后报道 (future, full two-night
  dates); Q32 已于12月16日上映; 已于 x8 total (播出/上映/发行/
  举行/开放/发布).
- 생방송 = 直播 x3; 现场直播 0. Han River market 13:00–21:00
  (Q38, match note, ABSTRACT). 고위험군 = 高危人群.
- Numbers: 1,738 / 1,956 / 1,000名 / 13:00–21:00, dates unspaced.
- P7 B1 head: B1 '-부터 -까지' — 기간　期间 (round-4 fix;
  all band/box/column heads re-checked against Korean column
  content, no other mismatch). text.md box titles complete
  (558 items).

## Build / repro

Python `/home/hatch/workspace/weekly-git/tools/venv/bin/python`;
render under `tools/render.lock.d` atomic claim + owner.txt,
MemAvailable >=500MB gate at claim (fix render claimed
2026-12-14T22:41:07Z after tight polling), own lock released.

    cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ko-zh-cn
    python run.py
    python dump_reg.py <scratch>/reg.json
    python textmd.py . 2026-w52-ko-zh-cn 2026-w52-ko-zh-cn.text.md "Lucerna 韩语周报 VOL.9 — 크리스마스 · 가요대전 · 동지"
    python render.py
    python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <scratch>/web-raw.pdf
    python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw.pdf> <print-jpeg.pdf>
    python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-jpeg.pdf> Lucerna-VOL9.pdf
    python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw.pdf> Lucerna-VOL9-web.pdf

svglib.py change: run advance + text_w use unkerned per-char widths
(CairoSVG draws unkerned; PIL/raqm kerned width under-advanced the
next run at CJK boundaries), with an advance cache.

## Gates (final build)

- run.py rc 0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE. Flow ends P8-keys 2366/2540.
- freeze.py baseline 8/8 byte-identical, core SVGs unchanged;
  diff: added strings all explanation-layer edits/rewraps, added
  Latin 12 adjudicated (SBS splits, rewrap fragments).
- p8.py extract 150/150; compare CLEAN, missing=[], extra=0,
  keydiff=[139] (translation key only).
- occlusion_audit 0 flags (selftest fired), NEW vs core 0.
- boxtitle_check 104 titles, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep 52 boxes, 0 SPILL.
- Boundary ink scan (unkerned per-char, 3,050 CJK boundaries):
  worst ink gap -0.17pt (core worst -2.45pt); advance gaps ~0.
- check_core gloss fails 0, P7 quotes 8/8 verbatim, orphan 0;
  check_gloss 11 instruction-line/hyphen false positives (same
  classes as core). Dates verified `date -d` Asia/Seoul.
- PDFs 8 pages, 1462.5×2025pt; pdftotext print = web byte-identical
  (51,327 B > 0); TO-FILL 7 in extracted text.
- Web JPEG q80 render diff max 0.000278 ≤ 0.0005 (no q85 needed);
  print slim diff max 0.000083. Print 727,409 B (<1MB).
- P8 answer min font 9.98pt; last answer baseline 1897.76pt
  (2530.3px), 37.2pt clear of footer rule.
- Visual: all 8 cards viewed; no overflow/overlap/truncation/
  footer intrusion; P6 banner and P7 B1 head fit.

## Deliverable hashes

- text 2026-w52-ko-zh-cn.text.md: 40,041 B,
  sha256 7adea63c64cb37ec4b7233a46929ec16c5c98c2cff0b06c0d65cb90c63fb9167
- print Lucerna-VOL9.pdf: 727,409 B,
  sha256 5d9a4b1e08b4657fcb8f9f307f9139a88b8a4651668005ebcaa5e3c69b08df6f
- web Lucerna-VOL9-web.pdf: 1,500,155 B,
  sha256 661116e52adf94f298edbf16f4099373c17a500564a5016940ce565831f7ff93
- ABSTRACT.txt: 423 B, single Chinese line, no ASCII double quotes,
  sha256 e97501c091727796bcecb9b256290089accc131d645dabf7dea0e02f5d0e0568

## TO-FILL (carried, 7 markers / 6 items)

1. 가요대전 results/times [TO-FILL 2026-12-25] P3 rail.
2. KDCA week-50 flu [TO-FILL 2026-12-18] P6.
3. Christmas V리그/KBL matchups [TO-FILL 2026-12-25] P4.
4. Ski reopening dates [TO-FILL 2026-12-20] P4.
5. KBS 연예대상 MCs [TO-FILL 2026-12-26] P3.
6. Film/OTT dates [TO-FILL 2026-12-25] P3 + P5.

Images: same 6 PD/CC0 as core (assets/CREDITS.md). Core proofread
records kept for provenance; they do not certify this edition.
