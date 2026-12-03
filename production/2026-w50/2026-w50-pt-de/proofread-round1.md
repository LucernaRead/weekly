# PROOFREAD — RUNDE 1 (unabhängig) — A Lucerna VOL.7 (2026-W50)

**Ausgabe:** 2026-W50, Woche 7.–13. Dezember 2026 · **VOL.7** · Zielsprache Portugiesisch, Lesersprache Deutsch
**Prüfer:** unabhängig (ohne Bezug zum Bau) · **Datum:** 2026-11-30
**Geprüftes Objekt:** 8 Cards PNG (`cards/`), Druck-PDF `A-Lucerna-VOL7.pdf`
(13.537.180 B, 8 S., sha256 `014ffa6ec0ffcee70edf1adb1edb7dfd8166a96bb9029acb863167d94012318d`),
Web-PDF `2026-w50-pt-de.web.pdf` (1.049.771 B, 8 S., sha256
`df79b7bfea8677234f5de183183dc6f71cf538fd0a3bb6fab8afaeb23b7ec91f`),
8 SVG (`svg/`), `2026-w50-pt-de.text.md`, `ABSTRACT.txt`, KIT des Bauers.
Beide SHA-256 stimmen mit den im KIT angegebenen überein — die geprüften
Dateien sind die ausgelieferten.
**Methode:** Volltext aus den 8 SVG (Dokumentreihenfolge, mit Koordinaten)
+ `pdftotext` beider PDFs vollständig gelesen; 8 Cards einzeln angesehen;
Daten/Wochentage mit `date` (America/Sao_Paulo) geprüft; alle 150 Antworten
eine nach der anderen gegen Aufgabenstellung, Text und Tabellen neu
hergeleitet (inkl. Stamm/Anmerkung-Abgleich nach der Q75-Lehre);
Freeze-Diff, P8-Vergleich, Gates und Occlusion-Audit unabhängig neu
ausgeführt. Kein Baukode wurde geändert — nur dieser Bericht.

## Fazit

**NICHT FERTIG — 5 Probleme (0 mittlere + 5 kleinere).**
Der Bauer muss korrigieren, das Heft neu rendern und eine neue vollständige
Prüfrunde einreichen (SOP §8.4: jeder Fund → Quelle korrigieren →
neu rendern → neue Vollrunde; erst eine Vollrunde mit null Funden gilt
als fertig). Alle 5 Funde liegen in der deutschen Erklärungsebene bzw.
in der vom Kern übernommenen Aufgabenstellung; kein eingefrorener
portugiesischer Kerntext ist verändert.

## Funde

### KLEIN

**m1 — S. 5: Der Kasten «OS JOVENS EM NÚMEROS» mischt Portugiesisch und Deutsch.**
- Position: S. 5, rechte Spalte, Kasten «OS JOVENS EM NÚMEROS», alle drei Zeilen.
- Befund: Zeile 1 steht auf Portugiesisch, Zeilen 2–3 auf Deutsch:
  «A Fuvest tem cerca de 31,7 mil convocados para a 2ª fase.»
  / «Die Unesp hat 65.706 Bewerber für 5.850 Plätze.»
  / «Die CCXP26 ging von Donnerstag, 3., bis Sonntag, 6.»
  Im Kern stehen alle drei Zeilen auf Portugiesisch; in dieser Ausgabe
  sind die anderen Faktkästen («A SEMANA EM NÚMEROS» S. 1, «VOCÊ SABIA?»
  S. 2, «OS DOMINGOS DO ADVENTO» S. 3, «OS NÚMEROS» S. 4, «O CAMINHO ATÉ
  O NÚMERO» / «LER OS NÚMEROS» S. 6) vollständig portugiesisch geblieben.
  Der Freeze-Diff bestätigt die Herkunft: die portugiesischen Originale
  der Zeilen 2–3 («A Unesp tem 65.706 candidatos para 5.850 vagas.»,
  «A CCXP26 foi de quinta, 3, a domingo, 6.») wurden entfernt und durch
  die deutschen Sätze ersetzt — es sind wortwörtlich die
  Antwortanmerkungen der Aufgaben 67/68, die hier als Kastentext
  wiederverwendet wurden; Zeile 1 hat keine solche Entsprechung und blieb
  unübersetzt. Auf dem Card S. 5 ist die Mischung mit bloßem Auge sichtbar.
