# NOT FINAL — proofread-independent-round1 — 2026-w52-ja-zh-tw (VOL.9)

Independent proofread (fresh, skeptical; read-only except this report).
Read SOP, weekly-git AGENTS.md, W52 proofreader brief, KIT, builder
round1, SYNC-LOG. Full round: text.md in full, 8 cards visually,
PDF text vs core-ja, all 150 answer notes vs core, gates re-run.

## Issue (1)

1. **P7 reader-letter TC note breaks "VOL.10" across lines.**
   Rendered (card p7 + pdftotext): 「上一期最佳作文尚未收到，將刊登於VOL.1」
   / next line 「0。新主題是《我的今年漢字》。」 The Latin token is split
   VOL.1|0 with no hyphen, readable as VOL.1 then a stray 0; the Japanese
   line above (VOL.10に載せます) and the P7 preview heading (VOL.10) are
   intact, so this is a TC-layer line-break defect, not a text error.
   Fix: shorten/rephrase the TC note (or force break before VOL.10) so
   VOL.10 stays whole; re-render and re-proof. Builder round1 noted it
   as "typographic only" — not accepted for a zero-issue round.

No other issues found.

## Verified clean

- Four SHA recomputed, all match dispatch/KIT exactly: text
  `29208557…c385c` 39,722 B; print `4b0dd80c…5f4d` 1,003,912 B;
  web q80 `75b4f9d2…ec04` 1,895,953 B; ABSTRACT `1b1c0b77…d084` 354 B.
  ABSTRACT single line TC, no ASCII quotes, VOL.9/A2–B2/150題 present.
- First line: 刊名/VOL.9/主題 present; masthead badge 正文日語　講解繁體中文
  and footer pairing visible on all 8 cards.
- Japanese core frozen: kana/golden phrases (8 phrase quotes exactly 1
  each on P7, verbatim from own articles), TO-FILL=5 verbatim with dates
  (P1 M-1, P3 紅白曲目, P4 花滑/駅伝/天皇杯), VOL.9=10, VOL.8=0.
- TC layer sentence-by-sentence vs Japanese: qualifiers kept
  （全日本花式滑冰錦標賽在12月24日開始；紅白21+21、特別企劃2另計，Q31 A=42組；
  優勝=冠軍；風物詩=季節性的風物；冬至；男女各58所學校；品目 kept as
  商品品項/個品目；までに含當日 in P7 clinic, frame 請在……之前完成
  （含期限當日）, Q19 最遲12月27日（含當日）寄出；Q96 到4月為止）.
  P7 letter disclosure complete （範例信非真實來信/上一期最佳作文尚未收到/
  VOL.10/新主題《我的今年漢字》) apart from issue 1. Q96 已宣布範圍
  (4,144 known by April) kept. No shortening dropping a qualifier, no
  added facts found in glosses, gold-sentence translations, or the 150
  answer notes (all re-derived vs core; translation keys 137–140 correct
  TC). Simplified-leak scan: 0 (only Japanese 国/来 and TC-valid 卡）.
- Numbers rechecked: 45,473/218,570=20.8%, 45,473/17,076≈2.7,
  (7.5−5.6)/7.5≈25%, 21+21=42, model essay 152 chars. Weekdays via
  `TZ=Asia/Tokyo date -d` all agree (Dec 14 Mon … Jan 10 Sun).
- Fonts: pdffonts print+web JP+TC only, no SC (dual-CJK layering).
  pdfinfo 8+8 pages; pdftotext print==web byte-identical 51,759 B
  `39b74f39…074`.
- Gates re-run by me: occlusion_audit selftest OK, 0 flags, NEW vs core
  0; boxtitle_check 35 titles/499 body lines 0 DEFECT/0 OBSERVE/0
  marginal; spill_sweep 35 boxes/153 candidates 0 SPILL; p8 compare
  CLEAN 150/150, missing=[], extra=0, uncertain=[],
  keydiff=[137,138,139,140]; freeze diff rc=0, added CJK 956 (TC layer),
  added Latin 1 on P7 (the VOL.10 split of issue 1); ja-core-checks
  kinsoku [], TO-FILL 5. Cards: no overflow/overlap/footer intrusion,
  box right edges clean, seams clean, images+credits match captions.

Verdict: NOT FINAL — 1 issue (P7 VOL.10 line break). Fix and re-proof
a full round.
