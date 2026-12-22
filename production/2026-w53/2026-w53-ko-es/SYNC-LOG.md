# SYNC-LOG — 2026-w53-ko-es

- 2026-12-22: fan-out built from core-ko round-4 independent FINAL
  (core four SHA recomputed before work, matched the FINAL report;
  core untouched). Korean target content frozen; explanation layer
  rewritten natively in Spanish via count-verified translation map
  (239 entries, scratch-fanout-ko-es/map.json + apply_map.py,
  two-phase: all counts verified before any write) plus furniture
  special edits (badge split around the moth, footer, page line,
  Nota prefix, OUT/BASE paths, _D5_READER="latin", check scripts).
- Qualifiers kept in Spanish: suspected-patient rate always per
  1.000 pacientes ambulatorios; ticket prices según lo anunciado;
  «Oveja alfa» as the authors' outlook (perspectiva de los autores);
  crowd estimates attributed to the Ministerio del Interior y de
  Seguridad (chart title and answer notes). Spanish number format in
  the Spanish layer (10.700; 48,6; 1.000); Korean stems/keys keep
  core format. Matching/cloze stems frozen in Korean.
- Fix rounds during self-proofread: P5 feature overflow (gloss
  shortening, 1703 → 1550 of 1560) and P8 keys overflow (note
  shortening, 2548 → 2533 of 2540); P7 quote page sources spaced
  (1 면 … 7 면) after card inspection showed digit/면 abutment in
  the Latin layer. Whole issue rebuilt and re-rendered under
  render.lock.d (own lock only, owner self-checked, memory gate
  passed), gates re-run.
- TO-FILL: 14 markers carried byte-for-byte from the core (list in
  WEEKLY-KIT.md); fill from official sources at their dates, then
  correction commit per SOP.
- Excerpt for insert: copy donor 2026-w53-ko-en frontmatter excerpt
  verbatim; exercises=150.
- Status: builder self-proofread round 1 complete
  (proofread-round1.md); NOT FINAL — independent proofread required
  before insert. No insert/commit/push by builder; index.json
  untouched.
