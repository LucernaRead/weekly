# Proofread — round 5 (independent) — 2026-w51-pt-ja

**Scope:** SOP §8 full round, from scratch, on the post-fix4 render. Edition `2026-w51-pt-ja` (target Portuguese, reader Japanese). Proofreader: independent round-5 agent, 2026-12-09. This round re-did every gate independently and does not take the builder's, the fix agent's, or the round-4 proofreader's conclusions on trust. FIX4-LOG was read only as background (what was changed and where to look), never as evidence.

## SHA verification (4/4 match — checked before any other work)

| File | Size | SHA-256 (expected = actual) |
|---|---|---|
| `2026-w51-pt-ja.text.md` | 51,956 B | `e82f0b32452883db0fe77df43e8bb1376b64062a1fdf898a046bc4154f877caa` ✓ |
| `Lucerna-VOL8.pdf` (print) | 12,758,685 B | `04d46fc67a40b6ed33989cab8c63c3c7fbc24b839968fe2fb9124d15c61a9bb7` ✓ |
| `Lucerna-VOL8.web.pdf` (web) | 1,368,020 B | `217df9bd45ede17ef3c7bfbd2503b092c6b0b7d7eb5450f3ea8a18a91279a377` ✓ |
| `ABSTRACT.txt` | 493 B | `f9c45c0ea598d99c7e5b9bb4cc8d9deed673758c6cd701fcf211350ec1b527ab` ✓ |

## Fix-4 re-verification (task items, independently re-checked)

- **Q98:** `text.md:1229` reads `98. [B2] 文の完成 — internações (internações＝治療のための入院)` ✓. Print PDF text has `98. internações` 1× and singular `98. internação ` 0×; P8 card shows `98. internações` in the answers appendix ✓. Stem (P6 D) is `As ___ por covid-19 estão crescendo em dez estados.` — the article itself says "as internações … estão crescendo", so the plural key is grammatically required ✓.
- **Word-bank citation forms stay singular — NOT a defect (per brief):** `text.md:669` word-bank gloss `internação — 治療のための入院 · …` and `text.md:773` bridge `枠の言葉を使いましょう：internação · …` both still singular ✓, as instructed.
- **P4 strip:** 7 rows, chronological, in `text.md:440–467` and in the print PDF text: `Sáb 21.11` Palmeiras 1 × 1 Flamengo; `Qua 02.12` Flamengo 0 × 0 Chapecoense; `Qua 02.12` Grêmio 1 × 0 Mirassol; `Sáb 05.12` Braga/Porto; `Sáb 05.12` Benfica 4 × 0 Nacional; `Dom 06.12` Palmeiras 2 × 1 Grêmio; `Dom 24.01` Supercopa 2027 ✓. `Dom 06.12` occurs exactly once in the print PDF (the Copa final only) ✓. P4 card viewed: strip renders cleanly, note intact below ✓.
- **Strip dates verified independently against the web (this round, fresh searches):**
  - **Benfica 4–0 Nacional, Sáb 05.12:** Sky Sports (05.12.2026, "Match ends, CD Nacional 0, Benfica 4"), Sporting Life ("05/12/26", kick-off 2026-12-05T15:30Z), LiveScore ("Sat Dec 05 2026"), sportmetrics ("Saturday 5 December 2026, 15:30 UTC", matchday 13), stadiro ("Saturday 5 December 2026"). Calendar: 2026-12-05 is a Saturday (`date -d`, America/Sao_Paulo) ✓.
  - **Grêmio 1–0 Mirassol, Qua 02.12:** Sportradar ("Wednesday, 2 December 2026", Matchday 38, 1–0), OneFootball ("beat Mirassol 1-0 on Wednesday", published 2026-12-03T02:32Z), FIFA match centre ("02 Dec 2026", 1–0), gologlobal (Round 38 results, Grêmio–Mirassol 1–0). Calendar: 2026-12-02 is a Wednesday ✓.
