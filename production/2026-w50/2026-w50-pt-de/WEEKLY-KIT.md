# WEEKLY-KIT — A Lucerna VOL.7 · PT-Fan-out, Leser DE · 2026-W50

Edition: `2026-w50-pt-de` (Zielsprache pt, Lesersprache de).
Erscheinungswoche: Mo 2026-12-07 – So 2026-12-13. VOL.7.
Kern: `production/2026-w50/core-pt/` (Edition `2026-w50-pt-pt`).
Fingerabdruck des Kerns (vor dem Fan-out geprüft):
Druck `A-Lucerna-VOL7.pdf` 13.532.846 Bytes, sha256
`b3577f8f46e997d11287c471ed8866eede8cbcab5f1bc8892367583489de987e`;
Web `2026-w50-pt-pt.web.pdf` 1.045.401 Bytes, sha256
`74ae2fd6bc37b03b9c78e4403766ebaf24d56b185ab24cc4b0564f30febcf029`;
Text `2026-w50-pt-pt.text.md` 40.625 Bytes, sha256
`be2907ca178ca1509288c3a0444c728547544587fef80b9a174586c42fc49132`.
Zielsprachlicher Text, Zahlen, Fakten und Antwortschlüssel sind aus
dem Kern EINGEFROREN — nur die Erklärungsebene ist auf Deutsch neu
geschrieben (nie aus dem vereinfachten Chinesisch übersetzt, nie
maschinell übersetzt).
Bau: `hidden_files/w50/scratch-pt-fanout-A/` (transform50.py +
tables_de50.py + make_gates50.py + freeze_adjudicate2.py +
export_text50.py, W49-PT-Fan-out-Maschinerie, für W50 angepasst).

## Liefergegenstände

- Druck-PDF: `A-Lucerna-VOL7.pdf`, 13.537.082 Bytes, 8 Seiten,
  sha256 `c5d59a0d3c775d61e833e1bc9ef97118b3341394ba4f0d53fe9af4e00df0d647`.
- Web-PDF: `2026-w50-pt-de.web.pdf`, 1.049.678 Bytes, 8 Seiten,
  48.890 Text-Bytes, sha256
  `5a227997928af55466bcc7605f6b8711644cb7c32749c549dc324574bfef5be6`.
- Text: `2026-w50-pt-de.text.md`, 41.111 Bytes, 1037 Zeilen,
  sha256 `298d64ab9962b47a8033b8c3115971cf4160de31eb9f4180629f7cea0316c127`
  (fix2, 2026-11-30; fix1 war `f0a1f26d…`).
- Karten: `cards/` S. 1–8 PNG, 1950×2700.
- ABSTRACT.txt: deutscher Einzeiler, keine ASCII-Anführungszeichen,
  489 Bytes,
  sha256 `b70573e17d4c654aa9a0243f32f21ae54f52f883e71735258d0c3bfcbb123042`.
- TO-FILL-Plätze ×7 (12 Vorkommen: S. 1×2, S. 4×6, S. 5×4) unverändert
  durchgereicht; die Füllrunde ist 2026-12-06, nicht diese Aufgabe.

## Prüfprotokolle

- `run.py`: Exit 0, TOTAL 150, nach Niveau A2 48 / B1 71 / B2 31, nach
  Seite 10/18/18/18/18/18/12/38, nach Typ Sätze vervollständigen 74 /
  Multiple Choice 49 / Wortschatz 12 / Satzbildung 7 /
  Richtig oder falsch 3 / Umschreiben 4 / Schreiben 1, Modelltext
  85 Wörter, 0 FLOW OVERFLOW. (Neu gerendert 2026-11-30 21:10 UTC nach
  der fix1-Korrektur, in einer Scratch-Kopie des Edition-Baucodes;
  die 8 SVGs der Kopie sind byte-identisch mit den Editions-SVGs.
  Ein erster fix1-Versuch wurde 19:23 UTC von der Runtime beendet,
  bevor run.py Ausgaben schrieb; der zweite Versuch lief 21:07–21:10
  UTC unter dem Render-Lock durch.)
- `gates.py`: **17/17 PASS**, FAILURES: none (P7-Zitate: alle 8 Zitate
  zählen 2×, jetzt mit deutschen `(Seite N)`-Tags geprüft; Glossar-
  Stichwörter im Render erhalten: 0 fehlen;
  P1-Masthead passt in 1820: {330: 1494.5, 372: 862.0};
  Kollisionen auf gleicher Grundlinie 0; P7-Zitatbereich max.
  Grundlinie 2185.65, frei vom Vorschau-Kasten). gates.py wurde in
  fix1 synchronisiert: P7-Zitate-Regex und Seiten-Map auf `Seite N`
  umgestellt, `disc_de` auf den korrigierten Wortlaut (m4).
- `occlusion_audit.py`: Selbsttest OK (6 gepflanzte Klassen feuern,
  saubere Kontrollen still); **0 Flags** (Kern 0 Flags; NEU ggü. Kern 0).
- `p8.py extract --total 150`: notierte Menge = **150 von 150**.
  `p8.py compare` ggü. Kern: **CLEAN**, missing=[] extra=[] keydiff=[].
