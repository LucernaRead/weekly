# FIX2-LOG — 2026-w53-nl-ru (proofread round 3, 1 finding, fixed 2026-12-21)

Source of finding: `proofread-round3-independent.md` (NOT FINAL).
Only issue: `.text.md` leaked 17 standalone font-role lines
`serif`/`sans` (old lines 99, 101, 153, 155, 157, 191, 297, 299,
301, 775, 777, 779, 935, 937, 1009, 1011, 1143); print PDF clean.
No other wording changed; no re-render; no git/insert/publish.

## Root cause
The AST exporter (scratch-fix-nl-ru/export_text.py, copied to
scratch-fix2-nl-ru/export_text.py) walks content12/34/56/7/8.py.
Its `text`/`para` handler emits the first literal argument of the
call, assuming it is the visible string. When the visible string
is a variable (e.g. `p.text(gx + 22, byy + 22, lab, 20, "serif",
True, OLIVE)`), the first literal is the font-role argument, so
`serif`/`sans` was exported as body text. Only the `box` handler
filtered font roles. Instrumented trace: all 17 leaks came from
that one emit site. Published siblings nl-de/nl-en/nl-it have zero
such lines; sibling exporters (e.g. scratch-fanout-en-nl/
export_text_fanout.py) skip `^(serif|sans|...)` globally.

## Fix
- Pre-fix exporter first re-run to scratch: reproduced the shipped
  .text.md byte-identical (64,010 B, 700d8bb6...), proving the
  exporter + reg-edition.tsv (copied, SHA-verified identical) is
  the exact production path.
- Count-asserted Python replace on the exporter copy: `emit()`
  now returns early on standalone `serif`/`sans` (guard at emit
  level, not in the text/para loop, so the handler still returns
  and cannot fall through to a later literal such as a colour
  hex). This fixed copy in scratch-fix2-nl-ru/export_text.py is
  the exporter of record for this edition now; the round-2 copy
  in scratch-fix-nl-ru is left untouched as evidence.
- Re-exported `2026-w53-nl-ru.text.md` (150 exercises asserted).

## Verification
- Diff old vs new .text.md (scratch-fix2-nl-ru/text.diff):
  exactly the 17 font-role lines removed, each with its blank
  separator line (34 lines, 112 B = 10x"serif\n\n" + 7x"sans\n\n");
  zero other changes.
- `grep -E '^(serif|sans)$'` on new .text.md: 0 matches.
- Four SHA recomputed after re-export:
  - text 63,898 B
    65475c601cb536a8e0f064331a32a5e29b95b91bd8a6e96f07b93a454d000fde
    (changed, as intended)
  - print 1,166,063 B
    e63011a9fb47b21607ad102656fa37ed01c39049c54ca4d70b30b7a610167111
    (unchanged)
  - web 751,595 B
    a3d402a013439c6ccaba879f273d5f1e2dc76ba4f0aa1bfeb32a1ec72b5c08e3
    (unchanged)
  - ABSTRACT 1,023 B
    7dc229a5e8a830a11b6965873d961acabc3a38b0065b35eff24f785938fe602e
    (unchanged)
- WEEKLY-KIT.md text bytes/SHA updated, round-3 fix section added.
- No render lock taken (no rendering); no other edition touched.

Not FINAL: a fresh full independent proofread round is required.
No git/insert/publish performed.
