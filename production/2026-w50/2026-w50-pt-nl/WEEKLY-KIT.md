# WEEKLY-KIT — 2026-w50-pt-nl

Edizione fan-out del core portoghese. Testi in portoghese (congelati, identici al core);
spiegazioni in olandese, riscritte da zero per lettori olandesi.
Target **pt**, lettore **nl** · VOL.7 · settimana 7–13 dicembre 2026 · 8 pagine · **150 esercizi**.

## 1. Specifica (SOP §1/§1.1)

| Item | Valore |
|---|---|
| Testata | `A Lucerna · PORTUGEES WEEKBLAD VOL.7` |
| Piè di pagina | `A Lucerna  PORTUGEES WEEKBLAD VOL.7  TEKSTEN IN HET PORTUGEES  UITLEG IN HET NEDERLANDS` |
| Numero pagina | `Pagina {i} van 8` |
| Prefisso glossario | `Uitleg — ` |
| Separatore risposte P8 | `— Pagina {n} —` (tradotto; il core ha `— Página {n} —`) |
| Sottotitolo P1 | 34 → 30 pt (titolo lungo in olandese) |
| Risposte P8 | 13 unità → minimo **9,75 pt** atteso (misurato con PyMuPDF sul web PDF, p. 8) |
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

## 3. Misurazione (reale — fix1, 2026-12-01 11:26 UTC)

| Item | Misurato |
|---|---|
| Esercizi | **150** (P1 1–10 · P2 11–28 · P3 29–46 · P4 47–64 · P5 65–82 · P6 83–100 · P7 101–112 · P8 113–150) |
| P8 fonte minima (risposte) | **9,75 pt** (PyMuPDF sul web PDF, p. 8) |
| Print PDF | `A-Lucerna-VOL7.pdf` · **13.538.029 B** · 8 pp · sha256 `834c0ef4821927f0da33cdede084cc281804bd03a9b8f82b42b90ab0af4a7d5d` · render fix1 11:26 UTC |
| Web PDF | `2026-w50-pt-nl.web.pdf` · **1.050.590 B** (< 7 MB) · 8 pp · sha256 `60c1661bec57181bee6d8ab1bdd45f5a0bd8dc64ad2b85558f6048bf4edc0424` · render fix1 11:26 UTC |
| Testo `.text.md` | `2026-w50-pt-nl.text.md` · **41.515 B** · 809 righe · sha256 `025e498b5704fae41b621a6e8c4931209a54232b6ee8c068ddf69fd0f51222bf` · generato dalla sorgente (403 blocchi, 150 esercizi), mai estratto dal PDF |
| Livello di testo | print vs web: 105.033 byte ciascuno; uguali (`equal: True`) |

## 4. Portoni (rieseguiti per il fan-out, 2026-11-30)

| Portone | Risultato |
|---|---|
| `run.py` | **PASS** — TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE (`render-2026-w50-pt-nl.log`) |
| `gates_core.py` (18 controlli) | **PASS 18/18** (FAILURES: none) |
| `tools/p8.py extract --total 150` | **PASS** — 150/150 (`p8-nl.json`) |
| `tools/p8.py compare` (core) | **CLEAN** — missing=[] extra=0 keydiff=[] (`p8-compare-nl.json`) |
| `tools/occlusion_audit.py` | **PASS** — 0 flags (selftest OK; NEW vs core: 0) (`occlusion-nl.json`) |
| `tools/freeze.py diff` (core vs NL) | **PASS** — 445 stringhe latine aggiunte (spiegazioni olandesi), 42 caratteri CJK aggiunti (tutti U+3000, separatori); nessun testo portoghese modificato — l'unica stringa rimossa lunga (>90 caratteri) è la didascalia della foto P1, riscritta in olandese (`freeze-nl.json`) |
| `.text.md` | **PASS** — rigenerato dalla sorgente, byte-identico (341 blocchi, 150 esercizi; TO-FILL 12 occorrenze) |

### 4.1 Portoni fix1 (rieseguiti dopo il re-render, 2026-12-01 11:26 UTC)

