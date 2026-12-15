FINAL — 2026-w52-ko-ja independent proofread round 2 (2026-12-14, fresh dispatch, skeptical pass)

Full round, zero findings. All 8 cards viewed page by page; full text.md
(1,135 lines) read; P8 answer notes checked in rendered PDF; gates re-run
by this proofreader (not taken from KIT).

## Four SHA recomputed (match dispatch + KIT exactly)
- text.md 41,492 B 45e28b6feabae875e4cae6bf5a79e2dddbbabb6fc05daa0536b3dfbc0fe6d71d
- print PDF 757,531 B 44b522b98338539ae61c6772091fee4025bd539cfd7281f4ec8a94c262f441c6
- web PDF 1,617,333 B b2e733671f695fc1e640c8599e5c339202de4f61b811c83aba0d300d667d494c
- ABSTRACT 532 B 9ab719f2453a316c86ace9315fe036859bc160be254400063cde08574e0b4b0e
- core text 39,888 B cd5d874757e20fedde99efbab9fa42847d0923f518ef88490987cc37b962f1ef (frozen)

## Gates re-run
- occlusion_audit: selftest fired, 0 flags, NEW vs core 0. Negative-gap
  CJK boundary log reviewed (worst ink -3.1px inherited Korean/Latin,
  Japanese layer -2.6px); no visible abutment on any card.
- boxtitle_check: 107 titles, 0 DEFECT / 0 OBSERVE / 0 marginal.
- p8 extract 150/150; compare CLEAN, missing=[], extra=0,
  keydiff=[137,138,139] only.
- freeze diff: added Latin strings 3 (SBS confirmation box, re-wraps),
  all explanation layer; no unexplained Korean-core change. Hangul-token
  diff core vs edition = translated instructions/title + Q140 key only.
- pdftotext print = web byte-identical, 55,993 B (>0). 8 pages each.
- check_core rc0 (gloss 0, quotes 8/8); check_gloss 3 hyphen-headword
  false positives (-부터/-까지/-이래), same as core.
- Registry: 150, A2 50 / B1 73 / B2 27. TO-FILL 7, same dates/order as core.

## Focus checks
- Dual font faces: pdffonts print+web = Newsreader, Noto Serif/Sans CJK
  KR, Noto Sans CJK JP (+ Serif JP on P8), UnifrakturMaguntia. No SC face,
  no single-face default. SVG family census confirms KR core / JP gloss.
- 연휴: 連続した休み系 throughout (incl. ABSTRACT, P7 quote, Q140 stem);
  連休 0; 祝日 only in 공휴일=公式の祝日.
- 가요대전/지수 first-time scope: 年末の歌謡祭（歌謡大戦）の司会が初めて
  (Q74/Q112); 안유진 5年目の歌謡大戦の司会 kept.
- 의사환자 분율: 外来患者1,000人あたり in all 4 notes (Q89/90/95/127);
  접종률 対象者全体の割合; 68.4% 入院患者全体の.
- 연장 전반 = 延長前半3分 (Q48 + match note).
- P6 banner インフルエンザ入院、7年で最多 (hospitalization subject);
  1,738 stated with 2020年1月第2週1,956人以来 caliber, no record claim.
- Deadline inclusive: 締切日は12月23日（出発の2日前まで）,
  出発の2日前までに申し込む.
- Tense/生放送/集市: 生放送 (gloss+Q30/Q44), market 13時～21時,
  22時まで; past/future 公開されました/配信開始されます checked.
- Q137-139 Japanese keys correct; Q140 JA→KO stem
  「金曜から日曜までは3日間の連続した休みです。」 natural, key
  「금요일부터 일요일까지 사흘 연휴예요.」 correct and verbatim from
  core/P7 quote. Judgment: accept — parallel to core's reader→KO Q140,
  deliberate direction, not a defect.
- ABSTRACT: Japanese single line, no ASCII double quotes, masthead/
  target/A2-B2/150/topics present.
- KIT is this edition's own; builder self-proof proofread-round1.md present.
- Dates/weekdays verified date -d Asia/Seoul (Dec 21 Mon - Dec 27 Sun).
- Visual: no overflow/overlap/truncation/footer intrusion; badges and
  footers Japanese (第{n}ページ／全8ページ); images match captions.

Note (non-finding): freeze added-CJK recount 3,740 vs KIT's 3,744 —
counting-method difference only; edition files unchanged, SHA above.
q80 raster-diff claim (print max 0.000083, web max 0.000278) taken from
KIT; raw renders deleted, text layer byte-identical verified directly.

Verdict: FINAL.
