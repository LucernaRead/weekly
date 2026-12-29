# Builder self-proofread round 1 — W01 ja-it (VOL.11)

Scope: full Italian explanation layer read against the Japanese
core, all 150 answer keys/notes re-checked, dates/weekdays
verified with `date -d` Asia/Tokyo, all 8 cards viewed page by page.

Findings fixed during the round:
1. P1 numbers-box title still German (Woche in Zahlen, a ja-de
   layout shortening not in its map) → Settimana in cifre.
2. P7 frame title Struttura della settimana overflowed its box
   (boxtitle +67.8 px) → Struttura; whole issue re-run, gates
   re-run clean.

Checks with zero remaining issues:
- No German or Chinese explanation remnants in source or print
  text layer; furniture fully Italian (footer, Pagina n di 8,
  Nota — prefix, exercise type names).
- Core Japanese byte-identical (freeze baseline 8/8, strict-CJK
  added only U+3000 separators + cited 節目/範囲/成年年齢）.
- P8 keys/notes 150/150 vs core (p8 CLEAN; keydiff only the
  translation keys 137–140 and #36 4.000).
- Occlusion 0 flags / NEW 0; boxtitle 0 DEFECT; spill 0;
  kinsoku 0; golden phrases PHRASE=1 each; TO-FILL=7; VOL.10=0.
- pdftotext print = web (53,131 B); fonts JP + Newsreader only.

Not self-certified FINAL: 7 by-design TO-FILL bridges pending the
post-event fill sweep, then a fresh full independent round (SOP §8).
