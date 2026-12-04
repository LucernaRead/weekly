# FIX1-LOG — 2026-W50 · Deutsch × Portuguese (2026-w50-de-pt)

- **Fix1 scope (proofread-round2.md G-1/G-2/G-3 + P4)**: 4 items, source edits applied before attempt #1 (2026-12-02 07:18, working tree only).
  - **G-1** — `content7.py`: 8 gloss 2nd elements DE → PT: "O domingo em que arde a terceira vela.", "O Advento, Chanukka e Santa Luzia celebram a luz.", "Advento significa: alguém vem.", "O bilhete fica mais caro: 66,80 euros em vez de 63 euros.", "O Wrapped é pessoal — e mesmo assim toda a gente o partilha.", "Só as duas melhores equipas passam.", "560,92 não é a decisão.", "A política e os mercados — dezembro pode com as duas coisas."
  - **G-2** — `content7.py`: 4 clinic notes DE → PT: "O verbo fica em segundo lugar — mesmo quando o sujeito não está no início da frase.", "sinken (intransitivo) — senken (transitivo): o preço desce. O Estado baixa o preço.", "Der Advent é masculino, não neutro. Mas: das Adventswochenende.", "die Steuer (singular) — die Steuern (plural): não misturar singular e plural."
  - **G-3** — `content7.py:73`: "die Kerze = uma vela (de cera)" (was "uma luz de cera").
  - **P4** — `content34.py:150`: handball sentence "die Ergebnisse stehen noch aus." → "die Ergebnisse erscheinen in VOL.8." — line now byte-identical to core-de `content34.py:150` (verified by diff). This also closes the known pre-existing divergence noted in KIT §7 (fan-out-wide since round 8).
