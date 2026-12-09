# FIX3-LOG — W51 pt-en, round 2 → round 3 (fix agent, 2026-12-09 ~00:20–00:50 UTC)

Edition: 2026-w51-pt-en (target pt × native en). R2 verdict NOT FINAL, 3 issues.
All three fixed IN-MAP only. core-pt untouched. No git operations, no index.json edits.

## Pre-fix SHAs (verified on disk before any edit — all match the brief)
- text.md `41e1b6a369b9f2cb0ba9039ad5c55d06d68c45a3d076ab1805757fcbd97b4620` (51,134 B)
- print `Lucerna-VOL8.pdf` `277b4c517983001e2ece72ec2706313044a07fc59219c81dd8e4300781b58a53` (9,428,613 B)
- web `Lucerna-VOL8.web.pdf` `ec0c56c0314aeb9bc4c60cc182684fdb9dd9ec1054400865ba241ffa13fca076` (936,139 B)
- ABSTRACT.txt `0f6cb04de4cc20633f524635c6724d074a55de799670d12a857f0db900a2abb5` (297 B, unchanged by this fix)

## Fix 1 — Q98 key "internação" → "internações" (number agreement)
- Stem (P6 D "AS PALAVRAS DA PROVA"): "As ___ por covid-19 estão crescendo em dez estados."
  The blank follows plural "As"; the article itself says "as internações … estão crescendo".
- Change (content56.py:234, registry key + note only):
  - key `"internação"` → `"internações"`
  - note `"internação = a stay in hospital for treatment"` → `"internações = hospital stays for treatment"`
- text.md:1229 now reads `98. [B2] Sentence completion — internações (internações = hospital stays for treatment)`.
  P8 RESPOSTAS now prints `98. internações — internações = hospital stays for treatment`
  (print PDF pdftotext line 2501; confirmed on the P8 card).
- Deliberate consequence: `p8.py compare` now reports **keydiff=[98]** (core 150 noted,
  edition 150 noted, missing=[], extra_count=0). Accepted and documented — same pattern as
  ko-fr R2 keydiff=[137,138,139]. No other keydiff.
- Judgement call on text.md:669 / :773 (vocab-box gloss line and "Use the words from the box" line):
  both KEEP the singular lemma ("internação — a stay in hospital for treatment" /
  "Use the words from the box: internação · linhagem · adesão · reforço"). The brief says the
  vocab-box citation form (singular lemma) stays as-is, and the proofreader's own note is that
  "The P6 D word box gives lemmas, but the paper's own convention is that the key is the form
  that fits the blank" — so the box/gloss stay lemmas and only the key inflects. The gloss
  box is consistently lemma-form throughout (cf. "reforço" glossed singular while the article
  uses plural "reforços"); pluralising only "internação" there would break the box's own
  convention. The "plural consistency" adjustment is therefore the key's note/gloss
  ("internações = hospital stays for treatment"), not the lemma citation forms.
  Verified by diff: re-exported text.md differs from build-1 only at the strip lines, :1229,
  and the pre-existing F2 Q150 line (:1333) — :669 and :773 byte-identical.

