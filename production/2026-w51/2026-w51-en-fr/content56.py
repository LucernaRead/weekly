# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · YOUTH (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("YOUTH", "The Lucerna", "LEVEL B1　A year without social media")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P5-main")
f.title("A Year Without Social Media — and the Biggest Game Ever", 32)
f.byline("By The Lucerna newsroom　Reading level: B1")
f.para("One year ago, Australia did something no country had done before: it banned social media for children under 16. The first anniversary is on Thursday, December 10. On Sunday, December 6, Meta, the company behind Facebook and Instagram, said it has removed 1,536,000 accounts that it assessed as belonging to Australians under 16 — 1,059,000 on Instagram and 477,000 on Facebook. That is more than double the 750,000 it reported at the end of June.")
f.para("But the numbers count accounts, not children — one child can hold several accounts. And the ban has not stopped young people from going online. A survey by the eSafety Commissioner in July found that 81% of under-16s were still using at least one age-restricted platform in March 2026 — down from 86% before the ban. The government has proposed doubling the maximum fine for companies that do not comply — to A$99 million. A ban can close an account. It cannot close a phone.")
f.para("And the biggest game ever is still selling. Grand Theft Auto VI launched on Thursday, November 19, on PlayStation 5 and Xbox. Take-Two, the publisher, announced 32.5 million units sold before release — a record — and $3.79 billion in day-one sales: the biggest entertainment launch in history, beating any film, book or album. The game scored 99 on Metacritic. One research firm estimated about 53 million copies and $4.7 billion in the first week.")
f.para("The game is everywhere — even the police are joining in. Police forces in Canada have posted videos in the style of the game, and its world, Leonida, is all over social media. Weeks after launch, the jokes have not stopped.")
f.para("The darts are under way. The World Darts Championship started on Friday, December 11, at Alexandra Palace in London — in the Great Hall for the first time, with a record of about 180,000 fans expected. The champion takes £1 million, from a total prize fund of £5 million. Defending champion Luke Littler opened the first night against Christian Kist. Round 1 ends on Saturday, December 19; round 2 starts on Sunday, December 20.")
f.box("THE BAN IN NUMBERS", [
("1,536,000 — accounts removed. 81% — of under-16s still on at least one platform. A$99m — the proposed maximum fine.", "serif", False, INK, 21.5, 1.4),
])
f.para("If you want to practise darts English, try this: watch one match, and say what happened in three English sentences. “He hit the treble 20. He needs 32 to finish. He wins!” Three sentences — and a whole evening of practice.", 23.5)
f.gloss("a ban = une règle qui interdit quelque chose ; an account = ta page sur un site web ; to comply = suivre la règle.")
f.head("A　COMPREHENSION", 25)
f.bridge("Lis l’article de la page 5 et choisis la bonne réponse.")
f.ex("B1", "Choix multiple", "A", "l’anniversaire de l’interdiction, c’est le 10 déc.",
"The under-16 ban anniversary is on... A. Thu, Dec 10 · B. Sun, Dec 6 · C. Fri, Dec 18", size=22)
f.ex("B1", "Choix multiple", "D", "Meta a supprimé 1 536 000 comptes",
"Meta removed... A. 750,000 accounts · B. 477,000 accounts · C. 1,059,000 accounts · D. 1,536,000 accounts", size=22)
f.ex("B1", "Choix multiple", "B", "81 % des moins de 16 ans utilisent encore une plateforme",
"Under-16s still using a platform: ... A. 86% · B. 81% · C. 99%", size=22)
f.ex("B1", "Choix multiple", "C", "GTA VI est sorti le 19 nov.",
"“GTA VI” launched on... A. Dec 11 · B. Nov 6 · C. Nov 19", size=22)
f.ex("B1", "Choix multiple", "A", "ventes du premier jour : 3,79 milliards de dollars",
"Day-one sales were... A. $3.79 billion · B. $4.7 billion · C. $99 million", size=22)
f.ex("B1", "Choix multiple", "D", "le champion de fléchettes gagne 1 million de livres",
"The darts champion takes... A. £5 million · B. 180,000 fans · C. £6 million · D. £1 million", size=22)
f.head("B　SENTENCES", 25)
f.bridge("Complète les phrases avec les mots de l’article.")
f.ex("B1", "Compléter la phrase", "banned", "ban → banned",
"Australia ___ social media for children under 16.", instr="Complète")
f.ex("B1", "Compléter la phrase", "accounts", "account = ta page sur un site web",
"Meta removed 1,536,000 ___.", instr="Complète")
f.ex("B1", "Compléter la phrase", "launched", "launch → launched",
"“GTA VI” ___ on November 19.", instr="Complète")
f.ex("A2", "Compléter la phrase", "phone", "phone = ce que tu as dans la poche",
"A ban can close an account. It cannot close a ___.", instr="Complète")
f.head("C　THE WORDS", 25)
f.match_set("B1", "Associer les mots",
["a ban", "an account", "to comply", "a treble"],
["three times the number on the board",
"your page on a website",
"a rule that stops something",
"to follow the rule"],
["c", "b", "d", "a"],
["interdit c", "compte b", "obéir d", "treble a"],
instr="Associer les mots")
f.head("D　PRESENT CONTINUOUS", 25)
f.bridge("Réécris au présent continu (les choses qui se passent maintenant).")
f.ex("B1", "Réécrire", "The fans are watching at Alexandra Palace.", "watch → are watching",
"The fans (watch) at Alexandra Palace. → ___", instr="Réécrire")
f.ex("B1", "Réécrire", "Littler is defending his title.", "defend → is defending",
"Littler (defend) his title. → ___", instr="Réécrire")
f.ex("B1", "Réécrire", "Young people are going online.", "go → are going",
"Young people (go) online. → ___", instr="Réécrire")
f.ex("B1", "Réécrire", "The government is proposing a bigger fine.", "propose → is proposing",
"The government (propose) a bigger fine. → ___", instr="Réécrire")
f.end_report()

