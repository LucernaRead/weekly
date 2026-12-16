# FIX-LOG — W52 zh-tw-es (PROOFREAD-round2 takeover)

Spanish explanation layer only. Traditional Chinese core text, exercise
stems/options, keys, numbers, dates and 19 TO-FILL markers unchanged.
All replacements count-verified (two-phase: verify counts, then write).
Not self-certified FINAL.

## Takeover state found

Predecessor fixer had already applied the 6 round2 fixes plus a family
sweep to content12/34/56/7, regenerated SVG (8) and text.md, and run
run/checks/occlusion/boxtitle/spill/p8/freeze; cards/print/web were
still the pre-fix render. Verified each item in source, swept again
(3 more noun-stacking fixes below), rebuilt and re-rendered everything.

## Round2 six items

1. P4 marathon/HBL `finalistas` → `Campeón, campeona y cuántos
   terminan: [TO-FILL 2026-12-20].` (男女+完賽人數 kept) and
   `Los ocho clasificados: [TO-FILL 2026-12-20].` (八強).
2. P3 x2 + P8 note 34 `museo palacio` → `Museo del Palacio` (3 places).
3. P7 B1 head `Reservas` → `Billete/examen` (訂票+考試 both kept,
   fits column; run zero HEAD TOO WIDE).
4. P6 `libran dos oleadas` → `afrontan dos oleadas de reservas`.
5. P8 note 83 `La barra TRA Año Nuevo` →
   `La barra de TRA en Año Nuevo es la más larga.`
6. P2 `presupuestos de 200…` → `presupuestos habituales de 200, 300,
   500 o 1.000 NT$.` (常見 kept).

## Family sweep (zh-tw)

Verified in source/text/cards, fixing where needed:
- 港假期 25+27: `Ambos tienen libre del 25 al 27 dic.`; clinic
  `Taiwán: Día de la Constitución; Hong Kong: Navidad.` — no gloss
  misstates the two Hong Kong holidays.
- 連假: `puente` throughout (P1 gloss, P2 matching, P6 chart head
  `Trenes extra del puente`, P7 `Palabras festivas`).
- NT$: postposed Spanish format throughout (`1.000 NT$`, `500 NT$`,
  `200-1.000 NT$`, `1.800 NT$`).
- 八強: `Los ocho clasificados` (above).
- HBL 收官: `Semana deportiva: del maratón al cierre HBL`;
  `Maratón y chicos HBL terminan el 20 dic.; las chicas HBL, el
  27 dic.` — no `final` overclaim.
- 答案 66 范围: `Yonezu: primer solista japonés en el Taipei Dome.`
  (scoped to Taipei Dome, not a generic dome).
- 加開列車: `trenes extra` (P6 chart, P7 shuyun note, `28 trenes
  extra tras la cuenta atrás` for 跨年散場加班車).
- TRA: chart caption and notes with prepositions; this round also
  P8 note 128 `TRA Año Nuevo añade` → `TRA en Año Nuevo añade
  139 trenes.`, P8 note 87 `HSR Navidad:` → `HSR en Navidad: 907
  trenes en total.`, P4 gloss `Finales WTT Hong Kong` →
  `Finales WTT de Hong Kong` (same noun-stacking class, count 1 each).
- 自由座: `Asientos no numerados, sin reserva.`; contrast list
  `asiento sin reserva`.
- 福袋: P5 gloss `las tarjetas regalo y las bolsas sorpresa son la
  opción segura.` (商品卡+福袋 both kept).
- 全/半馬: `maratón completo` (start 6:30, cap 9.000), `medio
  maratón` 19.000, `¿Maratón o medio maratón?`
- P7 B1 訂票+考試欄頭: `Billete/examen` (item 3 above).

## Rebuild and gates (re-run)

- run.py TOTAL 150 (A2 44 / B1 74 / B2 32; pages 10/18/18/18/18/18/
  12/38), zero FLOW OVERFLOW / HEAD TOO WIDE.
- checks.py PASS (8 quotes x2, SIMP_ONLY_HITS [], P4 dots
  [188.0, 864.29, 1371.5], P6 bars [578.1, 782.6, 521.7, 980.0]).
- occlusion_audit.py svg (real run, no --selftest flag): 0 flags,
  positive control fired all six classes.
- boxtitle_check: 46 titles, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep: 0 SPILL, 158 OBSERVE.
- p8.py compare vs core: CLEAN, 150/150 noted, missing [],
  extra 0, keydiff [].
- freeze diff --strict-cjk: added CJK only 西班牙語 furniture
  (P1 x2, P2-P8 x1; 36 chars), adjudicated; frozen Traditional
  Chinese otherwise unchanged.
- TO-FILL in SVG: 19 (P2 x2, P3 x1, P4 x13, P5 x3), same as core.
- Render under render lock (atomic mkdir + owner.txt, own lock only
  released; claimed at 1,219 MB available ≥500 MB): 8 cards +
  print raw 7,980,225 B + web raw 2,149,244 B.
