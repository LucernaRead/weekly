# Independent proofread — W51 zh-tw-nl (VOL.8, Traditional Chinese target / Dutch reader native)

Independent proofreader. I did NOT build this edition. Everything below was verified against the FINAL core (`core-zh-tw`, round-3 0 issues, 2026-12-07) and fresh sources on 2026-12-07. The builder's self-proofread (`proofread-round1.md`, verdict PASS, 0 issues) was read first and then checked independently — one of its two wording claims is false (Issue 1).

Work log and gate outputs: `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-nl-dec07/` (gates/, d2-scan2.py, d2v2-*.json, d2crops/).

## SHAs verified (match the claimed artifacts exactly)

- Print `Lucerna-VOL8-zh-tw-nl.pdf`: 11,701,299 B, SHA-256 `7002e8aa6fb76bea07b07dedda7349cfc7b249a0195201eff2950f0a974d4a10`
- Web `Lucerna-VOL8-zh-tw-nl-web.pdf`: 2,113,353 B, SHA-256 `8372dbf2d7f0de002d29c2d4ceab882d2ab367fc56956358f5faf07d1028f355`
- `2026-w51-zh-tw-nl.text.md`: 55,780 B, SHA-256 `7c0754c46f62c4e1c4f614d21bb5dbc0f8054c2c81482c3241b0628b7c55c835`
- Core print SHA `3af8b7bd90d57f927babdb5073c878782e3280d2bd8de578d91b94e08f42ca84`, core web SHA `8f38234f08621c0e9e1141aa05fb554be0639f2be3787a10820d042ea1544507` (core round-3 FINAL, 0 issues).

## Gates re-run (all with the shared `tools/`, `tools/venv/bin/python`)

