# PROOFREAD — RUNDE 3 (unabhängig, neu) — A Lucerna VOL.7 (2026-W50)

**Ausgabe:** 2026-W50, Woche 7.–13. Dezember 2026 · **VOL.7** · Zielsprache Portugiesisch, Lesersprache Deutsch
**Prüfer:** unabhängig (ohne Bezug zum Bau) · **Datum:** 2026-12-01 (02:00–02:45 UTC)
**Geprüftes Objekt (fix2-Produkte):** Druck-PDF `A-Lucerna-VOL7.pdf`
(13.537.082 B, 8 S., sha256 `c5d59a0d3c775d61e833e1bc9ef97118b3341394ba4f0d53fe9af4e00df0d647`),
Web-PDF `2026-w50-pt-de.web.pdf` (1.049.678 B, 8 S., sha256
`5a227997928af55466bcc7605f6b8711644cb7c32749c549dc324574bfef5be6`),
`2026-w50-pt-de.text.md` (41.111 B, 1.037 Zeilen, sha256
`298d64ab9962b47a8033b8c3115971cf4160de31eb9f4180629f7cea0316c127`).
Alle drei Hashes stimmen mit dem KIT und der Vorgabe überein — die geprüften
Dateien sind die ausgelieferten fix2-Produkte.
**Methode:** Volltext aus den 8 SVG (Dokumentreihenfolge) + `pdftotext`
beider PDFs vollständig gelesen; 8 Cards einzeln angesehen; alle 150
Antworten gegen Aufgabenstellung, Text und Tabellen neu hergeleitet
(inkl. Stamm/Anmerkung-Abgleich nach der Q75-Lehre); Daten/Wochentage
mit `date` (America/Sao_Paulo) geprüft; Arithmetik und Mustertext-Wortzahl
neu berechnet; fix2-Diff (fix1-`.text.md` → fix2-`.text.md`) Zeile für Zeile
gegen die gedruckten Optionen und die S.-8-Schlüssel geprüft; `.text.md`
-Anhang 150/150 programmatisch gegen S. 8 verglichen; Wort-Multimengen-
Abgleich `.text.md` vs. Drucktext; Freeze-Diff, P8-Vergleich, Gates,
Occlusion-Audit und Overflow-Sweep unabhängig neu ausgeführt;
Removed-Liste des Freeze-Diffs vollständig von Hand durchgeprüft.
Kein Baukode wurde geändert — nur dieser Bericht.
**Hinweis zur Vorgeschichte:** Der erste Versuch dieser Runde (abgebrochen
2026-11-30 23:59 UTC) hinterließ nur Gates + Extraktionen in
`scratch-pt-de-proof3/r3/`; seine `freeze.py baseline`- und `p8.py
compare`-Aufrufe scheiterten an falschen Argumenten (Usage-Fehler im Log)
und lieferten keine Ergebnisse. Diese Runde wurde von Grund auf neu gemacht;
keine seiner Dateien wurde als Beleg verwendet.

## Fazit

**FERTIG — 0 Probleme (0 mittlere + 0 kleinere).**
Die fix2-Korrektur ist korrekt und vollständig; alle fünf fix1-Korrekturen
sind weiterhin in den Renderprodukten; die Druckausgabe, die P8 und die
`.text.md` sind fehlerfrei. Ein volles, unabhängiges Prüfungsrunde mit null
Funden liegt vor — die Ausgabe gilt nach SOP §8.4 als **定稿 (fertig zur
Auslieferung)**.
**m2 (Aufg. 148, Antwort 798) bleibt nach Koordinator-Entscheidung kein
Fehlpunkt dieser Runde** (bekannte leichte Einschränkung, keine
Kernänderung); der Nachweis wurde hier erneut verifiziert (s. unten).

## fix2-Verifikation (auf den Renderprodukten + `.text.md` bestätigt)

**n1 — Die 6 Zeilen sind korrigiert, jeweils mit dem Text des richtigen
Buchstabens ✓**
- Diff fix1-`.text.md` → fix2-`.text.md` = **genau 6 Zeilen** (6 gelöscht +
  6 eingefügt, Zeilen 503/505/507/509/987/989; Bytezahl und Zeilenzahl
  unverändert 41.111 B / 1.037 Zeilen).
- Gegen die gedruckten Optionslisten geprüft: P4 (SVG) a. os jogos de uma
  semana do campeonato / b. a queda para a Série B / c. o troféu do campeão
  / d. quem dirige o carro de Fórmula 1; P8 (SVG) a. o salário extra de
  dezembro / b. o troféu do campeão / c. a luz que se acende no Advento /
  d. a queda para a Série B.