- **Source re-verification (attempt #3, before waiting)**: G-1 new PT 8/8 + old DE 0/8; G-2 new PT 4/4 + old DE 0/4; G-3 present at line 73, old "uma luz de cera" count 0; P4 line byte-identical to core-de, old string count 0. All 13 old strings count 0 in source.
- **F-2 / ABSTRACT / T-1/T-2 / M1/M2 untouched**, as tasked.

## Render-lock record (attempt #3, 45-min cap)

- Attempts #1 (07:22–07:52 UTC) and #2 (10:02–10:22 UTC) both BLOCKED on the 20-min cap — see `hidden_files/w50/scratch-de-pt-fix1/BLOCKED.md`. No render, no foreign lock touched, in either attempt.
- Attempt #3: driver `fix1-render.sh` (token `de-pt-fix1-render-2026-12-02T1023Z`, 45-min cap, 5 s poll) started 10:24:35 UTC.
  - Holders in turn: `core-ko-fix4-20261202T101817Z-20611` (10:24:36–10:26:33) → `fr-nl-sync-q117` (10:26:38–10:30:11).
  - **Lock taken 10:30:16** (noclobber atomic create, read-back verified). Available memory 1063 MB (≥500 MB gate passed before every render step).
  - `run.py` rc=0, **zero FLOW OVERFLOW / TOO WIDE**, TOTAL exercises 150. Serial render p1–p8 rc=0 each; pdf merge rc=0; `webpdf.py` rc=0 (8 pages, 115 distinct chars, 46,807 text bytes).
  - **Lock released 10:31:43** after owner.txt read-back verified equal to my token. No foreign lock deleted or overwritten; no stale removal needed.
- Disk at start: 105G/150G used (70%); memory available ~1.1 GB. No scratch cleanup needed (no big intermediates created).

## New deliverables (2026-12-02 10:31 UTC)

- Print PDF `Die-Lucerna-VOL7-de-pt.pdf` — **14,194,551 bytes**, SHA-256 `30fefda0ea6169eb646825573a371b547448d3bb117fa8acdb5eaa86c70bb6a6`, 8 pages, 1462.5 × 2025 pts. (Pre-fix: 14,194,207 bytes, `185a0489723d890593d3da259f6cf919e19f395d1233f25480156ae325ca2184`.)
- Web PDF `Die-Lucerna-VOL7-de-pt-web.pdf` — **1,680,376 bytes** (< 7 MB), SHA-256 `47637c982e8cc31b665c6b02326f2c927cfe4e8372e802b6cdd803ac3fd5f1af`, 8 pages, 46,807 text bytes (pdftotext, byte-identical to print). (Pre-fix: 1,680,024 bytes, `9eff7ca106dbcda705d96942a8285b993aadf5c48b4015927a7d5843ea57f50b`.)
- Cards `cards/p1-front.png` … `cards/p8-uebungen.png` (1950 px wide), 8,572,610 bytes total.
- Text export `2026-w50-de-pt.text.md` — **45,801 bytes**, 1185 lines, SHA-256 `ae5f36906bf5d6fc157febef13bc1e1d4e13fc343909f8f294145332a8f8e7c2`, 591 entries, 150 exercises, Answers appendix 1–150. Re-exported from source via `scratch-de-fanout-B/export_de.py pt` (never extracted from PDF). (Pre-fix: 45,772 bytes, `9fc2e1d6b2d007b7e7f03de674d0622b83c453f7e2fa871a3d77039938fd0859`.)
- SVG hashes (sha256, 16-char prefix) — changed vs pre-fix only on the two touched pages: p4-sport `7d9c6712f43ed52d…` (was `c11ae98f81ad267e…`), p7-sprache `1aa9e4ff86e3a2c9…` (was `e9b2c8c85b2ec844…`); p1 `db147252a45f08bb…`, p2 `d13ce094cd997698…`, p3 `8006b4f3de3cb6a9…`, p5 `1aae488436ec196a…`, p6 `3b4ab6ff96826cc8…`, p8 `7a00014163b5c46b…` unchanged.
- New strings confirmed in the rendered print PDF text layer: all 14 new PT strings present; all old strings absent ("uma luz de cera", "die Ergebnisse stehen noch aus" = 0).

## Mechanical gates (all green, 2026-12-02 10:32 UTC; logs in `hidden_files/w50/scratch-de-pt-fix1/`)

- `run.py` (`fix1-render.log`): zero FLOW OVERFLOW / TOO WIDE, TOTAL 150.
- `tools/freeze.py baseline` (`svg-gates-pt-fix1.log` / `freeze-baseline-pt-fix1/`): **8/8 SVGs byte-identical** to a fresh rebuild from source.
- `tools/freeze.py diff` (`freeze-diff-pt-fix1.json`, core-de SVG vs edition SVG): rc=0. Added CJK characters: 4 (all U+3000 ideographic spaces, P1 ×1 + P8 ×3 — same as the pre-fix round); added Latin strings: 306 (explanation-layer translation; pre-fix round: 288 — the +18 is the fix1 PT rewording; see §6a freeze ruling in the KIT).
- `tools/p8.py extract` (`p8-extract-pt-fix1.json`): 150/150. `tools/p8.py compare` (`p8-compare-pt-fix1.json`): **CLEAN**, core 150 noted / edition 150 noted, missing=[] extra_count=0 uncertain=[] keydiff=[].
- `tools/occlusion_audit.py` (`occlusion-pt-fix1.json`): selftest OK (all 6 planted classes fired, clean controls silent); **0 flags**.
- `tools/boxtitle_check.py` (`svg-gates-pt-fix1.log`): 26 titles, 238 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal**.
- `tools/spill_sweep.py` (`svg-gates-pt-fix1.log`): 32 boxes, 80 candidates, **0 SPILL, 80 OBSERVE** (same observe-level count as the pre-fix round; no SPILL).
- `sweep_text_overflow_de.py` (`svg-gates-pt-fix1.log`): **0 flags** (right>1890 or y>2690).
- `pdf_gates_fix1.py` (`gates-pt-fix1.json`): print/web text layers **identical** (PyMuPDF per-page + pdftotext 46,807 bytes each, equal=True); P8 min font **9.75pt** (keys zone and page min — exactly at the §1.1 floor); fix1 residual scan **remaining=0** (all 14 old strings absent from the exported text); new PT strings **missing=0** (all 14 present in the exported text).

## Status

- **修完 ≠ 定稿.** All mechanical gates green on the fix1 rebuild, but a fresh independent full proofread round (round 3) with zero findings is still required before sign-off (SOP §8.4). No commit, no push, no `lint --write`, no index.json touch — working tree only.
