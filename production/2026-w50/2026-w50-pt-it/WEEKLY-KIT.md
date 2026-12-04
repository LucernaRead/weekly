# WEEKLY-KIT — 2026-w50-pt-it

Edizione fan-out del core portoghese. Testi in portoghese (congelati, identici al core);
spiegazioni in italiano, riscritte da zero per lettori italiani.
Target **pt**, lettore **it** · VOL.7 · settimana 7–13 dicembre 2026 · 8 pagine · **150 esercizi**.

## 1. Specifica (SOP §1/§1.1)

| Item | Valore |
|---|---|
| Testata | `A Lucerna · SETTIMANALE PORTOGHESE VOL.7` |
| Piè di pagina | `A Lucerna  SETTIMANALE PORTOGHESE VOL.7  TESTI IN PORTOGHESE  SPIEGAZIONI IN ITALIANO` |
| Numero pagina | `Pagina {i} di 8` |
| Prefisso glossario | `Nota — ` (in italiano; il core ha `Nota — ` in portoghese) |
| Separatore risposte P8 | `— Página {n} —` (mantenuto in portoghese, come da disegno IT) |
| Sottotitolo P1 | 34 → 30 pt (titolo lungo in italiano) |
| Risposte P8 | 13 unità → minimo **9,75 pt** (misurato con PyMuPDF sul web PDF, p. 8) |
| Testo modello es. 150 | 85 parole (identico al core) |
| Titolo P1 | 34 caratteri senza spazi (≤56) |

## 2. Contenuto per pagina (congelato dal core — vedi KIT del core per i dettagli)

| Pagina | Sezione | Es. | Argomento |
|---|---|---|---|
| 1 | A notícia | 1–10 | Finale Coppa del Brasile Grêmio × Palmeiras; Libertadores; 38ª giornata |
| 2 | Vida | 11–28 | Seconda rata della tredicesima; ferie scolastiche; Natale |
| 3 | Cultura | 29–46 | L'albero dell'Ibirapuera; cinema brasiliano «Amadeo»; Avvento |
| 4 | Esporte | 47–64 | 38ª giornata; Formula 1 Abu Dhabi; retrocessione |
| 5 | Jovens | 65–82 | Seconda fase Fuvest e Unesp; CCXP26; Spotify Wrapped |
| 6 | Aprofundamento | 83–100 | Salario minimo 2027: R$ 1.621 → R$ 1.741 |
| 7 | Língua | 101–112 | O 13º e as datas; pretérito perfeito; futuro do subjuntivo |
| 8 | Avaliação e respostas | 113–150 | Prova settimanale + risposte 1–150 |

## 3. Misurazione (reale, 2026-11-30)

| Item | Misurato |
|---|---|
| Esercizi | **150** (P1 1–10 · P2 11–28 · P3 29–46 · P4 47–64 · P5 65–82 · P6 83–100 · P7 101–112 · P8 113–150) |
| P8 fonte minima (risposte) | **9,75 pt** (PyMuPDF sul web PDF, p. 8) |
| Print PDF | `A-Lucerna-VOL7.pdf` · **13.534.763 B** · 8 pp · sha256 `f1a129ad6877973704e218c9fd9f93120434c47011638a215b2c79ce4de08a9c` |
| Web PDF | `2026-w50-pt-it.web.pdf` · **1.047.344 B** (< 7 MB) · 8 pp · sha256 `674e6175a044796b8864fd7552ab2df03ca957326bf56907913bbe2022eea8a0` |
| Testo `.text.md` | `2026-w50-pt-it.text.md` · **40.951 B** · sha256 `723a66146fcda3331cc52ea604639a920b34b959587812c51d8f214823588693` · generato dalla sorgente (397 blocchi, 150 esercizi), mai estratto dal PDF · fix1 2026-12-01 (vedi `FIX1-LOG.md`) |
| Livello di testo | print vs web: 48.637 byte ciascuno; diff 0 righe |

## 4. Portoni (rieseguiti per il fan-out, 2026-11-30)

| Portone | Risultato |
|---|---|
| `run.py` | **PASS** — TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE (`run-it.log`) |
| `gates_core.py` (18 controlli) | **PASS 18/18** (`gates_core.py` rieseguito; FAILURES: none) |
| `tools/p8.py extract --total 150` | **PASS** — 150/150 (`p8-it.json`) |
| `tools/p8.py compare` (core) | **CLEAN** — missing=[] extra=0 keydiff=[] (`p8-compare` CLEAN) |
| `tools/occlusion_audit.py` | **PASS** — 0 flags (selftest OK; NEW vs core: 0) (`occlusion-it-rerun.json`) |
| `tools/freeze.py diff` (core vs IT) | **PASS** — 417 stringhe latine aggiunte (spiegazioni italiane), 42 caratteri CJK aggiunti (tutti U+3000, separatori); nessun testo portoghese modificato (`freeze-it-rerun.json`) |
| `tools/freeze.py baseline` | **PASS** — 8/8 SVG byte-identici, ricostruzione del core riuscita 2026-11-30 17:55Z (`freeze-it-base3/`, `freeze-it-baseline.log`): p1 `7670f52811c34352` · p2 `b3e50a8330c8b701` · p3 `92e63ed12563c9ab` · p4 `3f20c75605f8516f` · p5 `0dd6443ccadc98aa` · p6 `9c6d0c325e59f05b` · p7 `b13ef6c31463bcde` · p8 `4feb47546d1600f0` (identici agli SHA del KIT del core); SVG del core invariati dal run. Le vecchie directory `freeze-it-base/` e `freeze-it-base2/` (ricostruzione IT, non core) sono obsolete e vanno ignorate. |

