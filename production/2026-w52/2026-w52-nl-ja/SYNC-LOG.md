# SYNC-LOG — W52 nl-ja fan-out build, 2026-12-14

- Core core-nl FINAL verified; four SHA matched dispatch exactly.
  Core not modified. Dutch core layer frozen; Japanese explanation
  layer only, via map.json (254 literal entries, two-phase
  count-verified apply; coverage matched the nl-en fan-out map).
- svglib: JP face (_jp_index, Noto Serif/Sans CJK JP), _D5_READER=cjk,
  kern-off CJK measurement, kinsoku NO_START/NO_END wrap, D2
  trailing-space fix ported from nl-en.
- Build 1 gates: p8 SHORT missing=[137] (key ending 。 put the note
  dash at a line start, parser missed it), occlusion 5 flags
  (P1 box-title overlap, P7 reader box crossing the golden-sentence
  rule, P8 match instruction overlap), boxtitle 1 DEFECT.
  Fixes (qualifiers kept): box title 今週の数字; match instruction
  言葉と意味の組み合わせ; clinic notes shortened to one line each;
  reader-box disclosure/example shortened; key 137 shortened so the
  note dash stays on the key line (note 1ページ目参照).
  Rebuilt: p8 CLEAN keydiff=[137,138], occlusion 0, boxtitle 0,
  spill 0 SPILL.
- Japanese polish: 電光クイズ -> 早押しクイズ, sprong gloss
  跳躍、急上昇 -> 急上昇, ontheffing 免除許可 -> 免除の許可.
- tot en met rendered inclusive: クリスマス休暇は1月3日まで
  （3日を含む）, darts worlds likewise. Shortened glosses keep
  qualifiers (only F1/lightest, from age 12, entry from 16:00).
- Render under render.lock.d (atomic mkdir + owner.txt marker,
  0.05 s tight poll, MemAvailable 1,141 MB at claim, own lock only
  released). Print q80 + font_dedup; web q85 (recorded in KIT).
  pdftotext print == web byte-identical (54,054 B); render diffs
  print worst 0.000125, web q85 worst 0.000106 (<=0.0005).
- 8 cards viewed clean. Not FINAL; independent proofread required.
  No insert/commit/push; weekly-direct untouched.