## Fix 2 — P4 day strip: Grêmio 1 × 0 Mirassol "Dom 06.12" → "Qua 02.12"
- Verified independently via the web BEFORE changing (not taken on the proofreader's word):
  OneFootball match sheet "GRÊMIO 1 x 0 MIRASSOL, Campeonato Brasileiro – 38ª rodada,
  Data e horário: 02/12/2026 (quarta-feira), às 21h30"; VAVEL "Na noite desta quarta-feira (2)";
  bolavip "nesta quarta-feira (2)"; Sportradar "Wednesday, 2 December 2026, Matchday 38, 1–0".
- Change (content34.py rows): the Grêmio row date "Dom 06.12" → "Qua 02.12", and the row was
  moved up to sit directly under the Flamengo row so the day-by-day strip stays chronological
  (02.12 after 06.12 would have been out of order). Strip order now: Sáb 21.11, Qua 02.12
  Flamengo, Qua 02.12 Grêmio, Sáb 05.12 Braga/Porto, Sáb 05.12 Benfica, Dom 06.12 Palmeiras,
  Dom 24.01 Supercopa. The strip footnote ("os jogos de novembro e de 2 de dezembro já tinham
  acontecido") is now consistent with the Grêmio game being a Dec 2 game.
- The P4 article body needed no change (it gives no date for this game).

## Fix 3 — P4 day strip: Benfica 4 × 0 Nacional "Dom 06.12" → "Sáb 05.12"
- Verified independently via the web BEFORE changing: Sportradar "Nacional da Madeira vs SL
  Benfica, Matchday 13, Saturday, 5 December 2026, 0–4"; 24horas "goleou o Nacional, por 4-0,
  este sábado, dia 5"; sportytrader "05/12/2026, 0-4"; quemjoga "sábado, 5 de dezembro de 2026";
  desporto365 / pitchlabstats likewise place it Saturday 5 December.
- Change (content34.py rows): the Benfica row date "Dom 06.12" → "Sáb 05.12", kept as its own
  row directly under the existing "Sáb 05.12 — Portugal — Braga vence; Porto 2 × 2 Santa Clara"
  row. The P4 article body needed no change ("fim de semana de 5 e 6 de dezembro" is correct).

## Rebuild
- text.md re-exported with the fan-out `export_text_fanout.py` (copied to my scratch, unmodified
  except paths already pointing at this edition): 51,133 B, 150 exercises, registry keydiff vs
  core printed by the exporter: [98].
- `run.py` re-ran clean (rc=0, TOTAL 150, model words 100) with NO render lock held.
- Render lock: the lock was held by an orphaned `fanout-nl-it-dec08 pid=33902` claim
  (00:14:41Z; that driver was killed by the ~00:16 runtime restart mid-render). Its pid was
  verified dead, but the lock was under 30 minutes old, so per the stale rule I waited instead
  of removing it. My driver polled 5 s, claimed the lock at 00:45:54Z (attempt 284), ran
  render.py (exit 0, print PDF 9,428,611 B) + webpdf.py (exit 0, web PDF 936,131 B,
  48,078 text bytes), released the lock 00:46:47Z. Lock released only after verifying owner.txt
  was still mine.
- SVG hashes after rebuild: p1/p2/p3/p5/p6/p7 byte-identical to build 2 (p6 unchanged, as the
  Q98 key prints only on P8); p4 `bf0c0938…` (was `3eff2baf…`), p8 `78a7fa3e…` (was `cf801b2a…`).

## Gates (all re-run, logs in scratch-fix-pt-en-r2-dec08/)
- `freeze.py diff` core-pt/svg vs edition svg: rc=0. p1 +29/−27, p2 +31/−30, p3 +37/−38,
  p4 +31/−32, p5 +36/−35, p6 +22/−23, p7 +39/−39, p8 +182/−196; total added CJK 1 (U+3000,
  P1 masthead, as R2). p4 delta vs R2 (+29/−30 → +31/−32) is exactly the two date swaps:
  added "Qua 02.12" ×1, "Sáb 05.12" ×1; removed "Dom 06.12" ×2. p8 added/removed lists show
  only the intended key line plus the pre-existing translation difference on Q51.
- `p8.py compare`: core 150 noted, edition 150 noted, missing=[], extra_count=0,
  **keydiff=[98]** (deliberate, see Fix 1).
- `occlusion_audit.py` edition svg `--core` core-pt/svg: rc=0, selftest OK (all 6 classes fired),
  0 flags; core 0 flags; NEW vs core 0.
- `pdftotext` print vs web: byte-identical, plain AND `-layout` (48,078 bytes each).
- Q150 NOT regressed: text.md:1333 `150. ✓ Model text below (100 words)`; content8.py:139
  `== "Writing"` in sync with `:111`; print PDF pdftotext line 2616 identical.
- P4 strip confirmed in the rendered PDF (print pdftotext lines 988–1012) AND by eye on the
  P4 card: "Qua 02.12 — Grêmio 1 × 0 Mirassol" and "Sáb 05.12 — Benfica 4 × 0 Nacional",
  chronological, clean layout, no overflow. P8 card eyeballed: "98. internações — internações =
  hospital stays for treatment" and "150. ✓ Model text below (100 words)" render correctly.

## New SHAs (verified with sha256sum on disk)
- text.md `4c1079c7b8308124132ac70f195b84eba7f39d97b2b10cd2ff800cc2d062c961` (51,133 B)
- print `Lucerna-VOL8.pdf` `9f56e4d5d6c9b9a7eba466aa24cf01ecc37ac795b7510535b1460b76286ebba7` (9,428,611 B, fat — never enters the commit)
- web `Lucerna-VOL8.web.pdf` `66181345f45606acac127b29889c9b38b5bfb672b601e4fbef2e02732ee01f26` (936,131 B)
- ABSTRACT.txt `0f6cb04de4cc20633f524635c6724d074a55de799670d12a857f0db900a2abb5` (297 B, unchanged)

## Note for the parent (not a fix-agent call)
- The same two strip dates are wrong in core-pt and in all 11 sibling pt editions (inherited
  defect; core round 3 checked weekday-label vs date consistency only, not event dates).
  Whether the already-FINAL pt editions get corrected is a parent decision.
- Same for Q98: the singular key is in core-pt and all 11 pt editions.
