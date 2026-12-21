NOT FINAL

# Proofread round 2 (independent) — W53 zh-tw-de VOL.10 (2026-12-28–2027-01-03)

Independent proofreader, sceptical pass. Read in full: SOP
(`weekly-direct/SOP.md`), proofreader brief, this edition's WEEKLY-KIT,
core-zh-tw WEEKLY-KIT (frozen baseline, independent round 4 FINAL, core
four SHA re-verified against its KIT), builder self-proofread round 1,
SYNC-LOG. All gates below re-run by me; `run.py` not run in the edition
directory; no source changed.

## Findings (4 — all in the German explanation layer; core untouched)

1. **P5 Mayday gloss, mistranslation.** Printed: „162 Shows in 106
   Minuten, **vor zwei Jahren Pause**." Core English: "before a
   two-year break"; Chinese body: 接下來休團兩年 / 休團前最後一個跨年.
   German „vor zwei Jahren" means "two years ago", so the gloss says
   the opposite of the article. Should be: „vor einer zweijährigen
   Pause" (cf. the correct P8 note 74 „Danach zwei Jahre Pause.").
2. **P4 gloss, false friend.** Printed: „… in Kaohsiung Arena und
   **Xinzhuang Gymnasium**". In German *Gymnasium* is a secondary
   school, not a sports hall; a German reader is misled about the
   venue （新莊體育館）. Should be „Sporthalle Xinzhuang" (the English
   proper name was carried over untranslated from the core gloss).
3. **P3 gloss + P8 note 30, incomplete idiom.** Printed: „1314 klingt
   wie **ein Leben zusammen**" (P3) / „1314 klingt wie ein Leben."
   (P8). For 一生一世 German needs „ein Leben **lang** zusammen" or
   „ein ganzes Leben zusammen"; as printed it is unidiomatic.
4. **P5 gloss, punctuation.** Printed: „zuerst den schließenden Ort**,**
   und früh gehen." No subordinate or zu-infinitive clause follows, so
   the comma before „und" is wrong; delete it.

## Ambiguities (evidence both ways; coordinator to adjudicate)

- **text.md page headings in English**: `## Page 1 — Front` …
  `## Page 8 — Test and keys` (8 headings, from
  `export_zhtw_textmd.py`, whose docstring cites a DE precedent for
  this format; the print/PDF layer is fully German). Against: this
  week's zh-cn-de text.md uses German headings （頭版 Titelseite …),
  and the brief requires the explanation layer fully in the reader
  language with no English residue. If headings count as explanation
  layer, they should be German (e.g. `## Seite 1 — Titelseite`).
- **P6 „Grundlohn" used for two distinct terms**: payslip gloss
  „Grundlohn plus feste Zulagen" （本薪） and name-change gloss „Aus
  Grundlohn wurde Mindestlohn" （基本工資→最低工資； core distinguishes
  "base" vs "basic wage"). Both renderings are individually defensible;
  together they blur a distinction the article itself teaches.
- **P2 metro gloss end time**: „31. Dez. 6 Uhr bis 1. Jan.
  Mitternacht" — „1. Jan. Mitternacht" can be read as 00:00 at the
  start of Jan 1; the stated 42 hours and the Chinese
  （1月1日晚上12點） fix it as the end of Jan 1. „bis 24 Uhr am 1. Jan."
  would be unambiguous. (Ambiguity inherited from core English
  "Jan 1 midnight".)

## Four SHA — all match builder/KIT exactly

- text `2026-w53-zh-tw-de.text.md` 49,652 B
  `2c22315b5516eaae88a0fa0b9cc1a42b03e0e9aec36888a7644ad31de4a46dfe` ✓
- print `Lucerna-VOL10-zh-tw-de.pdf` 1,201,241 B
  `44228fdcf46903f8ddb0afa436fbe77be87b4ddb58828813438a7693102cc0b9` ✓
- web `Lucerna-VOL10-zh-tw-de-web.pdf` 965,462 B
  `1bb25610ee956d583fc7cc65f4af7acdf518108621a07531ec9f96fa91fd9389` ✓
- `ABSTRACT.txt` 563 B
  `65e73efc10b40cc5bc89a5445651a4fda2c8851a2912bff1bc11f085162f9a11` ✓

## Freeze / fan-out gates (re-run by me)

