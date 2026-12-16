# Self-proofread round 1 — 2026-w52-ru-zh-cn (builder, not independent, not FINAL)

Scope: full explanation layer read against core-ru sources; Russian body
frozen (source diff symmetric per file, only explanation lines changed:
content12 76/76, content34 86/86, content56 95/95, content7 49/49,
content8 63/63, bslib4 3/6 incl. NOTE_RIGHT, render 2/2; svglib/run
identical). Simplified Chinese written natively from the Russian core,
never converted from zh-tw.

Checks done:
- Facts: New Year countdown week; main tree decoration finished 22 Dec;
  Kremlin children's tree opens 25 Dec; 28–30 Dec still work/school;
  holidays 31 Dec–10 Jan (11 days, back 11 Jan); 25 Dec working day,
  Christmas 7 Jan. All match core KIT.
- Weekdays verified with date -d (Europe/Moscow): 21 Dec Mon, 22 Tue,
  23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 28 Mon, 30 Wed, 31 Thu;
  1 Jan Fri, 7 Jan Thu, 10 Jan Sun, 11 Jan Mon; 6 Feb 2027 Sat.
- TO-FILL: 19 occurrences preserved verbatim in SVG and text.md,
  with deadlines, identical count to core.
- Qualifiers kept: 只能实名 (only named tickets), 400多场活动,
  约1300, 从9:00起, 自2027年2月6日起, 到1月10日（含当日）,
  从第20名升到第9名, 两个月走65座城市, 装饰将于12月22日完成.
- Number format zh-cn: 1200卢布 / 1250卢布 / 27米 / 11天 / 12月25日,
  no spaces inside Chinese numbers.
- Person/tense: imperative notes keep 命令式; verb notes use
  infinitive → form; no person shift in glosses.
- Golden phrases: 8 quotes verbatim Russian, Chinese gloss + page
  第N版; check_core golden 8, BAD 0 (8th on P7 only, as core).
- Masthead badge: 正文俄语　讲解简体中文 on P1 strip; footer
  Lucerna　俄语周报 VOL.9　正文俄语　讲解简体中文 + 第N版／共8版.
- text.md first line contains Lucerna / 俄语周报 / VOL.9 / theme;
  box titles present (304 blocks).
- CJK font layer: _D5_READER="cjk", SC face auto-indexed in svglib;
  Cyrillic measured/routed in Noto Serif/Sans, Chinese in Noto Sans/
  Serif CJK SC. pdffonts checked after render (see KIT).
- Heads: bilingual band/box/section heads; 6 heads kept Russian-only
  where Chinese would exceed column width (HEAD TOO WIDE gate):
  D СОБЕРИТЕ ПРЕДЛОЖЕНИЯ (P3/P5), A КАЛЕНДАРЬ И ДИАГРАММА,
  C СОЕДИНИТЕ ПРЕДЛОЖЕНИЯ, B2 ВЫХОДНОЙ И ПРАЗДНИК.
- Orphan line-starts: CJK wrap class, reduced from 16 to 11 entries
  by shortening credits/clinic lines; remaining are punctuation
  line-starts in narrow columns (W51 precedent: 28, non-blocking).
- Answers: registry 150, p8 compare CLEAN keydiff=[]; notes re-read
  against keys (dates, numbers, verb forms).

Verdict: builder self-check complete; independent proofread still
required (SOP §8). Not FINAL.

## Takeover addendum (2026-12-15, second builder)
- Ported CJK -kern wrap measurement + Chinese kinsoku into svglib.py
  (Latin/Cyrillic measurement unchanged); rebuilt: only p5/p7 SVG
  changed, TOTAL 150, zero warnings, P7-a2 flow +1 line (1190/1560).
- Orphan scan now 6, all false positives (closing-punctuation runs at
  x=1493.9–1733.1, column starts 1461.5: run boundaries, not line
  starts; verified on cards). True p5 orphan fixed by kinsoku.
- Gates re-run all RC 0: check_core BAD 0, occlusion 0 flags,
  boxtitle 0, spill 0 SPILL, p8 compare CLEAN 150/150 keydiff=[],
  freeze diff added CJK 2,398 (explanation layer).
- Rendered under render lock (MemAvailable 960/1108/829 MB):
  print 1,044,674 B (raw 4,739,094 → q80 2,369,202 → font_dedup),
  web 957,003 B (raw 1,738,396 → q80), web diff worst 0.000363
  ≤0.0005, print diff worst 0.000061, pdftotext print=web 63,635 B,
  TO-FILL 19 in text.md/SVG/pdftotext.
- pdffonts: SC faces only for Chinese; Noto Serif Cyrillic; seam
  scan 62 seams, min gap -0.06 pt, no ink overlap. P8 min font
  9.75 pt, last content bottom 1920.9 pt.
- 8 cards viewed in full: clean. Still builder self-check, not
  FINAL; independent proofread required.