- **Q150 regression:** `150. ✓ モデル文は下（100語）` 1× in print text; `Texto modelo abaixo` 0×. Model text re-counted independently: 101 space-split tokens − 1 standalone `—` = **100 words** ✓. Exactly one `✓` line in text.md; answers 1–149 continuous + Q150 = 150 ✓.
- **Q112:** old form `未来形は接続法の` has 0 occurrences in `content*.py`, `svg/`, `text.md` ✓ (re-checked; the fixed `«quando»＋未来の接続法は«estrear»をとる` is in the P8 answers, visible on the P8 card).
- **Core inheritance:** `freeze.py baseline` rebuilt core-pt from its own sources: **8/8 byte-identical**, core p8 SHA `aba91276bff825bb…` = shipped ✓. Core-pt untouched by fix4 (baseline log confirms shipped core SVGs unchanged by the run).
- **KIT SHAs:** `WEEKLY-KIT.md` lists the four new SHAs (text `e82f0b32…`, print `04d46fc6…`, web `217df9bd…`, ABSTRACT `f9c45c0e…`); 0 occurrences of the pre-fix4 SHAs (`078e3009…`/`f62bfb1d…`/`e2e8ef88…`) ✓.

## Kinsoku sweep — independent, two methods, fresh scripts

Wrote my own sweep from scratch (`scratch-proof-pt-ja-r5-dec08/kinsoku_sweep_r5.py`, not the fix agent's script): parses each shipped SVG, groups `<text>` by rounded baseline y AND 4-column bucket, joins runs in x order, flags any visual line starting with closing punctuation (。、，」』）】；：) or ending with an opening bracket （「『【〈《).

- **Method A (bucketed): 1,580 visual lines, 1 flag** — P7 y=1043 col 3: `：映画の初上映。«A`.
- **Verification of the flag (SVG dump + 2× crop, per brief):** the dump shows three runs on the same baseline y=1043.48 in the A PALAVRA box: x=1461.5 `« a estreia »`, x=1578.2 `：映画の初上映。`, x=1750.2 `«A`. The flag is a **bucket-boundary artifact**: x=1461.5 falls in column 2 (1461.5/487.5 = 2.998) while the rest falls in column 3, so my bucketing cut one visual line in two. The real visual line is `« a estreia »：映画の初上映。«A` — it starts with `«`, not with `：`. The 2× crop (`qc-p7-apalavra-r5.png` in my scratch) confirms this on the rendered card. The break after `«A` is at the space between "A" and "estreia" — a legitimate word-space break, not a kinsoku violation. **Not a defect.**
- **Method B (cross-check, `kinsoku_sweep_r5b.py`):** groups by rounded baseline y only, splits at large x-gaps: **1,462 visual lines, 0 violations.** Confirms method A's single flag was the bucketing artifact.
- All 9 round-3 spots still clean (re-verified via the method-B sweep covering all 8 pages; no line starts with closing punctuation, none ends with an opening bracket).

## Gates re-run (all independent, logs in my scratch `scratch-proof-pt-ja-r5-dec08/`)

- `freeze.py baseline` (core rebuilt from its own sources): **8/8 byte-identical, rc=0**; shipped core SVGs re-hashed unchanged by the run.
- `freeze.py diff` (core → edition, non-strict): **rc=0**; added CJK **3865** (unchanged from fix3), added Latin strings **286** (was 284 — the +2 is exactly the P4 strip now carrying "Sáb 05.12" and "Qua 02.12" twice each; matches FIX4-LOG exactly). Added CJK is the Japanese explanation layer by design; `--strict-cjk` not applicable to a pt-target fan-out (same裁定 as pt-zh-tw 2026-12-08 23:41 UTC).
- `p8.py extract --total 150`: **150/150**. `p8.py compare` vs rebuilt core p8: **CLEAN, missing=[] extra_count=0 keydiff=[98]**, rc=0 — the keydiff is the deliberate, documented Q98 fix, accepted per the parent decision (2026-12-09 00:35 UTC).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired), **0 flags**, rc=0.
- `boxtitle_check.py`: 20 titles, 300 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal**, rc=0.
- `spill_sweep.py`: 31 boxes, 81 candidates, **0 SPILL, 81 OBSERVE**, rc=0 (same shape as R4).
- `pdftotext` print vs web: **byte-identical** (plain 50,806 B; `-layout` 107,481 B). Both PDFs 8 pages, 1462.5×2025 pt.
- P8 (PyMuPDF, both PDFs): min font **10.125 pt** (above the 9.75 pt floor), true last baseline (max span origin y) **1968.0 / 2025 pt** (57 pt spare), **0 spans with origin y > 1977**.
- `8.147` present once in print text; **zero** `8.747` in `text.md`, `content*.py`, `svg/`, `WEEKLY-KIT.md`, `ABSTRACT.txt`.
- `TO-FILL` occurs exactly once in `text.md` and once in each PDF — the Multishow winners placeholder, copied verbatim from the core (`core-pt/content34.py:18`); not filled in, per the brief.

