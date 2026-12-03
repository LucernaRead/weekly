# PROOFREAD — RUNDE 2 (unabhängig, neu) — A Lucerna VOL.7 (2026-W50)

**Ausgabe:** 2026-W50, Woche 7.–13. Dezember 2026 · **VOL.7** · Zielsprache Portugiesisch, Lesersprache Deutsch
**Prüfer:** unabhängig (ohne Bezug zum Bau) · **Datum:** 2026-11-30 (23:00–23:55 UTC)
**Geprüftes Objekt (fix1-Produkte):** Druck-PDF `A-Lucerna-VOL7.pdf`
(13.537.082 B, 8 S., sha256 `c5d59a0d3c775d61e833e1bc9ef97118b3341394ba4f0d53fe9af4e00df0d647`),
Web-PDF `2026-w50-pt-de.web.pdf` (1.049.678 B, 8 S., sha256
`5a227997928af55466bcc7605f6b8711644cb7c32749c549dc324574bfef5be6`),
`2026-w50-pt-de.text.md` (41.111 B, 1.037 Zeilen, sha256
`f0a1f26dabd9cef82e1e1d0346faea6f3affc23b685c80bc1d18d173b1c8c828`).
Alle drei Hashes stimmen mit dem KIT überein — die geprüften Dateien sind
die ausgelieferten fix1-Produkte.
**Methode:** Volltext aus den 8 SVG (Dokumentreihenfolge) + `pdftotext`
beider PDFs vollständig gelesen; 8 Cards einzeln angesehen; alle 150
Antworten gegen Aufgabenstellung, Text und Tabellen neu hergeleitet
(inkl. Stamm/Anmerkung-Abgleich nach der Q75-Lehre); Daten/Wochentage
mit `date` (America/Sao_Paulo) geprüft; Kernfakten extern neu verifiziert
(Websuche + eigene Sonnenstandsrechnung für den Solstiz); Freeze-Diff,
P8-Vergleich, Gates und Occlusion-Audit unabhängig neu ausgeführt;
Removed-Liste des Freeze-Diffs vollständig von Hand durchgeprüft
(Adjudication aus eigener Anschauung, nicht aus `freeze_adjudicate2.py`
übernommen). Kein Baukode wurde geändert — nur dieser Bericht.
**Hinweis zur Vorgeschichte:** Der erste Versuch dieser Runde (voriger
Koordinator, abgebrochen 21:26 UTC) hat keine Ergebnisse hinterlassen;
diese Runde wurde von Grund auf neu gemacht, keine seiner Dateien wurde
als Beleg verwendet.

## Fazit

**NICHT FERTIG — 1 neues Problem (0 mittlere + 1 kleineres).**
Alle fünf fix1-Korrekturen sind in den Renderprodukten bestätigt; die
Druckausgabe ist fehlerfrei. Der eine neue Fund liegt ausschließlich in
der exportierten `.text.md` (Website-Textfassung): In zwei
Zuordnungsübungen hängt der Export an den richtigen Lösungsbuchstaben
den falschen Definitionstext (6 Zeilen). Die Druckausgabe, die P8
und die Antworten sind davon nicht betroffen.
**m2 (Aufg. 148, Antwort 798) ist nach Koordinator-Entscheidung kein
Fehlpunkt dieser Runde** (bekannte leichte Einschränkung, keine
Kernänderung, keine Kaskade); der Nachweis wurde hier nur neu verifiziert
(s. unten, «fix1-Verifikation / m2»).
Der Bauer muss korrigieren und eine neue vollständige Prüfrunde einreichen
(SOP §8.4: jeder Fund → Quelle korrigieren → neu rendern → neue
Vollrunde; erst eine Vollrunde mit null Funden gilt als fertig).

## fix1-Verifikation (auf den Renderprodukten bestätigt)

