NOT FINAL — 2026-w52-pt-ja independent proofread round 2 (2026-12-14)

Independent proofreader (fresh, skeptical). Read SOP.md, weekly-git
AGENTS.md and brief-proofreader.md in full first. Read-only check;
no source changed, no insert/commit/push. Scope: every differing
string core-pt vs edition (AST-aligned content12/34/56/7/8.py +
bslib4.py), text.md full diff, ABSTRACT.txt, KIT/FIX-LOG/SYNC-LOG/
proofread-round1.md, all 8 cards viewed, mechanical gates re-run
by me, PDF fonts/text/pages, junction scan, registry keys.

## Findings (5 items, 7 locations — all Japanese explanation layer)

1. P6 gloss + P8 Q97 note: `probabilidade — ことが起こる確率`
   (content56.py gloss; registry note 97 same string).
   Core: `probabilidade — a chance de uma coisa acontecer`.
   ことが起こる with bare こと is incomplete/ungrammatical Japanese
   as a standalone gloss. Should be 何かが起こる確率.
2. P7 A2 bridge: `クリスマスを言うときは、日付に «em»…`
   (content7.py). Core: `Para falar do Natal, use «em» com a data…`
   (= when talking ABOUT Christmas). クリスマスを言う reads as
   "when saying [the word] Christmas". Should be
   クリスマスについて言うときは.
3. ABSTRACT.txt ending: `…日本語解説付き、解答は8ページ。`
   Ambiguous: "answers on page 8" vs "answers are 8 pages".
   The paper itself writes 解答は8ページにあります throughout;
   abstract should match (解答は8ページにあります).
4. P8 Q13 note: `連休の検索では Recife が首位です。`
   Core note: `Recife lidera as buscas do feriado.`; article:
   `nas buscas de Natal e Réveillon, os destinos mais procurados…`.
   連休 (consecutive holidays) is a third term beside the edition's
   unified feriado prolongado = 長い週末 (P1 gloss, P7 bridge,
   Q116 note — those three verified consistent, 長連休 absent),
   and adds a consecutiveness the core note does not state.
   Should align, e.g. クリスマスと年末年始の検索では… or 休暇の検索では….
5. P8 Q5 + Q148 notes: `Mega da Virada の通常の賭け金は R$ 6,00 です。`
   / `通常の賭け金は R$ 6,00 です。`
   Core: `A aposta simples da Mega da Virada custa R$ 6,00.` /
   `A aposta simples custa R$ 6,00.` aposta simples is the term
   being taught (simple/minimum bet); 通常の (usual/regular) drops
   it — weakening. Should keep the term, e.g. 最小の賭け金 or
   6つの数字の賭け金.

No other findings. In particular the builder's 14 takeover fixes
all verify in place: Vamos praticar leak gone (練習しましょう);
feriado prolongado = 長い週末 (gloss/P7 bridge/Q116);
ano letivo = 学校の学年度 (P2/P5 gloss, Q15); gratuito = 入場無料
(P3 gloss, Q37; Q31 無料です); acima da média = 平均より上;
Q56 `55 mil は15 mil より多いので mais` (unit restored);
P4 prompt あなたのクリスマスは…; Q48 移籍期間は1月4日に始まり、
3月2日までです (deadline subject + まで); Q24 Confins では12月に
250便の増便があります (voos extras = 増便, not 臨時便).
Tense/modal spot-verified across all 150 notes against core:
16/17 Dec premieres 公開されました (past, Q65/Q67/Q80), 4 Jan
再開します (Q68/Q81), Mega prize 超える見込みです (Q117),
retail figures 足してはいけません (Q89), transfer window
1月4日–3月2日 (Q48). Dates/weekdays re-checked with date -d:
2026-12-16 Wed, 17 Thu, 18 Fri, 21 Mon, 24 Thu, 25 Fri, 26 Sat,
27 Sun, 29 Tue, 31 Thu; 2027-01-01 Fri, 01-04 Mon — all match
the Japanese notes. Portuguese core layer byte-identical in
every aligned string except the translated explanation layer;
P4 Portuguese closing note + both TO-FILL markers are core layer,
carried verbatim (TO-FILL exactly 2 in source, text.md and print
PDF text: Intercontinental final 16 Dec; Liga Portugal results
21/22/27 Dec).

## Verified clean (re-run by me, not builder claims)

- Four SHA + sizes match dispatch exactly: text 54,792 B
  31891580…167a; print 1,193,321 B 0686ecea…6108; web 854,582 B
  02dda071…2c0; ABSTRACT 521 B 29960f1e…838. Core four SHA also
  re-hashed and match dispatch (9becced3… / ee624410… /
  19e2a549… / 76ad746e…).
- Registry: 150 questions, numbering 1–150 continuous; keys
  identical strings to core 150/150 (incl. Q150 key
  `Texto modelo abaixo`, printed note モデル文は下（86語）);
  levels A2 48 / B1 71 / B2 31; pages 10/18/18/18/18/18/12/38;
  types 文の完成 74 / 選択 49 / 語彙 12 / 文を作る 7 / 正誤 3 /
  書きかえ 4 / 作文 1.
- p8.py compare: CLEAN, core 150 noted, edition 150 noted,
  missing=[], extra=0, keydiff=[].
- occlusion_audit.py: selftest OK, edition 0 flags, core 0,
  NEW 0. boxtitle_check.py: 0 DEFECT / 0 OBSERVE / 0 marginal
  (20 titles, 286 body lines). spill_sweep.py: 0 SPILL,
  73 OBSERVE (core class). freeze.py diff: added CJK 3,928,
  added Latin strings 327 — matches KIT.
- PDFs: print and web both 8 pp, 1462.5×2025 pt; pdftotext
  print = web byte-identical (55,099 B plain; 113,196 B -layout);
  TO-FILL count in print text = 2. P8 min font 10.125 pt.
- Fonts (print + web pdffonts): Newsreader, UnifrakturMaguntia,
  Noto Sans/Serif CJK JP only — 0 SC/TC/KR faces.
- Junction scan (print PDF): CJK→Latin 308 junctions, min
  advance 1.000 em, 0 below 0.95 em — no negative-gap overlap.
- ABSTRACT.txt: Japanese, single line, no ASCII double quotes,
  VOL.9, 2026-12-21〜27, 150 exercises, A2–B2 (but see finding 3).
- text.md: 8 page sections, box titles all present vs core
  (differences are furniture/instructions only).
- KIT is this edition's own (pt-ja, measurements and 8 SVG
  sha256 all re-verified against files); builder self-proof
  proofread-round1.md present. Rendered artifacts not stale:
  content 19:05 < svg 19:09–19:10 < text.md 19:10 < cards
  19:57–19:58 < PDFs 20:01 (UTC, 2026-12-14).
- Visual: all 8 cards viewed by me — no overflow, overlap,
  truncation, footer intrusion; images/credits/captions match;
  TO-FILL markers visible on P4 as in core; P8 answers legible
  clear of footer.
- Leakage scan: no TODO/FIXME, no Vamos praticar, no 長連休 in
  sources/text.md/ABSTRACT.

Verdict: NOT FINAL — fix findings 1–5, re-render, then a fresh
full independent round (SOP §8.4).
