# Independent proofread — round 2 — 2026-w51-en-fr

Independent proofreader (fresh agent, skeptical view). Full SOP §8 round on the
rendered product, after the en-core cascade (E1–E4). All builder/cascade claims
re-measured independently; nothing taken on trust. No edition file was edited.
Gate logs are in
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-en-fr-r2-dec07/`.
No render was performed (no render lock taken); the shipped PDFs/SVGs reproduce
exactly from the shipped sources in scratch, so re-rendering was unnecessary.

## 1. SHA / size verification — all 4 match the claimed SHAs exactly

Measured 2026-12-07 on the shipped files in
`production/2026-w51/2026-w51-en-fr/`:

| file | bytes | sha256 |
|---|---|---|
| `The-Lucerna-VOL8-en-fr.pdf` | 16,617,525 | `f2626d43e46cc74abc5fe25e60de65ae597575f11ac31c2efa919c35f71f8926` |
| `The-Lucerna-VOL8-en-fr.web.pdf` | 1,844,056 | `ee23efced2f1de4501dfe82dde0cd06ff68216f9a79910febbbfe7b6f2f55bb3` |
| `2026-w51-en-fr.text.md` | 52,734 | `96dc9fefba25651f35a6d4769929a45cfe0b677a5e4989114952feec498bdc30` |
| `ABSTRACT.txt` | 493 | `b0cf8e1852a5754e4f97c2bb47775cfe897e1bc98d51188c9e653a369cc38e1d` |

All 8 shipped SVG sha256s (first 16 chars) match the FIX-LOG claims exactly:
p1 `68d49bdf95560c3d`, p2 `96b3fb947916092b`, p3 `a7c78965e7756b09`,
p4 `a26144c4f49d3bf6`, p5 `b029ddd095d507ba`, p6 `09e3de671f62de7a`,
p7 `7881ce105878d9ed`, p8 `dc810ffb978f07f0`.

## 2. The four cascade fixes — each fresh-verified against new sources

### E1 — "three days" → "two days" ✓ FIXED AND CORRECT

Fresh sources (searched by me today, independent of the cascade agent's
citations): **Radio Times**, "Best films released in the UK this month:
December 2026" — Avengers: Doomsday "Release date: Wednesday 16 December in
cinemas"; Dune: Part Three "Release date: Friday 18 December in cinemas";
**ornapo.co.uk** (updated 26 Nov 2026) — "Avengers: Doomsday opens in the UK
on Wednesday 16 December, two days before Dune: Part Three on 18 December."
Dec 16 → Dec 18 = **two** days apart (`date -d`: Wed 2026-12-16, Fri 2026-12-18).

All five spots verified in the rendered product:
- `content34.py:17` lede: "open **two days apart**." ✓
- `content34.py:17` closing: "Two films, **two days** — and one very busy cinema." ✓
- `content7.py:52` golden sentence: "Two films, **two days** — and one very busy cinema." ✓
- `content7.py:69` Q102 stem: "“Two ___, **two days** — and one very busy cinema.”" ✓ (key "films" unchanged — registry Q102 confirmed)
- `ABSTRACT.txt`: "deux films à grand spectacle en **deux jours**" ✓
- "three days": **0×** across `content*.py` + `ABSTRACT.txt` + `text.md` + print/web text layers (raw and -layout). "trois jours": **0×**. "two days" 4× in the print layer (lede, closing, golden, Q102).

### E2 — Tongue in for Atkinson; Wood "already" out ✓ FIXED AND CORRECT

Fresh sources (searched by me today): **ICC**, "England confirm playing XI
for third Ashes Test" — "The visitors make one change to their side, with
**Gus Atkinson stepping aside for fellow fast bowler Josh Tongue**";
**TNT Sports** — "Josh Tongue replacing Gus Atkinson in the bowling attack" /
"fast bowler **Mark Wood ruled out for the rest of the series**";
**cricket.com.au** — "Josh Tongue comes into the side for Gus Atkinson";
**mrcricketuae** — "the tourists **have already lost the services of Mark
Wood** due to the recurrence of a left knee injury."

Verified in the rendered product (`content34.py:106`, P4, byte-identical to
core build 7): "England have made one change: **Josh Tongue comes in for Gus
Atkinson. Mark Wood is already out of the rest of the series with a knee
injury.**" Old sentence **0×** in sources + text layers. No exercise key/stem
mentions Tongue / Wood / Atkinson (registry scan: 0 entries).

### E3 — "under lights" → daylight, red ball ✓ FIXED AND CORRECT

Fresh sources (searched by me today): **Cricket Australia match preview**
— third Test Dec 17–21, "first ball 10am local time (10.30am AEDT)";
sessions 10am–12noon, 12.40–2.40pm, 3–5pm — all daylight. "Eight of
Australia's past ten Tests in Adelaide have been played with a pink ball.
**This Ashes bout will be only the third time since 2015 that a red
Kookaburra will be employed at the ground.**" **ECB** fixtures — "a
**day-night Test at the Gabba in Brisbane (4–8 December)** before the third
Test at the Adelaide Oval (17–21 December)"; only the 2nd Test is marked
"(Day/Night Test)".

Verified in the rendered product (`content34.py:117`, P4 WHY ADELAIDE? box,
byte-identical to core build 7): "The third Test is played **in daylight,
with a red ball — and the first session, in the Adelaide heat, is the hardest
time to bat.**" "under lights" / "evening session is the hardest": **0×**
across all sources + text layers. (The remaining "daylight" on P2 — "eight
hours of daylight" — is a different, pre-existing use.)

### E4 — "double" → "more than double" ✓ FIXED AND CORRECT

Fresh source (searched by me today): **Meta's own one-year compliance
update** (about.fb.com, 6 Dec 2026) — total **1,536,000** accounts
(1,059,000 Instagram + 477,000 Facebook) as of 30 Nov 2026; "a significant
increase on the **more than 750,000** reported in our August 2026 update,
which covered removals up to 30 June 2026." Arithmetic: 1,536,000 / 750,000 =
**2.048** — not exactly double (2 × 750,000 = 1,500,000). "More than double"
is the correct wording.

Verified in the rendered product (`content56.py:17`, P5, byte-identical to
core build 7): "That is **more than double the 750,000** it reported at the
end of June." "That is double the 750": **0×**. Q65's "750,000 accounts"
distractor unchanged; P5 MCQ keys use the number, not the word "double".

## 3. Rebuild in scratch — reproduced byte-identically

Copied the edition sources to scratch, ran `run.py` (RC=0, no FLOW OVERFLOW /
HEAD TOO WIDE / BOX TITLE TOO WIDE), `dump_reg.py` (RC=0). Registry: TOTAL
150; by page 10/17/18/18/18/18/12/39; levels A2 58 / B1 68 / B2 24 — all as
claimed. Flow ends match the cascade claims (P3-main 1694, P4-main 1375,
P5-main 1375, P7-main 1919, P8-keys 2532).

- All 8 rebuilt SVGs sha256-identical to the shipped SVGs.
- Freeze baseline on core-en: 8/8 SVGs byte-identical; core SVG hashes match
  the core build-7 hashes (p1 `acccbe43cd6b86d7` … p8 `0bc48d9d6937eb42`).
  Core integrity intact (shipped core SVGs unchanged by the run).
- Note: `dump_reg.py` writes its registry JSON to a hardcoded scratch path
  (`scratch-fanout-en-fr-dec07/registry.json`); my run overwrote that scratch
  file with identical content from identical sources. No edition file touched.

## 4. Gates — all re-run independently, all green

| gate | result |
|---|---|
| freeze diff (core-en vs fr) | added CJK 9, all U+3000 (2,1,1,1,1,1,1,1 per page); added Latin 261; removed 206 strings — every one audited: furniture, glosses, instructions, Readers' Corner, P8 re-wrap fragments. No article text, headline, stem or key removed. SVG palette identical to core. |
| p8 extract | core 74/150, fr 74/150, identical noted sets |
| p8 compare | CLEAN — missing=[], extra=0, keydiff=[150] only (translated writing label) |
| occlusion audit | selftest OK (all 6 planted classes fired), **0 flags** on the real pages; core 0 flags; NEW vs core 0 |
| boxtitle check | 22 titles, 193 body lines, **0 DEFECT**, 0 OBSERVE, 0 marginal |
| spill sweep | 36 boxes, 153 candidates, **0 SPILL** (153 OBSERVE, all adjacent-column text, same pattern as core; the one new candidate vs build 3 is the E2 re-wrap, still OBSERVE) |
| checks.py | N/A — no such script exists in `tools/` or in the edition dir (same as core build 7). Coverage is freeze + p8 + occlusion + boxtitle + spill + registry + print/web text identity + three-way + card views. |
| print vs web pdftotext | byte-identical, raw 47,106 B and layout 102,325 B |
| pages / size | 8 pages, 1462.5 × 2025 pts; web PDF 1,844,056 B (< 7 MB) |
| font minima | whole-doc 11.25 pt (min SVG font-size 15.0 units = 11.25 pt); P8 answers zone 11.25 pt |

## 5. Three-way key check (independent method)

- (a) Registry keys vs true core registry (`scratch-core-en-dec07/registry.json`,
  core build 7): all **150/150 keys identical**. The 115 note differences are
  French translations of the notes only — expected explanation layer. Q102
  key "films" unchanged; Q150 is the only key-label difference (translated
  writing label), as expected.
- (b) Printed keys parsed from the fr P8 SVG: **150/150 present.** 122 match
  the strict "N. key" pattern; the other 28 (rewrite keys 16–19, 42–45, 60–62,
  78–81, error-clinic corrected forms 108–111, paraphrase/rewrite keys
  133–134, 136–140) were verified present as full key text in the answers
  zone — the strict pattern fails only because those keys wrap across text
  nodes. Same method finds 150/150 in the core P8 SVG.
- (c) Key-in-text: **150/150 keys verbatim in `2026-w51-en-fr.text.md`.**

## 6. Edition-vs-core text diff — no target-text difference

`diff core-en text.md vs fr text.md`: 203 removed / 205 added lines. All 203
removed lines are English explanation layer / furniture / answer notes; all
205 added lines read in full and are the French equivalents (glosses,
instructions, exercise type labels, registry notes). Target-language article
text is byte-identical to core build 7. No removed line contains any of the
four fixed facts ("three days", Tongue/Wood/Atkinson, "under lights",
"double the 750") — the fixes are present in both.

## 7. P8 keys — last baseline measured on the rendered card

Last answers-zone baseline in `svg/p8-test.svg`: **y = 2558.78** (cascade
claimed 2558.8). That is 1.22 units inside the 2560 guide; the footer rule is
at y = 2596 (37.2 units clear), footer text at y = 2624. Visually confirmed
on the P8 bottom crop: the answers zone ends cleanly above the footer rule.
(The flow cursor says 2532 — it understates the rendered baseline by ~27
units; the rendered measurement is the one that counts, and it passes.)

## 8. Visual check — all 8 cards viewed

`cards/p1-front.png` … `p8-test.png` viewed in full. No overflow, overlap,
cut-off, footer intrusion or stray fragments on any page.
- P1: clean; TO-FILL T1/T2 boxed; Word of the Week last French line clean.
- P2: clean; the section-B instruction splitting across columns is identical
  in the core at the same coordinates — a shared layout trait, not a defect.
- P3: "open two days apart" twice, TO-FILL T3 boxed, clean.
- P4: new E2 sentence and daylight E3 box both visible and clean; TO-FILL
  T4/T5 boxed.
- P5: "more than double the 750,000" visible and clean.
- P6: TO-FILL T6 boxed, clean.
- P7: golden sentence and Q102 with "two days" visible; Readers' Corner
  (VOL.7 promise, no letters arrived, promise kept open, editor's example
  letter + disclosure) in French framing, no invented reader letter, no
  name/city.
- P8: answers zone ends cleanly above the footer rule; Q150 French label
  visible in full.

## 9. Checklist

- TO-FILL ×6, verbatim, boxed, unfilled: T1, T2 (P1), T3 (P3), T4, T5 (P4),
  T6 (P6) — all six present in the shipped SVGs and the print text layer.
  No winner/result/decision is stated as fact anywhere in the edition. (The
  Ashes 3rd Test has since been played — Australia retained by 82 runs — but
  the edition was built at press time and correctly leaves the result
  TO-FILL; correct handling, not a defect.)
- Ex. 71 key `accounts` unchanged (registry + `text.md`).
- F1 `verbee`: 0 occurrences in the shipped SVGs and PDF text. F2 `le Ashes`:
  0 occurrences in the shipped SVGs and PDF text.
- No international politics (no wars / geopolitics / foreign affairs).
  Content is UK/Australia domestic sport, business, culture.
- No internal labels on reader-facing pages: no `2026-w51` / `w51` as visible
  text in the PDF text; the `cover` hits in the print text are the English
  word "covers" in article text. No week numbers or internal codes on any page.
- ABSTRACT.txt is French, a single line, practice framing ("150 exercices
  d'anglais A2–B2 avec explications en français, pour apprendre l'anglais en
  lisant l'actualité"), no ASCII double quotes, VOL.8, correct dates
  (14–20 décembre 2026).
- French explanation layer: read in full (all 205 added `text.md` lines +
  all freeze-diff added strings). No French grammar errors found (articles,
  agreement, verb forms all correct, e.g. "un nul suffit à l'Australie pour
  garder les Ashes", "trois treble 20 = 180, la visite parfaite",
  "dis-le avec tes mots").
- Dates re-verified with `date -d` (Europe/London): Dec 16 Wed, Dec 17 Thu,
  Dec 18 Fri, Dec 19 Sat, Dec 21 Mon, Dec 10 Thu, Dec 6 Sun, Dec 7 Mon,
  Dec 13 Sun — all match the edition.

## 10. Facts — re-checked against fresh sources (E1–E4 above)

The four cascade fixes were re-verified against fresh web sources searched
by me today (Radio Times / ornapo for E1; ICC / TNT Sports / cricket.com.au
for E2; Cricket Australia preview / ECB fixtures for E3; Meta's own
about.fb.com update for E4). The rest of the fact base was verified in round
1 and core round 4, and nothing in this build changed it except the four
items above.

## 11. Observations (non-blocking, not counted as issues)

- **P8 section C, `content8.py:61` (carried from round 1):** "On Monday,
  December 7, his class is reading about the verdict. … Then Tom opens the
  second story: 'On Thursday, the Ashes start.'" Read strictly on Dec 7,
  "Thursday" is Dec 10, but the third Test starts Thu Dec 17. Adjudicated
  as an observation, not an issue: "the second story" anchors the line to
  the P4 Ashes story, which dates the Test to Thursday, December 17, and no
  question tests the line. It also lives verbatim in core build 7, so it
  cannot be changed in this fan-out without diverging from the core; any
  clarification belongs in the core, not here.
- **"Fifty thousand fans are expected at Adelaide Oval"** (P4): could not be
  independently confirmed from live sources; capacity ~53,500 makes it
  plausible as a press-time expectation. Noted as unverified, not an issue
  (same as round 1).

**Verdict: FINAL — 0 issues.**