- Freeze baseline: rc=0, 8/8 SVGs byte-identical; shipped core SVGs unchanged.
- Freeze diff `--strict-cjk`: rc=1, adjudicated — only added CJK is 23 chars total, exactly 荷/蘭/語 (footer furniture `荷蘭語講解`, 3 chars/page, p7 2). Added Latin strings 590 (= Dutch translation). CJK totals drop per page (e.g. p8 2891→1227) because core P8 key notes/glosses are Chinese and the edition's are Dutch. Not a defect.
- `p8.py` extract: 150/150. `p8.py` compare vs core: CLEAN, `keydiff=[]`, missing=[], extra=0.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired), 0 flags.
- `checks.py`: PASS — 8 quotes exactly 2×, SIMP_ONLY_HITS [], chart dots P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`.
- `boxtitle_check.py`: 49 titles, 829 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal.
- `spill_sweep.py`: 42 boxes, 170 candidates, 0 SPILL, 170 OBSERVE — including the `zin te maken.` ABOVE candidate: verified on the P7 card, it sits inside its own sentence-frame box. Not a defect.
- Print vs web text (pdftotext -layout, both 109,530 bytes): differ only in line 7 — one extra space in the P1 masthead line (`Lucerna VOL.8` vs `Lucerna VOL.8`). Blank-line/spacing artifact only; content identical.
- Font minima (PyMuPDF): both PDFs min 9.75 pt, 0 spans < 9 pt.

## Target identity (source-level AST check, 1,328 target strings)

Compared every string literal in core vs edition `content*.py`, classified by enclosing call. TARGET mismatches: only 2, both not defects:

1. `content7.py` (8 strings): P7 A2/B1/B2 teaching paragraphs translated into Dutch. Established fan-out method — all W51 siblings (fr, de, es, it, pt) do the same; stems/keys unchanged.
2. `content8.py` (1 string): P8 page separator `— Page ` → `— Pagina ` (furniture).

All other diffs are explanation-layer (box titles, grey paras, error-clinic/sentence-frame notes, quote translations, `Fill in`→`Invullen`, `Match`→`Combineren`, OUT paths). The 508 removed-CJK fragments in the freeze-diff JSON are line-wrap pieces of removed explanation strings.

## Keys (all 150, verified from the P8 extract + PDF text)

- All 150 printed keys identical to the core (p8 compare CLEAN). Arithmetic verified by hand from the extract: 23 B (32−17=15), 24 A (40+5=45), 42 A (500−400=100), 77 B (249+249=498), 78 C (10×5=50). Day counts: 41 B (Dec 15→16 = 1), 60 B (Dec 16→20 = 4), 84 B (Dec 14→15 = 1), 86 A (Dec 14→20 = 6), 126 C (Dec 14→20 = 6). A-section 113–118: A/A/B/A/A/B (115 B is correct — that item's options are reversed, A. 對 · B. 錯, and the statement is false). Ex. 71 key unchanged: `周杰倫` (key 71: "71. C — 周杰倫 — 周杰倫 staat bovenaan de lokale lijst.").

## Dutch wording — one claim accepted, one false

- `hoofdlantaarn` (P3 gloss, keys 39/127, replacing `hoofdlamp`): ACCEPTED. Not in dictionaries / zero exact web hits, but a transparent, well-formed Dutch compound (hoofd- + lantaarn = main lantern), unambiguous for 主燈 (17 m festival lantern).
- `zwartmaskerlepelaars` (P6 gloss, 黑面琵鷺): **ISSUE 1** (see below).

## D2 WATCH (Latin+CJK eaten spaces) — CLEAN, no genuine eaten space

- Re-ran the scan with a corrected intent extractor (fixed an off-by-one in v1). 1,362 small-gap (<2 pt) Latin–CJK adjacencies in print and web, identical in both; 799 match NOSPACE intent, 563 unmatched.
- **Zero "SPACE" verdicts**: no junction where the source intends a space and the render shows a <2 pt gap.
- The 8 reduced-gap junctions where the source HAS a space (0.54–1.39 pt, vs 1.51–3.28 pt for junctions where a space glyph survives): `van小魔女` (P5, 1.35), `van七股` (P6, 0.89), `1.000健康幣` (P8, 1.27/1.22/0.54), `tegen領航猿` (1.22), `de工展會` (1.17), `Wetlands七股` (1.39), `van萊爾富` (1.37), `Gelukszakje萊爾富` (1.24). All six were cropped from the rendered cards and viewed: every one shows a clear, visible word gap and reads normally. Cause is the family-wide renderer characteristic (trailing space of a Latin run trimmed in SVG→PDF conversion; CJK→Latin junctions keep the full ~2.4 pt space). The pt sibling shows the identical pattern at the same junctions — including a −1.66 pt overlap in its P5 gloss — so this is not an nl-specific defect.
- The two gap-0.0 candidates from the first scan (`12月31日23:59`, `12月14日22:00`) are Chinese-internal date junctions with no space intended, rendered identically in the core.
- No junction anywhere in the edition has gap ≤ 0 at a space-intended position.

## Facts re-checked against fresh sources (2026-12-07)

- Geminids: IMO 2026 calendar — peak Dec 14, 14h UT (= 22:00 Taiwan), ZHR 150; active Dec 4–20; parent 3200 Phaethon. Edition confirmed.
- Dune 3 Taiwan Dec 15 (moved from Dec 16), Avengers Dec 16; both North America Dec 18; IMAX to Dune, Avengers INFINITY VISION. Confirmed.
- Taipei Marathon: Sun Dec 20 2026, 06:30 start, City Hall Plaza, caps 9,000 full / 19,000 half, ~28,000 total, Gold Label. Confirmed.
- Monet: Fubon Art Museum, Dec 12 2026–Apr 13 2027, 57 works / 53 artists, presale NT$400, full price NT$500. Confirmed (fresh search, multiple sources incl. museum ticketing).
- 劉德華: "About Life", 20 shows, Hong Kong Coliseum, Dec 18 2026–Jan 10 2027 (18–21, 23–26, 28–31 Dec; 2–5, 7–10 Jan). Confirmed.
- HBL: 男子組12強複賽 Dec 14–20, 女子組預賽第二階段 Dec 19–27, both at 新竹縣立體育館. Confirmed.
- WTT Finals Hong Kong: Dec 9–13, Kai Tak Arena, final Dec 13. Confirmed.
- Weekdays (`date -d`, Asia/Taipei): Dec 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun; Dec 21 Mon, Dec 24 Thu, Dec 31 Thu; Feb 19 2027 Fri; Jan 3 2027 Sun; Apr 13 2027 Tue. All match the edition.
- Other counts in glosses/keys (lucky bags 249 / 100,000 / draw Feb 19 2027; LINE deadline Dec 31 23:59; 健康幣 1,000 / 15,000 venues; Taichung carnival 17 m lantern, Dec 14–Jan 3 2027) were verified fresh in core round 3 today and are byte-identical target text here.

## TO-FILL ×1 (P2 weather box) — verified

Verbatim Dutch: "Dagtemperaturen 14–20 december: TO-FILL nadat het weekbericht van het CWA is verschenen." Boxed, unfilled, no temperatures invented. Box title keeps `Weer　Weather（待補）`.

## F-MAIL (P7 readers' corner) — verified

Editor's example letter + disclosure carried over verbatim ("編輯範例，不真是來信。承諾順延至 VOL.9。" / "Voorbeeld van de redactie, geen echte brief. De belofte schuift door naar VOL.9."). No reader letter invented; the note that no publishable real letter arrived is carried over.

## Red line / reader-facing rules — verified

- No international politics.
- No internal labels/codes/week numbers/`cover`/language-country kickers anywhere in the rendered pages or `.text.md` (grep: zero hits for cover/w51/proofread/SOP/lint/TODO).
- Title free of the masthead name. Badge `繁體中文正文　荷蘭語講解` on all 8 footers (`Pagina N van 8`).
- Explanation layer fully Dutch: no leftover English furniture beyond the intentional W50-precedent keeps (heads' English second halves — `THE BIG STORY`, `Meteor file`, `This week`, `Word of the week`, `Quick quiz`, `Headline words`, `Life`, `This week's facts`, `Deep read`, `This week's test and every answer key`, P2 subtitle `A warm winter, a LINE deadline and new rules`; verified against the shipped W50 nl edition, which does the same) and named entities/titles/brand names (IMAX, INFINITY VISION, LINE, Facebook, Threads, TSMC, Spotify, YouTube, etc.).

## Cards — all 8 viewed

P1–P8 (`cards/*.png`, 1950×2700): no overflow, overlap, cut-off or footer intrusion. P8 keys fit (end well above the footer). P1 headline/subhead, P2 weather box + `En jij?` box, P3 Monet image + caption, P4 timeline + Speelschema, P5 lucky-bag file, P6 timeline + Cijfers, P7 error clinic / sentence frame / readers' corner, P8 test + keys — all render cleanly.

## Observations (not issues, not counted)

- Currency rendered as `dollar` in Dutch notes (`249 dollar`, `500 dollar`, `10 dollar`, `5 dollar`, `40 dollar`); values correct, same pattern as pt (`249 dólares`) and it (`249 dollari`); fr/de/es use `NT$`. Defensible — Taiwan's currency is the Taiwan dollar, context is all-Taiwan prices, stems/options keep 元.
- P7 A2/B1/B2 teaching paragraphs are translated into Dutch (established fan-out method, all W51 siblings).
- One-character flow orphans (`週。` at P3 column 2 top; HBL continuation at P4 column 3 top) are standard multi-column flow breaks, identical to the core.
- White space at the bottom of P2/P4/P6 is the core's layout (same as the core).

## Issues

### Issue 1 — `zwartmaskerlepelaars` is an invented word, not the Dutch name for 黑面琵鷺

- **Location:** P6 gloss, `content56.py:149` — "Ongeveer een derde van alle zwartmaskerlepelaars ter wereld overwintert in Tainan; de wetlands van 七股 en 學甲 zijn de plek om ze te zien. …" Also visible on the P6 card and in `2026-w51-zh-tw-nl.text.md` line 4792. (Keys 91/98 use the descriptive `zwarte lepelaars`, which is fine as a description but should match the corrected name for consistency.)
- **Evidence:** The builder's justification (that this is the correct Dutch name) is false. A quoted web search for the exact word `zwartmaskerlepelaars` returned zero hits, and it appears in no dictionary. Authoritative sources unanimously give the standard Dutch name for 黑面琵鷺 / *Platalea minor* as **"Kleine Lepelaar"** (kleine lepelaar): Avibase, Wikispecies, GBIF, planetofbirds, Oiseaux.net. `zwartmaskerlepelaar` is an invented calque (black-mask + spoonbill), not the standard name — a reader looking the bird up by this name will find nothing.
- **Fix:** In the P6 gloss (`content56.py:149`), replace `zwartmaskerlepelaars` with `kleine lepelaars` ("Ongeveer een derde van alle kleine lepelaars ter wereld overwintert in Tainan; …"). For consistency, use `kleine lepelaars` in keys 91/98 notes too ("Wetlands 七股/學甲: dé plek voor kleine lepelaars."). Then rebuild the print/web PDFs and re-run this proofread (freeze diff, p8 compare, cards) before the edition can be FINAL.

**Verdict: NOT FINAL — 1 issue.**
