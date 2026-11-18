# WEEKLY-KIT — A Lucerna VOL.5 · PT fan-out, reader FR · 2026-W48

Edition: `2026-w48-pt-fr` (target pt, reader native fr).
Issue week: Mon 2026-11-23 – Sun 2026-11-29. VOL.5.
Core: `production/2026-w48/core-pt/` (formally final; independent
proofread round 2 concluded one full round with zero problems).
Target-language text, numbers, facts and answer keys are FROZEN from
the core — only the explanation layer is rewritten in French.
Build: `hidden_files/w48/scratch-fanout-pt/` (transform.py +
tables_fr.py + furniture.py + make_gates.py, W47 PT fan-out machinery).

## Deliverables (built + rendered 2026-11-16/17; fix round 2 re-rendered 2026-11-17 ~10:03 UTC — see §9 fix round 2)

- Print PDF: `A-Lucerna-VOL5.pdf`, 13,539,591 bytes, 8 pages,
  sha256 `a11202a69423b5f1153b5b169d30ec21731fa286dc93ee9c5a7623a89a91525f`.
- Web PDF: `2026-w48-pt-fr.web.pdf`, 1,118,734 bytes, 8 pages,
  46,769 text bytes, sha256 `ec8c0b97c30f7ba2b6bdd42104260dcf36a734aba640eda07d8dcd932f82264f`.
- Text: `2026-w48-pt-fr.text.md`, 37,054 bytes, 536 lines,
  sha256 `4414a2fac945b144b11177f881b89b804aa3b45cd8ec6a9ea967eacdfc344551`
  (unchanged by fix round 2 — the two D sentences are not in text.md).
- Cards: `cards/` p1–p8 PNG, 1950×2700.
- ABSTRACT.txt: French one-liner, no ASCII double quotes.
- SUPERSEDED fix round 2026-11-17 ~08:10 UTC: print 13,539,581 bytes
  sha256 `034c9d097268e8c5d5b8c72c29d02d0b6cfc3b06914a12b715918b038173662e`;
  web 1,118,726 bytes sha256
  `6879cc28d232162babfe45a3ef2c057de88636381cc57e69935bfcf61a451183`;
  text.md 37,054 bytes sha256 `4414a2fac945b144b11177f881b89b804aa3b45cd8ec6a9ea967eacdfc344551`.

## Gate records (all measured 2026-11-16, rebuilt edition)

- `transform.py`: CJK 0 in all build sources.
- `run.py`: exit 0, TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE
  (head_check.py PASS, 0 defects).
- `gates.py`: **16/16 PASS**, FAILURES: none.
- `boxtitle_check.py` (standing gate): **0 DEFECT, 0 OBSERVE**
  (26 titles, 263 body lines).
- `occlusion_audit.py`: selftest OK, **0 flags** (after the P7 fix
  below; first run had 2 flags, both COVER on P7).
- `p8.py extract --total 150`: noted set = **150 of 150**.
  `p8.py compare` vs core: **CLEAN**, missing=[] extra=0,
  keydiff=[137, 138] — the E translation answers, verified:
  137 "Le vendredi 27 novembre, c'est le Black Friday. — Voir la
  une de la page 1"; 138 "Le Brésil a perdu 2–3 contre le Japon. —
  perder para = perdre contre".
- `freeze.py baseline`: **8/8 SVGs byte-identical**; core integrity OK.
- `textmd.py`: 536 lines, remaining CJK 0, changed 51 of 536,
  question numbers 1–150 present, missing [].
- `check_final.py`: pages print=8 web=8, words print=8619 web=8619,
  **multiset-diff 0**; P8 answer-region min size **9.75pt**
  (185 spans, 1,609 words) — meets the ≥ 9.75pt floor.
