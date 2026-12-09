# FIX2-LOG — W51 zh-cn-ru (VOL.8), round-2 fix rebuild, 2026-12-08

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-cn-ru/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-zh-cn-ru-r2-dec08/`
Basis: independent proofread round 2 (`proofread-round2.md`, 2026-12-08 20:45 UTC) —
**NOT FINAL, 1 fixable defect (D1)**. No commit, no push (fix only).
Resume note: this agent is the resume fix agent dispatched after the runtime
restart drain (~22:03 UTC) killed the previous fix agent mid-wait for the
render lock. The previous agent's state was reused, not redone (see §1).

## §1 What was already on disk (verified, not re-applied)

- **Map fix already in place.** `content8.py:100–101` already read
  `"на {NCHARS} знака"` at both places (mtime 2026-12-08 20:48 UTC) — applied
  by the previous fix agent via count-verified literal replace
  (`scratch-fanout-zh-cn-ru-dec08/fix2/fix2_apply.py`, 2 replacements, 1 each).
  Verified by grep before any rebuild; **not re-applied blindly**.
- **SVGs already rebuilt** (20:49–20:51 UTC, `svg/p8-ceyan.svg` already
  contained `знака` ×2, `знаков` ×0). My own `run.py` re-run reproduced all
  8 SVGs **byte-identically** (sha256 check 8/8 OK) — deterministic build
  confirmed, no SVG delta between the two agents.
- **text.md + both PDFs still stale pre-fix** (text.md 20:09, PDFs 20:05/20:09).
  The previous agent's render driver waited for the shared render lock from
  ~21:5x and was killed by the restart drain at 22:03:09 UTC before ever
  claiming it (`scratch-fanout-zh-cn-ru-dec08/fix2/render-driver.out`,
  last line `Terminated`). Nothing it did needed undoing.

## §2 Defect (round-2 D1 — the only defect in the round)

Russian numeral agreement: numerals ending in 2/3/4 (except 12–14) govern the
genitive singular — 132 = сто тридцать два → **"132 знака"**, not "132 знаков".
The number itself is correct (the model essay is exactly 132 characters);
only the noun case was wrong. Two printed occurrences, one root cause:

1. P8, section F intro (`content8.py:100`, SVG `p8-ceyan.svg` y=487):
   `Письмо: единственного верного ответа нет. Вот образец на 132 знаков.`
2. P8, answer 150 note (`content8.py:101`, registry Q150 note, SVG y=2491):
   `150. ✓ Открытое задание — образец в разделе F (132 знаков).`

Fix location: `content8.py:100–101`, `{NCHARS} знаков` → `{NCHARS} знака`
in both f-strings. The map (`build_map.py` / `map.json` in the fan-out scratch)
was also patched by the previous agent so the map stays the source of truth
(`fix2/apply_map_to.py`, `build_map.py.prev` / `map.json.prev` preserved).

## §3 Rebuild (this agent)

1. `run.py` (tools venv) → rc=0, registry TOTAL 150 (A2 60 / B1 64 / B2 26;
   by page 10/18/18/18/18/18/12/38), **zero** `FLOW OVERFLOW` / `HEAD TOO WIDE` /
   `BOX TITLE TOO WIDE` warnings. All 8 SVGs byte-identical to the
   predecessor's rebuild (`run.log`, `svg-before.sha256`).
2. `export_text_fanout.py` → `2026-w51-zh-cn-ru.text.md` re-exported from the
   SVGs (never from the PDF). Diff vs the stale text.md: **exactly 2 lines
   changed** (lines 4874, 6462: `знаков` → `знака`); 58,269 → 58,265 B.
3. Render under the shared lock, waiter protocol only
   (`render_driver.sh` in this scratch: 5-sec foreground polling, atomic
   `mkdir` claim, trap release, releases only if `owner.txt` is still ours).
   Waited 22:10:39–22:36:08 UTC behind ko-ru → pt-it → pt-ko → zh-cn-pt →
   ko-pt → zh-cn-nl-fix → ko-ja (lock changed hands 6 times; never touched
   another holder's lock). Claimed 22:36:08Z, released 22:39:00Z.
   `render.py` rc=0 (cards + print PDF) → `tools/webpdf.py` rc=0 (web PDF).
4. New files (SHA-256):
   - Print PDF `Lucerna-VOL8.pdf` — 21,760,768 B — `acee20ce518c51502746402f3a6f7c4c4780409acebd00bb788875234f96a205`
   - Web PDF `Lucerna-VOL8.web.pdf` — 2,835,391 B — `aef11395c219eae332b9716b63ba9ccb713200bfefab8b2b1d9874ff1eb94371`
   - Text `2026-w51-zh-cn-ru.text.md` — 58,265 B — `a1be6a7fa6bc3dd8ee66d581e72f8ac7c51cf697b7b4f5b093a16e282e857036`
   - ABSTRACT `ABSTRACT.txt` — 902 B — `ec3b2903fafc4b97ea5b68d93b56eba113575e11e8565dcfe10c3cbac87682b5` (unchanged)
   - WEEKLY-KIT.md — updated §8 SHAs + §6 boxtitle/text-layer numbers (see §5); SHA in §4 below.
   - Both PDFs verified 8 pages (pypdf).

## §4 Gate results (all re-run on the rebuilt edition, logs in this scratch)

| Gate | Command / method | Result |
|---|---|---|
| Freeze baseline | `freeze.py baseline --build core-zh-cn` | rc=0, **8/8 SVGs byte-identical**; shipped core SVGs unchanged by the run (`freeze-baseline.log`) |
| Freeze diff | `freeze.py diff --strict-cjk` | rc=0, **added CJK 0** all 8 pages; added Latin 161 (all Russian explanation layer); removed per page identical to KIT (`freeze-diff.log`) |
| P8 compare | `p8.py compare --total 150` | rc=0, core 150 noted, edition 150 noted, **status CLEAN, missing=[], extra_count=0, keydiff=[]** (`p8-compare.log`) |
| Occlusion audit | `occlusion_audit.py svg/` | rc=0, **selftest OK** (all 6 planted classes fired, clean controls silent), **0 flags** (`occlusion.log`) |
| Boxtitle | `boxtitle_check.py` | rc=0, **87 titles, 894 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal** (`boxtitle.log`) |
| Spill sweep | `spill_sweep.py` | rc=0, **36 boxes, 175 candidates, 0 SPILL, 175 OBSERVE** (`spill.log`) — counts identical to the pre-fix run; the two changed strings are 1 char shorter, so no new spill is possible from this fix |
| Text layer | `pdftotext -layout` print vs web | **byte-identical, 102,041 B** both (was 102,045 B pre-fix; −4 B = the 2-char fix exactly) (`print.txt`, `web.txt`) |
| Three-way (a) | registry keys vs core registry | **150/150** (`three-way.log`) |
| Three-way (b) | registry vs printed keys, SVG column-aware parse (`three_way_b.py`) | **150/150**, missing=[]; Q150 printed `✓ Открытое задание`, registry note now `… (132 знака).` (`three-way-b.log`) |
| Three-way (b, pdf) | same check on `pdftotext -layout` output | 57/150 parsed — **known parser limitation** (4-column merge), same class as round-2's documented note; canonical `p8.py compare` keydiff=[] independently confirms 150/150 |
| Three-way (c) | key-in-article (first token, Complete-the-sentence) | only Q112 `中式DNA觉醒` absent from article prose — **standing adjudication, non-blocking** (see §6) |
| P8 metrics | from P8 SVG | min font **13.3 px = 9.98 pt** (same as core); true last baseline **2537.12** (same as core, inside the 2560 guide) (`p8-metrics.log`) |
| Abstract | `ABSTRACT.txt` | single line, 512 chars, no ASCII double quotes, has VOL.8 + 150 |
| Registry | `dump_reg.py` (this scratch) | 150 entries; notes containing `знаков`: **[]**; notes containing `знака`: **[150]**; keys equal core: True (`dump_reg.log`, `registry.json`) |
| Visual | P8 card crops at full resolution | spot 1 (F intro, y≈487): `…Вот образец на 132 знака.` clean, no overflow; spot 2 (Q150, y≈2491): `150. ✓ Открытое задание — образец в разделе F (132 знака).` single line, clean; Q112 note wraps to 2 lines ending `китайской ДНК.` as before (`qc-p8-spot1-glossline.png`, `qc-p8-spot2-q150.png`, `qc-p8-full-half.png`) |

**No new defects found.** The rebuild changed nothing except the two fixed
strings (text.md diff = 2 lines; PDF text-layer diff = −4 B; all gate counts
identical to the pre-fix run except boxtitle body lines 892→894, which round-2
already established as the correct final-render value).

## §5 KIT updates (same rebuild)

`WEEKLY-KIT.md` §8 rewritten with the new SHAs/sizes/render time
(22:37–22:38 UTC); §6 corrected: boxtitle body lines 892 → **894**
(round-2 O2: 892 was the builder's pre-final-run number), text-layer bytes
102,045 → **102,041**; §7 notes the FIX2 rebuild and that a round-2
re-proofread of the rebuilt edition is still to be dispatched.

WEEKLY-KIT.md SHA-256 (after these edits): `660379bce26247ddebe9ae2192368ab0268634e2ceffa566b98583ebb5e2cbbb` (11,182 B).

## §6 Standing adjudication applied (not re-litigated)

Q39 / Q111 / Q112 keys not derivable from article prose are NON-BLOCKING
observations, not defects (coordinator adjudication 2026-12-08, brief §7
standing rule). Q112 `中式DNA觉醒` is factually correct (round-2 §6 verified
it independently: 《咬文嚼字》 2026十大流行语 #10) and its key IS in the
printed issue in the P8 answer notes. Recorded as an observation only; it
does not affect the fix verdict.

## §7 Verdict

**FIX2 rebuild complete. Round-2 defect D1 fixed at the root
(`content8.py:100–101`), text.md + both PDFs rebuilt from the fixed map, all
gates re-run green, 0 new defects. The edition is ready for a round-2
re-proofread of the rebuilt files; this log does NOT itself certify FINAL.**
