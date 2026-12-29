NOT FINAL — 1 problem

# Independent proofread round 2 — 2027-w01-fr-pt (VOL.11)

## Problem (1)
1. WEEKLY-KIT.md, "Files & SHA256": the web PDF SHA is recorded as a 72-character string
   `a344898ff6e8d3387556355d18b77f2df7a91c6269af1c9e8dfe7580432ccbf704bb0e44`,
   which is not a SHA-256 and does not match the file. Recomputed:
   `La-Lucerna-VOL11-fr-pt.web.pdf` (369,618 B) =
   `a344898ff6e8d3387556355d18b77f2dedbd8f98351b2947eef3b77407bb0e44`.
   The dispatch truncation `a344898f…e44` matches the actual file; the KIT line is a spliced/typo'd hash.
   Fix: correct that one KIT line to the recomputed value (no re-render needed); then this round's
   content findings are zero.

## Verified clean
- Core freeze: core-fr text SHA256 = 6eb8493913524116ccc57fabbe1cb657e86cc1b7fa3c4f67c5a034a3d42fdd11 (matches dispatch).
  Full core-vs-edition text diff read line by line: French core articles/stems/keys unchanged;
  only the Portuguese explanation layer, furniture, footers/badges and shortened bilingual heads differ.
- Portuguese layer read in full (glosses, word lists, instructions, answer notes 1–150, ABSTRACT):
  European Portuguese throughout (regresso, saldos, equipa, desporto, râguebi, ecrãs), no residual
  non-Portuguese explanation beyond retained French section heads / MICRO-DRILLS (KIT-adjudicated);
  glossed words occur in the body as in core. ABSTRACT single line, no ASCII double quote, facts match issue.
- Answers: keys identical to core except ex. 150 writing note (translated); numbering 1–150 continuous
  on stems and answer key; levels/badges and page cross-references consistent; dates/weekdays
  re-verified with TZ='Europe/Paris' date -d (2027-01-04 Mon, 01-06 Wed, 01-10 Sun, 02-09 Tue,
  04-11/04-25 Sun).
- TO-FILL: 9 markers in text.md and 9 in print PDF text, same slots/dates as core/KIT — by design,
  non-blocking per dispatch adjudication. P8 noted set 121/150 = PRINT_NOTES design; web JPEG q90
  adjudicated non-defect.
- Mechanical gates re-run by proofreader: occlusion_audit selftest OK, 0 flags, NEW vs core 0;
  boxtitle_check 37 titles / 289 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal;
  p8.py compare CLEAN (core 121 noted = edition 121, missing=[], extra=0, uncertain=[], keydiff=[150]);
  freeze.py diff added CJK 18, all U+3000 separators; pdftotext print = web byte-identical
  (49,438 B, sha256 e3367c3027ad08423a59eea3bafb6afcd43a12e05083d3f00e6b7728cf76ea1b);
  both PDFs 8 pages, 1462.5×2025 pt, fonts embedded.
- 8 cards viewed page by page: no overflow, overlap, footer intrusion; images match captions/credits
  (Galeries Lafayette CC0, Serre Chevalier PD, galette CC0, Concarneau PD).
- Four SHA recomputed: text ef43ffd94d872d51499838903db34c29c8a266352a54eaa754b1f558f238bf86 (48,872 B) ✓ KIT;
  print 5a51692abaf2cb738f2f55533b3a1f4e987e6a2f84abdb5dfe9dbb9c0588cb02 (646,721 B) ✓ KIT;
  web a344898ff6e8d3387556355d18b77f2dedbd8f98351b2947eef3b77407bb0e44 (369,618 B) ✗ KIT (problem 1);
  ABSTRACT f790c499082ebedc73340f117125ad84fa5d3298224d5f9fc51ffc4c80776c17 (512 B) ✓ KIT.
