# Proofread — round 3 (independent) — 2026-w51-pt-ja

**Scope:** SOP §8 full round, from scratch. Edition `2026-w51-pt-ja` (target Portuguese, reader Japanese). Proofreader: independent round-3 agent, 2026-12-08. This round re-did every gate independently and does not take the builder's or the round-2 fix agent's conclusions on trust.

## SHA verification (4/4 match — checked before any other work)

| File | Size | SHA-256 (expected = actual) |
|---|---|---|
| `2026-w51-pt-ja.text.md` | 52,010 B | `b52f912bf88a37d6f188bf58c9341482d6a709a9a62eeb70ae8209800a009891` ✓ |
| `Lucerna-VOL8.pdf` (print) | 12,761,019 B | `710786b6d55fafe8d5fc87fb25d5f24ee1a6d3fa89b3911b3873573406d43c97` ✓ |
| `Lucerna-VOL8.web.pdf` (web) | 1,370,271 B | `794b69b7e0d504eddfcf61b956b89228a8a2bec1fc8322f5882f4d0597f9aee5` ✓ |
| `ABSTRACT.txt` | 493 B | `f9c45c0ea598d99c7e5b9bb4cc8d9deed673758c6cd701fcf211350ec1b527ab` ✓ |

## Round-2 fix re-verification (task items 1–2, independently re-checked)

- **Q150:** `text.md:1333` reads `150. ✓ モデル文は下（100語）` ✓. Both PDFs' P8 (plain and `-layout` extraction) show `150. ✓ モデル文は下（100語）` ✓, 0 occurrences of `Texto modelo abaixo` in either PDF. `Texto modelo abaixo` survives only as the registry key in `content8.py:111` (by design — the key stays Portuguese; `p8.py compare` keydiff is `[]`). Model text re-counted independently: 100 words ✓ (101 space-split tokens − 1 standalone `—`).
- **Same-class sweep (open-question / 作文 branch):** the Answers appendix has exactly one `✓` line (Q150) and exactly one 作文-type exercise. All 150 answer lines are continuous 1–150, no duplicates, no other registry key exposed. Types: 文の完成 74 / 選択 49 / 語彙 12 / 文を作る 7 / 正誤 3 / 書きかえ 4 / 作文 1 (Q150). No other item of the Q150 defect class exists in this edition.
- **Q112:** `content7.py:59` note is now `«quando»＋未来の接続法は«estrear»をとる` ✓; it appears in `text.md:1257`, in both PDFs' P8, and in `svg/p8-avaliacao.svg` ✓. Old form `未来形は接続法の` has 0 occurrences in `content*.py`, `svg/`, `text.md` and both PDFs.
- **Core inheritance:** shipped `core-pt/svg/p8-avaliacao.svg` SHA is `aba91276bff825bb831611f54aad4929fd25d943b347f75c31d325ea6ffaa985` ✓ (matches KIT §4; the stale `2e39c005…` is gone — verified by fresh read, not from a snapshot).
- **freeze `--strict-cjk`:** not applicable to this edition (pt-target fan-out; the Japanese explanation layer legitimately adds CJK — same裁定 as pt-zh-tw 2026-12-08 23:41 UTC). Non-strict diff matches the expected shape (see Gates).
- **Furniture labels:** section bars stay in the target language (VIDA/CULTURA/…); the Japanese furniture layer is intact (footer `ポルトガル語本文　日本語解説`, `ページ（全8ページ）`, gloss prefix `解説 — `, P8 heading `RESPOSTAS　解答——ページ順。自分の番号を探そう`). The Chinese moth label `Lucerna 三色蛾` on P1 is inherited verbatim from the core (`core-pt/svg/p1-capa.svg` carries the identical string) — frozen core content, not a fan-out change. No Chinese label was translated away and no Japanese furniture string is missing.

## Gates re-run (all independent, logs in my scratch `scratch-proof-pt-ja-r3-dec08/`)

