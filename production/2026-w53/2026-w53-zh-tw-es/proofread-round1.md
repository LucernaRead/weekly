# Proofread round 1 (builder self-proofread) — W53 zh-tw-es VOL.10

Scope: full Spanish explanation layer (glosses, furniture, captions,
instruction labels, all 150 answer notes), dates/weekdays,
arithmetic, TO-FILL carry-over, 8 cards page by page. Traditional
Chinese core checked against freeze diff (not re-edited).

## Findings

1. P7 B1 head "B1　散場考試的話　Salida y examen" — HEAD TOO WIDE
   on first build. Fixed to "Salida/examen"; whole issue rebuilt,
   run.py zero FLOW OVERFLOW / HEAD TOO WIDE, all gates re-run.
2. No other findings. English residue scan of content*.py /
   bslib4.py: only code comments, log strings and proper names
   (Ultimate Song Chart, My Favourite Song, Victoria Harbour,
   Taipei 101, WinterFest, Mayday, AsiaWorld-Expo, Christmasland,
   twin-dome, GSAT, TPBL, P. LEAGUE+, HBL, pinyin daoshu/kuanian/
   lianjia/shuguang/pinjia/sanchang/zhuchang/zuoke/bubao/shouguan/
   chizha, photo credits). No English gloss/note text remains.

## Checks

- Dates/weekdays `date -d` Asia/Taipei: Dec 28 Mon, Dec 30 Wed,
  Dec 31 Thu, Jan 1 Fri, Jan 2 Sat, Jan 3 Sun, Jan 5 Tue,
  Jan 22 Fri, Jan 24 Sun, Feb 25 Thu — all match print.
- Arithmetic: 999-360=639; 13 min 14 s=794 s; 30.900-29.500=1.400;
  30.900-20.008=10.892; 1.400/29.500=4,745%; 360 s=6 min;
  106 min=1 h 46; Dec 28→Jan 22 = 25 days; Dec 30→Jan 3 = 4 days;
  Dec 31→Jan 3 = 3 days. All match keys/notes.
- Keys/notes: p8.py compare CLEAN, 150/150 noted, keydiff=[];
  every note agrees with its stem/key (spot-verified all 150 on
  the P8 card, in page order — Página 1–8 separators present).
- TO-FILL: 24 in SVG (P1×2, P2×2, P3×1, P4×13, P5×6), same
  pages/dates as core; none pre-filled, none invented.
- Golden quotes P7: 8 verbatim from this issue's articles with
  Spanish gloss + source page (p. 1–6); checks.py PHRASE 2× each.
- Byline source lines retained verbatim (P1 台北101、香港旅遊發展局、
  台北捷運； P4 TPBL、P. LEAGUE+ 公布賽程； P6 勞動部、行政院公告）.
- .text.md internal-semantics grep (standalone serif/sans, colour
  values, font names, build-log fragments): 0 hits; stems, golden
  quote sources and TOC page headings (Página 1–8) complete.
- 8 cards viewed in full: no overflow, overlap, footer intrusion
  or CJK/Latin join defect; captions match images (sunrise file
  photo, c.1920 harbour archive, horse basketball, notes ×2,
  old books).

Not self-certified FINAL. A fresh full independent proofread round
is required before FINAL (SOP §8), after the TO-FILL fill.
No insert/commit/push performed.
