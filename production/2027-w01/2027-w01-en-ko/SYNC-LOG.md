# SYNC-LOG — 2027-w01-en-ko

- Core: `core-en` post-Q115-fix, text sha256
  22b450cb2ebce7147e8920351ee3bb312ab2d621d8f2c7a4c528c4a9b882ff6e
  (matches dispatch). English core layer byte-untouched; only the
  explanation layer was translated to Korean. Q115 key `wears`,
  note "wears = 3인칭".
- Reference editions: en-de (same core; its 172-entry map defined the
  explanation-string set, re-translated natively into Korean, plus
  "Paraphrase" → "바꿔 말하기" as en-ja did; Q115 old string updated
  from "wear = plural" to the fixed "wears = third person") and W53
  en-ko (Korean furniture: 영어 주간지 / 본문은 영어　해설은 한국어
  badge / 제 {n} 면 / 총 {total} 면 / 해설 — prefix; svglib KR port
  verbatim, TTC index 1, no SC face).
- Layout-only change: content8.py printed-note condition replaced by
  the explicit core printed set (76 numbers), same patch as en-ja.
  The core rule `len(note) <= 12` counts English characters; Korean
  notes would flip print status. Explicit set gives p8 CLEAN 76=76.
- Print PDF: flate_to_jpeg q80 then font_dedup (per-page CJK subsets
  merged) 3,967,895 → 734,743 B; pdftotext byte-identical to web,
  render diff worst 0.000105.
- Render attempts 1–2 died on global disk quota (EDQUOT) mid-write
  (cards/print truncated); attempt 3 under own lock completed clean.
  Truncated intermediates overwritten; raw PDFs deleted after
  measurement.
- TO-FILL T1×2/T2/T3/T4/T5 (6 markers) retained exactly as core.
- No git, no insert, no publish, index.json untouched.
