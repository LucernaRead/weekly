# Proofread round 1 (independent) — 2026-w51-ko-en, KDCA flu-date fix

Proofreader: independent subagent (round 1 for this fix), 2026-12-11 ~12:09–12:40 EST.
Scope: verify FIX3 (KDCA week-48 dates, one string in `content12.py:172`)
independently — every gate re-run from scratch, nothing taken from
FIX3-LOG.md (read last, after findings were formed). No edition file
edited, nothing committed/pushed, weekly-direct untouched, core-ko untouched.

Verdict: FINAL — 0 issues.

## 1. The fix itself — independently verified against fresh sources

- `date -d` (Asia/Seoul, run by me): 2026-11-22 Sunday, 2026-11-28
  Saturday; 2026-11-23 Monday, 2026-11-29 Sunday; week 47 = Nov 15 (Sun)
  – Nov 21 (Sat). KDCA weeks run Sunday–Saturday, so week 48 =
  Nov 22–28 and the shipped "11월 23~29일" was the ISO Mon–Sun week.
- Fresh external sources (searched 2026-12-11):
  - KDCA press release (kdca.go.kr): "49주(11.29.~12.5.)" ILI 54.1, with
    the 8-week series "48주 48.2명" — week 49 starts Nov 29, so week 48
    ends Nov 28.
  - Multiple independent sources state "48주차(11월 22~28일)" explicitly
    (KDCA week-48 report, published Dec 3, 2026).
  - Week-48 figures in the edition all match the KDCA week-48 release:
    ILI 48.2/1,000 (6th consecutive weekly rise: 17.7→19.2→22.8→28.9→
    37.0→41.1→48.2), epidemic threshold 12.9 (≈3.7×), hospitalizations
    1,356, age 7–12 ILI 110.4, A(H1N1)pdm09 dominant. (The later week-49
    release revises the week-48 hospitalization count to 1,361 as
    provisional data; the edition correctly cites its Dec-3 source.)
- Old string "11월 23~29일": 0 occurrences in the installed edition
  (all .py/.md/.txt, excluding logs). New string "11월 22~28일":
  exactly 1 occurrence in `content12.py:172` and 1 in text.md:181.
- core-ko still carries the old string (`content12.py:172` and its
  text.md:181) and 0 occurrences of the new string — fixed last, separately.

## 2. SHA / size re-verification (all match the expected values)

| File | Bytes | SHA-256 |
|---|---|---|
| `2026-w51-ko-en.text.md` | 40,198 | `633b17c407e6d7d0814c72b325b65fb484b3a07bbb482ff88046347435055314` |
| `Lucerna-VOL8.pdf` (print, slimmed) | 575,600 (< 1,000,000 target) | `2247856f433290caede197078b83882dd1a45fd8eb8d203a88ffde0fd15ef4eb` |
| `Lucerna-VOL8-web.pdf` (slimmed) | 1,328,396 | `c12b848eb02591e7d8489122abda24daff9fb0fc1884641fa839237f40154c72` |
| `ABSTRACT.txt` | 340 (unchanged) | `9251d8ae5d522c214cd437e17c6f02a55161b2845414de83664ce826bcc16356` |

Published text.md extracted from remote HEAD commit
`403fb7c901b80631cd18bc8c86a54c283f65bb5b` (local object store; `git fetch`
failed on the flaky SSH tunnel but the commit was already present):
SHA `9e5f09b5fcec2204185bbd657d5f41331a7f927db650804b8c51e06298ea4592`.

## 3. text.md diff vs published — exactly one line

```
181c181
< 독감이 빠르게 퍼지고 있어요. 질병관리청 표본감시 기준 48주(11월 23~29일) 독감 의사환자 분율은 ...
---
> 독감이 빠르게 퍼지고 있어요. 질병관리청 표본감시 기준 48주(11월 22~28일) 독감 의사환자 분율은 ...
```

Exactly one line (line 181), 40,198 B both sides.

## 4. Gates re-run (all independent)