# col 3: image + side flow
ix = COLX[3]
image(p, "allypally.jpg", ix, 200, CW, 470)
cy5 = caption(p, ix, 670, CW, "Alexandra Palace in London — “Ally Pally”. The darts move into the Great Hall this year, with about 180,000 fans expected.",
"Mark Crombie — public domain, via Wikimedia Commons")
v5 = Flow(p, [(ix, CW)], int(cy5) + 18, 2560, tag="P5-col3")
v5.box("SPEAK UP AT ALLY PALLY", [
("“One hundred and eighty!” — the crowd shouts it every time. Learn three sentences: “Game on!” “He needs 32.” “He wins!” Friday night in English starts here.", "serif", False, INK, 21.5, 1.42),
])
v5.head("THE TREBLE", 25)
v5.para("A treble is three times the number. Treble 20 is 60 — the biggest score with one dart. Three treble 20s make 180. The last darts are the checkout — the darts that win the game.", 22)
v5.bridge("Note : treble 20 = 60 points ; trois treble 20 = 180, la visite parfaite.")
v5.head("AFTER THE DARTS", 25)
v5.para("After the final on January 3, one player lifts the trophy and takes £1 million. The others go home — to practice, to rest, and to next year. Ally Pally stays in London. The darts come back every December.", 22)
v5.end_report()
p.foot(5)
p.save(f"{OUT}/p5-youth.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · DEEP READ (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("DEEP READ", "The Lucerna", "LEVEL B2　Fourteen million names")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P6-main")
f.title("Fourteen Million Names", 32)
f.byline("By The Lucerna newsroom　Reading level: B2")
f.para("How much is your name worth? On Friday, December 4, Woolworths, Australia's biggest supermarket group, said hackers had accessed a customer database holding about 14 million records — names, dates of birth, addresses, emails, phone numbers and Everyday Rewards card numbers. It may be the biggest data breach in Australian history. Fourteen million names. One database. No passwords.")
f.para("What was not taken? Woolworths says no credit-card details, no bank details, no passwords and no government ID numbers. Customers in New Zealand are not affected. The Everyday Rewards app and website were taken offline. But a seller on the dark web claims to hold 10.3 million records and is offering them for sale — a sample was published on December 7, and Woolworths has not verified it.")
f.para("On Thursday, December 17, at 12 noon, the Bank of England announced its last decision of 2026. Bank Rate was 4% — raised from 3.75% on November 5, by 8 votes to 1, the first rise in more than three years. The markets leaned towards a second rise, to 4.25%. But 64 of the 65 economists in a Reuters poll expected the Bank to hold until February. November's inflation figures came out on Wednesday, December 16, the day before. A rate rise is not only a number. It is a mortgage.")
f.box("THE BANK — THE DECISION", [
("On Thursday, December 17, the Bank of England kept Bank Rate at 4%. The Monetary Policy Committee voted 5–4, with four members preferring a rise to 4.25%; the Bank said a further increase as soon as February is possible.", "serif", False, INK, 20.5, 1.35),
], tsize=20.5)
f.para("The bills are still coming. From January 1, 2027, the energy price cap rises by 26%: the typical household bill goes from £1,723 a year to £2,166 — £443 more. The Government will pay £100 to about 20 million households in England, from January 4. Citizens Advice says £100 covers less than two weeks of winter energy use for most households. VOL.8 is the last edition before households feel it.")
f.para("One more number from the year's business news. Warren Buffett, the chairman emeritus of Berkshire Hathaway and the “Oracle of Omaha”, died peacefully on Tuesday, December 1, aged 96. He built Berkshire from a struggling textile mill into a company worth about $1 trillion. Buffett had stepped down as chief executive at the end of 2025 — his successor, Greg Abel, is from Edmonton, in Canada — and as chairman in September 2026. His fortune, about $150–160 billion, will go to charitable foundations — not to his children.")
f.para("A note on numbers: this paper prints the figures as they were published in December 2026. VOL.9 will carry what changed.")
f.para("This issue went to press on Monday, December 7, 2026.", 23.5)
f.gloss("a breach = une intrusion dans un système informatique ; a database = un stock d’informations ; the dark web = la partie cachée d’internet.")
# practice chart
f.head("READ THE CHART", 25)
f.para("How big was the breach? The chart is the published figures of December 2026 — not a prediction.", 22)
for lab in ["Everyday Rewards records: about 14 million",
    "Dark-web seller's claim: 10.3 million records (unverified)",
    "Bank Rate now: 4% (raised from 3.75% on November 5)",
    "Markets: about 75% chance of a rise to 4.25% on December 17",
    "Economists: 64 of 65 expect a hold until February",
    "Energy bill from January: £2,166 a year, up 26% (£443 more)",
    "Government payment: £100, one-off, from January 4"]:
    f.para(lab, 22, "serif", True, OLIVE, 1.3, 2)