- Slimming q80 both: print 7,980,225 -> JPEG 5,750,933 ->
  font_dedup 1,142,321 B; web 2,149,244 -> JPEG 1,668,650 ->
  font_dedup 910,437 B. Render diff vs raw (72 dpi mean abs/255):
  print max 0.000140, web max 0.000204, both ≤0.0005 at q80
  (no q85 needed).
- PDFs 8 pages, 1462.5 x 2025 pts; pdftotext -layout print vs web
  byte-identical, 108,853 B each, text layer non-empty.
- pdffonts: TC faces only (NotoSerifCJKtc / NotoSansCJKtc print;
  LucernaNoto*TC web), no SC/JP face.
- Weekdays date -d Asia/Taipei verified (Dec 20 Sun, 22 Tue, 24 Thu,
  25 Fri, 26 Sat, 27 Sun, 31 Thu, Jan 1 Fri, Jan 3 Sun).
- 8 cards viewed in full: no overflow, overlap, footer intrusion;
  fixed strings visible in place (P2 habituales, P3 Museo del
  Palacio, P4 Campeón/campeona/cuántos + ocho clasificados, P6
  afrontan, P7 Billete/examen, P8 notes 34/66/83/87/128).

## SHA-256 / bytes (new)

- `2026-w52-zh-tw-es.text.md`
  babee9336b6963e453a37128c094ee229f068e8c2b14ef01348c461bbd284e25,
  51,213 B
- `Lucerna-VOL9.pdf`
  7eee813d61a4ff6fe1397269579a547110b3bce7ad0490334ecd42f9ab8bed0e,
  1,142,321 B
- `Lucerna-VOL9-web.pdf`
  4ce63585eeae6cdbeeaef72b60a41222ce78645ef49c63a526f3691df505cd5d,
  910,437 B
- `ABSTRACT.txt`
  f13b649ece5de0a98880f77b64b0bb432a9d13035854eafe82111c751ee734bd,
  599 B (unchanged)

Core core-zh-tw four SHA re-verified unchanged (text be28c8dc…,
print 392ed9bb…, web cbd34458…, ABSTRACT b866c129…).

No insert/commit/push; weekly-direct untouched. Ready for a fresh
independent proofread round; not self-certified FINAL.

## Fix round — independent round3 NOT FINAL (2 items, 2026-12-15)

1. ABSTRACT Hong Kong holiday: `Hong Kong (Navidad y día siguiente)`
   implied 26 Dec.; body is 聖誕節 + 聖誕節後第一個周日 = 25 + 27 Dec.
   Changed to `Hong Kong (Navidad y el primer domingo después de
   Navidad, 27 dic.)`. ABSTRACT still one Spanish line, no ASCII
   double quote. Whole-edition sweep: `día siguiente` / `Boxing`
   now 0 hits in sources, ABSTRACT and text.md; other Spanish
   holiday wording already 25–27 (`Ambos tienen libre del 25 al 27
   dic.`, `El puente va del 25 al 27 dic.`, `Hong Kong: Navidad`).
2. text.md page stubs: exporter `export_zhtw_textmd.py` PAGES +
   heading changed to Spanish and text.md re-exported from the
   unchanged SVG: `## Página 1 — Portada`, `2 — Vida`, `3 — Cultura`,
   `4 — Deporte`, `5 — Juventud`, `6 — Lectura a fondo`,
   `7 — Enfoque lingüístico`, `8 — Prueba y claves` (band names as
   printed). Full text.md English sweep: Page/Front/Life/Culture/
   Sport/Youth/Deep read/Language focus/Test and keys all 0;
   remaining Latin is Spanish, exercise labels (Completar x60,
   Relacionar x4) or proper names/credits (Mr.Children, Taipei
   Dome/Arena, WinterFest, Christmasland, Wikimedia Commons,
   Unsplash, Thought Catalog, Bain News Service, Taiwan Railway,
   7-ELEVEN, Legacy Taipei, Sweet John, Causeway Bay).

No re-render: neither ABSTRACT nor the export stubs occur in SVG/PDF
(verified by grep + exporter source); print/web SHA re-measured
identical to round3. Frozen Traditional Chinese untouched;
TO-FILL 19, keydiff [] carried over unchanged.

## SHA-256 / bytes (new, round3 fix)

- `2026-w52-zh-tw-es.text.md`
  36a62ca3ccda3702d4e558d6dc291b732961343b8f353ad6befc1bf37cfb97e7,
  51,259 B (was babee933… 51,213 B)
- `Lucerna-VOL9.pdf`
  7eee813d61a4ff6fe1397269579a547110b3bce7ad0490334ecd42f9ab8bed0e,
  1,142,321 B (unchanged)
- `Lucerna-VOL9-web.pdf`
  4ce63585eeae6cdbeeaef72b60a41222ce78645ef49c63a526f3691df505cd5d,
  910,437 B (unchanged)
- `ABSTRACT.txt`
  090a29d4cb32d628f7f06b3263b8bd7b210dd95b3b633a5301d6b97170cc59b5,
  631 B (was f13b649e… 599 B)

No insert/commit/push. Ready for a fresh independent proofread
round; not self-certified FINAL.
