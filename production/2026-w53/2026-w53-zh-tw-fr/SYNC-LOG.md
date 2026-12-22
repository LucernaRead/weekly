# SYNC-LOG — W53 zh-tw-fr (VOL.10, 2026-12-28–2027-01-03)

Fan-out from core-zh-tw (independent FINAL round 4). Core layer
frozen verbatim; explanation layer rewritten natively in French via
scratch map (250 effective pairs, 337 replacements, two-phase
count-verified; pairs.py + apply_map.py + map.json in
`hidden_files/w53/scratch-fanout-zh-tw-fr/`). Precedents: shipped
2026-w53-zh-tw-it (family structure), W52 zh-tw-fr (French furniture
and conventions).

## Core four SHA (verified at start and end, match core KIT)

- `2026-w53-zh-tw-en.text.md` c9fc505a4c7303d3599d828a5f2ef2307297a435b465e65ce39e65f1a599fea8, 48,810 B
- `Lucerna-VOL10.pdf` ff50ce7906e163a23c01415dcf8ee6d4ae875179d2c8eba3bcc2e2ff564f680a, 1,193,368 B
- `Lucerna-VOL10-web.pdf` 778530007bce05ddeaee061ce3b11fdbb491359927cae93bbc1d1a3304fcb43e, 957,561 B
- `ABSTRACT.txt` c087605bec285e5a7542188d95471aba0b1f78a67ef43cc9d9c52422285f691b, 494 B

## Sync decisions

- Only explanation layer translated: glosses (Notes｜), band/section
  furniture, instruction labels (Compléter/Associer/Écriture),
  captions, footers (Page N sur 8), P7/P8 heads, answer notes,
  ABSTRACT. Core articles, matching/cloze stems, options, keys,
  charts, images untouched (freeze diff audited; added CJK = 法語
  furniture only, see KIT Exceptions).
- Furniture keeps the target-script reader-language name 法語講解
  (core: 英文講解） in footer and P1 subline (W52 zh-tw-fr structure).
- French conventions: tu address, dates "31 déc." / "1er janv.",
  times "20 h 27", thousands with space "30 900 NT$", decimal comma
  "4,745 %", "Nouveau Taipei" for 新北， pinyin kept in word notes.
  本薪 = "base" (payslip gloss), 基本工資 = "salaire de base",
  最低工資 = "salaire minimum". Photo-credit source qualifiers kept.
- Excerpt seed copied verbatim from donor zh-tw-de frontmatter;
  exercises=150.
- TO-FILL markers copied literally from core (24, same pages/dates);
  none pre-filled.
- PDF names follow the fan-out convention
  Lucerna-VOL10-zh-tw-fr.pdf / Lucerna-VOL10-zh-tw-fr-web.pdf.

## Fix log

1. P7 B1 head "Foule et examen" HEAD TOO WIDE → "Foule-examen";
   whole issue rebuilt and re-rendered, all gates re-run.