f.head("A　CHART READING", 25)
f.bridge("Lis le graphique de décembre ci-dessus et choisis la bonne réponse.")
f.ex("B2", "Lecture de graphique", "D", "la fuite : environ 14 millions de dossiers",
"The breach took about... A. 1.5 million records · B. 750,000 records · C. 10.3 million records · D. 14 million records", size=22)
f.ex("B2", "Lecture de graphique", "B", "taux directeur : 4 %",
"Bank Rate is now... A. 3.75% · B. 4% · C. 4.25%", size=22)
f.ex("B2", "Lecture de graphique", "C", "les marchés : 75 % pour une hausse",
"Markets put about... A. 25% · B. 64% · C. 75% on a December rise", size=22)
f.ex("B2", "Lecture de graphique", "D", "64 économistes sur 65 : pas de changement",
"Economists expecting a hold: ... A. 65 of 65 · B. 1 of 65 · C. 75 of 100 · D. 64 of 65", size=22)
f.ex("B2", "Lecture de graphique", "A", "la facture d’énergie de janvier : 2 166 livres",
"The energy bill from January is... A. £2,166 · B. £1,723 · C. £443", size=22)
f.ex("B2", "Lecture de graphique", "D", "l’aide du gouvernement : 100 livres",
"The government payment is... A. £2,166 · B. £443 · C. £1,723 · D. £100", size=22)
f.head("B　COMPREHENSION", 25)
f.bridge("Lis l’article de la page 6 et choisis la bonne réponse.")
f.ex("B2", "Choix multiple", "A", "la fuite est peut-être la plus grande de l’histoire de l’Australie",
"The breach may be... A. the biggest in Australian history · B. the first ever · C. a small one", size=22)
f.ex("B2", "Choix multiple", "B", "les clients néo-zélandais ne sont pas touchés",
"Customers in New Zealand are... A. affected · B. not affected · C. not mentioned", size=22)
f.ex("B2", "Choix multiple", "C", "la Banque décide le 17 déc. à midi",
"The Bank of England decides on... A. Dec 16 · B. Dec 4 · C. Dec 17, at noon", size=22)
f.ex("B2", "Choix multiple", "B", "Buffett est mort le 1er déc. à 96 ans",
"Warren Buffett died on... A. Nov 5 · B. Dec 1 · C. Dec 17", size=22)
f.ex("B2", "Choix multiple", "B", "le successeur de Buffett est Greg Abel",
"Buffett's successor is... A. Howard Buffett · B. Greg Abel · C. Sheikh Mansour", size=22)
f.ex("B2", "Choix multiple", "A", "VOL.9 racontera ce qui a changé après la mise sous presse",
"What will VOL.9 carry? A. what changed after press time · B. the 2024 news · C. the 2023 news", size=22)
f.head("C　SENTENCES", 25)
f.bridge("Complète les phrases avec les mots de l’article.")
f.ex("B2", "Compléter la phrase", "accessed", "access → accessed",
"Hackers ___ a customer database holding about 14 million records.", instr="Complète")
f.ex("B2", "Compléter la phrase", "verified", "verify → verified",
"Woolworths has not ___ the seller's claim.", instr="Complète")
f.ex("B2", "Compléter la phrase", "rises", "rise → rises",
"The energy price cap ___ by 26% from January 1.", instr="Complète")
f.ex("B2", "Compléter la phrase", "covers", "cover → covers",
"£100 ___ less than two weeks of winter energy use.", instr="Complète")
f.ex("B1", "Compléter la phrase", "died", "die → died",
"Warren Buffett ___ on December 1, aged 96.", instr="Complète")
f.ex("B1", "Compléter la phrase", "built", "build → built",
"He ___ Berkshire from a struggling textile mill.", instr="Complète")
f.end_report()

