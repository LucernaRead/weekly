# SYNC-LOG — 2027-w01 es-de

- Kern `core-es` FINAL (proofread-round3-independent, null Befunde).
  Kern-Vier-SHA am 2026-12-28 per sha256sum verifiziert, exakt wie Auftrag/KIT:
  text `be1c71f8238f647d14d6280e35878346d98a4b89a6fa9029b3920a7cbfe05976` (51.131 B);
  print `7d568f062ac854a046e6f0ce35e160c4200fa408951fe53d80b711de6c41b89c` (2.474.576 B);
  web `ae987e3ee205de049491b3068f9194dc4b92853603321b744eade2a43e8639d7` (702.615 B);
  ABSTRACT `e0fb7a23968bf71b0fec0801b5ee0614e6a7089e4d9b0f52843b6093cd8a2783` (244 B).
- Methode: Kern nach `2027-w01-es-de/` kopiert (__pycache__ ausgeschlossen);
  CJK-Literale per AST extrahiert (275 eindeutig, 505 Vorkommen), alle nativ
  deutsch übersetzt; `map.json` 280 Einträge/510 Vorkommen,
  `apply_map.py` zweiphasig zählgeprüft vor dem Schreiben. Danach alle `.py`
  0 CJK-Ideogramme. Spanischer Kern unverändert (AST-Multimengenvergleich:
  nur Render-Docstring + 2 Kern-PDF-Namen als beabsichtigte Nicht-Kern-Stücke
  fehlend). Veraltete kopierte Kern-Dateien nach Scratch `core-copy-stale/`
  verschoben, nicht gelöscht.
- Korrekturen nur Erklärungsebene: P2-Glosse/Box gekürzt (FLOW OVERFLOW);
  Zuordnungsanweisung → „Zuordnen"; P4 PARA SEGUIR auf feste Sp.3-Oberkante
  (war off-page); Boxtitel „× 3" / „Kalender" / „Kuchenpreise".
  Details in WEEKLY-KIT.md.
- Render unter Lock + Speicher-Gate ≥500 MB: Claim Versuch 2173, verfügbar
  1.176 MB, owner `fanout-es-de-73392-1798464947`, render rc 0, eigenes Lock
  gelöst. Druck roh 2.171.787 → 540.837 B; Web roh 712.237 → 305.682 B
  (flate_to_jpeg q80 in place).
- Gates alle rc=0: run.py TOTAL 150/MODELO 83/null Warnungen; p8 extract
  150/150, compare CLEAN keydiff=[137, 138]; occlusion 0 Flags/NEW 0;
  boxtitle 0 DEFECT/0 OBSERVE; spill 0 SPILL; freeze diff +13 U+3000,
  +443 lateinisch; freeze baseline Kern 8/8 SVG byte-identisch;
  style_check 8 Seiten/CJK sichtbar 0/Badges ohne Fehlzuordnung;
  pdf_edge_scan 0 TOUCH/0 NEAR; pdftotext Druck=Web je 53.066 B cmp-identisch;
  pdffonts Newsreader/UnifrakturMaguntia + Noto-CJK nur U+3000/Metadaten,
  Web Lucerna*.
- Ausgabe-Vier-SHA:
  text `c56c5e3c6b5b544930036200da30f105a95fd62b4c8ca8d8dd2e349c5295400b` (52.068 B);
  print `ed74dff4ee952779714cd8e2a003a4423a28afe96afd253357a1724b54b4b992` (540.837 B);
  web `089781c8aa3c52547649d4180dae65e8ffd2a08955c0cf1a94c7b9e122622d7d` (305.682 B);
  ABSTRACT `80cfa391e9875dc984802175cd13568652cd586027530ea7acdf0bab0f013273` (357 B).
- TO-FILL 11 Stellen unverändert aus dem Kern (P1 1, P3 1, P4 6, P6 3);
  Füllung nach den Terminen in dieselben Slots, dann Build/Render/Gates erneut.
- Kein Git, kein Insert, kein Commit, kein Push, index.json unberührt,
  andere Ausgaben/Kern/andere Wochen/weekly-direct unberührt.
- Unabhängige Korrektur noch erforderlich; Builder zertifiziert nicht FINAL.