**m1 — P5 «OS JOVENS EM NÚMEROS» wieder einheitlich Portugiesisch ✓**
- P5-SVG: alle drei Zeilen portugiesisch, wörtlich wie im Kern:
  «A Fuvest tem cerca de 31,7 mil convocados para a 2ª fase.» /
  «A Unesp tem 65.706 candidatos para 5.850 vagas.» /
  «A CCXP26 foi de quinta, 3, a domingo, 6.» (auch im Print-Text so).
- Die deutschen Sätze kommen auf P5 0× vor; auf P8 stehen sie
  unverändert als Antwortanmerkungen 67/68 («Die Unesp hat 65.706
  Bewerber für 5.850 Plätze.» / «Die CCXP26 ging von Donnerstag, 3.,
  bis Sonntag, 6.»). Die Freeze-Removed-Liste der P5 enthält die
  Faktenzeilen nicht mehr — die Wiederherstellung ist auch aus
  Freeze-Sicht bestätigt.

**m3 — Zwei deutsche Glossen korrigiert ✓**
- «árvore — der geschmückte Weihnachtsbaum» und «acender — anzünden»,
  jeweils an beiden Stellen: P3-HINWEIS-Kasten und P8-Anmerkungen 34/36
  (SVG + Print-Text geprüft).
- «Weihnachtspflanze» / «beginnen lassen»: 0 Vorkommen in allen 8 SVG.

**m4 — P7 CARTAS, Redaktionsanmerkung ✓**
- Gedruckt (SVG + Card P7): «Anmerkung der Redaktion: Bis zum
  Redaktionsschluss sind keine echten Briefe und keine besten Texte für
  VOL.6 eingetroffen — das Beispiel bleibt; das Versprechen gilt für
  VOL.8.» — Verb + zweites «keine» vorhanden.

**m5 — P7 FRASES, Seitenangaben ✓**
- 8× «(Seite N)» in den deutschen Glossen (Seite 1/1/2/3/4/5/6/3);
  kein «(Página N)» mehr auf P7.
- P8-Trennzeichen «— Página n —» 8× unverändert auf Portugiesisch
  (SVG + Print-Text gezählt).

**m2 — Aufg. 148, Antwort 798: Nachweis neu geprüft, kein Fehlpunkt
(nach Koordinator-Entscheidung) ✓**
- Volltextsuche über alle 8 SVG: «798» nur 2×, beide auf P8 (Stamm
  «A. 798» + Anmerkung «R$ 189 bis R$ 798»); «R$ 189» nur in Aufg. 148;
  «189» sonst nur in «1894» (Ferrigno-Gemälde). Der Kern P5 enthält
  nur die Tage, keine Preise — die Preisspanne ist aus dem Heft nicht
  herleitbar. Das ist so, wie der Koordinator es als bekannte leichte
  Einschränkung eingestuft hat.
- Extern bestätigt, dass die Zahl stimmt: Die CBF-Ticketpreise der
  Finalpartie liegen bei R$ 189–R$ 798 (CBF-Meldung 23.11.2026,
  bestätigt von mehreren Quellen). 798 ist im gegebenen
  Zwei-Auswahl-Stamm (A. 798 / B. 100) die einzige sinnvolle
  Obergrenze — die Antwort ist richtig, nur im Heft unbelegt.

**Unveränderte Seiten:** p2/p4/p6-SVG sind byte-identisch mit den
Vor-Fix-Hashes aus dem FIX1-LOG
(p2 `5de30e00…`, p4 `c71f2dae…`, p6 `8b50358e…`); geänderte Seiten
p1/p3/p5/p7/p8 haben die im FIX1-LOG angegebenen neuen Hashes.

## Neuer Fund

### KLEIN

**n1 — `.text.md`: In zwei Zuordnungsübungen hängt der Export an den
richtigen Buchstaben den falschen Definitionstext (6 Zeilen).**
- Position: `2026-w50-pt-de.text.md`, Zeilen 503–509 (Aufg. 52–55,
  S. 4) und 987–993 (Aufg. 141–144, S. 8).
