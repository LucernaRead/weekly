# FIX-LOG — 2026-w51-it-en (fan-out from core-it, build 4)

## Fix 1 — P8 writing-item key (W50 bug, fixed here)
- **Found during transform:** W50 it-en `content8.py` still tested
  `if e_["type"] == "Scrittura":` after the type had been renamed to
  `"Writing"`, so Q150 printed `(open task, model text below)` as its key
  instead of `✓`, and `p8.py compare` reported `keydiff=[150]`.
- **Fix:** the check now reads `if e_["type"] == "Writing":`.
- **Verified:** `p8.py extract` 150/150; `p8.py compare` CLEAN, `keydiff=[]`;
  the rendered P8 line reads `150. ✓ Model text in box H (87 words)`.

## Fix 2 — Prefix-collision scoping in the fan-out transform
- **Found during transform:** five English-note replacements were prefixes of
  Italian article sentences or answer keys, so a bare replacement would have
  corrupted target-language text:
  - `Sanremo 2027 si tiene dal 16 al 20 febbraio` (prefix of the D-section
    key `…febbraio.`)
  - `Alex Fontana ha vinto X Factor giovedì 3 dicembre` (prefix of the
    D-section body `…dicembre. Vero o falso?`)
  - `Il suo inedito è «Vivian»` (prefix of the article sentence `…«Vivian»: …`)
  - `La manovra è la legge di bilancio` (prefix of the article sentence
    `…bilancio: il documento che …`)
  - `Ogni misura deve avere la sua copertura` (prefix of the article sentence
    `…copertura: i soldi per pagarla …`)
- **Fix:** each replacement was scoped with its trailing `",` (the note's
  closing quote + comma), which the article/keys occurrences do not have.
  All counts asserted before writing; no Italian article, key or body text
  was altered (verified by per-file diff vs core-it: only intended lines
  changed; no removed string longer than 100 characters in the freeze diff).

## No other fixes
- No content, layout or sizing change was needed after the first build:
  `run.py` TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE on the first run;
  `checks.py` PASS; freeze baseline 8/8; occlusion 0 flags; boxtitle
  0 DEFECT; spill 0 SPILL.
