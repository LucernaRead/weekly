# Self-proofread round 1 — 2026-w52-ru-zh-tw (builder takeover, not independent, not FINAL)

Scope: predecessor builder was killed by restart drain after SVG/text/gates;
takeover verified existing progress, rebuilt from source, re-ran all gates,
rendered under the shared lock, viewed all 8 cards. Russian body frozen
against core-ru FINAL; explanation layer Traditional Chinese (Taiwan usage),
authored natively, not converted from Simplified.

Checks done:
- Core FINAL (proofread-round4-independent) four SHA match core KIT exactly:
  text f8295e32…09f5 74,591B, print 4c965ecf…ae2 596,250B,
  web 15ea7954…ba 569,015B, ABSTRACT 72a2bceb…dc 700B.
- Source diff vs core symmetric, explanation lines only: content12 70/70,
  content34 72/72, content56 86/86, content7 46/46, content8 54/54,
  bslib4 3/7 (footer/badge/NOTE_RIGHT), render 2/2, svglib 7/35
  (TC face index + CJK line-break pull rules). No Russian body line changed.
- Facts: New Year countdown; main tree decoration to finish 22 Dec;
  Kremlin children's tree 25 Dec; 28–30 Dec work/school; holidays
  31 Dec–10 Jan, 11 days, back 11 Jan; 25 Dec working day, Christmas 7 Jan.
- Weekdays date -d (Europe/Moscow): 21 Mon, 22 Tue, 23 Wed, 24 Thu,
  25 Fri, 26 Sat, 27 Sun, 28 Mon, 30 Wed, 31 Thu; 1 Jan Fri, 7 Jan Thu,
  10 Jan Sun, 11 Jan Mon; 6 Feb 2027 Sat. All match print.
- TO-FILL 19 verbatim in SVG, text.md and pdftotext (same count as core).
- Qualifiers kept: 只能記名購票 (ABSTRACT), 400多場活動, 約1,300, 自9:00起,
  自2027年2月6日起, 從第20名到第9名, 兩個月走65座城市,
  裝飾將於12月22日完成 (golden note + ABSTRACT, takeover fix).
- Person/tense: imperative notes keep 命令式 (сравните/выбирайте/приходите);
  verb notes infinitive + tense label → form; no person shift.
- Cyrillic word spacing: text layer spaces correct; tight small-line
  spacing inherited from core (core round4 observation), not introduced here.
- Golden phrases 8 verbatim Russian + 繁中 gloss + 第N版; check_core BAD 0.
- Masthead badge 俄語正文　繁體中文講解; footer Lucerna　俄語週報 VOL.9
  正文俄語　講解繁體中文 + 第N版／共8版. text.md first line carries
  Lucerna / 俄語週報 / VOL.9 / theme; box titles present.
- TC font layer: svglib _tc_index, Noto Serif/Sans CJK TC; pdffonts shows
  NotoSerifCJKtc / NotoSansCJKtc (print) and Lucerna…CJKTC (web), emb/sub/uni.
- Cards P1–P8 viewed full: no overflow/overlap/footer intrusion/clipping;
  right-edge notes inside margin (NOTE_RIGHT); images match captions/credits.
- Answers: registry 150, p8 compare CLEAN keydiff=[], noted set 150/150.

Verdict: builder self-check complete; independent proofread still required
(SOP §8). Not FINAL. No insert/commit/push; weekly-direct untouched.
