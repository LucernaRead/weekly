# Proofread — round 1 (self) — 2026-w51-pt-ja

**Scope:** full read of `2026-w51-pt-ja.text.md` (1333 lines: P1–P8 body, all 150 exercises, P8 battery, answers appendix 1–150) plus a residue grep over the edition sources. Read 2026-12-08 after the Q150 fix and the final map application (206 entries).

**Status:** SELF round 1 only — NOT a FINAL certification. An independent proofreader (coordinator's job) must still read it.

## Verdict: CLEAN — 0 issues found in this read

## What was checked

1. **P1–P8 body text (Portuguese core):** headlines, article paragraphs, boxes, captions, attributions, dates, numbers and facts read against the core KIT §2. No drift from the core: 13º second instalment (18 Dec), Mega da Virada >R$1bn, Palmeiras 2×1 Grêmio / penta, Flamengo 82 points, Fuvest 2nd phase 6–7 Dec, Unesp 65,706 / 5,850, Enem reaplicação 15–16 Dec, covid 50.4% / 8,193 deaths, PJ.2.1, Sandy & Junior July 2027 dates, Prêmio Multishow 9 Dec (with the core's TO-FILL preserved verbatim).
2. **Japanese furniture:** masthead ordinal/date, footer, page lines, gloss prefix, P8 separator, answers heading, all section bridges, E VOCÊ prompts, readers'-corner disclosure, P7 grammar bridges, H-section bridge, model-text bridge, answers appendix heading — all present and Japanese. Kicker topics and section bands stay Portuguese per the W51 family convention (same as en-ja).
3. **All 150 answer notes (Japanese):** spot-checked against the Portuguese originals and the article facts — verb forms (person/tense), vocab glosses with letters, numbers and dates. Notes 22, 32, 48, 51, 66, 90, 92/127, 104, 112, 116–120, 123–128, 137–144, 149, 150 all verified.
4. **Residue grep (16 Portuguese furniture strings):** 0 hits — «As respostas estão na página 8», «Complete com o verbo», «Use as palavras do quadro», «Leia o texto da página», «Leia a capa», «Nota — », «SEMANÁRIO PORTUGUÊS», «OITAVA EDIÇÃO», «TEXTOS E EXPLICAÇÕES», «14 A 20 DE DEZEMBRO», «Todas as respostas, por página», «Cada questão traz uma nota curta», «— Página », «Questão aberta (sem resposta única)», «Página {n} de», «Texto modelo abaixo (100 palavras)». The single «A manchete» hit is core content (P7 golden-sentences attribution «A manchete da primeira página.»), identical to core-pt content7.py:115 — not residue.
5. **P8 battery:** sections A–H present; H bridge and model text (100 words) correct; Q150 prints `✓` in the rendered text (registry key «Texto modelo abaixo» — known artifact, same as en-ja).
6. **Answers appendix:** 1–150 continuous, keys match the core registry (three-way check (a) 150/150, (b) 149/150 with Q150 only).

## Observations (not defects)

- Note 22 writes «INSSは7.5%から14%» with a decimal point while the key is «7,5» (Portuguese comma). Same as the pt-en precedent («INSS: 7.5% to 14%»); the note is explanatory, the key keeps the Portuguese form. Left as is.
- The answers-appendix heading «## Answers (Page 8, from the exercise registry)» is English — same as pt-en and en-ja; it is a source-export heading, not reader-facing print. Left as is.
- Type names follow the W50 pt-ja precedent (文の完成 / 選択 / 語彙 / 文を作る / 正誤 / 書きかえ / 作文) and are consistent across all 150 entries.

## Not covered by this round

- Visual card check (P1–P8 overflow/overlap/truncation/wrong image/footer intrusion, P7 attribution) — pending render (render driver queued for the render lock).
- P8 min font size and P8 true last baseline — pending rendered PDFs.
- D2 re-test on rendered cards — pending render.
