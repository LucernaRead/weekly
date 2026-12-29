# SYNC-LOG — 2027-w01-en-ja

- Core: `core-en` FINAL (proofread round 3, zero findings), text
  sha256 d0be91a1877c145b50a1af28c7b248ebcaee46c74a5a05c2741fe4ed0318b2d5.
  English core layer byte-untouched; only the explanation layer was
  translated to Japanese.
- Reference editions: en-de (same core; its 172-entry map defined the
  explanation-string set, re-translated natively into Japanese, plus
  "Paraphrase" → 「言い換え」 which en-de left in English) and W53
  en-ja (Japanese furniture: 英語週刊 / 英語テキスト　日本語解説 /
  `{n} / {total} ページ` / 注 — prefix; svglib JP port verbatim).
- Layout-only change: content8.py printed-note condition replaced by
  the explicit core printed set (76 numbers). The core rule
  `len(note) <= 12` counts English characters; Japanese notes are
  shorter in characters and over-printed, pushing P8 keys to y=2709
  (bottom 2560). Explicit set restores y=2434 and p8 CLEAN 76=76.
- Print PDF: flate_to_jpeg q80 then font_dedup (per-page CJK subsets
  merged) 7,250,961 → 861,961 B; pdftotext byte-identical, render
  diff worst 0.000057.
- TO-FILL T1×2/T2/T3/T4/T5 (6 markers) retained exactly as core.
- No git, no insert, no publish, index.json untouched.
