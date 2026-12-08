# Proofread — round 1 (self) — 2026-w51-zh-tw-ja

Edition: 2026-w51-zh-tw-ja (Traditional Chinese target × Japanese native reader), VOL.8, week 2026-12-14 – 2026-12-20.
Source: FINAL core `core-zh-tw` (independent round-3 proofread, 0 issues). This round checks the fan-out layer (Japanese explanations) and the rendered product.
Date: 2026-12-07. Proofreader: fan-out agent (self).

## Method
- Full read of the exported text (`2026-w51-zh-tw-ja.text.md`, 61,001 B) against the core text.
- All 150 registry notes compared pairwise ZH (core) vs JA (edition) — keys, numbers, dates, names.
- All 18 glosses compared pairwise EN (core) vs JA (edition).
- Freeze diff adjudication (added CJK / added Latin), P8 extract + compare, occlusion audit, boxtitle check, spill sweep.
- Target-text identity check: every removed/added string is explanation-layer or a wrap fragment of it; no article, stem, key, number or date changed.

## Findings — 3, all fixed

1. **P3 flow overflow (build 1).** Japanese glosses ran ~230 px long; the P3 match set spilled past the content bottom (`!! FLOW OVERFLOW [P3-main]`, ended y=2946 vs bottom 2560). Fixed by shortening the four P3 glosses (same facts, fewer lines). Build 2: P3-main ends y=2357, zero overflows.
2. **P2 spill (build 2).** The "你呢？" grey paragraph ran 3 lines in Japanese (box holds 2); last line spilled 14.8 px below the box and crowded the weather box below (spill_sweep: 2 SPILL). Fixed by shortening the paragraph to 2 lines ("暖かい冬はいい？悪い？LINEは電話番号を登録した？書いて送って。"). Build 3: 0 SPILL.
3. **Gloss mistranslation (round-1 read).** P1 gloss 1: "台北の河川公園でも見られ" — 河川 is wrong for 河濱公園 (riverside park; the article itself says 河濱公園). Fixed to "台北の河濱公園でも見られ". Build 5: only p1-front.svg changed (sha 8c521acd…); p2–p8 byte-identical to build 3/4.

## Verified — no defects
- **150/150 keys** identical to the core (p8.py extract 150/150, compare CLEAN, keydiff=[]). Ex. 71 key 周杰倫 unchanged (the 周杰倫 vs MrBeast ambiguity from core round 3 is not a defect).
- **150/150 notes** read pairwise: every number, date, name and arithmetic result matches the Chinese source (22:00, 150/hr, 3200ファエトン, 31–32°C, 14°C, 12月8日, 12月31日23時59分, 1,000コイン, 249元, 57点, 500元, 9,000/19,000/2.8万人, 2027年2月19日, 32−17＝15, 40＋5＝45, 249＋249＝498, 10×5＝50, etc.). No factual error in the Japanese layer.
- **18/18 glosses** read pairwise: all facts match (dates, counts, prices, venues, team names). The LINE gloss correctly keeps "買ったもの" and "友だちリスト" — they are in the article (貼圖、代幣、買過的東西、聊天紀錄、好友名單), not additions.
- **Target text byte-identical** to the core: freeze-diff removed/added strings are all explanation-layer (glosses, notes, heads, box titles, bylines, footers) or wrap fragments of Japanese strings (e.g. fragments of the unchanged MODELO essay re-wrapped after the "範文：" → "モデル解答：" prefix change).
- **TO-FILL carried over, exactly one:** P2 weather box — daily temperatures Dec 14–20 (CWA 1-week forecast not out until ~Dec 13). Text: "12月7日現在、まだ寒気団は来ていない。12月14日ごろに気温が下がる見込み。12月14〜20日の毎日の気温はTO-FILL：中央氣象署の週間予報が出てから補う。" No temperatures invented. Box title: "本週天氣　天気（待補）".
- **F-MAIL carried over:** editor's example letter (lt) and deferral disclosure (lt2) stay Chinese per W50 precedent; only lcn translated ("編集部の見本の手紙であり、本物の手紙ではない。約束はVOL.9に持ち越す。").
- **Reader-facing rules:** no internal labels/codes/week numbers/"cover"/language-country kickers on reader-facing pages; title does not contain the masthead name; P1 headline stays 「今晚流星雨，抬頭就能看」; explanations fully in Japanese; no international politics.
- **SIMP_ONLY:** checks.py SIMP_ONLY_HITS [] (国/学 removed from the set — standard Japanese shinjitai, W50 precedent).

## Judgment calls (not defects)
- Monet note/gloss render "全票500元" as "当日券/当日500元" (advance 400 / day-of 500). The number 500 is correct and consistent between gloss and note; the full-vs-day-of nuance does not affect any answer (ex. 40/122 key = 500). Left as is.
- 劉德華 venue rendered "紅磡体育館" (formal name) for 紅館; team names transliterated (領航猿→パイロッツ, 獵鷹→ファルコンズ, etc.).

## Gates (final build 5)
- run.py: TOTAL 150 (A2 44 / B1 74 / B2 32; P1 10, P2–P6 18 each, P7 12, P8 38); zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE. All flows end above their bottoms (P8-keys 2387/2560).
- checks.py: PASS (8 quotes ×2, SIMP_ONLY_HITS [], chart dots P4/P6 exact).
- freeze baseline: 8/8 SVGs byte-identical.
- freeze diff --strict-cjk: rc=1 (expected for a Japanese edition — added CJK is the Japanese layer). Adjudicated PASS: added CJK 4,363 = kana-dominated (independent recount 4,262 = 3,018 kana + 1,030 kanji + 214 punct; top chars は/の/る/に/で/ン), SIMP_ONLY delta none; 37 added Latin strings are all fragments inside Japanese sentences (LINE, Facebook, MIRROR, TPBL, SNS, TO-FILL, VOL.9, 14°C/32°C, 17m, Spotify Wrapped, arithmetic/key-line fragments).
- p8.py extract: 150/150. p8.py compare vs core: CLEAN, keydiff=[].
- occlusion_audit: 0 flags (selftest OK).
- boxtitle_check: 24 titles, 1,091 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal.
- spill_sweep: 42 boxes, 158 candidates, 0 SPILL, 158 OBSERVE (adjacency candidates, same non-spill class as the core's 151 OBSERVE).

## Verdict
**PASS — zero findings remaining.** The edition is ready for the coordinator's insert step. The render (print + web PDFs) and visual card check are the only steps not yet done at the time of writing; their results are recorded in WEEKLY-KIT.md.