- §1.1 scan: paper #fbfaf6 ×8 (1 per page); gold/brick-red/
  near-black 0; "double" 0; badge colours all three present
  (A2 #5c6e30 ×45 / B1 #46581f ×500 / B2 #37402f ×37); VOL.5 ×9,
  VOL.4 ×2 (both inside the P7 disclosure, allowed); fullwidth-space
  U+3000 ×122. The 3 CJK chars in the SVGs are the moth logo's
  `<title>Lucerna 三色蛾</title>` metadata on P1 — inherited from the
  core (core P1 has the identical title), not rendered text.
- SVG-text scan: CJK 0 (1 line = moth logo title only), no US-order
  dates, no colon-no-space, no double spaces, no English residue.
- Render: lock acquired on try 23 of the wait round (00:19:22 UTC
  2026-11-17, **1,140 MB available** — new ≥500 MB gate, coordinator
  rule 2026-11-16 22:21 UTC); render.py rc 0 at 00:19:45; lock
  released 00:19:45 immediately after render via the two-step release
  (rm owner.txt, then rmdir — verified: lock dir gone). webpdf rc 0
  at 00:20:04. (Wait history: the lock was held by zh-tw-fix2 from
  23:28 UTC, which waited for ≥1200 MB under the OLD gate and timed
  out after 30 iterations (~00:03); then ko-fanout-proof (freeze
  repro, 00:03–00:12), zh-cn-it (00:12–00:17) and es-fanout
  (00:17–00:19) in quick succession — the lock churns fast.)
- Visual inspection of all 8 cards (rendered pages, 2026-11-17
  ~00:21 UTC): no overflow, no collision, no missing image, no CJK
  residue. P1 numbers-box title "Chiffres" inside its cream box;
  NESTA "Dans ce numéro" fits; POUCAS "EN BREF" fits; P7 "Erreurs"
  fits; P7 quotes all clear of the preview box (last translation
  baseline 2349.2, ~55 units clear); P2 day-box labels clear of the
  Atenção note; P7 letters box shows the shortened label + FR
  disclosure verbatim; P8 answer key dense but complete, model text
  note (99 mots) + stadium photo present.
- 150 keys checked one by one from the P8 SVG
  (`scratch-fanout-pt/fr/p8-keys-fr.txt`); full `.text.md` read
  (536 lines) — zero problems.

### Gate records — fix round 2026-11-17 (D1, see §9)
- `run.py`: exit 0, TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE
  (head_check.py PASS, 0 defects).
- `gates.py`: **16/16 PASS**, FAILURES: none (gold quotes still 2×).
- `freeze.py baseline`: **8/8 SVGs byte-identical**.
- `p8.py extract`: **150/150**; `p8.py compare` vs core: **CLEAN**,
  missing=[] extra=0, keydiff=[137, 138] (expected).
- `occlusion_audit.py`: selftest OK, **0 flags**.
- `boxtitle_check.py`: **0 DEFECT, 0 OBSERVE** (26 titles, 263 body lines).
- `check_final.py`: pages print=8 web=8, words print=8620 web=8620
  (was 8619, +1 from "est paru"), **multiset-diff 0**; P8 min
  **9.75pt** (185 spans, 1,609 words).
- `pdftotext`: raw 46,767/46,767 bytes, layout 107,738/107,738 bytes,
  diff 0 lines. "Le corrigé officiel est paru le mercredi 18." 1× in
  print + 1× in web; the 4 remaining "paraît le mercredi 18" hits are
  exercise items (115.B, 2.quarta, 8.B, 65.B), deliberately unchanged
  (P7-only D1 scope).
- Render: lock grabbed by tight 5 s foreground polling at 08:09:11 UTC
  (1,182 MB available; the 2 min poll loop had timed out after 60 min
  without catching a free window — lock churning fast, ~2 min holds);
  render.py rc 0 at 08:09:32; webpdf rc 0 at 08:09:47; lock released
  08:09:56 (rm owner.txt, then rmdir — verified: lock dir gone).
- Visual (contact sheet + P7 lower-half crop, 2026-11-17 ~08:11 UTC):
  all 8 pages clean, no overflow/collision/missing image. P7 quote 2
  reads "Le corrigé officiel est paru le mercredi 18. (Página 1)"
  (past tense); readers' corner box complete; footer "Page 7 sur 8".

### Gate records — fix round 2 2026-11-17 (D1+D2, see §9)
- `run.py`: exit 0, TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE
  (head_check.py PASS, 0 defects).
- `gates.py`: **16/16 PASS**, FAILURES: none (gold quotes still 2×).
- `freeze.py baseline`: **8/8 SVGs byte-identical**; direct sha256
  re-run check also 8/8 stable.
- `p8.py extract`: **150/150**; `p8.py compare` vs core: **CLEAN**,
  missing=[] extra=0, keydiff=[137, 138] (expected).
- `occlusion_audit.py`: selftest OK, **0 flags**.
- `boxtitle_check.py`: **0 DEFECT, 0 OBSERVE** (26 titles, 263 body lines).
- `check_final.py`: pages print=8 web=8, words print=8622 web=8622
  (was 8620, +2 — "est paru" is 2 words vs "paraît" 1, ×2 lines),
  **multiset-diff 0**; P8 min **9.75pt** (185 spans, 1,611 words).
- `pdftotext`: raw 46,769/46,769 bytes, layout 107,738/107,738 bytes,
  diff 0 lines. P8 key lines in print + web text layers: "84. B — Le
  corrigé officiel est paru le 3e jour ouvré" 1× each, "115. B — Le
  corrigé officiel est paru le mercredi 18 novembre" 1× each; old
  "paraît le 3e jour ouvré" 0×, old "115. B … paraît" 0×. The remaining
  "paraît le mercredi 18 novembre" hits are the legal exercise items
  (2.quarta, 8.B, 65.B — stems present-tense "sai"). P7 gold quote 2
  still past tense ("est paru le mercredi 18") 1× in print + web p. 7.
  Sorted-line diff vs the fix-round build: exactly the 2 intended key
  lines changed, nothing else. text.md NOT re-exported (D sentences
  not in text.md; SHA unchanged).
- Render: lock grabbed by tight 5 s foreground polling at 10:02:26 UTC
  (1,215 MB available, ≥500 MB gate; one ~6 min window, lock cycled
  fanout-zh-tw-rebuild-de → fanout-es-fix); render.py rc 0; webpdf rc 0
  (absolute tools path); lock released immediately after webpdf (rm
  owner.txt, then rmdir — verified: lock dir gone).
- Visual (contact sheet + P7 lower-half crop, 2026-11-17 ~10:04 UTC):
  all 8 pages clean, no overflow/collision/missing image. P7 quote 2
  reads "Le corrigé officiel est paru le mercredi 18. (Página 1)"
  (past tense); readers' corner box complete; footer "Page 7 sur 8".

## §9 — Build fixes (all layout-driven, meaning-preserving)

### Fix round 2 2026-11-17 (independent proofread round 2, PROOF-REPORT.md D1+D2)
- **D1 (Q84.B tense):** `content56.py:202` + tables OVR
  `官方答案在第 3 个工作日公布`: "Le corrigé officiel paraît le 3e jour
  ouvré" → "**est paru** le 3e jour ouvré" (the Portuguese stem is past
  tense "saiu").
