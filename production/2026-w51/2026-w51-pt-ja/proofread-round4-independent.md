# Proofread — round 4 (independent) — 2026-w51-pt-ja

**Scope:** SOP §8 full round, from scratch. Edition `2026-w51-pt-ja` (target Portuguese, reader Japanese). Proofreader: independent round-4 agent, 2026-12-08/09. This round re-did every gate independently and does not take the builder's, the round-3 fix agent's, or the round-3 proofreader's conclusions on trust. Fix agent's logs were read only as background (what was changed and where to look), never as evidence.

## SHA verification (4/4 match — checked before any other work)

| File | Size | SHA-256 (expected = actual) |
|---|---|---|
| `2026-w51-pt-ja.text.md` | 51,953 B | `078e3009c337dda266bfa055397f513f51e86ab6b491d757bb205c83c70ad4ee` ✓ |
| `Lucerna-VOL8.pdf` (print) | 12,758,682 B | `f62bfb1dc402dbfcb78640ddb28c07f427ff2900d702d4875c8846d96b626a0a` ✓ |
| `Lucerna-VOL8.web.pdf` (web) | 1,368,022 B | `e2e8ef883151aa7aa2d4e49e9d979deb991af6e62eb8fe5e4fa587d4e7ad8874` ✓ |
| `ABSTRACT.txt` | 493 B | `f9c45c0ea598d99c7e5b9bb4cc8d9deed673758c6cd701fcf211350ec1b527ab` ✓ |

## Round-3 fix re-verification (task items, independently re-checked)

- **Q150:** `text.md:1333` reads `150. ✓ モデル文は下（100語）` ✓. Both PDFs' P8 show it exactly once each; `Texto modelo abaixo` 0× in either PDF. Model text re-counted independently: 101 space-split tokens − 1 standalone `—` = **100 words** ✓. The Answers appendix has exactly one `✓` line (Q150) and exactly one 作文-type exercise; answers 1–149 continuous + Q150 = 150, no duplicates, no other registry key exposed.
- **Same-class sweep (open-question / 作文 branch):** types in Answers: 文の完成 74 / 選択 49 / 語彙 12 / 文を作る 7 / 正誤 3 / 書きかえ 4 / 作文 1 (Q150). No other item of the Q150 defect class exists.
- **Q112:** `content7.py:59` note is `«quando»＋未来の接続法は«estrear»をとる` ✓; appears in `text.md:1257`, in both PDFs' P8, and in `svg/p8-avaliacao.svg` ✓. Old form `未来形は接続法の` has 0 occurrences in `content*.py`, `svg/`, `text.md` and both PDFs.
- **Core inheritance:** shipped `core-pt/svg/p8-avaliacao.svg` SHA is `aba91276bff825bb831611f54aad4929fd25d943b347f75c31d325ea6ffaa985` ✓ (matches KIT §4; read fresh from disk, not from a snapshot — the stale `2e39c005…` does not appear).
- **freeze `--strict-cjk`:** not applicable to this edition (pt-target fan-out; the Japanese explanation layer legitimately adds CJK — same裁定 as pt-zh-tw 2026-12-08 23:41 UTC). Non-strict diff matches the expected shape (see Gates).
- **Furniture labels:** section bars stay in the target language (VIDA/CULTURA/…); the Japanese furniture layer is intact — footer `ポルトガル語本文　日本語解説` 8× (all pages), `ページ（全8ページ）` 8×, gloss prefix `解説 — ` 6×, P8 heading `RESPOSTAS　解答——ページ順。自分の番号を探そう` ✓. The Chinese moth label `Lucerna 三色蛾` on P1 is inherited verbatim from the core (`core-pt/svg/p1-capa.svg` carries the identical string) — frozen core content, not a fan-out change. No Chinese label was translated away and no Japanese furniture string is missing.
- **KIT SHAs:** `WEEKLY-KIT.md` lists the four current SHAs (text `078e3009…`, print `f62bfb1d…`, web `e2e8ef88…`, ABSTRACT `f9c45c0e…`); no stale pre-fix3 SHA remains (round-3 observation fixed).

## Kinsoku re-verification — the round-3 defect class (independent sweep, fresh script)

