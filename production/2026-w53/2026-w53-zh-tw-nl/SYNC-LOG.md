# SYNC-LOG — W53 zh-tw-nl (VOL.10, 2026-12-28–2027-01-03)

Fan-out from core-zh-tw (independent round 4 FINAL). Core layer
frozen verbatim; explanation layer rewritten natively in Dutch via
count-checked literal replacement map (scratch map.json +
apply_map.py, two-phase: verify all counts on copies, then write;
290 entries, 348 replacements). Coverage audited against the
zh-tw-de edition: every line the German fan-out changed is covered
by the Dutch map.

## Core four SHA (recomputed, match core KIT / round-4 report)

- `2026-w53-zh-tw-en.text.md` c9fc505a4c7303d3599d828a5f2ef2307297a435b465e65ce39e65f1a599fea8, 48,810 B
- `Lucerna-VOL10.pdf` ff50ce7906e163a23c01415dcf8ee6d4ae875179d2c8eba3bcc2e2ff564f680a, 1,193,368 B
- `Lucerna-VOL10-web.pdf` 778530007bce05ddeaee061ce3b11fdbb491359927cae93bbc1d1a3304fcb43e, 957,561 B
- `ABSTRACT.txt` c087605bec285e5a7542188d95471aba0b1f78a67ef43cc9d9c52422285f691b, 494 B

## Sync decisions

- Only explanation layer translated: glosses (Uitleg —), band/section
  furniture, instruction labels (Vul in / Koppel de woorden /
  Begrepen? / Reken het uit / Lees de grafiek), captions
  (Foto: … — Publiek domein), footers (Pagina N van 8), P7/P8
  heads, answer notes, ABSTRACT. Core articles, stems, options,
  keys, charts, images untouched (freeze diff added CJK = 0;
  p8 compare keydiff=[]).
- Furniture verbatim from `tables.py furniture nl --target zh-tw`
  (badge on P1 subline, footer, page line, gloss prefix). Unlike
  zh-tw-de, no target-script reader-language name is kept, so the
  freeze diff has no added-CJK exception.
- Dutch conventions: de/het checked per noun (de haven, het
  vuurwerk, de metro, het minimumloon, de loonstrook); verb-final
  in subordinate clauses; dates "31 dec" / "1–3 jan", times
  "20.27 uur" / "6.28 uur", decimal comma "1,3 km" / "4,745
  procent" / "2,61 miljoen", thousands "NT$ 30.900";
  "Nieuw-Taipei" for 新北， "Taipei 101" kept as proper name,
  pinyin kept in word notes (daoshu/pinjia/shuguang/zuoke/
  zhuchang/bubao/chizha).
- Writing item 150 bridge: "geen eenduidig antwoord" in key and
  note (see KIT key differences).
- TO-FILL markers copied literally from core (24, same pages,
  order and dates); none pre-filled.
- ABSTRACT: Dutch, single line, no ASCII double quotes, exercise
  framework ("150 oefeningen met de onderwerpen van deze week als
  materiaal om traditioneel Chinees te leren"), A2–B2, VOL.10.
- PDF names follow the fan-out convention
  Lucerna-VOL10-zh-tw-nl.pdf / Lucerna-VOL10-zh-tw-nl-web.pdf
  (render.py adjusted accordingly).
- text.md page headings in Dutch (Voorpagina/Leven/Cultuur/Sport/
  Jongeren/Diep lezen/Taal in focus/Toets en antwoorden), H1
  "Lucerna — Chinees weekblad (traditioneel), VOL.10".
