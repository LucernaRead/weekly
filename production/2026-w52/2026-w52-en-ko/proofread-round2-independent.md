NOT FINAL — 2026-w52-en-ko independent proofread (6 typographic defects)

## Defects (all builder-admitted three adjudicated FAIL; +3 found by line-start scan)
1. P2 gloss box: final '.' alone on its own line (`공휴일` / `.`, SVG y=298) — kinsoku: sentence punctuation may not start a line. Fix wrap/gloss length, re-render.
2. P2 Stonehenge caption: line begins `, 사람들은 이곳에서…` (y=689.6) — comma line-start, kinsoku fail.
3. P5 treble bridge note: line begins `, 완벽한 차례.` (y=1366.6) — comma line-start, kinsoku fail.
4. P5 caption junction: printed `“Ally Pally”.다트는` — period present but following space eaten at Latin→Hangul seam (text.md has `”. 다트는`); D2 seam defect, not acceptable tight setting.
5. P8 answers x3: lines begin with closing `)` (y=2192.5 before Q131, y=2465.5 before Q150, y=2517.0 before Q118) — closing-paren line-start, same kinsoku class. Core P8 has none; introduced by Korean note lengths.
   (P4 Q46 `... A. one` line-start is inherited verbatim from frozen core — not counted.)

## Verified clean
- Four SHA/size recomputed = KIT/dispatch exactly: text 57,079B 7fb5f758…e04; print 816,466B 6e71e1f5…283; web q80 651,655B a9515631…d35; ABSTRACT 531B 75441d23…b45 (Korean, single line, no ASCII quotes, facts in-issue).
- Gates rerun: occlusion 0 flags (selftest OK); boxtitle 22 titles 0/0/0; spill 36 boxes 0 SPILL; edge scan 8pp 0 TOUCH/0 NEAR (right min 60.8pt); pdfinfo both 8pp 1462.5x2025; pdftotext print=web byte-identical 46,686B; pdffonts KR subsets emb/sub/uni.
- p8 compare CLEAN: noted 75=core, missing=[], extra=0, keydiff=[150]. Q150 is open writing; key translated to Korean explanation — legitimate, W51 precedent, no answer content changed. 150 Q, registry 1–150 continuous, answers spot+appendix vs articles/chart agree; no answer depends on TO-FILL.
- Freeze diff rerun: added CJK 2,234 / added Latin 118 = KIT. Latin = run-split fragments (spaces, punctuation, English terms inside Korean gloss lines), no new English body text; CJK = Korean explanation layer only. Legitimate for ko reader edition.
- Core identity: Boxing Day England/Australia/New Zealand/Canada, no US lead, Ashes explicitly absent, Test opponent New Zealand; TO-FILL 7 verbatim (T1x2,T2x2,T3/T4,T5,T6), boxes untranslated.
- Korean layer read P1–P8 + 150 notes vs core: no 당신/여러분 (0/0, person consistent); 연휴 only in `연휴가 끝나면 = 1월` = Christmas–New Year break, correct use; 75번째 not 주년; 발표 not 시상식; 24.9m = 약 2,490만 대; no gloss adds facts beyond core; glossed words occur in body.
- Dates by date -d: 21 Mon, 25 Fri, 26 Sat, 27 Sun, 28 Mon, 31 Thu, Jan 3 Sun — all as printed. VOL.10 in readers' corner unbroken; example-letter disclosure in Korean, no fake letter.
- 8 cards viewed: badge/footer clear of image frames/right edge, images+credits match captions, KR face throughout (no wrong-glyph face), text first line + box titles correct.

Verdict: NOT FINAL solely for defects 1–5 above; fix source wrap/seam, rebuild, full re-proofread required.