Wrote my own sweep from scratch (`scratch-proof-pt-ja-r4-dec08/kinsoku_sweep_r4.py`, not the fix agent's script): parses each shipped SVG, groups `<text>` elements by rounded baseline y AND 4-column bucket, joins runs in x order, flags any visual line starting with closing punctuation (。、，」』）】；：) or ending with an opening bracket （「『【〈《. Result: **1,510 visual lines on 8 pages, 0 violations**.

All 9 round-3 spots re-verified one by one, mechanically (SVG line dump) AND visually (2× crops in my scratch, `qc-r4-*.png`):

| # | Spot | Result |
|---|---|---|
| 1 | P1 gloss (`content12.py:108`) | `映画の初上映：二つの大作が初登場。` whole on one line (svg y=1741, col 3); crop clean ✓ |
| 2 | P4 E VOCÊ? (`content34.py:140`) | Ends `トガル語で二文書いて送ろう。` with `。` on the line (y=783); crop clean ✓ |
| 3+9 | P7 B1 bridge (`content7.py:36`) | 3 lines: `マネ・ガリンシャ競技場の決勝を語るときは / pretérito perfeitoを使う：vencer、marcar、 / descontarを過去形で、単数・複数で。` — no line-start `、`, no lone `。`; crop clean ✓ |
| 4 | P7 A2 bridge (`content7.py:19`) | Ends `はPapai Noel、ポルトガルではPai Natal。`; crop clean ✓ |
| 5 | P8 Q127 note (`content8.py:45`) | `127. A — 50.4%＝ウイルス特定済みSRAG死者に占めるコロナ割合。` one line (y=1573); crop clean ✓ |
| 6 | P8 Q90 note (`content56.py:214`) | `90. A — 保健省は接種を促すメッセージをWhatsAppで送信。` one line (y=1662); crop clean ✓ |
| 7 | P8 Q32 note (`content34.py:77`) | `32. B — 第4のろうそくは20日に灯る紫色。ピンクは13日に灯った。` one line (y=2333); crop clean ✓ |
| 8 | P8 Q128 note (`content8.py:47`) | Line 1 ends with `』`; line 2 is `（1881年）を描いた。` whole — a line starting with `（` is not a kinsoku violation under the stated class; crop clean ✓ |
| — | Q92 shared note (`content56.py:218`) | `92. A — 50.4%＝…コロナ割合。` one line (y=1720); crop clean ✓ |

No 10th instance: the sweep above IS the full-edition sweep (all 8 pages, 1,510 lines). Old fix strings have 0 occurrences in `content*.py` and `text.md`; the only surviving `編集部に送ろう` is the P3 E VOCÊ? box (`content34.py:46`, intentionally unchanged — see Observation 1).

## Gates re-run (all independent, logs in my scratch `scratch-proof-pt-ja-r4-dec08/`)

- `freeze.py baseline` (core rebuilt from its own sources): **8/8 byte-identical, rc=0**; shipped core SVGs re-hashed unchanged by the run. Core p8 produced `aba91276…` = shipped.
- `freeze.py diff` (core → edition, non-strict): **rc=0**; added CJK **3865** (R3: 3884; −19 = exactly the sum of the fix-3 edits), added Latin strings **284** (unchanged). Added CJK is the Japanese explanation layer by design.
- `p8.py extract --total 150`: **150/150**. `p8.py compare` vs core p8: **CLEAN, missing=[] extra_count=0 keydiff=[]**, rc=0.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired), **0 flags**, rc=0.
- `boxtitle_check.py`: 20 titles, 300 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal**, rc=0.
- `spill_sweep.py`: 31 boxes, 81 candidates, **0 SPILL, 81 OBSERVE**, rc=0.
- `pdftotext` print vs web: **byte-identical** (plain 50,803 B; `-layout` 107,480 B). Both PDFs 8 pages, 1462.5×2025 pt.
- P8 (PyMuPDF, both PDFs): min font **10.125 pt** (above the 9.75 pt floor), true last baseline (max span origin y) **1968.0 / 2025 pt** (57 pt spare), **0 spans with origin y > 1977**.
- `8.147` present once in print text; **zero** `8.747` in `text.md`, `content*.py`, `svg/`, `WEEKLY-KIT.md`, `ABSTRACT.txt`.
- `TO-FILL` occurs exactly once in `text.md` and once in each PDF — the Multishow winners placeholder, copied verbatim from the core (`core-pt/content34.py:18`); not filled in, per the brief.

## Full read (text.md 1,333 lines, P1–P8 + Answers 1–150)