- **D2 (Q115.B tense):** `content8.py:20` + tables OVR
  `官方答案 11 月 18 日周三公布`: "Le corrigé officiel paraît le mercredi
  18 novembre" → "**est paru** le mercredi 18 novembre" (same sentence
  as P7 gold quote 2, already past tense — P8 must match). Both edits
  applied to the edition tables file and the scratch tables file.
  text.md untouched (neither sentence occurs in it). NOT changed (ruled
  legal): Q2/Q8/Q65 (stems themselves present-tense "sai"), the
  2027-01-18 items, and the "(" no-space artifact (13 places, deferred
  to a post-family unified re-export; textmd.py not touched). Gates
  re-run after the fix: run.py TOTAL 150 / 0 warnings, gates.py 16/16,
  freeze 8/8, p8 150/150 + compare CLEAN keydiff=[137, 138], occlusion
  0 flags, boxtitle 0 DEFECT, check_final 8/8 + multiset-diff 0 + P8 min
  9.75pt, pdftotext print/web identical. Work log:
  `hidden_files/w48/scratch-fanout-pt-fix2/FIX-LOG.md`.

### Fix round 2026-11-17 (independent proofread, PROOF-REPORT.md D1)
- **D1 (P7 gold quote 2 tense):** `content7.py:121` + tables OVR
  `官方答案周三 18 日公布。`: "Le corrigé officiel paraît le mercredi
  18." → "**est paru** le mercredi 18." (past tense — gabarito
  published Wed 18 Nov). text.md line 437 same change. Gates re-run
  after the fix: run.py TOTAL 150 / 0 warnings, gates.py 16/16 (quotes
  still 2×), freeze 8/8, p8 150/150 + compare CLEAN keydiff=[137, 138],
  occlusion 0 flags, check_final 8/8 + multiset-diff 0 + P8 min 9.75pt,
  pdftotext print/web identical. Work log:
  `hidden_files/w48/scratch-fanout-pt-fix/FIX-LOG.md`. (Exercise-option
  strings "…paraît le mercredi 18 novembre" in Q115.B/Q2.quarta/Q8.B/
  Q65.B deliberately unchanged — P7-only D1 scope; see FIX-LOG §1.)

Shared mechanism (transform.py, carries to the other 9 languages):
- Step 5b head-fit: any `f.head` whose advance exceeds CW steps
  down by 2 until it fits (floor 20).
- Step 5c box-title fit: numbers box takes the per-language proven
  `tsize` from furniture.py (W47 values; fr 20); every other
  `f.box` title steps `tsize` down from 23 until its advance fits
  the box (CW − 18); the three `p.text` section titles (NESTA
  EDIÇÃO / EM POUCAS PALAVRAS / ERROS COMUNS) step down until the
  advance fits with a 12-unit margin (W47 precedents).
- Fullwidth-colon spacing: `：` → `': '` in the shared Latin
  punctuation map (verified 0 occurrences of `:` followed directly
  by a letter, clock times excepted).

French tables (gen_tables_fr.py → tables_fr.py, SEG 274 / OVR 154):
- Base: W47 pt-fr edition-dir tables_fr.py verbatim + W48 NEW_SEG
  (52) + NEW_OVR (89 + 15 verb-note OVRs). No SEG/OVR OVERRIDE
  collisions with the W47 base.
