FINAL

# W53 en-ja (The Lucerna 英語週刊 VOL.10) — Independent proofread, round 2

Independent proofreader (fresh, skeptical pass). No files changed except
this report; nothing published. Read in full: SOP, proofreader brief,
edition WEEKLY-KIT.md, builder proofread-round1.md, trend-en.md, and the
full text export (2,589 lines) page by page, with the Japanese
explanation layer read against the frozen English core.

## Verdict basis — zero findings

### Four SHA recomputed (match builder/KIT exactly)
- text `2026-w53-en-ja.text.md` 67,647 B
  `807e2f72253bc43822eba6a24c009ef2ba3db68c4a9a1d2a934653f3923161cb`
- print `The-Lucerna-VOL10-en-ja.pdf` 983,824 B
  `eab567588af8bbb7a5e0c4267f1accecb78c9123d66bfbb5c67d53bfe7192dcf`
- web `The-Lucerna-VOL10-en-ja.web.pdf` 806,755 B
  `9ddafa8c6ccd14b43d7dd0f501a627f1cfaca44b8c74ea29d416f8c6c5c6b484`
- ABSTRACT `ABSTRACT.txt` 598 B
  `cbe39e17a766c2d3d4ab9f6332faf01519cd0385cec98c0ad4357c5b8f4dbc10`
- Core-en four SHA also recomputed and match the KIT (text 52,945 B
  `b3017ca0…`, print 805,937 B `eeff3427…`, web 355,971 B
  `b3535452…`, ABSTRACT 467 B `9b8e281a…`); core round 6 verdict FINAL.

### Mechanical gates re-run by proofreader (scratch-proof-en-ja/)
- freeze diff rc=0: added CJK 3,406 chars (Japanese layer), added Latin
  309 run/rewrap fragments. Removed strings (490 lines) inspected page
  by page: explanation/furniture/notes and rewrap fragments only; no
  core article, headline, stem or key removed. English frozen.
- p8 compare CLEAN: core noted 73, edition noted 73, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- occlusion_audit 0 flags (selftest planted classes all fired).
- boxtitle_check: 29 titles, 320 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal.
- spill_sweep: 45 boxes, 221 candidates, 0 SPILL, 221 OBSERVE.
- pdftotext print vs web byte-identical (53,658 B each, non-empty);
  TO-FILL count 8 in text export, print and web.
- pdfinfo both 8 pages, 1462.5 x 2025 pts.
- Build re-run in scratch copy only (never in the edition dir):
  run.py TOTAL 150, MODEL 94, no FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE; all 8 produced SVGs byte-identical to shipped.
  Core build copy likewise 8/8 identical (freeze baseline).
- Registry dumped from scratch copies for core and edition: 150 each;
  n/page/level/key identical for all 150 (pages 10/17/18/18/18/18/12/39;
  A2 60 / B1 68 / B2 22); only type names and notes are Japanese.

### Japanese explanation layer (read page by page)
- Natural, consistent polite style (あなた / 〜ましょう; no 君);
  particles and verb forms checked throughout; no English explanation
  residue (no "Note:"/"Fill in"/"Rewrite"/"Match the words"/"Options:"
  strings remain; English appears only as core text, quoted examples,
  headwords and proper names).
- Furniture vs W52 en-ja verbatim where the slot is the same, VOL 9->10:
  英語週刊, subtitle 英語テキスト　日本語の解説 — 日本語読者のための版,
  footer 英語テキスト　日本語解説, "{n} / 8 ページ", gloss prefix
  "注 — ", kicker トップ記事, exercise type/instruction names
  (選択問題/文の完成/言葉のマッチング/書き換え/空欄補充/グラフ読解/
  対話/間違い直し/言い換え/ライティング/ゴールデンセンテンスの空欄),
  Japanese dates/times (2026年12月28日–2027年1月3日, 午後9時,
  1月3日（日）). The P1 strap is shorter than W52
  (週に1回 without 本物の生活を、英語で) because the W53 core strap
  itself dropped "Real life, in English" — adjudicated not a defect.
- Writing prompt carries 「正解は一つではありません。モデル文は下記。」
  (the W52 *-ja published form), verified on the rendered P8 card.
- Gloss headwords all occur in the text (countdown, fireworks,
  vantage point, resolution, Hogmanay, fixture, honour, service,
  challenge, bank holiday, the bells, first footing, ceilidh,
  transfer window, quarter-final, comeback, vineyard, citation,
  medal). All 8 golden sentences occur exactly twice.
