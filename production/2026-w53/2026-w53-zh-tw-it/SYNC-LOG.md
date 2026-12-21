# SYNC-LOG — W53 zh-tw-it (VOL.10, 2026-12-28–2027-01-03)

Fan-out from core-zh-tw. Core layer frozen verbatim; explanation
layer rewritten natively in Italian via scratch map (261 pairs,
348 replacements, two-phase count-verified; map.json in
`hidden_files/w53/scratch-fanout-zh-tw-it/`). Precedents: shipped
2026-w53-zh-tw-de (family structure), 2026-w53-ja-it / ko-it
(Italian furniture and labels).

## Core four SHA (verified at start and end, match core KIT)

- `2026-w53-zh-tw-en.text.md` c9fc505a4c7303d3599d828a5f2ef2307297a435b465e65ce39e65f1a599fea8, 48,810 B
- `Lucerna-VOL10.pdf` ff50ce7906e163a23c01415dcf8ee6d4ae875179d2c8eba3bcc2e2ff564f680a, 1,193,368 B
- `Lucerna-VOL10-web.pdf` 778530007bce05ddeaee061ce3b11fdbb491359927cae93bbc1d1a3304fcb43e, 957,561 B
- `ABSTRACT.txt` c087605bec285e5a7542188d95471aba0b1f78a67ef43cc9d9c52422285f691b, 494 B

## Sync decisions

- Only explanation layer translated: glosses (Nota —), band/section
  furniture, instruction labels (Completa/Abbina/Scrittura),
  captions, footers (Pagina N di 8), P7/P8 heads, answer notes,
  ABSTRACT. Core articles, stems, options, keys, charts, images
  untouched (freeze diff audited; added CJK = 義大利語 furniture
  only, see KIT Exceptions).
- Furniture keeps the target-script reader-language name 義大利語講解
  (core: 英文講解； Taiwan usage 義大利） in footer and P1 subline.
- Italian conventions: dates "31 dic." / "1° gen.", times "20.27",
  thousands "30.900 NT$", decimal comma "4,745 per cento",
  "Nuova Taipei" for 新北， pinyin kept in word notes. 本薪 =
  "base" (payslip gloss), 基本工資 = "salario base", 最低工資 =
  "salario minimo".
- TO-FILL markers copied literally from core (24, same pages/dates);
  none pre-filled.
- PDF names follow the fan-out convention
  Lucerna-VOL10-zh-tw-it.pdf / Lucerna-VOL10-zh-tw-it-web.pdf.

## Fix log

1. P7 A2 head "Parole di Capodanno" HEAD TOO WIDE → "Capodanno";
   whole issue rebuilt.
2. P8 answer note 116 English residue ("Causeway Bay closes
   Jan 3.", missed by the map — core uses closes there, ends
   elsewhere) → "Causeway Bay chiude il 3 gen."; whole issue
   re-rendered, all gates re-run.