# col 3: terms box (no photo on this page; the chart carries it)
ix = COLX[3]
v6 = Flow(p, [(ix, CW)], 200, 2560, tag="P6-col3")
v6.box("WHAT TO DO AFTER A BREACH", [
("Change your password. Turn on two-factor authentication. Watch your accounts for strange messages. A breach takes your details — it does not take your money, unless you let it.", "serif", False, INK, 21.5, 1.4),
])
v6.box("THREE DECEMBER NUMBERS", [
("14 million records · 4% Bank Rate · £2,166 energy bill. Three numbers, one December.", "serif", False, INK, 21.5, 1.42),
])
v6.head("A NAME IS A NUMBER", 25)
v6.para("A name is a number — until somebody steals it. Learn the numbers, and the breach makes sense.", 22)
v6.bridge("Note : un nom est un chiffre — jusqu’au moment où quelqu’un le vole.")
v6.head("WHAT IS THE BANK RATE?", 25)
v6.para("Bank Rate is the Bank of England's main interest rate. It sets the price of borrowing money — for mortgages, loans and savings. When it rises, borrowing costs more.", 22)
v6.bridge("Note : le taux est un prix — le prix de l’argent emprunté.")
v6.end_report()
p.foot(6)
p.save(f"{OUT}/p6-deep.svg")
print("P6 saved, exercises so far:", len(REG))
