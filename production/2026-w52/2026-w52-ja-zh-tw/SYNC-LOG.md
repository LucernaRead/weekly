# SYNC-LOG — 2026-w52-ja-zh-tw (VOL.9)

Fan-out of `core-ja` (independent proofread round 4 FINAL, zero issues).
Core four SHA recomputed at start and matched the core KIT exactly:
text 38,325 B `2350bdcd0d3aa54d62913e34a9150b75a0d6d4b07fa8a289d05dedca8e7aa81c`;
print 916,947 B `26867896ba1cbe5fbf8a0ebc583ac11838c712b0cf0c7c6c3916e5dca46b8bf2`;
web 1,732,763 B `74f12d2b6470b1806214cad2eec2482df1b70fbe3bceaa2da9f18bb1a4c8736d`;
ABSTRACT 357 B `6552c7689405203926f2ff3e0e9648a0593b07e67f5855da3c39225191a63b87`.

Method: copied core sources/assets to this edition dir (no residual dir
existed). Explanation layer rewritten natively in Traditional Chinese
(Taiwan usage), never converted from the Simplified edition: literal map
in scratch (`build_map.py` + `map.json` + `apply_map.py`, two-phase
count-verified, 211 entries / 404 replacements incl. one leak fix
賀年卡1枚85日圓 found by the simplified-leak scan). Japanese core text
frozen: kana multiset per page identical to core on P1–P7; P8 +20 kana
are 「りくりゅう」 quoted in four Traditional-Chinese answer notes
(reader layer). TO-FILL 5 bridges carried verbatim with their dates.

Code changes beyond the map (all count-verified in `apply_map.py`):
- `svglib.py`: reader-layer Han routed to Noto Serif/Sans CJK TC
  (TTC index 3) instead of SC; core Japanese stays JP (index 0).
  D2 trailing-space fix kept.
- `bslib4.py`: footer pairing `日語週報 VOL.9　正文日語　講解繁體中文`
  (reader-marked), gloss prefix `譯註｜`, quote-span layer rule
  (kana → core, else base), mixed-proper-noun guard in `_is_jp_word`,
  `翻譯` type recognised by `seg_key` (via map).
- `content12.py`: masthead subtitle carries the pairing badge
  `正文日語　講解繁體中文` as an explicitly reader-marked segment.
- `textmd.py`: `strings_from` unwraps `seg_title`/`mark_reader`/
  `_join_marked` call args so box titles and reader lines are not lost
  from `.text.md` (527 items; core export drops them).
- `render.py`: BASE repointed to this edition; print PDF name
  `Lucerna-VOL9-ja-zh-tw.pdf` (W51 same-slug naming).

No insert, no commit, no push, `weekly-direct` untouched.