- Korrektur: den Kasten einheitlich machen — entweder Zeile 1 ebenfalls
  übersetzen («Die Fuvest hat etwa 31.700 Kandidaten für die 2. Phase.»)
  oder Zeilen 2–3 auf Portugiesisch zurücksetzen, wie in den anderen
  Faktkästen.

**m2 — Aufgabe 148: Die Antwort «798» steht nirgends im Heft — sie ist aus
dem Text nicht herleitbar.**
- Position: S. 8, Abschnitt G «NA BILHETERIA», Aufgabe 148:
  «— Os ingressos custam de R$ 189 a R$ ___ . (A. 798 · B. 100)», Antwort
  A, Anmerkung S. 8: «Die Karten kosten von R$ 189 bis R$ 798.»
- Befund: Die Zahl 798 (und die Preisspanne R$ 189–798) kommt im gesamten
  Heft sonst nirgends vor — Volltextsuche über alle 8 SVG: «798» nur in
  Aufgabe 148 selbst und in der Antwort; «ingresso(s)» sonst nur in
  S. 5 («O sábado teve ingressos esgotados», CCXP, ohne Preis) und in
  Aufgabe 111 («Quem ___ (ter) ingresso vai ao estádio»). Der Preis ist
  als Fakt korrekt (Kern-Runde 1: CBF-Preise R$ 189–R$ 798), aber der
  Lernende kann ihn aus dem Heft nicht ableiten — dieselbe Klasse wie
  Kern-m7 (Aufg. 56/115 benutzten «74 pontos», ohne dass das Heft die 74
  je nannte; dort durch Ergänzung in S. 4 «OS NÚMEROS» behoben).
- Korrektur: die Preisspanne im Fließtext nennen (z. B. S. 1 oder S. 4,
  «os ingressos custam de R$ 189 a R$ 798») oder die Aufgabe ändern.

**m3 — Zwei falsche deutsche Glossen: «árvore» und «acender» (jeweils zweimal).**
- Position: S. 3, Kasten «HINWEIS», und S. 8, Antwortanmerkungen 34 und 36
  (dieselben Strings, zweimal gedruckt).
- Befund:
  - «árvore — die geschmückte Weihnachtspflanze» — «Weihnachtspflanze»
    ist kein deutsches Wort für den Baum; der geschmückte Weihnachtsbaum
    heißt «der Weihnachtsbaum». Richtig: «árvore — der geschmückte
    Weihnachtsbaum».
  - «acender — das Licht beginnen lassen» — «das Licht beginnen lassen»
    ist kein Deutsch; «acender» heißt «anzünden» (Kerze/Lichter) bzw.
    «einschalten». Richtig: «acender — anzünden».
  Beide Glossen stehen auch in den Antwortanmerkungen S. 8 («34. árvore —
  árvore = die geschmückte Weihnachtspflanze», «36. acender — acender =
  das Licht beginnen lassen»); eine Korrektur an der Quelle behebt beide
  Stellen.
- Korrektur: Glossen wie oben ersetzen. (Die übrigen Glossen dieser
  Ausgabe sind korrektes Deutsch; geprüft: S. 2, S. 4, S. 5, S. 6.)

**m4 — S. 7, «CARTAS DOS LEITORES»: Die deutsche Redaktionsanmerkung ist ein
verbloser Fragmentsatz mit fehlendem zweitem «keine».**
- Position: S. 7, rechte Spalte, «CARTAS DOS LEITORES», Anmerkungstext:
  «Anmerkung der Redaktion: Bis zum Redaktionsschluss keine echten Briefe
  und besten Texte für VOL.6 — das Beispiel bleibt; das Versprechen gilt
  für VOL.8.»
- Befund: Der Kerntext lautet «Nota da redação: as cartas reais e os
  melhores textos do VOL.6 não chegaram até o fechamento — fica o exemplo,
  e a promessa passa para o VOL.8.» Die deutsche Fassung hat kein Verb
  («eintrafen»/«eingetroffen sind» fehlt) und die Verneinung gilt nur für
  das erste Glied («keine echten Briefe und besten Texte» liest sich als
  «keine echten Briefe und [die] besten Texte»).
- Korrektur: «Anmerkung der Redaktion: Bis zum Redaktionsschluss sind
  keine echten Briefe und keine besten Texte für VOL.6 eingetroffen — das
  Beispiel bleibt; das Versprechen gilt für VOL.8.»