- Memory gate: available 644 MB ≥ 500 MB at check. Render lock
  `production/.render-lock/`: both lock dirs free at claim; claimed with
  my own `owner.txt`, released afterwards (only my file removed).
- `run.py` (tools venv, Pillow 13): rc=0, **TOTAL 150** (A2 50 / B1 73 /
  B2 27; by page 10/18/18/18/18/18/12/38), 0 overflow/error lines.
  Re-ran twice: all 8 SVGs byte-identical to the installed set both times.
- Freeze baseline (`tools/freeze.py baseline`, core-ko): **8/8 SVGs
  byte-identical**; shipped core SVGs unchanged by the run (re-hashed).
- Freeze diff (core-ko → edition): p1–p7 added CJK 0; p8 added CJK 24
  (all quoted Korean words inside the English P8 answer key, e.g.
  김태군, 두번째, 시그널 — pre-existing fan-out behaviour); added Latin
  474. P2: '23~29' removed ×1, '22~28' added ×1 — the only
  fix-attributable change. Totals identical to the build-4 baseline.
- P8 extract: edition **150/150**, core **150/150**. Compare: **CLEAN**,
  missing=[] extra=0 uncertain=[], keydiff=[137, 138, 139].
- Three-way (my own counts):
  - (a) edition registry vs core registry keys: **147/150**, diffs exactly
    [137, 138, 139] — all three are exact translation re-aims
    (137 '12月6日是星期日。' → 'December 6 is a Sunday.';
    138 '流感疑似患者比例为48.2人。' → 'The flu ILI rate is 48.2.';
    139 '两部电影同一天上映。' → 'The two films open on the same day.').
    Printed-keys comparison gives the same 147/150 with the same diffs.
  - (b) edition registry vs printed P8 keys: **149/150 raw**; the only
    diff is Q150, where P8 prints '✓' (writing task) and the registry
    holds the frozen Chinese marker '(开放题，范文如下)' — by design,
    same as build 4. (FIX3-LOG's "150/150" is this count with Q150
    adjudicated out; the raw fact agrees.)
  - (c) core registry vs core printed keys: **149/150 raw**, same Q150
    only. Noted sets: edition 150/150, core 150/150.
- Occlusion audit: selftest OK (all 6 planted classes fired, clean
  controls silent); **0 flags**.
- Boxtitle check: **0 DEFECT, 0 OBSERVE, 0 marginal** (109 titles,
  1050 body lines).
- Spill sweep: **0 SPILL, 413 OBSERVE** (proximity notes only).
- Print/web text multisets: **0 diff on all 8 pages**.
- `check_core.py`: rc=0 — gloss fails 0, P7 phrases all verbatim,
  orphan issues 0. `check_gloss.py`: 8 misses — all confirmed false
  positives (word-level SVG splitting: every headword is present in the
  joined page text; core-scoped script, core untouched by this fix).
- P8 last-line baseline (PyMuPDF, installed print): last body span
  y=**1900.41 pt** ('38. 22 — Dongji is December 22.'), footer at
  1971.38 pt (~71 pt clear); min font **9.975 pt** (floor 9.75 pt).

## 5. PDF text layers vs published PDFs — exactly one line

Published web PDF extracted from commit 403fb7c90
(SHA `686d5e19…7837`, = the SLIM-LOG pre-fix original):
- Published web vs installed web (`pdftotext`, per page): p1, p3–p8
  identical; p2 differs on exactly one line (line 73):
  `23~29일) 독감 의사환자 분율은` → `22~28일) 독감 의사환자 분율은`.
- Published web vs installed print: identical except the same p2 line.
- Installed print vs installed web `pdftotext`: byte-identical.

## 6. Render diffs (pdftoppm, mean |diff| / 255)

- Published web vs installed web (r150): p1, p3–p8 **0.000000**; p2
  **0.000021** (498 differing pixels, confined to bbox x[162,249]
  y[811,839] — exactly the changed digits on the flu line, SVG y=537.4).
  Worst 0.000021 ≤ 0.0005 — PASS.