- `freeze.py baseline` (Selbstreproduktion, Kern): **8/8 SVGs
  byte-identisch**. (Kern `core-pt/` von fix1 unberührt; Messung aus dem
  Bau, weiterhin gültig.)
- `freeze.py diff` Kern ggü. Edition: hinzugefügte CJK-Zeichen 8, alle
  U+3000 (Möbel-Trennzeichen); 403 hinzugefügte lateinische Strings —
  alles die übersetzte Erklärungsebene (Möbel, Anweisungen, Notizen,
  S.-8-Antwortnotizen). Entfernte Strings sind dieselbe
  Erklärungsebene auf Portugiesisch; kein eingefrorener Kern-String
  wurde entfernt (P5-Entfernt-Liste enthält die wiederhergestellten
  Faktenzeilen nicht mehr; P8-Entfernt-Liste nur die portugiesischen
  Antwortnotizen, deren deutsche Fassungen gedruckt sind).
- PT-Freeze-Entscheidungstest (`freeze_adjudicate2.py`): 383 eingefrorene
  Strings im Kern gerendert; **379 wörtlich vorhanden** in den
  Editions-SVGs. Die 4 fehlenden Strings sind die vier `E você?`-
  Aufforderungen, jeweils eine eingefrorene portugiesische Frage plus
  eine übersetzte Anweisungsklausel (ETVOUS-Schlüssel → Deutsch): die
  Fragehälfte steht wörtlich da, nur der Anweisungsschwanz wurde
  übersetzt, genau nach der Fan-out-Regel.
- Druck-/Web-Textebene: je 8 Seiten, je 48.890 Text-Bytes,
  whitespace-normalisierter Text **byte-identisch**.
- S.-8-Antwortbereich Mindestschrift **9,75pt** (PyMuPDF, beide PDFs
  S. 8; min 9,75, max 34,5). SOP-§1.1-Mindestwert ist 9,75pt; die
  Edition nutzt den Mindestwert (content8.py-Antwortnotizen mit
  13 SVG-Einheiten, reduziert von 13,5 im Kern, weil die übersetzten
  Notizen länger laufen als die portugiesischen).
- Sichtprüfung: alle 8 Karten angesehen (S. 1–8). Deutsche Möbel
  durchgehend (Masthead, Fußzeile, Seitenzeile, Anweisungen, Glossar,
  Leserecke, Antwortschlüssel); portugiesischer Fließtext, Zahlen,
  Fakten und Antwortschlüssel unverändert; Bilder + Credits 5/5;
  kein Überlauf, keine Überlappung, kein verirrtes Portugiesisch in
  der Erklärungsebene. Nach fix1 zusätzlich die 5 geänderten Seiten
  als Ausschnitte neu angesehen (P1 título-Brücke, P3 HINWEIS-Kasten,
  P5 Faktenkasten, P7 CARTAS + FRASES, P8 Notizen 34/36/67/68):
  kein Überlauf, keine Überlappung.

## Korrektur fix2 (2026-11-30, nach proofread-round2.md, 1 Fund)

- n1 (`.text.md`, leicht): Zwei Zuordnungsübungen hängten den richtigen
  Lösungsbuchstaben den falschen Definitionstext an (ex. 52–55, 141–142).
  Ursache: Exporter-`match_set` nahm `rights[i]` statt des zum Schlüssel
  gehörenden `rights[ord(k)-ord('a')]` (gleicher Bug wie pt-ko R2-M2).
  Fix: `export_text50_de.py` (Kopie aus `scratch-pt-fanout-A`, nur
  `match_set` geändert, mit Schlüssel-Assertion) + `.text.md` neu
  exportiert. Diff alt→neu = **genau 6 Zeilen** (52 b. a queda para a
  Série B · 53 a. os jogos de uma semana do campeonato · 54 d. quem
  dirige o carro de Fórmula 1 · 55 c. o troféu do campeão · 141 b. o
  troféu do campeão · 142 a. o salário extra de dezembro), alle gegen
  P4-/P8-SVG geprüft; auch die dritte Zuordnungsübung (25–28) gegen den
  Druck geprüft, unverändert korrekt. Antworten-Anhang unverändert
  (nur Schlüssel). Neue `.text.md`: 41.111 Bytes, 1037 Zeilen, sha256
  `298d64ab9962b47a8033b8c3115971cf4160de31eb9f4180629f7cea0316c127`.
- **Kein Re-Render**: Druck- und Web-PDF unverändert (gleiche SHAs wie
  fix1); kein Render-Lock genommen. Alle mechanischen Tore neu
  ausgeführt, ohne Regression: gates.py 17/17 PASS; p8 extract 150/150;
  p8 compare CLEAN (keydiff=[]); freeze baseline 8/8; freeze diff CJK +8
  (alle U+3000), Latein +403 (wie Runde 2); occlusion 0 Flags (NEW 0);
  Druck vs. Web pdftotext byte-identisch (je 48.890 Bytes); P8
  Mindestschrift 9,75pt (beide PDFs); TO-FILL 12×. Log:
  `scratch-pt-de-fix2/FIX2-LOG.md`. Core-pt unberührt (dessen
  `.text.md` trägt denselben Exportfehler; Füllrunde-Entscheidung des
  Koordinators: dort erst im Füllgang neu exportieren + neu prüfen).
