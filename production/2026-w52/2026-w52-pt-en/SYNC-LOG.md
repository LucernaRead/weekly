# SYNC-LOG — 2026-w52-pt-en

- 2026-12-14: fan-out built from core-pt round-3 FINAL. Core four SHA
  recomputed before starting and matched the dispatch exactly
  (text 9becced3… 51,695 B; print ee624410… 960,965 B;
  web 19e2a549… 400,870 B; ABSTRACT 76ad746e… 407 B).
  Core directory only read, never modified; core SVG sha256s match core
  KIT §4 (8/8).
- Method: sources copied to the edition dir; explanation layer translated
  via map.json (199 entries, 426 replacements) + two-phase apply_map.py
  (count-verified on in-memory copies before writing). Portuguese core
  layer untouched: registry keys 150/150 identical to core, p8 compare
  CLEAN keydiff=[], freeze diff removed strings are explanation originals
  only, TO-FILL ×2 verbatim.
- Fixes during build (sources restored from core and map re-applied each
  time): (1) Q134 key `O Natal é na sexta, 25.` initially translated
  because it is string-identical to Q146's answer note — map entry
  context-scoped to the note; (2) P5 fact-box line `Em Portugal, as aulas
  voltam na segunda, 4 de janeiro.` likewise identical to Q68's note —
  context-scoped; fact stays Portuguese, note is English;
  (3) three English phrasings polished in self-proofread.
- Final build rendered 2026-12-14 13:38–13:39 UTC under the shared render
  lock (claimed/released by owner, memory gate passed). All gates green;
  see WEEKLY-KIT.md. Not published: no insert/commit/push/index.json.
- Open: independent proofreading round; TO-FILL ×2 (Intercontinental final
  result 16 Dec; Liga Portugal results 21/22/27 Dec) to fill at closing
  review from official sources.
