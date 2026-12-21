# Proofread round 1 (builder self-proofread) — W53 zh-tw-it

Scope: full Italian explanation layer against the frozen core
(glosses, furniture, captions, instruction labels, all 150 answer
notes), dates/weekdays (`date -d` Asia/Taipei), arithmetic, TO-FILL
equality, golden quotes, 8 cards page by page. Not a FINAL
certification; independent round still required (SOP §8).

## Findings and fixes

1. P7 A2 head `A2　跨年的話　Parole di Capodanno` — HEAD TOO WIDE
   warning in run.py. Shortened to `A2　跨年的話　Capodanno`;
   rebuilt, zero warnings.
2. P8 answer note 116 left in English ("Causeway Bay closes
   Jan 3.") — the map covered the "ends" variant used on P3/P8-E
   but not this "closes" variant; caught on the P8 card. Fixed to
   "Causeway Bay chiude il 3 gen."; whole issue re-rendered and
   all gates re-run (freeze, p8 compare, occlusion, boxtitle,
   spill, style, edge scan, pdftotext print=web).

## Checked, no change

- All 150 keys match core (p8 compare CLEAN, keydiff=[]); writing
  key label translated, model 136 chars.
- TO-FILL 24 markers, same pages/dates/order as core, none filled.
- Golden quotes: 8 phrases exactly 2x each (checks.py PASS);
  simplified-only scan clean; chart geometry exact.
- Italian layer: no Han residue outside frozen quotations and the
  義大利語講解 furniture; gloss headwords all occur in the core
  text （倒數/拼假/散場/曙光/分流/學測/試場/公眾假期/躉船/
  即場投票/收官）.
- Dates: Dec 31 Thu, Jan 1 Fri, Jan 3 Sun, Jan 5 Tue, Jan 22 Fri
  verified Asia/Taipei. Arithmetic: 639 / 794 / 1,400 / 10,892 /
  4.745% / 6 min / 1 h 46 all re-checked.
- Captions match images and credits (Belinda CC0 sunrise file
  photo; unknown-author public-domain harbour c.1920; Bain News
  Service public domain; Thought Catalog CC0; Eli Francis CC0).
- 8 cards: no overflow, overlap or footer intrusion; P8 last
  answer baseline y=2542.16, margin 37.84 px.
