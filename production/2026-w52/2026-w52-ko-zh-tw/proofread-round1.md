# Proofread round 1 — 2026-w52-ko-zh-tw (builder self-check, NOT final)

Date: 2026-12-14. Scope: all visible text page by page (cards p1–p8
viewed full-size), all 150 registry notes/keys, text.md Chinese
lines (99), ABSTRACT, furniture/badge/footer on every page.
Independent proofread still required; this round does not certify
FINAL.

## Findings

0 findings in the final build. Items checked and adjudicated:

- Traditional layer fully Traditional, Taiwan usage （國定假日，
  哨點監測， 艾蜜莉在巴黎， 滑冰場， 候補預約， 糯米小湯圓， 有尾音，
  第N頁）; no Simplified-only glyphs in explanation literals
  (AST inventory scan; 表 is shared).
- 연휴 = 連休 everywhere glossed (x16 incl. ABSTRACT/Q140);
  假期/橋假 0. 首次連辦兩晚 scope kept with full dates where the
  core note carries them; 智秀首次主持年末歌謠慶典 x2.
- 의사환자 분율 denominator 每1,000名門診患者 x5; 접종률
  對象人群占比 stated; 연장 전반 = 加時上半場 x2; flu
  1,738/1,956 highest-since wording on P6 banner, P7 note,
  ABSTRACT (no 七年最多/紀錄 in Chinese layer).
- 含當日 x9, 最遲…（含當日）截止 x2; tense: 將在演出結束後報導
  (future), 已於 x8 for past events, 新片預定…上映 modal.
- Han River market 13:00–21:00 (Q38, match note, ABSTRACT).
- P7 B1 head 기간　期間 matches column content; no 預訂與考試
  in any head (coordinator correction applied before final build).
- Badges A2/B1/B2 present per exercise; footer + 第N頁／共8頁 on
  all 8 pages; P8 answers 1–150 with notes, Q150 範文見本頁 H 區
  (158字）; last baseline 37.2pt clear of footer rule.
- Visual: no overflow, overlap, truncation, or footer intrusion
  on any card; P6 banner fits one line; gloss boxes wrap cleanly.
- TO-FILL 7 markers present verbatim in print (P3 x3, P4 x2,
  P5 x1, P6 x1), wording honest, no unconfirmed fact asserted
  in the Chinese layer.
- check_gloss 11 misses adjudicated false positives (instruction
  lines + hyphen gloss heads, same classes as core).

## Gates re-run on final artifacts

run.py TOTAL 150 zero warnings; freeze baseline 8/8 + diff
adjudicated; p8 extract 150/150, compare CLEAN keydiff
[137,138,139]; occlusion 0; boxtitle 104/0; spill 0; boundary
worst ink -0.17pt (3,068); pdffonts KR+TC 0 SC/JP; pdftotext
print=web 51,412 B; web q80 diff max 0.000278; print 802,591 B.