- Neue Paarungen in der `.text.md`: 52. b. a queda para a Série B ·
  53. a. os jogos de uma semana do campeonato · 54. d. quem dirige o carro
  de Fórmula 1 · 55. c. o troféu do campeão · 141. b. o troféu do campeão ·
  142. a. o salário extra de dezembro — alle sechs stimmen mit Druck und
  mit den S.-8-Schlüsseln (52. b · 53. a · 54. d · 55. c · 141. b · 142. a ·
  143. c · 144. d) überein.
- Die dritte Zuordnungsübung (25–28) ist unverändert richtig
  (a/b/c/d in Reihenfolge); 143/144 waren schon richtig und blieben es.
- Der `.text.md`-Antwortenanhang wurde programmatisch gegen die S. 8
  verglichen: **150/150 Schlüssel stimmen überein** (150. ist der
  Mustertext-Verweis «✓ Mustertext unten (85 Wörter)»).

## fix1-Verifikation (weiterhin in den Renderprodukten)

**m1 — P5 «OS JOVENS EM NÚMEROS» wieder einheitlich Portugiesisch ✓**
- P5-SVG + Card: alle drei Zeilen portugiesisch, wörtlich wie im Kern;
  die deutschen Sätze kommen auf P5 0× vor und stehen unverändert nur als
  S.-8-Antwortanmerkungen 67/68.

**m3 — Zwei deutsche Glossen korrigiert ✓**
- «árvore — der geschmückte Weihnachtsbaum» und «acender — anzünden»,
  jeweils an beiden Stellen: P3-HINWEIS-Kasten und P8-Anmerkungen 34/36
  (SVG + Print-Text geprüft).
- «Weihnachtspflanze» / «beginnen lassen»: 0 Vorkommen in allen 8 SVG und
  in der `.text.md`.

**m4 — P7 CARTAS, Redaktionsanmerkung ✓**
- Gedruckt (SVG + Card P7): «Anmerkung der Redaktion: Bis zum
  Redaktionsschluss sind keine echten Briefe und keine besten Texte für
  VOL.6 eingetroffen — das Beispiel bleibt; das Versprechen gilt für
  VOL.8.» — Verb + zweites «keine» vorhanden (auch in der `.text.md`).

**m5 — P7 FRASES, Seitenangaben ✓**
- 8× «(Seite N)» in den deutschen Glossen (Seite 1/1/2/3/4/5/6/3), auch in
  der `.text.md`; kein «(Página N)» mehr auf P7.
- P8-Trennzeichen «— Página n —» 8× unverändert auf Portugiesisch
  (Print-Text gezählt); die 4 «(Página …)»-Vorkommen in der `.text.md`
  sind Bildunterschriften-Querverweise (S. 1), wie im Druck.

**m2 — Aufg. 148, Antwort 798: Nachweis neu geprüft, kein Fehlpunkt
(nach Koordinator-Entscheidung) ✓**
- Volltextsuche über alle 8 SVG: «798» nur 2×, beide auf S. 8 (Stamm
  «A. 798» + Anmerkung «R$ 189 bis R$ 798»); «R$ 189» nur in Aufg. 148;
  «189» sonst nur in «1894» (Ferrigno-Gemälde). Die Preisspanne ist aus
  dem Heft nicht herleitbar — das ist so, wie der Koordinator es als
  bekannte leichte Einschränkung eingestuft hat. Die Antwort ist im
  gegebenen Zwei-Auswahl-Stamm (A. 798 / B. 100) die einzige sinnvolle
  Obergrenze.
- **Unveränderte Seiten:** Druck- und Web-PDF-Hashes sind identisch mit
  den fix1-Produkten aus Runde 2 (c5d59a0d… / 5a227997…); die 8 SVG sind
  seit fix1 unberührt.

## Geprüft und bestanden (Vollrunde, Runde 3)

- **Nummerierung:** 1–150 lückenlos (`p8.py extract --total 150` =
  150/150; Verteilung P1 1–10 · P2 11–28 · P3 29–46 · P4 47–64 ·
  P5 65–82 · P6 83–100 · P7 101–112 · P8 113–150).
