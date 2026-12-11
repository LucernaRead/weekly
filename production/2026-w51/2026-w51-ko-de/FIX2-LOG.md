# FIX2-LOG — W51 ko-de round-2 defect 1 (text.md drops `D　짝 맞추기` on P2/P4)

Date: 2026-12-08. Fix agent only; no FINAL self-certification — round-3 proofreader verifies.

## Defect (round-2, verified)

`2026-w51-ko-de.text.md` contained `D　짝 맞추기` 1× (P3) while the printed PDF
has it 3× (P2, P3, P4) and the core has it 3×. Root cause: the export stub
`Flow.match_set()` in
`hidden_files/w51/scratch-fanout-ko-de-dec08/export_text_fanout.py` swallowed
the `head=` kwarg in `**k`. `content12.py:298` (P2) and `content34.py:233` (P4)
pass the header via `head="D　짝 맞추기"`; P3 uses a separate `e.head()` call
(`content34.py:104`) that the stub records.

## Fix applied

1. **Stub fix** — `export_text_fanout.py`, `Flow.match_set`: added an explicit
   `head=None` parameter; when present the header is recorded FIRST, before
   the MATCH lines, mirroring the real `bslib4.match_set` (`bslib4.py:256-272`),
   which draws `head` before the match items. The two `head=` usages in the
   edition sources are both this header — no other call site is affected.
2. **Re-export** — ran `python3 export_text_fanout.py` from the fan-out
   scratch dir. Output: `text.md: .../2026-w51-ko-de.text.md 55093 bytes,
   150 exercises`; registry keydiff vs core unchanged: `[137, 138, 139, 150]`
   (the four designed German-translation keys).

## Diff proof (only change vs previous text.md)

`diff /tmp/ko-de-text-before.md 2026-w51-ko-de.text.md` (before-file copied
prior to re-export):

```
340a341,342
> D　짝 맞추기
>
613a616,617
>
> D　짝 맞추기
```

Exactly two added header lines, each in the position P3's header occupies
(immediately before its MATCH block). No other line changed.

## Verification

- `D　짝 맞추기` count in new text.md: **3×** — lines 341 (P2), 467 (P3),
  617 (P4), matching the core text.md order (lines 337, 439, 591 in the
  core export regenerated with `core-ko/textmd.py`).
- **Section-header comparison** (lines `^[A-E]` + space, U+3000 normalised):
  core 25, edition **25** (was 23) — header multisets now identical
  (A 이해 / B 말 넣기 / C 숫자와 날짜 / C 문장 바꾸기 / D 짝 맞추기 ×3 /
  D 문장 만들기 ×2 / D 맞다 틀리다 / E 번역, etc.). Note: the round-2 report
  quotes "28 vs 26" without stating its pattern; no pattern tried reproduces
  28 exactly, but under every pattern tried the core and edition now agree
  exactly and the old file was short by precisely the two D headers.
- **Text-layer check** (re-run): `pdftotext -layout` on print PDF vs web PDF
  is byte-identical — SHA `1ae27258662dde4dc921ac09dc975eb9e4a3c3c870ee5f6335c06c90ab351bbc`
  for both. Print PDF text contains `D 짝 맞추기` 3×.
- **SHAs** (SHA-256):
  - `2026-w51-ko-de.text.md`: `4147513dfdb45dbbbed6dc4609a1bade0248a00c70c81d6cf69e49e31a84b133`
    — 55,093 bytes (CHANGED; was `69c9f1db3d162e7f901b73d01f18cea45a02068638d313726e685a6e04caf08a`)
  - `Lucerna-VOL8.pdf`: `6679311df72374dc2ce4caf0ba8dcbdbc6e0f6cbca838be12490cbe91097723d` — UNCHANGED
  - `Lucerna-VOL8.web.pdf`: `0bf621f968be37937fa51c81f9831dc989a1fd33a3913d8371c4d383cc02860c` — UNCHANGED
  - `ABSTRACT.txt`: `20f2ad6a78956bb18158dfa23cc2b431bde9fc34a4895698f6882cc810f1bb27` — UNCHANGED

## Scope

Only the export stub (in the fan-out scratch dir) and the re-exported
`2026-w51-ko-de.text.md` changed. Core untouched (read-only), PDFs and
ABSTRACT.txt untouched, no git operations, no publishing, no Discord.