| Portone | Risultato |
|---|---|
| `run.py` | **PASS** — TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE (`run-fix1.log`) |
| `gates_core.py` | **PASS 17/17**, 0 FAIL (`FAILURES: none`, `gates-fix1.log`) |
| `tools/p8.py extract --total 150` | **PASS** — 150/150 (`p8-nl-fix1.json`) |
| `tools/p8.py compare` (core-pt) | **CLEAN** — missing=[] extra_count=0 keydiff=[] uncertain=[] (`p8-compare-nl-fix1.json`) |
| `tools/occlusion_audit.py` | **PASS** — 0 flags (selftest OK; NEW vs core: 0) (`occlusion-nl-fix1.json`) |
| `tools/boxtitle_check.py` | **PASS** — 24 titoli, 228 righe, 0 DEFECT, 0 OBSERVE, 0 marginal (`boxtitle-fix1.log`) |
| `tools/spill_sweep.py` | **PASS** — 31 box, 76 candidati, 0 SPILL (`spill-fix1.log`) |
| `tools/freeze.py baseline` (core-pt) | **PASS** — 8/8 SVG byte-identici; core invariato (`freeze-baseline-fix1.log`) |
| `tools/freeze.py diff` (core vs NL) | rc=0 — 445 stringhe latine aggiunte, 42 CJK aggiunti (tutti U+3000) (`freeze-nl-fix1.json`) |
| Livello testo print vs web | **PASS** — 105.033 byte ciascuno, uguali |
| P8 fonte minima | **9,75 pt** (≥9,75) |
| `.text.md` re-export | **PASS** — byte-identico al file installato (403 blocchi, 150 esercizi) |
| Controllo visivo 8 card | **PASS 8/8** — nessun overflow/sovrapposizione; M5 P1 e M6 P7 a riga singola; P8 78/79/94 con `verschijnen` |

Dettaglio fix1: `FIX1-LOG.md` in `scratch-pt-nl-fix1/`. Nota: `tools/gates.py`
non eseguito — è hard-coded W47 nl (VOL4), non applicabile a W50 pt-nl;
il gate pertinente è `gates_core.py`.

## 5. Fonti e fatti

Testi, fatti e fonti: identici al core (KIT del core, §5). Nessun fatto nuovo introdotto dal fan-out:
le spiegazioni olandesi traducono/riscrivono solo il livello di spiegazione, mai i fatti.

## 6. Immagini

Identici al core (PD/CC0; credito = campo Artist di Wikimedia Commons; KIT del core, §7).

## 7. Riproduzione

```bash
PY=/home/hatch/workspace/weekly-git/tools/venv/bin/python
cd production/2026-w50/2026-w50-pt-nl
$PY run.py            # 8 SVG in svg/ + 8 card in cards/
$PY gates_core.py     # 18/18
$PY render.py         # A-Lucerna-VOL7.pdf (print)
$PY /home/hatch/workspace/weekly-git/tools/webpdf.py svg 2026-w50-pt-nl.web.pdf
$PY <scratch>/gen_textmd.py . 2026-w50-pt-nl <scratch>/cfg_nl.json 2026-w50-pt-nl.text.md
```

## 8. Registro di revisione (costruttore, SOP §8.1)

- Testo portoghese congelato: freeze diff da rieseguire dopo il render (atteso: solo spiegazioni olandesi).
- Livello di spiegazione: 262 voci riscritte in olandese (inventario `inventory_it.json` in
  `scratch-pt-fanout-B/`, tabelle `tr_nl.json`); nessun residuo di spiegazione portoghese
  (ricerca su `As respostas estão na página 8`, `Complete com o verbo`, ecc.: 0).
- Controllo visivo delle 8 card renderizzate (P1–P8), una per una: nessun overflow,
  sovrapposizione o titolo orfano; glossari, box E VOCÊ?/ERROS/A PALAVRA/CARTAS e risposte P8 puliti.
  **Correzione dopo il primo render (2026-11-30, 18:24–19:18 UTC):** `run.py` segnalava
  `HEAD TOO WIDE [P1-headline]: AGORA VOCÊ　Nu ben jij aan de beurt` — il gloss olandese
  (23 caratteri) era troppo lungo per lo slot. Accorciato a `Jouw beurt` (10 caratteri);
  anche i gloss RU (`Твоя очередь`) e JA (`あなたの番です`) sono stati accorciati
  preventivamente per lo stesso motivo. Re-render: 0 HEAD TOO WIDE, gates 18/18, P1 riverificata.
- TO-FILL (7 voci A–G) invariati, 12 occorrenze, stessi testi del core.
- **Fix1 completato (2026-12-01, round 3):** lock preso al poll 9 (45 s di tight
  polling 5 s; round 2 non l'aveva mai ottenuto in 20 min); re-render
  11:24:53–11:26:33Z; `run.py` TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE;
  gate tutti verdi (p8 compare CLEAN 150/150, occlusion 0, boxtitle 0 DEFECT,
  spill 0, freeze baseline 8/8 + diff, print/web uguali, P8 min 9,75 pt,
  visivo 8/8 card). M5/M6 accorciati verificati a riga singola (P1/P7);
  m2 `verschijnen` ×3 in P8 SVG, `vertrekken` 0. Prodotti: print
  13.538.029 B `834c0ef4…a7d5d`, web 1.050.590 B `60c1661b…c0424`,
  `.text.md` 41.515 B `025e498b…222bf` (re-export byte-identico).
  Dettaglio: `FIX1-LOG.md` in `scratch-pt-nl-fix1/`.
- **Revisione indipendente (round 2, SOP §8.4) ancora pendente** — è despacho del coordinatore,
  non di questo costruttore; l'edizione non si dichiara finalizzata.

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
