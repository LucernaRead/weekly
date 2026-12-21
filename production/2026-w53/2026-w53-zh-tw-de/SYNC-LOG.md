# SYNC-LOG — W53 zh-tw-de (VOL.10, 2026-12-28–2027-01-03)

Fan-out from core-zh-tw (independent round 4 FINAL). Core layer frozen;
explanation layer translated to German. Finishing builder audited the
previous builder's half-finished directory, fixed 2 findings and
re-rendered the whole issue (see proofread-round1.md).

## Core four SHA (verified against core KIT / round-4 report)

- `2026-w53-zh-tw-en.text.md` c9fc505a4c7303d3599d828a5f2ef2307297a435b465e65ce39e65f1a599fea8, 48,810 B
- `Lucerna-VOL10.pdf` ff50ce7906e163a23c01415dcf8ee6d4ae875179d2c8eba3bcc2e2ff564f680a, 1,193,368 B
- `Lucerna-VOL10-web.pdf` 778530007bce05ddeaee061ce3b11fdbb491359927cae93bbc1d1a3304fcb43e, 957,561 B
- `ABSTRACT.txt` c087605bec285e5a7542188d95471aba0b1f78a67ef43cc9d9c52422285f691b, 494 B

## Sync decisions

- Only explanation layer translated: glosses (Hinweise), band/section
  furniture, instruction labels (Lückentext/Zuordnen/Verstanden?/
  Rechnen/Grafik lesen), captions, footers (Seite N von 8), P7/P8
  heads, answer notes, ABSTRACT. Core articles, stems, options, keys,
  charts, images untouched (source diff audited line by line).
- Furniture keeps the target-script reader-language name 德語講解
  (core: 英文講解） in footer and P1 subline; this is the sole added
  CJK in the freeze diff (德/語 ×9 each), recorded as an exception in
  the KIT. No other CJK added; removed CJK is that furniture plus
  footer 第N版／共8版 → Seite N von 8.
- German conventions: dates "31. Dez." / "1.–3. Jan.", times "20.27
  Uhr", thousands "30.900 NT$", decimal comma "4,745 Prozent",
  "Neu-Taipeh" for 新北， "Taipeh" in gloss prose (Taipei 101 kept as
  proper name), pinyin kept in word notes.
- TO-FILL markers copied literally from core (24, same pages/dates);
  none pre-filled.
- PDF names follow the fan-out convention
  Lucerna-VOL10-zh-tw-de.pdf / Lucerna-VOL10-zh-tw-de-web.pdf
  (render.py adjusted accordingly, as inherited).

## Finishing-pass changes

1. content34.py P4 gloss case fix ("Das Ferienwochenende gehört dem
   Basketball"), count-checked literal replacement.
2. Re-rendered cards + print/web PDFs from current source under the
   render lock (inherited PDFs predated the last source edit);
   re-exported text.md with German H1; re-ran all gates.
