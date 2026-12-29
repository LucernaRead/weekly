FINAL — 0 problemen (2027-w01-it-nl, VOL.11, onafhankelijke ronde 3, volledige hercontrole na ronde-2-fix)

## Ronde-2-fix geverifieerd
- P5 kopregel (band-subtitle): «Januarieexamens en Sanremo» → «Januari-examens en Sanremo» aanwezig in content56.py, text.md r.861, p5-SVG en op cards/p5-giovani.png; oude vorm komt in geen enkel productbestand meer voor (alleen in FIX-LOG/ronde-2-rapport). Enige wijziging in de Nederlandse uitleglaag; Italiaanse kern, sleutels en layout ongewijzigd.

## Volledig opnieuw gecontroleerd, in orde
- Volledige zichtbare tekst opnieuw gelezen (1858 regels text.md + 8 kaarten): Italiaanse kern ongewijzigd t.o.v. core-it (freeze-diff), Nederlandse uitleglaag volledig Nederlands, geen Duitse/Italiaanse gloss-resten (scan Hinweis/Ergänze/Seite/Schlussverkauf/gemeinfrei/Nota —: 0 treffers), geen herhaalde woorden (alleen band-dubbel SPORT/SPORT it/nl); gloss-woorden (calza, capricci, cartellino, taglia, custode, cimitero, derby, classifica, discesa libera, prove cronometrate, appello, sessione, ateneo, aliquota, scaglione, imponibile) komen echt in de kerntekst voor; meubels exact nl-kolom (badge TEKSTEN IN HET ITALIAANS / UITLEG IN HET NEDERLANDS, footer ITALIAANS WEEKBLAD VOL.11, Uitleg —, Pagina N van 8).
- Alle 150 antwoorden één voor één tegen vraag/tekst/grafiek nagerekend: sleutels en Nederlandse notities kloppen (o.a. IRPEF 0/250/500, 500−250=250, bonus mamme 100×12=1.200, 500+1.200=1.700, 18 Serie A-wedstrijden 10+8, futuro/congiuntivo/condizionale-vormen, modeltekst Q150 = 89 woorden geteld). Nummering antwoorden 1–150 continu (scriptmatig geverifieerd), inhoudsopgave/kruisverwijzingen/paginanummers/niveaubadges kloppen.
- Feiten/data tegen trend-it.md + KIT-bronnen: Epifania wo 6 jan (Urbania 30e editie 5–6 jan, Milano Corteo 11.00→Sant'Eustorgio ~12.45, Venezia/Roma), saldi di 5 jan (Valle d'Aosta za 2 jan; Lazio 1 mrt, Lombardia 5 mrt, Veneto 28 feb; prezzo precedente 30 dagen, garantie 2 jaar, online 14 dagen), Lotteria 6 jan na 21.00 Rai 1, lot 5 euro, hoofdprijs 5 miljoen, school do 7 jan (Sicilië vr 8 jan), cinema 5–6 jan (Jeunet/Perrin, Dhont, Angelo Duro, Asterix-anteprime, in sala 13 jan), Serie A 18ª 5–7 jan / 19ª 9–10 jan (Lazio 42, Inter 37 half december), sci Val di Fassa 9–10 jan 11.30 (La VolatA 2.500 m, dislivello 630 m; prove 7–8 jan), Adelboden 9–10 jan, SuperLega 10 jan, manovra Camera 22 dec 210–139 + MEF-maatregelen (IRPEF 33% tot 55.000, under-30 70%, bonus mamme, Fondo nuovi nati, forfettario 100.000, congedo 4/5/6, Quota 64), Sanremo 16–20 feb, 25 Campioni, De Martino eerste keer, Sapienza-appelli 7 jan–13 feb, Padova/Catania 18 jan. Weekdagen met TZ='Europe/Rome' date -d geverifieerd (2027-01-02 za, 01-04 ma, 01-05 di, 01-06 wo, 01-07 do, 01-08 vr, 01-09 za, 01-10 zo, 02-13 za, 02-16 di, 02-20 za, 2026-12-22 di).
- Belofte it (w53-promises): Epifania/saldi/Lotteria/Serie A frontaal behandeld; lezersbrieven = redactievoorbeeld + openbaarmaking (P7), geen verzonnen brief; beste P8-tekst doorgeschoven naar VOL.12 (P7-voorbeeld + vooruitblik).
- TO-FILL: 8 letterlijke markers, zelfde plaatsen als kern/KIT (P1 Lotteria, P3 box office, P4 Serie A ×2 + ski + programmalijn, P6 manovra artikel + Uitleg-brug) — volgens vastgestelde uitspraak ontwerp-intern, blokkeert FINAL niet.
- 8 kaarten pagina voor pagina bekeken: geen overflow/overlap/voettekst-inbreuk; foto's + Nederlandse bijschriften + credits kloppen met assets/CREDITS.md (CC0/publiek domein: Duomo/Rijksmuseum, Triëst, Pinelli, Sailer 1956, Mina 1960, Manzoni/Hayez, Vermeer); P6-grafiek als berekening volgens MEF-regel gelabeld.
- ABSTRACT.txt: één regel, geen ASCII-aanhalingstekens, Nederlands, echte thema's, A2–B2, 150 oefeningen.

## Mechanische poorten (zelf opnieuw gedraaid)
- occlusion_audit.py svg: 0 flags (selftest OK, geplantte klassen vuurden).
- boxtitle_check.py: 28 titels, 203 body-regels, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep.py: 29 boxen, 93 kandidaten, 0 SPILL, 93 OBSERVE.
- p8.py compare core vs editie: CLEAN, 150 noted = 150 noted, missing=[] extra=0 uncertain=[] keydiff=[].
- freeze.py diff core-it → it-nl: toegevoegde CJK 44 (7/6/5/5/6/5/7/3 per pagina), allemaal U+3000 — volgens uitspraak legitiem; toegevoegde Latijnse strings 466 = Nederlandse uitleglaag.
- pdftotext -layout print vs web: byte-identiek, 109.824 B elk; beide PDF's 8 pagina's, 1462.5×2025 pt, fonts ingebed (Newsreader/UnifrakturMaguntia + CJK-fallback voor U+3000, geen CJK-glyfen gedrukt); «Januari-examens en Sanremo» 1× in print-tekst, oude vorm 0×.

## SHA-hercontrole (allemaal overeenkomstig opdracht/KIT)
- Kern it tekst: 575fa8f75f267a6ce8988241d8f33d84426c72351a03288a77dac60560ce266b ✓
- text 7a0dd1e1e36d589cb5e9e29b2cbd0e5ed85fee743140ea3569175ee90a456cee (50.276 B) ✓
- print 1d1c211ca6d48f8a0b4c65f4ee8e06fb7a871ab6040dfa3aacb7c2bf22ce74d1 (459.240 B) ✓
- web dbe602d378c884bfe9fc3414929f8c1f0703f1656df831a5312e485e812c55fe (356.714 B) ✓
- ABSTRACT 3b77c4f0ed03ff646b3e9a6f75ec533b41f5d74e3599278eaddfecf1afa02b46 (592 B, ongewijzigd) ✓

Geen bestanden gewijzigd behalve dit rapport; niets gepubliceerd.
