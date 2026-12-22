# SYNC-LOG — 2026-w53-ja-zh-tw (VOL.10)

Fan-out of `core-ja`. Core four SHA recomputed at start and after
build, matched core KIT exactly and unchanged: text 37,106 B
`17b32f17aab3fdff7792466963a08eab3c0025c7eef63e0936b54eb2a3140701`;
print 916,662 B
`bbc51212cd92290ca406e315e809fdd52aea350394525c78904099c343df4ef8`;
web 1,764,869 B
`9ca82918d7c2fa790ce0a1f1c3e5dce612ab1307377d2cac7413dd8410ab4719`;
ABSTRACT 302 B
`64f5c5a1a2726015afcf57cacb1c1bc36a182a7e37857ea254573dab33051295`.

Method: copied core sources/assets to this edition dir (no
residual dir existed). Explanation layer rewritten natively in
Traditional Chinese (Taiwan usage), never converted from the
Simplified edition: literal map in scratch (`build_map.py` +
`map.json` + `apply_map.py`, two-phase count-verified, 260
entries / 392 replacements). Japanese core frozen: kana multiset
per page identical to core P1–P8; freeze diff added Latin 0,
added CJK 841 = TC explanation layer. TO-FILL 6 bridges carried
verbatim with their dates.

Code changes beyond the map (all count-asserted via exec Python):
- `svglib.py`: reader-layer Han routed to Noto Serif/Sans CJK TC
  (TTC index 3) instead of SC; core Japanese stays JP (index 0).
  D2 trailing-space fix kept.
- `bslib4.py`: footer pairing `日語週報 VOL.10　正文日語　講解繁體中文`
  (reader-marked), gloss prefix `譯註｜`, quote-span layer rule
  (kana → core, else base), mixed-proper-noun guard in
  `_is_jp_word`, `翻譯` type recognised by `seg_key` (via map).
- `content12.py`: masthead subtitle carries the pairing badge
  `正文日語　講解繁體中文` as an explicitly reader-marked segment
  (+ `_join_marked` import).
- `textmd.py`: `strings_from` unwraps `seg_title`/`mark_reader`/
  `_join_marked` call args so box titles and reader lines are not
  lost from `.text.md` (542 items); TC header lines.
- `render.py`: BASE repointed to this edition; print PDF name
  `Lucerna-VOL10-ja-zh-tw.pdf`, web `Lucerna-VOL10-ja-zh-tw-web.pdf`.
- Three reader notes keep the Japanese term (年越しそば ×2, 延べ)
  so the kana census stays identical to core.

No insert, no commit, no push, `weekly-direct` untouched.
