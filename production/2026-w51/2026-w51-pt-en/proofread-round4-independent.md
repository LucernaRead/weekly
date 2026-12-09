# Proofread — Round 4 (independent) — 2026-w51-pt-en

- **Edition:** 2026-w51-pt-en (target Portuguese × native English)
- **Round:** 4, independent (fresh, skeptical view)
- **Date:** 2026-12-09 (press time 7 Dec 2026)
- **Scope:** SOP `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/SOP-2026-w51.md` §8; brief `brief-proofreader.md`
- **Edition dir:** `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-pt-en/`
- **Core reference:** `/home/hatch/workspace/weekly-git/production/2026-w51/core-pt/` (read-only; NOT touched)
- **Scratch (logs/evidence):** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-pt-en-r4-dec08/`

## 1. SHA verification — all four match

Verified 2026-12-09 by `sha256sum`:

| File | SHA-256 | Size | Result |
|---|---|---|---|
| `2026-w51-pt-en.text.md` | `e80a851be574670824beac022e3e063ad503af99184147d1a6bce76b02f0f40f` | 51,121 B | ✓ match |
| `Lucerna-VOL8.pdf` (print) | `d84bdc908b2f327c5346dc8f560106b21ac877d61ce3f0f927797b5d1eb5e79e` | 9,428,603 B | ✓ match |
| `Lucerna-VOL8.web.pdf` (web) | `c9aff4e2fdf9378c65cb41d45759b047c62909d6225fd0dd3586378b232973a9` | 936,124 B | ✓ match |
| `ABSTRACT.txt` | `0f6cb04de4cc20633f524635c6724d074a55de799670d12a857f0db900a2abb5` | 297 B | ✓ match |

## 2. Gate re-runs — all passed (logs in scratch)

- **`freeze.py diff` core-pt/svg vs edition svg: rc=0.** Per-page +/−: p1 +29/−27, p2 +31/−30, p3 +39/−40, p4 +31/−32, p5 +36/−35, p6 +22/−23, p7 +39/−39, p8 +182/−196. Added CJK total = 1 × U+3000 (P1 masthead, same as R2/R3). Direct JSON comparison vs R3's freeze diff: pages 1, 2, 4, 5, 6, 7, 8 are IDENTICAL to R3; P3 differs by exactly 2 added lines ("reúne Ivete Sangalo e Zeca Baleiro", "num concerto beneficente.") and 2 removed lines ("reúne Ivete Sangalo, Zeca Baleiro e", "Maria Rita num concerto beneficente.") — the FIX4 sentence reflow, nothing else. (`freeze-diff-r4.log`, `freeze-diff-r4.json`)
- **`p8.py compare`: CLEAN** — core 150 noted, edition 150 noted, missing=[], extra_count=0, **keydiff=[98]** (the deliberate documented Q98 plural deviation from FIX3, same pattern as ko-fr [137,138,139]). No other keydiff. (`p8-compare-r4.log`)
- **`occlusion_audit.py` edition svg `--core` core-pt/svg: rc=0**, selftest OK (all 6 classes fired; clean controls silent), **0 flags; core 0 flags; NEW vs core 0**. (`occlusion-r4.log`)
- **`boxtitle_check.py`: 0 DEFECT, 0 OBSERVE, 0 marginal** (20 titles, 227 body lines). (`boxtitle-r4.log`)
- **`spill_sweep.py`: 0 SPILL, 69 OBSERVE** (same class/count as R2/R3; all below-threshold candidates). (`spill-r4.log`)
- **`freeze.py baseline` (edition build dir → fresh rebuild in scratch): 8/8 SVGs byte-identical**; p3 `1b5502e2…` matches FIX4's post-fix hash; p4 `bf0c0938…` and p8 `78a7fa3e…` match FIX3's hashes; shipped edition SVGs unchanged by the run. (`freeze-baseline-ed-r4.log`)
- **`pdftotext` print vs web: byte-identical**, plain and `-layout`, 48,066 bytes each. (`print-r4.txt`, `web-r4.txt`, `print-layout-r4.txt`, `web-layout-r4.txt`)
- **P8 true last baseline (PyMuPDF): max span origin y = 1968.0 pt on all 8 pages** (footer, page height 2025 pt). **Min font whole doc 10.125 pt; P8 min font 10.125 pt** (floor 9.75 pt). SVG max text-node y = 2624.0 on all 8 pages (footer line; page height 2700). (`p8-baseline-r4.log`)
- **`tables.py vol 2026-w51` → vol 8 ✓.**
- **Kinsoku sweep: N/A** (native=en, not a Japanese-reader edition).

## 3. FIX4 verified — the Maria Rita fix (this round, independently)

- **The fix is in place:** `content34.py:19` now reads "…reúne Ivete Sangalo e Zeca Baleiro num concerto beneficente."; text.md:319 identical; print PDF pdftotext line 620 identical; P3 card shows the fixed sentence legibly, no overflow. **`Maria Rita` occurs 0× in text.md, 0× in the print PDF text layer, 0× in the web PDF text layer, and 0× in the edition SVGs.**
- **Verified with my own fresh web searches (not the fix agent's sources):**
  - Sympla event page (bileto.sympla.com.br/event/130445): "19/12 – Ivete Sangalo; 20/12 – Zeca Baleiro e atração extra a ser anunciada." Sala Principal do TCA, benefit for Hospital Martagão Gesteira.
  - NV (nv.inf.br, 19 Nov 2026): 19–20 Dec (Sat/Sun), "Ivete Sangalo na primeira noite e Zeca Baleiro na segunda", Coral Vozes da Vida; no Maria Rita.
  - Alô Alô Bahia (19 Nov + 2 Dec 2026): Ivete 19 Dec 20h; Zeca 20 Dec with Guilherme Arantes confirmed as the extra act (20 Dec, 19h).
  - Maria Rita's show is a separate event: Sympla (event/126867) "Show: Maria Rita – Redescobrir Vol.2; Data: 11 de Dezembro de 2026; Horário: 19 horas; Local: Concha Acústica do TCA"; Alô Alô Bahia (4 Dec): "retorna a Salvador no dia 11 de dezembro (sexta-feira)… às 19h, na Concha Acústica"; Minuto Zero: "Para a semana seguinte, veja o Natal das Estrelas, com Ivete e Zeca Baleiro" — explicitly two separate events.
  - Negative check: a targeted search for `"Maria Rita" "Natal das Estrelas"` returns no source linking her to the concert — only the TCA December programme listing both as separate December shows.
  - `date -d`: 2026-12-19 Saturday, 2026-12-20 Sunday, 2026-12-11 Friday ✓ — all weekday claims in the brief check out.
- **Core untouched (as required):** core-pt `content34.py:19` still carries the old sentence with Maria Rita. That is the inherited defect in core and the other pt editions; it is a parent decision whether to correct them, and it does not count against this edition, which is fixed in-map.

## 4. FIX3 items verified intact (this round, independently)

- **Q98:** text.md:1229 reads `98. [B2] Sentence completion — internações (internações = hospital stays for treatment)` ✓; print PDF pdftotext line 2501 `98. internações — internações = hospital stays for treatment` ✓; P8 card shows the same line ✓. The stem (`As ___ por covid-19 estão crescendo em dez estados.`) agrees in number with its key. Word-bank citation forms at text.md:669/:773 deliberately stay singular (lemma) per the brief — not a defect.
- **Grêmio–Mirassol strip date `Qua 02.12`:** verified with my own searches: OneFootball match sheet "GRÊMIO 1 x 0 MIRASSOL, Campeonato Brasileiro – 38ª rodada, Data e horário: 02/12/2026 (quarta-feira), às 21h30"; Sportradar "Wednesday, 2 December 2026… 1–0"; VAVEL "Na noite desta quarta-feira (2)". `date -d 2026-12-02` = Wednesday ✓.
- **Benfica–Nacional strip date `Sáb 05.12`:** verified with my own searches: pitchlabstats "Nacional 0–4 Benfica · Primeira Liga · Saturday 5 December 2026"; OneFootball "neste sábado (5)"; sportytrader "05/12/2026, 0-4". `date -d 2026-12-05` = Saturday ✓.
- **Other 5 strip rows unchanged and chronological:** Sáb 21.11 Palmeiras 1×1 Flamengo; Qua 02.12 Flamengo 0×0 Chapecoense; Sáb 05.12 Braga vence / Porto 2×2 Santa Clara; Dom 06.12 Palmeiras 2×1 Grêmio; Dom 24.01 Supercopa Flamengo × Palmeiras. Strip order on the P4 card: 21.11 → 02.12 → 02.12 → 05.12 → 05.12 → 06.12 → 24.01 ✓. **`Dom 06.12` count = 1** (grep on text.md) ✓. The strip footnote ("os jogos de novembro e de 2 de dezembro já tinham acontecido") is consistent.
- **Q150 did not regress:** text.md:1333 `150. ✓ Model text below (100 words)` ✓; print PDF pdftotext line 2616 identical ✓; model text counted by my own run = 100 words (split, excluding standalone `—`) ✓; P8 card shows `150. ✓ Model text below (100 words)` ✓.

## 5. Task-specific checks (my own runs)

- **Token-aware key-in-article check — all 150 keys** (`keycheck-r4.py` / `keycheck-r4.txt`; registry extracted by AST-parsing content\*.py as text, never imported): **134 verbatim, 16 prefix-only, 0 MISSING** — same breakdown and same 16 prefix-only keys as R3 (verb conjugations, sentence-building/transformation keys, Q150 meta-pointer; each adjudicated in R3 §4). **Zero genuine missing keys.**
- **Full text read (text.md lines 1–1333):** all articles, boxes, exercises and all 150 answers read and checked against stems — numbering 1–150 continuous; MC letters, numbers (82, 691, 7,5, 34, 50,4%/49,6%, 8.193), conjugations, matching letters, sentence-building/transformation outputs all correct. No new issue found beyond the R3 list (all resolved).
- **Weekday spot-checks (`date -d`):** 2026-12-02 Wed, 12-05 Sat, 12-06 Sun, 12-13 Sun, 12-14 Mon, 12-15 Tue, 12-16 Wed, 12-17 Thu, 12-18 Fri, 12-19 Sat, 12-20 Sun, 12-21 Mon, 12-25 Fri, 12-26 Sat, 2027-01-01 Fri, 2027-01-24 Sun — all weekday claims in the text match.
- **P7 `FRASES DA SEMANA`:** all 8 quotes verbatim in the issue with correct source pages (1, 1, 2, 3, 4, 5, 6, 7) ✓.
- **D2 junction / masthead:** `VOL. 8　EIGHTH EDITION` with U+3000 separator renders with correct spacing on the P1 card; no eaten space anywhere.
- **Leakage scan:** text-node scan of all 8 SVGs: only TO-FILL ×1 (P3, legitimate placeholder — Multishow winners, ceremony Wed 9 Dec, after 7 Dec press time); 0× TODO/FIXME/W50/VOL.6/2026-w50/W49. VOL.7 ×1 in text.md (P7 reader-letters disclosure, legitimate).
- **ABSTRACT.txt:** reader-language (English) summary, names this issue's real topics (Avengers/Dune, 13th salary, Mega da Virada, Sandy & Junior, Fuvest, covid), A2–B2, 150 exercises — no invented facts ✓.

## 6. Issues — none

R3's single issue (Maria Rita in the `Natal das Estrelas` lineup) is fixed and independently re-verified. No new issue was found in this full round.

## 7. Non-issues (checked, adjudicated, not defects)

- p8 keydiff=[98] ONLY — deliberate, documented FIX3 deviation; expected and accepted per brief.
- Q98 word-bank citation forms stay singular (lemma) at text.md:669/:773 — deliberate per brief.
- P3 `[TO-FILL: vencedores do Prêmio Multishow 2026, 9 de dezembro]` — carried from core; ceremony Wed 9 Dec, after 7 Dec press time; printed placeholder, expected.
- VOL.7 ×1 (P7 reader-letters disclosure) — legitimate.
- P7 A2 column repeats the «em»-with-date point twice — deliberate recapitulation, core round 3.
- P3 «PALAVRAS DA MÚSICA» and «Nota» boxes use «·» as list separator — established glossary-box style, core round 2.
- Q56–59 comparatives compare goals to points — number-only practice, core round 2.
- Q22 key `7,5` vs English note `7.5%` — English decimal-point convention in the reader-language note, intentional, round 1.
- Large white gap between P7 `FRASES DA SEMANA` and the `A PRÓXIMA SEMANA (VOL.9)` band — layout whitespace, not a defect.
- P1 masthead U+3000 separators render with correct spacing; no D2 eaten-space defect.
- P3 photo caption "A concert in Budapest in 2021" (Ruda Jesień / Wikimedia Commons, CC0) — **not independently verified this round**: web search for a Roberto Carlos Budapest 2021 concert returned no confirming or contradicting source (same as R3). It is inherited verbatim from core-pt and was not flagged in core rounds; without contradicting evidence I do not raise it as an issue. Recorded here as a verification limit, not a defect.
- Core-pt still contains the old Maria Rita sentence — inherited, out of scope for this edition (in-map fix only, core untouched per standing rule); parent decision whether to correct core/siblings.

## 8. Visual check — 8 cards (cards/\*.png, viewed in full)

- **P1:** masthead, photo + English caption, quiz; no overflow, overlap, truncation, or footer intrusion. ✓
- **P2:** day strip + exercises; clean. ✓
- **P3:** Roberto Carlos photo + English caption, TO-FILL visible in article text, Advent box; the fixed sentence "reúne Ivete Sangalo e Zeca Baleiro num concerto beneficente." renders legibly, no overflow, overlap, or truncation; rest of the page clean. ✓
- **P4:** day-strip table chronological with both fixed dates (`Qua 02.12` Grêmio, `Sáb 05.12` Benfica) + numbers box; clean. ✓
- **P5:** library photo + English caption, `O PLANO DA ESPERA`; clean. ✓
- **P6:** chart bars 50.4%/49.6% proportional, timeline box; Q98 stem visibly reads `As ___ por covid-19 estão crescendo em dez estados.`; gloss box keeps singular lemma `internação` as intended. ✓
- **P7:** three level columns, ERROS COMUNS (4 items), A PALAVRA, CARTAS DOS LEITORES, FRASES DA SEMANA (8 quotes + page attributions), A PRÓXIMA SEMANA (VOL.9) band, Santa image + English caption; clean. ✓
- **P8:** sections A–H, model text, Copacabana photo + English caption, RESPOSTAS with all 150 answers, `98. internações — internações = hospital stays for treatment` and `150. ✓ Model text below (100 words)` visible; clean. ✓

**Verdict: FINAL — 0 issues.**