- Installed print vs installed web (r150): 0.0024–0.0047 per page — the
  same band as the fix agent's font-dedup delta (0.0036–0.0052). This is
  the known dedup-step difference, not a content difference: text
  extraction is byte-identical, and my own 200-dpi eye checks below show
  no visible degradation. Adjudicated antialiasing-only, per the
  FIX3/FIX4 precedent.

## 7. Line scan + kinsoku (own code, pre-fix vs post-fix SVGs)

1,262 lines both sides; exactly **1 text diff** — p2 line 23,
y=537.4→537.4 ('23~29일) 독감 의사환자 분율은' →
'22~28일) 독감 의사환자 분율은'), 0 y/x diffs, 0 line-count diffs.
Kinsoku violations **0** on all 8 pages (whole-line grouping). The P2
flu paragraph wraps as:
"질병관리청 표본감시 기준 48주(11월" / "22~28일) 독감 의사환자 분율은" /
"외래환자 1,000명당 48.2명이에요. 6주" / … — no line starts with a
closer or ends with an opener.

## 8. Eye check (pdftoppm 200 dpi, viewed directly)

- Web PDF p1, p5, p7 + print PDF p1, p5, p7: identical glyphs, layout
  and line breaks between the two PDFs; no thinner/broken glyphs, no
  missing strokes, no overlap, no visible degradation from the dedup step.
- P2 flu paragraph (web, 200 dpi): reads "질병관리청 표본감시 기준
  48주(11월 22~28일) 독감 의사환자 분율은 외래환자 1,000명당 48.2명이에요.
  6주 연속 증가했어요. 유행 기준 12.9명의 약 3.7배예요." — clean, no
  overflow, no reflow damage. Korean glyphs render in correct Korean
  forms; web PDF embeds subsetted `LucernaNotoSansCJK KR` /
  `LucernaNotoSerifCJK KR` (font fix intact).

## 9. Content re-read (full text.md)

- All 23 date/weekday pairs in the text verified against `date -d`
  (Asia/Seoul): Dec 6 Sun, Dec 7 Mon, Dec 14 Mon, Dec 15 Tue, Dec 16
  Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 22 Tue,
  Dec 24 Thu, Dec 25 Fri, Dec 3 Thu, Dec 2 Wed, Dec 4 Fri, Dec 9 Wed,
  Dec 11 Fri, Nov 25 Wed, Dec 1 Tue, Nov 28 Sat, Nov 29 Sun, Nov 22 Sun.
- LG facts verified against fresh reporting: attack detected early Sun
  Dec 6, all 15 plants halted, 7 resumed by 3 p.m. Dec 7, LG CNS cloud
  intrusion confirmed. (Later reports add 10 plants by 10 p.m. Dec 7;
  the edition's Dec-7-afternoon press-time framing — "나머지 8곳도 순서대로
  다시 열 준비를 하고 있어요" — is correct as of press time.)
- Prior fixes intact: FIX2 text.md:919 "Leave a space before 「中」."
  (no "after" variant anywhere); Q140 stem in English ("On Saturday I go
  to the Dongji event with my family. → ___"); Q137–139 English keys;
  Q150 key frozen in Chinese; ABSTRACT unchanged.
- No regression found anywhere in the re-read.

## Notes (not defects)

- `WEEKLY-KIT.md` still lists pre-fix PDF/web sizes + SHAs (575,602 B /
  `686d5e19…`) — known stale, already noted in FIX3-LOG; not a defect.
- The edition's `dump_reg.py` writes to a hardcoded scratch path that no
  longer exists (`.../scratch-fanout-ko-en-dec08/registry.json`, rc=1);
  I dumped the registry with my own one-process driver instead (150
  entries, edition + core). Tooling quirk, not an edition defect.
- `git fetch` failed on the SSH tunnel during this proofread, but remote
  HEAD commit 403fb7c90 was already in the local object store and all
  published-file comparisons were made against it.
