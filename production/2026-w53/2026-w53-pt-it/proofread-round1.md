# Proofread round 1 (builder self-check) — 2026-w53-pt-it — NOT FINAL

Date: 2026-12-21. Builder self-review; does not certify FINAL.
Method: full read of the exported text and all 8 cards one by one,
150 answer notes checked against stems/core, gates re-run on the final
build, weekdays with `date -d` America/Sao_Paulo, arithmetic redone.

## Problems found and fixed (each followed by full re-render + gates)

1. P2/P4 gloss boxes: Italian definitions overflowed the flow
   (FLOW OVERFLOW P2-feature, P4-main). Shortened both gloss lines;
   run.py back to zero warnings.
2. P8 match instruction `Abbina la parola alla definizione` overlapped
   the model-text column (occlusion TEXTX ×2, NEW vs core). Shortened
   to `Abbina alla definizione` (×3 pages); occlusion back to 0 flags.
3. Q120 answer note was still English (`The Mega draw is at 11h on
   Friday, 1 January.`) — the P1 twin carries the year, so the map
   missed this variant. Rewritten in Italian; English-residue grep on
   the final text.md = 0.

## Checks with no problem

- Portuguese layer frozen: freeze baseline 8/8; freeze diff removed
  strings are explanation originals only; p8 compare CLEAN,
  keydiff=[] (keys 150/150, no translation-key exception); stems,
  options, matching rights, model text, P7 quotes verbatim.
- TO-FILL 14 markers / 13 items verbatim, core order, nothing
  pre-written; no exercise depends on them.
- Italian layer: furniture verbatim from tables.py (badge, footer,
  page line, Nota prefix, PAGINA separator); gloss headwords occur in
  the body; captions match pictures and credits (CC0/PD as core).
- Dates/weekdays and arithmetic verified (see WEEKLY-KIT.md).
- pdftotext print/web byte-identical; pdffonts embedded/subset;
  style_check rc=0; edge scan clean; 8 cards viewed, no overflow,
  overlap or footer intrusion.

Awaiting independent proofreading round.