**m5 — S. 7, «FRASES DA SEMANA»: Die Seitenangaben in den deutschen Glossen
stehen 8× auf Portugiesisch.**
- Position: S. 7, «FRASES DA SEMANA», Glossen unter allen 8 Zitaten:
  «Die Schlagzeile der ersten Seite. (Página 1)», «Der vierte
  Libertadores-Titel. (Página 1)», «Das Dezembergeld. (Página 2)»,
  «Die rosa Adventskerze. (Página 3)», «Die letzte Runde des Brasileirão.
  (Página 4)», «Sonntag, der 6., hat zwei Ereignisse. (Página 5)»,
  «Der Mindestlohn 2027. (Página 6)», «Der größte Baum São Paulos.
  (Página 3)».
- Befund: Die Glossensätze selbst sind deutsch, nur der Seitenverweis
  blieb portugiesisch («Página» statt «Seite»). Das ist kein
  Kerntext — die Zitate selbst stehen korrekt auf Portugiesisch —,
  sondern Teil der deutschen Erklärungsebene.
- Korrektur: 8× «(Página N)» → «(Seite N)». Ausdrücklich kein Fund:
  die S.-8-Trennzeichen «— Página n —» bleiben nach KIT-Vermerk
  (W49-Präzedenz) auf Portugiesisch.

## Geprüft und bestanden (Vollrunde, Runde 1)

- **Nummerierung:** 1–150 lückenlos, ohne Fehlen und ohne Wiederholung
  (`p8.py extract --total 150` = 150/150; Verteilung P1 1–10 · P2 11–28 ·
  P3 29–46 · P4 47–64 · P5 65–82 · P6 83–100 · P7 101–112 · P8 113–150).
- **Antworten:** alle 150 eine nach der anderen gegen Aufgabenstellung,
  Text und Tabellen neu hergeleitet — **alle Schlüssel und alle Anmerkungen
  korrekt**, außer den oben gelisteten Punkten. Stamm/Anmerkung-Abgleich
  (Q75-Lehre): kein Fall von Infinitiv im Stamm vs. Gerundium in der
  Anmerkung o. ä.; die Lemma-Glossen (z. B. 72 «convocado = der Kandidat
  …» bei Stamm «convocados», 75 «portão = der Eingang …» bei Stamm
  «portões») folgen der einheitlichen Konvention dieser Ausgabe und des
  Kerns; die Schlüssel selbst (72. convocados, 75. portões) stehen im
  geforderten Numerus.
- **Daten und Wochentage:** alle mit `date` (America/Sao_Paulo) geprüft —
  28. Nov Sa · 29. Nov So · 30. Nov Mo · 2. Dez Mi · 3. Dez Do · 5. Dez Sa ·
  6. Dez So · 7. Dez Mo · 8. Dez Di · 9. Dez Mi · 10. Dez Do · 11. Dez Fr ·
  12. Dez Sa · 13. Dez So · 15. Dez Di · 16. Dez Mi · 17. Dez Do ·
  18. Dez Fr · 20. Dez So · 21. Dez Mo · 25. Dez Fr · 26. Dez Sa ·
  27. Dez So · 30. Dez Mi · 3. Jan 2027 So · 6. Jan 2027 Mi ·
  26. Jan 2027 Di · 27. Jan 2027 Mi. Darunter die Wochentagsbehauptungen
  der deutschen Anmerkungen: 11 («der 20. auf einen Sonntag fällt» ✓),
  30 («Samstag, 5.» ✓), 47 («Mittwoch, 2.» ✓), 51 («Sonntag, 6.» ✓),
  92/121 («Freitag, 18.» ✓), 118 («Sonntag, 13.» ✓), 120 («Sonntag,
  6. Dezember» ✓). «Qui 10 — faltam 15 dias para o Natal» ✓
  (10. → 25. Dez = 15 Tage).
- **Arithmetik:** Mindestlohn 1.621 × 1,0493 × 1,023 = 1.740,036… →
  R$ 1.740,04 → R$ 1.741 ✓; 120/1.621 = 7,40 % ✓. Mustertext Aufg. 150:
  85 Wörter nach dem im KIT erklärten Kriterium (ohne isolierten
  Gedankenstrich; 86 mit ihm, 84 ohne ihn und ohne «×») — in 80–100 bei
  jeder Zählung ✓.
- **Druck = Web:** `pdftotext` beider PDFs byte-identisch (einfach und
  `-layout`, diff 0); Textschicht in beiden vorhanden; je 8 Seiten;
  Web-PDF 1.049.771 B < 7 MB; Fußzeile «Seite N von 8» in 8/8 (PyMuPDF).