- Befund: Die Lösungsbuchstaben stimmen (52. b · 53. a · 54. d ·
  55. c · 141. b · 142. a · 143. c · 144. d — identisch mit P8 und mit
  dem Antworten-Anhang). Aber der jeweils dahinter stehende
  Definitionstext ist der falsche: der Export hängt die Definitionen
  in Druckreihenfolge (a, b, c, d) an die Wörter in Aufgabenreihenfolge
  an, statt den Text des richtigen Buchstabens zu nehmen. Konkret:
  - «52. o rebaixamento — b. os jogos de uma semana do campeonato»
    (richtig wäre: b. a queda para a Série B);
  - «53. a rodada — a. a queda para a Série B» (richtig: a. os jogos
    de uma semana do campeonato);
  - «54. o piloto — d. o troféu do campeão» (richtig: d. quem dirige
    o carro de Fórmula 1);
  - «55. a taça — c. quem dirige o carro de Fórmula 1» (richtig:
    c. o troféu do campeão);
  - «141. a taça — b. o salário extra de dezembro» (richtig:
    b. o troféu do campeão);
  - «142. o 13º salário — a. o troféu do campeão» (richtig:
    a. o salário extra de dezembro).
  143/144 sind zufällig richtig (Buchstabe und Druckreihenfolge fallen
  dort zusammen). Die Druckausgabe ist korrekt: Auf P4 stehen die
  Optionen a. os jogos / b. a queda / c. o troféu / d. quem dirige,
  auf P8 a. o salário extra / b. o troféu / c. a luz / d. a queda —
  jeweils mit den richtigen Schlüsseln (P8-Anmerkungen 52–55, 141–144).
  Die `.text.md` enthält keine separate Optionsliste — der Leser der
  Website-Textfassung sieht nur die falschen Paarungen (z. B. liest er
  «taça = o salário extra de dezembro»).
- Herkunft: Derselbe Fehler steht zeilenidentisch in der Kern-
  `.text.md` (`2026-w50-pt-pt.text.md`, Zeilen 503–509, 987–993) —
  ein Exportfehler des Kerns, vom Fan-out unverändert übernommen.
  Bei der dritten Zuordnungsübung (25–28) ist der Fehler unsichtbar,
  weil die richtigen Buchstaben dort in der Reihenfolge a, b, c, d
  stehen.
- Korrektur: Exportcode berichtigen (Definitionstext des
  Lösungsbuchstabens nehmen, nicht den Text in Druckreihenfolge) und
  die `.text.md` neu exportieren; danach die 5 Zuordnungsübungen
  (25–28, 52–55, 70–75 sind Ausfüllen, 97–100 Ausfüllen, 141–144)
  in der `.text.md` gegen Druck + P8 abgleichen.

## Geprüft und bestanden (Vollrunde, Runde 2)

- **Nummerierung:** 1–150 lückenlos (`p8.py extract --total 150` =
  150/150; Verteilung P1 1–10 · P2 11–28 · P3 29–46 · P4 47–64 ·
  P5 65–82 · P6 83–100 · P7 101–112 · P8 113–150).
- **Antworten:** alle 150 eine nach der anderen gegen Aufgabenstellung,
  Text und Tabellen neu hergeleitet — **alle Schlüssel und alle
  Anmerkungen korrekt**, außer dem oben gelisteten `.text.md`-Export-
  fehler (n1, Druckausgabe nicht betroffen) und der bekannten
  m2-Einschränkung. Stamm/Anmerkung-Abgleich (Q75-Lehre): kein Fall
  von Infinitiv im Stamm vs. Gerundium in der Anmerkung o. ä.; die
  Lemma-Glossen (z. B. 72 «convocado = der Kandidat …» bei Stamm
  «convocados», 75 «portão = der Eingang …» bei Stamm «portões»)
  folgen der einheitlichen Konvention dieser Ausgabe und des Kerns;
  die Schlüssel selbst stehen im geforderten Numerus. Die
  Zuordnungsübungen sind im Druck korrekt zugeordnet (52–55, 141–144
  gegen die gedruckten Optionslisten geprüft; 25–28, 70–75, 97–100
  ebenfalls).
