# Self-proofread — W51 zh-tw-ko cascade fix (build 6), 2026-12-08

Fix agent: cascade-zh-tw-ko-dec08. Scope: core build-7 cascade
(P5 dates + Monet caption) plus the coordinator's Korean-notes correction
(same three dates in the Korean glosses). This is a SELF-proofread of the
final rendered build-6 product; a FRESH independent proofread follows
(coordinator's dispatch). Verdict: **0 issues**.

## What changed vs build 4 (the last proofread product)

Only P3 and P5 SVGs changed (hashes verified: p1/p2/p4/p6/p7/p8
byte-identical to build 4; p3 changed build 4→5 only; p5 changed build
4→5→6). All other pages are therefore the build-4 product already
covered by self round 1 (0 issues) and independent rounds 1–2. This
round re-reads P3 and P5 in full (PyMuPDF page text + rendered cards)
and re-verifies the D2 P8 key-52 gap numerically and visually.

## P3 — full text read (222 lines)

- Dune Dec 15 (Tue) / Avengers Dec 16 (Wed), North America both Dec 18;
  IMAX to Dune, INFINITY VISION for Avengers 5, Villeneuve quote — all
  consistent with the article and the Q29–31/35–36/41/43–44 stems.
- Monet: Fubon Dec 12 (Sat) to Apr 13, 2027, 57 works / 53 artists,
  presale NT$400 / full NT$500, culture-coin OK; Van Gogh / Picasso
  named. Q32/37/40/42/45 consistent.
- Andy Lau Dec 18 (Fri), 20 shows, date blocks Dec 18–21/23–26/28–31,
  Jan 2–5/7–10; MIRROR Dec 11–26, 14 shows; Zhang Jie Dec 20 (Sun);
  Eason Chan Dec 12, 26 shows. Q33/38/46 consistent.
- Taichung Christmas Carnival Dec 14 (Mon) to Jan 3, 2027, "夢幻童話",
  white-rabbit lead, 17 m "童話奇想曲" main light. Q34/39 consistent.
- German Christmas market Taoyuan Dec 18 (Fri)–20 (Sun), 73 stalls,
  15 local, hours Fri/Sat 11:00–20:00, Sun to 19:00, free entry.
- Weekdays check: Dec 12 Sat / Dec 14 Mon / Dec 15 Tue / Dec 16 Wed /
  Dec 18 Fri / Dec 20 Sun — all correct against the issue week
  Mon Dec 14 – Sun Dec 20, 2026.
- Monet caption (corrected): 「莫內《睡蓮》，1906年，美國芝加哥藝術學
  院藏。圖中這幅並非富邦美術館展出的版本。」 /
  "Claude Monet, Water Lilies (1906), Art Institute of Chicago —
  Public domain (Wikimedia Commons)". Year kept at 1906 (pictured work
  is the AIC 1906 canvas); only the false "on display at Fubon" claim
  is removed. Card viewed: caption fits the column, 2 + 2 lines, no
  overflow, no overlap with the 雙片小檔 box below.
- No stale strings: "真跡正在富邦美術館展出" ×0 in final text.

## P5 — full text read

- Wrapped/YouTube Dec 2–3, Jay Chou / MrBeast local charts; blueberry
  60k+ likes, ETtoday #1, 7 cheap substitutes — Q65/66/71/72/79/80
  consistent.
- Anime exhibitions: Frieren Nov 24 – Jan 3, 2027, Mong Kok CTMA Centre,
  5 zones; DoReMi 25th Dec 4, same venue; **Bocchi the Rock Nov 13**,
  Kai Tak Twin Towers; HKTDC Dec 12 (Sat) – Jan 4, 2027, Victoria Park,
  900+ stalls, HK$10; Taikoo Place 12 m tree Dec 1 – Jan 3, 2027;
  **Leslie Cheung "風華70・設計共鳴" to Jan 4, 2027** (was Dec 13).
  Korean gloss agrees: 봇치 더 록! 전시(11월 13일부터 카이탁 쌍자타워).
  Sidebar 動漫展小檔 agrees: 孤獨搖滾：11月13日起. Q67/73/81/c
  consistent.
- Lucky bag: **Hi-Life 2027 Year of the Goat bag on sale Dec 9**
  (was Dec 1), NT$249, 100,000 bags, register Dec 9 – Feb 17, 2027,
  draw Feb 19, 2027; top prize 1 TSMC share (2 winners, ~NT$2.31M),
  10 shares (300 winners). Korean gloss agrees: 12월 9일 판매 시작.
  Sidebar 福袋小檔 agrees: 開賣：12月9日. Q69/70/75–78/82/d
  consistent.
- Reflow note: the longer Leslie end date ("2027年1月4日" vs "12月13日")
  pushes 「展到2027年1月4日。」 onto its own line at the end of the
  exhibition para; it stays inside the column (occlusion 0, spill 0,
  card viewed — no overflow, no footer contact).
- No stale strings anywhere in the final text: 孤獨搖滾 Dec 4 ×0,
  Leslie Dec 13 ×0, lucky-bag Dec 1 ×0, Korean 봇치 Dec 4 ×0, Korean
  12월 1일 판매 ×0. DoReMi Dec 4 correctly kept (target, Korean gloss,
  sidebar). Unrelated Dec 1 / Dec 13 strings left untouched: health-coin
  exchange Dec 1 (P2), WTT final Dec 13 (P4/P8 key 52) — different facts.

## P8 key 52 — D2 re-verification (build 6, both PDFs)

- PyMuPDF char-level, print and web identical: T ink ends 463.2 pt,
  홍 starts 465.6 pt, **gap 2.37 pt, space glyph present** — exactly the
  build-4 verified value. P8 SVG `홍콩` x = 620.8 (unchanged).
- `pdftotext -layout`: `WTT 홍콩` ×2 (P4 gloss + P8 key 52),
  `WTT홍콩` ×0.
- Visual: 3× crop `qc-p8-key52-build6.png` (scratch dir) —
  "52. A — WTT 홍콩 총결승은 12월 9일부터 13일까지 …" reads with a
  normal space, same width as the spaces on the line.
- `svglib.py` D2 patch still present (line 449, "D2 fix (2026-12-07…)");
  the cascade re-render did not touch `svglib.py` — no overwrite from
  the core's unpatched copy.

## Cards viewed

- p3-culture.png, p5-youth.png: in frame, no overflow, no overlap, no
  footer contact, captions/sidebars complete. p1/p2/p4/p6/p7/p8 cards
  are pixel-identical renders of build-4 SVGs (hashes unchanged);
  build-4 round viewed all 8 with no defect.

## Verdict

**0 issues.** Build 6 is the final cascade product. Independent
proofread still required before FINAL (coordinator's dispatch).
