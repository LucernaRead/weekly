# SYNC-LOG — 2027-w01 pt-ja fan-out (VOL.11)
- Core: production/2027-w01/core-pt, FINAL proofread-round3-independent.
  Four SHA-256 verified before copying (see WEEKLY-KIT); core untouched.
- Method: copied core to this dir; explanation layer only rewritten in
  Japanese via scratch map.json (193 entries/430 replacements,
  whole-quoted-string scoped) + apply_map.py two-phase count check.
  Changed-line set vs core identical to pt-en (280 lines, no ja-only or
  en-only lines). Two fact-box strings reverted to PT (note-string
  collisions, same as pt-en fix3).
- Japanese furniture from W53 pt-ja (VOL.10 -> VOL.11): badge
  「ポルトガル語の本文、日本語の解説 — 日本語話者の読者のためのエディション」,
  footer 「ポルトガル語本文　日本語解説」, gloss prefix 「解説 — 」,
  type labels 文の完成/選択/語彙の組み合わせ/文を作る/書きかえ/正誤/作文,
  instr 穴埋め/文を作りなさい/書きかえなさい/作文/答えなさい/
  単語と意味を合わせなさい, writing bridge
  「作文問題です。正解は一つではありません。モデル文は下記（80語）。」
- svglib.py from W53 pt-ja: Noto Serif/Sans CJK JP face only (TTC index 0),
  kern-off measure, kinsoku wrap, Latin->CJK junction pad, D2 trailing-space
  advance. Portuguese core layer byte-identical except Q150 key/note
  (モデル文は上記) and furniture/badge.
- Build in scratch copy (hidden_files/w01/scratch-fanout-pt-ja/build),
  products copied back; run.py not run in the edition dir.
- TO-FILL: 14 slots carried over verbatim, nothing pre-written.
- No insert, no commit, no push, index.json and weekly-direct untouched.
  Builder self-check only; NOT FINAL.
- Round-2 fix 2026-12-28 (proofread-round2.md, JA layer only, core PT
  untouched): weekday-first dates -> date+weekday 12 places (+の before
  20時15分 in ans.47/51); ans.127 有効票です -> 有効票の割合です;
  estreia gloss 初めての上映 -> 初めての公開・放送 (P5 gloss + ans.73);
  minor ans.31 janeiras night phrasing. Same-class sweep clean (weekday-
  first 0, 上映 0, 有効票です 0). Rebuilt in scratch-fix-pt-ja-r2, lock
  avail 2,469 MB; occlusion 0, p8 CLEAN 150/150, boxtitle 0 DEFECT,
  spill 0, freeze added CJK 3,971 / Latin 438, pdftotext print=web
  53,694 B, TO-FILL 14. See FIX-LOG.md. NOT FINAL, not published.