- **P8-Anmerkungen vollständig deutsch:** Alle 150 Anmerkungen
  durchgelesen; kein portugiesischer Erklärungssatz übrig. Insbesondere
  die acht aus pt-zh/pt-ko bekannten Risikostellen sind hier deutsch:
  20. «cai — cair, Gegenwart, ele-Form: cai», 36. «acender — acender =
  anzünden», 40./43. «acendeu — acender, Vergangenheit, ela-Form:
  acendeu», 41. «abriu — abrir, Vergangenheit, ele-Form: abriu»,
  74. «chamada — chamada = die Liste der Zugelassenen»,
  76. «começará — começar, Futur: começará», 95. «acompanha —
  acompanhar, Gegenwart: acompanha». Maschinelle Suche nach
  portugiesischen Erklärungsmarkern («no presente», «no passado»,
  «no futuro», «= o/a/os», «futuro do subjuntivo» u. ä.) in den
  P8-Anmerkungen: 0 Treffer. Portugiesisch steht auf P8 nur als
  zitierter Stamm bzw. als Modellsatz in den Anmerkungen 44–46, 133–140
  (dort mit deutscher Grammatikbezeichnung, wie im Kern).
- **`.text.md` Answers-Anhang:** 150/150 Einträge vorhanden; die
  Schlüssel stimmen mit den P8-Schlüsseln überein (programmatisch
  verglichen; 150. ist der Mustertext-Verweis «✓ Mustertext unten
  (85 Wörter)»).
- **Daten und Wochentage:** alle mit `date` (America/Sao_Paulo)
  geprüft — 28. Nov Sa · 29. Nov So · 30. Nov Mo · 2. Dez Mi ·
  3. Dez Do · 5. Dez Sa · 6. Dez So · 7. Dez Mo · 8. Dez Di ·
  9. Dez Mi · 10. Dez Do · 11. Dez Fr · 12. Dez Sa · 13. Dez So ·
  15. Dez Di · 16. Dez Mi · 17. Dez Do · 18. Dez Fr · 20. Dez So ·
  21. Dez Mo · 25. Dez Fr · 26. Dez Sa · 27. Dez So · 30. Dez Mi ·
  3. Jan 2027 So · 6. Jan 2027 Mi · 26. Jan 2027 Di · 27. Jan 2027 Mi ·
  1. Nov So · 20. Nov Fr · 11. Feb 2027 Do. «Qui 10 — faltam 15 dias
  para o Natal» ✓ (10. → 25. Dez = 15 Tage).
- **Arithmetik:** Mindestlohn 1.621 × 1,0493 × 1,023 = 1.740,04 →
  R$ 1.741 ✓; 120/1.621 = 7,40 % ✓. Mustertext Aufg. 150: 85 Wörter
  nach dem im KIT erklärten Kriterium (ohne isolierten Gedankenstrich;
  86 mit ihm, 84 ohne ihn und ohne «×») — in 80–100 bei jeder Zählung ✓.
