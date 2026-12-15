FINAL — 2026-w52-pt-ja independent proofread round 3 (2026-12-15)

Independent proofreader (fresh, skeptical). Read SOP.md, weekly-git
AGENTS.md and brief-proofreader.md in full first. Read-only except
this report; no source changed, no insert/commit/push. Full round:
every differing string core-pt vs edition (AST-aligned
content12/34/56/7/8.py + bslib4.py, string counts identical per
file), text.md, ABSTRACT.txt, KIT/FIX-LOG, round-2 report, all 8
cards viewed, mechanical gates re-run by me, PDF fonts/text/pages,
junction scan, dates re-checked with date -d.

## Round-2 fixes verified in place, no regression (5 items, 7 locations)

1. 何かが起こる確率 — P6 gloss and Q97 note; ことが起こる absent.
2. クリスマスについて言うときは — P7 A2 bridge.
3. ABSTRACT ends 解答は8ページにあります。 (single line, no ASCII
   double quotes, VOL.9, 2026-12-21〜27, 150 exercises, A2–B2).
4. Q13 note クリスマスと大晦日の検索では Recife が首位です。
   (matches article Natal e Réveillon; 連休/長連休 absent).
5. Q5/Q148 最小の賭け金 (aposta simples kept; 通常の賭け金 absent).

Same-class sweep clean: feriado prolongado = 長い週末 (P1 gloss,
P7 bridge, Q116); ano letivo = 学校の学年度 (P2/P5 gloss, Q15);
gratuito = 入場無料 (P3 gloss, Q37; Q31 無料です); aposta simples
= 最小の賭け金 (Q5, Q148); Vamos praticar / TODO / FIXME absent.

## Full-round check, zero findings

- Japanese explanation layer sentence-by-sentence against the frozen
  Portuguese core: qualifiers, tense/modal (16/17 Dec premieres
  公開されました past; 4 Jan 再開します; Mega prize 超える見込みです;
  retail figures 足してはいけません), person/subject, numbers
  (44,6% / 0,4% / 35% / R$ 103,7 bilhões / 250便増便 / 79%+19%=98% /
  60ポイント / 1 em 50.063.860 / 88日間 / 15キロ・定員5万5千人)
  all preserved; no shortening that drops a qualifier, no added
  fact, P7 golden sentences are core-layer Portuguese verbatim.
- Dates/weekdays: 2026-12-16 Wed, 17 Thu, 18 Fri, 21 Mon (summer
  start), 24 Thu, 25 Fri (Christmas), 26 Sat, 27 Sun, 29 Tue,
  31 Thu; 2027-01-01 Fri, 01-04 Mon, 03-02 Tue — all match.
- Masthead A Lucerna, VOL.9 / 第9号, theme line O VERÃO O NATAL
  A MEGA DA VIRADA, dates 2026年12月21日〜27日 on P1; footers
  ポルトガル語本文 日本語解説 + n ページ（全8ページ） on all pages.
- TO-FILL exactly 2, verbatim from core (P4 Intercontinental final
  16 Dec; Liga Portugal results 21/22/27 Dec) in source, text.md
  and print PDF text; no exercise depends on either.
- Registry/P8: 150 noted both sides, keys identical (p8 compare
  below); Q150 note モデル文は下（86語）.
- Visual: all 8 cards viewed — no overflow, overlap, truncation,
  footer intrusion or box right-edge spill; images/credits/captions
  match; Japanese glosses fit; P8 answers legible clear of footer.
  KIT measurements match files (flow ends, P8 min font, SVG hashes
  spot-consistent with rendered artifacts; content < svg < cards
  < PDFs, nothing stale).

## Gates re-run by me

- Four SHA + sizes match dispatch exactly: text.md 54,823 B
  df9810e2…0410; print 1,194,006 B a004e399…565b; web q80
  840,912 B 7345bc93…2b87; ABSTRACT 536 B 79ab5b3a…704f.
- p8.py compare: CLEAN (core 150, edition 150, missing=[],
  extra=0, keydiff=[]).
- occlusion_audit.py: selftest OK, edition 0 flags, core 0, NEW 0.
- boxtitle_check.py: 0 DEFECT / 0 OBSERVE / 0 marginal
  (20 titles, 286 body lines).
- spill_sweep.py: 0 SPILL, 73 OBSERVE (core class).
- freeze.py diff: added CJK 3,938, added Latin strings 325 —
  matches KIT; Portuguese core layer otherwise identical.
- PDFs: print and web both 8 pp, 1462.5×2025 pt; pdftotext
  print = web byte-identical (55,129 B plain; 113,286 B -layout);
  TO-FILL in print text = 2; P8 min font 10.125 pt (floor 9.75).
- Fonts (print + web pdffonts): Newsreader, UnifrakturMaguntia,
  Noto Sans/Serif CJK JP only — 0 SC/TC/KR faces.
- Junction scan (print PDF, span level): CJK→Latin 162 junctions,
  0 with gap < -1 pt, worst gap 0.0 pt — no overlap/eaten space.

Verdict: FINAL — one full independent round, zero findings
(SOP §8.4).