- **S.-8-Mindestschrift:** **9,75 pt** gemessen (PyMuPDF, S. 8 beider PDFs;
  min 9,75, max 34,5) — genau der SOP-§1.1-Mindestwert, wie im KIT
  angegeben.
- **Kern eingefroren:** `freeze.py diff` Kern vs. Ausgabe: hinzugefügte
  CJK-Zeichen 8, alle U+3000 (Möbel-Trennzeichen); 409 hinzugefügte
  lateinische Strings — sämtlich die übersetzte Erklärungsebene
  (Möbel, Anweisungen, Glossen, S.-8-Antwortanmerkungen); entfernte
  Strings sind dieselbe Erklärungsebene auf Portugiesisch. Kein
  eingefrorener Kern-String wurde entfernt (Ausnahme wie im KIT
  dokumentiert: die vier «E você?»-Aufforderungen, deren Frageteil
  wörtlich steht und nur der Anweisungsschwanz übersetzt wurde).
- **TO-FILL (7 Positionen, 12 Vorkommen):** alle unverändert und
  zeichenweise identisch mit dem Kern — S. 1×2, S. 4×6, S. 5×4; kein
  Ergebnis, kein Sieger, kein Datum vorweggenommen. Die Füllrunde ist
  der 2026-12-06, nicht diese Aufgabe.
- **P7 «FRASES DA SEMANA»:** 8/8 Zitate wörtlich aus den Texten dieser
  Ausgabe, mit der richtigen Seitenzahl (jeweils gegen S. 1–6 geprüft).
- **Glossare:** S. 2–6, 5 Einträge je Seite (25 gesamt), alle Headwords
  kommen im Text vor; die Zuordnungsübungen (25–28, 52–55, 70–75, 97–100,
  141–144) sind korrekt zugeordnet.
- **Korrekturen der Kern-Runde 1 in dieser Ausgabe bestätigt:** M1
  (Wortkasten S. 3 jetzt einzeilig «árvore · vela · acender · estreia ·
  inventa · Natal», kein loses «Natal» mehr) · m2 (Sosa «aos 52 minutos,
  no segundo tempo») · m3 («empatar → empatou») · m4 («Da redação da
  Lucerna») · m5 (Aufg. 36 «vamos ver a árvore ___ .») · m6 (kein
  verwaister Abschnittstitel mehr: «D AS PALAVRAS» S. 2, «B AS PALAVRAS»
  S. 4, «C O FUTURO DO PRESENTE» S. 5 jeweils mit den Aufgaben in
  derselben Spalte) · m7 («Palmeiras, 74 pontos» in S. 4 «OS NÚMEROS») ·
  m8 (Aufg. 14 B «só em 13 capitais») · m9 (Aufg. 128 «na pintura da
  página 3») · m10 («coroa do Advento» in S. 3 eingeführt) · m11
  («COMPLETE AS FRASES» / «NA BILHETERIA»).
- **Bilder:** 5/5 PD/CC0 mit Bildunterschrift und Credit (Mané Garrincha,
  Honthorst, Bibliothek, Lusíadas 1572, Rua 25 de Março 1894); Schnitte
  visuell geprüft.
- **ABSTRACT.txt:** ein deutscher Einzeiler, 489 Bytes, ohne
  ASCII-Anführungszeichen; nur echte Themen dieser Ausgabe (Finale,
  Tetra, Runde 38, Fuvest/Unesp, 2. Rate des 13., Ibirapuera-Baum,
  Mindestlohn R$ 1.741), «Niveaus A2–B2», «150 Übungen», VOL.7.
- **`.text.md`:** 41.162 Bytes, 1.038 Zeilen; keine portugiesische
  Anweisungszeile übrig («Die Antworten stehen auf Seite 8» 6×);
  TO-FILL 12× enthalten; der gemischte S.-5-Kasten (m1) steht auch hier.
- **Deutsche Erklärungsebene im Übrigen:** Möbel durchgehend deutsch
  (Kopfzeile, Fußzeile, Seitenzeile, Anweisungen, Glossen, Leserecke,
  Antwortschlüssel); kein verirrtes Portugiesisch in der Erklärungsebene
  außer m1 und m5; kein maschineller Übersetzungsstil in den
  Anweisungstexten; die vier «E você?»-Kästen folgen der dokumentierten
  Regel (portugiesische Frage + deutscher Anweisungssatz).