- **Antworten:** alle 150 eine nach der anderen gegen Aufgabenstellung,
  Text und Tabellen neu hergeleitet — **alle Schlüssel und alle Anmerkungen
  korrekt**, außer der bekannten m2-Einschränkung. Stamm/Anmerkung-Abgleich
  (Q75-Lehre): kein Fall von Infinitiv im Stamm vs. Gerundium in der
  Anmerkung o. ä.; die Lemma-Glossen (z. B. 72 «convocado = der Kandidat
  …» bei Stamm «convocados», 75 «portão = der Eingang …» bei Stamm
  «portões») folgen der einheitlichen Konvention dieser Ausgabe und des
  Kerns; die Schlüssel selbst stehen im geforderten Numerus (72.
  convocados, 75. portões). Die Zuordnungsübungen sind im Druck korrekt
  zugeordnet (25–28, 52–55, 141–144 gegen die gedruckten Optionslisten
  geprüft).
- **P8-Anmerkungen vollständig deutsch:** Alle 150 Anmerkungen
  durchgelesen; kein portugiesischer Erklärungssatz übrig. Maschinelle
  Suche nach portugiesischen Erklärungsmarkern («As respostas estão na
  página», «Leia o texto», «EXPLICAÇÕES EM PORTUGUÊS», «no presente»,
  «no passado», «no futuro») in den SVG: 0 Treffer. Portugiesisch steht
  auf S. 8 nur als zitierter Stamm bzw. als Modellsatz in den Anmerkungen
  44–46, 133–140 (dort mit deutscher Grammatikbezeichnung, wie im Kern).
- **Daten und Wochentage:** alle mit `date` (America/Sao_Paulo)
  geprüft — 28. Nov Sa · 29. Nov So · 30. Nov Mo · 2. Dez Mi ·
  3. Dez Do · 5. Dez Sa · 6. Dez So · 7. Dez Mo · 8. Dez Di ·
  9. Dez Mi · 10. Dez Do · 11. Dez Fr · 12. Dez Sa · 13. Dez So ·
  15. Dez Di · 16. Dez Mi · 17. Dez Do · 18. Dez Fr · 20. Dez So ·
  21. Dez Mo · 25. Dez Fr · 26. Dez Sa · 27. Dez So · 30. Dez Mi ·
  3. Jan 2027 So · 6. Jan 2027 Mi · 26. Jan 2027 Di · 27. Jan 2027 Mi ·
  1. Nov So · 20. Nov Fr · 11. Feb 2027 Do. «Qui 10 — faltam 15 dias
  para o Natal» ✓ (10. → 25. Dez = 15 Tage). Wochentagsbehauptungen der
  deutschen Anmerkungen: 11 («der 20. auf einen Sonntag fällt» ✓),
  30 («Samstag, 5.» ✓), 47 («Mittwoch, 2.» ✓), 51 («Sonntag, 6.» ✓),
  92/121 («Freitag, 18.» ✓), 118 («Sonntag, 13.» ✓), 120 («Sonntag,
  6. Dezember» ✓). «A PRÓXIMA SEMANA» (VOL.8): 20. Dez So · 21. Dez Mo ·
  15. Dez Di · 16. Dez Mi · 17. Dez Do · 26. Dez Sa · 25. Dez Fr — alle ✓.
- **Arithmetik:** Mindestlohn 1.621 × 1,0493 × 1,023 = 1.740,04 →
  R$ 1.741 ✓; 120/1.621 = 7,40 % ✓. Mustertext Aufg. 150: 85 Wörter
  nach dem im KIT erklärten Kriterium (ohne isolierten Gedankenstrich;
  86 mit ihm, 84 ohne ihn und ohne «×») — in 80–100 bei jeder Zählung ✓.
- **Druck = Web:** `pdftotext` beider PDFs byte-identisch (einfach und
  `-layout`, diff 0); Textschicht in beiden vorhanden (je 48.890 Bytes
  plain); je 8 Seiten; Web-PDF 1.049.678 B < 7 MB; Fußzeile
  «Seite N von 8» in 8/8.
- **S.-8-Mindestschrift:** **9,75 pt** gemessen (PyMuPDF, S. 8 beider
  PDFs; min 9,75, max 34,5) — genau der SOP-§1.1-Mindestwert.
