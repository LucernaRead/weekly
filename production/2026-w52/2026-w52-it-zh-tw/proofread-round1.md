# Proofread round 1 (self, takeover) — 2026-w52-it-zh-tw — 2026-12-14

Scope: full translation-map audit (288 entries) against core Italian,
defect-class sweep (example mistranslation, entro deadline semantics,
first-vs-sequence, same-string mapping, modal weakening, Latin↔CJK
junctions, date/weekday via `date -d`), simplified-character scan,
8-card visual inspection, all mechanical gates re-run on build 5.

Findings (all fixed in source, rebuilt, re-rendered, gates green):
1. Campioni glossed 參賽歌手 (generic contestants) in 5 places
   (P1 IN BREVE, P3 caption, keys 30/38/118) — loses the established-
   artist category vs Giovani. Fixed to 成名歌手組; Campioni retained
   as key term; never 冠軍歌手.
2. Key 100 note: 「12月31日前未通過」 excludes 31 Dec; core
   «entro il 31 dicembre» includes it. Fixed to 「12月31日止未通過」.
   Other entro notes already inclusive （最遲在12月31日/16日）.
3. Key 75 note dropped ancora/più. Fixed to 書仍是最輕鬆的聖誕禮物.

Checked clean: modal force preserved (possono→可能， è probabile/
possibile che + 虛擬式）; sequence glosses （由第一名到最後一名，
前四屆）; same-string mappings consistent; weekdays 21–27 Dec 2026
Mon–Sun, 2 Jan 2027 Sat; no simplified-only characters; TO-FILL 11
verbatim; badges/footers every page; P8 note-set equal to core.

Observations (kept, precedent): P7 band subtitle adds 認識語言；
講解 boxes on P2–P6 list Italian terms only (core form); negative
bbox gaps at Latin→fullwidth-punctuation junctions are bbox artifacts
(cards visually clean, spaced-junction min ink gap 1.197 pt).

Self-check only — NOT FINAL. Awaiting independent proofread round.
