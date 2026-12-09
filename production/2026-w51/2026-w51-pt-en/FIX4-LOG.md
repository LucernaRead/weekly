# FIX4-LOG — W51 pt-en, round 3 → fix (fix agent, 2026-12-09 ~01:06–01:22 UTC)

Edition: 2026-w51-pt-en (target pt × native en). R3 verdict NOT FINAL, 1 issue.
Fixed IN-MAP only. core-pt untouched. No git operations, no index.json edits.

## Pre-fix SHAs (verified on disk before any edit — all match R3)
- text.md `4c1079c7b8308124132ac70f195b84eba7f39d97b2b10cd2ff800cc2d062c961` (51,133 B)
- print `Lucerna-VOL8.pdf` `9f56e4d5d6c9b9a7eba466aa24cf01ecc37ac795b7510535b1460b76286ebba7` (9,428,611 B)
- web `Lucerna-VOL8.web.pdf` `66181345f45606acac127b29889c9b38b5bfb672b601e4fbef2e02732ee01f26` (936,131 B)
- ABSTRACT.txt `0f6cb04de4cc20633f524635c6724d074a55de799670d12a857f0db900a2abb5` (297 B, unchanged by this fix)

## The defect
- P3 article, paragraph 3 (`content34.py:19`; text.md:319): "…reúne Ivete Sangalo,
  Zeca Baleiro e Maria Rita num concerto beneficente." Maria Rita is not in the
  `Natal das Estrelas` lineup. Inherited from core-pt (byte-identical sentence
  at core `content34.py:19`, core text.md:461).

## Independent web verification (my own searches, 2026-12-09, NOT taken on R3's word)
- `Natal das Estrelas` 2026 is two nights at the Sala Principal do Teatro Castro
  Alves, Salvador, OSBA benefit for Hospital Martagão Gesteira:
  Sat 19 Dec 20h — Ivete Sangalo; Sun 20 Dec 19h — Zeca Baleiro + Guilherme Arantes
  (plus Coral Vozes da Vida both nights, pianist Erika Ribeiro). No Maria Rita
  in any lineup listing.
  Sources:
  - Sympla event page (bileto.sympla.com.br/event/130445): "19/12 – Ivete Sangalo;
    20/12 – Zeca Baleiro e atração extra a ser anunciada."
  - TCA December programme, nv.inf.br, 3 Dec 2026
    (nv.inf.br/2026/12/03/tca-anuncia-shows-de-ivete-sangalo-e-maria-rita-em-dezembro/):
    "contará com participações de Ivete Sangalo, Zeca Baleiro e do Coral Vozes da
    Vida"; Maria Rita listed separately for 11 Dec, Concha Acústica.
  - Alô Alô Bahia, 2 Dec 2026: "Guilherme Arantes é confirmado … se apresenta no
    dia 20 de dezembro, ao lado de Zeca Baleiro"; "a abertura acontece em 19 de
    dezembro, às 20h, com Ivete Sangalo".
  - Bahia Social Vip: "19 de dezembro (sábado), às 20h, com Ivete Sangalo;
    20 de dezembro (domingo), às 19h, com Guilherme Arantes e Zeca Baleiro".
  - Ouviram Salvador agenda (checked 24 Nov): "19/12 (sáb) Natal das Estrelas,
    com Ivete Sangalo … 20/12 (dom) Natal das Estrelas, com Zeca Baleiro".
- Maria Rita's Salvador show is a separate event: `Redescobrir Vol. 2`,
  Fri 11 Dec 2026, 19h, Concha Acústica do TCA (different stage, eight days
  earlier).
  Sources:
  - Sympla (bileto.sympla.com.br/event/126867): "Show: Maria Rita – Redescobrir
    Vol.2; Data: 11 de Dezembro de 2026; Horário: 19 horas; Local: Concha
    Acústica do TCA".
  - Alô Alô Bahia, 4 Dec 2026: "retorna a Salvador no dia 11 de dezembro
    (sexta-feira) com o espetáculo 'Redescobrir Vol. 2' … às 19h, na Concha
    Acústica do Teatro Castro Alves".
  - Minuto Zero: "Maria Rita apresenta o 'Redescobrir Vol.2' na Concha Acústica
    do TCA na sexta (11/12), às 19h … Para a semana seguinte, veja o Natal das
    Estrelas, com Ivete e Zeca Baleiro" — explicitly two separate events.
- Negative check: a targeted search for `"Maria Rita" "Natal das Estrelas"` returns
  no source linking her to the concert (only the TCA month programme listing both
  as separate December shows, plus the 2025 first edition, which is a different
  event). `date -d` not needed: the brief's weekdays (Sat 19 / Sun 20 / Fri 11 Dec
  2026) are consistent with the sources, which state the weekdays explicitly.

## The fix (minimal, in-map, edition dir only)
- `content34.py:19` only: deleted `e Maria Rita` (12 bytes). The sentence now reads:
  "…reúne Ivete Sangalo e Zeca Baleiro num concerto beneficente."
- NOT substituted Guilherme Arantes (per brief: minimal fix; the sentence names
  one act per night and stays correct without him).
- No other line touched in any file. core-pt NOT touched under any circumstances
  (verified after the fix: core `content34.py:19` still reads the old sentence).

## Rebuild
- text.md re-exported with the fan-out `export_text_fanout.py` (copied to my scratch,
  unmodified): 51,121 B (−12 B, exactly the deleted text), 150 exercises,
  registry keydiff vs core printed by the exporter: [98]. text.md:319 now reads the
  fixed sentence; 0 occurrences of "Maria Rita" anywhere in the edition text.md.