- **Kern eingefroren (eigene Adjudication der Removed-Liste):**
  `freeze.py diff` Kern vs. Ausgabe: hinzugefügte CJK-Zeichen 8, alle
  U+3000 (Möbel-Trennzeichen); 403 hinzugefügte lateinische Strings —
  sämtlich die übersetzte Erklärungsebene (identische Werte wie Runde 2).
  Removed-Liste (318 Strings, P1 15 · P2 20 · P3 20 · P4 21 · P5 19 ·
  P6 17 · P7 32 · P8 174) von Hand durchgeprüft: Alles ist
  Erklärungsebene auf Portugiesisch (Möbel, Anweisungen, Glossare,
  FRASES-Glossen, CARTAS-Note) oder S.-8-Antwortanmerkungen, die durch
  die deutschen Fassungen mit identischen Schlüsseln ersetzt wurden
  (`p8.py compare`: CLEAN, keydiff=[]). Kein eingefrorener Kern-Fließtext
  wurde entfernt. Die vier «E você?»-Kästen (P2/P3/P4/P5): Frageteil
  wörtlich vorhanden, nur der Anweisungsschwanz übersetzt (dokumentierte
  Fan-out-Regel). Die alten portugiesischen Glossen 34/36 («a planta
  enfeitada de Natal», «fazer a luz começar») stehen in der Removed-Liste
  — ersetzt durch die korrigierten deutschen Glossen.
- **TO-FILL (7 Positionen, 12 Vorkommen):** 12× in SVG wie in der
  `.text.md`, zeichenweise identisch mit dem Kern — S. 1×2, S. 4×6,
  S. 5×4; kein Ergebnis, kein Sieger, kein Datum vorweggenommen.
- **P7 «FRASES DA SEMANA»:** 8/8 Zitate wörtlich aus den Texten dieser
  Ausgabe, mit der richtigen Seitenzahl (jeweils gegen S. 1–6 geprüft).
- **Glossare:** S. 2–6, 5 Einträge je Seite (25 gesamt), alle Headwords
  kommen im Text vor.
- **`.text.md` vs. Druck:** Wort-Multimengen-Abgleich (Körper ohne
  Antwortenanhang vs. Drucktext): Die einzigen Differenzen sind by
  design — die S.-8-Anmerkungen (deutsch, im `.text.md`-Anhang nur als
  Schlüssel), Fußzeilen, Badges und Anweisungslabels; kein
  portugiesisches Inhaltswort fehlt auf einer Seite.
- **ABSTRACT.txt:** ein deutscher Einzeiler, 489 Bytes, ohne
  ASCII-Anführungszeichen; nur echte Themen dieser Ausgabe (Finale,
  Tetra, Runde 38, Fuvest/Unesp, 2. Rate des 13., Ibirapuera-Baum,
  Mindestlohn R$ 1.741), «Niveaus A2–B2», «150 Übungen», VOL.7.
- **Deutsche Erklärungsebene im Übrigen:** Möbel durchgehend deutsch;
  kein verirrtes Portugiesisch in der Erklärungsebene; die
  Abschnittsüberschriften sind wie im Kern portugiesisch
  («COMPLETE AS FRASES», «ESCREVA VOCÊ» — Übungstitel, keine
  Erklärungssprache); kein maschineller Übersetzungsstil in den
  Anweisungstexten. Die drei P7-Zusammenfassungen (A2/B1/B2) sind
  korrektes Deutsch und inhaltlich richtig.
- **Keine internationale Politik:** Volltextdurchsuchung — keine
  Erwähnung von Kriegen, Geopolitik, Diplomatie oder Parteipolitik.
- **Bilder:** 5/5 PD/CC0 mit Bildunterschrift und Credit (Mané
  Garrincha, Honthorst, Bibliothek, Lusíadas 1572, Rua 25 de Março
  1894); Schnitte visuell geprüft.
- **8 Cards angesehen (S. 1–8):** kein Überlauf, keine Überlappung,
  keine Linie durch Text, kein Text im Fußzeilenband; P3-Wortkasten
  vollständig; S.-4-Tabelle mit allen TO-FILL-Markern lesbar;
  S.-5-Zahlenkasten einheitlich portugiesisch (fix1-m1 auch visuell
  bestätigt); S.-6-Diagramm korrekt (Balken 2027 länger als 2026);
  S.-8-Antwortbereich endet deutlich vor der Fußzeile. Hinweis (kein
  Fund): P3 und P7 haben größere weiße Flächen in der Seitenmitte
  (Spalten enden früh) — Layout-Luft, kein Defekt.

## Mechanische Tore (unabhängig neu ausgeführt, Ausgänge in
`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-de-proof3/`,
Dateien mit Suffix `-r3b`)

