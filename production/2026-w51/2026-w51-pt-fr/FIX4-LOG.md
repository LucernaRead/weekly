# FIX4-LOG — W51 pt-fr round-4 fix (P4 day-strip dates)

## Defects (found in proofread round 4 independent, 2026-12-08/09)

Both in the P4 fixture strip "O FIM DA TEMPORADA, DIA A DIA"
(`content34.py` rows list), carried in text.md, P4 SVG and both PDFs.
Both are core-inherited (same wrong dates in core-pt `content34.py:156,158`
and therefore in all 11 pt fan-outs); the fix below is **in-map, this
edition only** — core-pt was deliberately NOT changed (parent decision
pending on FINAL editions; see note at the end).

- **Issue 1:** strip dated Benfica 4 × 0 Nacional as `Dom 06.12`.
  The match was played **Saturday 5 December 2026**, 15:30 Lisbon,
  Estádio da Madeira, matchday 13 (Pavlidis 3', 53', 84'; Prestianni 21').
- **Issue 2:** strip dated Grêmio 1 × 0 Mirassol as `Dom 06.12`.
  The match was played **Wednesday 2 December 2026**, 21h30 Brasília,
  Arena do Grêmio, Brasileirão round 38 (Gustavo Martins 67').

## Independent web verification (done by this fix agent BEFORE changing)

- **Benfica–Nacional, Sat 5 Dec 2026:** Sky Sports live commentary
  (05.12.2026, Nacional 0–4 Benfica); LiveScore (Sat Dec 05 2026,
  2026-12-05T15:30:00Z); pitchlabstats ("Nacional 0–4 Benfica ·
  Primeira Liga · Saturday 5 December 2026"); stadiro ("Saturday 5
  December 2026, 15:30 Portuguese time · Estádio da Madeira … Liga
  Portugal, Matchday 13"); OneFootball (published 2026-12-05).
  All agree on Sat 5 Dec — matches R4's cited sources.
- **Grêmio–Mirassol, Wed 2 Dec 2026:** Sportradar ("Matchday 38 on
  Wednesday, 2 December 2026 … Winner: Gremio 1-0"); OneFootball
  ("beat Mirassol 1-0 on Wednesday … 38th round … Gustavo Martins");
  FIFA match centre ("Regular Season · 02 Dec 2026 … Grêmio 1 · 0
  Mirassol"); Flashscore (02.12.2026 19:30). All agree on Wed 2 Dec —
  matches R4's cited sources.
- Cross-check: `date -d` confirms 2026-12-05 is a Saturday and
  2026-12-02 is a Wednesday (implicit in the sources above; the R4
  report already verified the weekdays).

## Fix (edition only; core untouched, no other edition touched)

`content34.py` rows list, still 7 rows, now in chronological order,
one match per row (no merges — each match keeps its own row):

| row | before | after |
|---|---|---|
| 1 | Sáb 21.11 — Palmeiras 1 × 1 Flamengo | unchanged |
| 2 | Qua 02.12 — Flamengo 0 × 0 Chapecoense | unchanged |
| 3 | **Dom 06.12 — Grêmio 1 × 0 Mirassol** | **Qua 02.12 — Grêmio 1 × 0 Mirassol** (moved up to sit with the other round-38 game) |
| 4 | Sáb 05.12 — Braga vence; Porto 2 × 2 Santa Clara | unchanged |
| 5 | **Dom 06.12 — Benfica 4 × 0 Nacional** | **Sáb 05.12 — Benfica 4 × 0 Nacional** |
| 6 | Dom 06.12 — Palmeiras 2 × 1 Grêmio (Copa final) | unchanged |
| 7 | Dom 24.01 — Supercopa 2027 | unchanged |

- The strip note ("…os jogos de novembro e de 2 de dezembro já tinham
  acontecido…") is still true and unchanged.
- No fan-out map update needed: the strip date rows are core content
  copied verbatim; `scratch-fanout-pt-fr-dec08/map.json` contains no
  strip-date entries (verified: 0 hits for the date strings).
- **Not changed (by design):** Q98 (`content56.py:234` stays
  `internações`; text.md:1229 stays
  `98. [B2] Complétez la phrase — internações (internações =
  l'hospitalisation)`), Q150 (text.md:1333 stays
  `150. ✓ Texte modèle ci-dessous (100 mots)`; `content8.py:139` stays
  `== "Écriture"`), the other 5 strip rows, the article body (already
  correct: "fim de semana de 5 e 6 de dezembro"), ABSTRACT.txt.
- Re-exported text.md with `scratch-fix-pt-fr-r4-dec08/export_text_fix4.py`
  (stub-bslib4 export, same as FIX3); registry keydiff vs core still
  `[98]` (the accepted Q98 deliberate deviation).
- Re-rendered under the render lock (`render_driver_fix4.sh`): run.py →
  render.py → webpdf.py, all exit 0, lock claimed 2026-12-09T00:48:58Z
  and released 2026-12-09T00:50:13Z (waited ~21 min for the lock behind
  fanout-nl-it, fix-pt-ja, fix-pt-de, fix-pt-zh-tw, fix-pt-ko,
  fanout-nl-fr, fix-pt-zh-cn, fix-pt-ru, fix-pt-en, fanout-nl-ja,
  fix-pt-nl). 0 FLOW OVERFLOW / 0 HEAD TOO WIDE.

## Verification (all gates re-run post-fix)

- text.md diff vs pre-fix: exactly the strip block (lines 449–471):
  Grêmio row moved from the Dom 06.12 position to Qua 02.12, Benfica
  date Dom 06.12 → Sáb 05.12; 1333 lines, byte-identical elsewhere
  (+1 byte total: "Sáb" is 4 UTF-8 bytes vs "Dom" 3).
- SVG determinism vs pre-fix SHAs: p1–p3, p5–p8 byte-identical, only
  p4 changed (`89ac9b00…` → `f86f862b…`).
- P4 SVG strip rows (by y-coordinate): 1165 Sáb 21.11 Palmeiras–
  Flamengo; 1209 Qua 02.12 Flamengo–Chapecoense; 1253 Qua 02.12
  Grêmio–Mirassol; 1297 Sáb 05.12 Braga/Porto; 1341 Sáb 05.12
  Benfica–Nacional; 1385 Dom 06.12 Palmeiras–Grêmio (Copa); 1429
  Dom 24.01 Supercopa. The only remaining `Dom 06.12` is the Copa
  final row.
- `p8.py extract` (edition P8 SVG, total 150): noted set = **150 of 150**.
- `p8.py compare`: **CLEAN**, missing=[] extra_count=0 uncertain=[]
  **keydiff=[98]** (deliberate Q98 deviation, unchanged from R3/R4).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent), **0 flags**, rc=0.
- `freeze.py baseline` (core-pt rebuild): **8/8** byte-identical, rc=0;
  core integrity re-verified unchanged by the run.
- `freeze.py diff` (core vs edition): p4 +32/−32 (was +30/−30 in R4:
  +2 added / +2 removed = the two corrected date strings in the
  multiset); other pages identical to R4; total added CJK = 1 × U+3000
  (same P1 French masthead-strip furniture separator as R4).
- Print vs web `pdftotext`: byte-identical, plain and `-layout`
  (48,937 bytes each); both PDFs **8 pages**.
- PDF text: `Sáb 05.12` ×2 and `Qua 02.12` ×2 in each PDF (two strip
  rows share each corrected date: Braga/Porto + Benfica on 05.12,
  Flamengo–Chapecoense + Grêmio–Mirassol on 02.12); `Benfica 4 × 0 Nacional` ×2
  (strip + OS NÚMEROS box), `Grêmio 1 × 0 Mirassol` ×1 (strip);
  Q98 `98. internações — internações = l'hospitalisation` ×1 in each;
  Q150 `✓` intact. The only `Dom 06.12` left in either PDF is the
  Copa-final row.
- Answers cross-check (text.md Answers 1–150 vs print-PDF P8 answers):
  150 vs 150, numbers continuous 1–150; all match in substance. The
  149 raw diffs are the documented paren-vs-dash typography
  (text.md `key (note)` vs PDF `key — note`, handled by `p8.py`); Q150
  is byte-identical at both levels. Q98 matches at all three levels.
- Visual: P4 card viewed whole + strip crop at 200 dpi — the corrected
  strip reads Sáb 21.11 / Qua 02.12 / Qua 02.12 / Sáb 05.12 / Sáb 05.12
  / Dom 06.12 / Dom 24.01 with the two fixed rows in place; no overflow,
  clipping, or layout shift (row count still 7, note and exercises
  unmoved); footer `Page 4 sur 8` intact.

## SHA-256 (old → new)

| file | bytes old → new | sha256 old → new |
|---|---|---|
| `2026-w51-pt-fr.text.md` | 51,649 → 51,650 | `93c45df4c8fd54e332b6aa60f6025b03c6eff0bb608b4f8e937ac9b09c287261` → `7610a5a248598c621f474e3e8381a59d0e837ebaaeb1c985621fe296c43ae2d7` |
| `Lucerna-VOL8.pdf` (print) | 9,429,137 → 9,429,135 | `cf560a233f2eed5e91e44d7cc25f8ac662fc35618dda7a1cfe728dd42322db96` → `53c46df0c14319b41081846f1c0a45f4e95aac4befa1c4993ee2f25381ad0328` |
| `Lucerna-VOL8.web.pdf` | 936,687 → 936,688 | `be75888c4edcee03cb4b2ba6d450438604725dff4d0cd2375199f0c9ce94f89a` → `1dcfdc529d2ceb8738eee231ceef7ea32ad7d86b197e637bde07506a9ea83e6c` |
| `ABSTRACT.txt` | 488 → 488 (unchanged) | `26d03af1d97935e5d0dbeb64208c80ea5f2c93085d4957f521ea05b11266e5d4` (unchanged) |

## Note for the coordinator — same two dates are wrong in core-pt and siblings

The two misdates sit in **core-pt** `content34.py:156,158`, so every pt
fan-out inherits them (pt-en R2 found the same two independently; this
round's fix is the second independent confirmation for pt-fr). This
fix changed only this edition's in-map copy; core-pt still reads
`Dom 06.12` for both rows (verified after the render). Whether to fix
the core + re-export all pt editions, or fix each edition in-map as was
done here (and for Q98), is a parent/coordinator decision — pending.

## Scratch

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-pt-fr-r4-dec08/`
(export_text_fix4.py, export-fix4.log, text-old.md, text-fix4.md,
render_driver_fix4.sh, render-fix4.log, svg-pre-fix.sha256,
svg-post-fix.sha256, run_gates_fix4.sh, gates-fix4.log,
gates2-fix4.log, p8-extract-fix4.json/log, p8-compare-fix4.json/log,
occlusion-fix4.log, freeze-baseline-fix4/, freeze-baseline-fix4.log,
freeze-diff-fix4.json/log, print.txt, web.txt, print-layout.txt,
web-layout.txt, answers_compare_fix4.py, answers-compare-fix4.log,
p4-card.png, p4-strip-crop.png)

No git operations, no publish, nothing deleted.