- Read in full. Exercise counts per page re-counted mechanically from the body: **10/18/18/18/18/18/12/38 = 150** (MATCH lines counted as 4 exercises per matching set); levels A2 48 / B1 71 / B2 31 ✓. All 150 answers verified against stems/articles while reading; no wrong key found. Tricky ones re-checked: Q22 `7,5` vs note `7.5%` (documented decimal-point convention, unambiguous); Q78 `sairão` (plural subject `As notas`); Q109–111 `chegar/ganhar/tiver` (future subjunctive); Q112 B `estrear`; Q123 B `a quina` (no 6-number winner → prize goes to quina); Q126 A (4 candles: 3 purple + 1 pink); Q137–140 rewrites (vence→venceu, vai estrear, sobe→subiu, começa→começará).
- P7: 8 golden sentences, all verbatim from this issue's own articles, attributions in-column with correct pages (P1 ×2, P2, P3, P4, P5, P6, P7); 4 error-clinic items; Readers' Corner disclosure present (example text, VOL.7 winners not received, promise carried to VOL.9); NEXT WEEK (VOL.9) dates/weekdays correct.
- All weekday/date pairs re-checked with `date -d` (America/Sao_Paulo): 14–21 Dec 2026 Mon–Mon, 25 Fri, 26 Sat, 31 Thu, 1 Jan 2027 Fri, 6 Sun, 7 Mon, 13 Sun, 21 Nov Sat, 29 Nov Sun, 2/3/4/5/9 Dec Wed/Thu/Fri/Sat/Wed, 19/20/27/30 Nov Thu/Fri/Fri/Mon, 24 Jan 2027 Sun, 26 Jan 2027 Tue, 27 Jan 2027 Wed, 18 Jan 2027 Mon — **all correct**.
- Key facts spot-checked against live sources (web search, 2026-12-08/09): Palmeiras 2×1 Grêmio, Copa final Dec 6, Mané Garrincha, penta, Flaco López + Jhon Arias first half, Wallace second half, 67,072 attendance, one player less ✓ (palmeiras.com.br, CBF, VAVEL); Flamengo 82 pts, title decided 21 Nov 1–1 Palmeiras, trophy lifted Dec 2 after 0–0 Chapecoense, 10th club-count / 9 official (1987 Sport) ✓; Fuvest 2nd phase essay topics verbatim, 31,682 convocados / 8,147 vagas, 6.5% day-1 abstention, gates 12h/13h ✓; Sandy & Junior residency "Nada É Por Acaso": 6 original dates 1/3/9/11/23/25 Jul 2027 Nubank Parque sold out + 6 extra (29/31 Jul Nubank, 24/26/30 Sep + 2 Oct MorumBIS), 363k virtual-queue peak, pre-sale sold out in <2h, 20 years after the duo ended, 8 years after the 2019 "Nossa História" tour ✓.
- Internal consistency: 50.4% + 49.6% = 100%; 10 states listed = 10 + DF; P1/P4/P5/P6 numbers agree across articles, exercises and answers.
- Japanese explanation layer: no non-Japanese leakage found; 彼/彼女/彼ら person labels are faithful translations of the core's own `(ele)/(ela)` labels; gloss words all occur in the articles they annotate.
- ABSTRACT.txt: Japanese, single line, no ASCII double quotes, 493 B. Facts match the issue (Avengers/Dune two-day opening, 13th 2nd instalment, Mega >R$1bn, Sandy & Junior return, Fuvest 2nd phase, covid resurgence, 150 questions A2–B2, answers p. 8). ✓
- D2 re-test: CJK↔Latin junctions show correct spacing in the rendered cards and extracted text (footer `1 ページ（全8 ページ）`, kicker `VOL. 8　第8号`, gloss lines, P8 keys). No eaten spaces.

## 8-card visual check (cards P1–P8 in the edition dir, viewed in full + 2× crops of every fixed spot)

**8/8 pages clean on sight; 0 defects found.** Masthead/kicker/date, articles, gloss lines, photos + Japanese captions, day-by-day strip/table, exercise sections with Japanese instructions, P7 three columns + error clinic + readers' corner + golden sentences, P8 battery A–H + model text + Copacabana image + answers flow — no overflow, overlap, truncation, wrong image or footer intrusion on any page. P5 card visibly shows `8.147 vagas na USP`. P8 `150. ✓ モデル文は下（100語）` and `112. B — «quando»＋未来の接続法は«estrear»をとる` legible with a clean gap above the footer.

## Observations (non-blocking)

- **P3 E VOCÊ? box ends with a 2-character line `ろう。`** (`svg/p3-cultura.svg`, col 3, y=697 `ポルトガル語で二文書いて編集部に送` / y=727 `ろう。`; source `content34.py:46`, unchanged by fix3). This is NOT a kinsoku violation under the stated class: the line starts with `ろ`, not with closing punctuation (。、、), and no line ends with an opening bracket. It is a short final line from breaking `送ろう` after `送` — legitimate Japanese word-internal line-breaking, cosmetically short but not a defined defect. Recorded only so the next round does not re-discover it; no fix required.
- **P4 E VOCÊ box splits `ポルトガル語` across lines** (`ポル / トガル語で…`) and **P7 A2 bridge splits `ブラジルで / は`** — normal Japanese line-breaking (no kinsoku violation: breaks are after `？` / inside a word, never before closing punctuation), not raised.
- **Q4/Q9/Q148 notes write `R$ 6.00`** (dot decimal) while the article uses Portuguese `R$ 6,00`. Consistent with the Japanese-note decimal-point convention in this edition (cf. Q22 `7.5%`, the documented pt-en precedent); unambiguous, not raised as an issue.

## Issues

None.

## Verdict

**Verdict: FINAL — 0 issues.**
