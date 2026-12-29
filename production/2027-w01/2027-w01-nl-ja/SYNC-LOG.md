# SYNC-LOG — 2027-w01-nl-ja
Built 2026-12-28 from core-nl fix round 2 (core text SHA
6de5e3af08aeb7beab07b16c9bf789f1cb7360fce7db798bd8f640a2ee41b7ee,
49,933 B). Explanation layer translated to Japanese via scratch
map.json (257 rules/535 replacements, count-verified) + furniture
specials; Dutch core byte-identical apart from translation keys
(137/138), reverse-translation stems (139/140) and masthead badge.
TO-FILL 9 retained verbatim. Self-proofread round 1 done; awaiting
independent proofread. Not published, no git operations.

Round2 fix 2026-12-28: independent proofread found cards-PNG
CJK<->Latin/digit junction glyph overlap (D2, P8 answers).
Root cause: Cairo card raster rounds CJK pitch to whole px
(13.5->14/glyph), accumulating past the measured advance.
Fix in svglib.py (_measure pitch scaling round(size)/size +
_junction_extras both directions, en-ja/it-ru/en-ru seam-widening
precedent) + P4 gloss 冬の中断->冬休み (rewrap overflow).
Rebuilt in scratch-fix-nl-ja-r2, gates re-run (occlusion 0,
boxtitle 0, spill 0, p8 CLEAN, freeze added CJK 2978), 8 cards
re-viewed, flagged junctions clear. Dutch core untouched.
Awaiting independent re-proofread; not FINAL, not published.
