# Proofread round 1 — builder self-proofread, 2026-w53-ko-ru (not FINAL)

Method: read all Russian lines in text.md (Cyrillic-line extract) and
all 150 registry keys/notes against stems/core; viewed all 8 cards;
enlarged P7 clinic crop for Cyrillic/Hangul seams; re-ran all
mechanical gates (see WEEKLY-KIT.md).

Findings fixed during build:
1. Russian glosses at core size ran 3 lines and overflowed P2/P5/P6
   feature flows — glosses shortened/reordered to 2 lines and gloss
   font set to 19px; all flows now end inside their bottoms.
2. P6 Korean flu head measured 432.6px in a 422.5px column under
   Noto Sans dash advance (HEAD TOO WIDE) — head size 25→24px,
   Korean text unchanged.
3. P1/P3 Russian box titles crossed the box edge on the rendered
   cards — shortened to `В цифрах` / `Календарь`; boxtitle 0/0/0.
4. Dash-before-Hangul seam swallowed the space (`—은`) — reworded to
   `ставится 은` / `ставится -에`; parenthesis seams
   (`(счётное слово)`, `(официально)`, `(1면)`) checked enlarged:
   no abutment, no extra space.
5. Q150 note now prints `единственно верного ответа нет` (the key
   itself is not printed by design); Q80 note reworded
   (`«у каждого»` for 사람마다).

Checks with no findings: 150 answers vs stems/core (keydiff only
137–139 translation keys; Q140 RU→KO deliberate); dates/weekdays
`date -d` Asia/Seoul; gloss headwords occur in their articles
(check_core/check_gloss 0 fails); TO-FILL 14, same order/dates as
core, none pre-filled; 0 Han ideographs, no internal labels on
reader surfaces; ABSTRACT Russian single line, no ASCII quotes,
practice framing (150 упражнений по темам этой недели).

Builder self-proofread only — independent round still required.