- **Keine internationale Politik:** Volltextdurchsuchung — keine Erwähnung
  von Kriegen, Geopolitik, Diplomatie oder Parteipolitik; GP Abu Dhabi nur
  als Rennen.
- **Niveaus:** alle Aufgaben tragen [A2]/[B1]/[B2]; Progression je Seite
  entspricht dem KIT und dem Verzeichnis «NESTA EDIÇÃO» (S. 1).
- **8 Cards angesehen (S. 1–8):** kein Überlauf, keine Überlappung, keine
  Linie durch Text, kein Text im Fußzeilenband; P3-Wortkasten vollständig;
  S.-4-Tabelle mit allen TO-FILL-Markern lesbar; S.-6-Diagramm korrekt
  (Balken 2027 länger als 2026); S.-8-Antwortbereich endet deutlich vor
  der Fußzeile.

## Mechanische Tore (unabhängig neu ausgeführt, Ausgänge in
`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-de-proof1/`)

| Tor | Ergebnis |
|---|---|
| `gates.py` (Ausgabe) | **17/17 PASS**, FAILURES: none (`gates-rerun.log`) |
| `tools/p8.py extract --total 150` | **PASS** — notierte Menge 150/150 (`p8-extract.log`, `p8-extract.json`) |
| `tools/p8.py compare` (Kern vs. Ausgabe) | **CLEAN** — missing=[] extra_count=0 keydiff=[] (`p8-compare.log`, `p8-compare.json`) |
| `tools/freeze.py diff` (Kern vs. Ausgabe) | 8 CJK (alle U+3000), 409 lateinische Strings, alle Erklärungsebene (`freeze-diff.log`, `freeze-diff.json`) |
| `tools/occlusion_audit.py` (mit `--core`) | Selftest OK (6 Klassen feuern, Kontrollen still); **0 Flags**; NEW vs. Kern: 0 (`occlusion.log`, `occlusion.json`) |
| Druck vs. Web `pdftotext` | byte-identisch, einfach und `-layout` (diff 0) |
| S.-8-Mindestschrift (PyMuPDF) | **9,75 pt** (beide PDFs) |

## Nicht unabhängig neu geprüft in dieser Runde

Die Kernfakten (Libertadores-Finale, Tabelle nach Runde 37, GP Katar,
PLOA 2027/PLN 24/2026, Finalticketpreise, Enem-Wiederholung, Fuvest- und
Unesp-Details, 13 Hauptstädte, Ibirapuera-Baum, Encontro de Natal,
Réveillon) wurden in den Kern-Runden 1 und 2 extern verifiziert und vom
Fan-out nicht verändert; sie wurden hier nicht erneut extern geprüft,
sondern nur auf interne Konsistenz (Daten, Zahlen, Aufgabenbezug).
Ebenso die in Kern-Runde 2 als offen deklarierten Punkte (Film «Amadeo»,
Tagesprogramm CCXP26, IR-Regel des 13., INSS-Termine, Schulkalender SP,
Haas 31 × Audi 29, Spiele der Runde 38, Villa-Lobos-Baum, Natal
Iluminado, Sommersonnenwende) — nichts davon ist ein Fund, es ist eine
deklarierte Grenze dieser Runde, wie in den Kern-Runden.

## Prüfprotokoll

- Volltext aus den 8 SVG (Dokumentreihenfolge) und beiden PDFs gelesen;
  8 Cards einzeln angesehen.
- Alle Daten/Wochentage mit `date` geprüft; alle 150 Antworten neu
  hergeleitet; Mindestlohn-Arithmetik und Mustertext-Wortzahl neu berechnet.
- Werkzeuge vom Prüfer neu ausgeführt (keine Bauerausgabe wiederverwendet);
  Ausgänge in `scratch-pt-de-proof1/` (`gates-rerun.log`,
  `p8-extract.log`, `p8-extract.json`, `p8-compare.log`,
  `p8-compare.json`, `freeze-diff.log`, `freeze-diff.json`,
  `occlusion.log`, `occlusion.json`, `print.txt`, `web.txt`,
  `print-plain.txt`, `web-plain.txt`, `svg-p1.txt`–`svg-p8.txt`).
- Keine Renderung durch den Prüfer (nur Lesen + Werkzeuge); keine
  Verwendung der Render-Sperre. Kein Baukode wurde geändert.
