NOT FINAL — 1 probleem (2027-w01-it-nl, VOL.11, onafhankelijke ronde 2)

## Probleem
1. P5 kopregel (band-subtitle, Nederlandse uitleglaag; text.md r.861; ook zichtbaar op cards/p5-giovani.png): «Januarieexamens en Sanremo» — spelfout. Januari krijgt in samenstellingen geen verbindings-e (vgl. P6 in dezelfde editie: «januaricijfers»); bij klinkerbotsing i+e hoort een koppelteken. Moet zijn: «Januari-examens en Sanremo». Alleen de Nederlandse laag; Italiaanse kern, sleutels en layout ongewijzigd te herstellen, daarna her-renderen + nieuwe volledige ronde.

## Gecontroleerd, in orde
- Volledige tekst gelezen (1858 regels): Italiaanse kern ongewijzigd t.o.v. core-it (freeze-diff), Nederlandse uitleglaag volledig Nederlands, geen Duitse/Italiaanse gloss-resten (scan 0 treffers); gloss-woorden komen echt in de tekst voor; meubels exact volgens tables.json nl-kolom (badge/footer/Uitleg —/Pagina N van 8).
- Alle 150 antwoorden één voor één tegen vraag/tekst/grafiek nagerekend: sleutels en Nederlandse notities kloppen (o.a. IRPEF 0/250/500, bonus mamme 1.200, 500+1.200=1.700, 18 Serie A-wedstrijden 10+8, modeltekst Q150 = 89 woorden). Nummering 1–150 continu, inhoudsopgave/kruisverwijzingen/paginanummers/niveaubadges kloppen.
- Feiten/data tegen trend-it.md + KIT-bronnen: Epifania wo 6 jan, saldi di 5 jan (Valle d'Aosta za 2 jan), school do 7 jan (Sicilië vr 8 jan), Serie A 18ª/19ª, Val di Fassa 9–10 jan, SuperLega 10 jan, cinema 5–6 jan, manovra Camera 22 dec 210–139, Sanremo 16–20 feb, 25 Campioni. Weekdagen met TZ='Europe/Rome' date -d geverifieerd (2027-01-04 ma … 01-10 zo, 02-16 di, 02-20 za).
- Belofte it (w53-promises): Epifania/saldi/Lotteria/Serie A frontaal behandeld; lezersbrieven = redactievoorbeeld + openbaarmaking (P7), geen verzonnen brief; beste P8-tekst doorgeschoven naar VOL.12 (P7-voorbeeld + vooruitblik).
- TO-FILL: 8 letterlijke markers, zelfde plaatsen als kern/KIT (P1 Lotteria, P3 box office, P4 Serie A ×2 + ski + programmalijn, P6 manovra artikel + Uitleg-brug) — volgens vastgestelde uitspraak ontwerp-intern, blokkeert FINAL niet.
- 8 kaarten pagina voor pagina bekeken: geen overflow/overlap/voettekst-inbreuk; foto's + bijschriften + credits kloppen met assets/CREDITS.md (CC0/publiek domein).
- ABSTRACT.txt: één regel, geen ASCII-aanhalingstekens, Nederlands, echte thema's, A2–B2, 150 oefeningen.

## Mechanische poorten (zelf opnieuw gedraaid)
- occlusion_audit.py svg: 0 flags (selftest OK).
- boxtitle_check.py: 28 titels, 203 body-regels, 0 DEFECT / 0 OBSERVE.
- spill_sweep.py: 29 boxen, 93 kandidaten, 0 SPILL.
- p8.py compare core vs editie: CLEAN, 150 noted = 150 noted, missing=[] extra=0 uncertain=[] keydiff=[].
- freeze.py diff core-it → it-nl: toegevoegde CJK 44, allemaal U+3000 (7/6/5/5/6/5/7/3 per pagina) — volgens uitspraak legitiem; toegevoegde Latijnse strings 466 = Nederlandse uitleglaag.
- pdftotext -layout print vs web: byte-identiek, 109.824 B elk; beide PDF's 8 pagina's, 1462.5×2025 pt, fonts ingebed.

## SHA-hercontrole (allemaal overeenkomstig opdracht/KIT)
- Kern it tekst: 575fa8f75f267a6ce8988241d8f33d84426c72351a03288a77dac60560ce266b ✓
- text d791f25857dce963e3fecaaf19e2f32dfdcbeea8057c2968111f8267ff3e740e (50.276 B) ✓
- print dac948095e986f25a8cb108ddafe5d067b4d3ae0b1e5e49afe6812ad407c9cbb (459.209 B) ✓
- web 3c74cca69f770fb0a44ac53e98acab573a9bcf4e1490d7aad2ed7515ba4368cc (356.685 B) ✓
- ABSTRACT 3b77c4f0ed03ff646b3e9a6f75ec533b41f5d74e3599278eaddfecf1afa02b46 (592 B) ✓

Geen bestanden gewijzigd behalve dit rapport; niets gepubliceerd.
