# SYNC-LOG — W53 fr-ja (VOL.10)

- Core: core-fr FINAL (proofread-round4-independent.md, whole round zero issues).
  Core four SHA recomputed at start, all match core KIT: text
  d1243f2e91b09d1c981810554ce904aa7ec36a276fac10fcf2fe9a05970404a6 (48,087 B);
  print 6092964d8e5e6deeb47148f3914c51ff611f54a2ee28fbd3cff1c7c8c5f00531
  (567,417 B); web
  f91386495526311f1b1fa70b65477f73e8aab96a9d634bc5e0b656fc94226da3 (314,477 B);
  ABSTRACT a212249aca562a8650af3daa9760bcdc61c0ad46a5c647c0548e015abdabec60
  (376 B). Core not modified.
- French core frozen: content12/34/56/7/8.py, bslib4.py, run.py, dump_reg.py
  byte-identical to core (cmp). Only expl.py (Japanese explanation layer),
  svglib.py (JP face + kern-off measurement + Latin->CJK junction pad +
  kinsoku, fr MCQ no-mid-option-break block retained) and render.py
  (print PDF name) differ.
- Registry vs core: n/page/level/type identical 150/150; key diff only #150
  (translated writing label); note diffs 142 (Japanese notes).
- TO-FILL: 14 literal markers, same order and dates as core, none filled,
  no answer depends on them.
- Insert seed (frontmatter, not done by builder): exercises=150, excerpt
  verbatim from the published fr donor: «Cette année, la Saint-Sylvestre
  tombe un jeudi. Le lendemain, vendredi 1er janvier, est un jour férié : le
  week-end dure donc trois jours, jusqu'au dimanche 3 janvier.»
- Status: builder self-pass complete (proofread-round1.md); NOT FINAL —
  independent proofreading still required. No git, insert, publish or
  index.json change done.