## Full read (text.md 1,333 lines, P1–P8 + Answers 1–150)

- Read in full. Exercise counts per page re-counted mechanically from the stems (MATCH definitions excluded): **10/18/18/18/18/18/12/38 = 150**; levels A2 48 / B1 71 / B2 31 (Q150 is B1 作文 per `content8.py:111`) ✓. Answers 1–149 continuous + Q150 ✓.
- All 150 answers verified against stems/articles while reading; no wrong key found. Tricky ones re-checked: Q22 `7,5` vs note `7.5%` (documented decimal-point convention, unambiguous); Q59 `menos` (21 < 82); Q78 `sairão` (plural subject `As notas`); Q93 `estão` (plural `As internações`); Q98 `internações` (plural, fixed); Q101 `em` / Q102 `na` (date vs account); Q109–111 `chegar/ganhar/tiver` (future subjunctive); Q112 B `estrear`; Q123 B `a quina` (no 6-number winner → prize goes to quina); Q126 A (4 candles: 3 purple + 1 pink); Q137–140 rewrites (vence→venceu, vai estrear, sobe→subiu, começa→começará); Q141–144 MATCH F (estreia→b, 13º→a, vela→c, penta→d); Q25–28 / Q52–55 MATCH sets all correct.
- P7: 8 golden sentences, all verbatim from this issue's own articles, attributions in-column with correct pages (P1 ×2, P2, P3, P4, P5, P6, P7); 4 error-clinic items; Readers' Corner disclosure present (example text, VOL.7 winners not received, promise carried to VOL.9); NEXT WEEK (VOL.9) dates/weekdays correct.
- All weekday/date pairs re-checked with `date -d` (America/Sao_Paulo): 14–21 Dec 2026 Mon–Mon, 25 Fri, 26 Sat, 31 Thu, 1 Jan 2027 Fri, 4 Dec Fri, 9 Dec Wed, 13 Sun, 21 Nov Sat, 29 Nov Sun, 2/3/5/6 Dec Wed/Thu/Fri/Sat, 18 Jan 2027 Mon, 26 Jan 2027 Tue, 27 Jan 2027 Wed — **all correct**.
- Key facts spot-checked against live sources (web search, 2026-12-09): Palmeiras 2×1 Grêmio, Copa final Dec 6, Mané Garrincha, penta, Flaco López + Jhon Arias first half, Wallace second half, 67,072 attendance, one player less ✓; Flamengo 82 pts, title decided 21 Nov 1–1 Palmeiras, trophy lifted Dec 2 after 0–0 Chapecoense, 10th club-count / 9 official (1987 Sport) ✓; Fuvest 2nd phase essay topics verbatim, 31,682 convocados / 8,147 vagas, 6.5% day-1 abstention, gates 12h/13h ✓; Sandy & Junior residency "Nada É Por Acaso": 6 original dates 1/3/9/11/23/25 Jul 2027 Nubank Parque sold out + 6 extra (29/31 Jul Nubank, 24/26/30 Sep + 2 Oct MorumBIS), 363k virtual-queue peak, pre-sale sold out in <2h, 20 years after the duo ended, 8 years after the 2019 "Nossa História" tour ✓; Grêmio–Mirassol and Benfica–Nacional dates/scores (see fix-4 section above) ✓.
- Internal consistency: 50.4% + 49.6% = 100%; 10 states listed = 10 + DF; P1/P4/P5/P6 numbers agree across articles, exercises and answers.
- Japanese explanation layer: no non-Japanese leakage found; gloss words all occur in the articles they annotate; furniture intact (footer `ポルトガル語本文　日本語解説` 8×, `ページ（全8ページ）` 8×, gloss prefix `解説 — `, P8 heading `RESPOSTAS　解答——ページ順。自分の番号を探そう`).
- ABSTRACT.txt: Japanese, single line, no ASCII double quotes, 493 B. Facts match the issue (Avengers/Dune two-day opening, 13th 2nd instalment, Mega >R$1bn, Sandy & Junior return, Fuvest 2nd phase, covid resurgence, 150 questions A2–B2, answers p. 8). ✓
- D2 re-test: CJK↔Latin junctions show correct spacing in the rendered cards and extracted text (footer `ポルトガル語本文　日本語解説`, `1 ページ（全8 ページ）`, kicker `VOL. 8　第8号`, gloss lines, P8 keys). No eaten spaces.