- **Fakten, extern neu verifiziert (diese Runde):** Libertadores-Finale
  Palmeiras 1–0 Estudiantes, Sosa 52', Centenário, 28. Nov, 4. Titel
  (1999/2020/2021/2026), Anstoß 17h · Flamengo 81 Punkte nach Runde 37
  (2–2 Coritiba), Palmeiras 74, 10. Titel, Runde 38 Mi 2., 21h30, alle
  10 Partien (Palmeiras × Coritiba im Nubank Parque, Grêmio × Mirassol,
  Cruzeiro × Internacional, Flamengo × Chapecoense im Maracanã) ·
  Copa-Finale Grêmio × Palmeiras, So 6., 16h, Mané Garrincha, erste
  Finalpartie in jogo único in 38 Ausgaben, Ticketpreise R$ 189–798
  (CBF) · Fuvest 2. Phase 6./7. Dez, 31.682 convocados («cerca de
  31,7 mil»), 80 Fragen 1. Phase, Orte 20. Nov, Tor 12h/13h, Prova
  13h, 4 Stunden, 10 + Redação / 12 Fragen, Kompetenzprüfungen 8.–11.
  Dez, 1. chamada 26. Jan 2027, Fortaleza erstmals Prüfungsstadt ·
  Unesp 65.706 Kandidaten / 5.850 vagas, Medizin 90→105, 1. Phase
  22. Nov, Ergebnis 7. Dez, 2. Phase 13./14. Dez (36 Fragen + Redação,
  35 Städte), Endergebnis 27. Jan 2027 · CCXP26 3.–6. Dez, São Paulo
  Expo, Elijah Wood + Christopher Lloyd, LOTR-25-Jahre-Panel Fr 4.,
  Samuel L. Jackson + Stallone Sa 5., Marta / Frauen-WM So 6., Samstag
  ausverkauft · Mindestlohn R$ 1.741 (PLOA 2027, PLN 24/2026, gesendet
  31. Aug; INPC 4,93 % + PIB 2025 2,3 %; offiziell erst per Dekret) ·
  Ibirapuera-Baum 57 m, 5. Dez 19h, Portões 9–10, Feuerwerk,
  «Vingadores: Doutor Destino», >200.000 LEDs, bis 3. Jan 2027;
  Villa-Lobos 55 m · Natal Iluminado ab 27. Nov, Praça da Sé, 23-m-
  Baum Viaduto do Chá, Eisbahn Praça do Patriarca, Lichttunnel
  Viaduto Santa Ifigênia, bis 6. Jan 2027 · 13º: 1. Rate 30. Nov,
  2. Rate 18. Dez (20. Dez ist Sonntag), IR-Regel bis R$ 5 mil
  (Lei 15.270/2025, «em regra» keine Retention), INSS 7,5–14 %,
  INSS-13º vorgezogen Apr–Jun, Neuzugänge ab Mai 24. Nov–7. Dez ·
  13 Hauptstädte 8. Dez (Aracaju, Belém, Belo Horizonte, Boa Vista,
  Cuiabá, João Pessoa, Macapá, Maceió, Manaus, Recife, Salvador,
  São Luís, Teresina — Liste exakt bestätigt) · Enem-Reaplicação
  15./16. Dez (Di/Mi) · F1: Antonelli gewann GP Katar So 29.,
  Bortoleto 10. (15 Punkte, 14. der WM), GP Abu Dhabi So 6., 10h
  (Brasília), Yas Marina, Haas 31 × Audi 29 (2 Punkte Abstand) ·
  Film «Amadeo» (2D, ohne KI, 104 Min, Weltpremiere Shanghai Juni,
  50. Mostra, junger Afrikaner erfindet die Kamera, Brasilien des
  19. Jh.) · Sommersonnenwende Mo 21.: eigene Rechnung (Meeus,
  Sonnenlänge 270°) ergibt 21. Dez 2026, 17:49 Uhr BRT — «17h50»
  im Heft ✓ (eine Websuche dazu schlug fehl: Upstream-Fehler, nicht
  wiederholt; die Rechnung steht für sich).
- **Druck = Web:** `pdftotext` beider PDFs byte-identisch (einfach und
  `-layout`, diff 0); Textschicht in beiden vorhanden (je 48.890 Bytes
  plain); je 8 Seiten; Web-PDF 1.049.678 B < 7 MB; Fußzeile
  «Seite N von 8» in 8/8.
- **S.-8-Mindestschrift:** **9,75 pt** gemessen (PyMuPDF, S. 8 beider
  PDFs; min 9,75, max 34,5) — genau der SOP-§1.1-Mindestwert.
