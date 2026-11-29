# Read what comes before the tender

*Team report for the Viran challenge "Win before the tender drops", PromptHack 05, 28 and 29 November 2026. Our film tells this story in four minutes. This report is the long version, with every number and every link.*

## The idea in five sentences

1. A public tender is an open invitation to bid, and it gives a supplier about thirty days to answer requirements that were written without them.
2. The purchase was decided long before, in steps that each leave a public, dated trace: a need, the money, an approval, a plan.
3. The strongest trace is a code: in Italy and other countries a project gets a code when its money is approved, and the tender has to quote that same code months later.
4. We built two ways to find traces (follow the code, and ask who must say yes to the purchase) and one test for every trace: how early it comes, how often a tender follows, and whether that beats what would have happened anyway.
5. We call that test the bench. It has scored 1,633 rule variants so far. A variant is one rule in one country with one setting, and each is scored on its own. 382 are proven, 982 work in part and 269 are dead. The dead ones stay on the list, marked, and the traces that work run every day as a watch service.

## One picture: how a public purchase happens

![A public purchase in five steps. The first four each leave a public trace, months or years before the tender exists.](fig/shot1.png)

Read the picture from left to right.

- **Step 1. Someone needs something.** A hospital's scanner is old. A school is being built. A building fails.
- **Step 2. Someone finds the money.** A grant is awarded or a fund pays. The grant list is public.
- **Step 3. Someone approves it.** A ministry, a commission or a city council says yes. The decision is public.
- **Step 4. Someone puts it in a plan.** The buyer lists the purchase in its plan for the year. The plan is public.
- **Step 5. The tender is published.** Only now do most suppliers hear about it.

Everyone watches step 5. We read steps 1 to 4. The rest of this report is about which traces from those four steps can be trusted, and how much.

## Five rules to start with

These are the rules we would hand a supplier first. All five are traces that Viran, the company that set this challenge, does not use as a warning today.

Four names come back in every rule. A **card** is our write-up of one tested trace. Each card has a letter and a number, such as A1 or C1, and the cards sit in the numbered sections further down. The **Stage** is our demo site, which walks through the story with live data. The **Explorer** is our site that shows a rule together with its source documents, and each rule links to its page there. **Wave 4** is our last round of research, run on Saturday evening and night: it took the rules to more countries and sectors (section 21).

These five rules are shown first in three places: this report, the Stage and our entry text for the hackathon. Rules 1 to 4 were each scored by the same test, the bench (section 1), and each is proven in at least one country or setting. The verdict line of each rule says which settings passed and which did not. Rule 5 was measured outside the bench, by the AI agents that researched it, and has no bench verdict yet. Rule 4, about buildings, has three steps, and in the Explorer each step has a page of its own. After the five comes a short block on the buyer's own notices, which Viran uses already.

Each rule is shown with real pairs: three for rules 2, 3 and 5, four for rule 1 and six for rule 4. A pair is one trace and the tender that followed it. The pairs are examples, not a sample, and the questions below say how they were picked. For rules 1 to 4 the link in the last column opens the Explorer, which shows both documents side by side with the matching lines marked. Each of those pairs passed our document check. A script found the same tying line in both documents (a code, or the title with the buyer), and the trace is dated before the tender. The pairs of rule 5 we opened again ourselves on 28 November 2026, between 21:25 and 21:40 UTC.

How to read a rule:

- **How often right** is the share of traces that a tender followed. Beside it stands the **baseline**: how often such a tender shows up anyway, with no trace. Mostly we measure it "on random days". We pick random dates for the same buyers and treat each date as if a trace had appeared that day. Then we count how often a tender of the same kind follows within the rule's window.
- **False alarms** are the traces that no tender followed.
- **How early** is a median: half of the tenders came sooner and half came later.
- **The knob** is the one setting you turn to get fewer false alarms or fewer missed tenders.
- **Verdict** is the bench's. Proven means the rule met all six pass marks. Partial means it missed at least one, and the line says which.
- **The document check** is a second test, run on Saturday night on the hits of a rule. A script fetched both documents of a hit again and searched each for the line that ties the two together: a code, or the title and the buyer. A hit passes when the line stands on both documents and the trace is dated first. Most hits that fail are a real tender of the same buyer for something else.

### Five questions a sales team asks first

- **How many signals is that, and how many are false alarms?** Take Finland. About 6 times a week a buyer there tenders the design of a named building (1,951 such notices since January 2021). For 3 in 4 of them no works tender follows within two years: those are the false alarms. A tender for temporary premises comes about once in three weeks (97 in the same years), and 2 in 3 are false alarms. No single rule sees many tenders, so the rules are meant to be stacked. In Finland seven kinds of trace together come before 18.1% of all tenders (section 13).
- **What does a signal tell a seller?** A signal always says who buys and what. Often it says how much: the Italian register prints the planned cost of the project (EUR 14 million for a water pipeline in Sardinia, code D88B24000440002), and the Polish list prints the grant (PLN 1.8 million for the first cardiology project under rule 3). It says when only as a range, never as a day: after an Italian code, half of the tenders come between 64 and 375 days later.
- **Who picked the pairs, and are they typical?** An agent picked them on Saturday at 23:05 UTC, near each rule's median warning, from the hits that had passed the document check. They are examples, not a sample. Early on Sunday 29 November a second agent, told to act as a hostile judge, opened the 15 pairs we showed at that time for rules 1 to 4. Two were wrong: one tender was not a new tender, and one date was 24 days off. Four more were weak: three Italian tender notices did not print the code, and one Finnish buyer had announced its tender itself. All six were replaced, and the tables below show the new pairs. The rates, not the pairs, say what is typical. The document check opened pairs of every rule again. It passed 86% of the pairs that are tied by a code. Where there is no code and an agent matched the two texts by reading them, it passed 18%.
- **How do we know what Viran uses?** From the data set Viran gave the teams, not from its product. Of the 8,615 tenders in it, 545 came with a prior notice, the buyer's own early announcement. The other 8,070 arrived unannounced (section 12). Rule 4 starts from a notice on Finland's tender portal, which Viran surely reads. What is new is how we use that notice: we read a design tender as a dated warning of the works tender.
- **How fresh is each source, and who has to look?** Italy's register puts out a new file every week, and a code shows about 8 days after it is created. The Polish ministry posted lists on at least 8 days in 2025. The Spanish tribunals post a ruling within days of making it. Finland's portal shows a notice the day it is published. A script can read all four, so nobody has to look. Our daily agent checks six tender portals each morning for the tenders it predicted (section 16).

### Rule 1. A project gets a code, and the tender must quote it

- **The rule.** When Italy's project register shows a new code for large building works, expect a tender under the same code within 540 days. Large means EUR 5.4 million or more. "Under the same code" means one of two things: the code is printed on the tender notice, or the buyer reported the code for that tender to Italy's anti-corruption authority, which publishes those reports as open data. Either way it is the buyer that ties the code to the tender, in a public record.
- **Where it is public.** Italy's open project register, OpenCUP (opencup.gov.it). Every public investment gets a 15-character code on the day its money is approved, and the law makes the tender carry it.
- **How often right.** 19% (562 of 2,901 codes). Other kinds of project have other rates. Mid-sized building works: 14% (809 of 5,762). Supplies, the kind that includes medical devices: 21% (785 of 3,804).
- **Baseline.** A 15-character code cannot match by chance, so there is nothing to compare it with. The check for a code is a different one: did the code come first? That check can fail. The code exists from the day the money is approved, but the register may show it only weeks later, and by then the tender can be out. For large building works the counts run like this:
    - 2,901 codes are in the register.
    - 751 of them are quoted in some tender, at any time and under any procedure.
    - 688 of those 751 (92%) were public before that tender. This is the check, and the pass mark is 90%.
    - 562 of the 688 got their tender inside the rule's window. These are the hits: the 19% above is 562 of 2,901.
    - For supplies the same check gives less: only 64% of the quoted codes were public before their tender.
    - Registers in other countries allow one more check, because they also list the projects that applied for money and got none. If our matching is sound, no tender should quote the project number of an application that was turned down. A group of cross-border EU programmes turned down 436 applications, and not one of those numbers is in a tender. Of the projects they selected, 177 of 540 have a tender that quotes their number. Colombia shows the same: 1 of 830 projects that were not approved got such a tender, against 208 of 523 approved ones. These counts come from a research run outside the bench (section 3).
- **False alarms.** 81% of the codes had no tender within 540 days. Some of those projects were bought with no competition. Others have not reached their tender yet.
- **How early.** A median 202 days. Half of the tenders come between 64 and 375 days after the code. Mid-sized building works: 231 days. Supplies: only 58 days.
- **The knob.** The kind of project, as the lines above show.
- **Verdict.** **Proven** for building works. **Partial** for supplies, because too many supply codes reach the register after their tender. For large building works the rule also held on later data. The test: codes created after a cut date must keep at least half the hit rate of the codes before it. They did, with 15% after 15 January 2025 against 21% before.

| What we saw | What happened | Days | Both documents |
|---|---|---|---|
| 1 May 2025: the register shows code [B78I25001930002](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/B78I25001930002), works to reopen the operating theatres and renew a ward at the hospital of Saronno, for the public health body of the Valle Olona area | 31 October 2025: the [tender for the works](https://pubblicitalegale.anticorruzione.it/bandi/71c0096e-7f69-4857-86fa-df41dac1b8c6), EUR 6.8 million, on the notice platform of Italy's anti-corruption authority. Its title ends "(CUP B78I25001930002)". The same tender in the EU journal, a day earlier: [TED 719532-2025](https://ted.europa.eu/en/notice/-/detail/719532-2025) | 183 | [open](https://before-the-tender.fly.dev/explorer/?signal=it-cup-works-large&pair=B78I25001930002) |
| 24 April 2025: code [C98H25000170007](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/C98H25000170007), a centre for people with autism in the town of Borgosatollo, to be designed, built and run by a private firm | 9 September 2025: the [tender for that contract](https://pubblicitalegale.anticorruzione.it/bandi/d1d5874e-aa8a-4026-b099-5dcd7b20aaa7), EUR 11.4 million, on the same platform. Its title ends "CUP C98H25000170007". In the EU journal, a day earlier: [TED 585004-2025](https://ted.europa.eu/en/notice/-/detail/585004-2025) | 138 | [open](https://before-the-tender.fly.dev/explorer/?signal=it-cup-works-large&pair=C98H25000170007) |
| 19 June 2024: code [G72F24000150001](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/G72F24000150001), a plant in Palermo that burns waste for energy, for the region of Sicily | 8 May 2025: [TED 296945-2025](https://ted.europa.eu/en/notice/-/detail/296945-2025), EUR 44.1 million. It prints "CUP: G72F24000150001". This tender is for the design and the supervision of the works, not for the works themselves | 323 | [open](https://before-the-tender.fly.dev/explorer/?signal=it-cup-works-large&pair=G72F24000150001) |
| The pair in the film. 20 February 2026: code [C14D25002890007](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/C14D25002890007), furniture for a school and a nursery in the town of Leverano. This is a supplies code, not building works | 9 October 2026: the tender, [TED 698049-2026](https://ted.europa.eu/en/notice/-/detail/698049-2026). Its title ends "CUP: C14D25002890007" | 231 | the picture in section 3 |

Four pairs, and in all four the tender notice itself prints the code, so anyone can check the link by eye. The first three are the pairs the Explorer shows first. They were chosen because the notice prints the code. The third pair, the plant in Palermo, shows that the rule counts any tender that quotes the code, and not only the tender for the building works. Here it is the tender for the design. The fourth is the pair in the film and in the picture of section 3. Its code is for supplies, for which the verdict is partial. Many tender notices do not print the code. For those the buyer reported the code to Italy's anti-corruption authority, and the authority's open data ties the code to the tender ([one such page](https://dettaglio-cig.anticorruzione.it/cig/?cig=B2B6E36B58)). Until Sunday morning three of the pairs we showed had a notice with no code on it. The hostile review asked for pairs that a reader can check on the notice itself. In all four pairs the date in the first column is our estimate of the day the register showed the code: the day the code was created plus 8 days, the usual delay (card A1). Three pairs for medical and laboratory supplies, where the notice in the EU journal prints the code, are in card A1 in section 3.

The same rule works in Spain, where every research equipment grant has a code. Take the grant lists of 2021, 2024 and 2025 together. Of the 532 grants old enough to score, 52% (279) got a tender that quotes the code, a median 310 days later. The bench's verdict on the three lists together is proven. Section 3 also has a card for the 2021 list alone, card A3. The bench's verdict on that one is partial, and the card says why the two differ. More: card A1 in section 3, and [this rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=it-cup-works-large). Wave 4 collected 91 kinds of code from 43 countries. The bench has scored 58 of them: 15 proven, 42 partial and 1 dead (section 21).

### Rule 2. A tender that fails comes back

- **The rule.** When a tender fails, expect the same buyer to tender the same thing again. A tender can fail in two ways. It ends with no winner. Or a review body strikes it down after a supplier appeals. The proven case is the second one, in Spain. A supplier can appeal against the tender documents, the papers that say what is wanted and how bids are judged. When a Spanish review tribunal upholds such an appeal, expect the buyer's new tender for the same thing 30 to 365 days later.
- **Where it is public.** The tribunals publish every ruling. We read 400 rulings of the tribunals of Andalusia, Madrid and Catalonia, from January 2021 to November 2026. For tenders with no winner the source is the result notice in TED, the European Union's tender journal. Every buyer must publish one, and it has a field that says no winner was chosen.
- **How often right.** Spain, after a ruling: 33% (91 of 272), against 11% for the same buyers on random days. This count leaves out 5 change notices. In a change notice the buyer corrects the documents of the tender the appeal was about and reopens it. A supplier knows that tender already, so we do not count it. With the 5 left in, the bench's own count is 35% (96 of 272). All of Europe, after a tender that ended with no winner: 29% (25,283 of 86,504) are back within 180 days, against 9.0% on random days. Our first count of this, on a sample of 3,000, gave 32% against 10% (card C1).
- **False alarms.** 67% in Spain. Some buyers drop the purchase, and some fix the documents inside the running tender (the 5 change notices are among these). Across Europe, 71%.
- **How early.** Spain: a median 145 days. Half come between 90 and 195 days after the ruling. Across Europe, after a tender with no winner: only 25 days.
- **The knob.** The window. A ruling is scored only when its whole window has passed, so a longer window has fewer rulings to score. These are the bench's counts for Spain, with the change notices still in. With a window of 30 to 180 days: 22% (68 of the 310 rulings old enough to score), a median 96.5 days. With 30 to 365 days: 35% (96 of 272). With 30 to 540 days: 37% (89 of 243). The widest window has fewer hits than the one before it (89, down from 96) only because it has fewer rulings to score (243, down from 272).
- **Verdict.** **Proven** for the Spanish rulings, on the bench's count of 35%. Without the 5 change notices the rate is 33%, still three times the 11% of random days. We did not run the bench again on that count. The rule held on later data: 32% before 18 September 2024 and 43% after, or 32% and 38% without the change notices. **Partial** for tenders with no winner across Europe. That version misses one pass mark: the median warning is 25 days, and the bench asks for 30. The warning is short, but the requirements are already public, in the papers of the failed tender.

| What we saw | What happened | Days | Both documents |
|---|---|---|---|
| 22 February 2023: the Catalan review tribunal upholds an appeal against the documents of the city of Girona's tender for a telecare service (file number 2022024811), [ruling 133/2023](https://contractacio.gencat.cat/ca/contacte/tccsp/cercador-resolucions/resolucio/Resolucio-num.-133-2023-de-22-de-febrer) | 24 July 2023: the city tenders the service again under a new file number (2023024908), [TED 447145-2023](https://ted.europa.eu/en/notice/-/detail/447145-2023) | 152 | [open](https://before-the-tender.fly.dev/explorer/?signal=frt-es-pliegos-annulled&pair=W4FRBEC1332023) |
| 11 September 2025: Madrid's review tribunal upholds an appeal against a tender of the region's health purchasing agency for products that keep patients warm during surgery, [ruling 369/2025](https://www.comunidad.madrid/tacp/sites/default/files/resolucion_369-2025_expediente_347-2025.pdf) | 11 February 2026: the new tender, [TED 99700-2026](https://ted.europa.eu/en/notice/-/detail/99700-2026) | 153 | [open](https://before-the-tender.fly.dev/explorer/?signal=frt-es-pliegos-annulled&pair=W4FRBEM3692025) |
| 23 April 2026: the same tribunal upholds an appeal against a Madrid university hospital's tender for non-perishable food, [ruling 195/2026](https://www.comunidad.madrid/tacp/sites/default/files/resolucion_195-2026_expediente_154-2026_.pdf) | 23 July 2026: the new tender, [TED 509613-2026](https://ted.europa.eu/en/notice/-/detail/509613-2026) | 91 | [open](https://before-the-tender.fly.dev/explorer/?signal=frt-es-pliegos-annulled&pair=W4FRBEM1952026) |

The first pair replaces one that we showed until early on Sunday 29 November. The hostile review found that the "new tender" of the old pair was a change notice to the tender the appeal was about (ruling 135/2025 and TED 591995-2025, which changes TED 87742-2025). We then asked the EU journal's data service about all 96 hits. That is how we found the 5 change notices above: TED 223323-2024, 674646-2024, 69746-2025, 373526-2025 and 591995-2025. Taking those 5 out of the 96 hits leaves the 91 of 272 that we print. The Explorer's page for this rule shows the bench's 35% and, in a note under it, the same 91 of 272.

More: [this rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=frt-es-pliegos-annulled), and section 21. The same rule is proven in Czechia. The review body there cancelled 67 tender procedures, and the buyer published 36 of them again (54%), against 14% on random days, a median 70 days later. Tenders with no winner have a section of their own, section 8, which shows three pairs for medical supplies. Two cards describe them: C1 (a sample of 3,000 notices, section 8) and S1 (the challenge's own data set, section 7). They are also [in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=cancelled-tenders-same-object).

### Rule 3. The list that must be approved

- **The rule.** A hospital that wants public money for equipment must first get its project onto a ministry's list. When Poland's health ministry marks a hospital's project as supported on one of its ranking lists, expect that hospital's own tender for medical supplies within 365 days. The money comes from Poland's recovery plan, the EU fund set up after the pandemic, and the tender says so.
- **Where it is public.** The ministry's pages on gov.pl, one list for each round of funding. We read 570 projects: 369 in cardiology, 102 in oncology and 99 in long-term care. 494 are old enough to score.
- **How often right.** 37% (185 of 494), against 12% for similar hospitals that are not on a list. So a listed hospital tenders 3.1 times as often.
    - The same 494 projects in the 365 days before the list: 7% (33).
    - The bench also compares with the same hospitals on random days. We do not print that figure. A hit must be a tender paid from the recovery plan, and no such tender existed before April 2024, so a random day before then can never score. That makes the figure too low, and a low baseline flatters the rule.
- **False alarms.** 63%.
- **How early.** A median 98 days. Half come between 49 and 140 days after the list.
- **The knob.** The window. 180 days: 30% (151 of the 501 projects that are old enough for this shorter window), a median 85 days. 365 days: the 37% above.
- **Verdict.** **Proven.** It held on later data: 39% before 1 July 2025, 37% after.

| What we saw | What happened | Days | Both documents |
|---|---|---|---|
| 12 November 2025: the ministry's [list](https://www.gov.pl/attachment/0633b0e1-7c92-4925-9184-43b1e9b9cf0f) marks the cardiology project of the regional hospital in Suwałki as supported ([the ministry's page for this call](https://www.gov.pl/web/zdrowie/d111-rozwoj-i-modernizacja-infrastruktury-centrow-opieki-wysokospecjalistycznej-i-innych-podmiotow-leczniczych-w-obszarze-kardiologii-osrodkow-zakwalifikowanych-do-ok-ii-i-ok-iii)) | 27 February 2026: the hospital's tender for cardiology equipment, [TED 139496-2026](https://ted.europa.eu/en/notice/-/detail/139496-2026) | 107 | [open](https://before-the-tender.fly.dev/explorer/?signal=w4-device-lists-pl-kpo-org&pair=W4DL-PL-0015) |
| 31 October 2025: the [list](https://www.gov.pl/attachment/426b1eea-831c-4d3b-a743-1cbf5449746a) marks the cardiology project of the interior ministry's medical institute ([the same page](https://www.gov.pl/web/zdrowie/d111-rozwoj-i-modernizacja-infrastruktury-centrow-opieki-wysokospecjalistycznej-i-innych-podmiotow-leczniczych-w-obszarze-kardiologii-osrodkow-zakwalifikowanych-do-ok-ii-i-ok-iii)) | 13 February 2026: the institute's tender for cardiology devices, [TED 105076-2026](https://ted.europa.eu/en/notice/-/detail/105076-2026) | 105 | [open](https://before-the-tender.fly.dev/explorer/?signal=w4-device-lists-pl-kpo-org&pair=W4DL-PL-0024) |
| 10 March 2025: the [list](https://www.gov.pl/attachment/0abc785b-6a9d-4453-abfd-fe45621bd4a3) marks the oncology project of the university hospital in Białystok ([the ministry's page for this call](https://www.gov.pl/web/zdrowie/d111-rozwoj-i-modernizacja-infrastruktury-centrow-opieki-wysokospecjalistycznej-i-innych-podmiotow-leczniczych)) | 18 June 2025: the hospital's tender for a steam steriliser, [TED 393233-2025](https://ted.europa.eu/en/notice/-/detail/393233-2025) | 100 | [open](https://before-the-tender.fly.dev/explorer/?signal=w4-device-lists-pl-kpo-org&pair=W4DL-PL-0027) |

The date in the first column is the day the ministry published the list. The list is a PDF, and the PDF does not print that day. Our date is the file's own date on the ministry's server (the Last-Modified header). The agent that built the rule checked that it equals the publication date printed on the ministry's page for the call, which is linked beside each list. More: [this rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=w4-device-lists-pl-kpo-org). Wave 4 proved two more things on the bench (section 21): lists of the same kind in Romania and Portugal, and the permit applications of New York City's public hospitals.

**Other bodies that must say yes.** The Czech health ministry has a device commission, and a hospital needs its opinion before it buys a costly device. A tender followed 50% of its opinions (226 of 456). But a random day is followed by such a tender from the same hospitals 39% of the time. That gap is thin, and the bench calls it partial. It is card B1 in section 4, with three pairs. In Japan the body that must say yes is the city council. It has to pass the budget of the city's hospital, and that budget names the device. On the list that wave 4 collected, a tender followed 49% of such budget lines (37 of 75), against 7% on random days, a median 105 days ahead. The bench calls that list proven, like the Polish one (section 21). An earlier, shorter list of Japanese budget lines is card B2 in section 4.

### Rule 4. A building announces its tenders

- **The rule.** A public building is tendered in steps, and each step names the building. When a buyer tenders the design of a named building, or temporary premises for the people who use it, expect the tender for the building works within two years. When the works tender is out, expect the tenders for what goes inside within three years: furniture, kitchens, IT, laboratory and medical equipment.
- **Where it is public.** The national tender portals and TED. The first two steps were measured on Hilma, Finland's tender portal. The third was measured across Europe.
- **How often right.** Design, then works: 25% (239 of the 955 design notices that are old enough for the two-year window), against 8.6% for the same buyers on random days. That is 2.9 times as often. With a sample of this size, the true figure lies between 2.3 and 3.6 times. Temporary premises, then works: 36% (27 of 76), against 5.1%. Works, then contents: 10% (1,592 of 15,910 named public buildings in Europe). Such a tender is 3.2 times as common in the three years after the works tender as in the three years before it.
- **False alarms.** 75% after a design tender, 64% after a tender for temporary premises, 90% after a works tender. Part of the 90% after a works tender is not a false alarm at all. Many buyers have a standing contract: a contract signed earlier, from which they can order with no new tender. Such an order never names the building, so we count it as no tender.
- **How early.** Design, then works: a median 326 days. Half come between 180 and 443 days after the design tender. Temporary premises, then works: 170 days. Works, then contents: the first tender for contents comes a median 428.5 days after the works tender, about 14 months (card N1 in section 15).
- **The knob.** For the third step, the contents, the knob is the number of traces you wait for. A building leaves more than one public trace before it is fitted out: a design tender, a permit, an energy certificate and others (section 15 lists them). With one trace, 11% of Finnish public buildings got a tender for their contents. With five traces, 30%. The baseline is the same buildings in the three years before the trace: 1 to 6% (section 15).
- **Verdict.** **Proven** for the first two steps. Both held on later data: 27% before 21 June 2023 and 21% after for the design step, 38% before 4 October 2023 and 30% after for temporary premises. The temporary-premises step was measured on only 76 tenders, so its rates are rough. **Partial** for works, then contents: its window is three years long, and the bench cannot compare so long a window with random days (section 1 says why). The 3.2 times above is our own count of before against after, not the bench's.

| What we saw | What happened | Days | Both documents |
|---|---|---|---|
| 23 January 2022: Finland's foreign ministry tenders the [design](https://www.hankintailmoitukset.fi/fi/public/procurement/64000/notice/91043/overview) of the refurbishment and restoration of Villa Lante | 27 January 2023: the [tender for the building contract](https://www.hankintailmoitukset.fi/fi/public/procurement/81635/notice/118566/overview) of the same project | 369 | [open](https://before-the-tender.fly.dev/explorer/?signal=w4-precursors-fi-hilma-design-works&pair=W4PF0065) |
| 11 February 2021: the company that owns Finland's defence buildings tenders the [design](https://www.hankintailmoitukset.fi/fi/public/procurement/47428/notice/64300/overview) of a barracks renovation in Raasepori, project number PKI2707 | 27 October 2021: the [tender for the building works](https://www.hankintailmoitukset.fi/fi/public/procurement/60005/notice/84743/overview) of an accommodation and training building, under the same project number | 258 | [open](https://before-the-tender.fly.dev/explorer/?signal=w4-precursors-fi-hilma-design-works&pair=W4PF0054) |
| 1 December 2023: the town of Kuusamo tenders the [design](https://www.hankintailmoitukset.fi/fi/public/procurement/95001/notice/140007/overview) of the Nissinvaara school | 22 January 2025: the [tender for the main building contract](https://www.hankintailmoitukset.fi/fi/public/procurement/105057/notice/152687/overview) | 418 | [open](https://before-the-tender.fly.dev/explorer/?signal=w4-precursors-fi-hilma-design-works&pair=W4PF0039) |
| 5 October 2021: the city of Hämeenlinna tenders [temporary premises](https://www.hankintailmoitukset.fi/fi/public/procurement/59048/notice/83291/overview) for the Ruununmylly school | 24 March 2022: the [tender for the renovation](https://www.hankintailmoitukset.fi/fi/public/procurement/67894/notice/96868/overview) of the school | 170 | [open](https://before-the-tender.fly.dev/explorer/?signal=w4sa-fi-temp-premises-then-works&pair=W4SA-FIB-0007) |
| 7 April 2026: the city of Salo tenders [temporary premises](https://www.hankintailmoitukset.fi/fi/public/procedure/30536/enotice/45783/) for the Tupuri school | 16 October 2026: the [tender for the renovation](https://www.hankintailmoitukset.fi/fi/public/procedure/38714/enotice/59512/) of the school and its daycare centre | 192 | [open](https://before-the-tender.fly.dev/explorer/?signal=w4sa-fi-temp-premises-then-works&pair=W4SA-FIB-0076) |
| 5 December 2024: the municipality of Veteli tenders [temporary premises](https://www.hankintailmoitukset.fi/fi/public/procurement/104201/notice/151580/overview) for its school centre | 24 February 2025: the [tender for the renovation](https://www.hankintailmoitukset.fi/fi/public/procurement/106267/notice/154183/overview) of the school centre | 81 | [open](https://before-the-tender.fly.dev/explorer/?signal=w4sa-fi-temp-premises-then-works&pair=W4SA-FIB-0094) |

More: section 15, with three pairs for the last step, works then contents. In the Explorer: [design, then works](https://before-the-tender.fly.dev/explorer/?signal=w4-precursors-fi-hilma-design-works), [temporary premises, then works](https://before-the-tender.fly.dev/explorer/?signal=w4sa-fi-temp-premises-then-works), [works, then contents](https://before-the-tender.fly.dev/explorer/?signal=ted-construction-chain-fit-out). The design step is proven in France too. A call for an architect that names the building is followed by the tender for the works in 26% of cases (3,776 of 14,370), against 4.5% on random days, a median 435 days later (section 21).

### Rule 5. Someone says it aloud in a public meeting

- **The rule.** When a council or board meeting hears that a tender is coming, expect that body's tender for the thing named within a year.
- **Where it is public.** The video recordings of council, board and committee meetings in eight countries. The video sites add captions by machine, and a script searches the captions.
- **How often right.** 68%. We drew 70 statements at random. 12 were not a real announcement and 11 could not be checked. Of the other 47 statements, 32 were followed by a tender. Run by script alone, with nobody reading, the rate is 21% (602 of 2,916 statements).
- **Baseline.** 0.8%. This is how often a statement matches a tender by chance. To measure it we shuffled the statements: each one was matched against the tenders of a different buyer, one that had not said it. Only 22 of the 2,916 matched a tender.
- **False alarms.** 32% of the statements we could check (15 of 47).
- **How early.** A median 83 days. This figure comes from a larger set than the 70 statements above: all 267 pairs of a statement and its tender that passed a second reading, in 8 countries (section 5). Half come between 22 and 176 days after the meeting.
- **The knob.** The kind of statement. After a decision to launch a tender, the tender comes a median 59 days later. When an officer only mentions the purchase in a presentation, the tender comes a median 138 days later.
- **Verdict.** No bench verdict yet. The agents that did this research measured it themselves, and a second reading removed 41 pairs and kept 267, of which 38 are marked weak. The document check then passed 150 of the 267 (56%). For each of those we kept a sound clip of the sentence and a copy of the tender notice, and the two name the same purchase. An earlier version, with 15 statements from Finnish counties, is dead on the bench. 13 of the 15 were followed by a tender (87%), but so were 79% of random days: those counties tender the same kinds of service all year.
- **What it is not.** It is not a secret that only a listener hears. The sentence is usually in the written record too. We read the written record of the same meeting for 256 pairs: its minutes and its agenda papers. In 212 the sentence is there too. In 18 it is there only in part, and in 26 not at all. Those 26 came a median 136 days before the tender.

| What we saw | What happened | Days |
|---|---|---|
| 3 March 2026: in the council of the Kymenlaakso county in Finland, a councillor says the tender for hired doctors is being prepared. [Video, at 3 hours 51 minutes](https://www.youtube.com/watch?v=OUBPUcpWBMg&t=13889s). The minutes hold part of it | 19 October 2026: the tender for doctor services, [TED 722501-2026](https://ted.europa.eu/en/notice/-/detail/722501-2026) | 230 |
| 26 February 2025: in the council of Solrød in Denmark, the mayor says the town's audit will be tendered again. [Video, at 1 hour 22 minutes](https://solrod.kommune-tv.dk/watch/9736?t=1h21m56s). It is not in the minutes | 4 September 2025: the tender for audit services, [TED 578733-2025](https://ted.europa.eu/en/notice/-/detail/578733-2025) | 190 |
| 4 September 2023: in the council of the city of Lahti in Finland, a councillor says the audit committee has decided to put the city's audit out to tender. [Video, at 15 minutes](https://www.youtube.com/watch?v=xMc9MJ73vt4&t=921s). It is not in the minutes | 16 October 2023: the tender for audit services, [TED 626089-2023](https://ted.europa.eu/en/notice/-/detail/626089-2023) | 42 |

More: section 5.

### Already in Viran's toolbox, confirmed

The five rules above are traces that Viran does not use as a warning today. It does use the buyer's own notices, so they are not among the five. We put them on the same bench anyway. They are the yardstick: a new trace is worth having when it comes earlier than these, or where the buyer publishes no notice of its own.

Three terms. A **prior notice** is a notice in which the buyer itself announces a purchase before the tender. Many prior notices fill in one field, "Estimated date of publication of a contract notice within this procedure". That is the **planned date**. A **market consultation** is a notice that asks suppliers for input before the tender is written.

| The buyer's own notice | How the tender is matched | A tender followed | Random days | Median warning | Verdict | Is it the same purchase? |
|---|---|---|---|---|---|---|
| A prior notice with a planned date, on TED | Same buyer, same product group, and a title that begins like the title of the prior notice. The tender must come within 90 days of the planned date | 41% (12,523 of 30,213) | 4.3% | 36 days | **Proven** | Yes: 34 of 40 hits read by hand, and 401 of 402 on the document check |
| A planning notice on Norway's tender portal: a prior notice or an invitation to talk with suppliers | Same buyer, and three words of the title that name the thing bought. Within a year | 44% (832 of 1,903) | 6.7% | 92 days | **Proven** | Yes: 27 of 30 hits read by hand |
| A contract ends and cannot be renewed (section 9) | Same buyer, and the new tender repeats the first 80 characters of the old title | 21% (12,625 of 60,453) | 12% | 274 days | **Proven** | Mostly: 64% on the document check (153 of 240) |
| A market consultation, by product class | Same buyer and same product group. The title is not compared | 65% (492 of 753) | 40% | 86.5 days | **Partial** | Mostly not: 18% on the document check (150 of 842 hits, a wider set than the 492; see below) |

Why 842 hits when the last row has 492? The row counts a consultation only when its full year has passed. The document check also took the newer consultations, and some of those have their tender already. Together that is 842 hits, and 150 of them passed (18%).

- **The prior notice is a short warning.** Buyers publish these notices late: half of them set the planned date at most 37 days ahead. Half of the tenders come between 16 and 67 days after the notice. Where the planned date is 60 days or more ahead, the tender comes a median 109 days after the notice. Of those notices 20% get the tender (1,948 of 9,523), against 3.8% on random days.
- **Its knob** is how far from the planned date the tender may fall. Within 30 days: 33% (10,439 of 31,884). Within 90 days: the 41% in the table. Within 270 days: 46% (11,636 of 25,095). The totals differ because a wider window can only be scored on older notices.
- **It held on later data:** 40% before 26 August 2025, 46% after. For medical equipment and supplies the rate is the same: 41% (1,286 of 3,166) against 3.8%, a median 37 days. In Norway, for medical equipment: 58% (183 of 313), a median 105 days.
- **Why the market consultation is partial.** It reaches the bench's pass marks: a tender follows 65% of the consultations. But its verdict was then changed from proven to partial, because its matches do not hold. Its match is loose, the same buyer and the same product group. When the document check ran on its hits, only 18% passed. In most of the others the later tender was another purchase of the same buyer. So the 65% is true only as "this buyer will tender in this product group", and the card counts as partial, in this report and among the 982 partial variants of the bench. Two more cards that passed the bench use the same loose match, and each now carries its document check:
    - A prior notice of any kind, matched by buyer and product group: 74% (4,450 of 6,000) against 42%. Document check: 36% (151 of 421). The bench's count now has it as partial too.
    - The buyer states when its next tender comes (card S2): 66% (549 of 835) against 41%. Document check: 47% (152 of 322). On the bench's list of verdicts it is still proven. We would treat it as partial, because under half of its hits were confirmed. That is our judgment: nobody set a pass mark for the document check.

Three pairs for the prior notice with a planned date. We chose them ourselves from the Explorer's list.

| What we saw | What happened | Days | Both documents |
|---|---|---|---|
| 8 July 2025: the Kainuu wellbeing county in Finland gives prior notice of an MRI system, with 31 August 2025 as the planned date, [TED 441143-2025](https://ted.europa.eu/en/notice/-/detail/441143-2025) | 15 October 2025: its tender for the MRI system, [TED 678504-2025](https://ted.europa.eu/en/notice/-/detail/678504-2025) | 99 | [open](https://before-the-tender.fly.dev/explorer/?signal=w4-exhaust-pin-planned-date-all-same-object&pair=W4EXN0104) |
| 7 June 2024: the teaching hospital of Nitra in Slovakia gives prior notice of a device for fusion biopsy of the prostate, with 26 July 2024 as the planned date, [TED 338423-2024](https://ted.europa.eu/en/notice/-/detail/338423-2024) | 30 September 2024: the tender with the same title, [TED 587229-2024](https://ted.europa.eu/en/notice/-/detail/587229-2024) | 115 | [open](https://before-the-tender.fly.dev/explorer/?signal=w4-exhaust-pin-planned-date-all-same-object&pair=W4EXN0111) |
| 29 October 2024: the public dental service of Stockholm county in Sweden gives prior notice of rotating instruments and dental equipment, with 21 January 2025 as the planned date, [TED 656442-2024](https://ted.europa.eu/en/notice/-/detail/656442-2024) | 29 January 2025: the tender with the same title, [TED 61761-2025](https://ted.europa.eu/en/notice/-/detail/61761-2025) | 92 | [open](https://before-the-tender.fly.dev/explorer/?signal=w4-exhaust-pin-planned-date-all-same-object&pair=W4EXN0107) |

All three passed the document check. They were picked among hits where the tender came 30 days or more after the notice, so they run longer than the median of 36 days. More: [the prior notice in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=w4-exhaust-pin-planned-date-all-same-object), [the Norwegian form](https://before-the-tender.fly.dev/explorer/?signal=no-doffin-planning-notice-title-three-object-words) and section 21. Market dialogue notices on the national portals of Norway, Denmark, Scotland, Sweden and the Netherlands are followed by a tender for the same thing in 24 to 48% of cases, against 5 to 8%.

### What is not in these five

- **The satellite: one case, and a confirmation only.** Our film shows one hospital site seen from orbit. That is one case. A wide test followed, on 4,739 building sites where a satellite image shows when the ground was cleared. 4% of them got a tender for their contents within two years. The image confirms that the works have started. It is not a first alarm: the tender for the building works comes about 13 months before the ground is cleared (section 6).
- **Money without a code is dead.** A grant or a donation, matched by buyer alone: 98% against 98% on random days. Viran suggested it in its brief. Section 17 shows it with the other dead ideas.
- **The buyer's own notices** are in the block above: the prior notice, the market consultation and the end date of a contract. Viran reads them already.
- **The Czech device commission** was our first example for rule 3. At 50% against 39% on random days it is partial, so the Polish lists took its place (card B1 in section 4).

### The proof on a frozen list

All five rules were scored by looking back, with everything we know today. One test was built to use only what was known on a past day. In the United States an agent rebuilt the list of open predictions as it stood on 28 November 2025, from records dated up to that day only. Then it checked what the next twelve months brought. Section 11 has the table: seven of eight kinds of trace were followed by a tender more often than the group they were compared with. The strongest is the notice that seeks a designer for a veterans' hospital. Of 999 projects that had one, 128 got their building tender within the year. Does the designer notice really come first? We tested it with the reverse question: does a designer notice ever come after the building tender? For that we took a second group of projects, apart from the 999. On the freeze day, these 2,109 projects had a building tender and no designer notice. Only 2 of them got a designer notice within the year. So a building tender often follows a designer notice (128 of 999), and a designer notice almost never follows a building tender (2 of 2,109). The designer notice comes first (section 11).

### What to work on first

A full list of open predictions would flood a sales team. A second team of agents gave each one a likelihood and tested the likelihoods on the past (section 22). The test found the likelihoods accurate below 20% and too high above it. So each table below prints two numbers for a row.

- **Model says** is the likelihood itself. The model is not an AI. It is a count: the share of past traces of the same kind, in the same country and sector, that got their tender.
- **Came, of 100 like it** is the tested number. Take 100 past predictions that the model put in the same range, such as 40 to 60%. The column says how many of them got their tender.

As of 29 November 2026, 00:32 UTC, the list has 485,798 expected tenders. We split it in two, and we show Viran's market first: Finland, then the other 30 countries in Viran's own dataset, then the United States.

**List 1: the buyer has not announced it.** 291,381 rows. The trace is a failed tender, a project code, a ministry's list, a vote or a tender for an earlier step of the same building. A supplier who reads only what buyers announce does not have these. Finland has 175 medical rows on this list. The model gives 20% or more to twenty of them. Several of the twenty are for the same buyer, so we show one row per buyer, which makes twelve rows. Ten of them are for supplies and devices, and they are the table below. The other two are building works at hospitals (section 22).

| # | Buyer | What | Expected between | Came, of 100 like it | Model says | The trace |
|---|---|---|---|---|---|---|
| 1 | Etelä-Savon hyvinvointialue | A dialysis water unit for the hospital in Savonlinna | 29 Nov 2026 and 18 Feb 2027 | **36** | 58% | [tender stopped, 25 Nov 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/35782/enotice/62938/) |
| 2 | Etelä-Pohjanmaan hyvinvointialue | A SPECT-CT scanner | 30 Nov 2026 and 28 Feb 2027 | **36** | 49% | [tender stopped, 20 Nov 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/39379/enotice/62553/) |
| 3 | Pohjois-Karjalan hankintatoimi | Tissue paper for 2026 to 2028 | 1 Dec 2026 and 28 Feb 2027 | **36** | 46% | [tender stopped, 17 Nov 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/33985/enotice/62113/) |
| 4 | Ylioppilaiden terveydenhoitosäätiö sr | Intraoral scanners for dental care | 1 Dec 2026 and 28 Feb 2027 | **36** | 46% | [tender stopped, 17 Nov 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/38655/enotice/62259/) |
| 5 | HUS-yhtymä | Hand disinfectants | 30 Nov 2026 and 12 Mar 2027 | **36** | 41% | [tender stopped, 12 Nov 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/38974/enotice/61750/) |
| 6 | Lapin hyvinvointialue | Mammography examinations with reports | 30 Nov 2026 and 4 Mar 2027 | **21** | 31% | [tender stopped, 27 Oct 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/37133/enotice/60320/) |
| 7 | Sansia Oy | Hospital textiles: bed linen and underwear | 1 Dec 2026 and 23 Jun 2027 | **21** | 30% | [tender calendar entry, 27 Nov 2026](https://www.hankintakalenteri.fi/TulevatHankinnat/TulevatHankinnat) |
| 8 | Pohjois-Pohjanmaan hyvinvointialue | Cardiology supplies | 5 Dec 2026 and 14 May 2027 | **21** | 28% | [stop-gap contract, 1 Jul 2026](https://ted.europa.eu/en/notice/-/detail/449930-2026) |
| 9 | Varsinais-Suomen hyvinvointialue | A CT scanner | 3 Dec 2026 and 28 Feb 2027 | **21** | 26% | [tender stopped, 21 Oct 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/38817/enotice/59817/) |
| 10 | Fimlab Laboratoriot Oy | Blood sampling tubes and urine sample containers | 2 Dec 2026 and 16 Mar 2027 | **21** | 22% | [tender stopped, 7 Oct 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/37439/enotice/58749/) |

Eight of the ten are tenders that the buyer stopped in the last weeks (rule 2). They rank highest because a failed tender comes back fast, and these are days old. A trace loses likelihood with every week that passes with no tender. Row 7 is a line in the tender calendar that a purchasing company publishes on its own website. Row 8 is a short contract signed with no competition, to bridge the time until a new tender.

The other countries in Viran's dataset show the same kind of row at the top. For their 20 likeliest rows for medical supplies and devices the model says 52 to 67%, and 17 of them are tenders that failed in the last weeks. Rows that start from money sit lower. The likeliest row from a grant list stands at 33%: scientific equipment for a Spanish university. The likeliest from a project code stands at 28%: an MRI scanner for a Greek hospital. The open rows from Poland's lists (rule 3) are old: the likeliest of them have been silent for nine months. So none of them reaches 6%, though a fresh list scores 37%.

The forecast also counts building works at hospitals as medical. With those included, the 20 likeliest medical rows on list 1 are all building works at Italian hospitals, at 68 to 69% by the model. The trace is the contract for the design, and the tender expected is the one for the works. A seller of devices cannot bid on those. So section 22 shows them as their own list, "works at hospitals", and keeps them out of the tables for supplies and devices.

**List 2: the buyer has said it itself.** 194,417 rows. The trace is a prior notice, a market consultation, draft documents put out for comment, a published purchasing plan, or the end date of a running contract. These rows get the highest figures of all: for medical the model says up to 87% in Finland and up to 90% in the other countries. Viran reads most of them already, so they come second. Section 22 shows the ten likeliest for each place.

The file `forecast_top20_by_sector.csv` has the same two lists for seven sectors: for each place, both lists, up to 20 rows each. Rows from outside Viran's market, such as projects that the World Bank pays for in Africa, stay in the full list and are counted. They are not in these tables.

## The result in numbers

- **One count.** The bench has scored **1,633** rule variants, all under one definition of a hit. Each country and setting is scored on its own. The verdicts: **382** proven, **982** partial, **269** dead. That is the count on 29 November at 00:58 UTC, the same one the Explorer prints. As said above, a variant is one rule in one country with one setting. The first 156 were scored by Saturday evening. Wave 4 added the rest from then on, most of them variants by country and sector (section 21). Our first pass called its list "60 traces". The bench split those 60 into variants and added new ones. Its count of variants is the only count this report uses.
- **Pairs.** A pair is one trace and the tender that followed it. The count we stand behind is the one from the hardest test we ran, the document check: **58,518** pairs passed it. A script fetched both documents of a pair again and searched each for the line that ties the two together, a code or the title and the buyer. A pair passed when the line stood on both and the trace was dated first. The script tried 68,486 pairs from our earlier rounds and rejected 9,968 of them (15%). About 13,000 of the pairs that passed are from Guatemala's project register. For those the trace was a copy saved earlier, not fetched afresh, so they prove less than the others. The other counts are older and smaller. They all concern our first proof table, a much shorter list:
    - Our first proof table lists **2,577** pairs.
    - 1,897 of them have both links and the two dates in the right order. This test checks nothing else. It does not show that the two documents are about the same purchase.
    - 1,526 of the 2,577 were among the pairs that the document check tried, and **813** of those passed (53%). Pairs matched by an exact code passed 677 times out of 785 (86%). Pairs matched by reading, the same buyer and the same kind of thing, passed 136 times out of 741 (18%).
    - The weakest group is the pairs that were matched by reading and whose trace is not a tender notice: 72 of 598 passed (12%).

    So a count of pairs is not the main proof of this report. The main proof is three things. The first is the five rules above, each with pairs that passed a document check or that we opened ourselves. The second is the code check, which shows that a code was public before its tender (section 3). The third is the test on a frozen list (above, and section 11). Section 2 has the table row by row.
- **Viran's own data.** Of its 8,615 tenders, **545** came with a prior notice. Our rules flag **607** other tenders, a median of **111 days** before the tender. **206** of those are flagged by an outside source, meaning a register, a plan or a grant list, a median **468 days** before. The other 401 are flagged by the buyer's own earlier tender for the same thing. In 376 cases that tender had ended with no winner. In the rest, the buyer had stated when the next one would come. Wave 4 ran the test again with more registers and a stricter match, exact identifiers only: 652 tenders (7.6%), a median 183 days before. The two runs used different sources, so their counts cannot be summed (section 12).
- **Two countries, end to end.** In Finland, seven kinds of trace were scored against all 95,465 tenders on the national portal. Together they announce 18.1% of the tenders since 2025, a median of 194 days ahead. For medical supplies and devices it is 37.9% (section 13). In the United States, one agent followed 11 public steps before a tender and kept 4,233 pairs (section 14).
- **Option years.** A contract often has a first end date and option years after it. Viran asked which date to count from. In Finland and in the United States it is the final end date, after all option years. Illinois, in the United States: when a contract reached a first end date with renewals left, a new tender came for 25 of 657. When it reached its final end date, a new tender came for 283 of 847 (section 9).
- **Sectors.** We began with medical and laboratory equipment. Construction is next: one new building sets off a chain of tenders, and each step is public (section 15). After that, every sector.
- **Where.** The traces with their own card cover 16 countries: Finland, Sweden, Ireland, the United Kingdom, the Netherlands, Poland, Czechia, Slovakia, Italy, Spain, Greece, Japan, Taiwan, China, Colombia and Canada. One more card covers the countries that borrow from the World Bank, and one covers the German state of Thüringen.
- **When.** We worked in rounds, which we call waves. The first two built the first list. A third and a fourth went wider on Saturday evening and night: more countries, more sectors, and every public step we could find in Finland and the United States. Their results are marked **wave 3** and **wave 4** where they appear. Our audit (section 2) has not checked them.
- **What we built**, in one line each:
    - The Stage is a site that walks through this story with live data: [before-the-tender.fly.dev](https://before-the-tender.fly.dev/).
    - The Lab is the bench: one script that scores any idea and writes its card.
    - The Explorer opens any rule and shows its source documents side by side: [before-the-tender.fly.dev/explorer](https://before-the-tender.fly.dev/explorer/).
    - Tender Watch is the supplier's agent, a program that runs every day (section 16). It holds 5,276 open predictions and checks six tender portals. Its list holds the rules that were ready when it was built on Saturday morning. The forecast of section 22 is a later and much longer list.

## Words we use

| Word | What we mean |
|---|---|
| Tender | A public body announces that it wants to buy something and invites companies to bid. |
| Buyer, supplier | The public body that buys. The company that wants to sell to it. |
| Trace | Anything public and dated that a purchase leaves behind before its tender. |
| Code | An identifier that a public body gives one funded project, and that later documents about the project must quote, the tender included. A grant number, a project number and a plan-line number are all codes in this sense. Mostly the code comes on the day the money is approved; in Greece it comes some months before the money (card A7). In a few countries the code names one planned purchase and not one funded project (section 3). A product code is a different thing: it names a kind of goods, not one project. |
| Register | An official public list that is kept up to date, such as a list of funded projects. |
| Prior notice | An early announcement by the buyer itself that a tender is coming. It is optional, and most buyers skip it. |
| Direct award | A purchase handed to one supplier with no competition. Nobody else can bid. |
| Competitive procedure | Any purchase where more than one supplier may bid. A tender is the usual kind. |
| How early (lead time) | The number of days from the day a trace became public to the day the tender was published. |
| Median | The middle value. A median of 190 days means half the tenders came sooner and half came later. |
| How often right (hit rate) | Out of all traces of one kind, the share that were followed by a tender. |
| Baseline | How often such a tender shows up anyway, without the trace. A hit rate means most when it is set against its baseline. |
| Bench | Our name for the one test that every idea goes through. It is a script with fixed rules. Section 1 describes it. |
| Idea | Also called a rule variant. On the bench, one rule of the form "after this event, expect that tender inside this window". The same rule for another country, or with a stricter match, counts as another idea. So one trace can give several ideas. |
| Margin of error | A rate counted on few events is uncertain. The margin of error is the range in which the true rate lies with 95% certainty. |
| Pass mark | A fixed limit on the bench, such as "the median warning is 30 days or more". An idea is proven only if it meets all six. |
| Placebo | A fake version of a rule, used as a check. If the rule says "expect the next tender 12 months after the last one", the placebo says "expect it 18 months after". If the placebo is right as often as the rule, the rule tells you nothing about timing. |
| Counted forwards, counted backwards | Forwards: start from the traces and count how many got a tender. That gives the hit rate. Backwards: start from the tenders and count how many had a trace. That shows the trace exists, and says nothing about false alarms. |
| False alarm | A trace that no tender followed. |
| Miss | A tender that came with no trace before it. |
| Agent | An AI program that carries out a task we give it, such as "collect this register and match it to tenders". Section 19 says how we used them. |
| Card | The write-up of one kind of trace in this report. Every card has the same lines, so cards can be compared. |
| Open prediction | A trace we have seen, with no tender yet. Many cards end with a count of them, such as "333 are open now". |
| Kind of trace | One row of our test list (section 20). Most rows are one trace in one country. A few hold several countries or two related traces, because that is how the research was split. |
| Pair | One trace and the tender that followed it, each with a date and a link. |
| TED | The European Union's official tender journal. Every large tender in the EU is published there with a number, such as TED 698049-2026. |

## 1. The method, and why it can be trusted

Viran, the company that set this challenge, told the teams that a good way of finding and testing traces is worth more than one well-proven trace, as long as the way can be trusted. So the method comes first. It has two parts. Two routes find ideas. One bench tests every idea in the same way, and the bench gives the verdict. We do not.

![Two ways to find a trace, and one bench that tests every one.](fig/shot2.png)

### Two ways to find a trace

**Route A: follow the code.** Some countries give every funded project a code and require later documents to quote it. A script finds these codes. It rewrites every code-like string in a tender notice as its shape: each letter becomes A and each digit becomes 9, so C14D25002890007 becomes A99A99999999999. Then it looks for a shape that repeats across thousands of notices. It needs no knowledge of any country. Section 3 explains it.

**Route B: who must say yes.** Where there is no code, we ask one question for each country: who has to say yes before this purchase can happen, and what do they publish? The answer may be the decision itself, or the plan that a buyer publishes once the decision is made. Section 4 explains it.

Ideas can also come from anywhere else: words spoken in a council meeting, a satellite image, a cancelled tender. Sections 5 to 8 cover those. Wherever an idea comes from, it goes through the same bench.

### One bench that tests every idea

The bench is one program. An agent built it on Saturday 28 November, after our audit (section 2) had shown that our earlier tests were not all counted the same way. Every figure in this report that says "on the bench" comes from it.

![The bench: what goes in, what counts as a hit, the two baselines, the pass marks and the verdicts.](fig/bench.png)

**What goes in.** A list of dated events and one sentence. Each event has a date, an organisation, a link, and a code if there is one. The sentence is the rule: "if we see this, expect that kind of tender within so many days". Nothing else goes in.

**What it is tested against.** 4,720,359 notices published from January 2021 to 27 November 2026: all of TED, plus the challenge's own data set. 2,120,847 of them are tenders.

**What counts as a hit.** There is one definition, and it is the same for every idea. A hit is a tender for which all four of these hold:

1. It was published after the event. The same day does not count.
2. It came inside the number of days the rule states. We call that the window.
3. It is a new tender. If the event is itself a tender notice, a later correction of that notice does not count. If the event is a prior notice, the tender that follows it does count, because a prior notice comes before any tender exists.
4. It is tied to the event by the exact code. Where there is no code, it must come from the same organisation and be the kind of purchase the rule names.

A notice that says a contract was awarded never counts. By then a supplier can no longer bid.

**The two baselines.** A rule such as "this hospital will tender a scanner" is often right for a dull reason: a big hospital tenders scanners all the time. So the bench asks two more questions about every rule.

- *The same organisations on random days.* For each event the bench draws 20 random days for the same organisation. It counts how often the same kind of tender follows a random day inside the same window. A random day close to the event is left out. Here is why. Say the event is on 1 March and its tender comes on 1 May. A random day of 10 March would be followed by that same tender, and the baseline would get credit for the rule's own hit.
- *Similar organisations on the same days.* For each event the bench picks five organisations that had no such event. They are from the same country, of the same kind where we can tell, and they tender such things about as often as the organisation that had the event. The bench counts how often they tender inside the same window.

A rule must beat both, with one exception. A rule that matches by code cannot be compared with the two baselines, so it gets a different check. The baselines ask how often a tender turns up by chance. With a code nothing turns up by chance: a tender either quotes the code or it does not. A random day never produces a tender that quotes one particular code, and neither does another organisation. So both baselines would be zero and would say nothing. The risk with a code is a different one. A code is created before its tender, but the public register can show it days or weeks later. By then the tender may already be out, and the code warned nobody. So the bench takes every code that appears in a tender and asks which came first: the code in the register, or the tender. The code must be first for at least nine codes in ten. Otherwise the rule cannot pass.

**The pass marks.** They are written at the top of the program, and no idea got pass marks of its own. An idea is **proven** when it passes all six:

1. There are enough events, and nobody picked them. At least 30 events are old enough to score, which means their window has closed. The list must also be complete: it holds every event of its kind, not only the ones that somebody already matched to a tender.
2. The hit rate is 10% or more, even at the low end of its margin of error.
3. The hit rate is at least 1.5 times each baseline. We call the hit rate divided by the baseline the ratio. The ratio has a margin of error too, and its low end must be at least 1.2. A rule that matches by code has no baseline, so it skips this mark. Mark 4 decides for it.
4. The trace really comes first. A trace and a tender can match and still be in the wrong order: the tender was already out on the day of the trace. That is not a hit. So the bench takes every matched pair and counts how often the trace is the earlier of the two. It must be at least nine in ten. For a code, this is the same which-came-first check as above.
5. The median warning is 30 days or more.
6. It holds on later data. The events are split at a cut date, and the later events must keep at least half the hit rate of the earlier ones.

An idea is **dead** when one of three things is true, on a complete list of at least 10 events:

- Its hit rate cannot be told apart from random days, and more data would not change that. The bench decides this with one number: the hit rate divided by the rate on random days. That ratio has a margin of error. Pass mark 3 asks for a ratio of 1.5. In words, the idea is dead when it may be no better than chance and is very unlikely to reach 1.5. In numbers: the low end of the ratio's margin is 1.0 or less, and its high end is under 1.5.
- The baseline is already 67% or more. Then even a hit rate of 100% would be less than 1.5 times the baseline. These organisations tender so often that the event cannot add enough.
- The tender came first for more than half of the matched events.

Everything else is **partial**: there is something, and at least one pass mark is missed. The card says which one.

In short, "proven" means: counted on a complete list (mark 1), clearly better than chance (marks 2 and 3), ahead of the tender (marks 4 and 5), and still true on later data (mark 6). It does not mean a high hit rate. A proven trace can be right one time in seven.

### The verdicts

By 00:58 UTC on 29 November the bench had scored **1,633 rule variants: 382 proven, 982 partial and 269 dead.** Each country and setting is scored on its own. The same rule in two countries is two variants, and so is the same rule with two settings. A variant is the same thing as an "idea" in the table "Words we use", and the tables below say idea.

| Scored in | Ideas | Proven | Partial | Dead |
|---|---|---|---|---|
| The first 156, by 21:24 UTC on Saturday | 156 | 13 | 99 | 44 |
| Added since, in wave 4 | 1,477 | 369 | 883 | 225 |
| All | 1,633 | 382 | 982 | 269 |

The first ideas were the traces of our first list (section 20). Others were written for the bench. They include the two ideas in Viran's brief (a contract's end date, and a donation or grant) and the test Viran asked for on a call (cancelled tenders). Wave 4 took the ideas that worked to more countries and sectors, and tested new ones. Section 21 lists it group by group.

**A card can pass and still be lowered.** In wave 4 the agents read a random sample of the matched pairs of each idea the bench called proven, and the document check opened the documents of the hits. Where too many pairs turned out to be a different purchase, or the comparison was unfair, the idea was lowered. 143 ideas were lowered this way. The table above counts them with their lowered verdict, not as proven. The first row of the table holds the first 156 ideas, the ones scored by 21:24 UTC on Saturday. Twelve of them changed verdict in wave 4: seven went from proven to partial, and five from partial to dead. The row counts them as they stand now. The seven that went to partial:

- **One version of the contract end date rule.** It counts a new tender as a hit when its title begins like the old contract's title. (A stricter version, which asks for the same first 80 characters, is proven. Section 9 sets the versions side by side.)
- **Spain's market consultations matched by product group.** We read 20 of its hits by hand, and in only 8 was the tender for the purchase that the consultation was about.
- **A United Kingdom card.** A market engagement notice there states when the tender will come, and the card tests whether that date is kept. It found 25% of the stated dates kept within 30 days (1,155 of 4,600). But the card used the wrong baseline. Its baseline only says how often these buyers publish any tender, and that does not test whether a date is kept. A fairer test, on a longer list of 6,784 notices, swapped the dates between notices. The real dates were kept 1,822 times, and the swapped dates 876 times. So a stated date beats chance, but three stated dates in four are still missed. (The United Kingdom cards in the table below are other cards, and they stay proven.)
- **The buyer asks the market first, matched by buyer and product group.** The document check passed 18% of its hits (150 of 842). Most of the others are the same buyer buying something else.
- **The buyer's own prior notice, all sectors, matched the same way.** The document check passed 36% of its hits (151 of 421).
- **The Inter-American Development Bank approves a project, then its first tender for building works.** All 20 hits read by hand hold. But a tender is only 1.19 times as likely after the approval as on a random day of the same project, and the bench asks for 1.5 times.
- **The World Bank asks for a consultant to supervise works, then the works tender.** The works are tendered almost as often before that call (22.9%) as after it (30.5%).

Five went from partial to dead on more data: (1) the Finnish bankruptcy trace, (2) the notice for a new hospital building matched by buyer, (3) the Québec research grants (card B10 in section 4), (4) Spain's market consultations for medical purchases, matched by product group, and (5) the same for the Netherlands.

The table "Viran's ideas on the bench", further down, shows how Viran's ideas scored. Some rows in the tables below are marked "new". The bench scored those between 18:05 and 21:24 UTC on Saturday, after the first version of this report was written.

The table below lists the 13 ideas of the first 156 that the bench counts as proven today. One of the 13 is matched loosely, by the same buyer and the same product group. It is the idea "the buyer states when its next tender comes". The document check (explained under "How to read a rule") passed 47% of its hits, and its row says so:

| Idea | Tender followed | Baseline, or the check for a code | Median warning |
|---|---|---|---|
| Italy's project code, for building works of EUR 5.4 million or more (rule 1, card A1) | 19% (562 of 2,901) | Code check: 92% (688 of 751) | 202 days |
| Italy's project code, for building works of EUR 2.2 to 5.4 million (card A1) | 14% (809 of 5,762) | Code check: 92% (1,084 of 1,175) | 231 days |
| Italy: a line in a buyer's purchase programme, for medical and laboratory equipment (card A2) | 15% (295 of 1,984) | Code check: 91% (428 of 472) | 152 days |
| United Kingdom: pipeline notices, all sectors (card A8) | 14% (739 of 5,210) | Code check: 98% (1,314 of 1,341) | 142 days |
| United Kingdom: pipeline notices, medical and laboratory (card A8) | 18% (57 of 324) | Code check: 100% (108 of 108) | 181 days |
| United Kingdom: a pipeline notice that states a planned tender date. The tender comes between 60 days before and 180 days after that date (new) | 18% (825 of 4,496) | Code check: 98% (1,294 of 1,316) | 121 days |
| The buyer states when its next tender comes (card S2). Document check: 47% of the hits (152 of 322) | 66% (549 of 835) | 41% on random days | 357 days |
| The European Bank for Reconstruction and Development: a borrower publishes its first general notice for a project. The first tender quotes the project number (new) | 56% (210 of 372) | Code check: 97% (314 of 324) | 50.5 days |
| Japan: a national body asks for comments on a draft specification. The tender for the same item follows within 100 days (new) | 59% (577 of 982) | 7.7% on random days | 59 days |
| The same, for medical and scientific equipment (new) | 65% (199 of 305) | 9.7% on random days | 56 days |
| United Kingdom: a market engagement notice. The tender carries the same procurement number (new) | 42% (2,257 of 5,437) | Code check: 98% (4,346 of 4,443) | 99 days |
| The same, for notices that state a value (new) | 55% (1,986 of 3,631) | Code check: 98% (3,854 of 3,919) | 98 days |
| United Kingdom: a planned procurement notice. The tender carries the same procurement number (new) | 60% (470 of 786) | Code check: 96% (952 of 988) | 49 days |

Rows with a code check match by an exact identifier: a project code, the code of a plan line, or the procurement number of a notice. (The UK procurement number counts as a code because the buyer's planning notice makes it public before the tender. A file number that first shows up in the tender itself does not.) In place of a baseline, the row shows the code check: of the codes that appear in a tender, the share that were public before that tender. The hit rates of the Italian rows and of the UK pipeline rows are low because most codes never appear in a tender we can see. What makes them proven is that the match is exact and the code comes first. A code can appear in a tender and still not be a hit. In the first row 751 codes appear in a tender, and 562 of them are hits. The other 189 are not hits. For 63 of them the tender came before the code was public. For the remaining 126 it came after the code, but outside the rule's window.

### Viran's ideas on the bench, and those nearest to them

| Idea | Tender followed, against random days | Verdict |
|---|---|---|
| A contract's end date, as first written: the same buyer tenders in the same product category around that date | 71% against 60%. Most buyers tender in the same category every year anyway | Partial |
| The same, tightened: the contract says it cannot be renewed, and the new tender carries the first 80 characters of the old title | 21% against 12%, which is 1.78 times | **Proven**. Document check: 64% of the hits (153 of 240) |
| A contract's first end date when the contract has option years. Loose match: any tender of the same buyer in the same product category counts (section 9) | 39% against 37% | Dead |
| A large grant or donation to a university, then a laboratory tender | 98% against 98%. Large universities tender laboratory equipment all the time | Dead |
| A cancelled tender comes back (Viran asked for this test on a call; section 8) | 29% against 9.0% on the complete list. 32% against 10% on the first sample | Partial: the median warning is 25 days, and the pass mark is 30 |
| A prior notice with a planned date, then a tender with the same title (in Viran's toolbox already) | 41% against 4.3% | **Proven**. Document check: 401 of 402 hits |
| The buyer asks the market first, matched by buyer and product group | 65% against 40% | **Partial**. It passed the bench and was lowered: the document check passed 18% of the hits (150 of 842) |
| The buyer's own prior notice, all sectors, matched by buyer and product group | 74% against 42% | **Partial**. It passed the bench and was lowered: the document check passed 36% of the hits (151 of 421) |
| The buyer's own prior notice, medical and laboratory equipment | 84% against 65%. Those buyers tender in their category so often that the notice adds less. Median warning 24 days | Partial |
| Service contracts come back every four years | 37% against 40% | Dead |
| A tender to build a hospital, then a tender for imaging equipment by the same buyer | 31% against 28% | Partial. Section 15 has the sharper version, which names the building |

### One knob on every card

Viran asked how a rule can be tuned: fewer false alarms, or fewer misses. Every idea has one main knob, and what the knob is differs from idea to idea: a size limit, a window, how strictly two titles must match. The bench scores the idea at three settings of that knob: cautious, balanced and wide. *Cautious* is the strict setting: fewer tenders count as hits, and fewer of those hits are chance. *Wide* is the loose setting: more tenders count as hits, and more of them would have come anyway. The contract end date is an example. The event is the award notice of the old contract, which states the end date. The knob is how far from that end date the new tender may fall. From four months before to one month after, the hit rate is 2.2 times the rate on random days. From six months before to two months after, it is 1.78 times. From twelve months before to three months after, it is 1.43 times, and it catches more tenders. (These are the figures of the proven version of this card, section 9.) Section 10 gives the knob for each main trace.

### Why bench figures differ from our earlier ones

Before the bench existed, each agent counted its own trace in its own way. The bench is stricter in five ways:

1. Only a tender counts. An award or a direct award does not.
2. The tender must come after the event, and it must be a new tender, not a correction of the event's own notice.
3. An event is scored only when its window has closed.
4. The baseline is the same organisations on random days. Earlier we compared with all organisations, which is easier to beat.
5. Where the day a trace became public is an estimate, the bench uses the latest day it can have been. That shortens the warning we claim.

Where the bench and an earlier figure differ, this report uses the bench figure, and the card says in one line why. The bench is harder than we were. Before it existed we had called 14 traces proven. Of those 14, three stay proven, one stays proven in part, nine were lowered and one was not judged. The one proven in part is Italy's project code: proven for building works only. The one not judged is row 15 of section 20. It tests whether the requirements in a trace come back in the tender, not when the tender comes. Section 20 shows both verdicts for every row.

### Why the bench can be trusted

- **One definition of a hit.** It is the same for a satellite image and for a grant list.
- **The pass marks are fixed.** They were written before the ideas were scored and are the same for every idea.
- **The rule is never fitted to the result.** Each idea goes to the bench as one file that holds its events, its rule and its knob. The bench reads the rule from that file and changes nothing in it. The random days come from a fixed seed, so the same file always gives the same card.
- **Only complete lists get a hit rate.** A list of examples that somebody picked is marked as such and cannot pass.
- **It says when it cannot judge.** Some rules wait three years for the tender. The bench holds only six years of tenders, January 2021 to November 2026, and that is too short for them. Take an event in March 2022. The bench counts the tenders in the three years after it, to March 2025. The comparison places the same three-year window on a random day of the same buyer. That second window must not overlap the first, or the comparison would count the event's own tenders. The three years after the first window, March 2025 to March 2028, run past the end of the data in November 2026. The three years before the event, March 2019 to March 2022, begin before the data does in January 2021. Neither fits. Almost every event is like this. So almost no event has a baseline, and the rule cannot pass.
- **It kills our own claims.** 269 of the 1,633 variants came out dead. One of them is the cyber attack rule that our film quotes (card S3 in section 7). Nine of our earlier "proven" verdicts were lowered.
- **A second agent re-checks the tenders.** In our proof table it found the tender on the stated date in 2,347 of 2,577 rows. Nine rows failed and stay in the table, marked. 221 could not be reached, 139 of them on Taiwan's portal, which now refuses foreign addresses.
- **A third agent attacked our claims.** It re-opened the trace and the tender of 80 sampled pairs and corrected seven of our statements (section 2).
- **Failures are kept.** Section 17 lists what failed and why. Section 20 shows our first list row by row, dead rows included.
- **Every number has a file.** Each idea has a card in the folder lab/cards, with its events, its checks and five examples with both links. The bench has a page, lab/site/index.html, with a slider for the knob on each card.

One limit is known. The random days for an event mostly come from other years, and the buyer may have tendered less in those years. Then the first baseline is too low. That is why the second baseline, similar organisations on the same days, exists, and why a rule must beat both.

### Open any rule, and its documents

Every rule on the bench has a page in the Explorer, a site you click through: [before-the-tender.fly.dev/explorer](https://before-the-tender.fly.dev/explorer/). A page shows the rule's odds at each setting of its knob. It also shows real cases, with the early document and the tender side by side and the matching passage marked. Each card in this report ends with a link to its page. The Explorer opens on Viran's 8,615 tenders. It also holds [the dead ideas](https://before-the-tender.fly.dev/explorer/?group=graveyard) and [the odds of every rule in one table](https://before-the-tender.fly.dev/explorer/?view=odds). A second team of agents built it on Saturday night from the same bench cards.

### Test your own idea

The bench takes any idea. Write one sentence and a list of dates, organisations and links. The command `python3 lab/test_idea.py "If a university gets a grant, expect a laboratory tender within 12 months" events.csv` returns the card: hit rate, both baselines, warning time, the knob and a verdict. A second tool, `lab/find.py`, proposes ideas by both routes: it finds codes that repeat in tender texts, and it holds a list of 757 bodies in 18 countries that must fund, approve or schedule a purchase.

### How it carries to a new country

The method needs no knowledge of the country. For Route A we run the code-finding script on that country's tender notices and look up who issues each repeating code. For Route B we ask the "who must say yes" question. Then the bench. On Saturday afternoon we pointed Route A at Germany, where we had not yet looked for codes. A few hours later it had found a project number used by the state of Thüringen and measured it (card A12). The bench later called that one dead: the state publishes its list too late to warn anyone. Route A finds a register. Only the bench says whether it is a warning. Viran also said that proof from one country is enough if the method carries. Section 13 goes deep on Finland. Section 14 does the same for the United States and says which steps failed there.

## 2. We audited ourselves

Before submitting, we set a third agent against our own report. Its only task was to break our numbers before a judge does. It recomputed the headline figures from the raw files, and it opened both ends of sampled pairs again on the live web. It finished on 28 November at 16:12 UTC. This report uses the audit's figures, except where the bench has since measured the same thing. There the bench's figure is the one we use, and the table below shows both.

### What it changed

| We used to say | The audit found | The bench then measured (the figure this report uses) |
|---|---|---|
| Italy's project code: "about half lead to a tender" | 53% of the codes get a purchase of some kind (2,019 of 3,804). 33% of the codes (1,251) reach a competitive procedure | These 3,804 are the codes for supplies. 21% of them are followed by a tender that quotes the code (785), a median 58 days after the code is public. The audit's 33% counts a competitive tender at any date, even one published before the code was public. The bench counts only tenders that came after |
| Spain's equipment grants: "68%, eleven months out" | The 68% counted award notices as tenders, and the eleven months came from a different round of grants | 2021 round: 58% reach a tender (125 of 217), a median 340 days after the list. The audit's own figures for this round were 59% and 371 days. They also count prior notices, which the bench does not |
| "12 of 16 attacked bodies went to tender" | 14 of the 16 ran an open IT tender in the 12 months before the attack, and 13 in the 12 months after | Dead. 12 of the 14 bodies the bench could score tendered IT in the year after the attack, and the same bodies do so after 73% of random days |
| "2,577 pairs, nine in ten confirmed" | The second agent checked that the tender exists. It did not open the trace again | Not a bench figure. We say: 2,577 rows. 1,897 have both links and the dates in order. Of 1,526 that went through the document check, 813 passed |
| "Our rules flag 607 more tenders" | 376 of the 607 are flagged only because the buyer's previous tender had no winner, a median 40 days ahead | Not a bench figure. We say: 607 in all. 206 of them are flagged by an outside source, a median 468 days ahead |
| One Spanish example: 151 days | The list we link to is dated 14 July 2026, not 17 April | Not a bench figure. We say: 63 days |
| On the challenge's data, medical tenders that our rules flagged early: Finland 24, Sweden 20 | The wrong column had been copied | Not a bench figure. We say: Finland 18 of 267, Sweden 19 of 166 |

### The random sample

The audit drew 80 rows at random from the proof table, at least one from every kind of trace. For each row it opened the trace and the tender and compared them with what the row says.

- **23** hold exactly as written.
- **31** hold, with one detail wrong, such as a date that is a few days off.
- **25** fail. Either the trace was not public before the tender, or the two documents are not about the same purchase.
- **1** could not be reached.

So 54 of the 80 hold, about two in three. The sample is not a fair picture of the table, though. It took at least one row from every kind of trace, so the small, weak kinds have a bigger share of the sample than of the table. Corrected for that, our estimate is that about three in four rows of the table hold. The pairs matched by an exact code hold. Most failures are pairs that were matched by reading: same buyer, same kind of device.

### The link-and-date test, row by row

This test runs on every row of the first proof table. A row passes when the agent that re-checks tenders (section 1) found the tender, the trace has a link and a full date, and the trace comes strictly before the tender. It says nothing about whether the two documents are about the same purchase. The document check, further down, asks that.

| Filter | Rows left |
|---|---|
| All rows | 2,577 |
| Pass the link-and-date test | 1,897 |
| Of those, rows where the trace is something other than the buyer's own prior notice | 1,497 |
| Of those, rows that also pass two harder checks (explained below) | 1,304 |

The step from 1,897 to 1,497 drops 400 rows. In those 400 the trace is the buyer's own prior notice. A prior notice is a true early warning, so our agents had stored these as pairs. But Viran already has prior notices, so they do not count as something we add.

The last step keeps a row only if it passes two harder checks. The match must be stronger than "same buyer, same kind of device". And the page of the trace must still load when we fetch it again.

Nothing is removed. The file [proof_table.csv](proof_table.csv) keeps all 2,577 rows. One column says whether the row passes the link-and-date test (the column is named strict_pass), and another says why not. The 80 re-opened rows also carry the audit's verdict. The full audit is in the file AUDIT.md.

### The document check on the same table

On Saturday night a second run went through the table with a harder test. A script fetched both documents of a row again and searched each for the line that ties the two together. A row passes when that line stands on both documents today and the trace is dated first.

| Rows | Tried | Passed |
|---|---|---|
| All 2,577 | 1,526 | 813 (53%) |
| Matched by an exact code | 785 | 677 (86%) |
| Matched by reading: the same buyer and the same kind of thing | 741 | 136 (18%) |
| Rows that pass the link-and-date test | 1,139 | 759 (67%) |

1,051 rows were not tried. About half of them are pairs from the United States, Japan and East Asia.

Why did 713 rows fail? The four main reasons, as the script logged them:

- The line we had quoted from the trace was not found on its page: 273 rows.
- The trace's page was found, but the line that ties it to the tender (the code, or the title and the buyer) was not on it: 179.
- The row has no link for the trace: 156.
- The page of the trace no longer answers: 42.

A failed row is not always a wrong pair. Sometimes the page has changed, or our note was a summary and not a quote. The check cannot tell these cases apart, so we count every failure as "not shown". The lesson is the same as the audit's: an exact code holds, and a match by reading mostly does not. Italy's project codes passed 50 of 50. The 156 rows of German research grants for instruments, matched by reading, passed 0.

One failed row had been an example in this report until 00:38 UTC on 29 November: a Polish hospital's tender that ended with no winner, and a later tender with the same title. The later tender has other lots than the ones left without a winner. Card S1 now shows another pair.

The file proof_table.csv has two new columns for this check: document_check (pass, fail or not tried) and document_check_reason.

### What held in the audit, and what the bench then made of it

- The scope held: about sixty kinds of trace, in sixteen countries.
- The Italian example of section 3 held: a project code for the town of Leverano, and the tender that quoted it 239 days after the code was created (card A1).
- Czechia held in the audit: 47% of hospitals tender after the commission approves a device. The audit added a comparison. Did the same hospitals also tender devices that the commission had not approved for them? 26% did. The bench finds about the same hit rate, 50% (226 of 456). Its baseline is harder, the same hospital and device on random days, and that gives 39%. So the bench calls it partial (card B1).
- Japan held in the audit on a small sample. The bench scores 14 of 24 budget lines (58%). Its pass mark asks for 30 events and there are only 24, so partial (card B2).
- A tender with no winner held: 28% of buyers tender again, against 4.7% after a normal award. The bench scored it on two samples, and later on the complete list. The first sample is card C1: 32% (954 of 3,000), with a median warning of 25 days. The second is card S1: 30% (119 of 395) against 8% on random days, with a median warning of 29 days. The complete list is the figure of rule 2: 29% (25,283 of 86,504), again at 25 days. The pass mark asks for 30 days or more, so all three are partial.
- Every count on the challenge's own data set held (section 12).

### After the audit, the bench

The audit showed that our agents had not all counted in the same way. One counted award notices as tenders. Another compared against all buyers. Yet another compared against the same buyer a year earlier. So on Saturday one agent rebuilt the test as a single program with one definition of a hit, two baselines and fixed pass marks. That is the bench of section 1. It scored every list again, and where it differs from the audit this report uses the bench. The table above gives both figures, so a reader can see what moved.

### One more check: a date trap in Finland's tender portal

On Saturday evening one research agent found a fault in data that several agents share. Hilma is Finland's national tender portal. Our shared copy of its index keeps only the latest version of each notice. When a buyer corrects a tender notice, the copy shows the day of the correction, not the day the tender first appeared. A warning counted to that later day looks longer than it was. One Finnish tender in six has such a correction: 16,975 tenders, a median 16 days after the first publication. The agent fetched the first publication of 16,972 of them from the portal.

We then went through every pair in our files whose tender link points to Hilma, 3,026 pairs in all, and counted each warning again from the first publication.

| File | Pairs with a Hilma tender | Tender date moved earlier | By how many days | What it changes |
|---|---|---|---|---|
| The proof table (2,577 rows) | 17 | 0 | | Nothing |
| All of Finland (section 13) | 1,931 | 0 | | Nothing. That agent found the trap and already used first publications |
| The building chain (section 15) | 147 | 40 | Median 19.5, at most 56 | The median warning of all pairs of the chain falls from 520 to 492 days. No tender ends up before its trace |
| Sites seen from orbit (section 6) | 62 | 17 | Median 12. Two large moves: 181 and 646 | The median falls from 608 to 573 days. One pair, counted as 427 days early, is in fact 219 days late and is no longer a hit |
| The final test from orbit (section 6) | 53 | 14 | Median 20, at most 57 | The median stays at 489 days. No tender ends up before its trace |
| Building stages read from air photos (section 15) | 26 | 2 | 29 and 53 | Two warnings shorten: 517 to 488 days, and 93 to 40 |
| The 100 ideas for seeing a building early (section 15) | 327 | 1 | 58 | One warning shortens from 91 to 33 days. That agent had already corrected 27 others itself, by 5 to 81 days |
| Small papers and stacked traces (section 15) | 291 | 51 | Median 19, at most 80 | The median warning of these pairs moves from 226 to 225 days. 1 tender ends up before its trace |
| Approvals outside health (section 4) | 171 | 0 | | Nothing. None of its tenders is a corrected one |
| Meetings (section 5) | 1 | 0 | | Nothing |

The building chain needs a note. Its trace is itself a Hilma notice: the works tender, which is the tender for the building. The tender it predicts is the fit-out tender, for what goes into the building. So both ends of a pair are Hilma notices, and a correction can move either end. Of the 147 pairs, 81 moved at one end or the other. The table above gives 40 for this row, in the column "Tender date moved earlier". That column counts only the pairs whose predicted tender moved:

| The correction moved earlier | Pairs | The warning gets |
|---|---|---|
| Only the fit-out tender, the one predicted | 23 | shorter |
| Only the works tender, the trace | 41 | longer |
| Both | 17 | shorter or longer |

The 40 are the first and the third row (23 + 17). Only those can weaken our claim. The median of 492 days is worked out on all 147 pairs, with every corrected date in place. A median depends only on the pairs in the middle of the list, and those got shorter. So the median fell, although more warnings got longer (41) than shorter (23).

Three links in this report pointed to corrected notices. Two are in the school example of section 15, and both now point to the first publication. Each moved 15 days earlier, so the 456 days between them did not change. The third was found by the hostile review early on Sunday 29 November, in a pair we then showed under rule 4, a hospital ward at Niuvanniemi. Its works tender was first published on 17 August 2023 and not on 10 September, so the warning was 354 days and not 378. We replaced that pair. In the two new design pairs of rule 4, both notices are first publications. The check above covered the pairs of wave 3. It did not cover the pairs that wave 4 added under rule 4, and nobody has re-checked those as a whole.

What we did not redo. The agents worked out their rates on the dates in the shared copy. Section 15 has a clock that says how many months after the works tender each kind of fit-out tender comes. It was built on those dates too. The moves are small, mostly under three weeks, so a clock that counts in months changes by less than a month. A hit rate counts the tenders that fall inside a window of days. A tender whose date moves by a few days can cross the edge of that window, so a count can change by one tender. The check covers tender notices. For other kinds of notice, such as a request for information, we checked the Hilma links in this report by hand, and none is a corrected version. Every row that moved is listed in `hilma_first_publication_check.csv`, next to this report.

## 3. Route A: follow the code

Italy gives every public project a code. It has fifteen characters and is issued when the money is approved. The code sits in an open register that anyone can search. By law, later documents about the project must quote it, and that includes the tender. So a new entry in the register is an early sign of a purchase. When a tender follows, a script can match it to the entry exactly, with no guessing. Not every code leads to a tender. For large building works about one code in five does. That passes the bench: the code for large building works is one of the proven traces (card A1).

Here is a real code and its tender. This one is for furniture, not for building works, and for furniture the bench rates the code partial. We show it because the match works the same way for every kind of purchase. On the left is the register entry. On the right is the tender that came 239 days after the code was created. Counted as rule 1 counts, from the day the register showed the code, it is 231 days. The same code is highlighted in both. (This is the Leverano pair of card A1. That card has a second pair, for another code in the city of Bari, which by coincidence also took 239 days.)

![The same code in Italy's project register and in the tender published 239 days after the code was created.](fig/shot3.png)

Other countries have their own identifiers of this kind: a grant code, a project number, a request number. We call all of them codes. They share two things by design: the identifier is meant to be public before the tender, and the tender must quote it. Whether it really is public first is what the bench checks on each card. Most sit in a register. Some sit in a plan, or in a notice the buyer must publish months ahead (the United Kingdom, card A8). A code in a plan or in such a notice names one planned purchase, not one funded project. Each card says which of the two its code names.

### How we found codes we did not know existed

We did not start by knowing about Italy's code. We wrote a short script and let it look.

1. It reads tender notices and keeps every piece of text that looks like a code: at least seven characters, at least four of them digits.
2. It reduces each one to its shape. Every letter becomes A and every digit becomes 9. So C14D25002890007 becomes A99A99999999999.
3. It counts the shapes for each country. A shape that repeats thousands of times points to a register.
4. We look up who issues that shape, and where the list is published with dates.

The script uses no AI and knows nothing about any country. Its first run sampled up to 500 notices per country in 22 countries. It returned Italy's project code without being told about it, and repeating shapes in 12 more countries. Not every shape led to a usable register. On Saturday it ran again over all 3.3 million notices in our copy of TED.[^threemillion]

![How the script finds codes: read the notice, keep the shape, count the shapes.](fig/code-finder.png)

Chasing those shapes to their issuers gave us registers inside the EU. For countries that do not publish on TED, an agent read the country's own tender portal with one question in mind: is there an identifier that tenders quote, and who issues it? Between them, the script and the agent found nine countries with a public register of codes (Italy, Spain, Czechia, Poland, Slovakia, Greece, the United Kingdom, Taiwan and Colombia) and one international body, the World Bank. The German state of Thüringen was added on Saturday (card A12) and came out dead on the bench. Each one has a card below. Every card has the same lines, so they can be compared.

### A1. Italy: the project code

- **What it is.** Every public investment in Italy gets a 15-character project code on the day its money is approved. Later documents must quote it, the tender included.
- **Where it is public.** Italy's open project register, called OpenCUP (opencup.gov.it). Free, searchable, with the buyer, the purpose and the amount.
- **Real example.**
    - *What we saw:* 12 February 2026: code [C14D25002890007](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/C14D25002890007) is created for the town of Leverano, paid from a national school fund. The register shows it about 8 days later.
    - *What it predicted:* Leverano will buy under this code. Of all codes for supplies (goods, as opposed to building works or services), about one in five is followed by a tender that quotes it.
    - *What happened:* 9 October 2026: a tender for furniture for a new nursery and preschool, [TED 698049-2026](https://ted.europa.eu/en/notice/-/detail/698049-2026), quoting the same code. **239 days.**[^leverano]
- **How early.** On the bench, the tender for supplies comes a median 58 days after the code is public. Half come between 11 and 234 days after it, so the 239 days of the example are at the long end. For building works the warning is longer: a median 202 days for large works and 231 days for mid-sized works.
- **How often right.** On the bench, 21% for supplies. We followed 3,804 codes for supplies, created from January 2024 to April 2025. 785 of them were followed within 540 days by a tender of EUR 40,000 or more that quotes the code.
    - For building works of EUR 5.4 million or more: 19% (562 of 2,901).
    - For building works of EUR 2.2 to 5.4 million: 14% (809 of 5,762).
    - For services: 8% (1,777 of 21,262).
    - Our audit counted 33% for supplies, because it counted a tender at any date. The bench counts only tenders that came after the code was public, and it stops at 540 days.
    - The 21% counts tenders only. Counting every kind of purchase, 53% of the supplies codes got one (2,019 of 3,804). For 768 of those codes every purchase was a direct award, with no tender to bid on.
- **Baseline.** A code is not compared with random days (section 1). The bench asks instead whether the code comes first. For building works the code does come first. Take the codes that appear in a tender. For 92% of them the code was in the register before the tender was published, and the pass mark is 90%. That holds for both sizes: 688 of 751 for large works and 1,084 of 1,175 for mid-sized works. For supplies it often does not. 1,272 supply codes appear in a tender at some time. For 461 of them (36%) the tender was published before the register showed the code. (The 785 hits above are fewer than the 1,272, because a hit must come after the code and within 540 days.) A new code shows up in the public register about 8 days after it is created, and small purchases can be faster than that.
- **Tuning.** There are two knobs. One is the kind of project: building works or supplies (see the verdict below). The other is the size of the tender you count. For supplies, a tender of any size: 808 of 3,804 codes, which is 21%. A tender of EUR 40,000 or more: 785 codes, still 21%, so small tenders add little. EUR 216,000 or more, the EU threshold: 12% (442), with a median warning of 144.5 days. The amount in the register is a poor guide to the size of the tender: the typical tender is worth about a fifth of it.
- **Tomorrow morning.** Search new codes for the words that describe what you sell. Each hit names the buyer and the budget. Call them while the requirements are still open. Many codes for supplies end in a direct award, so there may be no tender to wait for. 333 predictions are open now: the code is public and no tender has come yet.
- **Verdict.** On the bench: **proven** for building works, both sizes. **Partial** for supplies and for services. Supplies miss one pass mark: too many of the codes were already in a tender when the register showed them. Before the bench we called all of it proven.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=it-cup-works-design), with the documents of its real cases.

**Three pairs for medical and laboratory supplies.** For supplies the rule is only partial, so read them as examples of the match. In each, the tender notice in the EU journal prints the code. All three pass our audit's link-and-date test (section 2).

| What we saw | What happened | Days |
|---|---|---|
| 4 February 2026: code [D65H25000680002](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/D65H25000680002) is created for a technical university in Bari | 1 October 2026: its tender for a laboratory prototype quotes the code, [TED 675276-2026](https://ted.europa.eu/en/notice/-/detail/675276-2026) | 239 |
| 7 June 2025: code [G79I25000610006](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/G79I25000610006), a university hospital in Foggia | 18 August 2025: a tender for heart surgery equipment, [TED 537592-2025](https://ted.europa.eu/en/notice/-/detail/537592-2025) | 72 |
| 10 July 2026: code [F14E26000190002](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/F14E26000190002), a hospital trust in Lodi | 20 October 2026: a tender for medical equipment, [TED 725357-2026](https://ted.europa.eu/en/notice/-/detail/725357-2026) | 102 |

### A2. Italy: lines in the purchase programme

- **What it is.** Every Italian public buyer must publish a programme of the purchases it plans. Each line has its own code, and the tender quotes that code.
- **Where it is public.** The transport ministry's open service for public contracts (serviziocontrattipubblici.it). We read 78,674 lines from 240 buyers.
- **Real example.**
    - *What we saw:* 8 August 2025: the national research council adds line [F80054330586202500023](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=117949) to its programme.
    - *What it predicted:* A tender quoting this line code. About one equipment line in seven gets one within a year, a median 152 days later.
    - *What happened:* 2 December 2025: a tender for a 600 MHz magnetic resonance spectrometer, [TED 797961-2025](https://ted.europa.eu/en/notice/-/detail/797961-2025), quoting the same code. **116 days.**
- **How early.** On the bench, a median 152 days for medical and laboratory equipment. Half come between 78 and 225 days. Lines added in a mid-year update come sooner: a median 109 days in our own count, and a quarter of those within 52 days.
- **How often right.** On the bench, 15%: 295 of 1,984 lines for medical and laboratory equipment worth EUR 140,000 or more, first published in 2024, were followed within a year by a tender that quotes the line code. Given two years, it is 20%: 314 of the 1,599 lines that are old enough to have had two years.
- **Baseline.** The code comes first. Of the 472 line codes that appear in a tender, 428 were published in the programme before that tender. That is 91%, and the pass mark is 90%.
- **Tuning.** This is a wide net: about six lines in seven do not turn into a tender we can see within a year. The knob is how long you wait: six months gives 9% (184 of 1,984), a year 15%, two years 20%. For fewer false alarms, keep only lines added mid-year, which are fresher. The planned date in the line slips by a median of two months, so keep the window open for three months after it.
- **Tomorrow morning.** Filter the lines by category and buyer. Treat the result as a long list to sort, not as a calendar of sure dates. 2,110 are open now.
- **Verdict.** **Proven** on the bench. The hit rate is low, and it held on later data: 14% for the earlier lines and 17% for the later ones.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=it-cui-programme-lines), with the documents of its real cases.

### A3. Spain: research equipment grants

- **What it is.** Spain's state research agency pays for scientific equipment. Each grant has a code, and the tender that spends the grant quotes it.
- **Where it is public.** The agency's grant lists, published as PDF, first as a provisional list and then as a final one.
- **Real example.**
    - *What we saw:* 7 November 2024: grant EQC2024-008613-P for the Centre for Genomic Regulation appears on the [provisional list](https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf).
    - *What it predicted:* A tender from that centre quoting the grant code, in about a year. Its value will be close to the grant with the 21% value added tax (VAT) taken out.
    - *What happened:* 18 September 2025: a tender for a gene sequencer, [TED 608954-2025](https://ted.europa.eu/en/notice/-/detail/608954-2025), quoting the same code. **315 days.**
- **How early.** On the bench, a median 340 days for the 2021 round of grants. Half come between 249 and 466 days after the list.
- **How often right.** On the bench, 58% for the 2021 round, the latest one old enough to have run its course: 125 of 217 grants were followed within two years by a tender that quotes the grant code. The 2024 round stands at 19% so far (60 of 315), with a median of 329 days. The audit's figures for 2021 were 59% and 371 days, because it also counted prior notices.
- **Baseline.** The bench checks that the code comes first, and it does: of the 131 grant codes that appear in a tender, 130 were on the list before that tender. Our own earlier check found the same on a wider set: 205 tenders quote a grant code, and all 205 came after the list.
- **Tuning.** The first knob is how long you wait: 48% of the 2021 grants had a tender within 18 months (104 of 217), 58% within two years and 60% within five (131). The second is size: keep grants of EUR 221,000 or more, because smaller ones are bought without an EU-wide tender. The grant also tells you the budget. On 121 pairs the tender value was the grant with the VAT taken out, that is the grant divided by 1.21.
- **Tomorrow morning.** Take the newest list. Each line is a named laboratory, a named instrument and a budget, about a year before the tender. 258 are open now.
- **Verdict.** The card for the 2021 list alone is **partial** on the bench, for one reason. Each round is one list with one date, and only the 2021 round was old enough to score. So the bench could not split the events into earlier and later ones, and the sixth pass mark could not be tested. An untested mark counts as missed. It passes the other five. Wave 4 then settled it with two more cards for the same register, and both are **proven**. One takes the lists of 2021, 2024 and 2025 together and also counts tenders on Spain's own portal: 52% of the 532 grants old enough to score (279), a median 310 days. The other takes the lists of 2018 and 2019 on TED alone: 14% (148 of 1,070) within a year, a median 243.5 days.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=w4f-es-eqc-grants-all), with the documents of its real cases.

### A4. Czechia: the monthly list of EU-funded projects

- **What it is.** Every project in Czechia that receives EU money gets a registration number. Tenders paid from that money quote the number.
- **Where it is public.** A spreadsheet published every month by the Czech authority for EU funds (dotaceeu.cz).
- **Real example.**
    - *What we saw:* 4 June 2025: project CZ.02.01.01/00/23_021/0010411 of Tomas Bata University appears in the [June list](https://dotaceeu.cz/getmedia/f25b531a-460e-48ea-b467-2f8dbfe92f0c/2025_06_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx).
    - *What it predicted:* A tender from the university quoting that number. About one project in six at a hospital or university gets one.
    - *What happened:* 19 May 2026: a tender for a high-speed X-ray scanner, [TED 341411-2026](https://ted.europa.eu/en/notice/-/detail/341411-2026), quoting the same number. **349 days.**
- **How early.** On the bench, a median 93 days. Half come between 41 and 250 days.
- **How often right.** On the bench, 17% for hospitals and universities: 153 of 877 projects were followed within 540 days by a tender on TED that quotes the number. For all 24,133 projects on the list it is 2% (491).
- **Baseline.** The bench asks whether the number comes first. Of the 225 numbers that appear in a tender, 175 were on the list before that tender (78%). The pass mark is 90%. The list comes out once a month, so some tenders are out before the list is.
- **Tuning.** The knob is the kind of body that receives the money. Hospitals and universities: 877 traces at 17%. Everyone: 24,133 traces at 2%. A second knob is how long you wait: 14% within a year, 17% within 540 days, 21% within two years (120 of 585).
- **Tomorrow morning.** Each month, read only the new lines for hospitals and universities. 39 are open now.
- **Verdict.** **Partial** on the bench: too many numbers are already in a tender when the monthly list shows them. Before the bench we called it proven.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=cz-eu-fund-operations-all), with the documents of its real cases.

### A5. Poland: EU-fund project numbers

- **What it is.** Polish funding bodies publish a dated list of projects for each funding round. Each project has a number, and tenders quote it. Some projects on a list are marked as selected for funding.
- **Where it is public.** Selection lists on the government site (gov.pl), one per funding round.
- **Real example.**
    - *What we saw:* 25 November 2025: a military hospital's project, number FENX.06.01-IP.03-0019/25, is on the [ranking list](https://www.gov.pl/attachment/abb9c008-db5d-4acc-bac4-c644547cf779).
    - *What it predicted:* A tender from that hospital quoting the number, about six months later.
    - *What happened:* 20 January 2026: the hospital tenders a gamma camera, [TED 39620-2026](https://ted.europa.eu/en/notice/-/detail/39620-2026), quoting the same number. **56 days.**
- **How early.** On the bench, a median 186.5 days. Half come between 134 and 296 days.
- **How often right.** On the bench, 5%: 48 of 931 projects on the lists were followed within 540 days by a tender that quotes the number. For projects marked as selected it is 9% (24 of 264). Our earlier figures for single lists were higher, 24 to 50%. The bench counts every project on every list, and only tenders inside 540 days.
- **Baseline.** The bench asks whether the number comes first. Of the 85 numbers that appear in a tender, 82 were on a list before that tender (96%). The pass mark is 90%.
- **Tuning.** The knob is the status of the project on the list. Selected projects only: 9%. Every listed project: 5%.
- **Tomorrow morning.** Read each new selection list on the day it is published. 283 are open now.
- **Verdict.** **Partial** on the bench: the hit rate is under the pass mark of 10%. New lists also appear at irregular times.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=pl-eu-fund-selection-lists), with the documents of its real cases.

### A6. Slovakia: the project register

- **What it is.** Slovakia keeps one register of all EU-funded projects, with a number for each. Tenders quote the number.
- **Where it is public.** An open data service (itms21.sk) that anyone can query.
- **Real example.**
    - *What we saw:* 20 August 2025: project [NFP401101C030](https://api.itms21.sk/public/v1/zonfp/NFP401101C030) of a university in Košice is approved.
    - *What it predicted:* A tender from that university quoting the number. For grants of EUR 1 million or more, one in ten gets one.
    - *What happened:* 11 May 2026: a tender for laboratory equipment for gut research, [TED 321689-2026](https://ted.europa.eu/en/notice/-/detail/321689-2026), quoting the same number. **264 days.**
- **How early.** On the bench, a median 199 days. Half come between 139 and 328 days.
- **How often right.** On the bench, 7.5%: 125 of 1,666 grants of EUR 200,000 or more were followed within 540 days by a tender that quotes the project number. For grants of EUR 1 million or more it is 10% (50 of 477).
- **Baseline.** The bench asks whether the number comes first. Of the 255 numbers that appear in a tender, 243 were approved before that tender (95%). The pass mark is 90%.
- **Tuning.** Size is the knob. All grants: 6% (126 of 2,232). EUR 200,000 or more: 7.5%. EUR 1 million or more: 10%. In our own earlier count, health and research grants over EUR 1 million did best: 17 of 57.
- **Tomorrow morning.** Query the register once a week for new approvals over EUR 1 million in your sector. 19 are open now.
- **Verdict.** **Partial** on the bench: the hit rate is under the pass mark of 10%.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=sk-eu-fund-grant-approvals), with the documents of its real cases.

### A7. Greece: purchase requests and funding decisions

- **What it is.** This card has two traces. Before a Greek public body may tender, it must enter a purchase request in a central register, and the tender quotes the request number. Earlier still, the decision to fund a project is published with a project number that the tender also quotes. The project number is older than the decision: a Greek project gets its number first, and the decision that funds it comes some months later. The example below is a funding decision.
- **Where it is public.** The central register of public contracts (open data) and the government transparency portal (diavgeia.gov.gr).
- **Real example.**
    - *What we saw:* 22 June 2026: the [funding decision](https://diavgeia.gov.gr/doc/Ψ6ΓΨ7ΛΗ-4Ψ2) for project 6049938 at Lamia hospital is published.
    - *What it predicted:* A tender from Lamia hospital quoting project 6049938.
    - *What happened:* 29 September 2026: a tender for a CT scanner, [TED 668779-2026](https://ted.europa.eu/en/notice/-/detail/668779-2026), quoting the same number. **99 days.**
- **How early.** The purchase request gives no warning. 1,642 request numbers appear in a tender. For 890 of them (54%), the tender was published on or before the day of the request. The funding decision comes months before the tender: 99 days in the example, and a median 195 days in the wave 3 count.
- **How often right.** For the purchase request, the bench counts 40%: 156 of 390 approved equipment requests of EUR 30,000 or more were followed by a tender within 60 days. For the funding decision, wave 3 measured it against the national tender register: 31% (833 of 2,663 decisions of 2025) were followed within a year by a notice that quotes the project number. That count has not been on the bench.
- **Baseline.** For the purchase request the bench asks whether the request comes first. It often does not. As said above, 890 of the 1,642 request numbers were in a tender first. Only 752 (46%) were public before their tender. The pass mark is 90%.
- **Tuning.** Nothing to tune on the request. Use the funding decision for the early warning.
- **Tomorrow morning.** Watch the funding decisions for your sector. Do not wait for the purchase request: the tender is often out first. Tender Watch holds 81 open predictions for Greece. They come from purchase requests, the trace that is dead.
- **Verdict.** The purchase request is **dead** on the bench: it does not come before the tender. Before the bench we called it proven, with 63% and a warning of 7 days. The funding decision is the trace to use. Wave 3 measured it outside the bench (the 31% above). Wave 4 put it on the bench with more years, and there it is **proven**: 23% (1,437 of 6,218) were followed by a tender that quotes the code, a median 160 days later (section 21). Its pairs have not been through the audit.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=gr-kimdis-approved-requests-equipment), with the documents of its real cases.

### A8. United Kingdom: pipeline notices

- **What it is.** Large UK public bodies must announce the big purchases they plan in a "pipeline notice". The later tender notice carries the same identifier.
- **Where it is public.** The UK government's Find a Tender service.
- **Real example.**
    - *What we saw:* 29 January 2026: the purchasing body of the National Health Service publishes a [pipeline notice](https://www.find-tender.service.gov.uk/Notice/008201-2026) for dental equipment, worth GBP 338 million.
    - *What it predicted:* A tender notice with the same identifier. For this buyer 61% get one. The tender comes a median 40 days later than the date the notice gives.
    - *What happened:* 17 September 2026: the [tender notice](https://www.find-tender.service.gov.uk/Notice/088191-2026) with the same identifier. **231 days.**
- **How early.** On the bench, a median 181 days for medical and laboratory lines and 142 days for all sectors.
- **How often right.** On the bench, 18% of medical and laboratory lines (57 of 324) and 14% of all lines (739 of 5,210) were followed within a year by a tender with the same identifier. By buyer, in our own count: the health service's central purchasing body 61%, single hospital trusts 15%.
- **Baseline.** The identifier comes first. 108 medical and laboratory identifiers appear in a tender, and for all 108 the pipeline notice was published before that tender. For all sectors it is 1,314 of 1,341 (98%).
- **Tuning.** The knob is the buyer. Central purchasing bodies stick to their plans. Single hospitals mostly do not. A second knob is how long you wait: 11% within six months, 18% within a year, 20% within 18 months. Tenders slip a median 40 days past the stated date, so do not drop a line because its date has passed.
- **Tomorrow morning.** Follow the pipeline notices of the few buyers that stick to their plans. 14 are open now.
- **Verdict.** **Proven** on the bench, for all sectors and for medical and laboratory lines. It held on later data.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=uk-pipeline-notices-medlab), with the documents of its real cases.

### A9. Colombia: lines in the annual purchase plan

- **What it is.** Each Colombian public body publishes an annual purchase plan. A plan line links to its tender by a shared identifier.
- **Where it is public.** The national open data portal (datos.gov.co).
- **Real example.**
    - *What we saw:* 31 January 2026: a public university lists [veterinary equipment](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1668207994) in its plan, to be bought in March.
    - *What it predicted:* A tender linked to this plan line during 2026.
    - *What happened:* 16 July 2026: the [tender](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10521163) linked to the same line. **166 days.**
- **How early.** On the bench, no warning that we can show. We do not know the day a plan line first became public. We only know the day of our oldest copy of the plan, 31 January 2026, and the bench counts from that day. In the example the tender came 166 days after it. The example is one of the few of its kind. Take all the plan lines that are linked to a tender: for 89% of them the tender is dated before the day of our oldest copy. We do not know whether those lines were in the plan before our oldest copy or were added after the tender. So the 89% does not show that Colombian tenders come before their plan lines. It only shows that our oldest copy is too young. Our earlier figure, a median of at least 104 days, assumed the line was in the plan from January.
- **How often right.** On the bench, 30%: 20 of 66 large equipment lines were followed by a tender within 300 days, counted from the day of our oldest copy. Our earlier figure was 63%.
- **Baseline.** Take every line of the plan that has a tender. For 89% of them (1,008 of 1,128) the tender was already out on the day of our oldest copy of the plan. So at most 11% can be shown to have been in the plan first, and the pass mark is 90%. Among the large equipment lines alone, 84% of the tenders were already out on that day.
- **Tuning.** Nothing to tune until there are dated copies of the plan.
- **Tomorrow morning.** Download the plan in January and save a dated copy each month. With dated copies the test can be run again. 16 are open now.
- **Verdict.** **Dead** on the bench: we cannot show that the plan line was public before the tender. Before the bench we called it proven for Colombia. The trace may still be real. A copy of the plan with a January date on it would settle it.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=co-annual-purchase-plan-equipment-2026), with the documents of its real cases.

### A10. Taiwan: public review of tender documents

- **What it is.** Before a large tender, a Taiwanese buyer puts the draft documents on display for public reading. The tender that follows has the same case number.
- **Where it is public.** Taiwan's government procurement portal.
- **Real example.**
    - *What we saw:* 6 November 2026: a university hospital puts [case 115M003](https://web.pcc.gov.tw/prkms/urlSelector/common/tpRead?pk=NzAwMTY4Njc=), maintenance of ultrasound equipment, on display.
    - *What it predicted:* The tender with the same case number within two to five weeks.
    - *What happened:* 24 November 2026: the [tender](https://web.pcc.gov.tw/prkms/urlSelector/common/tpam?pk=NzEzNzQxMTI=) with the same case number. **18 days.** The second agent could not re-open this page, because the portal now refuses foreign addresses.
- **How early.** On the bench, a median 17.5 days. Half come between 12 and 35 days.
- **How often right.** On the bench, 82% within 90 days: 102 of the 125 notices that are old enough for that window. Within 180 days it is 94%: 90 of the 96 that are old enough for the longer one.
- **Baseline.** The case number comes first. Of the 140 case numbers that appear in a tender, 128 were under review before that tender (91%). The pass mark is 90%.
- **Tuning.** Nearly sure but late. It confirms. It does not warn.
- **Tomorrow morning.** Use it to read the draft documents two to five weeks early. 9 are open now.
- **Verdict.** **Partial** on the bench: the median warning is 17.5 days, under the pass mark of 30. Before the bench we called it proven as a confirmation, and that is still its use.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=tw-public-review-of-tender-documents), with the documents of its real cases.

### A11. World Bank borrowers: lines in the procurement plan

- **What it is.** A government that borrows from the World Bank must publish a procurement plan for the project. Each line has a reference, and the later tender notice carries the same reference.
- **Where it is public.** The World Bank's public document and project sites.
- **Real example.**
    - *What we saw:* 22 December 2023: Indonesia's plan contains [line ID-PMU SIHREN-395566-GO-RFB](https://documents.worldbank.org/curated/en/099122223121553104) for ten MRI scanners.
    - *What it predicted:* A request for bids with the same reference, around the date the plan states.
    - *What happened:* 13 May 2024: the [notice](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00289483) with the same reference. **143 days.**
- **How early.** On the bench, a median 70 days. Half come between 38 and 161 days. Tenders slip a median 24.5 days past the planned date.
- **How often right.** On the bench, 6%: 21 of 360 plan lines for medical equipment were followed within 540 days by a tender with the same reference. The true rate can only be higher, because we only count notices we could find. Counted backwards, 722 of 1,092 medical and laboratory goods tenders (66%) quote a plan reference.
- **Baseline.** The bench asks whether the reference comes first. Of the 48 references that appear in a tender, 30 were in a public plan line before that tender (63%). The pass mark is 90%.
- **Tuning.** Keep lines whose status is "pending implementation" and whose text names a device.
- **Tomorrow morning.** One source covers Indonesia, Pakistan, Ethiopia, Rwanda and dozens more. 27 are open now.
- **Verdict.** **Partial** on the bench: the hit rate is under 10%, and too many tenders are out before the plan line. Before the bench we called it proven, counted backwards.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=wb-procurement-plan-lines-medical), with the documents of its real cases.

### A12. Germany, state of Thüringen: EU-fund project numbers (added Saturday afternoon)

- **What it is.** Each project that the state of Thüringen pays from EU regional funds gets a project number, for example 2024 FGI 0019. Tenders quote it.
- **Where it is public.** The state's public list of funded projects (efre-thueringen.de), 2,713 rows, republished every four months.
- **Real example.**
    - *What we saw:* 10 January 2025: project 2024 FGI 0019 of the University of Jena, a laser laboratory, is in the [list](https://web.archive.org/web/20260404064825/https://www.efre-thueringen.de/fileadmin/user_upload/Liste_der_Vorhaben_2025-01-10T03-00-04.900.xlsx).
    - *What it predicted:* A tender from the university quoting that number.
    - *What happened:* 18 March 2026: a tender for a laser system, [TED 186804-2026](https://ted.europa.eu/en/notice/-/detail/186804-2026), quoting the same number. **432 days.**
- **How early.** Often not early at all. The list is only republished every four months. Of the 55 tenders that quote a project number, 34 were published before their project was on the list. The other 21 came a median 88 days after it. The example above is one of the 21, and its warning is unusually long: 432 days against a median of 88.
- **How often right.** For research equipment projects: 42 of 77 (55%) have a notice quoting the number. For 32 of the 77 (42%) that notice is a tender anyone can bid on. Both counts include tenders that came before the list.
- **Baseline.** Not built.
- **Tuning.** Little to tune. The four months between two copies of the list are the limit.
- **Tomorrow morning.** 19 research projects that started since June 2025 have no tender yet, for example an X-ray instrument for the University of Jena worth EUR 680,000.
- **Verdict.** **Dead** on the bench since wave 4. The bench counts only tenders that came after the project's number was on the list: 10 of the 70 projects it could score. Our 42 of 77 above includes tenders that came before the list. The bench also checked which came first. It could link some of the list entries to a tender. For 64% of those entries, the tender was out on or before the day the entry appeared (our own count above is 34 of 55 tenders, 62%). The list is republished too rarely to warn anyone. Before the bench we called it partial. Our own counts above are as of 28 November, 16:00 UTC.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=codes-de-thueringen-efre), with the documents of its real cases.

### Route A beyond the first nine countries (wave 3, final)

On Saturday evening agents ran the same search on more countries and looked up each new shape. The run ended at 22:20 UTC on 28 November. It measured 38 registers and wrote 48,124 pairs of a register entry and a later tender that quotes its code, for buyers in 37 countries. 21 countries have 20 pairs or more. The median warning is 209 days. 5,919 of the pairs are for medical, laboratory or instrument purchases.

**How far to trust it.** These are the counts of the research run itself. They are not in the proof table. The document check (section 2) later tried 40,186 of these pairs, and 37,226 passed (93%). A random check took 44 pairs and opened both links of each with a plain web client. For only 18 pairs did both links answer. The rest were blocked or slowed by the sites (TED limits how fast a client may ask, some portals block robots), and 4 Bulgarian links gave "not found". Since we could not open most links by hand, we do not rest this section on its pairs. Its proof is the comparison groups below.

**The proof: projects that got no money get no tender.** Several registers also list the projects that applied and were turned down. A turned-down project never got money, so no tender should quote its number. Greece gives a second kind of comparison. A Greek project gets its code first, before its money. The decision that funds it comes later and prints the same code (card A7). So for some months a Greek project has a code and no money. In those months no tender should quote the code yet. We counted how many did. Those months are the second comparison group: the same projects, before they had money. If the match were a coincidence of similar strings, the turned-down projects and the codes with no money yet would match tenders too. They do not.

| Register | Funded or approved: followed by a tender that quotes the code | The comparison group |
|---|---|---|
| Cross-border EU programmes (Interreg), 13 programmes | 177 of 540 selected projects (33%) | 0 of 436 applications that were not selected |
| Colombia, projects paid from mining and oil royalties | 208 of 523 approved (40%) | 1 of 830 entered and not approved |
| Greece, funding decisions with a project code | 833 of 2,663 decisions of 2025 within a year (31%) | 0 of 1,255 codes in the months before their decision |
| Bulgaria, ranking lists of EU-funded projects | 161 of 503 approved (32%) | 0 of 37 rejected |
| Bulgaria, housing renovation list | 235 of 756 approved (31%) | 10 of 2,178 on the reserve list |
| Poland, projects on dated funding lists | 137 of 383 selected (36%) | 8 of 235 that appear only on lists of refused projects |
| Guatemala, public investment codes | 4,412 of 5,613 approved for one budget year (79%) | 0 of 14 rejected, 45 of 470 still waiting for an opinion |
| Hungary, register of supported projects | 770 tenders in the year after the decision | 58 in the year before it (5,872 projects) |

**The national portal beats TED.** TED holds only tenders above the EU threshold, and most funded purchases are smaller. The same projects, counted on TED alone and then with the country's own portal:

| Country | Projects | Tender on TED | Tender on TED or the national portal |
|---|---|---|---|
| Greece, decisions of 2025 | 2,663 | 167 | 1,040 |
| Hungary, regional programmes | 11,185 | 182 | 2,139 |
| Bulgaria, public bodies | 6,240 | 639 | 1,154 |
| Czechia | 24,133 | 528 | 1,120 |
| Latvia | 1,977 | 64 | 263 |
| Lithuania | 1,144 | 61 | 135 |
| Poland, selected projects | 383 | 100 | 137 |

**For medical equipment in Greece it is close to a schedule.** 35 of the 46 funding decisions of 2025 for medical supplies were followed by a tender in the national register within 365 days. The first open tender came a median 124 days after the decision.

**The other registers measured.** Where only TED was searched, the hit rate is a lower limit.

| Register that issues the code | Where | How early (median) | How often right |
|---|---|---|---|
| Road project numbers in the state transport plan | United States, Indiana | 553 days | 85% (493 of 583 projects funded for 2022) |
| Road project numbers in the state repair programme | United States, California | 862 days | 84% (175 of 209) |
| Federal grant agreements | Brazil | 343 days | 70% (9,837 of 14,055 agreements signed in 2021) |
| Project bank codes, one department | Colombia | 121 days | 55% (149 of 273) |
| Lines in the annual purchase plan, seen on archived copies only | Rwanda | 33 days | 55% (138 of 251 lines) |
| Road project numbers in the state transport plan | United States, North Carolina | 991 days | 55% (56 of 102) |
| Road project numbers in the state transport plan | United States, Texas | about 365 days (395.5 to the day the bids are opened) | 48% (117 of 246) |
| Road project numbers in the state transport plan | United States, Florida | about 455 days (487 to the day the bids are opened) | 47% (215 of 458) |
| Project codes of the public investment programme | Greece | 50 days | 35% (487 of 1,385 new codes of 2025) |
| Public investment codes | Peru | 260 days | 35% (3,533 of 10,166) |
| Health programme project list | Romania | 77 days | 33% (74 of 227) |
| Project numbers of one cross-border EU programme | Lithuania, Poland | 233 days | 23% (24 of 104) |
| List of EU-funded projects, public bodies only | Bulgaria | 169 days | 18% (1,154 of 6,240). Companies: 10 of 10,318 |
| Lines in the annual purchase plan | Zambia | 61 days | 16% (3,035 of 18,826 lines). Lines planned for later in the year: 8% |
| Military construction project numbers in the budget books | United States | about 350 days | Navy 13 of 34, Army 6 of 39 |
| Project lists | Latvia | 208 days | 13% (263 of 1,977) |
| Project register | Lithuania | 199.5 days | 12% (135 of 1,144). Public bodies: 118 of 351 |
| Recovery-plan funding decisions | Croatia | 179 days | 9% (194 of 2,099). Primary schools: 72 of 207 |
| EU grant numbers, nine programmes | EU-wide | 272.5 days | 6% (276 of 4,774). Customs equipment: 28 of 85 |
| Recovery-plan project codes | Slovakia | 363 days | 6% (49 of 876) |
| Monthly list of EU-funded projects, followed on the national portals | Czechia | 139 days | 5% (1,120 of 24,133). Hospitals: 124 of 415 |

A note on the Texas and Florida rows. The agent had measured the warning to the day the bids are opened. The tender is advertised 25 to 33 days before that day, so the table now shows the shorter figure first. The document check also rejected 47 Texas records in which the work was given out with no competitive bidding. We do not know how many of the 117 hits these touch, so read the 48% as an upper limit.

New York City's capital plan is in section 14.

**Three pairs, both ends linked.** They come from this run and are not audited.

| What we saw | What happened | Days |
|---|---|---|
| 22 June 2026: a funding decision in Greece's register of public decisions includes a 128-slice CT scanner for the general hospital of Lamia, project code 6049938. [The decision](https://diavgeia.gov.gr/doc/Ψ6ΓΨ7ΛΗ-4Ψ2) | 29 September 2026: the hospital's open tender for the scanner quotes the code. [National notice](https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/26PROC019878763), [TED 668779-2026](https://ted.europa.eu/en/notice/-/detail/668779-2026) | 99 |
| 27 July 2022: Hungary's register of supported projects shows a funding decision for a university in Pécs. [The register entry](https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/3606100201) | 17 February 2023: a tender for a linear accelerator, a machine for radiotherapy. [TED 103246-2023](https://ted.europa.eu/en/notice/-/detail/103246-2023) | 205 |
| 20 April 2024: the list of health projects selected by the Poland-Ukraine cross-border programme. [Archived copy of the list](https://web.archive.org/web/20240420080959/https://pl-ua.eu/files/uploads/pages_en/pbu2021-2027/I%20nab%C3%B3r/PL_UA%20I%20nab%C3%B3r%20ZDROWIE%20-%20PL%20zestawienie.pdf) | 17 August 2026: a regional hospital in Białystok tenders a CT scanner. [TED 567077-2026](https://ted.europa.eu/en/notice/-/detail/567077-2026) | 849 |

What this adds:

- The code is not only a European habit. Indiana, California, Brazil and Guatemala score as high as the best registers in Europe.
- A list that holds only public buyers works best. A list full of private companies is weak, because private companies do not have to tender. In Bulgaria 10 of 10,318 company projects got a tender.
- One caution, which the tables above do not show: Guatemala's warning is short, a median 33 days. Wave 4 put it on the bench and lowered it to partial, for that reason and one more (section 21).

**Where the search found nothing to follow.** We keep the list, because it saves the next team the work.

- **No code that a funder issues and a tender repeats:** France, Sweden (the numbers in Swedish notices are the buyer's own case numbers), the Netherlands, Belgium, Denmark, Slovenia (5 of 43,831 notices), Ecuador, Paraguay, the Dominican Republic, Panama, Uruguay, Uganda, Kenya, South Africa, Australia, Kosovo and Albania.
- **The plan appears together with the tender:** Ukraine (minutes before) and Moldova.
- **A code, and no public date for it:** Estonia (74 projects have a tender, but the list shows no decision date and no older copy exists) and Nigeria.
- **A code that tenders do not quote:** federal grant numbers in the United States (none of 1.2 million notices on the federal portal, and 1 of 80,522 tenders on the portals of states, cities and universities, section 14), Quebec, Costa Rica, Honduras, Argentina, Tanzania.
- **Too thin to count:** two German states, Austria, Finland (about 15 projects quote an EU-fund code), the grants of Norway and its partner countries.
- **Could not be reached or joined in time:** Mexico, India's rural roads, Indonesia, South Korea, Kazakhstan, Ghana, the Philippines, and one Romanian recovery-plan fund.

## 4. Route B: who must say yes

Most countries have no code. So for each country we ask one question. Who has to say yes before this purchase can happen? And what do they publish?

The answer is different in each country. In Poland it is the health ministry, which ranks the hospitals' projects on a public list. In Czechia it is a ministry commission. In Japan it is the city council. In Finland it is a research funder or a county council. Each of them publishes its decision with a date, and each decision names the buyer and the thing to be bought. In Sweden and the Netherlands we could not read the yes itself. We read what comes right after it: the plan or calendar that the buyer publishes once the purchase is approved.

There is no code to follow in any of these. We match the document to the tender by reading both: same buyer, same thing.

Two cards in this section, B3 and B9, are a different thing. They are early documents that buyers in Japan and China must publish themselves, and nobody approves anything in them. We put them here because they have no code either and are matched by reading, like the rest of this section.

Three results show what a yes is worth:

- **Poland.** After the health ministry marks a hospital's project as supported, 37% of the hospitals (185 of 494) publish a tender for medical supplies under that fund within a year. At similar hospitals that are not on a list it is 12%. This is rule 3 at the top of this report. It came in wave 4, so it has no card in this section (section 21).
- **Czechia.** After the commission says yes, 50% of hospitals tender the device within a year. For the same hospitals on random days it is 39%, and for similar hospitals with no yes it is 5%. Card B1 says how it was counted.
- **Japan.** A device named in the city budget is tendered in 58% of cases (14 of 24). At similar hospital operators with no such line it is 11%.

On the bench, one card in this section is proven: Japan's draft specifications (B3), in the stricter form that wave 4 scored. B3 is one of the two cards filed here that are not an approval. The others are partial or dead. The match is by reading, the lists are short, and a big hospital tenders devices often even with no yes behind them. Each card says which pass mark it misses.

### B1. Czechia: the ministry's device commission

- **What it is.** A Czech hospital that wants an expensive device, such as a CT scanner, an MRI scanner or a radiotherapy machine, must first get an opinion from a commission at the Ministry of Health. The ministry publishes every opinion.
- **Where it is public.** The ministry's website. We read 546 opinions, and 456 of them are old enough to score.
- **Real example.**
    - *What we saw:* 5 April 2024: the commission publishes a positive [opinion](https://web.archive.org/web/20250804/https://ppo.mzcr.cz/upload/files/jednani-6-brezna-2024-obnovy-4-stanovisko-pk-fakultni-nemocnice-plzen-multidetektorove-ct-660fd6b007bde.pdf) for a CT scanner at the university hospital in Plzeň.
    - *What it predicted:* That hospital will tender a CT scanner. 50% do so within 12 months.
    - *What happened:* 1 July 2024: the hospital's tender for the CT scanner, [TED 390237-2024](https://ted.europa.eu/en/notice/-/detail/390237-2024). **87 days.**
- **How early.** On the bench, a median 132.5 days. Half come between 53 and 237 days after the opinion.
- **How often right.** On the bench, 50% within 12 months (226 of 456 opinions) and 68% within 24 months. The 68% is 218 of 319, because only 319 opinions are old enough to have had 24 months.
- **Baseline.** 39% for the same hospital and the same kind of device on random days. So an opinion raises the chance from 39% to 50%. That is 1.27 times, and the pass mark is 1.5 times. Against similar hospitals with no opinion the gap is wide: 5% of them tender such a device in the same 12 months. Our audit had used a softer comparison, the same hospital and a different device, and got 47% against 26%. The matching script is not perfect: a hand check of 35 of its matches found 29 right.
- **Tuning.** The knob is how long you keep a prediction open. Nine months gives 41%. Twelve months gives 50%. Twenty-four months gives 68%. A longer wait means fewer false alarms, and the price is a vaguer date. An opinion is valid for 36 months. Drop it after that.
- **Tomorrow morning.** Read each new opinion. It names the hospital, the clinic and the device, a median of four months before the tender. 57 are open now.
- **Verdict.** **Partial** on the bench. The hit rate holds, and it is the same on later data: 50% before the cut date and 50% after. It misses one pass mark. The same hospitals tender such a device within a year of a random day 39% of the time. So the opinion lifts the rate 1.27 times, and the pass mark is 1.5. Before the bench we called it proven.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=cz-device-commission), with the documents of its real cases.

**Three pairs.** All three pass the audit's link-and-date test. They sit at the long end of the range. The ministry has since moved its portal, and the old addresses now lead to its front page. So the three links go to copies kept by the Internet Archive, each saved before its tender was published.

| What we saw | What happened | Days |
|---|---|---|
| 31 December 2025: [the opinion](https://web.archive.org/web/20260214204737/https://ppo.mzcr.cz/upload/files/jednani-12-prosince-2025-obnovy-22-stanovisko-pk-fakultni-nemocnice-olomouc-kapalinovy-chromatograf-s-hmotnostni-spektrometrii-6954e0da3007e.pdf) on a liquid chromatograph with a mass spectrometer for the university hospital in Olomouc | 20 October 2026: the tender for that instrument, [TED 726006-2026](https://ted.europa.eu/en/notice/-/detail/726006-2026) | 293 |
| 28 April 2025: [the opinion](https://web.archive.org/web/20260217061930/https://ppo.mzcr.cz/upload/files/jednani-2-dubna-2025-obnovy-25-stanovisko-pk-fakultni-nemocnice-kralovske-vinohrady-angiograficky-pristroj-680f16475f054.pdf) on an angiography device for a university hospital in Prague | 27 February 2026: the tender, [TED 141046-2026](https://ted.europa.eu/en/notice/-/detail/141046-2026) | 305 |
| 2 July 2025: [the opinion](https://web.archive.org/web/20260208205821/https://ppo.mzcr.cz/upload/files/jednani-11-cervna-2025-obnovy-24-stanovisko-pk-nemocnice-pelhrimov-p-o-multidetektorove-ct-6864e9282c039.pdf) on a CT scanner for the hospital in Pelhřimov | 22 June 2026: the tender, [TED 425776-2026](https://ted.europa.eu/en/notice/-/detail/425776-2026) | 355 |

### B2. Japan: city hospital budgets

- **What it is.** A hospital run by a Japanese city cannot buy a major device until the city council passes a budget. The budget lists each such device by name in a clause on major assets.
- **Where it is public.** The budget bill on the city's website, as a PDF. We read 50 such clauses.
- **Real example.**
    - *What we saw:* 5 February 2025: the [budget bill](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/03_r7yosansho_byoin.pdf) for the city hospital of Chiba lists a radiotherapy machine.
    - *What it predicted:* The hospital will tender that machine in the budget year that starts in April.
    - *What happened:* 11 April 2025: the [tender](https://www.city.chiba.jp/byoin/kikaku/sinnbyouinnhoushasennchiryousouchi.html) for the radiotherapy machine. **65 days.**
- **How early.** On the bench, a median 118 days. Half come between 38 and 198 days.
- **How often right.** On the bench, 58%: 14 of 24 budget lines at 7 hospital operators were followed by a tender for that device in the budget year. An operator is the city or public body that runs the hospital. Reading six budgets by hand gave a higher figure. They name 27 devices, and we found a tender for all but 3 (89%).
- **Baseline.** 11%. Similar hospital operators with no such budget line tendered that kind of device in the same period 11% of the time. The bench could not draw random days for these operators.
- **Tuning.** The knob is how the clause is read. A person finds devices and tenders that the script does not, so the hit rate by hand is 89% against 58% by script. The script is the only way to cover every city.
- **Tomorrow morning.** Budget bills appear in February. Each line is a named device at a named hospital for the year ahead. 26 are open now.
- **Verdict.** **Partial** on the bench: it has 24 events, and the pass mark is 30. Before the bench we called it proven for city hospitals.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=jp-hospital-budget-device-clauses), with the documents of its real cases.

### B3. Japan: draft specifications

- **What it is.** Before a large tender, Japanese national bodies publish a request for product information or a draft of the specification, and invite comments.
- **Where it is public.** Japan's national procurement register.
- **Real example.**
    - *What we saw:* 27 March 2026: a national university publishes a [call for comments](https://www.jetro.go.jp/gov_procurement/national/articles/386097/2026032700300001.html) on the specification of a hospital imaging archive system.
    - *What it predicted:* The tender for the same system, 8 to 19 weeks later.
    - *What happened:* 15 June 2026: the [tender](https://www.jetro.go.jp/gov_procurement/national/articles/395790/2026061500150001.html) for the same system. **80 days.**
- **How early.** On the bench, a median 76 days for the two kinds of notice together, and 58 days after a draft specification alone.
- **How often right.** On the bench, 90% (91 of 101 notices) were followed by the tender within 240 days. After a draft specification alone it is 91% (62 of 68).
- **Baseline.** In its first run the bench could draw no random days, because it did not hold Japan's tenders. Among similar buyers with no such notice, fewer than 1 in 100 tendered the same thing in the same window. On Saturday evening the agents of wave 4 loaded the national register for 2026 into the bench (9,650 tenders) and scored the rule again in a stricter form: the tender must carry the same item name, come from the same group of agencies in the same prefecture, and follow within 100 days. In that form 59% of notices were followed (577 of 982), against 7.7% for the same bodies on random days. For medical and scientific equipment alone it is 65% (199 of 305) against 9.7%.
- **Tuning.** The two kinds of notice trade time for certainty. The request for information is earlier and less sure. The draft specification is later and nearly sure.
- **Tomorrow morning.** The notice hands you the draft specification and names the unit to contact in 92% of cases. 92 are open now.
- **Verdict.** **Proven** on the bench in the stricter form of wave 4, with a median 59 days of warning. The first form (240 days, 90%) stays partial for one reason: that run had no random-day baseline, and without one an idea cannot pass. It passed every other mark and held on later data (89% and 93%).
- **Open it.** [The first form in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=jp-national-pre-tender-notices), with the documents of its real cases, and [the stricter form](https://before-the-tender.fly.dev/explorer/?signal=w4-exhaust-jpkr-jp-pretender-all).

### B4. Finland: research equipment grants

- **What it is.** Finland's national research funder awards grants for research equipment. The grant text often names the instrument.
- **Where it is public.** The national research information service (research.fi), open to anyone.
- **Real example.**
    - *What we saw:* 4 December 2023: a [grant](https://research.fi/en/results/funding/79803) to the University of Oulu for a "500 MHz NMR spectrometer equipped with a broadband helium-cooled cryoprobe".
    - *What it predicted:* The University of Oulu will tender that instrument.
    - *What happened:* 14 May 2024: the university's tender for the same instrument with the same specification, [TED 283072-2024](https://ted.europa.eu/en/notice/-/detail/283072-2024). **162 days.**
- **How early.** On the bench, a median 230.5 days.
- **How often right.** On the bench, 70%: 30 of 43 grants were followed within two years by a tender for laboratory equipment from the same university.
- **Baseline.** 68% on random days. So two universities in three tender laboratory equipment inside a two-year window anyway, grant or no grant.
- **Repeated on Finland's own portal (wave 3).** Our first test looked only at the large tenders on TED. On Saturday evening an agent repeated it on Finland's national portal, which holds the smaller tenders too. On that portal the test could be run for 18 grants. 8 of the 18 were followed by a matching tender. As a comparison, 10 of the 18 had such a tender in the three years before the grant. So the grant makes no difference. Large universities buy such instruments all the time. What still works is the exact link: when a tender prints the number of the grant decision, the grant came a median 345 days earlier (34 pairs, from 23 grants over all years). Such tenders are rare. Of 53 projects that the research funder approved from mid-2021 to the end of 2023, 7 were later named in a tender.
- **Tuning.** Keep only grants whose text names an instrument. A grant for "infrastructure" in general tells you nothing you can sell against.
- **Tomorrow morning.** New grants are published once a year. The text is close to the later specification. 20 are open now.
- **Verdict.** **Dead** on the bench: 70% against 68%. The verdict fell twice. Our first test called it proven, with 61% against 35% on 23 grants. Wave 3 repeated the test on Finland's own portal and lowered it to partial. The bench then compared the grants with random days and marked it dead. A grant is still worth a call when its text names the instrument. It does not tell you when a tender comes.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=fi-research-council-grants-equipment), with the documents of its real cases.

### B5. Finland: county device plans

- **What it is.** Finland's health care is run by counties. Each county council adopts an investment plan, and some plans list devices one by one.
- **Where it is public.** The county's own website, in the papers of the council meeting.
- **Real example.**
    - *What we saw:* 27 December 2022: the [investment plan](https://www.varha.fi/sites/default/files/2022-12/Investointisuunnitelma%202024-2027.pdf) of the county around Turku lists a CT scanner.
    - *What it predicted:* A tender for a CT scanner from that county in the plan year, give or take a year.
    - *What happened:* 17 April 2024: the county's tender for a CT scanner, [TED 228181-2024](https://ted.europa.eu/en/notice/-/detail/228181-2024). **477 days.**
- **How early.** On the bench, a median 69 days on 13 pairs. Our earlier figure was 400 days. The plans carry no exact day of publication. The bench then counts from the latest day a plan can have become public, which is much later than the day we had assumed.
- **How often right.** Not a hit rate yet. The bench holds 13 plan lines that were already matched to a tender, so it cannot say how many lines get none. In our own reading of the plans, 50% of the listed devices got a tender that names the same device.
- **Baseline.** 71% on random days. These counties tender medical devices most of the time.
- **Tuning.** The knob is how strict the match is. Strict gives 50% and no wrong matches. Loose gives 83% and some of those will be a different purchase.
- **Tomorrow morning.** Works only for counties that list devices one by one. Read their plans each December. 23 are open now.
- **Verdict.** **Partial** on the bench. The list holds only 13 events, all picked because they had a tender. The bench gives no hit rate to a list like that, so it can be neither proven nor dead. The 71% baseline says the plan adds little. Before the bench we called it proven for those counties.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=fi-county-investment-plans), with the documents of its real cases.

### B6. Sweden: region purchase plans

- **What it is.** Sweden's health care is run by regions. Some regions publish a plan of the tenders they intend to run, by quarter.
- **Where it is public.** The region's website. We read the plans of three regions.
- **Real example.**
    - *What we saw:* 18 February 2025: the [purchase plan for 2025](http://web.archive.org/web/20250218101642/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2025.pdf) of the southern region Skåne lists radiotherapy machines.
    - *What it predicted:* A tender for radiotherapy machines from that region in 2025.
    - *What happened:* 22 May 2025: the region's tender, [TED 329151-2025](https://ted.europa.eu/en/notice/-/detail/329151-2025). **93 days.**
- **How early.** On the bench, a median 110 to 246 days, depending on the region.
- **How often right.** On the bench: Skåne 64% (36 of 56 plan rows), Västra Götaland 61% (42 of 69), Halland 48% (64 of 134). Each is the share of rows followed by a tender of that kind from the region.
- **Baseline.** The same regions on random days: Skåne 43%, Västra Götaland 48%, Halland 33%. So a plan row raises the chance 1.3 to 1.5 times.
- **Tuning.** The knob is the region. Score each region's old plans first and follow only the regions that keep to them. In Västra Götaland the rows planned for the coming spring did best: 74% (26 of 35).
- **Tomorrow morning.** Download the plan when it is published and filter it for your category. 94 are open now.
- **Verdict.** **Partial** on the bench, for all three regions. Each beats its random days, by 1.27 to 1.50 times. Pass mark 3 asks for 1.5 and for a low end of at least 1.2. With so few rows the margin of error is wide, and none of the three regions meets both. Before the bench we called Skåne and Västra Götaland proven.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=se-skane-procurement-plan), with the documents of its real cases.

### B7. Netherlands: a university's tender calendar

- **What it is.** Utrecht University publishes a calendar of the tenders it plans, with a quarter for each.
- **Where it is public.** The university's website. We used dated copies from the Internet Archive.
- **Real example.**
    - *What we saw:* 6 December 2024: the [calendar](https://web.archive.org/web/20241206225829/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender) lists "gas and electricity for 2026 and after", planned for the first quarter of 2025.
    - *What it predicted:* A tender for gas and electricity from the university in early 2025.
    - *What happened:* 26 February 2025: the tender "Gas and electricity 2026 to 2027", [TED 127602-2025](https://ted.europa.eu/en/notice/-/detail/127602-2025). **82 days.**
- **How early.** On the bench, a median 103 days. Half come between 82 and 112 days.
- **How often right.** On the bench, 81% (21 of 26 listed items).
- **Baseline.** 30% for the same university on random days, so a calendar item is 2.6 times as good as a random day.
- **Tuning.** One buyer only. The same check works on any buyer that publishes a calendar, and each one needs its own score.
- **Tomorrow morning.** Find the buyers in your market that publish a calendar, and save a dated copy each month.
- **Verdict.** **Partial** on the bench, for one reason: it has 26 events, and the pass mark is 30. It passes every other mark. Before the bench we called it proven for this buyer.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=nl-utrecht-university-tender-calendar), with the documents of its real cases.

### B8. Ireland: research equipment awards

- **What it is.** Ireland's research funder announces awards for research facilities and names the facility and the host university.
- **Where it is public.** The funder's news pages.
- **Real example.**
    - *What we saw:* 17 January 2024: an [award announcement](https://www.sfi.ie/research-news/news/transformative-research/) names a computing facility for brain research at a Dublin university.
    - *What it predicted:* A tender from the host for that facility.
    - *What happened:* 12 July 2024: a tender for a computing system for that project, [TED 418242-2024](https://ted.europa.eu/en/notice/-/detail/418242-2024). The tender text names the project. **177 days.**
- **How early.** About 100 days.
- **How often right.** 60% (9 of 15 facilities).
- **Baseline.** Not measured.
- **Tuning.** Small sample. Treat the 60% as rough.
- **Tomorrow morning.** Read each award round and note the named facilities.
- **Verdict.** No bench verdict: with 15 facilities it could not pass there. By our own count it works in part.

### B9. China, Zhejiang province: purchase intentions

- **What it is.** Public buyers in Zhejiang must publish a short notice of each purchase they intend to make, with a budget.
- **Where it is public.** The province's government procurement portal.
- **Real example.**
    - *What we saw:* 9 June 2025: a maternity hospital publishes its [intention](https://zfcg.czt.zj.gov.cn/portal/detail?articleId=Rfh8CvV1fRzfQldH1HZ%2Faw%3D%3D) to buy an ultrasound scanner for CNY 1.2 million.
    - *What it predicted:* A tender for that scanner from that hospital within a few months.
    - *What happened:* 4 September 2025: the hospital's [tender](https://zfcg.czt.zj.gov.cn/portal/detail?articleId=rwqxADPdCRZfgdq1XIOCiQ%3D%3D) for the same scanner. **87 days.**
- **How early.** On the bench, a median 57 days. Half come between 26 and 105 days.
- **How often right.** On the bench, 68% within 180 days (1,270 of 1,859 intentions). Our earlier figure was 28% of 325, matched by the name of the item. The bench matches by buyer and kind of purchase.
- **Baseline.** 52% on random days: these buyers publish such a tender within 180 days of a random day about half the time. Similar buyers with no intention: 23%.
- **Tuning.** The knob is how long you wait: 49% within 90 days (1,035 of 2,106), 68% within 180 days, 83% within a year (926 of 1,119).
- **Tomorrow morning.** Each intention gives the buyer, the item and the budget. 54 are open now.
- **Verdict.** **Partial** on the bench: 1.31 times the random days, and the pass mark is 1.5. Before the bench we called it proven.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=cn-zhejiang-procurement-intentions), with the documents of its real cases.

### B10. Canada, Québec: research equipment decisions

- **What it is.** Canada's research equipment funder publishes its funding decisions by province. Each names the university and the project.
- **Where it is public.** The funder's website, one PDF per province and round.
- **Real example.**
    - *What we saw:* 10 October 2025: the [list for Québec](https://www.innovation.ca/sites/default/files/2025-10/Qu%C3%A9bec.pdf) names a magnetic resonance instrument at a Montréal university.
    - *What it predicted:* A tender from that university for that instrument.
    - *What happened:* 30 March 2026: the university's [tender](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=bda4ba37-b24d-4a21-9301-3658d3b4072b) on Québec's tender portal. **171 days.** The second agent could open the page but could not read the date from it by script.
- **How early.** On the bench, a median 101 days. Half come between 59 and 174 days.
- **How often right.** On the bench, 91%: 42 of the 46 decisions that name a class of instrument were followed by a tender within a year (41 of 46 before the whole register was loaded). Of all 248 decisions, 23% were (56).
- **Baseline.** At first not measured, because the bench did not hold every tender from Québec. Wave 4 loaded the whole Québec tender register (343,576 procedures). The result: 86% of random days were followed within a year by a tender from the same university that names such an instrument class.
- **Tuning.** The knob is whether the decision names a class of instrument: 91% when it does, 23% over all decisions.
- **Tomorrow morning.** A short list of named instruments per round. 17 are open now.
- **Verdict.** **Dead** on the bench since wave 4: 91% (42 of 46) against 86% on random days. The match by instrument class is too loose. Read by hand, about 12 of the 42 hits are the funded purchase. The example above is one of the real ones.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=ca-cfi-quebec-infrastructure-grants), with the documents of its real cases.


We also measured a German state's grant announcements for large hospital devices (row 28 of the table in section 20) and purchase plans in Vietnam and Brazil (row 25).

### How early, and how often right, side by side

![For each main trace: how many days early, and how often a tender followed. A gray bar under a row shows its baseline.](fig/shot4.png)

Two things stand out. First, early and sure do not come together. The surest traces, Japan's draft specifications at 90% and Taiwan at 82%, arrive 76 and 18 days before the tender. The traces that arrive about a year early, Spain's grants and the buyer's own stated date, are right about six times in ten. Second, a hit rate means little without its baseline. In Czechia a yes lifts the rate from 39% to 50%. In Finland a grant does not lift it at all: 70% against 68% (card B4).

### Wave 3: who must say yes, outside health

On Saturday evening agents asked the same question for roads, schools, buses, fire engines, defence, energy and IT. By 23:30 UTC they had measured 117 kinds of yes in 9 countries and 10 sectors, with 3,285 pairs. Every tender in those pairs was opened again on the live web that night.

Each yes was counted the same way. How many were followed by a tender that names the same thing? How early? And the baseline: what does the same search find for the same buyers in the same length of time before the yes? If tenders are as common before the yes as after it, the yes tells a supplier nothing new. A few rows use another comparison, and the table says so. These are the agents' own counts. They have not been on the bench.

**The finding.** The yes that works is a dated yes from the body that pays, for one named thing. The last yes in a chain is not early: by the time the final permit or the final approval is public, the tender is often out.

| Who says yes | Best example | Followed by a tender | The same buyers before the yes | How early (median) |
|---|---|---|---|---|
| A funder, one grant for one named item | Germany, Bavaria: two district governments announce each grant for a fire engine | 60 of 84 within a year | 3 of 84 | 153.5 days |
| A funder, by list | Germany: the federal list of bus operators that get a grant for electric buses | 71 of 151 within nine months | 19 of 151 | 125 days |
| Parliament, for one named project | Finland: a budget line that lets the transport agency sign contracts for one named road or railway | 20 of 37 within a year, 30 of 37 so far | 5 of 37 | 204 days |
| Parliament, for one named project | Denmark: a construction act for one project | 12 of 13 | 4 of 13 | 171 days |
| Parliament, for one named project | United States: the defence budget's list of construction projects | 39 of 132 within two years | 5 of 132 | 338 days |
| The buyer's own planner | Netherlands: the tender calendar of the state road and water agency, where each line has a case number | 58 of 224 within a year | 6 of 224 | 210 days |
| The owner's board | Norway: the regional health authority approves the concept report of a hospital building | 5 of 9 within a year, 9 of 9 within two | 0 of 8 | 306 days |
| A regulator | Finland: the transport agency approves a road or rail plan | 26 of 97 within two years | 30 of 289 on other dates | 224 days |
| A city or county board, at an early step | Finland: the board approves the needs assessment or project plan of a building | 35 of 210 within two years | 18 of 204 | 261 days |
| A city committee that starts the purchase | Sweden: the traffic committee of the city of Stockholm | 37 of 43 within a year | 1 of 42 | 117 days |
| A city or county board, at the last step | Finland, Helsinki: the board approves the terms of a tender | 53 of 70 | 9 of 75 | 9 days |

What we learned:

- A grant is early only where the purchase cannot start without it. German budget law forbids a town to order a subsidised fire engine before the grant is decided. So the grant comes first, and the tender follows.
- The same yes has to be tested funder by funder. The single grant decisions for fire engines work in Bavaria and in Hessen (22 of 58 after, 4 of 58 before). In Rheinland-Pfalz the same decisions do not work: 9 of 22 after, and 9 of 22 before. There the ministry hands the grants over in rounds at the end of the year, as often after the tender as before it. (Hessen also has a yearly list of these grants. That list is dead, in the table of dead ideas below, because it comes out after the grant year.)
- The yes closest to the tender is nearly certain, and it gives days, not months. Helsinki's 9 days are the usual case. Stockholm's traffic committee, with 117 days, is the exception. So the warning depends on the committee and has to be measured for each one.
- A funder's first list is the safer one. Finland's ministry publishes a four-year plan of sports buildings, and later a yearly list of the grants it pays for them. The plan comes before the tender. On the yearly grants, two agents disagree. One tied 34 grants to a tender and found that the tender came first for 25. The agent that worked on Finland (section 13) looked at 104 grants and found that 37 were followed by a tender, a median 164 days after the grant. Neither count has been on the bench, so we call the grant list unsettled.
- IT is the hardest sector. Reviews of IT projects are published after the tender, or the purchase goes through a standing contract and never gets a tender of its own.

**Dead: the last yes, and lists with no real date.** Each of these looked good on paper.

| The yes | Followed by a tender | Before the yes | Why it fails |
|---|---|---|---|
| Final permits. Germany: the railway authority's final approval of a plan | 34 of 916 | 46 of 916 already tendered | The buyer tenders while the approval is still running |
| United States: the record of decision that ends the environmental review of a federal building | 8 of 27 within a year | 9 of 27 in the year before. In all, 12 of the 27 had a tender out before the decision | The same. The notice that the review starts is the early one: 12 of 35 within two years, against 2 of 35 before |
| Sweden: the government's list of projects that "may start construction" | 9 of 25 | 9 of 25 | The buyer tenders "subject to approval" |
| Denmark: the spending papers of parliament's finance committee | | The tender came first for 12 of 46 | The papers that are written before the tender are kept confidential until the contract is signed |
| Lists of EU-funded projects that member states must publish | Sachsen-Anhalt: 6 of 303. Portugal: 67 of 1,968 | 16 of 303. 60 of 1,968 | The list prints the day a project started, not the day the line became public. Counted from the day it was public, the list is late |
| United States: agency forecasts with no code, matched by name | State Department: 6 of 834. Education: 2 of 307 | | Most lines become orders under running contracts, and those are never advertised |
| Norway: the outside quality review of a large state project | 7 of 17 within a year | 5 of 17 | The public copy of the report comes out months after it is written |
| Germany, Hessen: the yearly list of fire-service grants | The list of 2024 grants: 24 of 55. The list of 2025 grants: 17 of 62 so far | 12 of 55. 18 of 62 | The list comes out after the grant year. The single announcements, one for each grant, are the early ones |
| Germany, Rheinland-Pfalz: grants for fire engines | 9 of 22 | 9 of 22 | Handed over in year-end rounds |
| Germany, Bavaria: the yearly programme of hospital buildings | 10 of 33 | 12 of 33 | A project enters the programme when it is ready to build. The planners are hired by then |

**Bavaria's hospital list: two of our counts disagreed, and the later one stands.** An earlier agent reported this list as a 28-month warning of the works tender, with the list first "21 of 21 times". That count started from the 21 projects where a works tender was found after the list, so the list could only come first. It never looked at the months before the list. The agents of wave 3 did. They counted the year before and the year after three versions of the list: the one the Bavarian cabinet announces each year, the cabinet's list for later years, and the programme printed in the official gazette. On the first, a tender that names the project came after the list for 10 of 33 projects and before it for 12 of 33. On the second, 10 of 20 came after the list and 12 of 20 before it. On the third, 18 of 32 came after and 15 of 32 before. In none of the three are tenders clearly more common after the list than before it. So the list is dead as a warning. It still names the hospital, the project and the cost, which makes it a good list of who is building. We took it out of the hospital clock, the timeline picture in section 15.

Three examples, with both ends linked:

- **Three grants, one tender (Germany).** 30 May 2023: the district government of Unterfranken, in Bavaria, [announces](https://www.regierung.unterfranken.bayern.de/presse/pressemitteilungen/archiv/2023/099/index.html) a grant for a fire engine to each of three villages. 27 September 2023: one tender for three fire engines for the same three villages, [TED 580796-2023](https://ted.europa.eu/en/notice/-/detail/580796-2023). **120 days.** A supplier who read the three announcements knew the size of the order four months ahead.
- **A funder's list (Germany).** 24 February 2026: the federal transport ministry publishes its [list of 151 bus operators](https://www.bmv.de/SharedDocs/DE/Anlage/K/presse/zuwendungsempfaenger-busse-und-infrastruktur-2025.pdf?__blob=publicationFile) that get a grant for electric buses. The line for the operator in Düsseldorf says 75 buses. **31 days** later that operator publishes [TED 212909-2026](https://ted.europa.eu/en/notice/-/detail/212909-2026) for 40 long and 35 standard battery buses: 75 in all.
- **One road, a chain of yeses (Finland).** 26 June 2024: the transport agency [approves the plan](https://vayliensuunnittelu.fi/s/mmv6/hyvaksymispaatos) for a stretch of highway 12. 23 September 2024: the government's [budget proposal](https://budjetti.vm.fi/indox/sisalto.jsp?year=2025&lang=fi&maindoc=/2025/tae/hallituksenEsitys/hallituksenEsitys.xml&id=/2025/tae/hallituksenEsitys/YksityiskohtaisetPerustelut/31/10/77/77.html) gives the agency the right to sign contracts for it. 25 February 2025: the first tender, [TED 125737-2025](https://ted.europa.eu/en/notice/-/detail/125737-2025), **155 days** after the budget line. 24 July 2025: the tender for the works, [TED 483381-2025](https://ted.europa.eu/en/notice/-/detail/483381-2025), **304 days** after the budget line.

The pairs are in the file `w3-gates-wide-pairs.csv`. On Saturday night 24 of its trace links did not answer: 21 on the council system of the city of Cologne and 3 on the decision system of a Finnish county. Both had answered earlier that day, and the Internet Archive holds a copy of 14 of the 21. The three examples above all opened.

## 5. Listen

### L1. Listen: what is said in public meetings

- **What it is.** Councils, boards and committees stream their meetings. The video site adds captions by machine. A script searches the captions for sentences such as "the tender goes out this autumn". A person then reads the sentence and the tender, and keeps the pair only if the tender came after the meeting, from the same buyer, for the same thing.
- **Where it is public.** The video sites of councils in eight countries: Finland, Sweden, Norway, Denmark, Estonia, the United Kingdom, Ireland and the United States. We read the captions of 10,464 recordings from 420 bodies. The council of Tartu in Estonia has no captions, so we turned its sound into text ourselves.
- **Real example.**
    - *What we saw:* 3 November 2025: in the question hour of a county council in western Finland, the county's procurement director says: "we intend to publish a new invitation to tender right at the start of the year". It is about short-term care services. [Video, at 29 minutes](https://www.youtube.com/watch?v=CChCBaIVFrs&t=1749s).
    - *What it predicted:* A new tender for those services from that county in early 2026.
    - *What happened:* 6 February 2026: the tender, [TED 87730-2026](https://ted.europa.eu/en/notice/-/detail/87730-2026). Its title says "re-opening 2026". **95 days.** The 36-page written minutes of the meeting do not contain the director's sentence.
- **How early.** A median 83 days. That is measured on all 267 pairs that were checked by reading, in 8 countries. Half come between 22 and 176 days after the meeting. The table below has the pairs by country.
- **How often right.** 68%. We drew 70 statements at random. 12 were not a real announcement and 11 could not be checked. Of the other 47 statements, 32 were followed by a tender. For 24 of those 32, the purchase was named in public for the first time at that meeting, either aloud or in the meeting's papers. Run by script alone, with nobody reading, the rate is 21% (602 of 2,916 statements). That is a lower limit, because small local tenders are missing from our tender data.
- **Baseline.** 0.8%. We swapped the buyers around within each country, so that every statement sat with a buyer that had not said it. Only 22 of the 2,916 shuffled statements matched a tender.
- **Counted with no selection.** Two councils publish every agenda item with its place in the recording, so we could count all of them.
    - Tartu, Estonia, 2018 to 2026: 156 agenda items gave permission to run a tender. For 96 of them (62%) the tender followed within a year, a median 40 days later. Matched against the tenders of another city, 18 of 156 (11.5%).
    - Denmark, 69 councils and regions: 135 agenda items launched a tender. 111 of them are more than a year old, so they can be judged. For 52 of the 111 (47%) the tender followed within a year, a median 44 days later. The baseline was run on all 135 items: matched against another Danish buyer, 9 of 135 (6.7%).
- **Mostly also on paper.** We read the written record for 256 of the pairs. In 212 of them the sentence is also on paper, in the papers of that same meeting: the agenda papers (109) or the minutes (103). In 18 it is there only in part, and in 26 not at all. Those 26 came a median 136 days before the tender. So the recording is rarely the only source. It is the source with the detail: the cost, the number of units, the season.
- **Does the stated time hold?** 94 speakers gave a time for the tender, such as "early next year". 52 tenders (55%) came inside that time. 39 came later, by a median 66 days. 3 came earlier.
- **Checked twice.** A second agent read the captions and the tender again for every pair. It confirmed 229, kept 38 as weak and removed 41. In 39 of the 41 the tender did follow, but an earlier written notice of the same purchase, from before the meeting, was already public. So the spoken sentence was not the first sign. The 267 pairs of this card are the 229 confirmed ones and the 38 weak ones.
- **Tuning.** The knob is the kind of statement. A decision to launch a tender is followed after a median 59 days (149 pairs). An answer to a question comes 103 days ahead (34 pairs), a remark in debate 129 days (42 pairs) and a presentation by an officer 138 days (42 pairs).
- **Tomorrow morning.** Read the watch list. The agents kept every statement since July 2026 that names a purchase with no tender yet: 133 statements. For 88 of them we found no written notice of any kind, so the recording is the only public sign. One is a nursing home in Kongsvinger in Norway: said on 9 September 2026, tender expected in January or February 2027.
- **Verdict.** Measured in wave 3 by the agents that researched it. It has not been on the bench in this form. Our first version, Finland only, is **dead** on the bench: 87% (13 of 15 statements) against 79% on random days. Finnish county councils tender such services most of the year, so a statement about services says little there. The wider run counts a hit only for the thing named, which is why its baseline is 0.8%.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=council-meeting-spoken-tender), with the documents of its real cases.

| Country | Pairs | Median days early |
|---|---|---|
| United Kingdom | 60 | 114 |
| Denmark | 58 | 58 |
| United States | 36 | 98 |
| Norway | 35 | 85 |
| Estonia | 30 | 35 |
| Sweden | 20 | 28 |
| Finland | 16 | 169 |
| Ireland | 12 | 143 |

Only 2 of the 267 pairs are about a medical device or instrument. What councils say aloud is mostly about services, buildings and transport. The longest pair that is not in the minutes is a fire station in Wichita in the United States: on 8 April 2025 an officer told the city council that the building would go to bid in late 2025 ([video](https://wichitaks.granicus.com/player/clip/4603?view_id=2&entrytime=8236)), and the bid was posted on 10 June 2026, 428 days later ([bid page](https://wichita.bonfirehub.com/opportunities/239401)). The bid page sits behind a robot check, so our script could not open it again on 28 November. That is why this pair is not among the three in rule 5.

## 6. Look

This section is about free satellite images. First, a caution. The clearest early sign of a new hospital is the tender to build it. Any supplier can read that notice, and we tested it as a trace of its own (row 37 in section 20). Satellite images do not replace it. They add two things.

- **A free progress check.** Once a new building is known, the images show how far it has come. The equipment for a new building is bought before it opens (see the tuning line on card K1).
- **A way to find sites.** Cleared ground shows building sites that we have no notice for.

![Three free satellite images of one site in Finland: forest, bare soil eighteen days later, and the hospital building two summers on.](fig/shot5.png)

**Wave 3 put numbers on this caution.** The counts are final, as of 28 November, 22:55 UTC. An agent dated the start of works from orbit at 7,163 public building sites in 23 countries. It took the sites from OpenStreetMap, the free map, where volunteers mark a plot as under construction. It then looked for the tenders that fill each building: furniture, equipment, IT. We call these fit-out tenders. It found 761 pairs of a site and a tender, at 234 sites in 22 countries, and fetched both ends of every pair again. These pairs are not in the proof table. The document check (section 2) later went through these pairs too, and here it also judged the pictures. It kept 560 of the 761 (74%). It rejected 112 pairs because the before-and-after picture shows little change, and 31 because the bare ground looks like a harvested field. The agent's own eye check had found the same faults in those rows, and it had still counted them as hits. The counts below were made on all 761 pairs and have not been run again on the 560. The reading is plain: **the image confirms a building and helps to time it. It is not a first alarm.**

- **Used alone, with no notice to start from, it is weak.** Of 4,739 dated sites with a name and two years to follow, a fit-out tender that names the building was found for 189 (4.0%). In the Nordic and Baltic countries it is 49 of 537 (9.1%), so 91 alarms in 100 are false. In Germany it is 3.5% and in France 1.6%. For Nordic hospitals it was 15 of 46. For kindergartens, 1 of 92. Much of this false-alarm rate comes from the search and not from the image. Searching by hand, the agent found a tender at about 30 of the 46 hospitals. (Its report says 28 to 32 and does not say why it is a range.) And of 30 false alarms picked at random and checked by hand, the image itself was wrong at 2 of the 30 sites.
- **The tender comes late.** The first fit-out tender came a median 599 days after the image (221 sites). Where the before-and-after picture is clear to the eye, it is 423 days (100 sites). By kind of building: kindergarten 287.5 days, sports hall 527, school 622, hospital 658, university 761.
- **It beats chance.** This check uses a narrower search than the pairs above: only tenders with furnishing words in the title. We ran it on the same building sites for the three years before the ground was cleared, and it found none. For the three years after, it found 24 such tenders, at 14 sites.
- **The tender to build comes first.** At 52 sites we have both dates. There the notice for the building works came a median 393.5 days, about 13 months, before the ground was cleared. We found only one site where the image came first: a care home built by a private company. The agent also checked 23 candidates for cleared ground seen before any works notice. None was confirmed.
- **As a timer, the satellite lost to the paper trail.** The question: which day predicts the first fit-out tender better, the day the ground was cleared or the day of the works tender? In the largest test the works tender won. On 156 buildings across Europe, a prediction from the works tender was off by 10.4 months on average. A prediction from the clearing was off by 11.8 months. In Finland it was 7.6 against 8.8 (44 buildings). An earlier count on 52 Nordic and Baltic sites had pointed the other way. There the prediction from the image was off by 301 days on average, and the one from the works notice by 429. We go by the larger test. What the image is still good for is a check that the building really started (section 15).
- **Three other things seen from orbit.** Two are dead: the light a site gives off at night, and how full its car park is. Neither changed before a tender. Radar images are partial. They work in winter, and they show that a structure stands on the plot. They do not date the frame well (see the final test below).
- **Air photos do more than satellites.** A city's yearly air photo is sharp enough to show the frame, the roof and the cranes. That gives the stage of the building, and the stage says which tender is next (section 15).

Three pairs from the wide run. In each, the tender names the building.

| What we saw | What happened | Days |
|---|---|---|
| 18 June 2021: the third [image](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_35VLG_20210618_1_L2A) in a row that shows bare ground on the plot of Tammisairaala, an eye hospital in Helsinki | 20 October 2021: the hospital district asks suppliers about the devices for the building, [Hilma 2021-084254](https://www.hankintailmoitukset.fi/fi/public/procurement/59662/notice/84254/overview) | 124 |
| 26 July 2024: the third [image](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2A_35WMN_20240726_0_L2A) in a row that shows bare ground on the plot of a new school and multi-use building in Oulu, Finland | 25 September 2025: a tender for the workshop machines and tools of the building, [TED 628420-2025](https://ted.europa.eu/en/notice/-/detail/628420-2025) | 426 |
| 26 April 2021: the third [image](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2A_32UMU_20210426_0_L2A) in a row that shows bare ground on the plot of Flugfeldklinikum, a new hospital in Böblingen, Germany | 13 May 2022: a tender for the equipment of its sterile supply unit, [TED 253592-2022](https://ted.europa.eu/en/notice/-/detail/253592-2022) | 382 |

The Helsinki hospital comes back in the final test below, with a warning of 114 days and not 124. The reason is that the two tests raise the alarm on different days. The table above waits for three images in a row that show bare ground. The third was taken on 18 June 2021, 124 days before the tender. The final test waits for two calendar months in a row with bare ground. It raised the alarm on an image of 28 June 2021, ten days later, so its warning is 114 days. It also names the month the works started: May 2021, the first of the two bare months.

### The final test from orbit: it holds for scanners only (wave 3)

A second agent pushed the satellite as far as free data goes. It used 58 public buildings in the Nordic and Baltic countries, with tenders that name the building, collected by hand. Put together with the counts above, the result is this. Three dates can start the clock for a building: the works tender, the notice that awards the building contract some months later, and the day bare soil shows from orbit. **For most purchases a document gives the better date. The satellite does better for one kind only: imaging equipment, meaning scanners such as MRI, CT and X-ray. But for imaging the satellite was compared with one document only, the award notice. Nobody compared it with the works tender, which comes earlier. The satellite date is also the one to use where no document is public.**

Below, the error is the gap between the predicted month of a tender and the real one. We give the median error.

![Three satellite images of one hospital plot in Helsinki, and below them a timeline: works seen from orbit in June 2021, the first request about the hospital's devices 114 days later.](fig/orbit-timeline.png)

- **The start of works can be dated from orbit.** The rules are fixed. The plot's summer greenness falls to 60% of what it was and stays there for two months, or its radar brightness changes and stays changed for four months. 49 of the buildings have a published start date. At 27 of them the date from orbit was within 6 months of it.
- **Scanners are the clean case.** At 10 of 11 hospital buildings, the first tender for imaging equipment came after the start of works was seen from orbit, a median 12 months later. Predict the month of that tender from the orbit date, and the median error is 10 months. Predict it from the notice that awards the building contract, and the median error is 16 months (9 buildings). As said above, the satellite is compared here with the award notice, and it wins. Nobody compared it with the works tender. In time the order is: works tender, award notice, ground cleared. The works tender comes about 13 months before the ground is cleared (the wide test above), so it remains the earlier and clearer sign.
- **Medical devices and laboratory equipment, counted together: a mixed result.** The median error is 10 months from orbit against 19 from the award notice (16 buildings). But the average error is no better, 20 months against 19, because when the orbit date is wrong, it is very wrong.
- **It loses for the rest.** IT and audio-visual equipment: a median error of 15 months from orbit against 7 from the award notice (13 buildings). Laboratory equipment alone: 25 against 10 (9 buildings). Furniture: 26 against 18 (14 buildings).
- **The orbit date exists where the paper does not.** It was found for all 58 buildings. A works tender was found for 42 of them, and an award notice for 31.
- **Dead.** Three later readings from orbit failed.
    - A radar signal that was meant to show the frame is up. It came a median 14 months before the frame really was up.
    - A radar signal that stops changing. It was meant to show that the outside of the building is finished. It comes too late: by then 34 of 37 buildings had published their first fit-out tender.
    - The length of the building's shadow, as a measure of its height. It also comes too late: after the first medical or laboratory tender at 16 of 21 buildings.
- **41 open leads.** A script lists public buildings whose start of works was seen from orbit since January 2025 and for which it finds no fit-out tender. The list holds 41 today. As a check, the agent took 22 buildings from that list and searched for their tenders by hand. For 4 of the 22 it found fit-out notices that name the building, published after our signal. At 7 of the 22 the building had opened to the public, and no such notice was found. 1 had tendered before the signal. 10 are still open.

Two cases.

- **Tammisairaala hospital, Helsinki (a test on past data).**
    - *What we saw:* 28 June 2021: the [satellite image](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_35VLG_20210628_0_L2A) shows the plot without its summer green for the second month in a row. The rule asks for two such months, so this image meets it. The first of the two months, May 2021, is taken as the start of works.
    - *What it predicted:* A first medical tender in October 2021, five months after the start of works. Five months is the median wait for a first medical device tender at the other buildings in the test. (For imaging equipment alone it is 12 months.)
    - *What happened:* 20 October 2021: the hospital district's [request for information](https://www.hankintailmoitukset.fi/fi/public/procurement/59662/notice/84254/overview) on the devices for the building. A request for information is a buyer's question to suppliers before a tender. It came in the predicted month, October 2021, but it is the step before the tender and not the tender itself. It is **114 days** after the image of 28 June. The first IT tender for the building came on 20 May 2022.
- **Nye Rikshospitalet, Oslo (a check on new data).**
    - *What we saw:* 30 June 2025: the [satellite image](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2C_32VNM_20250630_0_L2A) shows the plot without its summer green.
    - *What it predicted:* A first fit-out tender between January 2026 and April 2027. The rule dates the start of works to May 2025. For half of the other buildings, the first fit-out tender came between 8 and 23 months after the start.
    - *What happened:* 13 equipment notices that name the hospital. The first came on 6 August 2025, for transport robots: [TED 515596-2025](https://ted.europa.eu/en/notice/-/detail/515596-2025). That is 37 days after the image, so earlier than the predicted window. Two more notices had come before the image: pressure chambers in September 2024 and a pneumatic tube system in February 2025. So the image did not predict the first one.

### K1. Look: ground cleared, seen from orbit

- **What it is.** A new hospital takes years to build, and its equipment is tendered while it goes up. The first visible step is cleared ground. A European satellite called Sentinel-2 photographs every place on Earth every five days, and the images are free. We date the clearing with one rule. A satellite can measure how green a plot is. When the summer greenness of the plot falls to 50% of what it was, and stays there, the ground has been cleared. (The final test above used an easier mark. The greenness only had to fall to 60% of what it was, which is a smaller drop.)
- **Where it is public.** The open Sentinel-2 archive. We found the building sites from tags on the open map OpenStreetMap: 27 hospital sites under construction in five countries.
- **Real example.**
    - *What we saw:* 13 August 2021: the [satellite image](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_34VFN_20210813_1_L2A) shows bare soil at a site in Hämeenlinna, Finland, that was forest on 26 July.
    - *What it predicted:* A hospital is being built here. Its scanners will be tendered two to three years later.
    - *What happened:* 30 November 2023: the tender for the new hospital's MRI and CT scanners, [TED 727330-2023](https://ted.europa.eu/en/notice/-/detail/727330-2023). **839 days**, about 28 months.
- **How early.** At this hospital, the imaging tenders came 27 to 31 months after the ground was cleared.
- **How often right.** One hospital checked on this card. The final test above then checked 11 hospital buildings: at 10 the first imaging tender came after the start of works was seen from orbit. The numbers are still small, so we call it a watchlist, not a proven rule. The wide run above counted 4,739 sites of every kind, and 4.0% got a fit-out tender that names the building. At this hospital the buyer's first notice about the scanners, a prior notice, came 252 days after the ground was cleared. So the cleared ground was a sign of the scanner purchase eight months before the buyer's first word about scanners.
- **Baseline.** Not measured.
- **Tuning.** At the example site the clearing falls between two images 18 days apart. At the other sites the rule is less exact and dates the start of works to within 2 to 9 months. Where the owner has published an opening date, that date is a better clock than the images (row 36 in section 20). We checked 43 tenders at 12 new buildings. Large scanners were tendered a little over two years before opening day. Laboratory instruments and furniture came in the last 13 months.
- **Tomorrow morning.** A list of 27 sites to watch. When a site is found, the owner and the opening date are usually one search away.
- **Verdict.** Partial. The tender to build the hospital is the clearer trace. The satellite shows how far the building has come. The bench holds two events for this trace, too few to score.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=satellite-groundworks-hospitals), with the documents of its real cases.


## 7. The sudden ones

Some purchases have no long history. Something breaks, and the buyer has to act. Most of these traces give less warning, and they work in any sector. One of them is different: the buyer itself says when its next tender will come (card S2). One of them looked obvious and turned out dead: the cyber attack (card S3).

### S1. A tender that ends with no winner

- **What it is.** Sometimes a tender closes and nobody wins: no bids, or none that qualified. The buyer still needs the thing. The result notice says so in public.
- **Where it is public.** Result notices on TED, all countries, all sectors.
- **Real example.**
    - *What we saw:* 19 December 2025: a result notice from the Central Denmark Region, [TED 849111-2025](https://ted.europa.eu/en/notice/-/detail/849111-2025). Its tender for an MRI scanner for the regional hospital in Viborg ended with no winner.
    - *What it predicted:* The same buyer will tender the same scanner again within 90 days. For medical and laboratory tenders 39% do.
    - *What happened:* 13 January 2026: the new tender, [TED 19550-2026](https://ted.europa.eu/en/notice/-/detail/19550-2026). Its title is the old one with the Danish word for "re-tender" in front. **25 days.**
- **How early.** On the bench, a median 29 days. Half of the new tenders come between 11 and 48 days after the notice.
- **How often right.** On the bench, 30% within 90 days (119 of 395). The challenge's data set holds 857 no-winner notices. 395 of them were published at least 90 days before our data ends, so the whole 90-day window can be checked. We looked for the new tender of each on all of TED. The match is the same buyer and a similar title, and a hand check of 17 matches found 11 true. The audit counted 28% (112 of 395) with a slightly stricter match. For medical and laboratory equipment, in our own count, it is 39% (39 of 101).
- **Baseline.** On the bench, 8% for the same buyers on random days, and 4% (14 of 353) after a normal award. Our first count, with a slightly different match, had 4.7% (17 of 362).
- **Tuning.** The knob is the window. Thirty days: 14% (94 of 683). Ninety days: 30% (119 of 395). 180 days: 36% (86 of 238). The number of notices changes with the window, because a notice is only scored once its whole window has passed: more of the 857 are old enough for 30 days than for 90.
- **Tomorrow morning.** A second chance, often with easier terms, for a supplier who did not bid the first time. 105 are open now.
- **Verdict.** **Partial** on the bench, for one reason: the median warning is 29 days, and the pass mark is 30. The hit rate is 3.8 times the random days. This card rests on 395 notices. Section 8 repeats the test on all of TED.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=winners-curse-no-winner), with the documents of its real cases.

### S2. The buyer states the date of its next tender

- **What it is.** A tender notice has a field where the buyer can say that the purchase will come again, and when. Few suppliers read it.
- **Where it is public.** Tender notices on TED.
- **Real example.**
    - *What we saw:* 2 December 2024: a notice from a health resort in Poland for medicines, [TED 735227-2024](https://ted.europa.eu/en/notice/-/detail/735227-2024), says the next tender will be announced in September 2025.
    - *What it predicted:* A tender for medicines from that buyer within 90 days of September 2025.
    - *What happened:* 17 September 2025: the tender, [TED 606989-2025](https://ted.europa.eu/en/notice/-/detail/606989-2025). **289 days.**
- **How early.** On the bench, a median 357 days. Half come between 289 and 452 days.
- **How often right.** On the bench, 66% across all sectors (549 of 835). These are the notices that name a time for the next tender: a date, a month, a quarter, a season or a year. A hit means this: a tender from the same buyer in the same product category came within 90 days of the stated time. For a period such as a quarter or a year, the bench counts from its middle. For medical and laboratory equipment, in our own count, it is 87% (103 of 119).
- **Baseline.** 41% on random days, so the stated date is 1.62 times as good as a random one. For similar buyers with no such statement it is 20%. Our earlier comparison was a placebo, a window of the same width moved to another date, and it gave 50%. The bench draws 20 random days for each notice and leaves out days whose window overlaps the stated one.
- **Tuning.** Keep only notices that name a time ("the next tenders are published in autumn 2025"). Some notices only say that the purchase will come again, with no time. Those are no use: they were followed by a new tender slightly less often (31.0%) than notices that said nothing about a next purchase (34.2%). A second knob is how close to the stated date a tender must fall. Within 30 days: 52%. Within 90 days: 66%. Within 270 days: 78%, which is only 1.23 times the random days.
- **Tomorrow morning.** Rare, and exact when it appears. It covers about 0.1% of medical and laboratory tenders.
- **Verdict.** **Proven** on the bench, across all sectors, and it held on later data (67% and 64%). But the match is loose, the same buyer and the same product category. The document check (explained under "How to read a rule") passed 47% of the hits (152 of 322), so about half of the hits are the purchase the notice spoke of. It is rare: it covers about 0.1% of medical and laboratory tenders.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=recurrence-bt95-next-tender-wording), with the documents of its real cases.

### S3. A cyber attack on a public body (dead)

- **What it is.** After an attack, a public body has to rebuild its systems, and news of the attack is public at once. It looked like an obvious trace. It is not one.
- **Where it is public.** News reports and the body's own statements.
- **Real example.**
    - *What we saw:* 25 March 2023: a [report](https://borncity.com/blog/2023/03/25/mnchener-helmholtz-zentrum-durch-cyberangriff-lahm-gelegt/) that a research centre in Munich was shut down by a cyber attack.
    - *What it predicted:* IT purchases to rebuild, with the attack given as the reason.
    - *What happened:* 18 April 2024: a tender for IT support, [TED 230701-2024](https://ted.europa.eu/en/notice/-/detail/230701-2024). The notice gives "a cyber attack on 15.03.2023" as the reason. **390 days.** One true case, which proves nothing about the rate.
- **How early.** Does not apply.
- **How often right.** On the bench, 12 of the 14 attacked bodies it could score tendered IT in the year after the attack. That number means little, as the baseline shows.
- **Baseline.** 73% on random days. The audit had found the same in another way: 14 of the 16 bodies ran an open IT tender in the 12 months before the attack, and 13 of the 16 in the 12 months after.
- **Tuning.** Nothing to tune.
- **Tomorrow morning.** Do not use an attack to predict a tender. These bodies buy IT every year anyway.
- **Verdict.** **Dead**, in the audit and on the bench (section 2).
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=cyber-shocks-attacked-bodies), with the documents of its real cases.

### S4. A public building fails

- **What it is.** A school or a clinic is closed for bad indoor air or a structural fault. The users need temporary premises, and those are tendered.
- **Where it is public.** Local news and council papers. Measured in Finland.
- **Real example.**
    - *What we saw:* 12 March 2025: a [news report](https://yle.fi/a/74-20149227) of indoor air problems at a school in a Finnish town.
    - *What it predicted:* A tender for temporary premises for that school.
    - *What happened:* 17 April 2025: the town's tender for temporary school premises, [TED 254194-2025](https://ted.europa.eu/en/notice/-/detail/254194-2025). The tender text names the indoor air problem. **36 days.**
- **How early.** On the bench, a median 199.5 days.
- **How often right.** Measured backwards only. We started from 12 tenders for temporary premises that a failure had caused, and looked for an earlier public warning. 10 had one. Separately, the bench took 11 failure reports and found a tender after 10 of them. We found those 11 reports by looking back from tenders. We did not draw them from all failure reports. So neither count is a true hit rate.
- **Baseline.** 48% on random days, on 11 events.
- **Tuning.** We have no forward rate yet. Until we do, treat a report as a lead to check.
- **Tomorrow morning.** For suppliers of modular buildings and of the equipment that moves with the users.
- **Verdict.** **Partial** on the bench: 11 events, all found by looking back from tenders.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=infra-failures-fi-buildings), with the documents of its real cases.

### S5. A court cancels an award

- **What it is.** A losing bidder can take an award to court. If the court cancels it, the buyer often has to start again.
- **Where it is public.** The published rulings of Finland's Market Court.
- **Real example.**
    - *What we saw:* 8 April 2026: [ruling MAO:176/2026](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao176-2026/) cancels the award of a ferry service in Helsinki.
    - *What it predicted:* A new tender for the same ferry service from the same buyer.
    - *What happened:* 27 August 2026: the new tender for the ferry service, [TED 591119-2026](https://ted.europa.eu/en/notice/-/detail/591119-2026). **141 days.**
- **How early.** On the bench, a median 62 days after the ruling. In the count of section 13, which follows each ruling for a year, it is 117.5 days.
- **How often right.** On the bench, 56%: after 35 of 62 rulings from 2025 and 2026, the same buyer published a tender in the same product category within 240 days. In wave 3 an agent asked a stricter question of every ruling from 2019 to 2024: was the same purchase tendered again within a year? 295 rulings cancelled an award, and 110 of them (37.3%) led to such a tender. That count has not been on the bench (section 13).
- **Baseline.** On the bench, 47% on random days: these buyers tender in the same category about half the time anyway. For the stricter question the comparison is appeals that the court dismissed: 2.9% (17 of 583).
- **Tuning.** Read what the ruling orders. When it says the buyer must run a new competition, 47.3% do (89 of 188). When it tells the buyer to score the same bids again, 17.2% do (16 of 93).
- **Tomorrow morning.** A short list. Each ruling names the buyer and what went wrong, so the next specification is partly known.
- **Verdict.** **Partial** on the bench: 56% against 47% on random days. The stricter count of section 13, the same purchase tendered again, shows a far wider gap (37.3% against 2.9%), and it has not been on the bench.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=market-court-annulments), with the documents of its real cases.


Section 8 goes back to card S1, a tender with no winner, and measures it on every such notice on TED. Viran asked for that test.

Four more traces of this kind were tested. They have a row in the table in section 20 and no card.

- **A maker stops selling a product line.** After one maker left the market for heart-lung machines, tenders for such machines rose to 3.0 times the level of a comparison group: similar kinds of device where no maker had left. Three other exits showed no rise.
- **A software maker's end-of-support date.** The idea: whoever owns the product must replace it before that date. As a predictor it is weak. We predicted a tender for every known owner of the product, and only 6% tendered. The buyers that do replace the product act early. 30 of them quote the end-of-support date in their tenders. Those tenders were published a median 839 days before that date.
- **A buyer starts paying a tender consultant.** 8% tender within a year, which is 2.3 times the baseline.
- **Job adverts that say equipment "will be procured".** 3 of 5 had a matching tender, but the adverts came a median 72.5 days after it. No use.

## 8. Cancelled tenders (Viran asked for this test)

On the call, Viran asked us to test cancelled tenders. A cancelled tender is one that ended with no winner. Card S1 already says that such a tender often comes back, but it rests on 395 notices. On Saturday evening an agent ran the same test on every such notice that TED published in 2024 and 2025. Counts are as of 28 November, 17:50 UTC. The audit has not re-opened them.

One word first. A tender is often split into **lots**: parts that a supplier can bid for one at a time, such as "lot 1, the scanner" and "lot 2, its service contract". The result notice gives the outcome of each lot. A lot can end with no winner: the buyer withdrew it, or no bid came that it could accept. We count two groups of result notices, and each count says which one it uses. In the **narrow group** not a single lot got a winner, so the whole tender failed. In the **wide group** at least one lot got no winner. The bench's count, on the card just below, uses the narrow group.

### C1. A cancelled tender comes back

- **What it is.** The buyer still needs the thing, so it tenders again. The second tender is usually a near copy of the first.
- **Where it is public.** Result notices on TED. For each lot, one field says whether there was a winner. A second field gives the buyer's reason, picked from a fixed list.
- **Real example.**
    - *What we saw:* 30 September 2025: a Czech hospital's tender for an MRI scanner ends with no winner, [TED 638957-2025](https://ted.europa.eu/en/notice/-/detail/638957-2025). The stated reason: only one bid could be accepted.
    - *What it predicted:* The hospital tenders the same scanner again within a year. With that reason, 41.5% do.
    - *What happened:* 10 October 2025: the new tender, [TED 667184-2025](https://ted.europa.eu/en/notice/-/detail/667184-2025), with the same budget. **10 days.** Its title says "third announcement", so the hospital had failed before, and each failure was a public notice.
- **How early.** On the bench, the new tender comes a median of 25 days after the notice that reports the cancellation. Half come between 8 and 64 days after it.
- **How often right.** On the bench, 32% within 180 days: 954 of a fixed sample of 3,000 notices in which no lot got a winner. A match means the same buyer, the same product category and a title that starts the same way. It held on later data: 32% for the earlier notices and 31% for the later ones.
    - A second agent counted in another way. It took two years only, 2024 and 2025, and every TED notice in which at least one lot got no winner: 67,676 notices. (The 86,504 of rule 2 cover more years, and only notices in which no lot at all got a winner.) Its match is stricter (a title that is 92% alike). 18.3% came back within 90 days and 27.1% within a year, which is 18,320 notices. The median wait in this count is 40 days.
    - Another 14,357 notices were left out of that count, because the new tender was already published when the notice of the cancellation appeared. Buyers report a cancellation late: the notice comes a median of 86 days after the cancelled tender was first published. By then the new tender is often out.
- **Baseline.** On the bench, 10% for the same buyers on random days, so a cancelled tender is 3.3 times as good as a random day. In the count on every notice, the comparison is tenders in which every lot found a winner: 1.4% within 90 days and 5.8% within a year (393,145 notices).
- **Tuning.** On the bench the knob is the window: 90 days gives 26% and 4.1 times the random days, a year gives 36% and 2.6 times. The better knob is which cancellations raise an alert. See the two tables below.
- **Tomorrow morning.** 654 medical and laboratory tenders were cancelled in the last 90 days, with no lot awarded and no new tender yet. 102 of them pass the cautious filter below. Call in the first weeks. Of the tenders that are still quiet after 90 days, about one in ten comes back within the year.
- **Verdict.** **Partial** on the bench, for one reason: the median warning is 25 days, and the pass mark is 30. It passes the other five. A sample of the matches was also checked by reading them (below). The limits: the warning is weeks, and about two cancelled tenders in three do not come back within 180 days.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=cancelled-tenders-same-object), with the documents of its real cases.

**Three pairs for medical supplies.** All three passed the document check (section 2).

| What we saw | What happened | Days |
|---|---|---|
| 14 September 2026: Region Syddanmark in Denmark reports no winner for bedpan washers for a new hospital, [TED 632272-2026](https://ted.europa.eu/en/notice/-/detail/632272-2026) | 16 November 2026: a new tender for bedpan washers, [TED 793482-2026](https://ted.europa.eu/en/notice/-/detail/793482-2026) | 63 |
| 3 September 2026: a medical centre in Katowice, Poland, reports no winner for devices for heart procedures, [TED 607925-2026](https://ted.europa.eu/en/notice/-/detail/607925-2026) | 12 November 2026: a new tender for the same devices, [TED 786945-2026](https://ted.europa.eu/en/notice/-/detail/786945-2026) | 70 |
| 17 April 2026: the health authority of Bologna, Italy, reports no winner for breast implants, [TED 265485-2026](https://ted.europa.eu/en/notice/-/detail/265485-2026) | 22 May 2026: a new tender with the same title, [TED 352062-2026](https://ted.europa.eu/en/notice/-/detail/352062-2026) | 35 |

### Five counts, one finding

This report holds five counts of the same question: when a tender ends with no winner, does the same buyer ask again? The figure we use is the first row of the table: 29% against 9.0%, from the bench on its complete list (rule 2). The other four are earlier or narrower. Our film says 28% against 4.7%. Card S1 says 30% against 8%. Card C1, written on a first sample of 3,000, says 32% against 10%. A count on every TED notice of 2024 and 2025 in which at least one lot got no winner says 18.3% against 1.4%. They differ in the sample, and in how strictly "no winner" and "the same thing" are read.

| Who counted, and on what | The rule | Came back | Compared with |
|---|---|---|---|
| The bench, on its complete list of 86,504 cancelled tenders (rule 2) | Same buyer, same object, within 180 days | 29% (25,283 of 86,504) | 9.0% for the same buyers on random days |
| The bench, on 3,000 no-winner notices from TED (card C1) | Same buyer, same object, within 180 days | 32% (954 of 3,000) | 10% for the same buyers on random days |
| The bench, on the 395 no-winner notices in the challenge's data set (card S1) | Same buyer, same kind of thing, within 90 days | 30% (119 of 395) | 8% on random days. 4% (14 of 353) after normal awards |
| Our first count on the same 395. The audit redid it, and the film quotes it | Same buyer, same kind of thing, similar title, within 90 days | 28% (112 of 395) | 4.7% (17 of 362) after normal awards |
| The cancellations agent, on every no-winner notice on TED in 2024 and 2025 | Same buyer, same kind of thing, similar title | 18.3% of 67,676 within 90 days. 27.1% within a year | After normal awards: 1.4% of 393,145 within 90 days. 5.8% within a year |

The sample of 395 is small, and one in four of its notices is medical or laboratory, a sector that comes back more often than most (see below). The last row is every TED notice of 2024 and 2025 in which at least one lot got no winner. The first and the last row differ in two ways. The first row counts only notices in which the whole tender got no winner. The last row also counts notices in which one lot got none. And the first row covers more years, which is why it has more notices (86,504 against 67,676). In all five, a cancelled tender comes back several times more often than its comparison.

### The knob: the stated reason

The first cut is whether the whole tender failed. Where no lot was awarded, 31.9% come back within a year (13,541 of 42,504). Where only some lots failed, 19% do, and a hand check found that most of those matches were the buyer's next routine round. So drop them.

Among the tenders that failed as a whole, the buyer's stated reason sorts the rest.

| Stated reason (no lot awarded) | Notices | New tender within a year | Median days |
|---|---|---|---|
| Error in the procedure | 2,924 | 43.2% | 21 |
| Only one bid could be accepted | 1,505 | 41.5% | 23 |
| Not enough money: the bids were over budget | 3,192 | 36.6% | 27 |
| All bids rejected | 7,239 | 34.4% | 26 |
| No bids came | 10,004 | 28.6% | 39 |
| The need changed | 4,306 | 24.5% | 28 |
| *For comparison: only some lots failed* | 25,172 | 19% | 122 |
| *Baseline: every lot awarded* | 393,145 | 5.8% | 213 |

The six reasons cover 29,170 of the 42,504 notices in which no lot was awarded. The other 13,334 do not fall under one of the six.

Two common beliefs do not hold. The first is that tenders are cancelled for lack of money. Three other reasons are more common: no bids came, all bids were rejected, and the need changed. The second belief is that "the need changed" means the need is gone. One in four of those comes back.

We wrote three settings using the 2024 notices and scored them on 2025.

| Setting | Which cancellations raise an alert | Right within a year, 2024 | Right within a year, 2025 | Alerts in 2025 |
|---|---|---|---|---|
| Cautious | No lot awarded. And one of two things also holds: the stated reason is one of the three with the highest return rate in the table above, or the buyer ticked "will be tendered again" | 38% | 40.6% | 4,854 |
| Balanced | No lot awarded | 31% | 32.7% | 21,552 |
| Wide | Any lot with no winner | 26.4% | 27.9% | 35,219 |

For medical and laboratory tenders the cautious setting is right 46.3% of the time, against a baseline of 8.0%.

### Checked by reading

A second agent read 330 cases from 2025, in four groups. It was not told which group a case came from.

- Whole tender failed, and the script found a new tender: 133 of 154 were the same purchase coming back (86%).
- Only some lots failed, and the script found a new tender: 11 of 46 were the same purchase coming back.
- Normal award, and the script found a new tender: 7 of 50 were the same purchase coming back. The other 43 were routine buying of something similar. The tables above count all 50 as returns after a normal award, though only 7 really are. So the rate for normal awards is overstated there, and the real gap between cancelled tenders and normal awards is wider than the tables show.
- Whole tender failed, and the script found nothing: in 16 of 80 a new tender had come under a changed title.

Put together, for the 21,552 tenders that failed as a whole in 2025:

| | Tenders | Share that the reading found real | Real returns, about |
|---|---|---|---|
| The script found a new tender | 7,055 | 133 of 154 | 6,090 |
| The script found nothing | 14,497 | 16 of 80 | 2,900 |
| Together | 21,552 | | 8,990 |

So about 42 in 100 come back on TED within a year, and about 58 do not. The script alone had said 33 in 100 (7,055 of 21,552). The reading took away some of the script's matches and added the returns under a changed title, and it added more than it took away. Some of those 58 are tendered again as purchases too small for TED, and we cannot see them there.

### What the cancelled tender tells a supplier

No other trace in this report hands over this much, because the first round already happened in public.

- **The requirements.** The first tender is still on TED for 78% of the notices, with its documents. The second usually repeats them.
- **How many bid.** 47% of the notices give the number of bids. Only 5.5% name the bidders.
- **The budget.** 45% state a value. The new tender mostly keeps it. After "no bids came", 660 of 1,320 kept the budget and 391 raised it. A buyer that raises it does so by about 30%.
- **The second round fails more often.** 30% of the new tenders fail again (3,160 of 10,563). Of repeat tenders that follow a normal award, 17% fail.
- **Some skip the tender.** 21,844 notices report no bids for all or some of their lots. After 988 of them (4.5%) the buyer awarded the contract with no new tender. (The table of reasons above has a smaller count for "no bids came", 10,004. It holds only the notices in which no lot at all was awarded.) A supplier who sees such a notice should phone the buyer at once.

### The same test in other places

| Place | Cancelled tenders | New tender within a year | Baseline | Median days |
|---|---|---|---|---|
| Finland, national portal, 2018 to 2026 | 5,943 | 32.8% | 1.4% | 14 |
| Norway, national portal, 2017 to 2026 | 7,121 | 18.3% | 0.5% | 15 |
| United States, federal portal, 2019 to 2025 | 3,613 | 26.8% | 12.7% | 35 |

In the United States a cancellation only doubles the chance, because federal offices buy the same items again all the time.

### A finding about the challenge's data set

Viran's data set gives each notice a type, and two of the types are "cancellation" and "award". The type cannot be trusted for this trace.

- Of the 66 TED notices typed "cancellation", 31 are ordinary awards in which every lot has a winner.
- 792 TED notices typed "award" hold at least one lot with no winner. Those are real cancellations filed under another label.

The safe test is the field that gives each lot's outcome. Counted that way, 331 of the 8,615 tenders in the data set (3.8%) follow an earlier cancellation by the same buyer. For medical and laboratory tenders it is 145 of 2,917 (5.0%). (Section 12 gives 376 for a similar count. Another agent made that one with a looser match, and we have not reconciled the two. This section uses 331.)

## 9. Re-tenders and new demand: what this adds to contract end dates

Viran already tracks the date on which each contract ends, and the number of renewals it allows. That predicts a **re-tender**: the same thing bought again. The other kind is **new demand**: a purchase with no contract before it. Viran told the teams that both matter. A re-tender is more certain. New demand is more open, because the requirements have not yet been written around the current supplier.

Here is what our traces add to an end date.

| Kind of purchase | What an end date tells you | What our traces add |
|---|---|---|
| New demand | Nothing. There is no earlier contract. | Routes A and B: a new code in a register, or a new approval, plan or grant (sections 3 and 4). Council statements, cleared ground and published opening dates (sections 5 and 6). |
| A re-tender that comes off schedule | Nothing. The contract had not ended. | A tender with no winner, a cancelled award, a failed building, a maker leaving the market (section 7). |
| A re-tender on schedule | The date, if the contract is not extended. | The buyer's own stated next date, and the buyer's past rhythm (below). |

On Saturday we measured two things: how good a clock the contract's stated length is, and whether one simple rule does better. Both use only fields that Viran's data set already has: buyer, title, category and date. Both were run on our first copy of TED, which starts in 2023. It has 3.3 million notices, and 1.2 million of them are tenders: the rest are awards or corrections. The bench uses a longer copy that starts in 2021, with 2.1 million tenders. Counts are as of 28 November, 16:00 UTC.

- **The contract's stated length.** If a tender says the contract runs 12 months, expect the next tender 12 months later, give or take 75 days. Result: the next tender fell inside that window in 10% of 61,216 cases in the years used to build the rule. In the year after, which the rule had not seen, it was 15% of 5,162. The placebo, the same window moved half a year away, catches 4 to 6%. So the stated length is real information, about three times the placebo, and still wrong more than eight times in ten. In France, Spain and Italy it is near zero, because one-year contracts there are routinely renewed.
- **Two years in a row means a third.** If a buyer has published a tender with the same title in two years running, about a year apart, expect a third one a year after the second. Result: 46.7% of 5,290 cases, and 47.3% of 8,638 on the following year, which the rule had not seen. The placebo, the same window moved half a year away, catches 22 to 28%. A buyer that has tendered a title only once tenders it again a year later in 3 to 4% of cases. Against its placebo, the rule works best for fuel and energy (50.5% against 5.2%), insurance (46.3% against 5.2%) and waste and cleaning (50.4% against 12.5%). It does not work for medical supplies (62.7% against 58.0%), because those buyers tender the same thing all year.

So the buyer's rhythm is a better clock than the stated contract length, outside medical supplies. For medical and laboratory equipment, which is bought once and kept for ten years or more, the traces of new demand in sections 3 to 6 are the ones that matter.

### Wave 3: what option periods do to the clock

Viran asked two things on the call. How much do renewals add? And how wide must the window be? An option period is a renewal that the contract already allows: "two years, plus one, plus one". On Saturday evening agents measured this in Finland and at four levels of American government.

- **Finland, every tender on the national portal.** 3,362 contracts from 2019 to 2022 that were tendered again. We call a prediction right when the new tender comes between 12 months before the predicted date and 3 months after it. For the 1,529 contracts with option periods, the stated end date alone is right 19.6% of the time. A cruder guess does better. Ignore the end date and say that every contract is tendered again 1,090 days after its last tender, the median gap in these data. That is right 27.6% of the time. The end date plus all option periods is right 52.6% of the time. Buyers use all their options in about seven cases out of ten (section 13 has the table).
- **United States, veterans' hospitals.** 194 tenders quote the number of the contract they replace. We tried three dates, with the same window as in Finland. The end of the first period, before any option: right for 17% of them (33). The final end date, with every option used: 52% (100). The current end date in the federal contract register, which the buyer moves forward each time it uses an option: 68% (132). The first end date is a median 892 days too early, about two and a half years.
- **United States, all federal agencies.** 1,062 contracts whose new tender quotes the old contract number. 52% of the new tenders (557) come between 365 days before the final end date and 90 days after it. A second count took 397 veterans' health contracts whose follow-on contract went to open tender. The new tender does not quote the old number there, so the agent matched the two with a matching rule of its own, not by number. 87% of the new tenders (344) fall in the same window around the final end date. Around the first end date only 15% (58) do.
- **United States, one state and one county.** Illinois public universities list 1,429 contracts with an end date. When a contract reached its final end with no renewal left, a new tender came in the window for 33% (283 of 847). As a comparison we moved every end date by two years, to a day when nothing ends. Then a tender came in the window for 7% (52 of 766). When a contract reached its first end date and renewals were left, a new tender came for 4% (25 of 657). That is below the comparison: at a first end date the buyer renews. Illinois buyers used 2,411 of 2,943 option periods. Montgomery County in Maryland shows the same pattern. At a final end date: 47% (167 of 352). With the end date moved by two years: 5% (8 of 174). At a first end date with renewals left: 5% (30 of 631).
- **United States, schools and libraries.** These buyers must file each year how many extensions a contract has left. When a contract expires with no extension left, 80% tender the next year (16,309 of 20,334). When it expires but can still be extended, 43% do. When the contract runs on and does not expire that year, 17% do (6,268 of 36,852). The 17% is the baseline.

Finland and the United States say the same thing: **the final end date is the clock.** An end date without its options points at the wrong year, by a median of two and a half to four years in the American registers. Two fields are worth collecting: the end date after every option, and the number of extensions left. As for the window, 365 days before the final end to 90 days after catches 52 to 87% of federal re-tenders. For state and county buyers 180 days before is enough: 260 of the 283 Illinois hits fall there.

Three limits, all from the Finnish count:

- **The clock is rough.** The final end date is the better clock, but re-tenders still spread around it. A window that catches 80% of them has to be about three and a half years wide. Counting the options puts the window in the right place. It does not make it any narrower. About three re-tenders in ten land within five months of the end date plus options. About three in ten come so early or so late that the contract's dates say nothing about them. The rest fall in between.
- **The clock covers few tenders.** Of 15,234 Finnish tenders for services and supplies in 2025 and 2026, 1,159 (7.6%) fell inside a window that an earlier contract predicted. For medical supplies it was 67 of 1,040.
- **Buyers change their name.** On 1 January 2023 Finland's hospital districts became new bodies with new company numbers. Following the old body to the new one raises the re-tenders found for medical supplies from 196 to 275, out of 1,020 contracts.

### The end date on the bench

A contract's end date is the first idea in Viran's brief. So the bench scored it as written, and then in tighter forms. The events are award notices on TED that state one clear end date.

| Rule | Tender followed | Random days | Verdict |
|---|---|---|---|
| As first written, for contracts with no option years: the same buyer tenders in the same product category, from 12 months before the end date to 3 months after | 71% (1,799 of 2,549) | 60% | Partial |
| The same, when contracts that say nothing about renewal are also in the sample | 70% (2,980 of 4,277) | 59% | Partial |
| The same, when contracts with option years are added as well. This is the widest setting of the same card | 60% (3,713 of 6,148) | 52% | Partial |
| Contracts with option years, counted from the first end date. Loose match: any tender in the same product category counts | 39% | 37% | Dead |
| Contracts with option years, counted from the last possible end date. The same loose match | 63% | 58% | Dead |
| Medical and laboratory categories only | 88% | 79% | Dead: these buyers tender in their category all year |
| Tightened: the contract cannot be renewed, and the new tender's title starts the same way. From 6 months before the end date to 2 months after | 32% (360 of 1,119). On the complete list of wave 4: 32% (19,522 of 60,453) | 21% | Passes the pass marks. Shown as partial: read by hand, only 10 of 20 hits were the same purchase |
| The same, and the new tender must carry the first 80 characters of the old title (wave 4) | 21% (12,625 of 60,453) | 12% | **Proven**. Read by hand, 15 of 20 hits were the same purchase. The document check passed 64% (153 of 240). A median 274 days |

Three things follow.

- **Matching on buyer and product category is too coarse.** Most buyers tender in the same category every year, so the end date adds little: 1.18 times the random days.
- **The same object near a stated end date is a rule to act on, when the title match is strict.** With a match on the start of the title it is 1.52 times the random days, and it held on later data (34% for the earlier awards, 28% for the later ones). But wave 4 read 20 of its hits by hand: 10 were the same purchase, 8 were a different purchase with a similar title, and 2 were unclear. With the first 80 characters of the title it is 1.78 times the random days, and that version is proven. Most of its hits are yearly supply contracts for medical goods in Poland, Bulgaria and Romania. For laboratory instruments it comes true in only 7% of cases. The knob is how far from the end date a tender may fall. For the 80-character version, from 4 months before to 1 month after: 18% (11,659 of 64,421), which is 2.2 times the random days. From 12 months before to 3 months after: 23% (13,215 of 56,455), which is 1.43 times.
- **Option years.** Section 17 has two rows about contracts with option years, and both are dead. That does not contradict the Finnish count earlier in this section, because the two use different matches. The dead rows use a loose match: any tender in the same product category counts. Matched that way, a contract with option years is followed about as often as a random day, whichever end date you count from. The Finnish count used a tight match: only the new tender for that one contract counts. With the tight match, the final end date (the first end date plus all option years) was right 52.6% of the time, the best of the three guesses. That is why we say the final end date is the clock.

The bench also scored the idea that service contracts come back every four years. It does not hold: 37% of 4,305 against 40% on random days. Dead.

## 10. Tuning: fewer false alarms, or fewer misses

A watch service can be wrong in two ways. A **false alarm** is a trace that no tender follows. A **miss** is a tender that came with no trace before it. Viran told the teams that misses are somewhat worse than false alarms, that too many false alarms are bad as well, and asked what to tune. This section is the answer.

### The four knobs

1. **Which traces you switch on.** Every kind of trace has a hit rate from the bench. Switch on only the kinds that were right six times in ten or more, and a medical supplier's list shrinks from 1,925 open predictions to 260. Both numbers are the live agent's count on 29 November 2026. Those kinds include Japan's draft specifications (90%), Taiwan's public review of tender documents, Zhejiang's purchase intentions and notices that state the date of the next tender. Switch on everything, and the list has 1,925. Its largest single source, Italy's programme lines with 605 rows, is right about one time in seven. The first setting has few false alarms and many misses. The second has the reverse.
2. **How long a prediction stays open.** A prediction that has not come true after 12 months may still come true in month 18. Keep Spain's grants open for two years and 58% get a tender, against 48% at 18 months (A3). For the Czech commission it is 68% at two years against 50% at one (B1). A longer window turns late tenders from false alarms into hits. The price is a vaguer date.
3. **How strict the match is.** An exact code never matches the wrong tender. A match on "same buyer, same kind of device" finds more tenders, and some of them are a different purchase.
4. **Which buyers, sizes and sectors you keep.** Inside one kind of trace, the hit rate differs a lot by who the buyer is and how large the project is.

### The knob for each main trace, with its measured numbers

| Trace | The knob | Setting for fewer false alarms | Setting for fewer misses |
|---|---|---|---|
| Italy, project code (A1) | The kind of project | Building works of EUR 5.4 million or more: 19% of 2,901, a median 202 days ahead, and the code comes first | Add codes for supplies: 3,804 more codes, and 21% of them get a tender. But for one in three of the supply codes that reach a tender, the tender was out first |
| Czechia, EU-funded projects (A4) | Who receives the money | Hospitals and universities: 17% of 877 | Every body on the list: 2% of 24,133 |
| Slovakia, project register (A6) | Size | EUR 1 million or more: 10% of 477 | All grants: 6% of 2,232 |
| United Kingdom, pipeline notices (A8) | The buyer | The central purchasing body: 61%, in our own count | All buyers: 14% of 5,210 |
| Japan, city budgets (B2) | How the budget is read | By hand: 89% of 27 devices | By script: 58%, and it can cover every city, so fewer tenders go unseen |
| Finland, county plans (B5) | How strict the match is | The tender names the same device: 50%, in our own reading | Likely matches also count: 83% |
| A tender with no winner (S1) | The sector | Medical and laboratory: 39%, in our own count | All sectors: 30% against 8% on random days |
| A court cancels an award (S5) | What the ruling orders | A new competition: 47.3% | All cancelled awards: 37.3% |
| A cancelled tender (section 8) | The stated reason | The whole tender failed, for one of the top three reasons: 40.6% | Any lot with no winner: 27.9% |
| Two years in a row (section 9) | The sector | Energy, insurance, waste: about 50% against 5 to 13% | All sectors: 47% against 22 to 28% |

Windows of time have no row in the table, because a window works differently. A wider window turns late tenders into hits, so more predictions come true. The price is a vaguer date, and a hit rate closer to what random days give. Three examples:

- The Czech device commission (B1): 41% have come true after nine months and 68% after two years.
- The buyer's stated next date (S2): 52% of the tenders come within 30 days of the stated date, which is 1.63 times the random days. 78% come within 270 days, which is 1.23 times.
- A contract's end date, same object (section 9): from 4 months before the end date to 1 month after, 18%, which is 2.2 times the random days. From 12 months before to 3 months after, 23%, which is 1.43 times.

### Where the misses are today

On the challenge's data set, 1,152 of 8,615 tenders had a prior notice or one of our flags. The other 7,463 had neither. So today the method says nothing about most tenders. The fastest way to cut misses is to add wide rules that need no register, such as "two years in a row", and accept their lower hit rate. The fastest way to cut false alarms is the first knob.

## 11. Proof: what we saw, what we predicted, what happened

Viran asked for proof in one pattern, on past public data: what you saw, what you predicted from it, and what happened. Every card above has one such case. Here are thirteen cases side by side: six medical ones and seven from other sectors. A few of them also appear on a card.

"What we predicted" is what the rule says on the day of the trace, before the outcome is known. These are tests on the past. Predictions about the future are in section 16.

| What we saw (date, link) | What we predicted | What happened (date, link) | Days |
|---|---|---|---|
| Spain, 14 July 2026: grant EQC2025-009177-P to the national cancer research centre, EUR 1,200,320, on the [final list](https://www.uma.es/media/files/Resoluci%C3%B3n_definitiva_EQC_2025.pdf) | A tender from the centre quoting the code, worth the grant without VAT | 15 September 2026: an electron microscope for EUR 992,000, [TED 634093-2026](https://ted.europa.eu/en/notice/-/detail/634093-2026) | 63 |
| Czechia, 31 December 2025: commission [opinion](https://web.archive.org/web/20260214/https://ppo.mzcr.cz/upload/files/jednani-12-prosince-2025-obnovy-22-stanovisko-pk-fakultni-nemocnice-olomouc-kapalinovy-chromatograf-s-hmotnostni-spektrometrii-6954e0da3007e.pdf) for a laboratory analyser at the university hospital in Olomouc | That hospital tenders that analyser within 12 months | 20 October 2026: the tender, [TED 726006-2026](https://ted.europa.eu/en/notice/-/detail/726006-2026) | 293 |
| Finland, 11 November 2024: a county's [investment plan](https://pirha.cloudnc.fi/download/noname/%7B2b144181-512b-4346-aba9-b54254394329%7D/58393) lists a radiotherapy machine under the name "Säde5" | A tender for that machine from that county | 20 January 2025: the tender, naming the same unit, [TED 39768-2025](https://ted.europa.eu/en/notice/-/detail/39768-2025) | 70 |
| Italy, 3 June 2024: project code [H84E24000080006](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/H84E24000080006) for two imaging systems at the university hospital in Sassari | A tender quoting the code | 8 October 2026: the tender, [TED 693051-2026](https://ted.europa.eu/en/notice/-/detail/693051-2026) | 857 |
| United Kingdom, 22 May 2025: [pipeline notice](https://www.find-tender.service.gov.uk/Notice/025124-2025) for X-ray theatres, GBP 600 million | A tender notice with the same identifier | 19 June 2025: the [tender notice](https://www.find-tender.service.gov.uk/Notice/033869-2025) | 28 |
| Greece, 18 December 2025: [purchase request](https://cerpp.eprocurement.gov.gr/khmdhs-opendata/request/attachment/25REQ018203780) for a digital X-ray system at the general hospital of Arta. For 54% of the requests that link to a tender (890 of 1,642), the tender was out on or before the day of the request. So the bench marks this trace dead (card A7). We keep the row as a warning. One pair can look good, as this one does with four months of warning, while the trace fails as a rule | A tender quoting the request number | 23 April 2026: the tender, [TED 280196-2026](https://ted.europa.eu/en/notice/-/detail/280196-2026) | 126 |
| Italy, school furniture, 12 February 2026: project code [C14D25002890007](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/C14D25002890007) for the town of Leverano | A tender quoting the code | 9 October 2026: furniture for a nursery and preschool, [TED 698049-2026](https://ted.europa.eu/en/notice/-/detail/698049-2026) | 239 |
| Poland, road building, 10 January 2023: the environmental [decision](https://www.gov.pl/web/gdos/decyzja-generalnego-dyrektora-ochrony-srodowiska-z-dnia-10-stycznia-2023-r-znak-doos-wdszoo-420782021kn25) for a stretch of the S12 expressway | A tender to build that stretch, quoting the decision | 24 June 2026: design and build of the stretch, quoting the decision number, [TED 430618-2026](https://ted.europa.eu/en/notice/-/detail/430618-2026) | 1,261 |
| Sweden, coach travel, 14 October 2025: a university's [purchase plan](https://web.archive.org/web/20251014194644/https://www.uu.se/kontakt-och-organisation/kontakta-universitetet/upphandling) lists "coach travel" for spring 2026 | A tender for coach travel from that university in 2026 | 28 September 2026: "coach travel with driver", [TED 665614-2026](https://ted.europa.eu/en/notice/-/detail/665614-2026) | 349 |
| Netherlands, energy, 6 December 2024: a university's [tender calendar](https://web.archive.org/web/20241206225829/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender) lists gas and electricity | A tender for gas and electricity in early 2025 | 26 February 2025: the tender, [TED 127602-2025](https://ted.europa.eu/en/notice/-/detail/127602-2025) | 82 |
| Finland, ferries, 8 April 2026: [court ruling](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao176-2026/) cancels a ferry award | A new tender for the same ferry service | 27 August 2026: the new tender, [TED 591119-2026](https://ted.europa.eu/en/notice/-/detail/591119-2026) | 141 |
| Greece, road upkeep, 21 September 2026: [funding decision](https://diavgeia.gov.gr/doc/6ΧΛΒ7ΛΗ-9ΚΜ) for project 5230408, snow and ice clearing on regional roads | A tender quoting the project number | 5 November 2026: the tender for the same project, [TED 771111-2026](https://ted.europa.eu/en/notice/-/detail/771111-2026) | 45 |
| Finland, building, 20 January 2025: [news report](https://yle.fi/a/7-10071035) that the historic market hall of Turku is sinking | A tender for temporary premises for the market hall | 21 August 2026: temporary modular premises for the market hall, [TED 580084-2026](https://ted.europa.eu/en/notice/-/detail/580084-2026) | 578 |

The audit opened both ends of the showcase pairs again on the live web. All thirteen hold. The Spanish one first carried the date of a news item and a lead of 151 days. It now counts from the date of the list we link to.

All 2,577 rows are in the file [proof_table.csv](proof_table.csv), with both dates and both links where we have them. A column says whether each row passes the link-and-date test of section 2 and, if it does not, why. Two more columns give the result of the document check.

### A list frozen a year ago, checked today (United States, wave 3)

The thirteen cases above were chosen after the outcome was known. This test was not. It works the way a watch service would. For eight American steps (section 14), an agent took every trace that was public on 28 November 2025 and had no tender yet. That is the list of open predictions as it stood on that day. Then it counted the tenders that came in the next 12 months, with the same matching rules as before. The freeze is simulated: the agent ran it on 28 November 2026 and used only records dated up to the freeze day. It fetched both ends live for all 236 tenders it counted: 207 that followed a trace, and 29 in the comparison groups.

| Step | Open on 28 November 2025 | A tender came within the year | Comparison group, same year |
|---|---|---|---|
| Veterans' health department: a notice seeks a designer for a numbered project | 999 | 128 | The reverse order, a building tender first and its designer notice after: 2 of 2,109 |
| Montgomery County, Maryland: a contract expires with no extension left | 162 | 38 | Contracts that can still be extended: 18 of 317 |
| Illinois universities: a contract's final end falls within the year | 30 | 6 | Contracts with renewals left: 4 of 70 |
| A Texas university system: the board names a project number | 25 | 11 | Project numbers named more than a year earlier: 2 of 21 |
| Georgia's university system: a line in the request for building money | 21 | 8 | Requests more than two years old: 0 of 35 |
| Madison: the council authorises the bid | 27 | 7 | The same title in the year before: 0 of 27 |
| San Diego County: the board authorises a tender | 13 | 5 | The same title in the year before: 0 of 13 |
| New York City's public hospitals: an application for a state permit | 17 | 4 | The same match before the application: 3 of 17 |

- **Seven of the eight steps beat their comparison group.** The clearest is the designer notice. Of 999 projects that had a designer notice on the freeze day, 128 got their building tender within the year. The comparison turns the order round. 2,109 projects had a building tender on the freeze day and no designer notice. Of those, 2 got a designer notice within the year. So the designer notice comes first almost every time, and that makes it a real early step.
- **The hospital permit does not.** It scored 4 of 17 against 3 of 17, a gap too small to count. Four of the 17 applications were for equipment, and none of those four got a tender. The permit has been counted in two other places, and they do not agree with this one. On past data it had worked: 22 of 62, against 9 of 62. On the bench, where wave 4 scored New York City's hospital permits over a longer period, it is proven: 23 of 67 (section 21). Only this forward year fails, and it is the smallest of the three counts. So the forward year does not confirm the permit, and it does not kill it.
- **The shares are lower than the long-run rates of section 14.** A list frozen on one day holds only the traces that are still open. The fast ones already have their tender. And the outcome gets 12 months, not three years.
- **A yearly list misses the fast steps.** In Madison, 30 of the year's 53 tenders had their council item after the freeze day, because the item comes about a month before the tender. The frozen list could not have held those 30. Such a step needs a daily watch.
- **The largest miss.** 304 of the year's 437 veterans' building projects had no earlier designer notice with the same number.

One case from the frozen list:

- *What we saw:* 21 October 2025: a [notice](https://sam.gov/opp/77c3bef72b15481fb2aed9d3c46517ed/view) seeks a designer for project 657-24-102JC at a veterans' hospital, "Prepare Site for New PET/CT". A PET/CT is a scanner used mostly in cancer care.
- *What it predicted:* A building tender with the same project number.
- *What happened:* 2 November 2026: the [building notice](https://sam.gov/opp/9a1baee2c76a4817ae09396bb9d376af/view) with that number. **377 days.**

This is our strongest test on later data. **1,447** predictions from the same steps are open today and on file. 974 are designer notices, and 120 of those name a medical room or machine. One example is project 558-22-155, "Replace MRI 1.5T", whose [designer notice](https://sam.gov/opp/cbde323ef04342e38ccb067cc82fd074/view) dates from 28 December 2023.

## 12. The test on the challenge's own data

Viran gave every team a data set of past tenders. We asked a simple question of it. For each tender, would one of our rules have fired before it?

![Each square is one of the 8,615 tenders in the data set. White came with a prior notice. Yellow is what our rules add.](fig/viran-data.png)

- The data set has **8,615** tenders, from every sector.
- **545** of them came with a prior notice, the buyer's own early announcement.
- Our rules flag **607** more, none of which had a prior notice. The median warning is **111 days**. For 454 of them it is at least 30 days.
- In medical and laboratory equipment, the sector Viran's clients sell into: 2,917 tenders, 136 with a prior notice, and **303** more flagged by our rules, a median **167 days** before the tender.

| Which kind of rule fired | Tenders, all sectors | Median warning | Tenders, medical and laboratory | Median warning |
|---|---|---|---|---|
| An exact code in a register (Route A) | 189 | 475 days | 108 | 504 days |
| A named plan or grant, same buyer and same thing (Route B) | 17 | 336 days | 16 | 316 days |
| The buyer's own failed tender, or a next date it stated (section 7) | 401 | 44 days | 179 | 52 days |
| Total | 607 | 111 days | 303 | 167 days |

Each tender is counted once, in the first row that flagged it.

Read the 607 with care. They split in two.

- **206** tenders, 2.4% of the data set, have a warning from an outside source: a register, a plan or a grant list (rows one and two of the table, 189 plus 17), a median 468 days ahead.
- **401** are flagged only by the buyer's own earlier tender. For 376 of the 401, the only flag is that the buyer's previous tender for the same thing ended with no winner. That warning is true and short: a median 40 days.

In medical and laboratory equipment 124 of the 303 come from an outside source, a median 494 days ahead. Our tag for "medical and laboratory" is loose: 103 of the 303 carry it because of a keyword alone, and a few of those are not medical.

**Wave 3 added rules that need no outside source.** They use only a buyer's own earlier notices on TED. Three examples follow. One: the buyer has tendered the same thing twice, a year apart. Two: the buyer's last tender states how long the contract runs. Three: the buyer tenders a building in parts, each under the same building name. With seven such rules the count of flagged tenders rises from 607 to between 749 and 1,168 of the 8,615, depending on how wide each rule is set. An eighth rule names only the buyer and the product category ("this hospital tenders imaging equipment every year"). It flags up to 4,489 tenders, and it does not say which device or which month. We count it apart for that reason. Counts as of 28 November, 17:17 UTC.

**Wave 4 ran the test again with every rule we now have**, and with a stricter count. A tender counts as flagged in two cases only: the trace and the tender print the same identifier, or the trace is an earlier notice that the buyer published for the same purchase. Of the 8,615 tenders, 678 (7.9%) had the buyer's own prior notice or market consultation. 652 more (7.6%) had another trace of ours before them, a median 183 days ahead. For 478 of the 652 the source shows the day the trace was published. For the other 174 we have only a register date, such as the day of approval. 2,445 tenders (28.4%) had only a looser trace, such as the same buyer and the same thing, and 4,840 (56.2%) had nothing. In medical and laboratory purchases, 270 of 2,574 tenders (10.5%) had such an exact trace and no notice from the buyer, a median 297 days ahead. This run tags "medical and laboratory" more narrowly than the first one (2,574 tenders against 2,917), and it finds more prior notices (678 against 545) because it also follows the buyer's own reference number. So its counts stand beside the first run's and do not replace them.

This test is about misses. It starts from the real tenders and asks how many we would have seen coming. The rest are misses. It says nothing about false alarms. For those, read the hit rates on the cards: a hit rate of 50% means that half the alarms are false.

## 13. Finland: one country, every trace, tested against every tender

We followed two countries from end to end: Finland here, and the United States in section 14.

Viran said that proof from one country is enough, and named Finland as a good place to start. So on Saturday evening an agent copied the whole Finnish national tender portal: 164,075 notices, from 2018 to 28 November 2026. The copy holds **95,465 tenders**. 70,305 of them are from 2021 or later, and 37,462 of those (53%) are small tenders that never reach TED.

Then seven kinds of trace were scored against every one of those tenders. The seven are the ones a script can score on that many tenders. Finnish traces that someone has to read, such as council minutes, are in the last table of this section. Counts are as of 28 November, 17:55 UTC. The audit has not re-opened them.

![Finland: seven kinds of trace from eleven sources, how early each is, and how often a tender follows.](fig/finland-chain.png)

### The seven traces, earliest first

The "Chance" column shows how often a tender came when there was no trace. For the court row it is appeals that the court dismissed. For the other rows it is the same buyer one year earlier or, where that could not be counted, a buyer that had no trace. The table does not mark which of the two a row uses, so read the Chance column as a rough yardstick. The verdicts in the last column are the Finland agent's own, measured on Finnish tenders only. The bench scored the two ideas in the last row on all of TED, with a looser match, and both beat their baselines: 65% against 40% for market consultations and 74% against 42% for prior notices (section 1). The document check later passed 18% and 36% of those hits (the block "Already in Viran's toolbox" at the top).

| Trace | How early (median) | A tender follows | Chance | Tenders since 2025 that had this trace before them (share or count) | The Finland agent's verdict |
|---|---|---|---|---|---|
| The old contract's end date plus its option periods | Not a timer (see "What this adds to an end date" below) | 18.4% (1,933 of 10,496) inside the window | 1.9% | 5.7% | Ranks buyers well. Poor as a timer |
| A grant or donation that the later tender names | 345 days | 7 of 53 | Exact match | 7 tenders | Works only when the money names the thing |
| The ministry's lists of funded sports buildings | 254 days (four-year plan), 164 days (yearly grants) | 29 of 88, and 37 of 104 | 9 of 88, and 6 of 104 | 31 tenders | Works, small |
| The Market Court cancels an award (card S5) | 117.5 days | 37.3% (110 of 295) within a year | 2.9% | 15 tenders | Works, small |
| The buyer's own tender calendar | 73.5 to 111 days | 24% to 44% (table below) | 1% to 4% | 2.6%. Medical supplies: 13.9% | Works. The best one for medical |
| A "planned purchase" entry on the portal | 96.5 days | 25.7% (238 of 925) | 3.4% | 1.1% | Works, thin |
| A market consultation or a prior notice | 86 days | 45.5% (3,969 of 8,730) within two years | 3.1% | 11.1% | Works. The strongest of the seven |

### All seven together

Take the 22,748 tenders first published since 1 January 2025. How many had at least one of the seven traces before them?

| Tenders since 2025 | Tenders | Had a trace first | Median earliest warning |
|---|---|---|---|
| All | 22,748 | 18.1% (4,111) | 194 days |
| Medical supplies and devices | 1,119 | 37.9% (424) | 194 days |
| Health and social services | 817 | 30.1% | 163.5 days |
| IT services | 1,135 | 29.6% | 169 days |
| Laboratory instruments | 455 | 9.5% | 182 days |
| Construction works | 6,633 | 6.5% | 80 days |

- The best single trace sees 11.1% of tenders. Together the seven see 18.1%, a median 194 days ahead.
- Medical is the best covered sector. Hospitals post prior notices, and their purchasing bodies keep calendars. Helsinki's university hospital had 112 of its 142 tenders on its own list first (79%).
- Laboratory instruments are the worst covered. Their buyers are universities, which rarely consult the market and keep no calendar.
- 81.9% of tenders had none of the seven. That is the room left for the traces that have to be read.

### What this adds to an end date

Viran already tracks contract end dates. The Finnish count says what they are worth. This table looks only at the 3,362 contracts that were tendered again, so its rates are higher than the 18.4% in the table above, which counts every contract. A date counts as right when the new tender comes between 12 months before it and 3 months after it.

| The date used | Right, all contracts | Right, contracts with option periods |
|---|---|---|
| The stated end date | 33.7% | 19.6% |
| The stated end date plus every option period | 48.8% | 52.6% |
| No date at all: the old tender plus 1,090 days, the median gap | 28.1% | 27.6% |

For a contract with options, the stated end date alone (19.6%) does worse than the third row, which uses no date at all (27.6%). Add the option periods and it is right every second time, for a contract that is tendered again at all. Buyers use every option in about seven cases out of ten.

Even then the date is not a timer. To catch 80% of the new tenders, the window around it has to be three and a half years wide. And the contract clock sees few tenders. Of the 15,234 tenders for services and supplies in 2025 and 2026, 7.6% fell inside a window that an earlier contract predicted (1,159). Among all tenders, building works included, the share is 5.7% (the table above). The date is still useful for choosing which buyers to watch: inside the window a tender follows about ten times as often as chance. Section 9 has the details.

### The buyer's own calendar

The table reads in two directions. "A tender follows" starts from the list: how many listed items got a tender within 180 days. The last column starts from the tenders: how many of the buyer's tenders had been on the list at any earlier time. Take Helsinki's hospital. Start from its list: 77 of the 321 listed items got a tender within 180 days. Start from its tenders: 112 of its 142 tenders had been on the list at some earlier time, however long before. The second count has no 180-day limit, which is why it is the higher one.

| Calendar | A tender follows | Chance | How early (median) | Share of the buyer's tenders that were listed first |
|---|---|---|---|---|
| Helsinki's university hospital: a monthly spreadsheet of tenders in preparation | 24% (77 of 321) within 180 days | 3 of 321 | 111 days | 79% (112 of 142) |
| The purchasing body of Tampere's university hospital | 44% (87 of 198) | 7 of 198 | 102 days | 46% (112 of 243) |
| One calendar shared by 30 buyers, mostly cities and regional purchasing bodies | 36% (810 of 2,256) | 4% | 73.5 days | 28% (1,687 of 5,985) |

The Helsinki spreadsheet prints the hospital's own tender number, and the later tender repeats it. That number does the job of a code: it ties the plan to the tender exactly. Old files do not stay online: we could recover only four. So anyone who uses the list should save every new file.

### Three smaller findings

- **A prior notice with a date gives the earliest likely day.** 5,349 notices state when the tender is planned. For one notice in three, the tender came within 30 days of that date. Only 68 came more than 30 days early, and 1,207 came more than 30 days late. The rest have no tender yet that we could match.
- **The court's own words sort its rulings.** When the ruling says the buyer must run a new competition, 47.3% do within a year (89 of 188). When it tells the buyer to score the same bids again, 17.2% do.
- **The portal gives corrected tenders a late date.** When a buyer corrects a tender, the portal's search list keeps only the corrected version. That is one tender in six, and its date is a median of 16 days after the first publication. Anyone who measures lead times on this portal should fetch the first version. We did.

### Two real examples

- **A calendar row.**
    - *What we saw:* 25 November 2025: the Helsinki hospital's [list of coming tenders](https://www.hus.fi/sites/default/files/2025-11/hus-hankinnat-tulevat-ja-valmistelussa-olevat-kilpailutukset_hus-nettisivut-24.11.2025.xlsx) shows tender number 424-2025, a machine that stains tissue samples for the laboratory.
    - *What it predicted:* A tender with that number within 180 days.
    - *What happened:* 24 March 2026: [the tender](https://www.hankintailmoitukset.fi/fi/public/procedure/29656/enotice/44494/). **119 days.**
- **An end date with options.**
    - *What we saw:* 19 August 2019: the same hospital's [tender for a system that records brain activity](https://www.hankintailmoitukset.fi/fi/public/procurement/22174/notice/26469/overview). The contract runs 24 months, with two option years.
    - *What it predicted:* The stated end date is 29 October 2021. With both options it is 29 October 2023, and the new tender should come in the year before that.
    - *What happened:* 26 August 2023: [the new tender](https://www.hankintailmoitukset.fi/fi/public/procurement/91941/notice/135127/overview). That is **64 days** before the end date with options, and 666 days after the stated end date.

### The dead ones, named

- **A research grant, matched by university and kind of instrument.** A tender turns up as often before the grant as after it: 10 of 18 before, 8 of 18 after (card B4). The tender rarely says where its money came from: 145 of 3,059 university tenders name a funder.
- **State housing grants.** The decision comes after the building is tendered: of 112 grants, 2 had a tender after the decision and 11 had one before it.
- **Grants for cycle paths.** 13 of 221 led to a tender that names the route. The work goes into yearly road contracts.
- **The legal maximum length of a framework contract, four years.** A framework is a contract that sets prices and suppliers first and lets the buyer order later. As a clock the four-year limit does worse than the end date plus options, because buyers set shorter terms. For Finland's 1,199 framework contracts the four-year limit was right 40.6% of the time, and the end date plus options about 52%.
- **A county's yearly purchase plan that lists product areas.** 8 to 17% lead to a matching tender. A calendar that lists working titles reaches 44%.
- **A supervisor orders a county to shorten its care queues.** Tenders follow no more often than in counties with no order.
- **The supplier of a running contract goes bankrupt.** In the Finland agent's count 45% tender again, against 62% in the comparison group, so by that count it is dead. The bench first had only 18 cases, too few to decide. In wave 4 it got 108 cases, and the rule is dead there too: a tender follows 1.05 times as often as on a random day.

### Finnish traces that have to be read

These come from our first two rounds. Each is one of the 60 rows in section 20. The figures are the bench's where the trace has a card.

| Trace in Finland | How early | How often right | Bench verdict |
|---|---|---|---|
| County device plans (B5) | 69 days | 13 of 13, against 71% on random days. All 13 were picked because they had a tender, so this is not a hit rate | Partial |
| Words spoken in council meetings (L1) | 33 days | 13 of 15, against 79% on random days | Dead as a rule. The single cases are real |
| Ground cleared, seen by satellite (K1) | 27 to 31 months | One hospital | Partial |
| A public building fails (S4) | 199.5 days | 10 of 11, against 48% on random days. Those were pairs already matched. From a complete list in wave 4: 34% (50 of 147) for schools and daycare, against 13% | Partial in its first form. Proven in wave 4 |
| A register of contracts that must end under a new law. A public buyer may buy from a company it part-owns without running a tender. Until 2026 any share was enough, however small. From 2026 a Finnish law asks that the buyer own at least 10% of the company. Contracts with companies below that share must end by 30 June 2027. The State Treasury lists each one, with what the buyer plans to do | 137 days | The register marks 291 services as "to be tendered". 63 of them (22%) have a tender so far | Partial |
| The buyer starts paying a tender consultant (open invoice data) | 2 to 7 months | 8% (6 of 79), 2.3 times the baseline | Partial, weak |

### Limits of this section

- Without a code, two notices are matched by rule: the same buyer, the same product category, and titles that share their rare words. Tested on 1,273 pairs that the portal itself links, the rule finds 79%. So every "a tender follows" rate here is a lower limit.
- The calendars' history comes from archived copies of the pages. A row that was listed and tendered between two copies is missing.
- 1,959 pairs from this section have both ends fetched on 28 November. They are in a file of their own and are not among the 2,577 rows of the proof table.
- Finland is also the largest country in the challenge's data set, with 1,239 tenders. Our rules from before wave 3 add 47 early warnings there, 18 of them among 267 medical and laboratory tenders. The seven traces above have not been run on that data set yet.

## 14. The United States, end to end

Viran named two countries to study in depth: Finland (section 13) and the United States. Our first try in the United States gave almost nothing. So on Saturday evening one agent followed the whole American chain, from the money to the tender. In the United States almost every step before a public tender is printed in an open register with a date. The agent took each step, tied it to the later tender, and measured the same four things each time: how early, how often right, against what comparison, and how many real tenders had the step first.

It measured 11 steps and kept **4,233** pairs. It fetched both ends of 4,228 of them live on 28 November. 515 pairs are about medical or laboratory equipment or services. Where a match needed reading, the agent read it, and no second reader checked. These steps have not been on the bench. So "works" in the table is the agent's own verdict, not the bench's "proven".

![The United States: the public steps before a tender, how early each is, and how often a tender follows. Ten of the eleven steps are shown. The eleventh is dead.](fig/us-chain.png)

### The chain in five lines

- **A number that the tender repeats works best.** Three steps have one. New York City's capital plan gives each project a number, a median 579 days before the tender. A Texas university system's board papers name a project number 174 days before. The veterans' health department prints its project number on the notice that hires the designer, 876 days before the building tender.
- **Where there is no number, a standard phrase in the council's papers works.** Some city councils vote to "advertise and receive bids" before the tender goes out. In Madison, 126 of 175 such items were followed by the tender. In the year before the item, 4 of 175 were.
- **The end date works only as the final end date.** This answers Viran's question about option years (section 9).
- **A list frozen a year ago held up.** Seven of eight steps beat their comparison group in the following 12 months (section 11).
- **The link that works best in Europe is dead here.** American buyers do not print the grant number in their tenders: 1 of 80,522 tenders does.

### Each step, measured the same way

Each row has a comparison. For most rows it is the same count for the year before the trace, when the trace cannot have helped. For some it is the same rule with the date moved.

| Step before the tender | How early (median) | How often a tender follows | Comparison | Real tenders that had the step first | The agent's verdict |
|---|---|---|---|---|---|
| The veterans' health department hires a designer. The later building tender repeats the project number | 876 days | 37% (212 of 571 designer notices from 2020 to 2022) | 416 projects have both notices. The building tender came second in 380 and first in 36 | 30% (162 of 539 building projects) | Works |
| A line in New York City's capital plan gives the project a number. Tenders come a median 341.5 days later than the plan says | 579 days | Counting only the project numbers whose tender is planned within 12 months: 4% of them (172 of 4,815), and 17% for the city's design and construction department (122 of 725) | Of 1,932 project numbers, 226 had a tender in the two years after. 124 had one in the two years before | 74% of that department's tenders (228 of 307), counting plan lines of any date | Works for the departments that print the number |
| A university board paper names the project number (a Texas university system) | 174 days | 47 of 85 | 5 of 85 in the year before | 117 of 123 tenders | Works. Georgia's university system repeats it: 79 of 124, against 2 of 124 |
| A council or county board item authorises the tender | Madison 32.5 days. San Diego County 140 days | Madison 72% (126 of 175). San Diego County 54% (46 of 85) | The year before: 4 of 175, and 6 of 85 | Madison 76% (174 of 228). San Diego County 89 of 2,431 | Works in these two. Dead where the council only votes on the winner |
| A contract reaches its final end, with no renewal left (Illinois universities, and Montgomery County in Maryland) | The final end date is known years ahead. The new tender comes a median 90 days before that date in Illinois, and 86 days before it in the county | Illinois 33% (283 of 847). The county 47% (167 of 352) | The end date moved by two years: 52 of 766, and 8 of 174 | Illinois 26% (206 of 797). The county 38% (301 of 786) | Works |
| A school or library contract runs out with no extension left | about 300 days | 80% (16,309 of 20,334) | 17% when nothing expires | 41% of 39,746 tenders | Works |
| A hospital applies for a state permit for equipment or building work (New York City's public hospitals) | 305.5 days | 22 of 62 within three years | 9 of 62 in the three years before | 21 of 38 clinical tenders | Works on past data, on a small count. Not confirmed by the frozen list (section 11) |
| A federal instrument grant to a university | 116 days | Illinois 15 of 66. Georgia 4 of 37. Texas 0 of 39 | Not built | 11 of 195 instrument notices in Illinois | Works in Illinois only |
| Voters approve a loan for named building projects (Texas) | about 3 years | 62 of 188 projects | 5 of 150 (see the note under the table) | 70 of 392 | Names the projects, not the date |
| The federal buyer's own early notice | 19 days | Does not apply | Does not apply | 8.4% of 310,045 tenders. Medical and laboratory: 11.0% | The official warning. Every step above is earlier |
| The tender of a grant holder quotes the federal grant number | Does not apply | 1 of 80,522 tenders | Does not apply | Does not apply | Dead |

A note on the row about the voters' loan in Texas. To see how often a project name matches a tender by chance, the agent ran the same search with the 150 projects of an older loan, from 2017. Those projects are old, so today's tenders should not be about them, and any match is chance. 5 of the 150 matched.

### Three cases

- **New York City, a bus corridor.**
    - *What we saw:* 14 January 2021: the capital plan lists [project HWK100SBC](https://data.cityofnewyork.us/resource/s7yh-frbm.json?pub_date=20210114&project_id=HWK100SBC), a bus corridor in Brooklyn, with its tender planned for January 2022.
    - *What it predicted:* A construction tender that quotes HWK100SBC, about a year after the planned month. In this plan, tenders come a median 341.5 days later than the plan says.
    - *What happened:* 1 March 2023: the [tender](https://a856-cityrecord.nyc.gov/RequestDetail/20230127114), with HWK100SBC in its title. **776 days.**
- **A Texas university system, a dentistry building.**
    - *What we saw:* 4 November 2022: the board's [agenda book](https://hub.tamus.edu/regents/wp-content/uploads/sites/28/2022/11/RegularAgendaBinderNov2022.pdf) is uploaded. It lists project 23-3400.
    - *What it predicted:* A tender numbered 23-3400.
    - *What happened:* 14 March 2023: [tender RFP-23-3400](https://www.txsmartbuy.gov/esbd/RFP-23-3400), the renovation of the dentistry building of the system's health science centre. **130 days.**
- **A veterans' hospital, a room for a radiotherapy machine.**
    - *What we saw:* 18 October 2023: a [notice](https://sam.gov/opp/f8bd443ae75e4ac59f422e43d4a21c32/view) seeks a designer for project 675-CSI-134, a room for a linear accelerator, which is a radiotherapy machine.
    - *What it predicted:* A building tender with the same project number. The machine is bought around the building work.
    - *What happened:* 14 July 2026: the [building notice](https://sam.gov/opp/5a4ff668942140878055cc674c34c850/view) for 675-CSI-134. **1,000 days.**

### Tuning

- **End date.** Use the final end date, not the first. For federal buyers, watch from 365 days before it to 90 days after. For state and county buyers, 180 days before is enough: 260 of the 283 Illinois hits fall there. Raise an alert only when no renewal is left.
- **Board and council papers.** First check when the body votes. If it votes before the tender is advertised, the paper is a trace. If it votes only on the winner, it is not.
- **Capital plan.** Use every line of the plan, not only the lines whose tender is planned within 12 months. Then 74% of the department's tenders had a plan line first. With only the lines planned within 12 months, 42% of its tenders had one.
- **Designer notice.** The notice that seeks a designer starts the clock. Keep the titles that name a room or a machine: 40 of the 380 pairs do.

### What the chain misses

- **Orders under contracts that already exist never become a tender.** 61 of 225 lines in one agency's forecast were such orders.
- **Replacing a machine with the same kind needs no permit.** In Kentucky, 0 of 5 tenders for imaging and radiotherapy machines had a permit first.
- **Private hospitals publish no tenders.** 95% of New York's permit applications come from them.
- **Many building projects have no designer notice.** 304 of the 437 veterans' building projects of the last year had none with the same number. The department had designed them itself, or under one design contract for several projects.

### Dead in the United States

- **The grant number.** 1 of 80,522 tenders quotes it. American buyers write "federally funded" and leave the number out.
- **Agency forecasts of planned purchases.** Four federal agencies publish one. Each matches earlier tenders as often as later ones. Our first try had counted 12% of 4,623 lines for one agency, with no comparison. Counted again both ways, 250 of 2,115 lines match a later tender and 197 match an earlier one. The matches are repeat purchases.
- **A vote on a loan, as a timer.** Buyers whose voters said yes tendered in 18 of 39 cases. Buyers with no vote at all tendered in 158 of 378. That is 46% against 42%.
- **A building named after a donor.** 6 of 72 matched a later tender and 4 an earlier one. Buildings get their name when they exist.
- **The first end date of a contract with option years.** In Illinois, 25 of 657 such dates were followed by a tender. That is below the comparison (section 9).

Each step has a twin elsewhere. Board papers and council items exist in Finland and the Nordic countries (section 4). Permits for heavy equipment exist in France, Germany and Japan. And everywhere a buyer hires the designer of a building before the builder.

### How the Finnish results carry

The same question, asked in other countries, found the same kinds of trace. Finland's county plans have a twin in Sweden's region plans (B6). Finland's research grants have twins in Spain (A3), Ireland (B8) and Canada (B10). In Finland and in Japan, a hospital's purchase first becomes public at the elected council. In Finland it is said aloud at the meeting (L1). In Japan it is written in the budget that the council votes on (B2). And where a country does have a code, Route A is exact and runs by script.

![Sixteen countries and the World Bank's borrowers, with the kind of trace that works in each.](fig/map.png)

In the map, CODE means Route A and YES means Route B. The map shows the state before wave 3. Weak at that point: Germany, France, Hungary and the United States. Wave 3 has since found working traces in Germany and the United States (sections 14 and 15).

## 15. Construction: the next sector

On the call, Viran named the sector that should come after medical: construction. It suits this method. A new public building is one decision that sets off a chain of purchases over several years, and each step is public. First the money is approved. Then a designer is hired. Then comes the tender for the building works. Last come the tenders for what goes inside: furniture, kitchens, IT, sports equipment, laboratory and medical devices. Builders call that last group the **fit-out**, and so do we.

On Saturday evening agents worked on this chain. The main result, from works tender to fit-out tender, is final as of 28 November, 19:05 UTC. The counts on money and designers are final as of 20:52 UTC. The other counts are as of 18:00 UTC. The audit has not re-opened any of them.

![The building clock: every public step of a new public building, in months before and after the tender for the building works.](fig/building-clock.png)

Month 0 in the picture is the first works tender that names the building. To its left are the public documents that come before it. To its right, in yellow, are the fit-out tenders.

The chapter in six lines:

- **Money and design come first.** In Norway a hospital's loan is in the state budget 36 months before its first equipment tender (10 of 10 hospitals). In Germany the planner for the medical technology is tendered 37 months before. The first subsection puts every step on one clock.
- **Traces stack.** A Finnish public building with one public trace gets a fit-out tender that names it within three years in 11% of cases. With five different traces it is 30%. By chance it would be 1 to 6%. The number of traces you ask for is the knob.
- **The works tender is the signal.** Of 15,910 named public buildings in Europe, 1,592 (10%) got a fit-out tender that names them within three years. Such a tender is 3.2 times as common after the works tender as before it. For furniture it is 7.9 times.
- **It works as a clock.** Furniture is tendered a median 18.7 months after the first works tender. Each later public step narrows the date.
- **The satellite lost to the paper trail as a timer.** A prediction made from the date of the works tender is off by 10.4 months on average. One made from the day a satellite saw the ground broken is off by 11.8 (156 buildings). The satellite is still good for a check that the building really started. In the building clock of this chapter it is the last step to check, and a cheap one: the papers come first, and the image confirms that works began. The first fit-out tender then follows a median 599 days later (221 sites, section 6).
- **There is a list to work from today.** 3,787 new buildings have had their first works tender since January 2024. 1,720 of them are inside their predicted furniture window now.

### One clock for one hospital

![One hospital, one clock: every public step of a new hospital building, left to right, with the warning it gave and how often a tender followed.](fig/hospital-clock.png)

Read the picture from left to right. It shows the steps of a new hospital building in order, from the day its money is approved to the day it opens. No single hospital gave all the numbers. Each step was measured in the country where it is public, so the countries differ from step to step. The steps in grey at the bottom are dead.

The first four steps are new. Late on Saturday (20:52 UTC) the agents that followed the money and the designers finished with 1,845 pairs in 23 countries, 893 of them for medical or laboratory equipment. These are the agents' own counts. They have not been on the bench.

| Step | The public trace | Where | How early | How often a tender followed |
|---|---|---|---|---|
| 1. Money | The hospital's loan enters the state budget | Norway | 36 months before the first equipment tender | 10 of 10 hospitals |
| 1. Money | The health ministry ranks hospitals for a grant and publishes the list | Poland | 8 months before the first equipment tender | 71 of 110 funded hospitals, none of them before the list. Of the 32 hospitals on the same list that got no money, 5 tendered |
| 1. Money | The Government lets the county borrow for the building | Finland | 8 months before the works tender | 23 of 44 buildings |
| 2. Planner hired | The hospital tenders a planner for its medical technology | Germany | 37 months before the first equipment tender | 11 of 46 planner tenders were followed by an equipment tender that names the building. A lower limit, because equipment below the EU threshold is not on TED. Matched by buyer alone it is dead on the bench (24% against 23%) |
| 3. Design | The architect is tendered | Finland | 14 months before the works tender | 35 of 72 |
| 3. Design | A design notice on TED names a hospital | 18 countries | 15 months before the works tender | 15 of 93 |
| 4. Permit | The energy certificate that a new building needs for its permit | Finland | 16 months before the fit-out tenders | 112 fit-out tenders came after the certificate, 20 before it |
| 5. Works tender | The tender for the works names the building | Europe, on TED | Month 0 | 10% (1,592 of 15,910 buildings) get a fit-out tender that names them within three years. That is 3.2 times the rate before the works tender |
| 6. Ground broken | Bare soil seen by satellite | Finland | A median 9.6 months after the works tender | 111 Finnish buildings. (The wide test in section 6 has 52 sites in more countries and finds about 13 months.) A check that the works began. As a timer it loses to the works tender (below) |
| 7. Frame up | A yearly air photo or a site camera | Finland, Norway | With the frame | 32 of 32 imaging tenders at 5 hospitals came after the frame was up |
| 8. Equipment | The tenders for medical devices | Europe, on TED | A median 13.9 months after the works tender | 279 buildings. Half come between 6.9 and 27.9 months |
| 9. Opening | The building opens | Finland | A median 25.9 months after the works tender | 17 buildings |

**Money is late for the builder and early for the equipment.** That is the main finding of the money agents. A loan or a grant is often made public when the building works are already tendered. The equipment is bought years later, so for a device supplier the same paper is early.

- **The step nobody watches is the planner, and it is a lead, not a rule.** A German hospital hires a specialist firm to plan its medical technology. The tender for that firm is filed as a service, so a device supplier who watches only product categories never sees it. The award notice names the firm that will write the specification. That notice came a median 144 days after the planner tender. The agents could date both the award notice and the first fit-out tender at 51 buildings, and at all 51 the award notice came first. For laboratories the planner tender comes 42 months before the first equipment tender, and for kitchens 34. The bench tested the same trace as a rule matched by buyer, and there it is dead: a hospital that hires a planner tenders medical equipment about as often as on a random day (24% against 23%, section 17). So the planner tender does not make a purchase more likely. It tells you which building, and who writes the specification.
- **The Polish list has a comparison group.** That is rare. The hospitals on the same ranking list that got no money are the baseline: 5 of 32 tendered equipment for the department, against 71 of 110 that were funded. That count was made by hand, outside the bench. Wave 4 then put the ministry's lists on the bench, and that card is rule 3 at the top of this report.
- **For the works tender, the Norwegian loan is a poor sign.** It came first 11 of 17 times. In the other 6 the works had already begun.

**Dead steps.**

- **Banks, city lenders and budgets as a sign of the works tender.** A bank's paper was public before the works tender for only 5 of 29 buildings. The project sheet of the European Investment Bank, the EU's own lender, comes a median 875 days after the works tender. For equipment the same sheet does come first: at 7 of 8 hospitals it was public before the first equipment tender, a median 13 months ahead. (At a large hospital the equipment tenders come years after the works tender.) Pairs of a bank loan and a tender are hard to show on the documents. The document check (section 2) passed 14 of 136 such pairs for the European Investment Bank and 39 of 108 for the Nordic Investment Bank. In the others the tender page does not name the project.
- **A design contest outside Finland.** 8 of 146 were followed by a works tender on TED.
- **The permit file, France.** 15 of 1,375 permits were followed by a fit-out tender that names the building.
- **Bavaria's yearly list of hospital buildings.** Until Saturday night it stood in the table above as a 28-month warning of the works tender. A fairer test took it out: a tender that names the project came after the list for 10 of 33 projects, and before it for 12 of 33 (section 4, wave 3). Designers are hired about two years before a project is listed: 44 of 53 design and planner tenders came before the list.

Three hospitals on the clock. We opened every tender below again on 28 November.

- **A children's hospital at Klinikum Nürnberg Süd, Germany.** Read this one as a single case. Its trace, the Bavarian list, is dead as a rule (see the dead steps above).
    - *What we saw:* 19 June 2019: the project is named in [Bavaria's yearly list of hospital buildings](https://www.verkuendung-bayern.de/baymbl/2019-228/).
    - *What the clock predicted:* A works tender 13 to 39 months later, and medical equipment 3 to 6.5 years later.
    - *What happened:* 30 May 2022: the first works tender, [TED 287807-2022](https://ted.europa.eu/en/notice/-/detail/287807-2022), **1,076 days** later (35 months). 3 February 2025: the tender for the operating and examination lights, [TED 72725-2025](https://ted.europa.eu/en/notice/-/detail/72725-2025), **2,056 days** after the list (5.6 years).
- **The emergency department of the county hospital in Września, Poland.**
    - *What we saw:* 19 September 2023: the hospital is on the funded part of the health ministry's [ranking list](https://www.gov.pl/attachment/ad7f2fed-db84-4645-90b9-e1f53430fbc2).
    - *What it predicted:* An equipment tender for that department within about 8 months.
    - *What happened:* 20 December 2023: the tender for X-ray equipment, [TED 773646-2023](https://ted.europa.eu/en/notice/-/detail/773646-2023), **92 days** later. Its title names the funded project. 23 February 2024: a works tender for the same department, [TED 112499-2024](https://ted.europa.eu/en/notice/-/detail/112499-2024), 157 days after the list.
- **The oncology centre in Gdynia, Poland.**
    - *What we saw:* 18 June 2024: the design of the extension is tendered, [TED 358909-2024](https://ted.europa.eu/en/notice/-/detail/358909-2024).
    - *What it predicted:* A works tender 269 to 673 days later.
    - *What happened:* 10 July 2025: the works tender, [TED 448693-2025](https://ted.europa.eu/en/notice/-/detail/448693-2025), **387 days** later. 20 March 2026: the first of five tenders for medical equipment, [TED 193233-2026](https://ted.europa.eu/en/notice/-/detail/193233-2026), **640 days** after the design tender.

### Traces stack: the more you see, the likelier the tender

A supplier's first question about any trace is: if I spot this, how likely is a tender? For a building, the answer depends on how many different traces it has left.

One agent built a table of 819 Finnish public buildings from 2018 to November 2026. For each building it holds the first date of every trace we could find: the energy certificate that a new building needs for its permit, the building permit, the recorded start of works, bare ground seen by satellite, an edit on the open map, and the earlier tenders that name the building (for demolition, design, project management or the works). Take a building whose permit became public in March 2020 and whose design tender came in June 2021. That is two kinds of trace. So this building is in two rows of the table below, each with its own starting day. Row 1 counts it from March 2020, the day of its first trace. Row 2 counts it again from June 2021, the day of its second kind of trace. The other rows work the same way. A building with four kinds of trace is in rows 1 to 4, and row 4 counts it from the day its fourth kind became public. A building with only one kind is in row 1 alone. For each row the agent asked two questions. Did a fit-out tender that names the building come in the three years after that day? And as a comparison, did one come in the three years before it? A starting day counts only if it is 28 November 2023 or earlier, so that three full years have passed since. 641 of the 819 buildings had their first trace by then, which is why the first row has 641.

| Kinds of trace seen, at least | Buildings | Fit-out tender in the 3 years after | In the 3 years before |
|---|---|---|---|
| 1 | 641 | 70 (11%) | 8 (1%) |
| 2 | 463 | 74 (16%) | 12 (3%) |
| 3 | 363 | 61 (17%) | 10 (3%) |
| 4 | 229 | 47 (21%) | 11 (5%) |
| 5 | 111 | 33 (30%) | 7 (6%) |
| 6 | 47 | 13 (28%) | 4 (9%) |

So the number of traces is the knob. Ask for one trace, and the list is long and nine alarms in ten are false. Ask for five, and the list is short and seven in ten are false. The true rates are higher than these: a purchase from a standing contract never names the building, so we cannot see it.

- **The best combination is an earlier tender for the same building, such as design or demolition, plus a physical sign.** A design tender that names the building, plus bare ground seen by satellite: 10 of 22 buildings got a fit-out tender (45%), against 1 in the three years before. A design tender plus a map edit: 9 of 20 (45%). A demolition tender plus a building permit: 8 of 20 (40%). Two register entries without a tender do not help: an energy certificate plus a permit gives 12% (28 of 225).
- **Counted from the tender side.** Hilma, Finland's tender portal, has 183 fit-out tenders from 2023 to 2026 that name a new or renovated school, day-care centre, hospital, health centre, campus or station. 122 of them (67%) had at least one trace that was public 90 days or more before. The agent read 22 of those by hand, and 18 were the same building, about four in five. Four in five of the 122 is about 100 tenders, and 100 of 183 is 55%. So the true share is nearer 55 to 60% than 67%.
- **Medical tenders are the hard ones.** 36 of the 183 fit-out tenders are medical, and only 15 of those 36 had a trace. A hospital names the department or the device in its tender, not the building.
- **What did not work.** We first counted from one fixed day for all buildings, instead of from the day each building's own trace appeared. Then old, finished buildings fill the list, and the result is nearly even: 38 buildings had their fit-out tender after the fixed day and 31 before it. So every figure above counts from each building's own day.
- **The list today.** 231 public buildings have two or more traces and no fit-out tender yet. 13 of them are medical or laboratory buildings.

Three buildings, each with a different first trace.

- **A new hospital building in Salo, Finland.**
    - *What we saw:* 24 April 2020: a [tender to demolish](https://www.hankintailmoitukset.fi/fi/public/procurement/34947/notice/44844/overview) the old building. 4 May 2022: the energy certificate of the new one. 15 May 2023: the start of works is recorded in the building register.
    - *What it predicted:* A first fit-out tender 171 to 500 days after the recorded start. That is the agent's window for this trace, and here it runs from 2 November 2023 to 26 September 2024.
    - *What happened:* 25 January 2024: the [tender for a nurse-call system](https://www.hankintailmoitukset.fi/fi/public/procedure/3789/enotice/4636/). **255 days** after the start, and 1,371 days after the demolition tender.
- **A new veterans' hospital in Tulsa, United States.**
    - *What we saw:* 5 September 2023: a filing with the aviation authority for a crane 76 metres high, named "Veterans Hospital In Tulsa". Tall cranes must be reported, and the [archive of filings](https://oeaaa.faa.gov/oeaaa/oe3a-external-api/downloadArchives.do?fname=Part77ASW2023List.gzip) is public.
    - *What it predicted:* Equipment tenders for the new hospital.
    - *What happened:* 7 March 2024: a [tender for ceiling lifts for patients](https://sam.gov/opp/e46fa46e92b142c3a02b828006ef430f/view) "for new Tulsa hospital". **184 days.** In the three years after the filing, 18 equipment tenders named Tulsa, against 2 in the three years before.
- **A radiotherapy building in Edinburgh, United Kingdom.**
    - *What we saw:* 15 July 2019: a hospital's [planning application](https://www.planit.org.uk/planapplic/Edinburgh/19/03375/FUL/) for a building to house a linear accelerator, the machine used for radiotherapy.
    - *What it predicted:* A purchase of that machine for this site.
    - *What happened:* 2 November 2021: an [open tender for a radiotherapy machine](https://www.find-tender.service.gov.uk/Notice/027461-2021). **841 days.** This case is the exception. Of 111 British planning applications that name a large device, 91 were followed by no tender that names the site. Those hospitals buy from standing contracts. As a rule, this trace is dead.

### N1. The works tender names the building

- **What it is.** A buyer tenders the construction of a building and names it in the title: a school, a hospital wing, a sports hall. Later the same buyer tenders the furniture or the equipment, and puts the same name in that title.
- **Where it is public.** TED and the national tender portals.
- **Real example.**
    - *What we saw:* 7 June 2024: a German town tenders the shell of a new sports hall at one of its schools, [TED 338208-2024](https://ted.europa.eu/en/notice/-/detail/338208-2024).
    - *What it predicted:* A tender for the hall's sports equipment 6.2 to 17.6 months later. That window comes from 18 sports halls tendered from 2018 to 2020.
    - *What happened:* 21 August 2025: the tender for the fixed sports equipment, [TED 545512-2025](https://ted.europa.eu/en/notice/-/detail/545512-2025). **440 days**, or 14.5 months.
- **How early.** The first fit-out tender comes a median of 428.5 days after the works tender, about 14 months. Half come between 185 and 702 days.
- **How often right.** 10%: 1,592 of 15,910 named buildings on TED got a fit-out tender that names them within three years. In Finland, with the national notices included, it is 12% (105 of 862 buildings, a median 422 days). These counts are the construction agent's own. The bench scored the Finnish buildings only: 12% (57 of the 458 buildings old enough to score), a median 340 days after the works tender. The rate is low because many buyers furnish from standing contracts and never tender per building (see "Where it does not work").
- **Baseline.** The same match, run on the three years before the works tender. Of 11,007 buildings where both periods can be counted, 348 had such a tender before and 1,110 after, which is 3.2 times as many. For furniture it is 531 after against 67 before, for kitchen equipment 187 against 28, and for sports equipment 89 against 10. In Finland it is 58 after against 11 before (481 buildings).
- **Tuning.** There are two knobs.
    - *How the building must be named.* Strict: the tender title must also say what kind of building it is. Then 6.7% of buildings get a match (1,069). Our setting: 10.0% (1,592). Wide: three things are loosened. A building counts even when its name is a common word. A tender counts even when it comes from another buyer. And a tender counts even when it names only the town. With common names allowed there are more buildings to look for, 23,404 instead of 15,910, and 16.1% of them get a match (3,773). But the extra matches are weak. The test is the baseline above: count the buildings with a matched tender in the three years after the works tender, and those with one in the three years before. If the works tender announces the fit-out, far more come after. For the matches found at our setting, 1,110 buildings have one after and 348 before, a ratio of 3.2. For the matches that only the wide setting finds, 1,427 buildings have one after and 1,018 before, a ratio of 1.4. A ratio near 1 means the works tender says little about them. Both counts use only buildings with three years of data on each side.
    - *Which buildings you predict for.* Look at a building six months after its first works tender, and count the works tenders it has had by then. With one so far, 6.3% get a fit-out tender that names them (413 of 6,524). With two to four, 17.0% (220 of 1,297). With five or more, 35.6% (211 of 593): these buyers tender trade by trade, and they tender the furniture too. If the same buyer has also tendered the fit-out of an earlier building, it is 40.8% (78 of 191). Where the first works tender asks for one general contractor, 6 of 441 buildings got a furniture tender that names them.
- **Tested on later years.** The windows were written using buildings tendered from 2018 to 2020 and scored on those tendered from 2021 to 2023. For school furniture the window was 11.6 to 24.8 months after the works tender. The window was drawn so that half of the earlier furniture tenders fell inside it. So on the later years it should again catch about half. It caught 95 of 191. The share of schools that got a furniture tender held too: 6.4% in both periods.
- **Tomorrow morning.** A watch list of 3,787 new buildings whose first works tender came since January 2024, each with its predicted furniture window. 1,720 are inside their window now. 258 of those are from buyers that tender trade by trade, the group with the highest hit rate.
- **How it was checked.** The agent stored 1,330 pairs of a works tender and a later fit-out tender, and fetched both ends of each again from the live portals on 28 November. It then drew 33 pairs at random and read them. 29 are plainly the same building, 3 are doubtful and 1 was wrong and was removed.
- **Verdict.** **Partial** on the bench. A window of three years is too long to compare with random days in six years of tenders, so the bench gives no baseline, and without one a rule cannot pass. Within 18 months it can compare: 8% against 4% on random days. The use of this trace is as a clock. It says when the fit-out tender comes. Whether it comes depends on how the buyer builds.
- **Open it.** [This rule in the Explorer](https://before-the-tender.fly.dev/explorer/?signal=ted-construction-chain-fit-out), with the documents of its real cases.

Two more cases, checked live on 28 November:

| What we saw | What we predicted | What happened |
|---|---|---|
| 29 April 2022: a German hospital tenders the lifts for its new cardiology centre, [TED 222960-2022](https://ted.europa.eu/en/notice/-/detail/222960-2022) | The first tender for medical devices that names the centre, 5.8 to 20.9 months later. The window comes from 54 hospitals tendered from 2018 to 2020 | 25 April 2023: ceiling supply units for the same centre, [TED 244286-2023](https://ted.europa.eu/en/notice/-/detail/244286-2023). **361 days**, or 11.9 months |
| 5 February 2021: a Finnish town tenders the building of a new school, [notice 63865 on Finland's tender portal](https://www.hankintailmoitukset.fi/fi/public/procurement/47121/notice/63865/overview) | The first furniture tender 10.9 to 21.6 months later. The window comes from 56 Finnish schools, this one among them | 7 May 2022: the first furnishing of the school is tendered, [notice 100254 on the same portal](https://www.hankintailmoitukset.fi/fi/public/procurement/70178/notice/100254/overview). **456 days**, or 15.0 months. In all the town published 15 tenders that name the school that year |

**Three more pairs**, from Saturday evening's research. Our audit did not re-open them, so we did. In each, the second tender repeats the name of the building.

| What we saw | What happened | Days |
|---|---|---|
| 14 February 2025: a hospital company in western Austria tenders heating and plumbing works for a new dialysis unit in Rankweil, [TED 100150-2025](https://ted.europa.eu/en/notice/-/detail/100150-2025) | 12 September 2025: the tender for the unit's furniture, [TED 598492-2025](https://ted.europa.eu/en/notice/-/detail/598492-2025) | 210 |
| 11 February 2022: the hospital company of Styria, Austria, tenders building works for a stroke unit at the university hospital in Graz, [TED 73109-2022](https://ted.europa.eu/en/notice/-/detail/73109-2022) | 19 June 2023: the tender for the stroke unit's fitted furniture, [TED 363087-2023](https://ted.europa.eu/en/notice/-/detail/363087-2023) | 493 |
| 23 March 2017: a Swiss federal university tenders the building works for a new laboratory building in Basel, [TED 109031-2017](https://ted.europa.eu/en/notice/-/detail/109031-2017) | 23 October 2018: the tender for that building's laboratory equipment, [TED 467034-2018](https://ted.europa.eu/en/notice/-/detail/467034-2018) | 579 |

### The clock, in months

Months from the first works tender to the first tender of each kind, on TED.

| What is tendered | Median | The middle half | Buildings |
|---|---|---|---|
| Kitchen equipment | 13.4 | 6.0 to 23.5 | 499 |
| Laboratory equipment | 13.5 | 4.6 to 21.9 | 314 |
| Medical devices | 13.9 | 6.9 to 27.9 | 279 |
| Sports equipment | 14.4 | 7.6 to 23.3 | 211 |
| Furniture | 18.7 | 10.6 to 27.2 | 1,239 |
| Signs | 19.3 | 8.8 to 31.8 | 107 |
| IT and audio-visual equipment | 19.4 | 9.7 to 33.0 | 392 |
| The move itself | 24.5 | 12.8 to 35.2 | 42 |

In Finland the furniture tender comes sooner: a median of 14.9 months (77 buildings).

The clock can be started from any later public step. In Germany and its neighbours the works are tendered trade by trade, so the tender for the roof is a public sign that the roof is going on. The table gives the months from each step to the first furniture tender, on TED. The error column is made like this: predict the furniture tender as the date of the step plus the median, then measure how far off that was on average.

| Public step | Median months to the furniture tender | The middle half | Error, months | Buildings |
|---|---|---|---|---|
| A design contest is held | 49.8 | 35.2 to 60.6 | 14.1 | 40 |
| The designer is tendered | 41.7 | 28.8 to 54.1 | 14.7 | 278 |
| A prior notice for the works | 21.9 | 9.8 to 32.1 | 12.3 | 136 |
| The first works tender | 18.7 | 10.6 to 27.2 | 10.6 | 1,239 |
| The works contract is awarded | 14.7 | 8.2 to 23.1 | 9.7 | 970 |
| The shell is tendered | 15.7 | 9.2 to 24.7 | 9.5 | 421 |
| The roof is tendered | 14.9 | 9.9 to 21.7 | 7.6 | 370 |
| Windows and facade are tendered | 14.3 | 8.8 to 20.7 | 7.7 | 429 |
| Interior finishing is tendered: floors, paint, joinery | 11.6 | 6.6 to 18.3 | 7.5 | 542 |

From the first works tender to the interior finishing, the error falls from 10.6 months to 7.5. Tender notices do not get sharper than that.

### Before the works tender: the money and the designers

These are counted in Finland. Each is public before the works tender, and each names the building. The same steps in other countries are in the clock table at the start of this chapter.

| Step | Months before the works tender (median) | A works tender follows |
|---|---|---|
| A study of what the building needs is tendered | 22 | 8 of 23 |
| A design contest is held | 16.5 | 14 of 21 |
| The architect is tendered | 14 | 35 of 72 |
| The city board approves the project plan | 8.6 | 35 of 210, against a baseline of 18 of 204. Weak |
| The Government lets the county borrow for the building | 8.3 | 23 of 44 |
| A prior notice or market talks for the works | 2.8 | Counted the other way: of 1,126 buildings with a works tender, 108 had such a notice first |

The Government row is new and nobody seems to read it. Since 2023 a Finnish county cannot borrow beyond its limit for a hospital, a health centre or a fire station unless the Government says yes. There are about 15 such decisions a year. The report attached to each one lists every building with its cost. The building's name is only inside that attachment, so a keyword alert on the list of decisions never sees it.

- *What we saw:* 14 November 2024: the Government raises the borrowing limit of Helsinki's hospital district. The [decision](https://valtioneuvosto.fi/paatokset/paatos?decisionId=2505) names the rebuilding of the operating department of one hospital.
- *What it predicted:* A works tender within a year, and the hospital's built-in equipment after that.
- *What happened:* 26 January 2025: [the works tender](https://www.hankintailmoitukset.fi/fi/public/procedure/13517/enotice/19664/), **73 days** later. 3 February 2026: [the tender for built-in hospital equipment](https://www.hankintailmoitukset.fi/fi/public/procedure/26542/enotice/39822/), **446 days** after the decision. One caveat: a prior notice for the works was out 48 days before the decision.

Two kinds of money decision are dead as early signs. A city's loan guarantee and the state's housing grant both come after the works tender. The guarantee was first in 1 of 11 cases and the housing grant in 0 of 7.

### Hospitals: the works tender is the clearest sign

Viran said on the call that for a new hospital the construction tender is a clearer sign than a satellite image. We agree, and our counts say so too (below, and section 6).

For medical devices the hospital's name alone is a weak match. On TED, 93 hospitals had a device tender naming them in the three years after the works tender and 46 in the three years before. A hospital campus buys devices all the time. So an agent read eleven large Finnish hospital projects by hand and kept only the tenders that carry the project's own name. The first equipment tender came a median of 437 days after the works tender (8 hospitals). The order was the same each time. Equipment that is built into the walls comes first: washers for instruments, pipe systems that carry samples through the building. Scanners come while the frame is going up. Loose furniture comes last, and at these large hospitals it came late: 30 to 53 months after the works tender, against a median 18.7 months for all buildings.

### The satellite lost to the paper trail as a timer

No picture in this chapter revealed a building that nobody had announced. Every building here was already named in a public document. (Section 6 describes the other use, a search for sites that have no notice yet.) So the question for a picture is narrower. Does it date the fit-out tender better than the documents do?

**For satellites the answer is no, with one exception that comes below.** The test used buildings that have a works tender, a ground-break dated from orbit, and a fit-out tender. For each building the agent predicted the day of the fit-out tender twice: once from the works tender, once from the ground-break. The table shows how far off each prediction was on average.

| Where | Buildings | Error from the works tender | Error from the ground-break seen from orbit |
|---|---|---|---|
| Europe (TED) | 156 | 10.4 months | 11.8 months |
| Germany alone | 107 | 9.6 months | 12.1 months |
| Finland | 44 | 7.6 months | 8.8 months |

Each comparison uses only the buildings that have both dates. So the works tender's own error changes a little from one comparison to the next.

A radar satellite gives a second date: the day a structure first stands on the plot. That date is no better either. A prediction from it is off by 10.3 months, and so is one from the works tender (133 buildings). One document does beat the works tender, and it is another tender: the one for interior finishing. From it the error is 7.5 months, against 9.0 from the works tender on the same 282 buildings.

Why the satellite loses: the ground is often broken long before anyone plans the furniture. The fit-out tender follows the buyer's purchasing calendar. The trade tenders show that calendar, and bare soil does not.

**What the satellite is still good for.**

- **A check that the building really started.** Take Finnish new buildings whose plot was still green on the day of the works tender. Where the satellite later saw the ground broken, 16 of 34 got a fit-out tender that we can find. Where it saw no ground-break, 4 of 26 did. The numbers are small, and the check was not run outside Finland.
- **A date where there is no paper trail.** A buyer that hires one general contractor publishes no trade tenders. After the works tender, the image is then the only date there is.
- **Imaging equipment.** A separate test on 58 Nordic and Baltic buildings compared the orbit date with the notice that awards the building contract. The orbit date was the better clock for imaging tenders, and for nothing else (section 6).

**The opening date is the best clock, but it is often known too late.** Furniture is tendered a median of 8.7 months before the building opens (40 Finnish buildings). Counted back from the opening date, the furniture tender is predicted to within 4.9 months on average. From the works tender it is 7.0 months, on the same buildings. But many opening dates only became public after the furniture tender. On the 14 buildings where the date was announced earlier, it did no better than the works tender.

Two more findings, on 7 buildings each. Buyers kept the opening dates they announced: the real opening came a median of 0.2 months later. The end date printed in the works contract was no guide: real openings came a median of 14 months after it.

### The stage clock: free air photos, read by a model

![One hospital in Helsinki, photographed from the air once a year. Under each photo: the stage a model read from it, the day the photo went public, and the tender that followed.](fig/stage-clock.png)

Some cities photograph their whole area from the air every year and publish the photos free. Helsinki does, at 5 centimetres per pixel. An agent gave each photo of a building site to a vision model, an AI model that looks at images. It asked the same fixed questions every time: are there cranes, is the roof closed, are the site cabins still there. The answer is a stage from 0 to 6: untouched, cleared, foundations, frame rising, roof closing, fit-out, in use. Counts are as of 28 November, 18:15 UTC. This result has not been on the bench.

- **The order of buying follows the building.** Equipment that is built into the walls was tendered while the site was still earth and frame (8 of 10 tenders). Imaging equipment, such as MRI and CT scanners, came once the frame was up (16 of 16). Loose medical devices came when the roof was closed and the cranes were gone (16 of 17). These counts are from 61 tenders that name one of 9 Helsinki buildings in their title. The 16 imaging tenders are for two hospitals among them.
- **Imaging never came before the frame.** At three more hospitals, one in Finland and two in Norway, public site cameras give a picture every month. They add 16 more imaging tenders, and all of those came with the frame complete as well. That makes 32 of 32, at 5 hospitals in 2 countries.
- **Tested as a rule.** The rule: when the newest public photo shows a frame, a closing roof or fit-out, a tender that names the building in its title follows within 12 months. It did in 11 of 15 cases. For an untouched plot it did in 1 of 19. For earth and foundations it did in 3 of 7.
- **How early.** The agent stored 82 pairs of a public, dated picture and a later tender for the same named building. 56 of them are for medical devices or instruments. They cover 19 buildings in Finland, Norway, the Netherlands and Denmark. For the yearly air photos the median is 144 days, counted from the day the photo went public.
- **The catch.** A photo goes public 2 to 9 months after the flight. Counted from that day, some photos come after the tender they should announce. At the hospital in the figure above, the photo of the rising frame went public nine days after the first tender for built-in equipment.
- **Crane warnings.** Pilots are warned about cranes near hospital helicopter pads, in free dated notices. They gave 12 pairs on 5 buildings, a median 344 days ahead. The notice also says until when the crane stays, which is the builder's own date for finishing the frame. In the one case we could check, in Lahti, that date was right to within three weeks, 16 months ahead.
- **Dead: street-level photos.** The building was really in view in 38 of 120 photos. And the largest source gives the day a photo was taken, not the day it went public. So no pair can be counted.
- **How it was checked.** As a check, the research agent looked at 90 of the photos itself and named the stage. It agreed with the vision model on 74. The model's usual mistake was to read the old building on a plot as a finished new one. Two rules repair most of that. Both use the order of the photos in time. If a plot looks finished before any work was seen on it, that is the old building. If a plot looks cleared and then untouched again, it is a storage yard. With them, 80 of 90 match. The rules were tuned on these same photos. On 16 photos of sites not seen before, 9 matched exactly and 13 within one stage. No person has reviewed the readings. One hospital has 30 of the 61 tenders. This is a pattern on a handful of hospitals, not a national figure.

Two cases from the past, and one prediction that is still open:

| What we saw | What we predicted | What happened |
|---|---|---|
| Bridge Hospital, Helsinki. A photo flown in May 2018 went public on 1 October 2018: the plot cleared, earthworks, no cranes | A tender that names the building within 12 months. At this early stage the rule is right 3 times in 7 | 3 June 2019: a tender for a CT and imaging suite, [TED 258352-2019](https://ted.europa.eu/en/notice/-/detail/258352-2019), 245 days later. 3 July 2019: built-in equipment, [TED 310044-2019](https://ted.europa.eu/en/notice/-/detail/310044-2019), 275 days later. By then the frame was up, but the photo that shows it went public only on 12 July 2019 |
| New Children's Hospital, Helsinki. A photo that went public on 27 October 2016: frame rising, two tower cranes | Built-in equipment and imaging within a year | 29 November 2016: operating tables, [TED 418898-2016](https://ted.europa.eu/en/notice/-/detail/418898-2016), 33 days later. 29 June 2017: two MRI scanners, [TED 246843-2017](https://ted.europa.eu/en/notice/-/detail/246843-2017), 245 days later |
| Laakso Joint Hospital, Helsinki, still being built. A photo flown in April 2026 went public on 16 October 2026: roof closing, one crane left | Imaging is next: a tender for MRI or CT that names the hospital, by 16 October 2027 | **Open.** No imaging tender names the hospital yet |

### Small papers that nobody in sales reads

| Trace | Where | What we counted |
|---|---|---|
| The energy certificate that a new building needs for its permit | Finland | Fit-out tenders follow a median of 496 days later: 112 after the certificate, 20 before it |
| A record of test drilling, named after the building | Norway | In 32 buildings the works tender came after the record, a median of 204 days later. In 36 it was already out |
| A filing with the aviation authority for a tall building or its crane | United States | 15 sites whose filing names the veterans' health department: 9 got a fit-out tender within four years after the filing, 1 in the four years before. A median of 417 days. The tenders are for medical devices |
| A notice in the national building register that building has started | Estonia | Fit-out tenders follow a median of 227 days later: 112 in the three years after the notice, 24 before it |
| A city or county founds a company to build one building or one network, such as a fibre network. The new company appears in the trade register | Finland | 257 such companies later became buyers. Their first tender came a median of 381 days after the company was registered |
| A volunteer draws the building site on an open map | Six Nordic and Baltic countries | 45 sites had a fit-out tender in the three years after the edit, against 16 in the three years before |
| A demolition tender names the building | Finland, Norway | A works tender for the same building followed. Finland: 37 of 228. Norway: 32 of 101 |

The agent that counted the stacked traces listed 76 ideas of this kind and gave each a verdict. (They are not the 100 ideas of the next subsection, which another agent tested.) Some of the dead ones:

- **The permit file, France.** Of 1,375 building permits, 15 were followed by a fit-out tender that names the building. For 200 hospital permits it was 3. Hospital groups there buy through a lead hospital.
- **A planning application that names a scanner, United Kingdom.** 111 applications: 6 open tenders after, 4 before, and 91 with nothing that names the site.
- **A Wikipedia article is created.** At 24 sites with a new article, the article came before the first works tender at 12. That is a coin flip. Another agent ran its own test on 33 Finnish buildings, and it is in the dead table of the 100 ideas below.
- **The register of aviation obstacles, Finland.** 23 cranes, none at a public building site. Cranes on ordinary sites are below the height that must be reported.
- **Permit announcements, Netherlands.** The works tender came first in 8 of 8 cases. Dutch towns hire the builder first, and the builder applies for the permit.

### 100 ideas for seeing a building before its tenders: 20 kept, 37 dead

This is the widest net of the weekend. One agent wrote down 100 ways to notice a public building, and the purchases behind it, before any tender. Then it tested 86 of them in one evening, each on real data. **20 were kept, 26 are partial and 37 are dead.** Three got no clear verdict, and 14 were not tested. The verdicts are the agent's own. Most counts are small, and none of these ideas has been on the bench. The agent also wrote 466 dated pairs of a trace and its tender into its file.

**The eight strongest of the 20 that were kept.**

| The idea | What was counted | How early | Compared with |
|---|---|---|---|
| **The mail journal, Norway.** Norway's public bodies publish a daily list of the letters they send and receive. A state building project gets its own folder for "user equipment" | 10 of 23 such projects tendered equipment that names the building | A median 560 days | 1 of 147 building projects with no such folder |
| **The noise decision, Helsinki.** Blasting and piling need a decision from the city, published with the address | All 764 decisions of 2018 to 2023. Of 12 hospitals, laboratories, state buildings and depots, 8 got an equipment tender that names them | A median 430 days | Equipment tenders for those buildings: 1 before the decision, 9 after. For schools it fails (4 of 28): they buy from city-wide contracts |
| **The candidates' questionnaire, Finland.** Before a local election the public broadcaster asks every candidate the same questions and publishes the answers. Some of the questions ask whether a named building should be built | Where 80% or more of the elected councillors said yes: 11 of 23 buildings were tendered within 19 months | A median 151 days after election night | 5 of the same 23 in the 19 months before. One election, and the questions were picked by hand |
| **Ruts in the road, Finland.** The road agency publishes how deep the ruts are on every 100 metres of road | Busy roads with ruts of 14 mm or more: 46% were paved the next summer (7,466 of 16,154 stretches) | 287 to 324 days from the measurement to the paving tender (6 pairs) | 1.7% for ruts under 10 mm. The day a measurement became public is not proven |
| **The grant names the instrument, Finland.** A research funder's grants for large equipment | 34 checked pairs of a grant and its tender | A median 331 days | Kept only with this match: the tender's own text names the instrument. Matched by product category, the same funder's grants are dead on the bench (card B4). Card B4 tests the same funder and also has 34 pairs. That is a coincidence: only 2 tenders are in both sets |
| **A region's case diary, Sweden.** One hospital region lists every case it opens | 43 of the region's 64 EU tenders (67%) had a diary case for the same thing first | A median 99 days | Only one region. Of its 205 diary cases titled "procurement", 19 led to a tender on the EU portal |
| **The shielded room, Norway.** A hospital asks the radiation regulator for consent to build a room for a scanner | 11 of 25 such requests were followed by a scanner tender | A median 459 days | Read by hand, not a full count. 6 of the 25 came after the tender |
| **A public building burns** | 12 fires with a later tender for the same building | A median 354 days | No hit rate: the cases were found from the tender side |

Three of them as cases.

- **A room for a PET scanner, Stavanger.**
    - *What we saw:* 3 December 2021: the university hospital asks the radiation regulator for consent to build rooms for a PET scanner, a large scanner that uses radioactive tracers. The request is in the [public mail journal](https://api.einnsyn.no/journalpost/jp_01j74zs2nee7ds77cj9rv8rakh).
    - *What it predicted:* A tender for a PET scanner in one to two years.
    - *What happened:* 11 February 2023: the [tender for a combined CT and PET scanner](https://www.doffin.no/notices/2023-658527) on Norway's tender portal. **435 days.**
- **Blasting at the Bridge Hospital, Helsinki.**
    - *What we saw:* 21 May 2018: the city's [noise decision](https://paatokset.hel.fi/fi/asia/hel-2017-012498?paatos=50abebdd-a6a7-4ab2-8341-104ed96668ab) for blasting and piling at the hospital site.
    - *What it predicted:* Equipment tenders for the hospital from about a year on.
    - *What happened:* 3 June 2019: the [tender for a trauma imaging suite](https://www.hankintailmoitukset.fi/fi/public/procurement/19863/notice/23310/overview). **378 days.** Tenders for fixed hospital equipment and furniture followed.
- **An X-ray instrument, University of Oulu.**
    - *What we saw:* 27 January 2025: a [grant of EUR 1,433,909](https://research.fi/en/results/funding/82606) to the university for an X-ray spectroscopy instrument.
    - *What it predicted:* A tender within a year, with the grant as its ceiling.
    - *What happened:* 15 November 2025: [the tender](https://www.hankintailmoitukset.fi/fi/public/procedure/22832/enotice/34073/), with a maximum sum of EUR 1,434,263. **292 days.**

**The dead ones.** All 37, because a dead idea saves the next person an evening.

| The idea | What the test showed |
|---|---|
| A forecast of school-age children for each town | No link. The towns with the highest forecast tendered a new school 32% of the time, the rest 35% |
| Growth in residents over 75, then care homes | No link |
| Child forecasts in Norway and Sweden | The forecast adds nothing over "big towns build more" |
| Child growth by postcode, then a daycare | 7 of 51 fast-growing postcodes against 45 of 459. Plain size predicts better |
| Births under the legal minimum, so the ward closes | 6 hospitals under the line, and 1 closed its ward. Too rare to measure |
| The lobby register | It reports twice a year, after the fact, by topic and not by project |
| Petitions by citizens for a school, a pool or a library | 29 could be tested. 15 had a matching tender in the two years after the petition, and 18 had one in the two years before it. Some had both |
| A ministry moves study places to a named town (Denmark) | No matching tender. The new courses moved into existing rooms |
| A defence treaty names the bases | 16 building notices in the two years before signing, 8 after |
| The anti-torture committee of the Council of Europe names a prison | The design tender came 73 days before the report |
| An ombudsman's inspection names an unfit building | 20 inspections, 4 later tenders, and each project was decided before the inspector wrote |
| A work-safety inspector orders a school or hospital to fix its rooms | About 10 orders, and no tender names those schools. The fixes are small jobs under standing contracts |
| A bad energy label on a public building | 4 of 158 buildings with the worst labels got a works tender within two years. Buildings with good labels did as often |
| The radiation regulator's list of permits | The permit comes when the machine is switched on. In the case checked that was 4.8 years after the tender |
| The end date of a noise permit | A noise decision has two dates. The day it is made works, and is in the table of kept ideas above. The day the permit ends does not: 5 of 15 equipment tenders came before it |
| Mail journals of Norwegian towns | Of 27 equipment tenders that name a building, 3 had an earlier journal line |
| Feeds of officials' decisions in Finland and Denmark | Online for only 2 to 5 weeks, and they record awards, not starts |
| A school is founded on paper before its furniture tender | Helsinki buys school furniture from city-wide contracts, so no tender names the school |
| Research centres of excellence need a laboratory | 515 funding decisions, about 5 real matches in 8 years |
| Public art is commissioned for a new building | The one case checked ran backwards: the art call came 355 days after the furniture tender |
| A contest to name the new building | 3 cases. One led by 54 days, two came too late |
| Green-building labels | The certificate is dated after the building is finished |
| A Wikipedia article is created for the building | A separate test from the one above. Of 33 buildings, the tender came first at 24. Articles are written when the building opens |
| Rooms appear in a booking catalogue | The archived copies start after the buildings opened |
| News from firms that rent site cabins | No release names a public site |
| Seismographs in other countries | Only the rail tunnel in Gothenburg shows up. Stockholm, Oslo, Bergen, Copenhagen and Tallinn do not |
| Hobby seismographs | The method needs about 11 sensors in one city. No Nordic city has more than 2 |
| Truck counts at a road counter next to a site | Trucks rose 1.9% beside a hospital site. Ordinary variation is 3.8% |
| Notices of giant loads on the road | They give the route and the size, not the cargo or the receiver. And a load on the road is already bought |
| Survey aircraft flying parallel lines | 201,744 aircraft tracks, 2 real surveys. The city had tendered the survey 124 days before the plane flew |
| A new phone mast at the site (Denmark) | The database has no publication date. At one hospital the first antenna came 11 months after it opened |
| Radio licences for cranes (Norway) | 779 licences, none tied to a site |
| GPS traces and other crowd data | Too few traces at the plot to tell it from a control plot |
| Dust at citizens' air sensors next to earthworks | 9 sensors in the Helsinki region, none within 1 km of a site |
| Records of protected flying squirrels and birds on a plot | Nearly all the records come from one city-wide survey in 2016 |
| Open electricity data: a new large consumer | No open series below the national level |
| New permits to quarry rock near a future road | 267 permits in the two years before the road tenders, 225 after. The contractor applies after winning |

**What the evening taught.**

- **Sensors do not find a project.** Three of the 26 partial ideas were physical signs. (The partial ideas have no table in this report.) They were blasts heard by the seismographs of the Helsinki region, dredging ships gathering in a harbour, and new door numbers on a hospital street. All three come after the builder has its contract. What they give is a firm date for the start of works, and the equipment tenders follow that date.
- **Paper that nobody reads does find purchases.** A mail journal, a region's case diary, a grant decision, a file of road measurements. The best traces of the evening are dull files in odd places.
- **Schools and daycares in large cities stay invisible.** Their furniture comes from city-wide contracts, so no tender names the building.

**Open predictions from this list**, to check later:

- The National Archives in Helsinki got a noise decision on 22 May 2026. We expect its first equipment or furniture tender between 18 February 2027 and 22 October 2028. 23 buildings are on this list.
- About 980 km of busy road were measured with ruts of 14 mm or more in 2026. We expect about half of it in the paving tender of mid-February 2027.
- 12 buildings were backed by 80% or more of their new council and have no tender yet. The council term runs to 2029.

### Where it does not work

- **Standing contracts.** Sweden, Denmark, Italy and the large Finnish cities furnish from contracts they already hold. There 1 to 3% of buildings get a tender that names them. In Germany, Austria, Czechia, Poland and Estonia it is 12 to 36%.
- **A project number shared by the tenders.** This is not Italy's project code from card A1. Some buyers print one number on every tender of a building project. We tried that number as the link between the works tender and the fit-out tender. It fails: fit-out tenders that carry the number are almost as common before the first works tender (42) as after it (49). The number seems to cover more than the one building. The building's name is the link that works.
- **The United States is slow.** Of 124 named federal buildings, 16 got a fit-out tender that names them, a median of 1,001 days after the first construction notice. That is twice as slow as Europe.
- **The clock says when, and not whether.** Every month count above comes from buildings that did get a fit-out tender.

- **One reported script error, not yet traced.** The agents that followed the money report an error in an earlier agent's script for the Finnish chain. The script joined two lists by a building identifier (not a project code in the sense of Route A). It read the first six characters of the identifier in one list and the first five in the other, so it could join the wrong buildings. The agents that followed the money did not use that script's numbers. We could not find the script before the deadline, so we cannot say which Finnish figures it touched. The Finnish figure from the bench (12%, 57 of 458, card N1) is computed by the bench's own program. The Finnish furniture median (14.9 months, 77 buildings) has not been run again.

### Medical first, construction next, then every sector

| Sector | Where it stands | Where to read it |
|---|---|---|
| Medical and laboratory equipment | Tested in depth: 16 countries and an audit | Sections 2 to 7 |
| Construction | First results after one evening. The clock held on later years. Not audited | This section |
| Every sector | The same two routes and the same bench. First results: cancelled tenders, all of Finland, road projects in Texas | Sections 8 and 13, and the wave 3 tables in sections 3 and 4 |

## 16. How a supplier uses it tomorrow morning

The traces run every day inside an agent we call Tender Watch. It is hosted on Maritime, the agent platform of this hackathon: <https://api.maritime.sh/a/076286a2-b813-43a5-add9-098b3b0bf173>. It keeps working with the laptop closed.

A morning with it looks like this.

1. **Ask what is due.** The agent lists the tenders it expects now, soonest first. The command "due" lists the predictions from proven kinds of trace whose tender is expected now: 2 rows today. "Due all" adds every row whose kind of trace is not dead.
2. **Read one row.** It names the buyer, the thing, the kind of trace that fired, how often that kind was right and on how many cases, and a link to the source. One row from "due all": a second CT scanner at a hospital in Opava, from an opinion of the Czech device commission. On the bench that kind of trace was followed by a tender in 50% of 456 cases, against 39% on random days.
3. **Open the source.** The trace usually says what the tender will ask for. On 29 pairs we listed every requirement the trace stated, such as the strength of a magnet, the number of units, the budget and the site. 77 of 82 came back in the tender (94%).
4. **Call the unit it names.** The register names the unit that will buy: the clinic in Czech opinions, the department in Spanish grant lists, the purchasing office in Greek requests. We store organisations and units, never persons.

What the agent holds:

- 5,276 open predictions across all sectors. The agent flags 1,925 of them as medical or laboratory purchases. 5,281 were registered, and five are closed. We checked the agent's first 12 matches by hand: three were right, and those predictions are closed. Two more were closed with no hit (the end of this section has the details).
- Each one carries its kind of trace, that kind's hit rate and sample size, and the source link.
- Every day it checks six portals for the predicted tenders: TED, Greece's central register, Japan's national register, Taiwan's portal, the UK's Find a Tender and the World Bank.
- The agent shows the bench's verdicts. Two of its kinds of trace are proven: Italy's purchase programme lines, with 2,110 predictions, and the United Kingdom's pipeline notices, with 14. Another 34 kinds are partial (2,282 predictions) and 3 are not scored (54). 14 kinds are dead (821 predictions). The agent keeps those for the record and hides them.
- Italy's project code is proven for building works only. The agent's open predictions from that code are not sorted into building works and supplies, so none of them counts as proven.
- One open prediction comes from the building clock in section 15 and is not in the agent's list: a tender for imaging equipment that names Laakso Joint Hospital in Helsinki, by 16 October 2027.

All predictions were registered on Saturday 28 November 2026. A tender that appears after that date is a **forward hit**: a prediction that came true after we wrote it down. Forward hits are counted apart from the tests on the past. At the first run after registration, at 14:45 UTC on 28 November, there were none yet. On Saturday evening a separate research agent checked the predictions against 20 live portals. It also found no forward hit: most of those portals publish nothing at weekends. It did report 12 predictions as matched. But those 12 tenders were published before the predictions were registered, so they are not forward hits. A person then read the 12. Three are correct matches, and those predictions are closed. Seven are wrong matches, and those predictions are open again. The last two are closed with no hit: for one the trace gave only a year, and for the other the notice is a contract given with no tender. So this agent's matches need the same audit as the proof table. The agent's page now shows 0 forward hits.

## 17. What failed

These stay on the list. A dead trace saves the next person the work. The bench marks 269 of its 1,633 rule variants dead. This section names 39 of them, all from the first 156 ideas, under four headings:

- 22 where the buyers tender anyway.
- 2 where the trace is not ahead of the tender.
- 1 where almost nothing follows.
- 14 that died later on Saturday.

That is 22 + 2 + 1 + 14 = 39. The verdict table in section 1 shows 44 dead among the first 156. The other 5 died after this section was written, on more data, and section 1 names them. After the 39 come the failures that the bench did not score or could not call. Wave 4's own dead ideas are in section 21.

### Dead because the buyers tender anyway

A tender follows the trace. It follows a random day just as often. Twenty-two ideas died this way. The table shows them in 20 rows, because the rows for the Danish foundation and for the planner hold two ideas each.

| Idea | A tender followed | The same buyers on random days |
|---|---|---|
| A foundation grant to a Finnish university, then a tender for laboratory equipment | 98% (64 of 65) | 98% |
| The same, for a Swedish foundation | 97% (29 of 30) | 97% |
| The same, for a Danish foundation. A second count looked for building tenders and found the same | 98% (124 of 126) | 98% |
| An EU research grant of EUR 1.5 million or more, then an instrument tender by the host | 82% (915 of 1,122) | 81% |
| A Finnish state research grant of EUR 300,000 or more | 97% (647 of 669) | 95% |
| A German university wins a research cluster | 96% (76 of 79) | 91% |
| A Finnish state grant for research equipment that names the kind of instrument (card B4) | 70% (30 of 43) | 68% |
| A dated donation of equipment to a public health service | 13 of 14 | 100% |
| A contract's end date, medical and laboratory categories | 88% (4,106 of 4,665) | 79% |
| A contract's end date, contracts with option years, counted from the first end date | 39% (894 of 2,311) | 37% |
| The same, counted from the last possible end date | 63% (107 of 169) | 58% |
| Four years after a tender for a service | 37% (1,607 of 4,305) | 40% |
| A cyber attack on a public body (card S3) | 12 of 14 | 73% |
| A council meeting says aloud that a tender is coming (card L1) | 13 of 15 | 79% |
| A supervisor orders a county to shorten its care queues | 25 of 26 | 70% |
| A buyer hires a planner for medical technology. A second count on hand-matched pairs found the same | 24% (65 of 273) | 23% |
| A notice that names a device and the year it was installed (row 45 in section 20) | 46% (248 of 535) | 42% |
| A French health agency permits a hospital to run a scanner | 19% (39 of 205) | 21% |
| Portugal lets a hospital commit spending over several years for a device | 47% (65 of 139) | 44% |
| The yearly tender plan of one Italian regional purchasing body | 39% (29 of 74) | 39% |

The first eight rows share one lesson. A large university or hospital tenders equipment in almost every window, so money that arrives without a code does not time anything. Money without a code was the second idea in Viran's brief: a donation or a grant. Matched only by who the buyer is, it is dead. Money does work as a trace in two cases: when it carries a code that the tender must quote (cards A3 to A6), and when the tender names the gift or the grant (section 13).

### Dead because the trace is not ahead

- **Greece, purchase requests (card A7).** 40% (156 of 390) were followed by a tender within 60 days, a median 5 days later. For 54% of the request numbers that appear in a tender (890 of 1,642), the tender was out on or before the day of the request.
- **Colombia, annual purchase plan lines (card A9).** 30% (20 of 66) were followed by a tender. But for 84% of these large equipment lines that are linked to a tender, the tender was already out on the day of our oldest copy of the plan. So we cannot show that the line came first.

### Dead because almost nothing follows

- **Hungary, the list of supported projects, matched by the code of the funding call and the name of the receiver.** 1% (18 of 1,680), which is no better than random days.

### Dead since 18:05 UTC

Fourteen more of the first 156 ideas died on the bench on Saturday evening. The agents of waves 3 and 4 added them to the bench before 21:24 UTC. "Random days" is the same buyers on random days.

Three notes before the table.

- Four rows of the table (Spain, Finland, Italy and Sweden) test the buyer's own file number for a purchase. They come from one experiment. A script went through each buyer's notices and looked for any reference number that two of them share. What it found were these file numbers. One of the two notices is the tender. For the idea to work, the other notice must come first. Too often it was the reverse: the tender came first. A file number is not a project code, but it is matched the same way, by the exact string. So these rows are judged by the which-came-first check of section 1 and not by random days.
- The university calendar row is the loose version of card B7. Here any tender from the university counts as a hit. In card B7 only the listed item counts, and that version scores 81% against 30%.
- The two Dutch rows show why a match by buyer and product group is weak. Matched that way, a market consultation passes the bench across the EU. For Dutch construction and IT buyers it adds nothing, because they tender so often.

| Idea | Tender followed | Random days | Why it is dead |
|---|---|---|---|
| A buyer hands a service to a company it owns. Does the buyer come back to the market for that service? | 27% (153 of 563) | 28% | No better than a random day |
| The same hand-over. Does the buyer's own company then tender for what it needs? | 74% (467 of 635) | 68% | These companies tender that often anyway |
| Finland: a law founds 21 regional health and care bodies. The new body's first own tender | 21 of 21 | 100% | Every one of them tenders within the window on any day |
| Finland: a regional health and care body takes over services on a date set by law. Its tender in each product group | 77% (241 of 315) | 78% | No better than a random day |
| Spain: a reference number of one fixed shape appears in a notice that is not a tender, then in a tender | 6% (18 of 312) | Not the test here | Not ahead. In 90% of the linked cases the tender was out on or before the day of the notice |
| Finland: the same test for another shape of reference number | 12% (16 of 138) | Not the test here | Not ahead, in 84% of the linked cases |
| Italy: the same test for another shape | 7% (293 of 4,391) | Not the test here | Not ahead, in 89% of the linked cases |
| Sweden: the same test for another shape | 20% (147 of 736) | Not the test here | Not ahead, in 75% of the linked cases |
| A university lists a purchase in its tender calendar | 43 of 43 | 100% | The universities tender within the window on any day. The median warning was 7 days |
| Spain: the national list of old scanners and radiotherapy machines to replace, by hospital | 19% (90 of 474) | 21% | No better than a random day |
| France: a hospital's permit for an imaging machine reaches its end date | 23% (858 of 3,676) | 22% | No better than a random day |
| France: a scanner in the national register turns seven years old | 33% (102 of 310) | 29% | The gap is too small to tell from chance |
| Netherlands: a market consultation on the national platform, construction only | 70% (469 of 669) | 68% | These buyers tender that often anyway |
| Netherlands: the same, for IT only | 43% (408 of 943) | 39% | The gap is too small to tell from chance |

### Failures the bench did not score, or could not call

- **Dates hidden inside tender document files.** They show when drafting began, and only become visible on tender day. Dead as a warning. Not a bench idea: there is nothing to see before the tender.
- **A script that searches for any "buys A, then tenders B" pattern.** It tested 42,526 such patterns. For medical and laboratory equipment, the only pattern that beat the placebo was the known one: a prior notice, then the tender. Dead, and useful. It showed that what a buyer has tendered before does not say when it will buy a piece of equipment. Repeat purchases such as fuel or insurance are another matter (section 9). For equipment, the timing comes from the money and from whoever must say yes. That is what Routes A and B read.
- **One hospital's old machine as a sign of other hospitals' purchases.** When one hospital says its scanner model has reached the end of service, do other owners of that model tender soon? In our count 12% did within a year, against 24% of owners of other models. On the bench it was 26% (13 of 50) against 31% on random days. That is too few cases for the bench to call it dead. We do not use it.
- **Building works of any kind as a sign of equipment tenders.** On the bench, a hospital's works tender was followed by an imaging tender from the same buyer in 31% of 6,155 cases, against 28% on random days. Similar hospitals with no works tender did so even more often, 47%. At the level of the buyer it says nothing about timing. A new, named building is a different case (section 15).
- **Product recalls.** 0 of 26 led to a replacement tender. Dead.
- **Supplier bankruptcy.** In our first count 45% were followed by a tender, and the comparison scored 62%. The bench first had 18 cases, too few to call. With 108 cases in wave 4 it is dead: 1.05 times the random days.
- **Reading the national portal instead of TED.** In seven countries the national notice is out 1 to 2 days before the TED notice. Too short to count as a warning.
- **Winners with unusually low bids.** The idea was that a contract won too cheaply fails and comes back as a new tender. It gave no warning we could measure.
- **Spain's nuclear safety records.** They appear 190 to 461 days after the tender. Dead.
- **American research instrument grants, first try.** 578 grants, no pairs. A second try on Saturday copied the whole purchasing portal of one state's universities and found 15 (section 14).
- **The EU's own portal of funded projects.** It has no code that tenders quote. The national registers do.
- **Korea's pre-tender notices and the device plans of Norway, Denmark and most Finnish counties.** Tested, nothing usable.

## 18. Limits

Section 2 lists what our audit corrected. These limits remain.

- Some trace dates are the date of an archived copy, so the real warning was longer than we state.
- Hit rates that only count tenders on TED understate the true rate. Purchases below the EU threshold go to national portals that we did not always read.
- Many traces were measured on medical and laboratory equipment only. We did not carry those rates over to other sectors. Each card says what it was measured on.
- Some cards have only one of the bench's two baselines. A card with no random-day baseline cannot pass. Each card says which it has. Traces that have not been on the bench carry the baseline their own agent built, or none.
- Where a pair is matched by reading (same buyer, same thing), some matches are wrong. In the audit's sample this is where most failures were. Exact-code pairs held.
- In some rows the "tender" end is an award notice, a direct award or a prior notice. At least 12 of the 80 sampled rows are like that.
- Some trace dates are not the day of publication. Examples: the day a funding period starts, or the day Italy creates a code, which is about 8 days before the register shows it.
- Where the bench, an earlier script count and the hand-checked pairs in the proof table disagree, the card gives the bench figure and names the others. Colombia had the largest gap: 104 days or more by script, and 21.5 days on the 16 hand-checked pairs. The bench then found that 84% of the linked plan lines were not ahead of their tender at all (card A9).
- Numbers counted backwards, starting from the tender, show that a trace exists. They do not show how often a trace leads to a tender. Each card says which way its number was counted.
- Nine rows of the proof table failed the second agent's check and are marked, among them three Czech tender dates that were 6 to 28 days off and five German rows that named the wrong buyer.
- Germany is thin for medical supplies. The Thüringen project number died on the bench, and budgets and council papers there rarely name the device.
- Predictions about the future have not had time to come true. The agent's 5,281 predictions were written down on 28 November 2026. How many of them get a tender can only be counted later.

## 19. Who did the work

Everything here was built during the hackathon weekend. The team directed AI coding agents (Claude Code) that did the research, the scraping of public sources, the measurements and the first drafts of this report and its figures. Each kind of trace was one agent's task and ends in a script and a result file with a verdict.

The rules themselves are plain. No AI model decides how sure a prediction is. Each rule's hit rate is a count.

How the AI's work was checked:

- A second agent that did not see the first one's work re-opened the tenders (section 1).
- A third agent attacked the headline claims and re-opened both ends of 80 random pairs (section 2).
- The pictures of documents and satellite images in this report are real captures, not drawings.

The data: the tender data set that Viran provided, our own copy of TED (3.3 million notices from January 2023 to November 2026), and the public registers named on each card. We used no personal data. Buyers appear as organisations and units.

## 20. The first test list: all 60 rows

The 60 rows are 59 kinds of trace that we tested before the bench existed, and one row for the tool (row 56). The rows keep the order of our first list: roughly, the ones we called proven first and the ones we called dead last. The letters in brackets point to the card.

- **Pairs** is the number of rows the trace has in the proof table. The proof table only holds pairs for which we stored both links.
- **Days early** is a median. **How often right** is the share of traces that a tender followed. For a trace with a card, both are the bench figures on the card. For the others they are our own counts from before the bench, and the last column gives the bench's figure where it has one.
- **Our verdict before the bench** is the one we held on Saturday evening, just before the bench existed.
- **Bench verdict** is the one this report uses. A figure such as "33% against 28%" is the bench's hit rate against the same buyers on random days.

Six things to know:

- A row that holds several traces is proven only if every one of them is. Row 16 was proven for two places and dead for a third, so it counts as partial.
- The bench's ideas are not these rows. A row is one research assignment and can hold several bench ideas, and most bench ideas were added later. So the bench's count (section 1) cannot be read off this table.
- Of the 14 rows we called proven, the bench keeps three (8, 10 and 14) and part of a fourth (row 1, for building works). It lowers nine: eight to partial (2, 3, 4, 6, 7, 11, 12 and 13) and one to dead (9). Row 15 tests what a trace says, not when the tender comes, so it has not been on the bench.
- The usual reason for a lower verdict: the bench asks whether the same buyers would have tendered anyway. Our earlier counts often had no such baseline (section 1).
- Two rows repeat a trace that another row covers. Row 23 is an earlier, cruder measurement of row 3. Row 18 tested grant numbers across the EU, and its Spanish part is the same list as row 2.
- Row 5 was lowered twice. We first called it proven. Then our own wider count in wave 3 made us lower it to partial. For row 5 the column "Our verdict before the bench" shows partial, the second of these verdicts. The bench then marked it dead (card B4).

| # | The trace, in plain words | Where | Pairs | Days early | How often right | Our verdict before the bench | Bench verdict |
|---|---|---|---|---|---|---|---|
| 1 | Italy's project code (A1) | Italy | 50 | 58 for supplies; 202 for large building works | Supplies 21% (785 of 3,804). Large building works 19% (562 of 2,901). Services 8% (1,777 of 21,262) | Proven | Proven for building works. Partial for supplies and services |
| 2 | Spain's research equipment grant lists (A3) | Spain | 71 | 340 | 58% (125 of 217) for the 2021 list | Proven | Partial: one list, so nothing later to test it on |
| 3 | Czech device commission opinions, measured with a baseline (B1) | Czechia | 21 | 132.5 | 50% (226 of 456), against 39% on random days | Proven | Partial |
| 4 | City hospital budgets (B2) | Japan | 25 | 118 | 58% (14 of 24), against 11% at similar operators | Proven | Partial |
| 5 | Research equipment grants (B4) | Finland | 13 | 230.5 | 70% (30 of 43), against 68% on random days | Partial. Proven until wave 3 (card B4) | **DEAD** |
| 6 | County device plans (B5) | Finland | 16 | 69 | 13 of 13, against 71% on random days | Proven | Partial |
| 7 | Region purchase plans (B6) | Sweden; nothing usable in Norway, Denmark or most Finnish counties (the Finnish plans that work are row 6) | 65 | 110 to 246 | Skåne 64% against 43%. Västra Götaland 61% against 48%. Halland 48% against 33% | Proven | Partial |
| 8 | Pipeline notices (A8) | United Kingdom; Australia partial | 24 | 142; 181 for medical and laboratory | 14% (739 of 5,210). Medical and laboratory 18% (57 of 324) | Proven | Proven |
| 9 | Purchase requests in the central register (A7) | Greece | 14 | 5 | 40% (156 of 390). 54% of the request numbers that appear in a tender (890 of 1,642) are not ahead of it | Proven | **DEAD** |
| 10 | Lines in buyers' purchase programmes (A2) | Italy; Poland partial | 30 | 152 | 15% (295 of 1,984) | Proven | Proven |
| 11 | Monthly list of EU-funded projects (A4) | Czechia; Hungary partial | 95 | 93 | 17% (153 of 877) for hospitals and universities | Proven | Partial. The Hungarian part is dead: 1% (18 of 1,680) |
| 12 | World Bank procurement plan lines (A11) | World Bank borrowers | 32 | 70 | 6% (21 of 360) | Proven | Partial |
| 13 | EU-fund project numbers on selection lists (A5) | Poland | 18 | 186.5 | 5% (48 of 931) | Proven | Partial |
| 14 | The buyer states when its next tender comes (S2) | EU | 413 | 357 | 66% (549 of 835), against 41% on random days | Proven for medical equipment; elsewhere it barely beats its placebo | Proven, when only notices that name a date, month, quarter, season or year are counted. The document check passed 47% of its hits. Partial if every notice with the field filled in is counted (71% against 63%) |
| 15 | The requirements written in a trace, compared with those in the tender. This tests what a trace says, not when the tender comes | 5 countries | 29 | Does not apply | 77 of 82 requirements came back | Proven | Not on the bench |
| 16 | Notices that East Asian buyers publish before the tender: public review of tender documents (A10); purchase intentions (B9) | Taiwan, Zhejiang; Korea dead | 229 | Taiwan 17.5; Zhejiang 57 | Taiwan 82% (102 of 125). Zhejiang 68% (1,270 of 1,859), against 52% | Proven for Taiwan and Zhejiang, dead for Korea; the row counts as partial | Partial for both. Korea was not scored |
| 17 | Draft specifications (B3) | Japan | 302 | 76 | 90% (91 of 101) | Proven for Japan. The row also holds a second trace, instrument grants in the United States, which gave no pairs. So the row counts as partial | Partial in its first form. Proven in the stricter form of wave 4 (card B3) |
| 18 | Research grants, then tenders quoting the grant number | Spain, EU | 41 | 247 | Spain's 2024 round 19% (60 of 315). EU-wide grants 1.2% (61 of 4,930) | The Spanish part is proven (row 2); the row counts as partial | Partial |
| 19 | National registers of EU-funded projects (A6, A7) | Slovakia, Greece; the EU's own portal is dead | 19 | Slovakia 199 | Slovakia 7.5% (125 of 1,666); 10% for grants of EUR 1 million or more | Partial; close to proven in Slovakia and Greece | Partial |
| 20 | Annual purchase plan lines (A9) | Colombia; no dated plans in Paraguay and others | 16 | None that we can show | 30% (20 of 66). 84% of the linked lines are not ahead of their tender | Proven for Colombia; the row counts as partial | **DEAD** |
| 21 | National awards for research facilities (B8) | Ireland, Czechia | 29 | About 100 | Ireland 9 of 15 facilities | Proven for Ireland and Czechia on small samples, so the row counts as partial | Not on the bench |
| 22 | Research equipment decisions (B10) | Canada, Québec | 14 | 101 | 89% (41 of 46) for decisions that name an instrument; 23% (56 of 248) for all | Partial; small sample | Dead since wave 4. With the whole register loaded: 91% (42 of 46) against 86% on random days |
| 23 | Czech device commission opinions, first measurement | Czechia | 20 | 294.5 | 6 of the 10 latest opinions | Partial; replaced by row 3 | Partial. The same trace as row 3 |
| 24 | Buyers' own tender calendars (B7) | Netherlands, Sweden | 119 | 103 | 81% (21 of 26) at one Dutch university, against 30%. One Swedish university: 32% against 36% | Proven for the calendars. The row also holds a second idea that failed: that a tender shows on the national portal long before it shows on TED. So the row counts as partial | Partial |
| 25 | Purchase plans | Vietnam, Brazil | 26 | 5 | Vietnam 78% (69 of 89) | Proven for Vietnam, with only days of warning; the row counts as partial | Partial |
| 26 | New research clusters, then instrument tenders quoting the cluster number | Germany | 36 | 445.5 | 24% of 70 clusters within 11 months | Partial | Partial: too few cases to score |
| 27 | Approved grants for large research instruments | Germany | 160 | 185 | Not measured; 160 pairs | Partial | Partial: 33% (76 of 230), against 28% |
| 28 | A state ministry hands over a grant for a named large hospital device | Germany, Austria | 17 | 496.5 | 9 of 10 large devices; 0 of 5 small items | Partial | Partial: 4 of 5 |
| 29 | A buyer hires a planner for medical technology | Germany | 62 | 1530.5 | 53% against 49%: almost no difference | Partial; no use | **DEAD**: 24% (65 of 273), against 23% |
| 30 | National research equipment programme lists | France | 20 | 1009.5 | Not measured; 20 pairs | Partial | Partial: 0.5% (2 of 392) |
| 31 | Health agency permits for a new scanner | France | 20 | 246 | 13% followed by the hospital's own tender | Partial | **DEAD**: 19% (39 of 205), against 21% |
| 32 | Letters from the radiation safety regulator that mention a planned project | France; Spain dead | 6 | 173.5 | About 1 in 3 (5 of 15) | Partial; France in a minority of cases, Spain dead | Partial: 0 of 43, against 3% on random days. Too little on either side to call it dead |
| 33 | Research grants that name an instrument | United Kingdom | 16 | 74 | Not measured; 16 pairs | Partial | Partial: 26% (32 of 123) |
| 34 | A dated donation to a public health service | Spain, Portugal | 26 | 282 | Not measured; 26 pairs | Partial | **DEAD**: 13 of 14, against 100% |
| 35 | A national programme that lists its partner hospitals | Romania, Spain | 15 | 197.5 | Not measured; 15 pairs | Partial | Partial |
| 36 | A published opening date for a new hospital or laboratory building | Nordic countries, Germany | 44 | 339 | Not measured; 43 tenders at 12 buildings | Partial | Partial |
| 37 | A tender to design or build a new hospital or laboratory | EU | 25 | 157 | 49 buildings linked to 57 equipment tenders | Partial | Partial: 24% against 15% for notices of a new building. 31% against 28% for a hospital works tender, then imaging |
| 38 | Ground cleared, seen by satellite (K1) | Finland and four neighbours | 19 | 27 to 31 months, one hospital | One hospital checked | Partial | Partial: two cases |
| 39 | Words spoken in streamed council meetings (L1) | Finland | 11 | 33 | 13 of 15, against 79% on random days | Partial | **Dead** on the bench in this first, Finland-only form. The wide run in 8 countries is rule 5: 68% (32 of 47) against 0.8%, measured outside the bench. The document check passed 150 of its 267 pairs (56%), each with a sound clip |
| 40 | A tender that ends with no winner (S1) | EU | 24 | 29 | 30% (119 of 395), against 8% on random days | Partial; beats its baseline, short lead | Partial |
| 41 | A public building fails (S4) | Finland | 13 | 199.5 | 10 of 11, against 48% on random days | Partial | Partial in its first form. Proven in wave 4 from a complete list: 34% (50 of 147), against 13% (section 21) |
| 42 | A court cancels an award (S5) | Finland | 26 | 62 | 56% (35 of 62) within 240 days, against 47%. A stricter count on all rulings: 37.3% against 2.9% (card S5) | Partial | Partial |
| 43 | A maker leaves a product line | EU | 13 | 579.5 | 3.0 times the comparison in one case; no rise in three others | Partial | Partial: 4 of 14 |
| 44 | A maker's end-of-support date | EU | 45 | Does not apply | Of all known owners of the product, 6% tendered. 30 buyers quote the end-of-support date in a tender published a median 839 days before that date | Partial | Partial |
| 45 | A notice that names a device and the year it was installed | EU | 6 | 140.5 | Not measured; 6 pairs | Partial | **DEAD**: 46% (248 of 535), against 42% |
| 46 | A tender that states the end-of-service date of a machine; product recalls | EU | 8 | 216 | Recalls: 0 of 26, dead | Partial | Partial |
| 47 | Tenders that quote an earlier dated document, such as a permit | EU | 11 | 330 | 1.9% of tenders quote one | Partial | Partial |
| 48 | A buyer starts paying a tender consultant | Finland | 18 | 180 | 8%, 2.3 times the baseline | Partial | Partial: 0 of 67, against 0% on random days. Nothing on either side, so the bench cannot call it dead |
| 49 | Job adverts that say equipment "will be procured" | Sweden | 12 | None: the adverts came a median 72.5 days after the tender | 3 of 5 | Partial; no use | Partial: 4 of 5, against 80% |
| 50 | A register of contracts that must end under a new law. Until now a public buyer could buy from a company it part-owns without running a tender, however small its share. A Finnish law of 2026 sets a floor: the buyer must own at least 10% of the company, or else run a tender. The old contracts must end by 30 June 2027 | Finland | 16 | 137 | 63 of 291 services marked "to be tendered" have a tender so far | Partial | Partial |
| 51 | A court ruling or the sale of a company ends a buyer's right to buy from that company without running a tender. The buyer must then tender | Finland | 17 | 140 | Not measured; 17 pairs | Partial | Partial |
| 52 | A listed company announces that a public buyer is ending its contract | Finland, Sweden | 12 | 622 | 1 of 2 | Partial | Partial |
| 53 | The supplier of a running contract goes bankrupt | Finland, Norway | 9 | 56 | 45% against 62%: worse than the comparison | Partial; no use | Dead since wave 4: 1.05 times the random days, on 108 cases |
| 54 | A supervisor orders a county to shorten its care queues | Finland | 9 | 209 | No better than counties with no order | Partial; no use | **DEAD**: 25 of 26, against 70% |
| 55 | Federal agency purchase forecasts | United States | 44 | 204 | 12% of 4,623; 9% for instruments | Partial | Partial: 0.4% |
| 56 | Our local copy of TED (a tool, with one demonstration on it) | EU | 12 | Does not apply | Not a trace | Tool | A tool |
| 57 | A cyber attack on a public body (S3) | EU | 27 | Does not apply | 14 of 16 tendered IT in the year before the attack, 13 of 16 in the year after: no rise | Dead | **DEAD**: 12 of 14, against 73% |
| 58 | Creation dates hidden inside tender document files | EU | 14 | None. The files were created a median 147.5 days before the tender, but nobody outside can see them until tender day | No warning: visible only on tender day | Dead | Not on the bench |
| 59 | A script that searches for any "buys A, then tenders B" pattern | EU | 13 | 152 on its 13 example pairs | 42,526 patterns; for medical equipment only the prior notice beats the placebo | Dead | Not on the bench |
| 60 | One hospital's end-of-service statement predicts other owners of the same model | EU | 11 | 168 | 12% against 24%: worse than the comparison | Dead | Partial: 26% (13 of 50), against 31%. Too few to call dead |

Besides these 60, nine single cases of other kinds are in the proof table, such as a loan from the European Investment Bank followed by a tender. They are too few to count as a tested trace. Thüringen (card A12) was added after the list of 60 was closed, so it has a card and no row.

## 21. Wave 4: wider and deeper

Wave 4 ran from Saturday evening into the night. 24 research groups of agents took the ideas that had worked to more countries and sectors, tested new ones, and built complete tender lists where the bench had none. Every figure below is a bench card unless the row says otherwise. The rows below were read from the groups' reports at 23:39 UTC on 28 November, when five of the groups were final. The total at the top of the report is from 00:58 UTC on 29 November, so it counts some ideas that have no row here. Our audit (section 2) has not checked wave 4. The groups did a check of their own: for each card the bench called proven, an agent read about 20 of its matched pairs. Where the pairs did not hold, the card is shown as partial here and in the Explorer.

Each row links to the Explorer, which opens the rule, its matched pairs and the two source documents with the matching passage marked.

### Codes (Route A)

| What was tested | Result | Open it |
|---|---|---|
| **A code atlas.** Every project or grant code we could find that a register publishes and a tender later quotes | 91 kinds of code in 43 countries. On the bench: 15 proven, 42 partial, 1 dead, and 33 not scored because the register has no usable date or the bench has no tender list for the country | [The Explorer](https://before-the-tender.fly.dev/explorer/) |
| Proven codes with a warning of 90 days or more | Brazil's federal grant agreements: 66%, a median 289 days. Italy's recovery-plan codes of the university ministry: 55% (42 of 76), 357 days. Greece's public investment codes: 36% (497 of 1,385), 117 days. (Section 3 matched these same codes against a different list of tenders. So its numbers differ: 487, and a median of 50 days.) Road projects in Indiana, United States: 33% (653 of 1,971), 497 days. Peru's investment codes: 29% (13,379 of 46,525), 247 days. Greece's funding codes: 23% (1,437 of 6,218), 160 days. Spain's health research equipment grants: 21% (26 of 126), 283 days | |
| Lowered after a hand read | Guatemala's investment codes, for two reasons. The warning is a median of only 33 days. And the card chose its projects with hindsight. It used a fact that nobody can know on the day a code is created: how many budget years the project will stay in the register. So the card's rate is not one a supplier would see. Colombia's science board: 26 of its 27 first hits are purchase records of universities, not open tenders | |
| **Development banks.** The bank gives a project a number years before anything is bought, and files every tender notice under it | World Bank: after the board approves a project, a first tender follows within two years for 50% (933 of 1,861), a median 403 days later. A line for goods in the borrower's purchase plan, open bidding: 40% (2,321 of 5,794), 54 days. Medical and laboratory lines of that kind: 31% (201 of 647), 47 days, **proven**. (Card A11 in section 3 counts every medical plan line, whatever the buying method, and stays partial at 6%.) The same works at the Inter-American Development Bank, the European Bank for Reconstruction and Development and the Asian Development Bank | [Medical plan lines](https://before-the-tender.fly.dev/explorer/?signal=w4df-wbplan-medlab-goods-rfb) |
| Dead | The European Investment Bank inside the EU: its borrowers tender as often on random days (68% against 64%). The Council of Europe Development Bank: 85% against 89% | |

### Who must say yes (Route B)

| What was tested | Result | Open it |
|---|---|---|
| **Lists of funded medical devices.** A ministry publishes which hospital gets money for which device | **Proven** where the hospital runs the tender itself and no central body buys for it. Romania, recovery-plan lists: 33% (61 of 184) tendered within a year, a median 188 days later. Of 95 hospitals on the unfunded reserve list, 2 did. Poland, recovery-plan lists: 37% (185 of 494), against 12% at similar hospitals, 98 days. Portugal, lists of heavy equipment to replace: 73% (82 of 112), 170 days. Czechia, EU-funded hospital projects: 48 of 55 quoted the project number in a tender, a median 269.5 days later | [Romania](https://before-the-tender.fly.dev/explorer/?signal=w4-device-lists-ro-pnrr-health-list-org), [Poland](https://before-the-tender.fly.dev/explorer/?signal=w4-device-lists-pl-kpo-org), [Portugal](https://before-the-tender.fly.dev/explorer/?signal=w4-asset-age-pt-prr-heavy-equipment-list) |
| **The age of a device, a vehicle or a building** | **Dead** as a date. "N years after the last purchase" was scored on 24 cards, and a tender followed between 0.67 and 1.15 times as often as on random days. The end of a warranty: the same. Age tells who will buy, not when | |
| **Budget lines that name the item** | Japan, hospital budgets that name the device: 49% (37 of 75), against 7% on random days, a median 105 days. **Proven**, and all 37 hits were read by hand. Two Norwegian cards and one from the United Kingdom passed and were lowered | [Japan](https://before-the-tender.fly.dev/explorer/?signal=jp-hospital-budget-lines-wide) |
| **Written decisions.** A council or a board decides to buy, and the decision is in a public register | England, councils' forward plans of key decisions: 18% (132 of 738), against 3.6% on random days, a median 112 days. France, a council decides to launch a purchase: 20% (81 of 413) against 4%, 31 days. Germany, a council paper authorises a tender: 26% (57 of 220) against 12%, 58 days. All three **proven**. Six more passed and were lowered after a hand read | [England](https://before-the-tender.fly.dev/explorer/?signal=w4dt-uk-forward-plan-procure) |
| **United States: permits, votes and grants** | 43 rules scored: 19 proven, 22 partial, 2 dead. Massachusetts invites a school into a feasibility study, and the district then seeks a designer: 93% (133 of 143), against 3.5% on random days, 70 days. A Massachusetts town votes to borrow for a named building: 46% (197 of 433) against 9.1%, 231 days. After a lost vote: 8 of 45. Medical: a New York City public hospital files for a permit for a named unit or machine, and a tender that names it follows for 34% (23 of 67), against 8.0%, 240 days | [New York hospitals](https://before-the-tender.fly.dev/explorer/?signal=w4us-ny-con-application-hh), [Massachusetts votes](https://before-the-tender.fly.dev/explorer/?signal=w4us-ma-debt-exclusion-construction) |
| Dead in the United States | A line in a capital plan by itself: in Virginia 6.7% were advertised within a year, and three in four project numbers were already in a notice before the plan. Loan approvals that come after the bids are in | |
| **Purchase plans outside Europe** | China, a buyer's notice of intent in two provinces: 56% (12,357 of 21,947) and 55% (3,982 of 7,289), against 9.0% and 7.9% on random days, a median 55 days. Japan, the order forecast for building works: 58% (1,366 of 2,336) against 0.5%, 50 days. Australia, a plan line whose reference the tender quotes: 28% (292 of 1,029), 113 days. All **proven**. Chile matched by product family is dead: 54% against 51% | |
| **Purchase plans in Europe** (still running) | Poland, medical and laboratory lines in the first version of a buyer's yearly plan: 45% (1,899 of 4,176) are followed within 240 days by a tender that quotes the line, a median 84 days later. **Proven** | [Poland](https://before-the-tender.fly.dev/explorer/?signal=pl-plan-first-lines-medlab) |
| **A law sets a deadline** | No rule is proven. Buyers are late: the wave of tenders peaks after the deadline. France's deadline for sorting food waste was 1 January 2024. 5.5% of the waste authorities tendered in the year before it and 10.6% in the year after | |

### The buyer's own early notices (already in Viran's toolbox)

| What was tested | Result | Open it |
|---|---|---|
| **A prior notice that states the planned tender date** | 41% (12,523 of 30,213) were followed by a tender with the same title start within 90 days of that date, against 4.3% on random days. A median 36 days. Medical: 41% (1,286 of 3,166). Laboratory: 38% (336 of 893). **Proven** | [All sectors](https://before-the-tender.fly.dev/explorer/?signal=w4-exhaust-pin-planned-date-all-same-object) |
| **The buyer names the day, month or quarter of its next tender** | 57% (9,720 of 17,162) against 35% on random days, a median 378 days. **Proven**. For medical buyers it is proven only when the new tender has the same title start: 43% (967 of 2,244) against 28%, 383 days | [Medical](https://before-the-tender.fly.dev/explorer/?signal=w4-exhaust-bt95-month-or-quarter-sector-medical-same-object) |
| **Market dialogue on national portals** | Norway: 39% (911 of 2,325) against 8.3%, a median 107 days. Medical and laboratory there: 52% (160 of 309). Denmark: 48% (347 of 724) against 6.7%, 75 days. Scotland: 45% against 7.1%. Sweden: 42% against 5.9%. The Netherlands: 24% against 5.0%, 145 days. All **proven** when the tender must be for the same thing | [Norway](https://before-the-tender.fly.dev/explorer/?signal=w4-exhaust-mkt-no-doffin-dialogue) |
| Dead | The author named in the file properties of tender documents (29,557 Dutch notices). The idea: when a new outside adviser's name appears at a buyer, another tender follows. It did in 63% of cases, against 71% on random days | |
| A finding across this group | On the national portals tested here, the loose match (same buyer, same product field) was never better than partial. The EU-wide card for market consultations uses that loose match and passes the bench narrowly, at 1.62 times against a pass mark of 1.5. The document check then passed only 18% of its hits. That is why the top of this report shows the market consultation as partial. The notice it shows as proven is the prior notice matched by title | |
| **Complete tender lists** for cards that had none | 20 lists, 8.6 million rows. The finding: with a complete list, the high hit rates of "same buyer, same kind of thing" rules turned out to be mostly what these buyers do anyway. Two kinds of match held up: an identifier printed at both ends, and the same buyer plus three rare words of the title | |

### Failed, cancelled and forced tenders (rule 2)

| What was tested | Result | Open it |
|---|---|---|
| **Every failed tender on TED** | Of 42,504 tenders in which no lot at all got a winner, 31.9% (13,541) got a new tender within a year, against 5.8% after a tender that was awarded. A median 28 days. Read by hand, 38 of 40 pairs were the same purchase. That is the count of the research run: whole tenders, from January 2024 to November 2025, with a one-year window. The bench did not repeat that count. It scored two rules of its own, on a longer period and with a 180-day window. A single lot with no winner: 24% (36,536 of 151,057 lots), at a median 20 days. A cancelled tender, meaning a whole notice that ended with no winner: 29% (25,283 of 86,504), at 25 days. Both stay **partial**, because the warning is under 30 days | |
| Where the warning is longer | When nobody bid: a median 39 days. In Spain 51 days, in Croatia 68 | |
| **An earlier sign on national portals** | Latvia publishes the record of the bid opening. A tender opened with no bidder comes back within 180 days in 66% of cases, and the record is public a median 13 days before the no-winner notice | |
| **A review body strikes down the tender documents** | Czechia: 54% (36 of 67) published the tender again, against 14% on random days, a median 70 days later. Spain, three regional tribunals: 33% (91 of 272, with 5 change notices left out; the bench's count is 35%) against 11%, 145 days. Both **proven** | [Czechia](https://before-the-tender.fly.dev/explorer/?signal=frt-cz-uohs-cancel-procedure), [Spain](https://before-the-tender.fly.dev/explorer/?signal=frt-es-pliegos-annulled) |
| The control | In Spain, when only the award is annulled, the buyer scores the bids again and no new tender comes: 7% (36 of 550) against 11%. **Dead**, as it should be. (Finland differs. There a cancelled award brings a new tender in 37% of cases: card S5) | |
| **A failed tender, then a purchase with no tender** | Small. 2.4% of failed tenders (1,212 of 50,754) are followed by a direct award that gives the failure as its reason, against 0.17% after an awarded tender | |
| Dead | Deadlines moved two or three times, or many corrections, as a sign of a coming failure: 12.9% against 10.9%. Contract extensions "until the new tender": 38% against 39%. Insolvency registers: 12% against 22% | |

### Construction (rule 4)

| What was tested | Result | Open it |
|---|---|---|
| **The design step.** A call for an architect names the building | France: a tender for the building works follows within two years for 26% (3,776 of 14,370), against 4.5% on random days, a median 435 days. Italy, a design contract under a project code: 34% (9,796 of 28,538) get a works contract under the same code, 177 days. Italy, the ministry's list of funded school projects: 70% (2,631 of 3,777), 223 days. All **proven** | [France](https://before-the-tender.fly.dev/explorer/?signal=w4bs-fr-architect-call-works), [Italian schools](https://before-the-tender.fly.dev/explorer/?signal=w4bs-it-school-ranking-works) |
| **Small contracts before the big one** | Finland, a design or study notice names a project: 25% (239 of 955) get the works tender, against 8.6% on random days, a median 326 days. Czechia: a buyer hires a firm to run a tender for it, and the contract names that tender. 33% (342 of 1,034) against 1.9%, 66 days. **Proven** | [Finland](https://before-the-tender.fly.dev/explorer/?signal=w4-precursors-fi-hilma-design-works) |
| **After the first works tender** | Germany: a separate tender for the building's technical systems follows within a year for 51% (410 of 803), against 12%, a median 80 days. Finishing works: 42%, 153 days. A supply tender for furniture or equipment that names the building, EU-wide: 13% (214 of 1,692) against 6.0%, 281 days. All **proven** | |
| **Permits and plans on public display** | Spain, a state water project is put on public display: 42% (105 of 252) get the works tender within two years, against 5.4% on random days, a median 205 days. (The bench card itself prints 1.7% for random days. That is too low: this card uses its own list of Spanish tenders, and that list is thin before mid-2020. Corrected for that it is 5.4%, and we print the corrected figure.) Spain, a rail project is put on public display: 41% (177 of 436) against 7.4%, a median 311 days. Portugal, a favourable environmental impact statement: 32% (25 of 79) against 6.1%, a median 239 days. All three are **proven**. Read by hand, 20, 20 and 18 of 20 hits were the same works. Finland, road plans on display: **partial**. Read by hand, 15 of 20 hits were the same job. Counting only those, it is about 16% against 8.1% on random days | [Spain](https://before-the-tender.fly.dev/explorer/?signal=w4pi-es-boe-statewater-display) |
| **A building fails** | Finland, the news names a school or daycare as damaged, closing or moving out: 34% (50 of 147) get a tender that names the building within a year, against 13.1% on random days, a median 126 days. A tender for temporary rooms for a named building: 27 of 76 get the main works tender within two years, against 5.1%, 170 days. Both **proven** | [Schools](https://before-the-tender.fly.dev/explorer/?signal=w4sa-fi-yle-school-unusable), [Temporary rooms](https://before-the-tender.fly.dev/explorer/?signal=w4sa-fi-temp-premises-then-works) |
| Dead | Germany, a call for planning services matched to a works tender by name: 16% against 18% on random days. A fire or a collapse: 3 of 42 against 8.1% | |

### New ideas

| What was tested | Result | Open it |
|---|---|---|
| **A medicine loses its exclusivity.** The EU medicines agency recommends the first generic copy of a drug | Some buyers in Germany and western Europe tender drugs by the name of the substance. We took every combination of one such buyer and one new substance, and asked of each: did this buyer put this substance in a tender? Of 2,249 combinations, 277 (12%) did within 18 months of the recommendation, against 6.2% on random days, a median 280 days after it. The bench called it proven. A second run was told to break it, and it lowered the card to **partial**. First, it made a second comparison: the same buyers and the same substances in later years, when nothing new had been approved. There the buyers tender almost as often. The 12% is only 1.09 times the rate of those later years. Second, the run's own stricter count gives 9.9% (223 of 2,249), under the 10% pass mark. Third, the whole count rests on 31 substances. So read it as real and small | [Open it](https://before-the-tender.fly.dev/explorer/?signal=w4s-excl-ema-substance-buyers) |
| **Buyers merge** | **Dead.** A merger gives a dip, not a wave. In England, tenders fell to 0.70 of the old level in the first year after the decision | |

### What wave 4 overturned in our own earlier claims

- **"A public building fails: 10 of 11."** That count was made on pairs that were already matched. From a complete list the rate is 34% for schools and daycare and 25% for all public buildings. It is now proven at that lower rate.
- **A contract's end date with a similar title.** Proven on the bench, lowered after a hand read (section 9).
- **Five partial ideas died on more data**: the Finnish bankruptcy trace, the new hospital building matched by buyer, the Québec research grants, and market consultations for medical purchases in Spain and in the Netherlands, matched by product group.
- **Near misses stay near misses.** Sixteen cards had missed a pass mark by little. More data did not make any of them proven in its original form. Their ratios settled at about 1.4 times the random days: real, and modest. One passed in a new form: Spain's research equipment grants on two older lists, 2018 and 2019, counted on TED alone. 14% (148 of 1,070) got a tender that quotes the grant code within a year, a median 243.5 days later. (This is a second card. The one in rule 1 uses the lists of 2021, 2024 and 2025 and also counts tenders on Spain's own portal, which is why its rate is 52%.)
- **"A failed tender that does not come back was bought directly."** Mostly wrong. A direct award of any kind follows 12.5% of failed tenders and 11.9% of awarded ones, so there is almost no difference. Only the narrow case in the table above stands out: a direct award that gives the failure as its reason, 2.4% against 0.17%.

## 22. What we expect next

Every card in this report ends with open predictions: a trace has been seen and no tender has come yet. A second team of agents (wave 4) put them into one forecast. Each row is one tender that does not exist yet, with the buyer, the thing, the trace and a likelihood. The numbers below are as of 29 November 2026, 00:32 UTC.

- **485,798 expected tenders** are on the list. Add up all the likelihoods and you get 49,547. That is how many tenders the model expects. The test below says the true number is lower.
- Most rows are unlikely, and the list says so. 5,154 rows have a likelihood of 60% or more. 12,348 have 40 to 60%. 69,105 have 20 to 40%. 63,201 have 10 to 20%. The other 335,990 are below 10%.
- 44,552 of the rows are medical and 10,292 are laboratory. 163,233 are construction.
- 33,107 more open traces are listed as "watch, not scored". They carry no number. Either their rule has no complete test on the bench, or the rule failed the forecast's own test below.
- The whole list was saved at 00:32 UTC with a checksum, as the file `forecast_sealed_20261129T003241Z.csv`. Anyone can check later which rows came and which did not.

### The forecast by country

The table shows the 25 countries with the most flagged tenders: how many tenders are flagged, how many the model expects to come (the likelihoods added up), and how many of the flagged tenders are medical, laboratory and construction.

| Country | Tenders flagged | Expected to come | Medical | Laboratory | Construction |
|---|---|---|---|---|---|
| Italy | 89,942 | 8,959 | 5,156 | 924 | 50,522 |
| France | 45,255 | 4,103 | 1,683 | 207 | 31,125 |
| Germany | 35,708 | 2,057 | 2,430 | 308 | 19,006 |
| Peru | 34,934 | 5,627 | 2,706 | 226 | 280 |
| Czechia | 34,786 | 1,477 | 1,181 | 288 | 4,017 |
| Poland | 31,379 | 4,143 | 9,164 | 1,166 | 4,019 |
| United States | 26,716 | 1,880 | 3,558 | 3,656 | 8,426 |
| South Korea | 21,884 | 3,560 | 3,840 | 39 | 2,014 |
| Spain | 21,187 | 1,865 | 2,871 | 218 | 6,822 |
| Latvia | 12,270 | 715 | 947 | 345 | 3,932 |
| Brazil | 10,416 | 413 | 484 | 373 | 764 |
| United Kingdom | 9,873 | 1,685 | 430 | 145 | 1,997 |
| Bulgaria | 9,637 | 1,030 | 794 | 155 | 1,435 |
| Finland | 8,423 | 1,054 | 820 | 207 | 3,101 |
| Romania | 7,677 | 998 | 1,915 | 553 | 960 |
| Greece | 7,294 | 1,030 | 116 | 59 | 310 |
| Taiwan | 7,276 | 1,115 | 533 | 231 | 917 |
| Norway | 6,261 | 766 | 748 | 241 | 1,025 |
| Netherlands | 5,896 | 718 | 211 | 112 | 1,668 |
| Sweden | 5,837 | 459 | 367 | 162 | 2,814 |
| South Africa | 5,513 | 225 | 0 | 1 | 2,658 |
| Japan | 5,409 | 2,272 | 124 | 0 | 0 |
| Portugal | 4,727 | 383 | 270 | 29 | 3,182 |
| Belgium | 4,506 | 216 | 1,622 | 60 | 1,219 |
| Slovakia | 3,867 | 245 | 259 | 38 | 534 |
| Everywhere else | 29,125 | 2,555 | 2,323 | 549 | 10,486 |
| **All** | **485,798** | **49,547** | **44,552** | **10,292** | **163,233** |

Each line is rounded to a whole tender, so the lines of the third column add up to 3 more than the total. Counted from the saved file `forecast_sealed_20261129T003241Z.csv`.

### How a likelihood is made

1. **Only measured rules give a number.** The rule must be proven on the bench, or partial with a complete list of at least 30 events and a rate above chance.
2. **Like is compared with like.** For each open trace the agents took past traces of the same rule in the same sector and country.
3. **Silence counts.** A trace that has been open for 300 days without a tender is less likely to get one than a fresh trace. So the agents looked only at past traces that had also waited that long with no tender. The likelihood is the share of those that got their tender later.

### Does it hold?

Below 20% it holds. Above 20% the forecast's figures are too high.

The agents made the same forecast as of two past days, each time using only what was public on that day. Then they counted which tenders had come by 27 November 2026.

The first day, 30 June 2025, showed a fault at the top. Where the forecast said 68% on average, 58.5% came, and where it said 83%, 70% came. The agents corrected the likelihoods with the results of that day alone. The second day, 31 December 2025, is the test of the corrected forecast:

| The forecast said | Traces | Got their tender | Of 100, came |
|---|---|---|---|
| Under 10% (2.9% on average) | 767,110 | 19,185 | 2.5 |
| 10 to 20% (13.7%) | 134,800 | 15,874 | 12 |
| 20 to 40% (28.4%) | 96,282 | 20,403 | **21** |
| 40 to 60% (48.7%) | 28,151 | 9,995 | **36** |
| 60 to 80% (68%) | 9,373 | 3,859 | **41** |
| 80 to 100% (84%) | 708 | 531 | **75** |

Over all 1,036,424 traces the forecast said 8.6% and 6.7% came. The first two rows are close. From 20% up, fewer tenders came than the forecast said, and the gap is widest at 60 to 80%: it said 68%, and 41 of 100 came. The table shows the forecast after the correction that the agents made with the first day. That correction did not help: without it the forecast reads almost the same on the second day.

**So the tables below print the tested number first.** For a row that the model puts at 20 to 40%, the tables print 21: of 100 past predictions in that band, 21 got their tender. For 40 to 60% they print 36, for 60 to 80% they print 41, and for 80% and above they print 75. The model's own figure stands beside it.

Most of the gap has one cause. Serbia and Poland publish purchasing plans by the year, and a line that is still open late in its year rarely gets its tender. For Serbian plan lines the forecast said 26%, and 2.2% came. For Polish ones it said 18%, and 11% came. These two kinds of line make up 61% of the tenders that the forecast expected and that did not come. The agents then took the rules that failed this test outright off the list: 6,435 rows, most of them Serbian plan lines, are now "watch, not scored". With those rules left out, the same test reads better in three of the four bands from 20% up. Where the forecast said 20 to 40%, 23 of 100 came (21 with those rules in). At 40 to 60%, 40 came (36). At 60 to 80%, 58 came (41). Above 80%, 70 came (75), a little worse. That count was made after the result was known, so it is not a test. The tables use the numbers of the test, not these.

The forecast was closer in the two countries this report follows from end to end. For Finland it said 9.6% over all open traces of that day, and 9.8% came. For the United States it said 6.4%, and 6.3% came.

The hit rate on a rule's card would have been the wrong number to use. A card's hit rate is for a trace on its first day. An open trace has already been silent for a while, and most tenders come early. For the traces open on 31 December 2025 the cards said 24% on average, and only 7% got their tender.

### The top of the list

**The lists below show Viran's market only.** Ranked by likelihood alone, the forecast starts with building projects that the World Bank pays for in Cameroon, Mali and the Solomon Islands. Those rows are true, and they are no use to the company that set this challenge. So we counted the countries in Viran's own dataset. Its 8,615 tenders come from 31 European countries, and Finland has the most (1,239). The lists come in this order:

1. **Finland.** Viran named it as a good place to start.
2. **The other 30 countries in Viran's dataset.**
3. **The United States.** It is the second country this report follows from end to end (section 14). Viran's dataset holds no tenders from it.

Each place has two lists, split by where the trace comes from. The forecast marks every row as one or the other.

- **List 1: the buyer has not announced it.** The trace is a failed tender, a project code, a ministry's list, a vote, a plan that is not on the tender portal, or a tender for an earlier step of the same building. A supplier who reads only what buyers announce does not have these.
- **List 2: the buyer has said it itself.** The trace is a prior notice, a market consultation, draft documents put out for comment, a purchasing plan on the tender portal, a tender that names its next round, or the end date of a running contract. Viran reads most of these already.

| Place | Rows on the list | List 1 | List 2 |
|---|---|---|---|
| Finland | 8,423 | 4,144 | 4,279 |
| The other 30 countries in Viran's dataset | 356,694 | 247,383 | 109,311 |
| The United States | 26,716 | 2,069 | 24,647 |
| Everywhere else | 93,965 | 37,785 | 56,180 |
| All | 485,798 | 291,381 | 194,417 |

"Everywhere else" is mostly Peru, South Korea, Brazil, Taiwan, Japan, Serbia and the countries that borrow from the World Bank. Those rows stay in the full list and are counted in every total in this section. They are not shown below.

**How to read the tables.** Each table is ranked by the model's figure and shows one row per buyer, with at most three rows from one source document. No row under 20% is shown. Where a place has fewer than 20 such rows, the table is shorter. The column "Came, of 100 like it" is the tested number from the table above. Work with that number, not with the model's.

**Medical is shown as two lists.** The forecast files two different things as medical: supplies and devices, and building works at hospitals. A seller of devices cannot bid on building works. So list 1 has one table for supplies and devices, and a second, shorter one named "works at hospitals".

Some rows were left out by hand:

- the rows of twelve rules that the forecast's own test found more than 5 points too high, Serbian purchasing-plan lines among them;
- thirteen rows filed under the wrong sector, such as a dredging contract that the forecast calls medical and safes that it calls construction.

A script also left out every row whose expected window opens and closes on the same day.

#### Finland

**List 1, medical supplies and devices.** Finland has 175 medical rows on list 1. For twenty of them the model says 20% or more. With one row per buyer, twelve are left: the ten below, and two for works at hospitals.

| # | Buyer | What | Expected between | Came, of 100 like it | Model says | The trace |
|---|---|---|---|---|---|---|
| 1 | Etelä-Savon hyvinvointialue | A dialysis water unit for the hospital in Savonlinna | 29 Nov 2026 and 18 Feb 2027 | **36** | 58% | [tender stopped, 25 Nov 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/35782/enotice/62938/) |
| 2 | Etelä-Pohjanmaan hyvinvointialue | A SPECT-CT scanner | 30 Nov 2026 and 28 Feb 2027 | **36** | 49% | [tender stopped, 20 Nov 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/39379/enotice/62553/) |
| 3 | Pohjois-Karjalan hankintatoimi | Tissue paper for 2026 to 2028 | 1 Dec 2026 and 28 Feb 2027 | **36** | 46% | [tender stopped, 17 Nov 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/33985/enotice/62113/) |
| 4 | Ylioppilaiden terveydenhoitosäätiö sr | Intraoral scanners for dental care | 1 Dec 2026 and 28 Feb 2027 | **36** | 46% | [tender stopped, 17 Nov 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/38655/enotice/62259/) |
| 5 | HUS-yhtymä | Hand disinfectants | 30 Nov 2026 and 12 Mar 2027 | **36** | 41% | [tender stopped, 12 Nov 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/38974/enotice/61750/) |
| 6 | Lapin hyvinvointialue | Mammography examinations with reports | 30 Nov 2026 and 4 Mar 2027 | **21** | 31% | [tender stopped, 27 Oct 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/37133/enotice/60320/) |
| 7 | Sansia Oy | Hospital textiles: bed linen and underwear | 1 Dec 2026 and 23 Jun 2027 | **21** | 30% | [tender calendar entry, 27 Nov 2026](https://www.hankintakalenteri.fi/TulevatHankinnat/TulevatHankinnat) |
| 8 | Pohjois-Pohjanmaan hyvinvointialue | Cardiology supplies | 5 Dec 2026 and 14 May 2027 | **21** | 28% | [stop-gap contract, 1 Jul 2026](https://ted.europa.eu/en/notice/-/detail/449930-2026) |
| 9 | Varsinais-Suomen hyvinvointialue | A CT scanner | 3 Dec 2026 and 28 Feb 2027 | **21** | 26% | [tender stopped, 21 Oct 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/38817/enotice/59817/) |
| 10 | Fimlab Laboratoriot Oy | Blood sampling tubes and urine sample containers | 2 Dec 2026 and 16 Mar 2027 | **21** | 22% | [tender stopped, 7 Oct 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/37439/enotice/58749/) |

Eight of the ten are tenders that the buyer stopped in the last weeks. A stopped tender stands near 50% by the model when it is days old, because such tenders come back fast (rule 2). It loses likelihood with every week of silence: the one from 7 October is down to 22%. Two other kinds of trace are in the table:

- A "tender calendar entry" is a line in the calendar of coming tenders that a purchasing company publishes on its own website. It is on list 1 because the calendar is not on the tender portal.
- A "stop-gap contract" is a short contract that a buyer signs with no competition, to bridge the time until its new tender.

Row 3 is tissue paper. The EU's product codes put tissue paper in the same group as medical supplies, and the forecast follows the codes.

**List 1, works at hospitals.** Finland has two such rows above 20%. The first is the building works for the Varissuo health and social services centre of Varsinais-Suomen hyvinvointialue, after the tender for its designers (rule 4): the model says 51%, and of 100 like it, 36 came. The second is works at the Vakka-Suomi hospital in Laitila, whose ward moves to temporary premises: the model says 25%, and 21 of 100 came.

**List 1, construction, the 20 likeliest of 2,486:**

| # | Buyer | What | Expected between | Came, of 100 like it | Model says | The trace |
|---|---|---|---|---|---|---|
| 1 | Väylävirasto | Works on highway 4 between Hirvas and Alakorkalo, after the tender for a terrain survey | 12 Jan 2027 and 29 Dec 2027 | **36** | 57% | [earlier-step tender, 15 Jun 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/34231/enotice/51605/) |
| 2 | Työtehoseura ry | Design-and-build works for a training building in Keimola, after the tender for its supervisors | 28 Dec 2026 and 9 Nov 2027 | **36** | 54% | [earlier-step tender, 26 Apr 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/31484/enotice/47198/) |
| 3 | Helsingin kaupunki, asuntotuotanto | Renovation of the rental block at Sammatintie 10, after the tender for its project planning | 19 Dec 2026 and 5 Oct 2027 | **36** | 51% | [earlier-step tender, 22 Mar 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/29565/enotice/44340/) |
| 4 | Sulkavan kunta | Renovation and new building of the Sulkava school centre | 17 Dec 2026 and 25 May 2027 | **36** | 48% | [court ruling, 27 Oct 2026](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao517-2026/) |
| 5 | Pohjois-Karjalan hankintatoimi | Electrical works for alterations at Kaislakatu 3, Joensuu | 29 Nov 2026 and 16 Feb 2027 | **21** | 39.6% | [tender stopped, 26 Nov 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/38034/enotice/63179/) |
| 6 | Vantaan kaupunki | Locks and locksmith services | 29 Nov 2026 and 11 Feb 2027 | **21** | 38% | [tender stopped, 27 Nov 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/40901/enotice/63221/) |
| 7 | Lakeuden Keskuspuhdistamo Oy | Main contract for the nitrogen removal process at the wastewater plant | 1 Dec 2026 and 25 May 2027 | **21** | 37% | [court ruling, 24 Aug 2026](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao395-2026/) |
| 8 | Vimpelin Invest Oy | Works on a production and office building, after the tender for its electrical design | 22 Dec 2026 and 31 Aug 2027 | **21** | 37% | [earlier-step tender, 15 Dec 2025](https://www.hankintailmoitukset.fi/fi/public/procedure/24455/enotice/36426/) |
| 9 | Haminan kaupunki | Repair works at Hamina fortress, after the tender for a study of its building history | 22 Dec 2026 and 31 Aug 2027 | **21** | 37% | [earlier-step tender, 15 Dec 2025](https://www.hankintailmoitukset.fi/fi/public/procedure/24442/enotice/36411/) |
| 10 | Lappeenrannan Asuntopalvelu Oy | Demolition of the apartment block at Yrjönkatu 1 | 29 Nov 2026 and 20 Feb 2027 | **21** | 36% | [tender stopped, 24 Nov 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/40375/enotice/62811/) |
| 11 | Tampereen Tilapalvelut Oy | Works on the Tampere Workers' Theatre, after the tender for its architect and lead designer | 15 Dec 2026 and 21 Oct 2027 | **21** | 35% | [earlier-step tender, 20 Dec 2024](https://ted.europa.eu/en/notice/-/detail/782650-2024) |
| 12 | Kuhmon kaupunki | Sprinkler works for the new Kuhmo health station | 29 Nov 2026 and 24 Feb 2027 | **21** | 32% | [tender stopped, 25 Nov 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/37874/enotice/63095/) |
| 13 | Isonkyrön kunta | A hall for the ski-trail grooming machine | 29 Nov 2026 and 24 Feb 2027 | **21** | 32% | [tender stopped, 25 Nov 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/35676/enotice/63055/) |
| 14 | Keski-Suomen hyvinvointialue | The Jämsä health and social services centre, a design-and-build contract | 30 Nov 2026 and 23 Feb 2027 | **21** | 32% | [tender stopped, 20 Nov 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/32792/enotice/62520/) |
| 15 | Jyväskylän kaupunki | Renovation of the Lyseo school, phase 1: interior demolition and restoration | 30 Nov 2026 and 23 Feb 2027 | **21** | 32% | [tender stopped, 20 Nov 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/33703/enotice/62546/) |
| 16 | Tuusulan seurakunta | New audio and video equipment for Tuusula church | 29 Nov 2026 and 25 Feb 2027 | **21** | 30% | [tender stopped, 24 Nov 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/30059/enotice/62815/) |
| 17 | Tuusulan kunta | Conversion and renovation of the Taidekasarmi building, main contractor | 30 Nov 2026 and 22 Feb 2027 | **21** | 29% | [tender stopped, 17 Nov 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/39098/enotice/62276/) |
| 18 | Kotkan kaupunki | New artificial turf for the Ruonala sports hall | 2 Dec 2026 and 11 Mar 2027 | **21** | 25% | [court ruling, 30 Apr 2026](https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao238-2026/) |
| 19 | Kirkkonummen kunta | Fit-out of the new Kantvik school: furniture, kitchen, teaching and sports equipment | 29 Nov 2026 and 6 Sep 2027 | **21** | 25% | [fifth trace of the building, 20 Nov 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/40565/enotice/62716/) |
| 20 | Pohjois-Pohjanmaan hyvinvointialue | Wall panels, pass-through cabinets and doors for the operating theatres of the joint replacement centre at Oulu University Hospital | 29 Nov 2026 and 25 Feb 2027 | **21** | 25% | [tender stopped, 12 Nov 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/34458/enotice/61922/) |

An "earlier-step tender" is a tender for the designers, the surveyors or the supervisors of a building. The tender for the works follows (rule 4). A "court ruling" is a ruling of Finland's Market Court that annuls a tender or orders a new one. "Fifth trace of the building" means that the building now has five kinds of trace, counted as in section 15. What we expect is the first tender for its fit-out.

**List 2, medical, the 10 likeliest of 645:**

| # | Buyer | What | Expected between | Came, of 100 like it | Model says | The trace |
|---|---|---|---|---|---|---|
| 1 | HUS-yhtymä | Orthoses with functional electrical stimulation | 16 Jan 2027 and 13 Feb 2027 | **75** | 87% | [prior notice, 12 Nov 2026](https://ted.europa.eu/en/notice/-/detail/786375-2026) |
| 2 | Päijät-Hämeen hyvinvointialue | Three monitor-defibrillators | 29 Nov 2026 and 10 Jan 2027 | **41** | 79.5% | [purchasing plan entry, 18 Nov 2026](https://www.hankintailmoitukset.fi/fi/public/plan/1342) |
| 3 | Etelä-Karjalan hyvinvointialue | Self-employed doctors for primary care | 4 Dec 2026 and 8 Apr 2027 | **41** | 72% | [market consultation, 15 Oct 2026](https://ted.europa.eu/en/notice/-/detail/712403-2026) |
| 4 | HUS Group (HUS-yhtymä under its English name) | Adapters for DNA sequencing libraries | 29 Nov 2026 and 31 Dec 2026 | **41** | 70% | [prior notice, 13 Nov 2026](https://ted.europa.eu/en/notice/-/detail/790169-2026) |
| 5 | Terveyden ja hyvinvoinnin laitos | Medicines for a European emergency stockpile | 14 Dec 2026 and 21 May 2027 | **41** | 63% | [market consultation, 29 Oct 2026](https://ted.europa.eu/en/notice/-/detail/751717-2026) |
| 6 | Etelä-Pohjanmaan Sairaanhoitopiirin kuntayhtymä | Custom-made arm and leg prostheses | 14 Jan 2027 and 25 Aug 2027 | **36** | 59% | [stated next tender, 18 Oct 2022](https://ted.europa.eu/en/notice/-/detail/571032-2022) |
| 7 | Pohjois-Pohjanmaan hyvinvointialue | Spinal cord stimulators | 29 Nov 2026 and 9 Dec 2026 | **36** | 58% | [market consultation, 26 Nov 2026](https://ted.europa.eu/en/notice/-/detail/821671-2026) |
| 8 | Hämeenlinnan kaupunki | Occupational health services | 17 Dec 2026 and 3 May 2027 | **36** | 56% | [market consultation, 25 Sep 2026](https://ted.europa.eu/en/notice/-/detail/663580-2026) |
| 9 | Etelä-Pohjanmaan hyvinvointialue | Specialist doctors in haematology | 29 Nov 2026 and 25 Dec 2026 | **36** | 49% | [prior notice, 2 Nov 2026](https://ted.europa.eu/en/notice/-/detail/758626-2026) |
| 10 | Lahden kaupunki | Work glasses for staff | 16 Dec 2026 and 6 Aug 2027 | **21** | 39% | [purchasing plan entry, 23 Nov 2026](https://www.hankintailmoitukset.fi/fi/public/plan/1419) |

A "purchasing plan entry" is a line in the plan that a buyer publishes on Finland's tender portal. A "stated next tender" is a line in an older notice that says when the next tender is planned. Rows 1 and 4 are one buyer under two names. Only row 1 is in the top band of the test, 80% and more, where 75 of 100 came.

#### The other 30 countries in Viran's dataset

**List 1, medical supplies and devices, the 20 likeliest.** These countries have 20,930 medical rows on list 1, works at hospitals included.

| # | Buyer | Country | What | Expected between | Came, of 100 like it | Model says | The trace |
|---|---|---|---|---|---|---|---|
| 1 | Region Halland | Sweden | Dental treatment units | 4 Dec 2026 and 20 Aug 2027 | **41** | 67% | [regional purchasing plan, 12 Nov 2026](https://www.regionhalland.se/download/18.28e2b6431a1ce30d478540d/1794483774271/Upphandlingsplan_2026_27%201.1.pdf) |
| 2 | Fakultní nemocnice Hradec Králové | Czechia | Medicines with irinotecan, a joint purchase for 2026 | 29 Nov 2026 and 17 Feb 2027 | **41** | 65% | [tender cancelled, 30 Oct 2026](https://tenderarena.cz/dodavatel/zakazka/926546) |
| 3 | Établissement public social et médico-social Bièvre Sud | France | The first tenders of a new public care body | 6 Dec 2026 and 6 Jul 2027 | **41** | 62% | [new public body registered, 4 Nov 2026](https://recherche-entreprises.api.gouv.fr/search?q=131754715&minimal=true) |
| 4 | Hospital Clínico San Carlos de Madrid | Spain | Pre-filled enoxaparin syringes, a framework contract | 21 Dec 2026 and 21 Aug 2027 | **41** | 60% | [tribunal ruling, 5 Nov 2026](https://www.comunidad.madrid/tacp/sites/default/files/resolucion_563-2026_expediente_532-2026_.pdf) |
| 5 | 1 Wojskowy Szpital Kliniczny, Lublin | Poland | Sets for coronary angioplasty and angiography, pacemakers and defibrillators | 29 Nov 2026 and 13 Mar 2027 | **36** | 59% | [tender with no winner, 27 Nov 2026](https://ted.europa.eu/en/notice/-/detail/827139-2026) |
| 6 | Centrum Onkologii Ziemi Lubelskiej | Poland | Anaesthesia supplies | 30 Nov 2026 and 20 Mar 2027 | **36** | 58% | [tender with no winner, 26 Nov 2026](https://ted.europa.eu/en/notice/-/detail/821225-2026) |
| 7 | Szpital Kliniczny im. Prof. A. Grucy, Otwock | Poland | Joint replacements, other orthopaedic implants and bone substitutes for 24 months | 30 Nov 2026 and 20 Mar 2027 | **36** | 58% | [tender with no winner, 26 Nov 2026](https://ted.europa.eu/en/notice/-/detail/822239-2026) |
| 8 | Uniwersytecki Szpital Kliniczny, Rzeszów | Poland | Medicines, cancer medicines and medical devices, delivered in batches | 30 Nov 2026 and 20 Mar 2027 | **36** | 58% | [tender with no winner, 26 Nov 2026](https://ted.europa.eu/en/notice/-/detail/820911-2026) |
| 9 | Ministry of Health | Bulgaria | Test kits, reagents and consumables for the maternity care of uninsured women | 4 Dec 2026 and 8 Apr 2027 | **36** | 57% | [tender with no winner, 26 Nov 2026](https://ted.europa.eu/en/notice/-/detail/820819-2026) |
| 10 | Fakultní nemocnice Brno | Czechia | The medicine lazertinib | 30 Nov 2026 and 12 Apr 2027 | **36** | 57% | [tender with no winner, 20 Nov 2026](https://ted.europa.eu/en/notice/-/detail/807587-2026) |
| 11 | Wojewódzki Szpital Zespolony w Kielcach | Poland | Service and inspection of X-ray units after their warranty | 1 Dec 2026 and 19 Mar 2027 | **36** | 57% | [tender with no winner, 25 Nov 2026](https://ted.europa.eu/en/notice/-/detail/819203-2026) |
| 12 | MBAL Sv. Panteleymon, Yambol | Bulgaria | Medicines, part 2 | 5 Dec 2026 and 7 Apr 2027 | **36** | 56% | [tender with no winner, 24 Nov 2026](https://ted.europa.eu/en/notice/-/detail/815690-2026) |
| 13 | UMBALSM N. I. Pirogov, Sofia | Bulgaria | Suture material, part II | 2 Dec 2026 and 3 Apr 2027 | **36** | 55% | [tender with no winner, 19 Nov 2026](https://ted.europa.eu/en/notice/-/detail/804024-2026) |
| 14 | Ústřední vojenská nemocnice, Praha | Czechia | An electrosurgical unit | 1 Dec 2026 and 11 Apr 2027 | **36** | 55% | [tender with no winner, 18 Nov 2026](https://ted.europa.eu/en/notice/-/detail/803138-2026) |
| 15 | SBALOZ Dr Marko Markov, Varna | Bulgaria | Medical consumables and laboratory reagents | 2 Dec 2026 and 3 Apr 2027 | **36** | 54% | [tender with no winner, 18 Nov 2026](https://ted.europa.eu/en/notice/-/detail/802287-2026) |
| 16 | Fakultní nemocnice Bulovka | Czechia | Electric suction pumps | 29 Nov 2026 and 21 Mar 2027 | **36** | 54% | [tender cancelled, 21 Oct 2026](https://tenderarena.cz/dodavatel/zakazka/912545) |
| 17 | UM 0929 București | Romania | Supplies for angiography | 3 Dec 2026 and 17 Apr 2027 | **36** | 53% | [tender with no winner, 27 Nov 2026](https://ted.europa.eu/en/notice/-/detail/825615-2026) |
| 18 | Szpital Wojewódzki, Łomża | Poland | Medical equipment for the mental health centre, installed | 1 Dec 2026 and 28 Mar 2027 | **36** | 52% | [tender with no winner, 20 Nov 2026](https://ted.europa.eu/en/notice/-/detail/809948-2026) |
| 19 | Wojewódzki Szpital Specjalistyczny nr 5, Sosnowiec | Poland | Medical equipment for civil protection duties | 1 Dec 2026 and 28 Mar 2027 | **36** | 52% | [tender with no winner, 20 Nov 2026](https://ted.europa.eu/en/notice/-/detail/808445-2026) |
| 20 | Västra Götalandsregionen | Sweden | Contrast injectors for angiography | 13 Dec 2026 and 1 Jul 2027 | **36** | 52% | [regional purchasing plan, 3 Sep 2026](https://mellanarkiv-offentlig.vgregion.se/alfresco/s/archive/stream/public/v1/source/available/sofia/rs6082-777419440-1349/native) |

Seventeen of the twenty are tenders that failed in the last weeks: the buyer stopped them, no bid won, or a tribunal struck them down. Two other kinds of trace are in the table:

- A "regional purchasing plan" (rows 1 and 20) is the plan of coming purchases that a Swedish region publishes on its own website.
- Row 3 is a new public care body in France's register of legal bodies. A new body has no contracts yet, so its first tenders are expected.

The rule behind most of these rows was tested on its own. On 31 December 2025 the forecast said 50% or more for 58 tenders that had ended with no winner. It said 55% on average, and 29 of the 58 came back (50%).

**List 1, medical supplies and devices that start from money.** A grant list or a project code names the money before the buyer tenders. These rows sit lower. Eight reach 20%, and four of them are for devices:

| # | Buyer | Country | What | Expected between | Came, of 100 like it | Model says | The trace |
|---|---|---|---|---|---|---|---|
| 1 | Universidad de Cádiz | Spain | Scientific equipment for its central research service in health sciences | 6 Dec 2026 and 3 May 2027 | **21** | 33% | [grant list, 1 May 2026](https://www.uma.es/media/files/Resoluci%C3%B3n_definitiva_EQC_2025.pdf) |
| 2 | Consejo Superior de Investigaciones Científicas (CSIC) | Spain | Scientific equipment for its institute of parasitology and biomedicine in Granada | 6 Dec 2026 and 3 May 2027 | **21** | 33% | [grant list, 1 May 2026](https://www.uma.es/media/files/Resoluci%C3%B3n_definitiva_EQC_2025.pdf) |
| 3 | Universidad de Sevilla | Spain | Scientific equipment for molecular and regenerative medicine | 6 Dec 2026 and 3 May 2027 | **21** | 33% | [grant list, 1 May 2026](https://www.uma.es/media/files/Resoluci%C3%B3n_definitiva_EQC_2025.pdf) |
| 4 | Region of Central Greece | Greece | An MRI scanner for the general hospital of Karpenisi | 28 Dec 2026 and 25 Dec 2027 | **21** | 28% | [project code, 16 Nov 2026](https://diavgeia.gov.gr/doc/970Κ7ΛΗ-ΣΙΦ) |

A "grant list" here is Spain's yearly list of grants for scientific equipment, which names each centre that gets one. The other four rows are software and research projects, three of Romanian companies and one of the Greek health ministry. Poland's lists of hospitals that get money for devices add 108 rows, and none of them reaches 6%. On the bench those lists are proven (rule 3). The forecast scores them low because the likeliest of their open rows have already been silent for nine months.

**List 1, works at hospitals.** The forecast's 20 likeliest medical rows on list 1 are all of this kind, and all are Italian. Each is a contract for the design of works at a hospital, and the works tender is expected to quote the same project code (rule 1). The four likeliest:

| # | Buyer | Country | What | Expected between | Came, of 100 like it | Model says | The trace |
|---|---|---|---|---|---|---|---|
| 1 | Provincia autonoma di Bolzano | Italy | Building works for the community health house in Malles | 29 Nov 2026 and 29 Feb 2028 | **41** | 69% | [design contract, 30 Sep 2026](https://dettaglio-cig.anticorruzione.it/cig/BD2D27ED91) |
| 2 | Azienda ospedaliera SS. Antonio e Biagio e C. Arrigo, Alessandria | Italy | Fire-safety works at the civil hospital | 29 Nov 2026 and 29 Feb 2028 | **41** | 69% | [design contract, 30 Sep 2026](https://dettaglio-cig.anticorruzione.it/cig/BD25145A44) |
| 3 | Azienda provinciale per i servizi sanitari, Trento | Italy | Works to move the SPECT dosing area to the basement | 29 Nov 2026 and 2 Mar 2028 | **41** | 69% | [design contract, 29 Sep 2026](https://dettaglio-cig.anticorruzione.it/cig/BD23299A97) |
| 4 | ASST Ovest Milanese | Italy | New surgical outpatient rooms and more space for busy services | 29 Nov 2026 and 1 Mar 2028 | **41** | 69% | [design contract, 28 Sep 2026](https://dettaglio-cig.anticorruzione.it/cig/BC02146A63) |

The four rows are dated at the end of September 2026, because the copy of Italy's register that the forecast reads ends in that month. A works tender published since then would not have been seen. The rule was tested on its own too, and the top did not hold: where the forecast said 50% or more on 31 December 2025, it said 64% on average, and 11 of 26 came (42%).

**List 1, construction, the 20 likeliest of 123,929:**

| # | Buyer | Country | What | Expected between | Came, of 100 like it | Model says | The trace |
|---|---|---|---|---|---|---|---|
| 1 | Ředitelství silnic a dálnic s. p. | Czechia | Repair of the road surface on three bridges | 29 Nov 2026 and 12 Feb 2027 | **41** | 66% | [tender cancelled, 26 Oct 2026](https://tenderarena.cz/dodavatel/zakazka/921137) |
| 2 | Miejskie Przedsiębiorstwo Wodociągów i Kanalizacji, Warszawa | Poland | Replacing 1,421 m of water main in the Bemowo district without trenches | 29 Nov 2026 and 1 Mar 2027 | **41** | 65% | [tender with no winner, 27 Nov 2026](https://ted.europa.eu/en/notice/-/detail/827482-2026) |
| 3 | Powiat Pruszkowski | Poland | Design for a foot and cycle path along county road 3115W in Nowa Wieś | 29 Nov 2026 and 1 Mar 2027 | **41** | 65% | [tender with no winner, 27 Nov 2026](https://ted.europa.eu/en/notice/-/detail/825361-2026) |
| 4 | Správa silnic Moravskoslezského kraje | Czechia | Design and site supervision for a culvert in Palkovice | 29 Nov 2026 and 16 Feb 2027 | **41** | 63% | [tender cancelled, 23 Oct 2026](https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-26-V00024053) |
| 5 | Cēsu novada pašvaldība | Latvia | A footpath and rainwater drainage | 30 Nov 2026 and 10 Mar 2027 | **41** | 62% | [tender with no winner, 23 Nov 2026](https://ted.europa.eu/en/notice/-/detail/811482-2026) |
| 6 | Ropažu novada pašvaldība | Latvia | Design and building of spectator stands at the Upesciems stadium | 30 Nov 2026 and 10 Mar 2027 | **41** | 62% | [tender with no winner, 23 Nov 2026](https://ted.europa.eu/en/notice/-/detail/811919-2026) |
| 7 | SEC Region Sp. z o.o. | Poland | Investment works in Choszczno | 30 Nov 2026 and 4 Mar 2027 | **41** | 62% | [tender with no winner, 25 Nov 2026](https://ted.europa.eu/en/notice/-/detail/817909-2026) |
| 8 | Státní léčebné lázně Janské Lázně | Czechia | A sauna cabin and a steam sauna cabin, installed | 29 Nov 2026 and 18 Feb 2027 | **41** | 61% | [tender cancelled, 21 Oct 2026](https://tenderarena.cz/dodavatel/zakazka/919951) |
| 9 | JTH Idea a. s. | Czechia | An office building and hall E | 29 Nov 2026 and 18 Feb 2027 | **41** | 61% | [tender cancelled, 21 Oct 2026](https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-26-V00017709) |
| 10 | Comune di Pietrasanta | Italy | A gym for a new school campus | 29 Nov 2026 and 15 Dec 2027 | **41** | 61% | [design contract, 30 Sep 2026](https://dettaglio-cig.anticorruzione.it/cig/BD2677ADAC) |
| 11 | Comune di Cucciago | Italy | Earthquake-proofing and an energy upgrade of the gym | 29 Nov 2026 and 15 Dec 2027 | **41** | 61% | [design contract, 30 Sep 2026](https://dettaglio-cig.anticorruzione.it/cig/BD2616DF65) |
| 12 | Comune di Primiero San Martino di Castrozza | Italy | Extension and upgrade of the fire station | 29 Nov 2026 and 15 Dec 2027 | **41** | 61% | [design contract, 30 Sep 2026](https://dettaglio-cig.anticorruzione.it/cig/BD291C5468) |
| 13 | Comune di Miglierina | Italy | Safety and energy works on schools and public buildings | 29 Nov 2026 and 15 Dec 2027 | **41** | 61% | [design contract, 30 Sep 2026](https://dettaglio-cig.anticorruzione.it/cig/BD254356D7) |
| 14 | Comune di Chiusaforte | Italy | Completion works at the former school of Patocco | 29 Nov 2026 and 15 Dec 2027 | **41** | 61% | [design contract, 30 Sep 2026](https://dettaglio-cig.anticorruzione.it/cig/BD24EE32E3) |
| 15 | Comune di Arese | Italy | Asbestos removal at the town hall and a nursery school | 29 Nov 2026 and 15 Dec 2027 | **41** | 61% | [design contract, 30 Sep 2026](https://dettaglio-cig.anticorruzione.it/cig/BD2980E432) |
| 16 | Comune di Roccarainola | Italy | Works after a safety assessment of the Sasso nursery school | 29 Nov 2026 and 15 Dec 2027 | **41** | 61% | [design contract, 30 Sep 2026](https://dettaglio-cig.anticorruzione.it/cig/BD0379B87F) |
| 17 | Comune di Trevignano Romano | Italy | A fire-safety upgrade at a secondary school | 29 Nov 2026 and 15 Dec 2027 | **41** | 61% | [design contract, 30 Sep 2026](https://dettaglio-cig.anticorruzione.it/cig/BD251FE2F1) |
| 18 | Comune di Fonte | Italy | Works after structural tests at the state middle school | 29 Nov 2026 and 15 Dec 2027 | **41** | 61% | [design contract, 30 Sep 2026](https://dettaglio-cig.anticorruzione.it/cig/BD299DE31A) |
| 19 | Comune di Introd | Italy | Guard rails along a municipal road and at the sports field | 29 Nov 2026 and 15 Dec 2027 | **41** | 61% | [design contract, 30 Sep 2026](https://dettaglio-cig.anticorruzione.it/cig/BD272E8C49) |
| 20 | Comune di Santarcangelo di Romagna | Italy | Repair of the gym wall and restoration works at a middle school | 29 Nov 2026 and 15 Dec 2027 | **41** | 61% | [design contract, 30 Sep 2026](https://dettaglio-cig.anticorruzione.it/cig/BD25E5302F) |

Rows 1 to 9 are failed tenders, and some are small. Rows 10 to 20 are Italian design contracts of the same kind as above, most of them for schools and gyms. The forecast ranks by likelihood, not by size.

**List 2, medical, the 10 likeliest of 10,839:**

| # | Buyer | Country | What | Expected between | Came, of 100 like it | Model says | The trace |
|---|---|---|---|---|---|---|---|
| 1 | Ziemeļkurzemes reģionālā slimnīca | Latvia | Electroencephalography equipment | 29 Nov 2026 and 14 Jan 2027 | **75** | 90% | [prior notice, 24 Nov 2026](https://ted.europa.eu/en/notice/-/detail/817115-2026) |
| 2 | Nacionālais rehabilitācijas centrs Vaivari | Latvia | Technical aids for personal mobility and transport | 29 Nov 2026 and 17 Jan 2027 | **75** | 90% | [prior notice, 24 Nov 2026](https://ted.europa.eu/en/notice/-/detail/816443-2026) |
| 3 | SYKEHUSINNKJØP HF | Norway | Basic instruments by specialty for the hospitals of south-east Norway | 24 Feb 2027 and 31 Mar 2027 | **75** | 90% | [prior notice, 27 Nov 2026](https://ted.europa.eu/en/notice/-/detail/827062-2026) |
| 4 | Neatliekamās medicīniskās palīdzības dienests | Latvia | Defibrillators | 1 Dec 2026 and 18 Jan 2027 | **75** | 87% | [prior notice, 17 Nov 2026](https://ted.europa.eu/en/notice/-/detail/798167-2026) |
| 5 | Lubuski Oddział Wojewódzki NFZ | Poland | Nursing and care services | 7 Jan 2027 and 3 May 2027 | **75** | 87% | [stated next tender, 1 Jul 2022](https://ted.europa.eu/en/notice/-/detail/354750-2022) |
| 6 | Szpital Powiatowy w Kętrzynie | Poland | Pharmaceutical products | 7 Jan 2027 and 3 May 2027 | **75** | 87% | [stated next tender, 23 Jul 2026](https://ted.europa.eu/en/notice/-/detail/508891-2026) |
| 7 | Szpital Grochowski, Warszawa | Poland | The medicines apalutamide and darolutamide | 20 Jun 2028 and 17 Sep 2028 | **75** | 86% | [stated next tender, 24 Nov 2026](https://ted.europa.eu/en/notice/-/detail/815679-2026) |
| 8 | Szpitale Pomorskie Sp. z o.o. | Poland | Service of electrosurgery and cryosurgery units and heart monitors at the hospital in Wejherowo | 21 May 2029 and 18 Aug 2029 | **75** | 86% | [stated next tender, 24 Nov 2026](https://ted.europa.eu/en/notice/-/detail/816057-2026) |
| 9 | Västerviks kommun | Sweden | Mattresses, slide sheets, positioning cushions and heel protectors | 4 Dec 2026 and 21 Jan 2027 | **75** | 85% | [prior notice, 3 Jun 2026](https://ted.europa.eu/en/notice/-/detail/380610-2026) |
| 10 | Region Uppsala | Sweden | A 3-tesla magnetic resonance scanner | 18 Jan 2027 and 7 Mar 2027 | **75** | 85% | [prior notice, 25 Nov 2026](https://ted.europa.eu/en/notice/-/detail/819687-2026) |

The top rows of list 2 are prior notices in which the buyer states a planned date for the tender, and older notices that state when the next tender comes. The model's figures (85 to 90%) are far above the 41% that a prior notice with a planned date scores across Europe (the block "Already in Viran's toolbox" at the top). The reason is that each likelihood is worked out from past notices of the same kind in the same country and sector, and buyers in some countries follow up far more often than the average. This is the top band of the test: the model said 84% on average, and 75 of 100 came. Rows 7 and 8 are years away: the buyers wrote in notices of this month that their next tenders come in 2028 and 2029.

#### The United States

**List 1, medical.** The United States has 168 medical rows on list 1. Nearly all are building works at hospitals and health faculties, and no row for supplies or devices reaches 20%. Of the works rows, these two are all that reach 20%:

| # | Buyer | What | Expected between | Came, of 100 like it | Model says | The trace |
|---|---|---|---|---|---|---|
| 1 | Board of Regents of the University System of Georgia | The design of a health professions building at Dalton State College | 24 Apr 2027 and 28 Jul 2027 | **36** | 55% | [capital request, 13 Aug 2026](https://www.usg.edu/regents/meetings) |
| 2 | NYC Health + Hospitals | Renovation of the surgical suite and a new endoscopy suite at North Central Bronx Hospital | 17 Jan 2027 and 14 Jul 2028 | **21** | 36% | [state permit application, 20 Nov 2026](https://health.data.ny.gov/resource/h343-jwie.json?con_project_number=262181) |

- A "capital request" is the yearly request of a state university system for building money, and it names the building.
- A "state permit application": in New York a hospital must ask the state for a permit before it builds or buys large equipment, and the applications are public (section 14).

**List 1, construction, the 10 likeliest of 1,509:**

| # | Buyer | What | Expected between | Came, of 100 like it | Model says | The trace |
|---|---|---|---|---|---|---|
| 1 | Arlington | A project manager and a designer for Ottoson Middle School | 11 Dec 2026 and 27 Aug 2027 | **41** | 77% | [state board vote, 12 Dec 2025](https://www.massschoolbuildings.org/events-meetings/board-meetings/12-12-2025/) |
| 2 | Avon | A project manager and a designer for Ralph D. Butler Elementary School | 11 Dec 2026 and 27 Aug 2027 | **41** | 77% | [state board vote, 12 Dec 2025](https://www.massschoolbuildings.org/events-meetings/board-meetings/12-12-2025/) |
| 3 | Foxborough | A project manager and a designer for Charles Taylor Elementary School | 11 Dec 2026 and 27 Aug 2027 | **41** | 77% | [state board vote, 12 Dec 2025](https://www.massschoolbuildings.org/events-meetings/board-meetings/12-12-2025/) |
| 4 | Winchester | A project manager and a designer for Francis J. Muraco Elementary School | 9 Dec 2026 and 10 Mar 2027 | **41** | 77% | [state board vote, 28 Oct 2026](https://www.massschoolbuildings.org/events-meetings/board-meetings/october-28-2026-board-meeting-information/) |
| 5 | Chicopee | Building works at Anna E. Barry Elementary School | 27 Jan 2027 and 22 Dec 2027 | **41** | 70% | [state board vote, 26 Aug 2026](https://www.massschoolbuildings.org/events-meetings/board-meetings/august-26-2026-board-meeting-information/) |
| 6 | Leicester | Building works at Leicester High School | 23 Feb 2027 and 2 Feb 2028 | **41** | 69% | [state board vote, 28 Oct 2026](https://www.massschoolbuildings.org/events-meetings/board-meetings/october-28-2026-board-meeting-information/) |
| 7 | Swansea | Building works at Joseph Case Junior High School | 23 Feb 2027 and 2 Feb 2028 | **41** | 69% | [state board vote, 28 Oct 2026](https://www.massschoolbuildings.org/events-meetings/board-meetings/october-28-2026-board-meeting-information/) |
| 8 | Brockton | Building works at Brockton High School | 10 Mar 2027 and 21 Jun 2028 | **41** | 68% | [state board vote, 24 Jun 2026](https://www.massschoolbuildings.org/events-meetings/board-meetings/6-24-2026/) |
| 9 | Blackstone-Millville | Building works at Blackstone-Millville Regional High School | 17 Feb 2027 and 1 Dec 2027 | **41** | 68% | [state board vote, 26 Aug 2026](https://www.massschoolbuildings.org/events-meetings/board-meetings/august-26-2026-board-meeting-information/) |
| 10 | Needham | Building works at Pollard Middle School | 17 Feb 2027 and 1 Dec 2027 | **41** | 68% | [state board vote, 26 Aug 2026](https://www.massschoolbuildings.org/events-meetings/board-meetings/august-26-2026-board-meeting-information/) |

A "state board vote" is a vote of the school building authority of Massachusetts, which pays part of every public school project in the state. Its first vote lets a town into the programme, and the town must then tender for a project manager and a designer. A later vote approves the budget, and the tender for the building works follows. The table shows at most three towns from one vote.

**List 2, medical, the 10 likeliest of 3,390:**

| # | Buyer | What | Expected between | Came, of 100 like it | Model says | The trace |
|---|---|---|---|---|---|---|
| 1 | Department of Veterans Affairs, national mail-order pharmacy office | The medicine armodafinil for the mail-order pharmacy in Charleston | 5 Dec 2026 and 20 Apr 2027 | **41** | 68% | [sources-sought notice, 25 Nov 2026](https://sam.gov/opp/303dd5f3435748d9ae3b4e5a042dffc9/view) |
| 2 | National Institutes of Health | A surgical light system | 2 Dec 2026 and 18 Apr 2027 | **41** | 66% | [sources-sought notice, 16 Nov 2026](https://sam.gov/opp/427cad0cab794e55b2ddb3fe92acc285/view) |
| 3 | Department of Veterans Affairs, contract office 12 | Heater bases for humidifiers | 3 Dec 2026 and 24 Apr 2027 | **41** | 63% | [sources-sought notice, 10 Nov 2026](https://sam.gov/opp/447e854dc5bd475b81d763b134d29452/view) |
| 4 | Department of Veterans Affairs, contract office 16 | Catheters for measuring pressure in the oesophagus | 3 Dec 2026 and 26 Apr 2027 | **41** | 63% | [sources-sought notice, 9 Nov 2026](https://sam.gov/opp/5677431289164c9ea987a999c48daf62/view) |
| 5 | Department of Veterans Affairs, contract office 19 | Inpatient dialysis services at the veterans' medical center in Tulsa, Oklahoma | 2 Dec 2026 and 7 May 2027 | **41** | 61% | [sources-sought notice, 6 Nov 2026](https://sam.gov/opp/a030bf8f3b7748a29cb6448105dd057a/view) |
| 6 | Department of Veterans Affairs, contract office 22 | Transitional housing for homeless veterans in Loma Linda | 2 Dec 2026 and 7 May 2027 | **41** | 61% | [sources-sought notice, 6 Nov 2026](https://sam.gov/opp/c235634d3eac4a4eb2b35f80e4e896f8/view) |
| 7 | Indian Health Service, Navajo Area | Four intensive-care nurses for the Northern Navajo Medical Center | 2 Dec 2026 and 8 May 2027 | **41** | 61% | [sources-sought notice, 4 Nov 2026](https://sam.gov/opp/14b3df8e8b9a4e21a1a20dc6f6cd80c0/view) |
| 8 | Defense Logistics Agency, Troop Support | Nitrile examination gloves | 1 Dec 2026 and 8 May 2027 | **36** | 59% | [sources-sought notice, 2 Nov 2026](https://sam.gov/opp/d05118cec2d44aea8186e7f9053b99b2/view) |
| 9 | Department of Veterans Affairs, contract office 23 | Medical physicist services in Minneapolis for one year, with four option years | 1 Dec 2026 and 8 May 2027 | **36** | 59% | [sources-sought notice, 2 Nov 2026](https://sam.gov/opp/f5666a4b48674c4ba4fe3a2ad41b34c2/view) |
| 10 | Department of Veterans Affairs, contract office 8 | Maintenance of a surgical device, the MBC Sternudrive Lite | 3 Dec 2026 and 26 May 2027 | **36** | 57% | [sources-sought notice, 29 Oct 2026](https://sam.gov/opp/e3dfd5f2759a4864a04741eb0ff21893/view) |

A "sources-sought notice" is a federal buyer's public question to the market: who could supply this? The solicitation, which is the US word for a tender, often follows.

The file `forecast_top20_by_sector.csv` in this folder has the same lists for seven sectors: for each place, both lists, up to 20 rows each, with the tested number and the model's figure in separate columns. The full list, with the rows from everywhere else, is in the Explorer: [the forecast view](https://before-the-tender.fly.dev/explorer/?view=forecast).

### What the forecast has not shown yet

- **No prediction has come true after it was written down.** The first list of open predictions was written on 28 November 2026 at 13:05 UTC. Nothing published since then has been confirmed as a hit. The agents read one candidate and rejected it.
- 34 cases show a trace first and a tender later, with both dates before the list was written. They show the rules at work on fresh cases from 2026. They are not forecasts that came true.
- A row says that a matching tender is expected. It does not say that the tender will be open to every supplier.
- A tender published only on a portal that we do not collect counts as "did not come". So for small purchases our likelihoods are probably too low.


[^leverano]: 239 days is counted from the day the code was created, 12 February 2026. The register shows a new code about 8 days later, by our estimate. Counted from that day, the public warning was 231 days.
[^threemillion]: The film says the script "read three million tender notices". The first run of the script, which found Italy's code, read a sample of up to 500 notices per country. The matching and the measurements that followed used the full copy of 3.3 million notices. On 28 November we also re-ran the script itself on the full copy. The bench in section 1 came later and reads a larger set, 4.7 million notices.