## 8-card visual check (cards P1–P8 in the edition dir, viewed in full + 2× crop of the kinsoku flag spot)

**8/8 pages clean on sight; 0 defects found.** Masthead/kicker/date, articles, gloss lines, photos + Japanese captions, day-by-day strip/table, exercise sections with Japanese instructions, P7 three columns + error clinic + readers' corner + golden sentences, P8 battery A–H + model text + Copacabana image + answers flow — no overflow, overlap, truncation, wrong image or footer intrusion on any page. P4 strip renders all 7 rows chronologically with the corrected dates and the note intact below. P5 card visibly shows `8.147 vagas na USP`. P6 word bank shows the singular citation form `internação` (by design) while the Q98 stem has the blank. P8 `150. ✓ モデル文は下（100語）`, `98. internações` and `112. B — «quando»＋未来の接続法は«estrear»をとる` legible with a clean gap above the footer.

## Observations (non-blocking)

- **P3 E VOCÊ? box ends with a 2-character line `ろう。`** (`svg/p3-cultura.svg`, col 3; source `content34.py:46`, unchanged by fix4). This is NOT a kinsoku violation under the stated class: the line starts with `ろ`, not with closing punctuation (。、、), and no line ends with an opening bracket. It is a short final line from breaking `送ろう` after `送` — legitimate Japanese word-internal line-breaking, cosmetically short but not a defined defect. Recorded only so the next round does not re-discover it; no fix required. (Same observation as R4.)
- **P7 A PALAVRA box splits `«A estreia»` across lines** (`«A` / `estreia»`) — the break is at the space between "A" and "estreia", a legitimate word-space break, not a defect. This is the spot my method-A kinsoku sweep flagged; confirmed clean by SVG dump + 2× crop (see Kinsoku section).
- **P4 E VOCÊ box splits `ポルトガル語` across lines** (`ポル / トガル語で…`) and **P7 A2 bridge splits `ブラジルで / は`** — normal Japanese line-breaking (no kinsoku violation: breaks are after `？` / inside a word, never before closing punctuation), not raised. (Same as R4.)
- **Q4/Q9/Q148 notes write `R$ 6.00`** (dot decimal) while the article uses Portuguese `R$ 6,00`. Consistent with the Japanese-note decimal-point convention in this edition (cf. Q22 `7.5%`, the documented pt-en precedent); unambiguous, not raised as an issue. (Same as R4.)

## Issues

None.

## Verdict

**Verdict: FINAL — 0 issues.**