- **Nicht fertig**: Eine neue Vollrunde (round3) steht noch aus
  (SOP §8.4).

## Korrektur fix1 (2026-11-30, nach proofread-round1.md, 5 Funde)

- m1 (S. 5, `OS JOVENS EM NÚMEROS`): Zeilen 2–3 auf die portugiesischen
  Originale zurückgesetzt (`A Unesp tem 65.706 candidatos para 5.850
  vagas.` / `A CCXP26 foi de quinta, 3, a domingo, 6.`,
  content56.py facts-Liste). Die deutschen Q67/Q68-Antwortnotizen auf
  S. 8 (`Die Unesp hat …` / `Die CCXP26 ging …`) sind unverändert
  geblieben. Vollständige Nachprüfung mit dem unabhängigen
  `audit_freeze.py` (nicht `freeze_adjudicate2.py`): 40 im Kern
  vorhandene, in der Edition fehlende Body-Literale — alle dokumentierte
  Ausnahmen (vier `E você?`-Anweisungsschwänze, Möbel mit U+3000,
  `As respostas estão na página 8`, P7-`Página`-Tags jetzt `Seite`,
  Modelltext-/Titel-Fragmente); kein weiterer verlorener Fließtext.
- m2 (Aufg. 148, Antwort `798`): **in dieser Ausgabe nicht geändert**
  (Stamm + Antwortnotiz unverändert). Kern-Nachweis, mehrfach geprüft:
  `798`/`R$ 798`/`R$ 189` kommen im Kern nur in Aufg. 148 selbst vor
  (`.text.md` Zeile 1003; Kern-SVGs, Base64-Bilddaten herausgerechnet:
  nur S. 8, 2× `798` = Stamm-Option + Notiz; ausgeschriebene Zahlen
  `cento`/`oitenta`/`noventa`/`setecentos` 0×; `189` sonst nur in
  `1894`). Die Preisspanne ist aus dem Heft nicht herleitbar — das ist
  ein Kern-Fakt, keine Fan-out-Übersetzung; die Entscheidung über eine
  Kern-Ergänzung (Preisspanne im Fließtext nennen) oder eine
  Aufgabenänderung liegt beim Koordinator. Nachweis in
  `scratch-pt-de-fix1/FIX1-LOG.md`.
- m3 (Glossen `árvore`/`acender`): `der geschmückte Weihnachtsbaum`
  und `anzünden` an beiden Stellen (P3 HINWEIS-Kasten + S.-8-Notizen
  34/36, content34.py). Alle übrigen Wortlisten dieser Ausgabe
  durchgelesen (alle `gloss()`/`bridge()`-Strings + alle `=`-Lemma-
  Notizen, 16 Stück): korrektes Deutsch, kein weiterer Fehler.
  `Weihnachtspflanze` / `beginnen lassen` kommen in keinem SVG mehr vor.
- m4 (S. 7, CARTAS): Redaktionsanmerkung nach Berichtsvorschlag
  korrigiert (`… sind keine echten Briefe und keine besten Texte für
  VOL.6 eingetroffen — …`).
- m5 (S. 7, FRASES DA SEMANA): 8× `(Página N)` → `(Seite N)`;
  S.-8-Trennzeichen `— Página n —` (8×) unverändert auf Portugiesisch.
- Zusätzlich (vom vorigen Fixer, übernommen): P1-Brücke
  `título — der Meistertitel` (vorher `der Preis für den Sieger der
  Meisterschaft`).
- Geänderte SVGs/Karten: p1, p3, p5, p7, p8; unverändert: p2, p4, p6
  (byte-identisch mit den Vor-Fix-Hashes). text.md-Diff alt→neu zeigt
  ausschließlich die 13 beabsichtigten Zeilenänderungen.
- Vor-Fix-Produkte (proofread-round1.md, 2026-11-30 16:52): Druck
  13.537.180 B, sha256
  `014ffa6ec0ffcee70edf1adb1edb7dfd8166a96bb9029acb863167d94012318d`;
  Web 1.049.771 B, sha256
  `df79b7bfea8677234f5de183183dc6f71cf538fd0a3bb6fab8afaeb23b7ec91f`.

## Hinweise

- S.-8-Trennzeichen bleibt PT (`— Página n —`), nach W49-Präzedenz.
- Der erste Render der ES-Edition stieß auf Disk quota exceeded (die
  gemeinsame Platte war an ihrer ~105G-Quote); der Render wurde nach
  dem Räumen von 74M altem W47-Freeze-Scratch wiederholt
  (`tools/scratch/freeze-core-de-pre` + `freeze-core-de-post`, beide
  nur build-copy- + SVG-Reproduktionen; ihre Urteils-JSONs blieben).
  Diese Edition war nicht betroffen (vor dem Quoten-Vorfall gerendert).
