# FIX — proofread-round2-independent 1 issue — 2026-w52-ja-zh-tw (VOL.9)

Date: 2026-12-15. Issue: text.md line-3 header export stub was English
(textmd.py:306), not reader language (Traditional Chinese).

Fix: stub in textmd.py rewritten in Traditional Chinese, mirroring the
sibling en-zh-tw form: 版別 slug——日語正文，繁體中文講解。目標語：日語。
讀者語言：繁體中文（zh-tw）。級別 A2–B2。共150題。來源稿匯出：標題、
段落與練習按原順序，匯出自建構來源檔（content12/34/56/7/8.py）；
非擷取自 PDF。 Regenerated text.md with tools/venv python textmd.py
(pages 1–8, 527 items). Diff vs old text.md: header stub lines only.

Same-class scan: full text.md Latin-word scan — remaining hits are
structural `## Page`, masthead/badge proper names (Lucerna/VOL./M-1/
ABC/NHK/SNS), TO-FILL markers, photo credits/CC0, and Japanese-core
proper names (CUTIE STREET etc.); no English prose residual. Exercise
labels already Traditional Chinese （即學即練/第N版練習/練習與答案/
參考答案/繁體中文簡析）. First line 刊名/VOL.9/主題 intact; box titles
unchanged (diff proves body byte-identical below header).

SHA (measured after fix):
- text 39,944 B `95627997b1333da6aa1056a39943ee3d14ca1a7c51c354fe1e186168bb1bd0fe`
  (old 39,713 B `560744791fba61b3ea7511a11df0b6d7ab858203b1d1452a9251d1cc5b33ee6f`)
- print 1,003,434 B `b318972ba2c3ddb547d6b4f4ba92c14b02dd7e2816452c05a13129a7638ffd3e` unchanged
- web q80 1,895,778 B `78887dc146fa3ec81a1c26a26460fb1e6cf1bc85de0e3155ff653aad61f4881b` unchanged
- ABSTRACT 354 B `1b1c0b77367ce4a95583b0302ee465412cba64e2d0d4706e47c64c87cc3cd084` unchanged

Stub is not in SVG/PDF/cards: no re-render. TO-FILL=5, keydiff=
[137,138,139,140] unchanged (body/P8 untouched). WEEKLY-KIT.md text
SHA/bytes updated. No insert/commit/push. Awaiting independent re-proof.