- 5 en NEW_OVRs deliberately SKIPPED — already correct in the W47
  fr base as SEG (French day-month order): "黑五在 11 月 27 日",
  "巴西杯决赛在 12 月 6 日", "决赛在 12 月 6 日",
  "高考分 8 日和 15 日两个周日", "周末和假日不计入工作日".
- Verb-note OVRs (15): SEG composition would produce malformed
  "ele forme" without commas/hyphens; e.g. "vencer, passé, forme
  ele : venceu" (W47 fr comma style).
- "博卡青年" via OVR "Boca Juniors" (W47 SEG "青年" → "Jeunesse"
  would corrupt it); "官方答案由 Inep 公布" OVR; "等待结束了。"
  OVR "L'attente est terminée."; bare "官方答案" deliberately NOT
  a SEG — all 10 occurrences covered by whole-literal OVRs.

P7 occlusion fix (same defect class as de):
- First run: 2 COVER flags on P7 — the last two quote translations
  ("Noël arrive avec la lumière." and "Comparez les prix, gardez la
  publicité, achetez tranquillement.") at baseline 2407.2, 3.2 units
  below the preview-box top (2404), 42% of ink covered.
- Root cause: the P7 letters box was too tall in French — the label
  was 4 lines (the last line a lone "!"), disc ended 2002.4, P7 col3
  ended 2014.5.
- Fix at source: LABEL.fr shortened 4→2 lines ("Exemple de la
  rédaction — pas une vraie lettre. Envoyez vos lettres à la
  rédaction !"; first sentence unchanged so furniture
  `label_nospace` is unchanged; the "see them next issue" promise
  stays in the disclosure). disc-label.json LABEL.fr updated to
  match exactly. Furniture.py NOT changed.
- Rebuilt from a fresh core copy; occlusion re-run 0 flags. Geometry
  verified from the P7 SVG: label 2 lines, disc ends 1945.6, P7
  col3 ends 1956.5, FRASES head 1996.5, last translations at
  baseline 2349.2 (~55 units clear of the box).
- LESSON (same class as boxtitle): gates.py "P7 quotes clear of
  preview box" PASSED even before the fix — it measures quote
  baselines, not translation baselines, so it is blind to this.
  occlusion_audit is the real gate for P7 quote/preview-box
  clearance. Long languages may need the same kind of
  meaning-preserving shortening.

Resulting title sizes (all verified in the render): numbers box
"Chiffres" tsize=20; NESTA "Dans ce numéro" 24pt; POUCAS "EN BREF"
22pt; P7 "Erreurs" 22pt.

## Accepted findings (not defects)

- Option flow wrapping is not a defect (whole-week ruling).
- No first-character drop cap is not a defect (whole-week ruling).
- P8 question font follows the core value, do not "align" it
  (whole-week ruling).
- Text.md §P7 header "A2 · A black friday" (lowercase) is verbatim
  from the core text.md — not a defect.
- P6 head gloss joins follow the core's text.md format.
- Text.md Q139 uses "sortent" (furniture textmd_extra) while P8
  Q139 uses "paraissent" (W47 fr precedent) — same class as de's
  "individuellen"/"persönlichen" split; both correct French.
- French dates are day-month order ("le 27 novembre") — no US-order
  trap for fr.

## Reproduction

```sh
cd ~/workspace/weekly-git/production/2026-w48/2026-w48-pt-fr
~/workspace/weekly-git/tools/venv/bin/python transform.py "$PWD" fr
~/workspace/weekly-git/tools/venv/bin/python make_gates.py "$PWD" fr
~/workspace/weekly-git/tools/venv/bin/python run.py          # TOTAL 150
~/workspace/weekly-git/tools/venv/bin/python gates.py         # expect 16/16
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/head_check.py <run.log>
cd ~/workspace/weekly-git && tools/venv/bin/python tools/boxtitle_check.py production/2026-w48/2026-w48-pt-fr
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w48/2026-w48-pt-fr/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w48/core-pt/svg/p8-avaliacao.svg --edition-p8 production/2026-w48/2026-w48-pt-fr/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w48/2026-w48-pt-fr/svg
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w48/2026-w48-pt-fr --core-svg production/2026-w48/2026-w48-pt-fr/svg --out <scratch>/fr/freeze-fr
# render (lock + ≥500 MB available first — see scratch-fanout-pt/fr/wait_render_fr.sh):
cd production/2026-w48/2026-w48-pt-fr && ~/workspace/weekly-git/tools/venv/bin/python render.py
~/workspace/weekly-git/tools/venv/bin/python tools/webpdf.py svg 2026-w48-pt-fr.web.pdf
```