- **Kern eingefroren (eigene Adjudication der Removed-Liste):**
  `freeze.py diff` Kern vs. Ausgabe: hinzugefügte CJK-Zeichen 8, alle
  U+3000 (Möbel-Trennzeichen); 403 hinzugefügte lateinische Strings —
  sämtlich die übersetzte Erklärungsebene. Removed-Liste (318 Strings,
  P1 15 · P2 20 · P3 20 · P4 21 · P5 19 · P6 17 · P7 32 · P8 174) von
  Hand durchgeprüft: Alles ist Erklärungsebene auf Portugiesisch
  (Möbel, Anweisungen, Glossare, FRASES-Glossen, CARTAS-Note) oder
  P8-Antwortanmerkungen, die durch die deutschen Fassungen mit
  identischen Schlüsseln ersetzt wurden (`p8.py compare`: CLEAN,
  keydiff=[]). Kein eingefrorener Kern-Fließtext wurde entfernt.
  Die vier «E você?»-Kästen (P2/P3/P4/P5): Frageteil wörtlich
  vorhanden, nur der Anweisungsschwanz übersetzt (dokumentierte
  Fan-out-Regel). Die 3 auffälligen Added-Strings sind P8-Modellsätze
  (portugiesischer Beispielsatz + deutsche Grammatikbezeichnung,
  wie im Kern).
- **TO-FILL (7 Positionen, 12 Vorkommen):** 12× in SVG wie in der
  `.text.md`, zeichenweise identisch mit dem Kern (diff leer) —
  S. 1×2, S. 4×6, S. 5×4; kein Ergebnis, kein Sieger, kein Datum
  vorweggenommen.
- **P7 «FRASES DA SEMANA»:** 8/8 Zitate wörtlich aus den Texten dieser
  Ausgabe, mit der richtigen Seitenzahl (jeweils gegen S. 1–6 geprüft).
- **Glossare:** S. 2–6, 5 Einträge je Seite (25 gesamt), alle Headwords
  kommen im Text vor.
- **ABSTRACT.txt:** ein deutscher Einzeiler, 489 Bytes, ohne
  ASCII-Anführungszeichen; nur echte Themen dieser Ausgabe (Finale,
  Tetra, Runde 38, Fuvest/Unesp, 2. Rate des 13., Ibirapuera-Baum,
  Mindestlohn R$ 1.741), «Niveaus A2–B2», «150 Übungen», VOL.7.
- **Deutsche Erklärungsebene im Übrigen:** Möbel durchgehend deutsch;
  kein verirrtes Portugiesisch in der Erklärungsebene (Suche nach
  portugiesischen Anleitungssätzen wie «As respostas estão na página»,
  «Leia o texto», «EXPLICAÇÕES EM PORTUGUÊS»: 0 Treffer in den SVG);
  die Abschnittsüberschriften sind wie im Kern portugiesisch
  («COMPLETE AS FRASES», «ESCREVA VOCÊ» — Übungstitel, keine
  Erklärungssprache); kein maschineller Übersetzungsstil in den
  Anweisungstexten.
- **Keine internationale Politik:** Volltextdurchsuchung — keine
  Erwähnung von Kriegen, Geopolitik, Diplomatie oder Parteipolitik.
- **Bilder:** 5/5 PD/CC0 mit Bildunterschrift und Credit (Mané
  Garrincha, Honthorst, Bibliothek, Lusíadas 1572, Rua 25 de Março
  1894); Schnitte visuell geprüft.
- **8 Cards angesehen (S. 1–8):** kein Überlauf, keine Überlappung,
  keine Linie durch Text, kein Text im Fußzeilenband; P3-Wortkasten
  vollständig; S.-4-Tabelle mit allen TO-FILL-Markern lesbar;
  S.-6-Diagramm korrekt (Balken 2027 länger als 2026); S.-8-Antwort-
  bereich endet deutlich vor der Fußzeile. Hinweis (kein Fund): P3 und
  P7 haben größere weiße Flächen in der Seitenmitte (Spalten enden
  früh) — Layout-Luft, kein Defekt.

