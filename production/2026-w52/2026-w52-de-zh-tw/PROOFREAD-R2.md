# PROOFREAD R2 (independent) — 2026-w52-de-zh-tw

Verdict: NOT FINAL — 2 defects, both Traditional Chinese explanation wording on P7. No other findings in a full round.

## Defects

1. P7 FEHLERKLINIK, sinken/steigen note: 「sinken 是下降，steigen 是上升。14.60 比 13.90 多——所以工資是上升。」
   「工資是上升」is ungrammatical written Chinese (上升 is a verb here; needs no 是, or 是上升的). Core: "also steigt der Lohn". Should read e.g.「所以工資上升」/「所以最低工資上升」. Note also 工資 for Mindestlohn is loose but understandable; the grammar is the defect.
2. P7 intro first sentence: 「這一版屬於語言：三堂小課……」
   「屬於語言」(belongs to language) mistranslates the idiom "Diese Seite gehört der Sprache" = this page is devoted to language. Should read e.g.「這一版專講語言」/「這一版是語言專版」.

## Verified clean (full round, rendered 8 cards + print/web PDF)

- Four SHA/bytes recomputed, all match dispatch and KIT: text 44,323B 6e1d4a69…f8048; print 868,531B 8718ec91…846b9; web q80 615,008B ebc5e4ac…b931; ABSTRACT 411B 2907b84d…93ae.
- German frozen vs core-de: freeze diff removed strings are only furniture/gloss/bridge/clinic-note/answer-note segments, no article/stem/option/key sentence altered. Sternsinger 20*C+M+B+27 with "Die Zahlen 20 und 27 stehen für das neue Jahr 2027"; Adventskranz caption drei violetten/einer rosa, photo shows four flames, three violet + one rose; Deutschland singt Wed 23 Dec (weekdays rechecked Europe/Berlin: 21 Mon, 23 Wed, 24 Thu, 27 Sun, 29 Tue, 31 Thu, 1 Jan Fri, 8 Jan Fri).
- Same-string sweep: P6 DIE ZAHLEN label is "44 von 83" (restored); answer notes Q6/Q90/Q126 keep 83票中的44票; article/Q90/Q126 stems keep German form. No other same-literal damage found in added/removed string sets.
- Explanation layer sentence-by-sentence vs core: Pfand scoped to cup deposit refundable on return (P3 gloss + vocab + Q36), not conflated with the 5-Euro Glühwein price; Euro clinic keeps scope (no -s plural ein/fünf Euro, die Euros only colloquial); geheim = 誰投了什麼票，沒有人可以知道 (secret ballot, who voted how unknowable; at-least-five other-faction votes remain in frozen core); Grundform = 原形 in both bridges (P4 Komparativ, P6 Grammatik) and Q95 note 原形→第三人稱單數, never 原級. Gold-sentence second elements, 你呢？ boxes (person consistent 你, tense preserved), VOL.10 teaser (frozen German), reader-letter label/defer/invite (TO-FILL 10 deadline semantics preserved), number formats in reader layer (4.60歐元, 36.5%, 3,539歐元, 5560億歐元, 1600萬 trees Q20 without 人, 12月21日在12月27日之前 Q58) all check.
- Simplified residue: distinct-CJK inventory of text+ABSTRACT (443 chars) is Traditional/shared only; unambiguous Simplified-only probe clean (黑 is shared glyph). No conversion artefacts.
- Exercises: registry 150, continuous 1–150, page {1:10,2:18,3:18,4:18,5:18,6:18,7:12,8:38}, levels A2 69/B1 68/B2 13, types as KIT; page/level/key identical to core 150/150, 92 notes translated and each rechecked (incl. Q51 四站都有女子組, Q85 多70歐分, Q91 5560億歐元, Q112 焦點在事件本身, Q150 key frozen offene Aufgabe / 自由評分).
- Gates re-run by proofreader: occlusion_audit selftest OK, 0 flags (0 NEW vs core); boxtitle_check 30 titles/291 body lines, 0 DEFECT/0 OBSERVE/0 marginal; spill_sweep 32 boxes, 0 SPILL, 99 OBSERVE adjudicated non-spill on cards; p8 compare CLEAN, core 150 noted = edition 150 noted, missing=[] extra=0 uncertain=[] keydiff=[]; freeze diff rc=0, added CJK 2,168, added Latin 230 strings — both as KIT.
- Fonts: pdffonts print+web show Noto Serif/Sans CJK TC faces only (tc/TC), no SC/JP/KR; Newsreader + UnifrakturMaguntia. Right-edge ink and CJK↔Latin seams checked on all 8 cards: no overlap/clipping (byline Lucerna 編輯部 spaced); gloss line-wraps split some CJK words (e.g. 體/育場) but no kinsoku violation.
- PDFs: both 8 pages, 1462.5x2025 pts; pdftotext print = web byte-identical, 44,969B, sha256 3df85df4…9b14, web text layer present. TO-FILL markers 1–10 each exactly once (10 wraps in text export), nothing invented.
- ABSTRACT: single line Traditional, no ASCII double quote, contains 德語週報 VOL.9, A2–B2, 150道以本週話題為素材的練習, real topics. text.md head block carries Die Lucerna / 德語週報 VOL.9 / 德國齊唱; box titles complete on cards.
- Known shortfalls as core/KIT, not new defects: P8 answers 9.75pt floor; P1 headline flow 1841 vs nominal 1828, visually clear of rule.

Fix the two P7 wordings, rebuild/re-render, then a fresh full independent round is required for FINAL.
