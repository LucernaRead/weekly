# FIX-LOG — 2026-w51-nl-zh-tw

Edition: Dutch target, Traditional Chinese reader (VOL.8).
Core: `core-nl` (FINAL, proofread-round3 "Verdict: FINAL — 0 issues").
Core untouched throughout; every fix below is in-map / in this
edition's build sources only.

## Resume note (2026-12-09 ~02:23 UTC)

The original builder (`fanout-nl-zh-tw-dec08`, agent 35752837) was
killed at ~02:21:53 UTC by a runtime restart drain, AFTER completing
`run.py` and the render but BEFORE any gate or self-proofread. The
resume builder re-verified the disk state against the coordinator's
handoff (SHAs, byte counts, run.log "ALL DONE" — all matched), re-ran
`run.py` itself (SVGs + registry byte-identical, run log identical),
then ran every gate from scratch. The render the dead builder left
behind was superseded by the fix1 re-render below (one in-map name
fix, F2); no gate result in this file is inherited from the dead
builder — every number below was re-measured on the final render,
except where a log is explicitly marked "pre-fix".

## F0 — Q105 fullwidth colon → ASCII colon (inherited, dead builder)

- File: `content7.py:37`.
- Before: `wij + zullen：zullen horen` (U+FF1A fullwidth colon).
- After: `wij + zullen: zullen horen` (ASCII colon + space).
- Map rule: `["wij + zullen：zullen horen", "wij + zullen: zullen horen", 1]`.
- Verified in the final render: P8 answers print
  `105. zullen — wij + zullen: zullen horen` (ASCII colon, merged run;
  freeze adjudication traces it to the map rule). The remaining
  fullwidth colons in the edition (15 in `.text.md`, on pp. 1/2/3/6/7/8
  of the SVGs) are all legitimate Traditional Chinese punctuation
  inside Chinese prose — the same treatment as nl-zh-cn's 299
  inventoried hits. Zero fullwidth colons inside any Dutch fragment.

## F1 — Footer reader descriptor + Simplified → Traditional (inherited, dead builder)

- `bslib4.py:67` footer: `De Lucerna　荷兰语周报 VOL.8　LUCERNA DUTCH WEEKLY`
  → `De Lucerna　荷蘭語週報 VOL.8　LUCERNA 荷蘭語週刊　正文荷蘭語　講解繁體中文`
  (English gloss translated; reader descriptor per the ko-zh-cn /
  en-zh-cn precedent). The whole explanation layer was converted
  Simplified → Traditional, natively (never via a Simplified edition):
  map.json 254 rules / 504 replacements, verified 0 old-side strings
  remaining in `.text.md` or any SVG (resume check).
- E-section (翻譯) keys Q137/Q138 and Q150's marker key are Chinese
  and therefore converted too (see registry compare: keydiff
  [137, 138, 150] — conversion only, no meaning change).
- Text appendix Q150: prints `150. ✓ 範文見本版 H 區（98 詞）`
  (append_answers.py mirrors the print path, `type == "寫作"`).

## D2 — Trailing-space run advance (inherited, dead builder; brief §9)

- Ported the trailing-space fix from `core-ko/svglib.py` into this
  edition's `svglib.py` (core-nl has only the D1 leading-space fix):
  a run ending with a space advances by the unkerned width.
- Verified on the final render by the eaten-space scan (see KIT):
  print 0 EATEN, web 0 EATEN, align ratio 1.0000, intended
  Latin↔CJK spaces 324, sets identical.

## F2 — P4 darts name: "José Marquês" → "José Marques" (resume builder, 2026-12-09)

- File: `content34.py:126` (P4 darts paragraph, core Dutch text).
- Before: `... en Michael van Gerwen tegen José Marquês (vrijdag 18 december, avondsessie).`
- After: `... en Michael van Gerwen tegen José Marques (vrijdag 18 december, avondsessie).`
- Map rule added (map.json now 255 rules):
  `["José Marquês", "José Marques", 1]` — applied with count
  verification (exactly 1 occurrence in `content34.py`, 0 remaining
  after). The acute on `José` is kept: it matches the player's
  Portuguese spelling and this edition's accented-name style
  (cf. `Metoděj Jílek`, `Moët`); only the circumflex on the surname
  was wrong.
- Evidence (self-proofread, independent of the dispatch note):
  - PDC official field list / schedule (pdc.tv,
    "2026/27 Paddy Power World Darts Championship — Round One
    schedule confirmed"): `(6) Michael van Gerwen v Jose Marques`,
    Friday 18 December, evening session. The PDC's own qualifier
    report (production.pdc.tv, 9 Nov 2026) likewise: "Jose Marques".
  - Corroborating outlets: Flashscore, livescore, sportsmole,
    dartscorner, dartano.app — all "Jose Marques" / "José Marques".
  - Only one source found uses the circumflex form "José Marquês"
    (brifing.si, an aggregator headline); no authoritative source does.
  - The match itself is confirmed: van Gerwen vs Marques, Fri 18 Dec,
    evening session, Alexandra Palace — the edition's date/session are
    right; only the surname spelling was wrong.
- Core NOT touched: `core-nl/content34.py:126` still reads
  "José Marquês". This is a core-layer error the core's FINAL rounds
  missed; the edition corrects it in-map per the dispatch instruction.
  R2 may confirm against the PDC field list; if the core is ever
  re-cut, the same one-character fix applies there.
- Rebuild impact (fix1): only `svg/p4-sport.svg` changed (SHA check:
  7/8 SVGs + registry identical); run log byte-identical (flow ends
  unchanged — no reflow); `.text.md` differs in exactly the one line
  (line 445); print PDF re-rendered 02:38–02:41 UTC; all gates re-run
  from scratch on the fix1 render (see KIT); P4 card re-viewed —
  line breaks identical, no reflow.

## Not fixed (inherited, core-identical, non-blocking per dispatch)

- P4 box title `SPEELRONDE 16: NOG ONBEKEND` overflows its box by
  +40.5 px to the right (boxtitle OBSERVE, same value in core-nl).
  Extends into blank margin; overlaps nothing.
- P2 facts-box last line `lijnnummers IC, ICD en S.` spills +7.77 px
  below its box bottom (spill SPILL, identical coordinates in
  core-nl). Lands on plain white paper; overlaps nothing (verified
  on the P2 card).
- Both are frozen Dutch text / core geometry — not touched.