- Literal-simple explanation phrasing (e.g. 約束を開いたまま,
  〜を取ります, date notes of the form 12月31日の木曜日です) matches
  the established W52 en-ja house style and mirrors the frozen core's
  own simple-English notes; adjudicated not defects.

### CJK / typesetting
- SVG font census: Newsreader 2164, Noto Sans CJK JP 563,
  Noto Serif CJK JP 297, UnifrakturMaguntia 1 — JP face only, no
  SC/TC/KR. pdffonts (print and web): Newsreader, UnifrakturMaguntia,
  Noto Sans/Serif CJK JP only, all embedded/subset/unicode.
  Explanation layer is JP-face, core is Latin; 301 distinct kanji all
  set in the JP face (no wrong-glyph face mixing found on cards).
- Builder's three claimed fixes verified on the rendered cards:
  P4 caption has no line beginning with ・; P1 caption no longer
  splits ライトアップ (word removed, wrap clean); P8 Latin->CJK
  overstrike gone — zoom crops of the full P8 answer block
  (qc/crop-p8-answers-left.png, crop-p8-answers-right.png) show clean
  junctions (matchesはare, fireworksはlight, Thursday（大晦日…).
- Whole-book CJK<->Latin/digit junction geometry scan (PyMuPDF char
  boxes, print PDF): L->C n=38, C->L n=69, D->C n=91, C->D n=69;
  no negative gap (no overstrike) in either direction.
- Kinsoku: no line begins with ・/。/、/）/」 on the 8 cards; caption
  and instruction wraps checked visually (generic mid-word katakana
  wraps in narrow columns, as in W52, are not kinsoku violations).
- All 8 cards visually inspected: no overflow, overlap, footer
  intrusion; images match captions and credits (Sky Tower, English
  Bay postcard, Edinburgh Castle, Alexandra Palace, Sydney Harbour
  bridge at edge, Samuel Johnson); P6 has no photo, as in core.

### Content, answers, facts
- All 150 answers re-checked by hand against stems, articles and
  chart, including arithmetic: timezone conversions (Auckland midnight
  = 11 a.m. London, Sydney = 1 p.m., Toronto = 5 a.m. Jan 1),
  60 hours rest, £5m total / £1m winner, 1,157 honours / nearly nine
  in ten, 31 days, 107th swim, 18 United Cup countries, 628 nautical
  miles. Numbering 1-150 continuous; contents/cross-references and
  level badges match the registry and core.
- Dates/weekdays re-verified with `date -d` (Europe/London):
  Dec 21 Mon, Dec 25 Fri, Dec 26 Sat, Dec 28 Mon, Dec 29 Tue,
  Dec 30 Wed, Dec 31 Thu, Jan 1 Fri, Jan 2 Sat, Jan 3 Sun,
  Jan 4 Mon, Jan 5 Tue — all as printed. Facts agree with trend-en.md
  (four midnights, Hogmanay, fixtures, darts, World Juniors, United
  Cup, Rhythm and Vines/Gisborne sunrise 5:46, parade, Dry January /
  Veganuary, Polar Bear Swim, honours); no international politics,
  no US-news lead.
- TO-FILL: 8 boxes, lines byte-identical to core and in the same
  order (T1/T2, T7, T2, T1, T6/T7, T3/T4, T5, T8); nothing
  pre-written; no answer depends on a TO-FILL result.
- Insert seed excerpt verified verbatim in the text export:
  "On Thursday, December 31, four cities count down to midnight.
  Auckland goes first: lights on the Sky Tower from 9 p.m., then
  fireworks at midnight, in summer."; exercises=150.
- ABSTRACT: Japanese, single line, no ASCII double quotes, exercise
  frame 「今週の話題を素材にした150問の練習」; every named topic
  (four cities' New Year's Eve, Hogmanay, Dry January/Veganuary,
  Premier League, darts final, World Juniors, Australian summer
  tennis, New Year Honours), VOL.10, dates, 8 pages and A2-B2
  verified against this issue.
- Reader surface carries no internal semantics (no SOP/proofread/
  geometry/freeze/scratch wording); only the inherited TO-FILL
  markers remain, as in core.

## Conclusion
One full independent round, zero findings. FINAL.