## Mechanische Tore (unabhängig neu ausgeführt, Ausgänge in
`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-de-proof2/r2/`)

| Tor | Ergebnis |
|---|---|
| `gates.py` (Ausgabe) | **17/17 PASS**, FAILURES: none (`gates-r2.log`) |
| `tools/p8.py extract --total 150` | **PASS** — notierte Menge 150/150 (`p8-extract-r2.log`, `p8-extract-r2.json`) |
| `tools/p8.py compare` (Kern vs. Ausgabe) | **CLEAN** — missing=[] extra_count=0 keydiff=[] (`p8-compare-r2.log`, `p8-compare-r2.json`) |
| `tools/freeze.py baseline` (Kern) | **8/8 SVGs byte-identisch** (`freeze-baseline-r2.log`) |
| `tools/freeze.py diff` (Kern vs. Ausgabe) | 8 CJK (alle U+3000), 403 lateinische Strings, alle Erklärungsebene; Removed-Liste von Hand adjudiziert (`freeze-diff-r2.log`, `freeze-diff-r2.json`, `removed-list-r2.txt`) |
| `tools/occlusion_audit.py` (mit `--core`) | Selftest OK (6 Klassen feuern, Kontrollen still); **0 Flags**; NEW vs. Kern: 0 (`occlusion-r2.log`, `occlusion-r2.json`) |
| Druck vs. Web `pdftotext` | byte-identisch, einfach und `-layout` (diff 0) |
| S.-8-Mindestschrift (PyMuPDF) | **9,75 pt** (beide PDFs; `minfont-r2.log`) |

## Nicht unabhängig neu geprüft in dieser Runde

- Die Dezember-17-Premieren («Vingadores: Doutor Destino» /
  «Duna: Parte Três») und die Details des «Encontro de Natal»
  (Sa 26, Rio) sowie des Réveillon (13 Palcos, >70 Attraktionen)
  wurden in der Kern-Runde 2 extern verifiziert und vom Fan-out nicht
  verändert; sie wurden hier nicht erneut per Websuche geprüft,
  sondern nur auf interne Konsistenz (Daten, Wochentage).
- Das Gemäldedatum Honthorst (1619–1620) wurde nicht extern
  nachgeprüft — für die Aufgabe 128 («um pintor») ist es ohne Belang.
- Die Spotify-Wrapped-Aussage ist im Text ausdrücklich als Vermutung
  der Presse markiert («A imprensa aposta … — é aposta, não anúncio»),
  keine Tatsachenbehauptung.

## Prüfprotokoll

- Volltext aus den 8 SVG (Dokumentreihenfolge) und beiden PDFs gelesen;
  8 Cards einzeln angesehen.
- Alle Daten/Wochentage mit `date` geprüft; alle 150 Antworten neu
  hergeleitet; Mindestlohn-Arithmetik, Mustertext-Wortzahl und
  Solstiz-Zeitpunkt neu berechnet; Kernfakten extern neu verifiziert.
- Werkzeuge vom Prüfer neu ausgeführt (keine Bauerausgabe
  wiederverwendet); Ausgänge in `scratch-pt-de-proof2/r2/`
  (`gates-r2.log`, `p8-extract-r2.log`, `p8-extract-r2.json`,
  `p8-compare-r2.log`, `p8-compare-r2.json`, `freeze-baseline-r2.log`,
  `freeze-diff-r2.log`, `freeze-diff-r2.json`, `removed-list-r2.txt`,
  `occlusion-r2.log`, `occlusion-r2.json`, `minfont-r2.log`,
  `print.txt`, `web.txt`, `print-plain.txt`, `web-plain.txt`,
  `svg-p1-capa.txt`–`svg-p8-avaliacao.txt`, `hashes.txt`, `LOG.md`).
- Keine Renderung durch den Prüfer (nur Lesen + Werkzeuge); keine
  Verwendung der Render-Sperre. Kein Baukode wurde geändert.