- `freeze.py baseline` (core rebuilt from its own sources): **8/8 byte-identical, rc=0**; shipped core SVGs re-hashed unchanged by the run. Core p8 produced `aba91276…` = shipped.
- `freeze.py diff` (core → edition, non-strict): **rc=0**; added CJK **3884** chars (round 2: 3885 — the −1 is exactly the Q112 note shortening: `未来形は接続法の` 8 chars → `未来の接続法は` 7 chars), added Latin strings **284** (same as round 2). Added CJK is the Japanese explanation layer by design; per-page added-Latin counts match the fan-out shape.
- `p8.py compare` (core p8 vs edition p8, total 150): **CLEAN, missing=[] extra_count=0 keydiff=[]**, rc=0. Both sides 150 noted.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired), **0 flags**.
- `boxtitle_check.py`: 20 titles, 301 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal** (core also 0/0/0).
- `spill_sweep.py`: 31 boxes, 82 candidates, **0 SPILL, 82 OBSERVE** (all observes only).
- `pdftotext` print vs web: **byte-identical** (plain 50,862 B; `-layout` 106,703 B). (Layout is 2 B shorter than round 2's 106,705 B — consistent with the 1-char-shorter Q112 note; both PDFs agree with each other, which is the gate.)
- P8 (PyMuPDF, both PDFs): min font **10.125 pt** (above the 9.75 pt floor), true last baseline **1968.0 / 2025 pt** (57 pt spare), **0 spans with origin y > 1977**.
- `8.147` present once in print text; **zero** `8.747` in `text.md`, `content*.py`, `svg/`, `WEEKLY-KIT.md`, `ABSTRACT.txt`.

## Full read (text.md 1,333 lines, P1–P8 + Answers 1–150)

- Read in full. Portuguese core text, facts, numbers, dates: no drift from the core KIT §2. All weekday/date pairs re-checked with `date -d` (14–21 Dec 2026, 25/26/31 Dec, 1 Jan 2027, 6/7/13 Dec, 29 Nov, 21 Nov, 2/3/4/5/9/10/11 Dec, 24/26/27 Jan 2027, 18 Jan 2027, 20/27 Nov) — **all correct**. December solstice 21 Dec 2026, 17:50 São Paulo time — the printed `17h50` is correct.
- Fuvest/Unesp/Enem numbers (31.7k / 8,147; 65,706 / 5,850; reaplicação 15–16 Dec), covid chart (50.4% + 49.6% = 100%; 8,193 deaths; 10 states listed = 10 + DF), Palmeiras/Flamengo (2×1, 82/75 pts, Pedro 21 goals), Multishow TO-FILL preserved verbatim (1 occurrence in text.md) — all consistent between articles, exercises and answers.
- Exercise counts per page re-counted mechanically from the body: **10/18/18/18/18/18/12/38 = 150** (MATCH lines counted as 4 exercises per matching set, not 8 lines); levels A2 48 / B1 71 / B2 31 ✓. All 150 answers verified against stems/articles while reading; no wrong key found.
- P7: 8 golden sentences, all from this issue's own articles, attributions in-column with correct pages (P1 ×2, P2, P3, P4, P5, P6, P7); 4 error-clinic items; Readers' Corner disclosure present; NEXT WEEK (VOL.9) dates/weekdays correct (Mon 21, Fri 25, Sat 26, Thu 31, Fri 1 Jan).
- Japanese explanation layer: no non-Japanese leakage found; 彼/彼女/彼ら person labels are faithful translations of the core's own `(ele)/(ela)` labels; Q22 note `7.5%` (decimal point) vs key `7,5` is the documented pt-en precedent, explanatory note only.
- ABSTRACT.txt: Japanese, single line, no ASCII double quotes, 493 B. Facts match the issue (Avengers/Dune two-day opening, 13th 2nd instalment, Mega >R$1bn, Sandy & Junior return, Fuvest 2nd phase, covid resurgence, 150 questions A2–B2, answers p. 8). ✓
- D2 re-test: CJK↔Latin junctions show correct spacing in the rendered cards and extracted text (footer, kicker `VOL. 8　第8号`, gloss lines, P8 keys). No eaten spaces.

## 8-card visual check (cards P1–P8 in the edition dir, viewed in full + 2× crops of every defect)

**7/8 pages clean on sight; 1 defect class found, visible on 4 pages (see Issues).** Masthead/kicker/date, articles, gloss lines, photos + Japanese captions, day-by-day strip/table, exercise sections with Japanese instructions, P7 three columns + error clinic + readers' corner + golden sentences, P8 battery A–H + model text + Copacabana image + answers flow — no overflow, overlap, truncation, wrong image or footer intrusion on any page. P5 card visibly shows `8.147 vagas na USP`. P8 `150. ✓ モデル文は下（100語）` and `112. B — «quando»＋未来の接続法は«estrear»をとる` legible with a clean gap above the footer.

## Issues

One defect class — Japanese line-break rules (禁則処理, kinsoku): a Japanese line must not **begin** with closing punctuation (。、、」）) and must not **end** with an opening bracket (（「『). The renderer wrapped 9 Japanese strings so that the punctuation lands alone at a line edge, leaving a lone `。` / `、` / `（` visible on its own line. Each instance was confirmed twice: (a) mechanically, by grouping SVG `<text>` elements by baseline y — the punctuation is the sole element on that visual line; (b) visually, on 2× crops saved in my scratch (`qc-*.png`). Round 1 and round 2 missed this class (no gate checks kinsoku; the orphans are small at 0.75×). Fix per instance: shorten/reword the string (or add kinsoku handling to the wrapper) so the wrap no longer orphans the punctuation, then re-render the affected page and re-verify. All 9 are in the Japanese explanation layer; no Portuguese text is affected.

### Issue 1 — P1, A PALAVRA DA SEMANA gloss ends with a lone `。` on its own line

- **Location:** `svg/p1-capa.svg`, text element x=1439.5, y=1771.5 (fs 21.5); source `content12.py:108`.
- **Actual:** gloss `映画の初上映：今週は二つの大作が初登場。` wraps so the final `。` sits alone on the next line (crop `qc-p1-word-orphan.png`).
- **Fix suggestion:** shorten the gloss by ≥1 character (e.g. drop `今週は` or reword) so `。` stays on the same line.

### Issue 2 — P4, E VOCÊ? box ends with a lone `。` on its own line

- **Location:** `svg/p4-esporte.svg`, x=1461.5, y=813.1 (fs 21.5); source `content34.py:140`.
- **Actual:** `…ポルトガル語で二文書いて編集部に送ろう。` wraps so the final `。` sits alone on the next line (crop `qc-p4-evoce-orphan.png`).
- **Fix suggestion:** shorten the box text by ≥1 character (e.g. `二文` → `2文` is not a fix — shorten wording, e.g. drop `編集部に` or tighten the question) so `。` stays on the same line.

### Issue 3 — P7, B1 bridge: line starts with `、` and the sentence ends with a lone `。`

- **Location:** `svg/p7-lingua.svg`, B1 column x=538.5; line-start `、` at y=687.1, lone `。` at y=716.8 (fs 20.5); source `content7.py:36`.
- **Actual:** bridge `マネ・ガリンシャ競技場での決勝を語るときはpretérito perfeitoを使う：vencer、marcar、descontarを過去形で、単数と複数の両方で。` wraps as `…vencer、marcar、` / `、descontarを過去形で、単数と複数の両方で` / `。` — one line begins with `、`, and the final `。` is alone on its own line (crop `qc-p7-b1-bridge.png`).
- **Fix suggestion:** shorten the bridge (e.g. `単数と複数の両方で` → `単数・複数で`) so neither the `、` nor the `。` is orphaned.

### Issue 4 — P7, A2 bridge ends with a lone `。` on its own line

- **Location:** `svg/p7-lingua.svg`, A2 column x=88.0, y=811.9 (fs 20.5); source `content7.py:19`.
- **Actual:** bridge `…ブラジルではPapai Noel、ポルトガルではPai Natal。` wraps so the final `。` sits alone on the next line (crop `qc-p7-a2-bridge.png`).
- **Fix suggestion:** shorten the bridge by ≥1 character so `。` stays on the same line.

### Issue 5 — P8 answers, Q127 note ends with a lone `。` on its own line

- **Location:** `svg/p8-avaliacao.svg`, answers column 4, x=1439.5, y=1616.9 (fs 13.5); source `content8.py:45` (same note string also at `content56.py:218` for Q92).
- **Actual:** `127. A — 50.4%＝ウイルス特定済みSRAG死者に占めるコロナの割合。` wraps so the final `。` sits alone on the next line (crop `qc-p8-q127-orphan.png`).
- **Fix suggestion:** shorten the note by ≥1 character (e.g. `死者に占めるコロナの割合` → `死者に占めるコロナ割合`); if the string is shared with Q92, apply the same shortening there and re-verify both.

### Issue 6 — P8 answers, Q90 note ends with a lone `。` on its own line

- **Location:** `svg/p8-avaliacao.svg`, answers column 3, x=989.0, y=1677.8 (fs 13.5); source `content56.py:214`.
- **Actual:** `90. A — 保健省はワクチン接種を促すメッセージをWhatsAppで送信。` wraps so the final `。` sits alone on the next line (crop `qc-p8-q90-orphan.png`).
- **Fix suggestion:** shorten the note by ≥1 character (e.g. `メッセージをWhatsAppで送信` → `メッセージをWhatsAppで送る`).

### Issue 7 — P8 answers, Q32 note ends with a lone `。` on its own line

- **Location:** `svg/p8-avaliacao.svg`, answers column 1, x=88.0, y=2348.4 (fs 13.5); source `content34.py:77`.
- **Actual:** `32. B — 第4のろうそくは20日に灯る、紫色。ピンクは13日に灯った。` wraps so the final `。` sits alone on the next line (crop `qc-p8-q32-orphan.png`).
- **Fix suggestion:** shorten the note by ≥1 character (e.g. `ピンクは13日に灯った` → `ピンクは13日に灯る` — no: that changes the tense/meaning; shorten elsewhere, e.g. `第4のろうそくは20日に灯る、紫色` → `第4のろうそくは20日、紫色に灯る`).

### Issue 8 — P8 answers, Q128 note line ends with an opening `（`

- **Location:** `svg/p8-avaliacao.svg`, answers column 4, x=1439.5, y=1645.8 (fs 13.5); source `content8.py:47`.
- **Actual:** `128. C — トマス・ナストが『メリー・オールド・サンタクロース』（` ends the line with `（`, and `1881年）を描いた。` starts the next line — a line must not end with an opening bracket (visible in the P8 card and in the `qc-p8-q127-orphan.png` crop, bottom edge).
- **Fix suggestion:** shorten the note so `（1881年）` stays together on one line (e.g. drop `トマス・ナストが` → `ナストが`, or shorten the title gloss).

### Issue 9 — P7, B1 bridge line-start `、` (counted with Issue 3's string, listed separately as its own line-edge violation)

- **Location:** `svg/p7-lingua.svg`, B1 column x=538.5, y=687.1 (fs 20.5); source `content7.py:36`.
- **Actual:** the wrapped line reads `、descontarを過去形で、単数と複数の両方で` — it begins with `、`, which must not start a line (crop `qc-p7-b1-bridge.png`). Same string as Issue 3; one rewording fixes both, but it is a second, distinct line-edge violation.
- **Fix suggestion:** same as Issue 3 (shorten the bridge so the wrap moves).

## Observations (non-blocking)

- **WEEKLY-KIT.md still lists the pre-fix2 SHAs** (text `85eb012e…` 52,047 B; print `7d8ac4e1…`; web `14910de4…`) — the fix agent recorded the new SHAs only in FIX2-LOG.md. Record-keeping only; the deliverables themselves are correct. Suggest updating the KIT's Deliverables section when the fix round lands.
- **Q4/Q9/Q148 notes write `R$ 6.00`** (dot decimal) while the article uses Portuguese `R$ 6,00`. Consistent with the Japanese-note decimal-point convention in this edition (cf. Q22 `7.5%`, the documented pt-en precedent); unambiguous, not raised as an issue.
- **P1/P4/P5 Japanese boxes wrap Latin names mid-word** in a few places (e.g. P4 E VOCÊ `フラコ・ロペス？ポル / トガル語で…` splits `ポルトガル語` across lines) — normal Japanese line-breaking (no kinsoku violation: the break is after `？` and before `ポ`), not raised.

## Verdict

**Verdict: NOT FINAL — 9 issues.**