- `freeze.py diff --strict-cjk`: added CJK = 18, exactly 德×9 + 語×9.
  Per page: P1 +4 （德/語 ×2: P1 subline + footer), P2–P8 +2 each
  (footer). My own multiset audit confirms the only new CJK-bearing
  strings are the furniture 「繁體中文正文　德語講解」 (9 occurrences:
  8 footers + P1 subline), replacing core 「英文講解」; the only removed
  CJK is that furniture （英/文） plus footer 第/版/共 (→ „Seite N von
  8"). No core article, stem, option or key CJK added, removed or
  altered. **The 18-char furniture exception is adjudicated acceptable,
  not a freeze breach** (reader-language name in target script, as
  core's 英文講解）. The tool's STRICT-CJK FAIL is solely this
  exception.
- `p8.py compare`: **CLEAN**, core 150 noted / edition 150 noted,
  missing=[] extra_count=0 uncertain=[] **keydiff=[]** — P8 note-set
  equality and all 150 keys identical to core.
- `occlusion_audit.py svg`: selftest OK, **0 flags**.
- `boxtitle_check.py .`: 46 titles, 0 DEFECT / 0 OBSERVE / 0 marginal.
- `spill_sweep.py .`: 0 SPILL (147 OBSERVE, furniture neighbours).
- `checks.py`: PASS — 8 golden quotes exactly 2×, **SIMP_ONLY_HITS []**
  (no Simplified-only characters), P4 dots and P6 bars exact.
- `style_check.py`: 8 pages, P8 min font 9.75 pt, badges 138, no badge
  mismatch; palette extras are the chart/moth set, same as core.
- PDFs: 8 pages, 1462.5×2025 pts both. `pdftotext -layout` print =
  web byte-identical, 104,077 B each (text layer present).
- `pdffonts`: print NotoSerifCJKtc / NotoSansCJKtc only (+ Newsreader,
  DejaVu, masthead); web LucernaNoto*TC subsets only. **No SC/JP face**
  in either PDF.

## Full-text / answer / fact checks

- All new (German) strings vs core (English) strings extracted per page
  and read line by line (464 added Latin strings): explanation layer
  fully German in print — glosses, bands, instruction labels
  (Lückentext/Zuordnen/Verstanden?/Rechnen/Grafik lesen), captions,
  footers „Seite N von 8", P8 notes „Notizen auf Deutsch". English
  residue scan: only proper names (Taipei 101, Ultimate Song Chart
  Awards, AsiaWorld-Expo, GSAT, TPBL, P. LEAGUE+) and finding 2;
  text.md headings see Ambiguities. No Chinese explanation residue
  beyond the frozen core and the 德語講解 furniture.
- Glossed terms occur in the body (article-level): P7 word lists
  倒數/跨年/連假/曙光， 散場/分流/學測/試場， 公眾假期/躉船/即場投票/收官 and
  answer-note terms 拼假/作客/主場/補報/諧音/海濱/戲院/休團 all present in
  the issue text (counts ≥2 each).
- 150 answers re-checked against stems/articles/charts; keys identical
  to core (p8 keydiff=[]), numbering 1–150 continuous, page order and
  badges as KIT (style_check badge audit clean). Arithmetic re-derived:
  10−3=7; 360 s=6 min; 999−360=639; 13 min 14 s=794 s; Dec 30→Jan 3=4;
  106 min=1 h 46 min; Dec 28→Jan 22=25; 30,900−29,500=1,400;
  30,900−20,008=10,892; Dec 31→Jan 3=3. Writing model 136 chars
  (120–180) as noted at Q150.
- Weekdays verified with `date -d` Asia/Taipei: 2026-12-25 Fri,
  12-27 Sun, 12-28 Mon, 12-30 Wed, 12-31 Thu, 2027-01-01 Fri,
  01-02 Sat, 01-03 Sun, 01-04 Mon, 01-05 Tue, 01-21 Thu, 01-22 Fri,
  01-24 Sun, 02-04 Thu, 02-10 Wed, 02-25 Thu, 03-27 Sat — all as
  printed in body and German glosses.
- TO-FILL: **24 markers**, exactly as core — per page P1×2, P2×2,
  P3×1, P4×13, P5×6 (PDF page count); dates 2027-01-01 ×8,
  2027-01-03 ×10, 2026-12-27 ×6 (split-node markers rejoined);
  nothing result-type pre-written.
- ABSTRACT.txt: German, single line, no ASCII double quote, real
  topics + A2–B2 + 150 Übungen + VOL.10 + dates.
- Outward content: no internal semantics in text.md (scan: SOP /
  proofread / occlusion / freeze / W53 / zh-tw / scratch / github all
  0; VOL.10 is the printed issue number); TO-FILL is the by-design
  marker only.
- 8 cards viewed page by page: no overflow, overlap, footer intrusion
  or clipped German furniture; captions match pictures and credit
  lines (sunrise file photo labelled non-Taiwan, c.1920 harbour archive
  photo, basketball archive photo, notes/books stock).

## Verdict

NOT FINAL — 4 findings above (all German explanation layer), plus
3 ambiguities for the coordinator. Fix, re-render whole issue, and a
fresh full independent round is required. Core layer, freeze exception,
P8 equality, geometry, fonts, TO-FILL and SHA are all clean.