- `run.py` re-ran clean (rc=0, TOTAL 150, model words 100), 0 overflow mentions in
  run4.log. SVG hashes after rebuild: p1/p2/p4/p5/p6/p7/p8 byte-identical to
  pre-fix; p3 `ddbbd93f…` → `1b5502e2b993b749d801f5c312317d6554b0fb255a7c3c5337f4a017d396694e`
  (only p3 changed).
- Render lock: waited in the shared queue (kinsoku-zh-cn-ja-dec08, then
  fanout-nl-en-dec08). At ~01:16Z the lock directory itself
  (`tools/render.lock.d/`) had vanished, so the noclobber claim could not succeed
  (no parent dir → redirect fails silently; driver logged empty holder). I
  recreated the empty directory with `mkdir -p` (no lock existed to disturb) and
  the driver claimed it at 01:17:30Z (attempt 112). render.py exit 0 (print PDF
  9,428,603 B) + webpdf.py exit 0 (web PDF 936,124 B, 48,066 text bytes); lock
  released 01:19:14Z after verifying owner.txt was still mine.

## Gates (all re-run, logs in scratch-fix-pt-en-r3-dec08/)
- `freeze.py baseline` (edition build dir → fresh rebuild in scratch): **8/8 SVGs
  byte-identical**; p3 `1b5502e2…` matches the post-fix hash; shipped edition SVGs
  unchanged by the run.
- `freeze.py diff` core-pt/svg vs edition svg: rc=0. p1 +29/−27, p2 +31/−30,
  p3 +39/−40, p4 +31/−32, p5 +36/−35, p6 +22/−23, p7 +39/−39, p8 +182/−196.
  Total added CJK 1 (U+3000, P1 masthead, as R2/R3). P3 count shift vs R3
  (+37/−38 → +39/−40) is only the sentence's reflow. Verified by direct
  comparison of freeze-diff-r4.json against R3's freeze-diff-r3.json: pages
  1, 2, 4, 5, 6, 7, 8 are IDENTICAL to R3; P3 differs by exactly 2 added lines
  ("reúne Ivete Sangalo e Zeca Baleiro", "num concerto beneficente.") and
  2 removed lines ("reúne Ivete Sangalo, Zeca Baleiro e",
  "Maria Rita num concerto beneficente."). The delta is exactly this one sentence.
- `p8.py compare`: core 150 noted, edition 150 noted, missing=[], extra_count=0,
  **keydiff=[98]** (the deliberate documented Q98 plural deviation from FIX3,
  same pattern as ko-fr [137,138,139]). No other keydiff.
- `occlusion_audit.py` edition svg `--core` core-pt/svg: rc=0, selftest OK (all 6
  classes fired), **0 flags; core 0 flags; NEW vs core 0**. (Real run, not selftest-only.)
- `pdftotext` print vs web: **byte-identical**, plain AND `-layout`
  (48,066 bytes plain; 102,443 bytes layout). Fixed sentence at print PDF line 620;
  0 occurrences of "Maria Rita" in the print PDF text.
- Full 150-key token-aware key-in-article check (`keycheck-r4.py`, registry
  AST-parsed from content\*.py as text, never imported): **134 verbatim,
  16 prefix-only, 0 MISSING** — full 150/150, same breakdown and same 16
  prefix-only keys as R3 (verb conjugations, sentence-building/transformation
  keys, Q150 meta-pointer; each adjudicated in R3 §4). Answer-line key
  mismatches: 0; article+blank stems: 5, all agreeing (as R3).
  Note: the script's "edition keys differing from core answers: 122" section is
  the known positional-zip artifact (core answers are stored shuffled, so a
  positional zip mismatches by design); R3 adjudicated keys vs core BY NUMBER
  (only Q98 differs), and the authoritative `p8.py compare` gate confirms
  keydiff=[98] only.
- Q150 NOT regressed: text.md:1333 `150. ✓ Model text below (100 words)`;
  print PDF pdftotext line 2616 identical.
- P3 card eyeballed (cards/p3-cultura.png, regenerated 01:17Z): the fixed sentence
  renders legibly — "reúne Ivete Sangalo e Zeca Baleiro num concerto beneficente."
  — no overflow, overlap, or truncation; rest of the page clean.

## New SHAs (verified with sha256sum on disk)
- text.md `e80a851be574670824beac022e3e063ad503af99184147d1a6bce76b02f0f40f` (51,121 B)
- print `Lucerna-VOL8.pdf` `d84bdc908b2f327c5346dc8f560106b21ac877d61ce3f0f927797b5d1eb5e79e` (9,428,603 B, fat — never enters the commit)
- web `Lucerna-VOL8.web.pdf` `c9aff4e2fdf9378c65cb41d45759b047c62909d6225fd0dd3586378b232973a9` (936,124 B)
- ABSTRACT.txt `0f6cb04de4cc20633f524635c6724d074a55de799670d12a857f0db900a2abb5` (297 B, unchanged)

## Note for the parent (not a fix-agent call)
- The same wrong sentence is in core-pt and therefore in all 11 pt editions
  (inherited defect; core round 3 did not adjudicate it). Core was NOT touched
  per the standing in-map rule. Whether the already-FINAL pt editions get
  corrected is a parent decision.
- Process note: the shared render-lock directory `tools/render.lock.d/` vanished
  mid-queue (~01:16Z) — no lock file existed, yet waiters' noclobber claims kept
  failing silently because the parent directory was gone. Recreating the empty
  directory unblocked the queue. Worth checking whether some agent's release step
  removes the directory instead of just owner.txt.