## 5. Fonti e fatti

Testi, fatti e fonti: identici al core (KIT del core, §5). Nessun fatto nuovo introdotto dal fan-out:
le spiegazioni italiane traducono/riscrivono solo il livello di spiegazione, mai i fatti.

## 6. Immagini

Identici al core (PD/CC0; credito = campo Artist di Wikimedia Commons; KIT del core, §7).

## 7. Riproduzione

```bash
PY=/home/hatch/workspace/weekly-git/tools/venv/bin/python
cd production/2026-w50/2026-w50-pt-it
$PY run.py            # 8 SVG in svg/ + 8 card in cards/
$PY gates_core.py     # 18/18
$PY render.py         # A-Lucerna-VOL7.pdf (print)
$PY /home/hatch/workspace/weekly-git/tools/webpdf.py svg 2026-w50-pt-it.web.pdf
$PY /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-it-fix1/gen_textmd.py . 2026-w50-pt-it /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-it-fix1/cfg_it.json 2026-w50-pt-it.text.md
```

## 8. Registro di revisione (costruttore, SOP §8.1)

- Testo portoghese congelato: freeze diff prova che nessun testo target è cambiato/aggiunto
  (solo spiegazioni italiane; 42 U+3000 sono separatori, non testo).
- Livello di spiegazione: 262 voci riscritte in italiano (inventario `inventory_it.json` in
  `scratch-pt-fanout-B/`); nessun residuo di spiegazione portoghese
  (ricerca su `As respostas estão na página 8`, `Complete com o verbo`, ecc.: 0).
- Controllo visivo delle 8 card renderizzate (P1–P8), una per una: nessun overflow,
  sovrapposizione o titolo orfano; glossari, box ERROSI/A PAROLA/CARTAS e risposte P8 puliti.
- TO-FILL (7 voci A–G) invariati, 12 occorrenze, stessi testi del core.
- **Correzione fix1 del `.text.md` (2026-12-01, vedi `FIX1-LOG.md`)**: i 3 problemi del round 1 (box P1, 4 righe P6, es. 139 duplicato) erano tutti nel livello di esportazione, PDF invariato (print/web SHA invariati); esportatore riparato (box O PLANO DA FUVEST in bullet, non più righe numerate `1.`–`5.` che falsavano il conteggio degli esercizi) + verifica riparata (regex appendice, EXCL completata); `.text.md` rigenerato dalla sorgente e verificato `verify_fix1.py` **ALL PASS 14/14** (appendice 1–150, 150 esercizi, confronto integrale con il testo del print). Testo `.text.md`: 40.951 B, sha256 `723a66146fcda3331cc52ea604639a920b34b959587812c51d8f214823588693`.
- **Revisione indipendente (round 2, SOP §8.4) ancora pendente** — è despacho del coordinatore,
  non di questo costruttore; l'edizione non si dichiara finalizzata. Il core stesso registra
  il round 2 come pendente (KIT del core, §9).

## 9. TO-FILL — lista di pendências (7 itens, identici al core)

| # | Item | Fonte per il riempimento | Dove |
|---|---|---|---|
| A | Risultato della finale di Coppa (punteggio + marcatori) | ge.globo.com / CBF, dom 6 dic | P1 §2; P1 quiz 8 (risposta); P4 tabella; P8 120 |
| B | Risultati della 38ª giornata + coppa + due ultime retrocesse | ge.globo.com, mer 2 dic 21h30 | P1 §4; P4 corpo + tabella; P8 47 |
| C | Vincitore del GP di Abu Dhabi + posizioni di Bortoleto/Câmara + 7º posto Haas×Audi | F1 ufficiale, dom 6 dic 10h | P4 corpo + tabella |
| D | Tema della redação della Fuvest, 2ª fase | Fuvest, divulgazione 18h dom 6 | P5 corpo |
| E | Risultato della 1ª fase dell'Unesp + sedi della 2ª fase | Unesp, lun 7 dic | P1 calendario; P5 corpo |
| F | Data dello Spotify Wrapped 2026, **solo se Spotify annuncia** | Spotify ufficiale (la stampa scommette mer 2 dic — solo scommessa) | P5 corpo; P8 69/125 |
| G | Momenti salienti della chiusura della CCXP26 | CCXP26 ufficiale, dom 6 dic | P5 corpo |

**Niente punteggi pre-scritti.** La revisione riempie per fonte e ri-esegue `run.py` + portoni.