| Tor | Ergebnis |
|---|---|
| `gates.py` (Ausgabe) | **17/17 PASS**, FAILURES: none (`gates-r3b.log`) |
| `tools/p8.py extract --total 150` | **PASS** — notierte Menge 150/150 (`p8-extract-r3b.log`, `p8-extract-r3b.json`) |
| `tools/p8.py compare` (Kern vs. Ausgabe) | **CLEAN** — missing=[] extra_count=0 keydiff=[] (`p8-compare-r3b.log`, `p8-compare-r3b.json`) |
| `tools/freeze.py baseline` (Kern) | **8/8 SVGs byte-identisch**; Kern unberührt (`freeze-baseline-r3b.log`, `freeze-baseline-r3b.json`) |
| `tools/freeze.py diff` (Kern vs. Ausgabe) | 8 CJK (alle U+3000), 403 lateinische Strings, alle Erklärungsebene; Removed-Liste von Hand adjudiziert (`freeze-diff-r3b.log`, `freeze-diff-r3b.json`, `removed-list-r3b.txt`) |
| `tools/occlusion_audit.py` (mit `--core`) | Selftest OK (6 Klassen feuern, Kontrollen still); **0 Flags**; NEW vs. Kern: 0 (`occlusion-r3b.log`, `occlusion-r3b.json`) |
| `sweep_text_overflow.py` (Rechtskante 1890 / y>2690) | **0 Flags** für pt-de und core-pt (`sweep-overflow-r3b.log`) |
| Druck vs. Web `pdftotext` | byte-identisch, einfach und `-layout` (diff 0) |
| S.-8-Mindestschrift (PyMuPDF) | **9,75 pt** (beide PDFs; `minfont-r3.log`) |
| TO-FILL | **12×** (SVG und `.text.md`, identisch mit Kern) |

## Nicht unabhängig neu geprüft in dieser Runde

- Die Kernfakten (Libertadores-Finale, Tabelle nach Runde 37, GP Katar,
  PLOA 2027/PLN 24/2026, Fuvest- und Unesp-Details, 13 Hauptstädte,
  Ibirapuera-Baum, Encontro de Natal, Réveillon, CCXP26-Programm,
  Spotify-Wrapped-Vermutung, Film «Amadeo», Sommersonnenwende) wurden in
  den Kern-Runden 1 und 2 bzw. in Runde 2 dieser Ausgabe extern verifiziert
  und vom Fan-out nicht verändert; sie wurden hier nicht erneut extern
  geprüft, sondern nur auf interne Konsistenz (Daten, Zahlen,
  Aufgabenbezug). Ebenso das Gemäldedatum Honthorst (1619–1620) — für
  Aufgabe 128 ohne Belang.
- Die Dezember-17-Premieren («Vingadores: Doutor Destino» /
  «Duna: Parte Três») wurden in der Kern-Runde 2 extern verifiziert.
- **Bekannt, außerhalb dieser Ausgabe:** Die core-pt-`.text.md` trägt
  denselben 6-Zeilen-Exportfehler (n1) wie hier vor fix2; sie wird per
  Koordinator-Entscheidung erst in der Füllrunde einheitlich neu
  exportiert und neu geprüft. Das ist kein Fund gegen diese Ausgabe.

## Prüfprotokoll

- Volltext aus den 8 SVG (Dokumentreihenfolge, eigene Extraktion
  `extract_svg_r3.py` → `svg-p1-r3.txt`–`svg-p8-r3.txt`) und beiden PDFs
  gelesen; 8 Cards einzeln angesehen.
- Alle Daten/Wochentage mit `date` geprüft; alle 150 Antworten neu
  hergeleitet; Mindestlohn-Arithmetik und Mustertext-Wortzahl neu
  berechnet; fix2-Diff Zeile für Zeile gegen Druck geprüft.
- Werkzeuge vom Prüfer neu ausgeführt (keine Bauerausgabe
  wiederverwendet); Ausgänge in `scratch-pt-de-proof3/`
  (`gates-r3b.log`, `p8-extract-r3b.log/.json`, `p8-compare-r3b.log/.json`,
  `freeze-baseline-r3b.log/.json`, `freeze-diff-r3b.log/.json`,
  `removed-list-r3b.txt`, `occlusion-r3b.log/.json`,
  `sweep-overflow-r3b.log`, `minfont-r3.log`, `print-r3.txt`,
  `web-r3.txt`, `print-r3-layout.txt`, `web-r3-layout.txt`,
  `svg-p1-r3.txt`–`svg-p8-r3.txt`, `LOG.md`).
- Keine Renderung durch den Prüfer (nur Lesen + Werkzeuge); keine
  Verwendung der Render-Sperre. Kein Baukode wurde geändert. Kein
  insert.py, kein Commit, kein Push, kein Discord.
