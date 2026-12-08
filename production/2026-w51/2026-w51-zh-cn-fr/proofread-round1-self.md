# Proofread round 1 — self — 2026-w51-zh-cn-fr (2026-12-08)

Self proofread by the builder (round 1 self). This is NOT a FINAL
certification. The independent proofreader is dispatched separately by
the coordinator; their round is the one that can certify FINAL.

## What was checked

- All 8 rendered cards viewed in full (P1 twice — before and after
  the F3 press-time fix; P2–P8 once each): overflow, overlap,
  truncation, orphan lines, wrong image, footer intrusion.
- P7 attribution checked line by line inside the column, tight
  against each quote (clinic notes + sentence frame + phrases with
  (p. N) refs + reader letter + VOL.9 teaser).
- All 8 P1–P8 keys flows checked against the core: 150 keys present,
  registry compare CLEAN, `p8.py extract` 150/150.
- French calendar/date rows verified against `date -d`
  (Asia/Shanghai): Dec 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri,
  19 Sat, 20 Sun, 2026; Dec 31 Thu.
- All gates re-run on the final build (see WEEKLY-KIT.md).

## Per-page findings

- **P1:** masthead, badge (`法语讲解`), headline, `À la une`,
  calendar box, `Chiffres de la semaine`, `Essaie tout de suite`
  (Q1–6), `Quiz éclair` (Q7–10), cinema photo + caption, `Brèves`.
  Press-time para now 4 lines, ends inside its box (F3 fixed and
  re-verified visually). No defects.
- **P2:** `Vie quotidienne`, feature, notes box, `Et toi?` tu-form,
  word cards, Q11–28. No defects.
- **P3:** `Culture`, TO-FILL box with `Ne rien inventer.`, Q29–46.
  No defects.
- **P4:** `Sport`; luge photo right-edge crop (Vancouver banner) is
  core-identical geometry (x=1439.5 y=200, 422.5×160) — not a defect.
  P4 TO-FILL correctly omits `Ne rien inventer.` per the core.
  CBA schedule + `Calendrier de la CBA (heure de Beijing)`, Q47–64.
  No defects.
- **P5:** `Jeunesse`, TO-FILL, Q65–82. No defects.
- **P6:** `Lecture approfondie`, chart bars + caption (bar widths
  verified by `checks.py`), Q83–100. No defects.
- **P7:** heads fit (`Mots neufs` 382.6 px, `Instantané` 401.0 px);
  clinic notes tight against quotes (4 entries, French notes
  correct); reader letter is the editor example + disclosure
  (`Note de la rédaction: pas de vraies lettres au 7 décembre.
  Reporté à VOL.9, pas annulé.`); all 8 phrases with glosses +
  (p. N) refs; VOL.9 teaser correct. No defects.
- **P8:** heads, bands, keys header, right note, all 150 keys, F
  section `Modèle:` + 132-char model. Q115 key wraps to 2 lines
  (see below). No defects.

## Non-blocking observations (recorded, not defects)

1. **6 wrapped key paras** in the P8 keys flow vs the core's 3
   (Q21, Q38, Q59, Q60, Q108, Q115). Multi-line keys are the
   designed behaviour (split=False paras); the flow fits with a
   38 px margin (max keys-column bottom 2554.7 < 2560). Q115 was
   left wrapping deliberately — see FIX-LOG F2.
2. **P4 luge photo crop** — core-identical, see P4 above.
3. **P7 clinic / phrases:** French glosses read naturally; the
   `Notes｜` prefix and pinyin are untouched; no English furniture
   strings remain (freeze-diff scan: 0 leftovers).

## Conclusion

**CLEAN.** No issues found in this self round. Three issues were
found and fixed during the build (F1 heads too wide, F2 keys
overflow, F3 P1 spill) — all recorded in FIX-LOG.md with
measurements. All gates green on the final build.

TO-FILL ×3 remain open for the coordinator (P3 Star Awards, P4
PMGC/PGC champions, P5 post-exam reactions) — nothing invented.
