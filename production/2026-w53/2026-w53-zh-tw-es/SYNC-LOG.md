# SYNC-LOG — W53 zh-tw-es (VOL.10, 2026-12-28–2027-01-03)

Fan-out from core-zh-tw. Core layer frozen verbatim; explanation
layer rewritten natively in Spanish via scratch map (257 pairs,
344 replacements, two-phase count-verified; map.json + pairs.py +
apply_map.py in `hidden_files/w53/scratch-fanout-zh-tw-es/`).
Precedents: shipped 2026-w53-zh-tw-it / zh-tw-de (family structure),
2026-w52-zh-tw-es (Spanish furniture).

## Core four SHA (verified at start and end, match core KIT)

- `2026-w53-zh-tw-en.text.md` c9fc505a4c7303d3599d828a5f2ef2307297a435b465e65ce39e65f1a599fea8, 48,810 B
- `Lucerna-VOL10.pdf` ff50ce7906e163a23c01415dcf8ee6d4ae875179d2c8eba3bcc2e2ff564f680a, 1,193,368 B
- `Lucerna-VOL10-web.pdf` 778530007bce05ddeaee061ce3b11fdbb491359927cae93bbc1d1a3304fcb43e, 957,561 B
- `ABSTRACT.txt` c087605bec285e5a7542188d95471aba0b1f78a67ef43cc9d9c52422285f691b, 494 B

## Sync decisions

- Only explanation layer translated: glosses (Notas｜), band/section
  furniture, instruction labels (Completar / Relacionar / Escritura),
  captions, footers (Página N de 8), P7/P8 heads, answer notes,
  ABSTRACT. Core articles, matching/cloze stems, options, keys,
  charts, images and byline source lines untouched (freeze diff
  audited; added CJK = 西班牙語 furniture only, see KIT Exceptions).
- Furniture keeps the target-script reader-language name 西班牙語講解
  (core: 英文講解) in footer and P1 subline, as W52 zh-tw-es:
  badge 繁體中文正文　西班牙語講解　Texto en chino tradicional,
  notas en español; top strip 台灣　香港　TAIWÁN Y HONG KONG;
  gloss prefix Notas｜; P8 separators — Página N —.
- Spanish conventions: dates "31 dic." / "1 ene.", times "20:27",
  thousands dot "30.900 NT$", decimal comma "4,745 por ciento",
  "Nuevo Taipéi" for 新北, "Taipéi" for the city, pinyin kept in
  word notes; 本薪 = "sueldo base" in the payslip gloss,
  基本工資 = "salario básico", 最低工資 = "salario mínimo";
  writing key label "(tarea abierta, modelo abajo)" — p8 compare
  still keydiff=[].
- zh-tw excerpt seed (family-fixed, publisher use, exercises=150),
  copied verbatim from donor zh-tw-de frontmatter:
  「12月31日星期四午夜，台北101放360秒煙火，香港維港放15分鐘。一個午夜，兩座城市用兩種煙火迎接2027年；倒數結束，台灣和香港一起放三天連假。」
- TO-FILL markers copied literally from core (24, same pages/dates);
  none pre-filled.
- PDF names follow the fan-out convention
  Lucerna-VOL10-zh-tw-es.pdf / Lucerna-VOL10-zh-tw-es-web.pdf.

## Fix log

1. P7 B1 head "Salida y examen" HEAD TOO WIDE → "Salida/examen"
   (W52 precedent Billete/examen); whole issue rebuilt, all gates
   re-run, zero warnings.
