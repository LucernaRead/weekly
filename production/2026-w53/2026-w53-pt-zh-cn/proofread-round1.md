# Proofread round 1 — builder self-check (2026-w53-pt-zh-cn)

Not FINAL. Builder self-check only; independent proofread follows.

- Read all 8 cards in full; checked explanation layer against
  Portuguese text (gloss headwords present in articles),
  captions against image crops, badge/footer pairing every
  page, no overflow/overlap/footer intrusion, SC glyph forms.
- 150 answers: registry keys vs core identical (p8 compare
  CLEAN, keydiff [], note-set 150/150 equal); stems AST
  identical to core (141 ex/match calls).
- Found and fixed during build: 10 kinsoku lines (Chinese
  strings shortened, rescan 0); Q134 key and P5 facts-box
  lines restored to Portuguese after same-string collisions
  with answer notes; re-rendered under render lock each time.
- Qualifiers kept in Chinese notes （预计/约/搜索而非预订）;
  TO-FILL 14 markers verbatim in text.md/print/web; dates and
  weekdays verified with date -d (America/Sao_Paulo).
- Gates: run TOTAL 150 zero warnings; freeze baseline 8/8,
  diff added CJK = explanation layer; occlusion 0 flags;
  boxtitle 0 DEFECT; spill 0 SPILL; pdftotext print/web
  byte-identical (51,889 B plain, 105,955 B layout); render
  diff print worst 0.000116 / web worst 0.000469; .text.md
  internal-semantics grep all classes 0; Traditional probe {},
  kana/hangul/cyrillic 0; han nodes all SC faces, pdffonts no
  TC/JP/KR.
- Retained as core/pt-en precedent: section heads, match
  definitions, quotes + glosses, model text in Portuguese;
  P1 bridge flows across columns as in core.

- Fix after independent round 2 (2026-12-22, FIX-LOG.md): ABSTRACT.txt rewritten (banned 读新闻学 phrasing removed, 预计超过10亿雷亚尔 qualifier restored, 1743雷亚尔; abstract is not embedded in print, no re-render); KIT measurements updated to re-measured values (freeze CJK 3,031 / Latin 304, Serif SC han nodes 299, boxtitle 273 body lines, spill 73 OBSERVE, pdftotext -layout 105,955 B). New ABSTRACT 498 B sha256 2da7facf9e5356e0edd588f9b7dd9c4cf9e19a914768f2847e9ea438c6c06390; text/print/web SHA unchanged.
