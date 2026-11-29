# Forecast: the tenders we expect next, each with a measured likelihood (lane w4-forecast)

Written 2026-11-29 00:33 UTC. Tender data: TED mirror and the Signal Lab tender corpus to 27 Nov 2026, live checks on 28 Nov 2026. Every number here is counted from the files named at the end; nothing is estimated by hand.

## The result in short

- **485,798 expected tenders that are not published yet**, each one row: buyer, country, sector, what, the signal with date, link and quoted passage, the rule, the window and the likelihood. Summed likelihoods: **49,547 tenders expected** inside their windows.
- By likelihood today: 5,154 rows at 60% or more, 12,348 at 40 to 60%, 69,105 at 20 to 40%, 63,201 at 10 to 20%, 335,990 below 10%.
- **Tested on the past, the forecast is right on average and below 20%, and says too much above that.** We redid the forecast as of 31 Dec 2025 with only what was public then: 1,036,424 open signals, we said 8.6% on average, 69,847 got their tender (6.7%). Where we said under 10% (mean 3%), 2.5% came; 10 to 20% (14%): 12%; 20 to 40% (28%): 21%; 40 to 60% (49%): 36%; 60% or more (69%): 44% (4,390 of 10,081). **Read a likelihood above 40% as roughly ten to twenty-five points too high.**
- **Where the excess came from.** Summed over all rules the forecast of that day expected 19,308 tenders more than came. 61% of that is plan lines still open at the end of their plan year: Serbian plan lines (said 26%, 2.2% came, 31,010 lines counted once per rule that lists them) and Polish plan lines (said 18%, 11% came, 59,078). 6,435 rows of rules that failed this test outright (100 or more open signals, under a quarter of what was said came) have been moved to "watch, not scored" today; they had carried 1,295 expected tenders. The test table itself is left as it came out.
- **The signal's plain hit rate would have been wrong for open signals**: it would have said 24% for the 1,082,950 signals open that day (7% came). A signal that is still open has already been silent for a while, and most tenders come early. Our likelihood counts that silence.
- Without the rules taken out, the same day reads (likelihood before the correction; this is a reading after the fact, not a test): 20-40%: said 28%, 23% came (76,570 signals); 40-60%: said 48%, 40% came (28,961 signals); 60-80%: said 69%, 58% came (6,144 signals); 80-100%: said 85%, 70% came (992 signals). The top still says about ten points too much.
- 33,107 more open signals are listed as **watch, not scored**: their rule has no complete, proven back-test, or it failed this lane's own test, so they carry no number.
- Sealed copy: `hackathon/submission/forecast_sealed_20261129T003241Z.csv`, 518,905 rows, SHA-256 `04228677266a1970e263663816b8f6b4db9870252cdeeb6cd91a6508732fba20`.

![Reliability of the forecast](w4-forecast-reliability.png)

## The 20 likeliest novel predictions (lead's note of 00:20 UTC)

Every row now says whether its rule is **novel**. Not novel: the rule is the buyer's own notice of the coming purchase (prior notice, market consultation, planned-procurement notice or plan line in the procurement portal, public review of its own tender documents), the TED next-notice field, or the contract end date. Novel: everything else (codes, grant and device lists, design then works, annulled or failed tenders, plans outside the tender portal, meetings, planning procedures). Decided by the rule that carries the row's number (`novel.py`; the split of all rule ids was read through by hand once). **291,381 rows are novel (24,541 expected tenders), 194,417 are not (25,006).** The key is `novel` in `forecast.json` (rows, signals, watch rows; the two lists below are `novel_top`) and the last column of `w4-forecast.csv` and of the sealed copy.

How the two lists are made: novel rows, Europe only, one buyer once, likeliest first. A rule is left out of the lists when this lane's test of 31 Dec 2025 had 40 or more open signals for it and under half of what the forecast said came (left out here: `orgchg-fra-sirene-birth-rampup` said 30%, 12% came, 59 open). In the medical list a row is left out when the signal's own building tag names another kind of building. These rows were screened against the TED mirror to 27 Nov 2026 but not looked up one by one on the national portals. The Italian rows carry the date 30 Sep 2026, the last month of the open-data file this lane holds; a works lot published after that month would not have been seen. The likelihood of a young signal is close to the rule's hit rate for its slice, so the card's back-test is the number to read beside it; this lane's test says likelihoods above 40% ran ten to twenty-five points too high on 31 Dec 2025.

**Medical and lab**

| # | Buyer | What | Likelihood | Window | Signal (trace) | Rule | Rule's back-test (card) | Bundle |
|---|---|---|---|---|---|---|---|---|
| 1 | PROVINCIA AUTONOMA DI BOLZANO (ITA) | [community health house] design lot CIG BD2D27ED91 (procedura negoziata senza p… | 69% | 2026-11-29 to 2028-09-29, most likely 2027-05-19 | [2026-09-30](https://dettaglio-cig.anticorruzione.it/cig/BD2D27ED91) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-3dd00612da04` |
| 2 | AZIENDA SANITARIA OSPEDALIERA SS. ANTONIO E B… (ITA) | [hospital] design lot CIG BD25145A44 (affidamento diretto): PROGETTO ESECUTIVO,… | 69% | 2026-11-29 to 2028-09-29, most likely 2027-05-19 | [2026-09-30](https://dettaglio-cig.anticorruzione.it/cig/BD25145A44) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-bad181d41383` |
| 3 | AZIENDA PROVINCIALE PER I SERVIZI SANITARI (ITA) | [hospital] design lot CIG BD23299A97 (affidamento diretto): PROGETTAZIONE ESECU… | 69% | 2026-11-29 to 2028-09-28, most likely 2027-05-18 | [2026-09-29](https://dettaglio-cig.anticorruzione.it/cig/BD23299A97) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-e2559f23e370` |
| 4 | AZIENDA SOCIO-SANITARIA TERRITORIALE (ASST) O… (ITA) | [hospital] design lot CIG BC02146A63 (affidamento diretto): D.G.R. N. XII/5077… | 69% | 2026-11-29 to 2028-09-27, most likely 2027-05-17 | [2026-09-28](https://dettaglio-cig.anticorruzione.it/cig/BC02146A63) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-4063d13ed0e8` |
| 5 | COMUNE DI PESCANTINA (ITA) | [hospital] design lot CIG BD184DBA2F (affidamento diretto): AFFIDAMENTO DEL SER… | 69% | 2026-11-29 to 2028-09-24, most likely 2027-05-16 | [2026-09-25](https://dettaglio-cig.anticorruzione.it/cig/BD184DBA2F) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-cd59c545224c` |
| 6 | AZIENDA SANITARIA TERRITORIALE DI ASCOLI PICE… (ITA) | [hospital] design lot CIG BD0AB35E3B (affidamento diretto): PFTE PER LA REINGEG… | 69% | 2026-11-29 to 2028-09-21, most likely 2027-05-15 | [2026-09-22](https://dettaglio-cig.anticorruzione.it/cig/BD0AB35E3B) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-13210e1f47da` |
| 7 | AZIENDA SANITARIA LOCALE N. 2 LANCIANO - VAST… (ITA) | [hospital] design lot CIG BD084E3EC3 (affidamento diretto): SERVIZIO DI ARCHITE… | 69% | 2026-11-29 to 2028-09-20, most likely 2027-05-14 | [2026-09-21](https://dettaglio-cig.anticorruzione.it/cig/BD084E3EC3) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-42a92034cb49` |
| 8 | PROVINCIA AUTONOMA DI TRENTO (ITA) | [hospital] design lot CIG BD05661D9F (affidamento diretto): OA-94 COLLETTORE IN… | 69% | 2026-11-29 to 2028-09-20, most likely 2027-05-14 | [2026-09-21](https://dettaglio-cig.anticorruzione.it/cig/BD05661D9F) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-50858e98d385` |
| 9 | COMUNE VALDAONE (ITA) | [hospital] design lot CIG BD05121886 (affidamento diretto): REDAZIONE DI PRATIC… | 69% | 2026-11-29 to 2028-09-17, most likely 2027-05-13 | [2026-09-18](https://dettaglio-cig.anticorruzione.it/cig/BD05121886) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-8a8cf02c3d5f` |
| 10 | PROVVEDITORATO INTERREGIONALE ALLE OO. PP. TO… (ITA) | [hospital] design lot CIG BD03B5F405 (affidamento diretto): SERVIZIO DI SORVEGL… | 69% | 2026-11-29 to 2028-09-17, most likely 2027-05-13 | [2026-09-18](https://dettaglio-cig.anticorruzione.it/cig/BD03B5F405) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-09887bb56226` |
| 11 | CORTE DI APPELLO DI L'AQUILA (ITA) | [hospital] design lot CIG BD03D15D75 (affidamento diretto): SERVIZI DI PROGETTA… | 69% | 2026-11-29 to 2028-09-17, most likely 2027-05-13 | [2026-09-18](https://dettaglio-cig.anticorruzione.it/cig/BD03D15D75) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-cbef91a8bcc5` |
| 12 | COMUNE DI CELLINO ATTANASIO (ITA) | [hospital] design lot CIG BCE6D711BC (affidamento diretto): INTERVENTO DI SOMMA… | 68% | 2026-11-29 to 2028-09-15, most likely 2027-05-12 | [2026-09-16](https://dettaglio-cig.anticorruzione.it/cig/BCE6D711BC) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-adb6cd575d5a` |
| 13 | COMUNE DI SANT ARCANGELO (ITA) | [hospital] design lot CIG BCF6C8B5F2 (affidamento diretto): AFFIDAMENTO INCARIC… | 68% | 2026-11-29 to 2028-09-14, most likely 2027-05-11 | [2026-09-15](https://dettaglio-cig.anticorruzione.it/cig/BCF6C8B5F2) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-fe1157b1a0ba` |
| 14 | AZIENDA SOCIO SANITARIA LOCALE N.1 DI SASSARI (ITA) | [community health house] design lot CIG BCE7C2EB4D (affidamento diretto): PI41… | 68% | 2026-11-29 to 2028-09-08, most likely 2027-05-08 | [2026-09-09](https://dettaglio-cig.anticorruzione.it/cig/BCE7C2EB4D) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-d14f00491cae` |
| 15 | COMUNE DI SASSOCORVARO AUDITORE (ITA) | [hospital] design lot CIG BCE04E9EAB (affidamento diretto): INCARICO PER LA PRO… | 68% | 2026-11-29 to 2028-09-07, most likely 2027-05-07 | [2026-09-08](https://dettaglio-cig.anticorruzione.it/cig/BCE04E9EAB) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-d7bfa3fa5206` |
| 16 | AZIENDA USL RMF (ITA) | [hospital] design lot CIG BCDC83135E (affidamento diretto): DOCFAP RADIOTERAPIA… | 68% | 2026-11-29 to 2028-09-03, most likely 2027-05-06 | [2026-09-04](https://dettaglio-cig.anticorruzione.it/cig/BCDC83135E) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-e528cc88114f` |
| 17 | COMUNE DI CASTAGNETO PO (ITA) | [hospital] design lot CIG BCD8B9E695 (affidamento diretto): MANUTENZIONE STRAOR… | 68% | 2026-11-29 to 2028-09-02, most likely 2027-05-06 | [2026-09-03](https://dettaglio-cig.anticorruzione.it/cig/BCD8B9E695) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-9cd6852e1156` |
| 18 | AZIENDA SANITARIA LOCALE TO4 (ITA) | [hospital] design lot CIG BCCFB695B6 (affidamento diretto): SERVIZI DI INGEGNER… | 68% | 2026-11-29 to 2028-08-31, most likely 2027-05-04 | [2026-09-01](https://dettaglio-cig.anticorruzione.it/cig/BCCFB695B6) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-6a4f040c38c7` |
| 19 | COMUNE DI SORA (ITA) | [hospital] design lot CIG BCCFF0E7A5 (affidamento diretto): PROGETTO DI MESSA I… | 68% | 2026-11-29 to 2028-08-31, most likely 2027-05-04 | [2026-09-01](https://dettaglio-cig.anticorruzione.it/cig/BCCFF0E7A5) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-294ea260d973` |
| 20 | AZIENDA SANITARIA LOCALE BI (ITA) | [hospital] design lot CIG BCCD4696A7 (affidamento diretto): SERVIZIO DI INGEGNE… | 68% | 2026-11-29 to 2028-08-30, most likely 2027-05-03 | [2026-08-31](https://dettaglio-cig.anticorruzione.it/cig/BCCD4696A7) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-b721306d0b2c` |

**Construction**

| # | Buyer | What | Likelihood | Window | Signal (trace) | Rule | Rule's back-test (card) | Bundle |
|---|---|---|---|---|---|---|---|---|
| 1 | Ředitelství silnic a dálnic s. p. (CZE) | Procedure cancelled: JHC Oprava poruchy vozovky na mostech ev.č. 24-012.1, 24-0… | 66% | 2026-11-29 to 2027-04-24, most likely 2026-11-29 | [2026-10-26](https://tenderarena.cz/dodavatel/zakazka/921137) | R2 | 4,510 of 8,500 (53%) | `evidence/w4cd-czsk-cz-cancel-relaunch/W4FC-52ebaaad4b3b` |
| 2 | Miejskie Przedsiębiorstwo Wodociągów i Kanali… (POL) | Wymiana sieci wodociągowej L ca 1421 m metodą bezwykopową (kraking statyczny) w… | 65% | 2026-11-29 to 2027-05-26, most likely 2026-12-11 | [2026-11-27](https://ted.europa.eu/en/notice/-/detail/827482-2026) | R3 | 25,967 of 89,604 (29%) | `evidence/w4f-cancelled-same-object-all/W4FC-cb8452f649a0` |
| 3 | Powiat Pruszkowski (POL) | Wykonanie kompletnej dokumentacji technicznej przebudowy/rozbudowy drogi powiat… | 65% | 2026-11-29 to 2027-05-26, most likely 2026-12-11 | [2026-11-27](https://ted.europa.eu/en/notice/-/detail/825361-2026) | R3 | 25,967 of 89,604 (29%) | `evidence/w4f-cancelled-same-object-all/W4FC-cb6e7c02100c` |
| 4 | Správa silnic Moravskoslezského kraje, příspě… (CZE) | Procedure cancelled: PD, dozor projektanta, koordinátor BOZP po dobu přípravy s… | 63% | 2026-11-29 to 2027-04-21, most likely 2026-11-29 | [2026-10-23](https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-26-V00024053) | R2 | 4,510 of 8,500 (53%) | `evidence/w4cd-czsk-cz-cancel-relaunch/W4FC-c573474ce37d` |
| 5 | Cēsu novada pašvaldība (LVA) | Gājēju celiņa izbūve un lietus ūdens novadīšanas risinājuma izbūve līdz Vinteru… | 62% | 2026-11-30 to 2027-05-22, most likely 2026-12-17 | [2026-11-23](https://ted.europa.eu/en/notice/-/detail/811482-2026) | R3 | 25,967 of 89,604 (29%) | `evidence/w4f-cancelled-same-object-all/W4FC-a6ba7253b719` |
| 6 | Ropažu novada pašvaldība (LVA) | Būvniecības ieceres dokumentāciju izstrāde, būvdarbi un autoruzraudzība Garkaln… | 62% | 2026-11-30 to 2027-05-22, most likely 2026-12-17 | [2026-11-23](https://ted.europa.eu/en/notice/-/detail/811919-2026) | R3 | 25,967 of 89,604 (29%) | `evidence/w4f-cancelled-same-object-all/W4FC-e46668add8c7` |
| 7 | SEC Region Spółka z Ograniczoną Odpowiedzialn… (POL) | Realizacja zadań inwestycyjnych – Choszczno | 62% | 2026-11-30 to 2027-05-24, most likely 2026-12-12 | [2026-11-25](https://ted.europa.eu/en/notice/-/detail/817909-2026) | R3 | 25,967 of 89,604 (29%) | `evidence/w4f-cancelled-same-object-all/W4FC-c0f683e124a8` |
| 8 | Ministerstvo obrany (CZE) | Procedure cancelled: AP2026 146 – Skříňové trezory | 61% | 2026-11-29 to 2027-04-20, most likely 2026-11-29 | [2026-10-22](https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-26-V00030776) | R2 | 4,510 of 8,500 (53%) | `evidence/w4cd-czsk-cz-cancel-relaunch/W4FC-594b5f71e194` |
| 9 | Státní léčebné lázně Janské Lázně, státní pod… (CZE) | Procedure cancelled: Dodávka a montáž saunové kabiny a kabiny parní sauny | 61% | 2026-11-29 to 2027-04-19, most likely 2026-11-29 | [2026-10-21](https://tenderarena.cz/dodavatel/zakazka/919951) | R2 | 4,510 of 8,500 (53%) | `evidence/w4cd-czsk-cz-cancel-relaunch/W4FC-a46ec131ce7c` |
| 10 | JTH Idea a. s. (CZE) | Procedure cancelled: JTH Idea a.s. - Administrativní budova a hala E | 61% | 2026-11-29 to 2027-04-19, most likely 2026-11-29 | [2026-10-21](https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-26-V00017709) | R2 | 4,510 of 8,500 (53%) | `evidence/w4cd-czsk-cz-cancel-relaunch/W4FC-0545e2851bbe` |
| 11 | COMUNE DI PIETRASANTA (ITA) | [gym/sport] design lot CIG BD2677ADAC (affidamento diretto): PROCEDURA LETT. B)… | 61% | 2026-11-29 to 2028-09-29, most likely 2027-01-27 | [2026-09-30](https://dettaglio-cig.anticorruzione.it/cig/BD2677ADAC) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-817ea89d0e16` |
| 12 | COMUNE DI CUCCIAGO (ITA) | [gym/sport] design lot CIG BD2616DF65 (affidamento diretto): INCARICO PER PROGE… | 61% | 2026-11-29 to 2028-09-29, most likely 2027-01-27 | [2026-09-30](https://dettaglio-cig.anticorruzione.it/cig/BD2616DF65) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-268a834c42e2` |
| 13 | COMUNE DI PRIMIERO SAN MARTINO DI CASTROZZA (ITA) | [town hall/offices] design lot CIG BD291C5468 (affidamento diretto): REALIZZAZI… | 61% | 2026-11-29 to 2028-09-29, most likely 2027-01-27 | [2026-09-30](https://dettaglio-cig.anticorruzione.it/cig/BD291C5468) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-4c2b8d18c7aa` |
| 14 | COMUNE DI MIGLIERINA (ITA) | [school] design lot CIG BD254356D7 (affidamento diretto): INTERVENTI DI MESSA I… | 61% | 2026-11-29 to 2028-09-29, most likely 2027-01-27 | [2026-09-30](https://dettaglio-cig.anticorruzione.it/cig/BD254356D7) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-78a91f6a6c22` |
| 15 | COMUNE DI CHIUSAFORTE (ITA) | [school] design lot CIG BD24EE32E3 (affidamento diretto): LAVORI DI COMPLETAMEN… | 61% | 2026-11-29 to 2028-09-29, most likely 2027-01-27 | [2026-09-30](https://dettaglio-cig.anticorruzione.it/cig/BD24EE32E3) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-39a6d348cb3d` |
| 16 | COMUNE DI ARESE (ITA) | [school] design lot CIG BD2980E432 (affidamento diretto): PROGETTAZIONE ESECUTI… | 61% | 2026-11-29 to 2028-09-29, most likely 2027-01-27 | [2026-09-30](https://dettaglio-cig.anticorruzione.it/cig/BD2980E432) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-a85ab47cfde9` |
| 17 | COMUNE DI ROCCARAINOLA (ITA) | [school] design lot CIG BD0379B87F (affidamento diretto): AFFIDAMENTI SERVIZI D… | 61% | 2026-11-29 to 2028-09-29, most likely 2027-01-27 | [2026-09-30](https://dettaglio-cig.anticorruzione.it/cig/BD0379B87F) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-9dd9d8a4bc15` |
| 18 | COMUNE DI TREVIGNANO ROMANO (ITA) | [school] design lot CIG BD251FE2F1 (affidamento diretto): DIREZIONE LAVORI PER… | 61% | 2026-11-29 to 2028-09-29, most likely 2027-01-27 | [2026-09-30](https://dettaglio-cig.anticorruzione.it/cig/BD251FE2F1) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-0be786062bfd` |
| 19 | COMUNE DI FONTE (ITA) | [school] design lot CIG BD299DE31A (affidamento diretto): AFFIDAMENTO INDAGINI… | 61% | 2026-11-29 to 2028-09-29, most likely 2027-01-27 | [2026-09-30](https://dettaglio-cig.anticorruzione.it/cig/BD299DE31A) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-2e5da8f7715b` |
| 20 | COMUNE DI INTROD (ITA) | [gym/sport] design lot CIG BD272E8C49 (affidamento diretto): AFFIDAMENTO DEL SE… | 61% | 2026-11-29 to 2028-09-29, most likely 2027-01-27 | [2026-09-30](https://dettaglio-cig.anticorruzione.it/cig/BD272E8C49) | R1 | 16,389 of 28,538 (57%) | `evidence/w4bs-it-design-lot-works-buildings-anylot/W4FC-8bacd7a1c657` |

The rules:

- **R1** `w4bs-it-design-lot-works-buildings-anylot` (PROVEN card): If the first tender lot quoting a project code is a design-service lot for a public building, expect a works lot in another procedure (any procedure, direct awards included) quoting the same code within 730 days. Back-test on the card: 16,389 of 28,538 followed (57%), matched on the exact code, which cannot be quoted by chance (the card's random-day figure, 98%, counts any works lot of the same buyer and is not a like-for-like baseline). This lane's test of 31 Dec 2025: said 23% for 5,233 open signals, 25% came. Where it said 50% or more that day: 26 signals, said 64%, 11 came (42%).
- **R2** `w4cd-czsk-cz-cancel-relaunch` (PARTIAL card): If a Czech contracting authority cancels a whole procedure, expect a new call from the same authority whose title starts with the same 30 characters within 180 days. Back-test on the card: 4,510 of 8,500 followed (53%), against 18.1% for the same buyers on random days. This lane's test of 31 Dec 2025: said 13% for 1,182 open signals, 15% came. Where it said 50% or more that day: 16 signals, said 58%, 11 came (69%).
- **R3** `w4f-cancelled-same-object-all` (PARTIAL card): If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Back-test on the card: 25,967 of 89,604 followed (29%), against 9.0% for the same buyers on random days. This lane's test of 31 Dec 2025: said 9% for 11,928 open signals, 9% came. Where it said 50% or more that day: 58 signals, said 55%, 29 came (50%).

## How a likelihood is made

1. **Only measured signals carry a number.** A signal is scored when its Signal Lab card is PROVEN, or PARTIAL with a complete event list, at least 30 scoreable signals and a rate above chance (organisation joins: the lower end of the lift interval over a random day of the same buyer is above 1.0; identifier joins: the hit rate is above 1% with 95% confidence, since a code cannot be quoted by chance). Everything else is "watch, not scored".
2. **Same kind, same slice.** For each open signal we take the past signals of the same signal in the same sector and country, split by whether the buyer had such a call in the window before the signal. If that slice has fewer than 30 signals still under watch, we go one step wider (country only, then sector only, then the whole signal) and the row says which slice was used.
3. **Silence counts.** The likelihood is the share of those past signals that were still silent after as many days as this one and then got their tender before the window closed. A prior notice that is 300 days old without a call is not a 74% case any more.
4. **Nothing beyond what was watched.** If a slice has only been watched for 400 days, the likelihood covers 400 days, not the full window.
5. **Several signals on the same purchase**: all are shown on the row. The row's likelihood is the highest single measured rate, never a sum or a product, because no combination has been measured.
6. **Window**: earliest, most likely and latest are the 10th, 50th and 90th percentile of the measured remaining lead in the slice, counted from today.
7. **One row per purchase**: same buyer and same object (or same buyer and CPV class where the rule works on the class; the identifier where the rule joins on a code).

## Calibration proof: the forecast redone on two past days

For each cut day we used only signals published up to that day and only tenders published up to that day to fit the rates, made the forecast for every signal still open, and then counted which tenders were published by 27 Nov 2026.

**Which method, chosen on the 30 Jun 2025 cut only** (lower error is better):

| Method | Signals (30 Jun 2025) | Said | Happened | Squared error | Said (31 Dec 2025) | Happened | Squared error |
|---|---|---|---|---|---|---|---|
| Plain hit rate of the signal's card | 1,302,102 | 25.1% | 9.3% | 0.1179 | 24.4% | 6.6% | 0.1123 |
| Hit rate of the sector and country slice | 1,302,102 | 23.2% | 8.9% | 0.1085 | 22.4% | 6.4% | 0.1046 |
| Slice rate, given the days of silence so far | 1,260,794 | 9.5% | 9.3% | 0.0715 | 8.9% | 6.8% | 0.0581 |
| Same, split by whether the buyer had such a call before (chosen) | 1,260,794 | 9.2% | 9.3% | 0.0704 | 8.6% | 6.7% | 0.0569 |

**Cut 30 Jun 2025, before any correction:**

| We said | Signals | Mean likelihood given | Got their tender | Share that got it | Gap (points) |
|---|---|---|---|---|---|
| 0-10% | 872,802 | 3.0% | 28,819 | 3.3% | +0.3 |
| 10-20% | 217,430 | 14.0% | 29,524 | 13.6% | -0.4 |
| 20-40% | 115,916 | 28.0% | 31,660 | 27.3% | -0.7 |
| 40-60% | 45,413 | 44.8% | 21,268 | 46.8% | +2.0 |
| 60-80% | 7,821 | 67.8% | 4,573 | 58.5% | -9.3 |
| 80-100% | 1,412 | 83.4% | 990 | 70.1% | -13.3 |

Bands that were badly off on this cut (100 or more signals and more than 5 points off): 60-80% (said 68%, got 58%), 80-100% (said 83%, got 70%). We said too much at the top. **So we recalibrated, using this earlier cut only**: a monotone correction curve (40 equal-sized groups of the 30 Jun 2025 forecasts, pooled so that the curve never goes down) maps the raw likelihood to the share that actually came. The later cut is the test of that correction.

**Cut 31 Dec 2025, with the correction from the earlier cut (the test):**

| We said | Signals | Mean likelihood given | Got their tender | Share that got it | Gap (points) |
|---|---|---|---|---|---|
| 0-10% | 767,110 | 2.9% | 19,185 | 2.5% | -0.4 |
| 10-20% | 134,800 | 13.7% | 15,874 | 11.8% | -1.9 |
| 20-40% | 96,282 | 28.4% | 20,403 | 21.2% | -7.3 |
| 40-60% | 28,151 | 48.7% | 9,995 | 35.5% | -13.2 |
| 60%+ | 10,081 | 69.3% | 4,390 | 43.5% | -25.8 |

The 60%+ band is the 60 to 80% and 80 to 100% bands together. Alone, 80 to 100% has only 708 signals on this cut: said 84%, got 75% (531 of 708). We said too much there as well.

Same cut without the correction, for comparison:

| We said | Signals | Mean likelihood given | Got their tender | Share that got it | Gap (points) |
|---|---|---|---|---|---|
| 0-10% | 751,083 | 2.6% | 17,661 | 2.4% | -0.2 |
| 10-20% | 155,292 | 14.0% | 18,103 | 11.7% | -2.4 |
| 20-40% | 85,849 | 28.4% | 18,019 | 21.0% | -7.4 |
| 40-60% | 34,116 | 47.9% | 11,671 | 34.2% | -13.6 |
| 60%+ | 10,084 | 70.4% | 4,393 | 43.6% | -26.8 |

Squared error on the 31 Dec 2025 cut: 0.0567 with the correction, 0.0569 without, 0.1123 for the plain card hit rate.

**By sector (31 Dec 2025 cut):**

| Sector | Signals | We said | Got their tender |
|---|---|---|---|
| other | 405,895 | 8.7% | 6.9% |
| construction | 344,185 | 8.3% | 6.6% |
| medical | 108,067 | 9.9% | 7.4% |
| it | 67,579 | 7.3% | 4.9% |
| transport | 55,851 | 7.9% | 6.6% |
| energy | 29,173 | 11.8% | 8.7% |
| lab | 25,674 | 7.8% | 5.8% |

**By country (31 Dec 2025 cut), the depth countries first, then the largest:**

| Country | Signals | We said | Got their tender |
|---|---|---|---|
| FIN | 14,189 | 9.6% | 9.8% |
| USA | 30,823 | 6.4% | 6.3% |
| ITA | 196,902 | 7.0% | 6.1% |
| ESP | 50,031 | 6.9% | 6.4% |
| CZE | 52,216 | 3.5% | 3.7% |
| POL | 143,645 | 15.5% | 11.2% |
| FRA | 70,694 | 6.8% | 5.1% |
| DEU | 59,281 | 4.9% | 4.1% |
| PER | 36,522 | 9.1% | 9.2% |
| SRB | 31,166 | 25.7% | 2.2% |
| ROU | 26,679 | 12.2% | 11.0% |
| BGR | 24,635 | 10.2% | 9.3% |
| LVA | 22,522 | 8.9% | 8.2% |
| GBR | 21,507 | 12.3% | 12.8% |
| KOR | 18,308 | 10.9% | 7.4% |
| TWN | 16,930 | 8.1% | 7.2% |

**Signals where the forecast was more than 5 points off on the 31 Dec 2025 cut** (40 or more open signals). Read their rows with this in mind:

| Signal | Open signals | We said | Got their tender |
|---|---|---|---|
| `ua-plan-ahead` | 71 | 48.6% | 97.2% |
| `ua-plan-ahead30` | 71 | 48.6% | 97.2% |
| `w4us-vdot-24m-adschedule` | 112 | 32.9% | 72.3% |
| `rs-plan-lines-energy` | 1,196 | 34.6% | 1.5% |
| `w4bs-iewb-wb-prequal-contract-award` | 70 | 7.5% | 40.0% |
| `rs-plan-lines` | 15,878 | 33.8% | 1.9% |
| `rs-plan-lines-it` | 1,533 | 31.4% | 2.0% |
| `rs-plan-lines-design` | 1,505 | 32.2% | 3.0% |
| `rs-plan-lines-transport` | 919 | 28.3% | 1.8% |
| `rs-plan-lines-construction` | 1,984 | 26.2% | 1.4% |
| `w4-exhaust-pin-planned-date-country-irl` | 66 | 25.0% | 4.5% |
| `w4bs-it-school-ranking-works-anylot` | 215 | 21.1% | 0.9% |
| `w4-exhaust-mkt-es-placsp-consult` | 123 | 40.2% | 20.3% |
| `rs-plan-lines-medlab` | 2,372 | 20.1% | 1.4% |

## The signals that carry a number

Bench verdict and key numbers per signal (card numbers; the hit rate is over all scoreable past signals, the baseline is the same buyer on a random day or the stated control). "Open today" are signals inside their window with no tender yet; "rows" are the forecast rows this signal leads; "expected" is the sum of their likelihoods.

| Signal | Verdict | n | Hit rate | Baseline | Lift | Median lead | Open today | Rows | Expected | 31 Dec 2025 cut: said / got (n) | Chance left after 0 / 30 / 90 / 180 silent days |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Peru: investment code (CUI) declared viable, then a SEACE procedure u… `codes-pe-cui` | PROVEN | 46,525 | 29% | 55% | 1.79 | 247 d | 34,898 | 34,898 | 5622 | 10% / 10% (34,493) | 29% / 28% / 26% / 21% |
| Contract end date as a date: the same object, close to the stated end… `w4f-contract-end-same-object-timing-all` | PARTIAL | 60,453 | 32% | 21% | 1.55 | 267 d | 71,250 | 41,721 | 4949 | 18% / 16% (48,747) | 33% / 29% / 22% / 5% |
| Italy: design contract with a project code (CUP), then the works tend… `w4-precursors-it-design-works-invited` | PARTIAL | 57,377 | 32% | 89% | 1.03 | 211 d | 21,389 | 20,887 | 3239 | 11% / 10% (24,802) | 33% / 31% / 26% / 21% |
| Contract end date as a date: the same object, close to the stated end… `contract-end-same-object-timing-whole-title` | PROVEN | 60,453 | 21% | 12% | 1.78 | 274 d | 36,436 | 11,786 | 1473 | 12% / 11% (55,095) | 21% / 20% / 13% / 3% |
| Italy: design lot for roads, water, land safety, parks or cemeteries… `w4bs-it-design-lot-works-infrastructure` | PROVEN | 30,026 | 30% | 86% | 1.04 | 238 d | 9,803 | 9,784 | 1465 | 10% / 9% (11,052) | 30% / 28% / 25% / 21% |
| Italy: design lot for a public building -> works lot quoting the same… `w4bs-it-design-lot-works-buildings-anylot` | PROVEN | 28,538 | 57% | 98% | 1.02 | 139 d | 4,622 | 4,561 | 1423 | 23% / 25% (5,233) | 60% / 56% / 47% / 36% |
| Korea: KONEPS pre-specification before goods tenders `w4-exhaust-jpkr-kr-prespec-goods` | PARTIAL | 33,781 | 69% | 1% | 60.84 | 8 d | 3,245 | 3,242 | 1316 | 24% / 20% (2,420) | 68% / 9% / - / - |
| TED next-notice field: the buyer names only a year, half-year or seas… `w4-exhaust-bt95-stated-year-or-half` | PARTIAL | 9,146 | 48% | 40% | 1.20 | 805 d | 5,222 | 4,505 | 1118 | 30% / 21% (2,659) | 43% / 39% / 35% / 24% |
| TED prior notice, then a call that names it or carries the same buyer… `w4-funnel-pin-linked-call` | PROVEN | 27,924 | 40% | 89% | 1.08 | 50 d | 13,039 | 10,714 | 1064 | 10% / 9% (13,559) | 37% / 31% / 14% / 6% |
| A tender ends with no winner, and the same object comes back: every s… `w4f-cancelled-same-object-all` | PARTIAL | 89,604 | 29% | 9% | 3.21 | 25 d | 13,200 | 10,310 | 1000 | 9% / 9% (11,928) | 29% / 15% / 7% / - |
| The buyer announces its plan: a TED prior information notice, then th… `w4f-ted-prior-notices-same-object` | PROVEN | 55,606 | 43% | 9% | 4.83 | 45 d | 11,695 | 8,841 | 889 | 11% / 10% (12,578) | 41% / 33% / 16% / 7% |
| UK: preliminary market engagement notices (Find a Tender UK2), same p… `w4-exhaust-mkt-uk2-ocid-with-value` | PROVEN | 3,631 | 55% | n/a | n/a | 98 d | 3,160 | 2,965 | 864 | 27% / 26% (2,603) | 54% / 50% / 37% / 22% |
| EU (TED): same rule without the first-appearance filter `w4-precursors-ted-design-works-allnames` | PARTIAL | 25,644 | 9% | 4% | 2.10 | 357 d | 17,226 | 16,563 | 784 | 3% / 3% (17,890) | 9% / 9% / 8% / 7% |
| France: design contract (maîtrise d'œuvre) in the contract register,… `w4-precursors-fr-moe-works` | PROVEN | 24,310 | 14% | 2% | 7.48 | 312 d | 11,964 | 11,936 | 714 | 6% / 4% (14,693) | 12% / 12% / 12% / 10% |
| Italy: project code (CUP) registered for a services project of EUR 21… `w4f-it-cup-services` | PARTIAL | 22,208 | 9% | 37% | 2.12 | 113 d | 23,162 | 22,768 | 679 | 3% / 2% (22,516) | 9% / 7% / 5% / 4% |
| France: call for a designer (maîtrise d'œuvre) on BOAMP, then the wor… `w4-precursors-fr-boamp-moe-call-works` | PROVEN | 37,466 | 19% | 3% | 6.57 | 409 d | 7,043 | 6,622 | 652 | 8% / 6% (8,498) | 18% / 18% / 18% / 16% |
| EU (TED): a design, study or design-contest contract names a project,… `w4-precursors-ted-design-works` | PARTIAL | 23,915 | 7% | 2% | 3.60 | 408 d | 15,836 | 15,317 | 630 | 3% / 3% (16,574) | 7% / 7% / 6% / 6% |
| TED next-notice field: the buyer names a day, month or quarter `w4-exhaust-bt95-stated-month-or-quarter` | PROVEN | 17,162 | 57% | 35% | 1.61 | 378 d | 2,968 | 2,290 | 605 | 23% / 15% (2,421) | 56% / 50% / 34% / - |
| Korea: KONEPS pre-specification before tenders, all business types (e… `w4-exhaust-jpkr-kr-prespec-all` | PARTIAL | 37,864 | 75% | 1% | 92.19 | 7 d | 1,179 | 1,175 | 570 | 32% / 29% (925) | 74% / 9% / - / - |
| United States: SAM.gov sources-sought notice, then a solicitation of… `w4f-us-sam-sources-sought-office-title` | PROVEN | 39,242 | 29% | 4% | 7.16 | 48 d | 7,734 | 7,704 | 554 | 7% / 8% (8,225) | 29% / 22% / 10% / 5% |
| Spain: minor contract for the design of a named project, then the ten… `w4-precursors-ptes-es-design` | PROVEN | 11,897 | 17% | 4% | 4.96 | 212 d | 9,160 | 7,203 | 510 | 6% / 6% (8,690) | 18% / 16% / 13% / 10% |
| Greece: Public Investment Programme project code (ενάριθμος) in the F… `codes-gr-pde` | PROVEN | 1,385 | 36% | n/a | n/a | 117 d | 2,388 | 2,387 | 500 | 18% / 22% (1,506) | 38% / 35% / 27% / 16% |
| Czechia: design-documentation contracts in the contract register `w4-precursors-czsk-design` | PARTIAL | 16,241 | 11% | 2% | 4.71 | 330 d | 9,811 | 9,772 | 472 | 4% / 4% (10,438) | 10% / 10% / 9% / 8% |
| Greece: EU-fund project code (MIS / Κωδικός ΟΠΣ) in inclusion decisio… `codes-gr-mis` | PROVEN | 6,218 | 23% | 100% | 1.00 | 160 d | 3,320 | 3,294 | 427 | 10% / 19% (4,112) | 29% / 27% / 22% / 15% |
| Korea: KONEPS pre-specification before medical and laboratory tenders `w4-exhaust-jpkr-kr-prespec-medlab` | PARTIAL | 21,027 | 76% | 1% | 57.88 | 8 d | 763 | 755 | 394 | no open signals then | 80% / 13% / - / - |
| Japan: survey/design order forecast (発注の見通し（業務）) on PPI, notice plann… `w4pw-jp-ppi-design-forecast` | PROVEN | 3,038 | 51% | 1% | 63.89 | 42 d | 837 | 830 | 366 | no open signals then | 53% / 38% / 10% / - |
| France: award notice for a design contract (maîtrise d'œuvre) on BOAM… `w4-precursors-fr-boamp-moe-award-works` | PROVEN | 15,591 | 22% | 3% | 7.73 | 358 d | 3,221 | 3,179 | 365 | 9% / 7% (3,540) | 22% / 22% / 21% / 19% |
| Italy: project code (CUP) registered for a works project of EUR 2.16m… `w4f-it-cup-works-design` | PARTIAL | 5,968 | 15% | 33% | 2.31 | 230 d | 5,443 | 5,073 | 354 | 7% / 6% (5,981) | 14% / 12% / 11% / 9% |
| Korea: KONEPS order plan before medical and laboratory tenders `w4-exhaust-jpkr-kr-orderplan-medlab` | PARTIAL | 31,310 | 44% | 2% | 21.77 | 8 d | 3,800 | 3,618 | 354 | 8% / 4% (2,903) | 43% / 7% / 1% / - |
| Japan: survey/design order forecast with planned notice month -> tend… `w4pw-jp-ppi-design-forecast-planned` | PROVEN | 3,185 | 45% | 1% | 57.44 | 39 d | 1,009 | 1,007 | 348 | no open signals then | 49% / 35% / - / - |
| TED prior notices with a planned date (same title start) `w4-exhaust-pin-planned-date-all-same-object` | PROVEN | 30,213 | 41% | 4% | 9.64 | 36 d | 3,156 | 1,703 | 313 | 17% / 15% (3,273) | 38% / 28% / 8% / - |
| Finland: a prior notice or market consultation on Hilma, then the buy… `w4f-fi-hilma-prior-notices-same-object` | PROVEN | 9,099 | 36% | 3% | 12.76 | 80 d | 2,107 | 1,857 | 310 | 14% / 15% (1,796) | 36% / 34% / 21% / 8% |
| Japan: works order forecast with planned notice month -> tender notic… `w4pw-jp-ppi-works-forecast-planned` | PROVEN | 2,511 | 51% | 1% | 71.42 | 47 d | 794 | 794 | 309 | no open signals then | 57% / 46% / - / - |
| Japan: survey/design order forecast, notice planned within 4 months -… `w4pw-jp-ppi-design-forecast-civil` | PROVEN | 1,911 | 53% | 1% | 74.66 | 41 d | 644 | 641 | 305 | no open signals then | 54% / 39% / 10% / - |
| Italy: project code (CUP) registered for a supplies project of EUR 21… `w4f-it-cup-supplies` | PARTIAL | 4,225 | 23% | 32% | 2.44 | 66 d | 4,128 | 3,977 | 297 | 8% / 7% (4,731) | 22% / 17% / 13% / 10% |
| Taiwan: public request for reference information from suppliers (PCC)… `w4-exhaust-tw-rfi-org-high` | PROVEN | 5,033 | 55% | 98% | 1.02 | 38 d | 856 | 840 | 297 | 36% / 30% (669) | 56% / 42% / - / - |
| Italy: design lot for a public building -> works lot quoting the same… `w4bs-it-design-lot-works-buildings` | PROVEN | 28,538 | 34% | 88% | 1.03 | 177 d | 6,749 | 2,121 | 296 | 11% / 12% (7,458) | 36% / 34% / 28% / 21% |
| TED BT-95: the buyer states when the next tender comes (next-tender w… `recurrence-bt95-next-tender-wording` | PROVEN | 835 | 66% | 41% | 1.62 | 357 d | 1,677 | 496 | 265 | 49% / 42% (269) | 67% / 62% / 44% / - |
| Taiwan: public review of tender documents (PCC), every sector `w4-exhaust-tw-public-review-all` | PARTIAL | 6,952 | 78% | 94% | 1.05 | 17 d | 714 | 443 | 264 | 49% / 43% (185) | 77% / 46% / - / - |
| UK: preliminary market engagement notices (Find a Tender UK2), same p… `w4-exhaust-mkt-uk2-ocid` | PROVEN | 5,437 | 42% | n/a | n/a | 99 d | 5,460 | 1,642 | 260 | 17% / 18% (4,333) | 39% / 36% / 27% / 13% |
| Korea: KONEPS order plan before goods tenders (every 7th plan number) `w4-exhaust-jpkr-kr-orderplan-goods` | PARTIAL | 31,570 | 30% | 2% | 14.73 | 8 d | 4,358 | 4,155 | 259 | 6% / 3% (3,503) | 31% / 5% / 1% / - |
| Netherlands: market consultations on TenderNed (national notices, 202… `w4-exhaust-mkt-nl-tenderned-consult` | PARTIAL | 3,755 | 50% | 42% | 1.19 | 107 d | 750 | 615 | 259 | 37% / 41% (629) | 66% / 61% / 51% / 31% |
| TED prior notices with a planned date (same 8-digit CPV) `w4-exhaust-pin-planned-date-all-cpv8` | PROVEN | 30,786 | 66% | 27% | 2.46 | 36 d | 2,223 | 651 | 257 | 35% / 31% (2,318) | 64% / 47% / 18% / - |
| Korea: KONEPS order plan before tenders, all business types (every 20… `w4-exhaust-jpkr-kr-orderplan-all` | PARTIAL | 36,663 | 34% | 2% | 22.59 | 7 d | 3,813 | 3,540 | 256 | 7% / 4% (3,404) | 35% / 6% / 1% / - |
| Latvia: EIS procurement plan lines (seen before any tender is linked) `lv-plan-eis-line` | PROVEN | 26,397 | 21% | 97% | 1.03 | 61 d | 8,410 | 8,367 | 251 | 3% / 3% (7,304) | 21% / 14% / 9% / 5% |
| TED next-notice field, all sectors and countries, 2021 to 2026 `w4-exhaust-bt95-next-notice-all` | PARTIAL | 34,942 | 44% | 30% | 1.47 | 524 d | 7,745 | 1,079 | 249 | 22% / 15% (5,543) | 42% / 36% / 23% / - |
| Czechia: a procedure is cancelled in the national register (incl. bel… `w4cd-czsk-cz-cancel-relaunch` | PARTIAL | 8,500 | 53% | 18% | 2.93 | 13 d | 1,646 | 1,503 | 245 | 13% / 15% (1,182) | 52% / 23% / 9% / - |
| Italy: works lot for a public building -> furniture or equipment supp… `w4bs-it-works-lot-fitout-buildings` | PARTIAL | 15,236 | 5% | 62% | 1.29 | 458 d | 6,965 | 6,851 | 245 | 2% / 4% (7,086) | 6% / 6% / 6% / 5% |
| Italy: project code (CUP) registered for a works project of EUR 5,404… `w4f-it-cup-works-large` | PARTIAL | 3,019 | 20% | 41% | 2.05 | 192 d | 2,256 | 2,088 | 234 | 9% / 8% (2,673) | 22% / 21% / 16% / 12% |
| Korea: KONEPS order plan published a month or more ahead, all busines… `w4-exhaust-jpkr-kr-orderplan-all-ahead` | PROVEN | 26,869 | 21% | 4% | 4.32 | 73 d | 3,577 | 3,516 | 234 | 9% / 5% (2,667) | 22% / 15% / 9% / 1% |
| United States: SAM.gov sources-sought notice, then the solicitation w… `w4f-us-sam-sources-sought` | PROVEN | 39,322 | 14% | 97% | 1.01 | 40 d | 9,266 | 8,763 | 221 | 2% / 2% (9,691) | 13% / 9% / 4% / 1% |
| Italy: project-verification contract with a project code (CUP), then… `w4-precursors-it-verif-works-invited` | PROVEN | 3,020 | 47% | 92% | 1.04 | 126 d | 1,158 | 1,114 | 220 | 14% / 15% (1,458) | 46% / 41% / 35% / 25% |
| Brazil: PCA 2026 line added inside the plan year -> tender `w4pw-br-pca2026-inyear` | PARTIAL | 29,769 | 7% | 5% | 1.43 | 81 d | 5,478 | 5,477 | 219 | no open signals then | 9% / 6% / 4% / - |
| Japan: call for comments on the draft specification before national t… `w4-exhaust-jpkr-jp-comments-05` | PROVEN | 799 | 71% | 5% | 13.83 | 59 d | 365 | 364 | 202 | no open signals then | 69% / 68% / 8% / - |
| United States: SAM.gov presolicitation notice, then the solicitation… `w4f-us-sam-presolicitation` | PARTIAL | 28,829 | 42% | 97% | 1.02 | 19 d | 4,840 | 3,661 | 196 | 4% / 5% (4,736) | 39% / 17% / 4% / 1% |
| Japan: pre-tender notices before national tenders, every item class (… `w4-exhaust-jpkr-jp-pretender-all` | PROVEN | 982 | 59% | 8% | 7.54 | 59 d | 432 | 430 | 195 | no open signals then | 58% / 57% / 6% / - |
| United States: DHS acquisition forecast records, matched to SAM.gov n… `us-dhs-acquisition-forecast-title-words` | PARTIAL | 4,255 | 40% | 28% | 1.40 | 85 d | 1,197 | 1,180 | 189 | 15% / 15% (1,486) | 38% / 33% / 24% / 16% |
| Portugal: design contract for a named project, then the tender (Porta… `w4-precursors-ptes-design` | PROVEN | 9,868 | 16% | 2% | 8.83 | 341 d | 2,821 | 2,247 | 183 | 6% / 4% (3,256) | 15% / 15% / 13% / 12% |
| TED tender that failed as a whole, then a call that names it or carri… `w4-funnel-failed-linked-call` | PARTIAL | 40,412 | 4% | 88% | 1.09 | 18 d | 29,110 | 12,608 | 177 | 1% / 0% (28,150) | 4% / 2% / 1% / 0% |
| EU: design contest for a named building, then the works call 18 to 36… `w4bs-eu-design-contest-works-m18-36` | PARTIAL | 2,375 | 11% | 9% | 1.23 | 859 d | 1,871 | 1,737 | 176 | 5% / 3% (1,748) | 12% / 12% / 10% / 9% |
| Korea: KONEPS order plan published a month or more ahead, goods `w4-exhaust-jpkr-kr-orderplan-goods-ahead` | PARTIAL | 15,891 | 21% | 8% | 2.44 | 39 d | 2,212 | 1,849 | 170 | 8% / 3% (1,801) | 22% / 11% / 6% / 0% |
| Taiwan: public request for reference information from suppliers (PCC)… `w4-exhaust-tw-rfi-all` | PROVEN | 72,869 | 14% | 94% | 1.04 | 35 d | 6,614 | 2,777 | 166 | 6% / 6% (5,510) | 13% / 9% / - / - |
| Japan: works order forecast (発注の見通し) on PPI, notice planned within 4… `w4pw-jp-ppi-works-forecast` | PROVEN | 2,336 | 58% | 1% | 106.49 | 50 d | 417 | 417 | 164 | no open signals then | 59% / 49% / 18% / - |
| TED prior notices: planned date less than 60 days ahead `w4-exhaust-pin-planned-date-under-two-months-ahead` | PARTIAL | 21,034 | 74% | 30% | 2.48 | 25 d | 795 | 345 | 160 | 41% / 38% (989) | 73% / 57% / 13% / - |
| Brazil: PCA 2026 line added inside the plan year -> tender, other `w4pw-br-pca2026-inyear-other` | PARTIAL | 17,495 | 7% | 5% | 1.46 | 81 d | 3,830 | 3,830 | 153 | no open signals then | 9% / 6% / 3% / - |
| United States: DHS acquisition forecast records, matched to SAM.gov n… `us-dhs-acquisition-forecast-title-words-coast-guard` | PARTIAL | 1,914 | 56% | 40% | 1.39 | 80 d | 630 | 623 | 150 | 24% / 22% (664) | 56% / 47% / 36% / 26% |
| Market consultation notice before the tender `market-consultation-notices` | PROVEN | 753 | 65% | 40% | 1.62 | 86 d | 915 | 519 | 147 | 18% / 20% (506) | 66% / 59% / 46% / 26% |
| UK: pipeline notices, all sectors (Find a Tender UK1) `uk-pipeline-notices-all` | PROVEN | 5,210 | 14% | n/a | n/a | 142 d | 2,899 | 2,364 | 146 | 1% / 2% (4,765) | 15% / 13% / 9% / 6% |
| UK: preliminary market engagement notices (Find a Tender UK2), same p… `w4-exhaust-mkt-uk2-ocid-other` | PROVEN | 3,318 | 46% | n/a | n/a | 98 d | 3,088 | 566 | 144 | 20% / 20% (2,516) | 43% / 39% / 30% / 14% |
| Bulgaria: project number in the UMIS list of operations (public bodie… `codes-bg-umis-operations` | PARTIAL | 5,217 | 10% | 62% | 1.13 | 173 d | 4,074 | 3,848 | 141 | 3% / 3% (4,446) | 9% / 8% / 7% / 5% |
| Japan: pre-tender notices before national tenders, sector IT (100-day… `w4-exhaust-jpkr-jp-pretender-sector-it` | PROVEN | 525 | 53% | 8% | 6.59 | 63 d | 326 | 326 | 141 | no open signals then | 51% / 50% / 6% / - |
| Italy: works programme lines planned for the first year and not yet t… `it-plan-works-lines-2025-not-yet-tendered` | PROVEN | 36,301 | 16% | 86% | 1.04 | 157 d | 2,814 | 2,560 | 126 | 7% / 5% (28,681) | 16% / 14% / 11% / 8% |
| Norway: advisory notices on Doffin also sent to TED, same object (com… `w4-exhaust-portal-no-doffin-advisory-sent-to-ted-same-object` | PROVEN | 3,374 | 43% | 9% | 4.59 | 100 d | 904 | 487 | 119 | 20% / 23% (812) | 43% / 40% / 31% / 15% |
| TED market consultation, then a call that names it or carries the sam… `w4-funnel-consultation-linked-call` | PROVEN | 753 | 16% | 88% | 1.05 | 113 d | 1,560 | 998 | 118 | 6% / 5% (763) | 17% / 15% / 11% / 5% |
| USA: Department of Veterans Affairs: design notice with a project num… `w3-us-pz-va-design-notice` | MEASURED by lane w3-us-patient-zero, no lab card | 999 | 13% | 0% | 135.11 | 147 d | 974 | 974 | 115 | no open signals then |  |
| Czechia: EU-fund list of operations, all beneficiaries `cz-eu-fund-operations-all` | PARTIAL | 24,133 | 2% | 54% | 1.20 | 123 d | 14,515 | 14,474 | 113 | 1% / 0% (19,052) | 2% / 2% / 1% / 1% |
| Spain: research agency equipment grants (EQC code), lists of 2021, 20… `w4f-es-eqc-grants-all` | PROVEN | 532 | 52% | 84% | 1.15 | 310 d | 249 | 247 | 111 | 21% / 19% (186) | 52% / 52% / 52% / 49% |
| World Bank procurement plans: new goods lines under Request for Bids `w4df-wbplan-goods-rfb` | PROVEN | 5,794 | 40% | 16% | 5.32 | 54 d | 1,085 | 737 | 108 | 10% / 11% (1,251) | 40% / 31% / 19% / 9% |
| Generic or biosimilar application under EMA evaluation: buyers that t… `w4s-excl-ema-under-evaluation` | PARTIAL | 2,984 | 11% | 9% | 1.29 | 389 d | 2,157 | 2,028 | 104 | 4% / 1% (1,639) | 9% / 9% / 9% / 9% |
| Taiwan: public request for reference information from suppliers (PCC)… `w4-exhaust-tw-rfi-services` | PROVEN | 23,050 | 16% | 93% | 1.04 | 35 d | 2,508 | 1,189 | 101 | 7% / 7% (1,958) | 16% / 9% / - / - |
| Japan: works order forecast, notice planned within 4 months -> tender… `w4pw-jp-ppi-works-forecast-construction` | PROVEN | 1,432 | 59% | 1% | 93.53 | 49 d | 242 | 233 | 95 | no open signals then | 60% / 49% / 17% / - |
| EU (TED): a project-management or site-supervision contract names a p… `w4-precursors-ted-pm-works` | PARTIAL | 4,781 | 7% | 2% | 3.74 | 274 d | 3,261 | 2,671 | 94 | 2% / 2% (3,325) | 7% / 6% / 6% / 4% |
| World Bank procurement plans: every new works line under Request for… `w4df-wbplan-works-rfb-all` | PARTIAL | 5,992 | 42% | 15% | 5.66 | 24 d | 1,294 | 864 | 88 | 8% / 11% (1,299) | 40% / 26% / 13% / 7% |
| Poland: plan lines that were public at least 30 days before their pla… `pl-plan-early-lines` | PROVEN | 47,886 | 44% | 98% | 1.02 | 180 d | 349 | 318 | 84 | 20% / 11% (7,954) | 42% / 39% / 22% / - |
| South Africa: procurement plan lines on eTenders, construction `w4pw-za-plans-construction` | PARTIAL | 2,513 | 7% | 5% | 1.38 | 86 d | 2,654 | 2,654 | 84 | 3% / 4% (586) | 8% / 6% / 4% / 3% |
| Slovakia: approved EU-fund grant applications (ITMS21+ register) `sk-eu-fund-grant-approvals` | PARTIAL | 1,666 | 8% | 73% | 1.01 | 199 d | 2,317 | 2,213 | 76 | 3% / 4% (2,376) | 8% / 8% / 7% / 5% |
| TED tender with some lots left without a winner, then a call that nam… `w4-funnel-no-winner-lots-linked-call` | PARTIAL | 24,059 | 2% | 91% | 1.06 | 34 d | 17,560 | 9,268 | 74 | 0% / 0% (17,056) | 2% / 1% / 1% / 0% |
| Scotland: prior information and planned-procurement notices on Public… `w4-exhaust-mkt-sco-pcs-pin` | PROVEN | 2,766 | 45% | 7% | 6.34 | 83 d | 484 | 381 | 74 | 19% / 20% (517) | 45% / 39% / 28% / 13% |
| Sweden: regional procurement plans pooled (3 regions), device, lab an… `se-regions-procurement-plans-pooled` | PARTIAL | 537 | 59% | 42% | 1.38 | 121 d | 199 | 199 | 73 | 14% / 25% (55) | 60% / 55% / 47% / 37% |
| France: design contest for a named building, then the works call 18 t… `w4bs-eu-design-contest-works-fra-m18-36` | PROVEN | 863 | 13% | 8% | 1.69 | 861 d | 628 | 627 | 72 | 7% / 5% (643) | 17% / 16% / 14% / 11% |
| South Africa: procurement plan lines on eTenders, it `w4pw-za-plans-it` | PARTIAL | 1,157 | 10% | 5% | 1.94 | 93 d | 1,729 | 1,729 | 72 | 5% / 0% (280) | 9% / 8% / 6% / 4% |
| Norway: Doffin planning notices (prior information and market consult… `no-doffin-planning-notice-title-three-object-words` | PROVEN | 1,903 | 44% | 7% | 6.55 | 92 d | 528 | 362 | 70 | 19% / 19% (490) | 43% / 40% / 29% / 13% |
| Poland: above-threshold lines (2.x.x) of the yearly procurement plans… `pl-plan-eu-lines-ted` | PARTIAL | 28,642 | 51% | 23% | 2.21 | 66 d | 1,212 | 1,183 | 70 | 13% / 8% (15,986) | 52% / 38% / 31% / 21% |
| South Africa: procurement plan lines on eTenders, transport `w4pw-za-plans-transport` | PARTIAL | 933 | 13% | 10% | 1.40 | 90 d | 1,116 | 1,116 | 69 | 7% / 4% (327) | 12% / 10% / 8% / 5% |
| EU: first works call for a named building, then the fit-out supply ca… `w4bs-eu-first-works-fitout` | PARTIAL | 1,692 | 13% | 6% | 2.19 | 281 d | 1,581 | 1,326 | 68 | 4% / 4% (1,354) | 12% / 11% / 9% / 8% |
| China (Zhejiang): published procurement intentions for medical imagin… `cn-zhejiang-procurement-intentions` | PARTIAL | 3,363 | 72% | 51% | 1.42 | 47 d | 151 | 151 | 67 | 44% / 27% (156) | 72% / 64% / 38% / - |
| UK: planned procurement notices (Find a Tender UK3), same procurement `w4-exhaust-mkt-uk3-ocid` | PROVEN | 786 | 60% | n/a | n/a | 49 d | 437 | 276 | 66 | 22% / 22% (445) | 60% / 48% / 24% / 9% |
| USA, Virginia: 24-month construction advertisement schedule (UPC and… `w4us-vdot-24m-adschedule` | PROVEN | 253 | 75% | 100% | 1.00 | 151 d | 88 | 88 | 63 | 33% / 72% (112) | 74% / 72% / 65% / 56% |
| EU: first works call for a named building, then the building-systems… `w4bs-eu-first-works-systems` | PARTIAL | 2,519 | 19% | 3% | 6.39 | 127 d | 768 | 586 | 60 | 7% / 7% (719) | 19% / 15% / 11% / 8% |
| TED next-notice field: the buyer states an interval (in 12 months, ev… `w4-exhaust-bt95-stated-relative` | PARTIAL | 4,743 | 34% | 27% | 1.26 | 682 d | 976 | 240 | 60 | 15% / 14% (759) | 34% / 25% / 13% / - |
| TED prior notices: planned date at least 60 days ahead, same 8-digit… `w4-exhaust-pin-planned-date-two-months-or-more-ahead-cpv8` | PROVEN | 9,752 | 56% | 33% | 1.70 | 98 d | 1,376 | 181 | 59 | 29% / 24% (1,278) | 57% / 45% / 30% / - |
| TED prior notices with a planned date: construction `w4-exhaust-pin-planned-date-sector-construction` | PARTIAL | 7,901 | 76% | 44% | 1.73 | 26 d | 356 | 132 | 58 | 41% / 38% (477) | 73% / 54% / 19% / - |
| TED prior notices: planned date at least 90 days ahead `w4-exhaust-pin-planned-date-three-months-or-more-ahead` | PARTIAL | 6,492 | 61% | 43% | 1.42 | 126 d | 1,011 | 211 | 54 | 30% / 24% (921) | 61% / 47% / 32% / - |
| Taiwan: public request for reference information from suppliers (PCC)… `w4-exhaust-tw-rfi-org-mid` | PROVEN | 2,505 | 21% | 95% | 1.04 | 45 d | 475 | 429 | 54 | 12% / 9% (521) | 22% / 16% / - / - |
| Finland: a row on a buyer's own tender calendar, then the call for th… `w4f-fi-buyer-calendars-same-object` | PROVEN | 1,820 | 34% | 6% | 5.45 | 94 d | 634 | 624 | 54 | 23% / 19% (560) | 33% / 27% / 21% / 9% |
| Drug exclusivity ends: buyers that tender drugs by substance tender t… `w4s-excl-ema-substance-buyers` | PARTIAL | 2,249 | 12% | 6% | 1.97 | 280 d | 1,022 | 936 | 54 | 6% / 2% (859) | 10% / 10% / 9% / 8% |
| Generic or biosimilar application under EMA evaluation: German health… `w4s-excl-ema-under-evaluation-de-insurers` | PARTIAL | 898 | 30% | 20% | 1.50 | 360 d | 406 | 406 | 53 | 11% / 6% (336) | 27% / 26% / 25% / 23% |
| EU: first works call for a named building, then the interior-finishin… `w4bs-eu-first-works-finishing` | PARTIAL | 2,519 | 16% | 3% | 5.35 | 126 d | 769 | 597 | 51 | 7% / 5% (729) | 15% / 13% / 10% / 6% |
| Sweden: Trafikverket procurement schedule lines (all kinds) `se-plan-trafikverket-schedule` | PROVEN | 2,549 | 15% | 5% | 3.04 | 151 d | 774 | 544 | 51 | 4% / 7% (335) | 16% / 13% / 11% / 7% |
| Poland: every line of the yearly procurement plans (BZP), all sectors `pl-plan-lines-all` | PARTIAL | 133,036 | 46% | 98% | 1.01 | 31 d | 462 | 355 | 50 | 17% / 7% (17,633) | 45% / 30% / 16% / - |
| Interreg 2021-27 cross-border programmes: project number in the progr… `codes-interreg-2127` | PROVEN | 463 | 19% | n/a | n/a | 313 d | 374 | 352 | 50 | 8% / 8% (354) | 19% / 19% / 18% / 15% |
| Finland: a procurement is stopped on Hilma without an award, and the… `w4f-fi-hilma-stopped` | PARTIAL | 5,119 | 45% | 5% | 8.93 | 12 d | 407 | 352 | 49 | 13% / 10% (254) | 47% / 19% / 7% / - |
| EU (TED): an adviser or study contract found by key words names a pro… `w4-precursors-ted-adviser-keywords` | PARTIAL | 1,540 | 12% | 4% | 2.85 | 251 d | 988 | 864 | 48 | 4% / 2% (1,015) | 11% / 9% / 9% / 8% |
| United States: DHS acquisition forecast records, matched to SAM.gov n… `us-dhs-acquisition-forecast-title-words-other-components` | PARTIAL | 2,341 | 26% | 19% | 1.40 | 92 d | 567 | 555 | 47 | 9% / 9% (822) | 26% / 21% / 15% / 10% |
| Taiwan: public review of tender documents (PCC), services (勞務) `w4-exhaust-tw-public-review-services` | PARTIAL | 1,369 | 76% | 94% | 1.05 | 17 d | 444 | 82 | 46 | 46% / 35% (26) | 79% / 44% / - / - |
| Taiwan: public request for reference information from suppliers (PCC)… `w4-exhaust-tw-rfi-goods` | PROVEN | 43,126 | 12% | 95% | 1.04 | 35 d | 3,507 | 971 | 45 | 6% / 5% (2,959) | 12% / 8% / - / - |
| TED: a lot closes with no winner -> same buyer relaunches the same ob… `winners-curse-no-winner-whole-title` | PARTIAL | 18,152 | 16% | 5% | 3.25 | 20 d | 1,649 | 690 | 44 | 6% / 5% (1,628) | 15% / 6% / - / - |
| Italy: works programme lines planned for the first year, programme ye… `it-plan-works-lines-2025` | PARTIAL | 41,119 | 16% | 86% | 1.04 | 152 d | 3,951 | 1,348 | 44 | 7% / 5% (33,326) | 15% / 13% / 10% / 7% |
| Taiwan: public review of tender documents (PCC), works (工程) `w4-exhaust-tw-public-review-works` | PARTIAL | 4,611 | 78% | 94% | 1.06 | 16 d | 178 | 64 | 44 | 49% / 44% (138) | 77% / 44% / - / - |
| USA: Montgomery County, Maryland: contract expiration in the register `w3-us-pz-montgomery-contract-expiry` | MEASURED by lane w3-us-patient-zero, no lab card | 162 | 23% | 6% | 4.13 | 133 d | 189 | 189 | 43 | no open signals then |  |
| Lithuania: project number in the esinvesticijos.lt register (type P p… `codes-lt-esinvesticijos` | PARTIAL | 1,016 | 18% | 78% | 1.12 | 190 d | 776 | 776 | 43 | 8% / 4% (983) | 13% / 12% / 11% / 9% |
| United States: DHS acquisition forecast records, matched to SAM.gov n… `us-dhs-acquisition-forecast-title-three-rarest-words` | PROVEN | 3,490 | 12% | 4% | 2.94 | 100 d | 1,396 | 1,299 | 43 | 4% / 2% (1,671) | 11% / 9% / 7% / 4% |
| Sweden: Region Halland procurement plan, device rows `se-halland-procurement-plan` | PARTIAL | 183 | 48% | 35% | 1.38 | 246 d | 124 | 124 | 39 | 10% / 27% (44) | 48% / 44% / 39% / 35% |
| Drug exclusivity ends: buyers that currently tender drugs by substanc… `w4s-excl-ema-active-buyers` | PARTIAL | 1,867 | 14% | 7% | 2.15 | 291 d | 645 | 581 | 39 | 6% / 3% (591) | 12% / 12% / 11% / 9% |
| Latvia: a tender is opened with a single bid `w4cd-baltbg-lv-one-bid-opening` | PARTIAL | 10,330 | 18% | 6% | 2.91 | 23 d | 587 | 563 | 38 | 6% / 4% (621) | 19% / 8% / - / - |
| TED prior notices: planned date at least 60 days ahead (same title st… `w4-exhaust-pin-planned-date-two-months-or-more-ahead-same-object` | PROVEN | 9,523 | 20% | 4% | 5.44 | 109 d | 2,099 | 359 | 38 | 11% / 8% (1,876) | 21% / 20% / 11% / - |
| EU: first works call for a named building without installation lots,… `w4bs-eu-first-works-systems-apart` | PARTIAL | 1,839 | 16% | 3% | 5.17 | 156 d | 559 | 344 | 37 | 7% / 7% (517) | 15% / 13% / 10% / 8% |
| Massachusetts: school authority invites a school into the accelerated… `w4us-msba-repair-invite-construction` | PROVEN | 311 | 62% | 15% | 4.19 | 430 d | 78 | 78 | 36 | 31% / 25% (142) | 60% / 60% / 60% / 59% |
| Japan: survey/design order forecast, notice planned within 4 months -… `w4pw-jp-ppi-design-forecast-survey` | PROVEN | 402 | 51% | 2% | 22.97 | 44 d | 88 | 88 | 36 | no open signals then | 53% / 37% / 12% / - |
| USA, North Carolina: row in the 12 Month Tentative Letting List befor… `w4us-ncdot-12m-letlist` | PROVEN | 1,080 | 58% | 100% | 1.00 | 150 d | 97 | 75 | 35 | 25% / 38% (184) | 59% / 57% / 52% / 35% |
| Drug exclusivity ends: first-ever call for the substance from buyers… `w4s-excl-ema-active-buyers-new` | PARTIAL | 1,755 | 12% | 4% | 3.30 | 300 d | 627 | 564 | 35 | 6% / 2% (571) | 10% / 10% / 9% / 9% |
| Spain: preliminary market consultations on PLACSP, then a call on PLA… `w4-exhaust-mkt-es-placsp-consult` | PARTIAL | 907 | 73% | 56% | 1.30 | 88 d | 121 | 96 | 35 | 40% / 20% (123) | 72% / 66% / 58% / 37% |
| Portugal: design review contract for a named project, then the tender… `w4-precursors-ptes-review` | PROVEN | 1,237 | 31% | 4% | 8.74 | 204 d | 344 | 279 | 35 | 8% / 8% (517) | 32% / 31% / 26% / 21% |
| Taiwan: public request for reference information from suppliers (PCC)… `w4-exhaust-tw-rfi-works` | PROVEN | 6,693 | 19% | 93% | 1.03 | 31 d | 599 | 220 | 34 | 8% / 8% (593) | 21% / 11% / - / - |
| World Bank procurement plans: new works lines under Request for Bids,… `w4df-wbplan-works-rfb` | PARTIAL | 3,744 | 37% | 16% | 5.42 | 33 d | 791 | 401 | 34 | 7% / 11% (947) | 38% / 25% / 13% / 7% |
| TED prior notice, then a call under the same buyer reference number `w4-funnel-pin-same-reference-call` | PROVEN | 27,924 | 19% | 89% | 1.08 | 60 d | 16,336 | 998 | 34 | 4% / 4% (17,357) | 18% / 14% / 6% / 2% |
| Taiwan: public review of tender documents (PCC), goods (財物) `w4-exhaust-tw-public-review-goods` | PARTIAL | 972 | 82% | 96% | 1.04 | 21 d | 92 | 72 | 33 | 48% / 38% (21) | 79% / 56% / - / - |
| Finland: a planned-procurement entry on Hilma, then the buyer's call `w4f-fi-hilma-plan-entries` | PARTIAL | 864 | 68% | 54% | 1.25 | 49 d | 231 | 134 | 33 | 20% / 28% (188) | 66% / 56% / 37% / 22% |
| Canada (federal), new portal: cancelled call for tenders, then a new… `ca-canadabuys-cancelled-call-same-solicitation-root-new-portal` | PARTIAL | 1,152 | 42% | 42% | 2.32 | 39 d | 304 | 264 | 33 | 12% / 9% (270) | 39% / 29% / 13% / 6% |
| Spain: prior information notices on the national platform (PLACSP) th… `w4-exhaust-portal-es-placsp-national-prior-notice-same-object` | PARTIAL | 3,374 | 29% | 11% | 2.72 | 46 d | 1,177 | 603 | 33 | 10% / 7% (1,000) | 26% / 18% / 10% / 7% |
| EU (TED): a design contest names a project, then the works tender `w4-precursors-ted-contest-works` | PARTIAL | 2,047 | 5% | 3% | 2.07 | 509 d | 1,255 | 829 | 32 | 2% / 2% (1,364) | 6% / 5% / 5% / 4% |
| Finland (Hilma): same rule without the first-appearance filter `w4-precursors-fi-hilma-design-works-allnames` | PROVEN | 955 | 25% | 9% | 2.88 | 326 d | 343 | 299 | 32 | 9% / 10% (385) | 25% / 24% / 22% / 21% |
| Germany: first works call for a planned named building -> interior fi… `w4bs-de-works-finishing` | PARTIAL | 803 | 42% | 13% | 3.21 | 153 d | 151 | 141 | 32 | 19% / 21% (183) | 40% / 37% / 33% / 23% |
| Norway: market-dialogue, supplier-conference and RFI notices on Doffi… `w4-exhaust-mkt-no-doffin-dialogue-sent-to-ted` | PROVEN | 1,967 | 40% | 9% | 4.49 | 110 d | 439 | 155 | 32 | 18% / 22% (396) | 38% / 37% / 29% / 14% |
| Norway: Doffin notices of a cancelled competition or no contract conc… `no-doffin-cancelled-competition-relaunch-title-three-words` | PARTIAL | 1,344 | 44% | 10% | 4.46 | 26 d | 280 | 243 | 31 | 11% / 12% (267) | 44% / 26% / 14% / 8% |
| TED prior notice that a later call formally names `w4-funnel-pin-named-by-call` | PROVEN | 27,924 | 32% | 89% | 1.08 | 46 d | 13,894 | 534 | 30 | 7% / 6% (14,769) | 31% / 23% / 9% / 4% |
| Germany: first works call for a planned named building -> building-sy… `w4bs-de-works-tga` | PARTIAL | 803 | 51% | 12% | 4.34 | 80 d | 140 | 131 | 30 | 19% / 23% (154) | 50% / 40% / 33% / 21% |
| Czechia: tender-administration contracts in the contract register `w4-precursors-czsk-admin` | PROVEN | 1,034 | 33% | 2% | 16.99 | 66 d | 346 | 335 | 30 | 8% / 11% (371) | 34% / 27% / 17% / 9% |
| World Bank procurement plans: new goods lines, Request for Bids, Open… `w4df-wbplan-goods-rfb-int` | PROVEN | 1,106 | 50% | 13% | 7.23 | 69 d | 186 | 143 | 29 | 17% / 20% (225) | 52% / 42% / 30% / 14% |
| Japan: pre-tender notices before national medical and scientific tend… `w4-exhaust-jpkr-jp-pretender-medsci` | PROVEN | 305 | 65% | 10% | 6.69 | 56 d | 56 | 55 | 28 | no open signals then | 65% / 64% / 6% / - |
| Denmark: market-dialogue and hearing notices on udbud.dk, then the ca… `w4-exhaust-mkt-dk-udbud-dialogue` | PROVEN | 724 | 48% | 7% | 7.01 | 75 d | 242 | 140 | 28 | 20% / 17% (212) | 47% / 43% / 27% / 14% |
| Canada (federal): request for information, then the call for tenders… `ca-canadabuys-rfi-same-solicitation-root` | PARTIAL | 3,547 | 22% | 86% | 1.15 | 136 d | 373 | 324 | 27 | 7% / 4% (346) | 21% / 20% / 15% / 9% |
| Sweden: Trafikverket procurement schedule, lines marked decided and b… `se-plan-trafikverket-schedule-firm` | PROVEN | 579 | 36% | 7% | 5.25 | 112 d | 176 | 103 | 27 | 7% / 5% (61) | 37% / 33% / 24% / 15% |
| Spain: prior information notice on the national platform, not sent to… `w4-exhaust-portal-es-placsp-prior-notice-standing-30-days` | PROVEN | 1,459 | 27% | 10% | 2.55 | 56 d | 617 | 381 | 26 | 7% / 6% (527) | 23% / 17% / 9% / 6% |
| Germany: first works call for a named building without installation l… `w4bs-eu-first-works-systems-apart-deu` | PARTIAL | 539 | 33% | 6% | 5.19 | 161 d | 156 | 142 | 26 | 16% / 17% (134) | 34% / 31% / 25% / 18% |
| World Bank: call for a works supervision consultant, then the works t… `wb-supervision-consultant-works` | PARTIAL | 2,875 | 64% | 9% | 6.77 | 86 d | 167 | 167 | 26 | 34% / 26% (191) | 65% / 58% / 46% / 31% |
| Italy: the town executive approves a design for a CUP not yet tendere… `w4dt-it-giunta-project-cup-fresh` | PROVEN | 1,687 | 25% | 95% | 1.00 | 56 d | 402 | 280 | 26 | 8% / 11% (619) | 25% / 19% / 11% / 6% |
| EU directly managed programmes (non-Horizon): grant agreement number… `codes-eu-ft-grant` | PARTIAL | 4,312 | 4% | 78% | 1.02 | 176 d | 1,802 | 1,028 | 26 | 1% / 1% (1,836) | 4% / 4% / 3% / 2% |
| France: first works call of a named building, then a further works ca… `w4bs-fr-works-call-more-works` | PROVEN | 4,381 | 41% | 2% | 18.15 | 90 d | 191 | 186 | 25 | 16% / 14% (377) | 38% / 35% / 22% / 9% |
| USA, New York City: capital project in the Design phase on the Capita… `w4us-nyc-dashboard-phase-730d` | PARTIAL | 231 | 12% | 100% | 1.00 | 485 d | 578 | 229 | 24 | 2% / 5% (202) | 13% / 12% / 11% / 10% |
| TED prior notices: planned date at least 180 days ahead `w4-exhaust-pin-planned-date-six-months-or-more-ahead` | PARTIAL | 2,285 | 58% | 44% | 1.34 | 230 d | 613 | 62 | 24 | 26% / 17% (543) | 57% / 41% / 26% / - |
| Norway: market-dialogue, supplier-conference and RFI notices on Doffi… `w4-exhaust-mkt-no-doffin-dialogue` | PROVEN | 2,325 | 39% | 8% | 4.73 | 107 d | 656 | 104 | 23 | 17% / 19% (535) | 37% / 36% / 27% / 13% |
| Finland (Hilma, EU and national notices): a design or study contract… `w4-precursors-fi-hilma-design-works` | PROVEN | 846 | 19% | 3% | 6.38 | 342 d | 310 | 272 | 23 | 8% / 8% (352) | 21% / 20% / 19% / 16% |
| World Bank: general procurement notice, then the first works tender `wb-gpn-first-works` | PARTIAL | 1,503 | 27% | 35% | 2.06 | 322 d | 274 | 161 | 23 | 12% / 17% (254) | 29% / 28% / 25% / 23% |
| Italy: project-verification contract with a project code (CUP), then… `w4-precursors-it-verif-works-open` | PROVEN | 3,020 | 23% | 72% | 1.05 | 146 d | 1,556 | 397 | 23 | 6% / 5% (1,874) | 22% / 21% / 16% / 11% |
| Finland: a planned-procurement entry on Hilma, then the buyer's call… `w4f-fi-hilma-plan-entries-same-object` | PROVEN | 838 | 18% | 3% | 5.77 | 82 d | 372 | 304 | 23 | 7% / 6% (371) | 18% / 14% / 9% / 6% |
| Drug exclusivity ends: German health insurers tender the substance `w4s-excl-ema-de-insurers` | PARTIAL | 674 | 28% | 18% | 1.56 | 231 d | 189 | 189 | 22 | 12% / 6% (179) | 26% / 26% / 22% / 20% |
| IDB: investment loan approved, then the first works tender quoting th… `idb-approval-first-works` | PARTIAL | 596 | 33% | 35% | 1.56 | 522 d | 144 | 98 | 22 | 10% / 8% (140) | 34% / 33% / 32% / 31% |
| Czechia: public buyers ranked by number of vehicles older than the us… `w4-asset-age-cz-fleet-oldstock` | PARTIAL | 2,304 | 15% | 12% | 1.31 | 127 d | 1,038 | 1,038 | 21 | 2% / 1% (1,000) | 13% / 12% / 9% / 6% |
| Japan: pre-tender notices before national tenders, sector other (100-… `w4-exhaust-jpkr-jp-pretender-sector-other` | PARTIAL | 116 | 63% | 6% | 9.29 | 54 d | 41 | 40 | 21 | no open signals then | 66% / 65% / 3% / - |
| AfDB: project approved, then the first invitation for bids or specifi… `w4df-afdb-approval-site-first-call` | PROVEN | 839 | 17% | n/a | n/a | 390 d | 244 | 212 | 21 | 8% / 7% (259) | 16% / 16% / 15% / 13% |
| UK: adviser contract names a project, then any non-consultancy call f… `w4-precursors-uk-adviser-any` | PARTIAL | 5,219 | 6% | 2% | 2.37 | 250 d | 1,049 | 924 | 21 | 2% / 1% (1,380) | 6% / 5% / 5% / 4% |
| Croatia: procurement plan lines with a public procedure (EOJN RH) `hr-plan-lines` | PROVEN | 2,376 | 49% | 57% | 1.32 | 64 d | 343 | 242 | 20 | 16% / 9% (847) | 48% / 37% / 28% / 17% |
| Italy: a body newly listed in IndicePA (index of public administratio… `orgchg-ita-ipa-birth` | PARTIAL | 1,446 | 49% | 43% | 1.15 | 114 d | 62 | 62 | 20 | 22% / 33% (78) | 50% / 43% / 36% / 22% |
| Australia (federal): planned procurement, then an approach to market… `au-austender-planned-procurement-title-three-words` | PARTIAL | 201 | 37% | 8% | 4.53 | 122 d | 119 | 106 | 20 | 12% / 11% (154) | 40% / 37% / 32% / 16% |
| TED prior notices with a planned date: medical `w4-exhaust-pin-planned-date-sector-medical` | PARTIAL | 3,266 | 85% | 62% | 1.37 | 22 d | 148 | 34 | 19 | 41% / 36% (137) | 81% / 62% / 22% / - |
| World Bank: call for a design or feasibility consultant, then the wor… `wb-design-consultant-works` | PARTIAL | 943 | 59% | 6% | 9.00 | 170 d | 167 | 153 | 19 | 25% / 28% (197) | 62% / 57% / 49% / 42% |
| World Bank: general procurement notice, then the first tender `wb-gpn-first-bid` | PARTIAL | 1,686 | 41% | 16% | 3.44 | 154 d | 110 | 59 | 19 | 23% / 29% (129) | 40% / 37% / 33% / 23% |
| Hospital building works, then imaging equipment `hospital-building-works-then-imaging` | PARTIAL | 6,155 | 31% | 28% | 1.11 | 148 d | 1,686 | 396 | 19 | 9% / 7% (3,509) | 34% / 28% / 22% / 17% |
| Vietnam: planned competitive package with planned quarter -> invitati… `w4pw-vn-khlcnt-open-package-planned` | PARTIAL | 931 | 77% | 64% | 1.48 | 9 d | 29 | 29 | 18 | 37% / 12% (17) | 76% / 23% / - / - |
| World Bank: project enters the pipeline, then the first tender of any… `wb-pipeline-entry-any-bid` | PROVEN | 2,471 | 39% | 21% | 3.32 | 690 d | 192 | 115 | 18 | 13% / 17% (375) | 38% / 38% / 38% / 37% |
| United States: DHS acquisition forecast records, matched to SAM.gov n… `us-dhs-acquisition-forecast-title-three-words-other-components` | PARTIAL | 1,809 | 14% | 7% | 2.03 | 85 d | 495 | 470 | 18 | 4% / 3% (687) | 13% / 10% / 8% / 4% |
| Norway: Doffin planning notices (prior information and market consult… `no-doffin-planning-notice-title-three-words` | PROVEN | 2,749 | 23% | 3% | 8.68 | 90 d | 934 | 203 | 18 | 9% / 8% (863) | 23% / 22% / 13% / 6% |
| Norway: market-dialogue, supplier-conference and RFI notices on Doffi… `w4-exhaust-mkt-no-doffin-dialogue-dialogue-words` | PROVEN | 1,374 | 41% | 10% | 4.09 | 112 d | 406 | 93 | 18 | 18% / 17% (298) | 38% / 37% / 29% / 13% |
| Latvia: a tender is opened and nobody has bid `w4cd-baltbg-lv-zero-bid-opening` | PARTIAL | 1,767 | 58% | 6% | 9.97 | 15 d | 68 | 67 | 18 | 24% / 30% (77) | 58% / 27% / - / - |
| IT end of support: product version seen in a buyer's TED notice while… `w4-asset-age-it-eos-sighting-mid` | PARTIAL | 989 | 17% | 11% | 1.59 | 277 d | 251 | 209 | 17 | 5% / 4% (378) | 18% / 17% / 13% / 10% |
| Drug exclusivity ends: established German insurers tender the substan… `w4s-excl-ema-de-insurers-established` | PARTIAL | 394 | 40% | 20% | 1.97 | 231 d | 88 | 88 | 17 | 21% / 11% (83) | 37% / 37% / 35% / 29% |
| World Bank: appraisal document at board approval, then the first tend… `wb-appraisal-doc-any-bid` | PROVEN | 1,861 | 50% | 16% | 4.09 | 403 d | 122 | 59 | 17 | 23% / 27% (235) | 51% / 50% / 49% / 45% |
| A direct award bridges the time until the new tender `frt-ted-bridge-direct-award` | PARTIAL | 571 | 23% | 16% | 1.41 | 80 d | 247 | 119 | 17 | 9% / 7% (160) | 24% / 20% / 12% / 8% |
| IDB: investment loan approved, then the first goods tender quoting th… `idb-approval-first-goods` | PARTIAL | 1,091 | 20% | 30% | 1.38 | 599 d | 297 | 120 | 16 | 6% / 4% (288) | 21% / 21% / 21% / 20% |
| Japan: pre-tender notices before national tenders, sector medical (10… `w4-exhaust-jpkr-jp-pretender-sector-medical` | PROVEN | 200 | 57% | 12% | 4.58 | 61 d | 38 | 37 | 16 | no open signals then | 57% / 57% / 3% / - |
| EBRD: project summary document -> first consultancy tender on ECEPP w… `w4df-ebrd-psd-consultancy` | PARTIAL | 374 | 36% | 27% | 2.30 | 313 d | 83 | 80 | 15 | 15% / 14% (93) | 36% / 36% / 35% / 30% |
| Brazil: PCA 2026 line added inside the plan year -> tender, construct… `w4pw-br-pca2026-inyear-construction` | PARTIAL | 3,866 | 6% | 3% | 1.81 | 87 d | 354 | 353 | 15 | no open signals then | 9% / 7% / 4% / - |
| Japan: survey/design order forecast, notice planned within 4 months -… `w4pw-jp-ppi-design-forecast-compensation` | PROVEN | 306 | 47% | 0% | 79.18 | 48 d | 45 | 45 | 15 | no open signals then | 49% / 37% / 9% / - |
| UK: preliminary market engagement notices (Find a Tender UK2), same p… `w4-exhaust-mkt-uk2-ocid-medical` | PROVEN | 239 | 41% | n/a | n/a | 132 d | 195 | 77 | 15 | 13% / 23% (168) | 41% / 37% / 32% / 21% |
| Massachusetts: school authority approves the preferred schematic desi… `w4us-msba-preferred-schematic-construction` | PROVEN | 125 | 72% | 5% | 12.78 | 469 d | 29 | 29 | 15 | 36% / 35% (26) | 69% / 69% / 68% / 68% |
| Spain: state water body puts a construction project on public display… `w4pi-es-boe-statewater-display` | PROVEN | 252 | 42% | 2% | 21.60 | 205 d | 60 | 58 | 14 | 16% / 26% (66) | 44% / 44% / 40% / 31% |
| UK: pipeline notices, anchored on the planned tender date stated in t… `uk-pipeline-planned-date` | PROVEN | 921 | 17% | 94% | 1.00 | 121 d | 190 | 139 | 14 | 6% / 6% (666) | 16% / 13% / 9% / 3% |
| France: new public body in a buying category (SIRENE) -> quiet first… `orgchg-fra-sirene-birth-rampup` | PARTIAL | 293 | 69% | 57% | 1.22 | 250 d | 51 | 50 | 14 | 30% / 12% (59) | 65% / 57% / 45% / 37% |
| Taiwan: public request for reference information from suppliers (PCC)… `w4-exhaust-tw-rfi-hospital` | PROVEN | 2,881 | 42% | 99% | 1.01 | 30 d | 172 | 72 | 14 | 22% / 14% (180) | 40% / 26% / - / - |
| Poland: construction works lines of the yearly procurement plans (BZP) `pl-plan-lines-construction` | PARTIAL | 45,843 | 51% | 94% | 1.03 | 36 d | 154 | 77 | 14 | 18% / 9% (5,578) | 51% / 35% / 21% / - |
| UK: planned procurement notices (Find a Tender UK3), same procurement… `w4-exhaust-mkt-uk3-ocid-construction` | PROVEN | 146 | 61% | n/a | n/a | 54 d | 96 | 74 | 14 | 25% / 24% (63) | 59% / 47% / 24% / 13% |
| Romania: Health Programme list of contracted projects (SMIS code) `codes-ro-smis-health` | PARTIAL | 173 | 33% | 91% | 1.01 | 69 d | 226 | 183 | 13 | 6% / 5% (120) | 31% / 26% / 18% / 9% |
| TED prior notices with a planned date: medical (same title start) `w4-exhaust-pin-planned-date-sector-medical-same-object` | PROVEN | 3,166 | 41% | 4% | 10.71 | 37 d | 376 | 88 | 13 | 15% / 16% (380) | 38% / 27% / 7% / - |
| Czechia: feasibility-study contracts in the contract register `w4-precursors-czsk-feas` | PARTIAL | 948 | 10% | 3% | 3.31 | 287 d | 249 | 247 | 13 | 4% / 4% (318) | 9% / 9% / 9% / 8% |
| EBRD: board approval -> first works or goods tender on ECEPP with the… `w4df-ebrd-approval-works-goods` | PARTIAL | 350 | 31% | 25% | 2.53 | 354 d | 90 | 73 | 13 | 11% / 13% (105) | 31% / 29% / 26% / 24% |
| Review body rules that the call itself was unlawful (four countries p… `frt-review-new-competition-ordered` | PROVEN | 472 | 36% | 17% | 2.07 | 144 d | 87 | 81 | 13 | 13% / 9% (74) | 35% / 31% / 23% / 9% |
| Poland: EU-fund project numbers on dated selection lists (FENG, FENX,… `pl-eu-fund-selection-lists` | PARTIAL | 931 | 5% | 84% | 0.88 | 186 d | 904 | 820 | 13 | 3% / 2% (1,137) | 5% / 5% / 4% / 3% |
| Czechia: any vehicle kind reaching its usual exit age in a public buy… `w4-asset-age-cz-fleet-cohort` | PARTIAL | 552 | 33% | 28% | 1.35 | 165 d | 163 | 163 | 13 | 11% / 11% (340) | 38% / 35% / 29% / 25% |
| England: council Forward Plans, key decisions to start a procurement `w4dt-uk-forward-plan-procure` | PROVEN | 738 | 18% | 4% | 4.89 | 112 d | 173 | 166 | 13 | 6% / 11% (195) | 18% / 15% / 11% / 6% |
| Japan: pre-tender notices before national tenders, sector lab (100-da… `w4-exhaust-jpkr-jp-pretender-sector-lab` | PROVEN | 112 | 80% | 5% | 14.49 | 50 d | 21 | 21 | 13 | no open signals then | 74% / 73% / - / - |
| Massachusetts: school authority authorises the funding agreement for… `w4us-msba-repair-funding-construction` | PROVEN | 285 | 63% | 3% | 22.44 | 119 d | 33 | 33 | 13 | 54% / 59% (37) | 62% / 60% / 51% / 32% |
| TED prior notices with a planned date: LVA `w4-exhaust-pin-planned-date-country-lva` | PARTIAL | 8,803 | 87% | 34% | 2.55 | 18 d | 149 | 29 | 12 | 60% / 61% (300) | 82% / 62% / 11% / - |
| Spain: minor contract for tender documents or a feasibility study, th… `w4-precursors-ptes-es-advice` | PARTIAL | 780 | 8% | 1% | 8.14 | 246 d | 675 | 456 | 12 | 3% / 1% (683) | 8% / 8% / 6% / 4% |
| Hungary: recovery-plan project number of a public body in the registe… `codes-hu-palyazat-rrf` | PARTIAL | 374 | 11% | 72% | 0.95 | 336 d | 403 | 389 | 12 | 4% / 3% (487) | 9% / 9% / 8% / 6% |
| TED prior notices with a planned date: medical, same 8-digit CPV `w4-exhaust-pin-planned-date-sector-medical-cpv8` | PARTIAL | 3,266 | 78% | 51% | 1.54 | 25 d | 189 | 29 | 12 | 36% / 27% (176) | 75% / 55% / 19% / - |
| Drug exclusivity ends: German health insurers that currently publish… `w4s-excl-ema-de-insurers-active` | PARTIAL | 494 | 37% | 19% | 1.93 | 241 d | 61 | 61 | 12 | 18% / 18% (62) | 37% / 37% / 33% / 28% |
| Croatia: recovery-plan (NPOO) project number in funding decisions on… `codes-hr-npoo` | PARTIAL | 1,984 | 6% | 72% | 1.10 | 135 d | 478 | 476 | 12 | 1% / 3% (1,376) | 8% / 7% / 6% / 4% |
| Norway: IT systems and equipment named in municipal investment budget… `no-framsikt-budget-lines-it-equipment` | PARTIAL | 732 | 21% | 15% | 1.41 | 210 d | 222 | 219 | 12 | 11% / 7% (453) | 21% / 20% / 17% / 12% |
| Italy: new works programme lines planned for the first year `it-plan-works-lines-new` | PARTIAL | 21,929 | 15% | 88% | 1.00 | 155 d | 259 | 159 | 11 | 4% / 2% (1,655) | 15% / 13% / 10% / 8% |
| Denmark: market-dialogue and hearing notices on udbud.dk, then the ca… `w4-exhaust-mkt-dk-udbud-dialogue-medical` | PROVEN | 155 | 54% | 5% | 10.27 | 78 d | 52 | 44 | 11 | 31% / 27% (44) | 56% / 54% / 35% / 18% |
| Canada (federal), new portal: request for information, then a call fr… `ca-canadabuys-rfi-title-three-words-new-portal` | PARTIAL | 426 | 23% | 6% | 3.67 | 140 d | 108 | 100 | 11 | 10% / 14% (117) | 25% / 23% / 19% / 11% |
| Massachusetts: voters approve the debt for a named public building, t… `w4us-ma-debt-exclusion-construction` | PROVEN | 433 | 46% | 9% | 4.95 | 231 d | 54 | 54 | 11 | 21% / 25% (64) | 46% / 44% / 41% / 36% |
| Finland: road or rail plan goes on public display `w4pi-fi-roadplan-display` | PARTIAL | 188 | 29% | 12% | 2.33 | 338 d | 124 | 123 | 11 | 8% / 5% (133) | 25% / 25% / 23% / 21% |
| Italy: works programme lines planned for the second or third year `it-plan-works-lines-later-years` | PARTIAL | 37,642 | 2% | 87% | 0.98 | 204 d | 596 | 574 | 11 | 1% / 1% (3,167) | 2% / 2% / 2% / 1% |
| Sweden: Trafikverket procurement schedule, works contracts of 50 mill… `se-plan-trafikverket-schedule-works-big` | PROVEN | 621 | 21% | 8% | 2.41 | 167 d | 193 | 73 | 11 | 5% / 6% (66) | 22% / 21% / 18% / 11% |
| Sweden: Västra Götaland procurement plans, medical, lab and drug rows `se-vgr-procurement-plan-2026` | PARTIAL | 251 | 61% | 44% | 1.38 | 70 d | 37 | 37 | 11 | no open signals then | 61% / 53% / 40% / 22% |
| Norway: market-dialogue, supplier-conference and RFI notices on Doffi… `w4-exhaust-mkt-no-doffin-dialogue-doffin-only` | PROVEN | 358 | 33% | 5% | 6.75 | 93 d | 217 | 55 | 11 | 12% / 12% (139) | 33% / 32% / 22% / 10% |
| ADB: investment project approved, then the first invitation for bids… `w4df-adb-approval-first-call` | PARTIAL | 510 | 37% | 38% | 1.72 | 260 d | 118 | 54 | 11 | 15% / 19% (142) | 37% / 36% / 33% / 28% |
| Poland: Medical Research Agency project numbers `codes-pl-abm` | PROVEN | 237 | 19% | 99% | 1.00 | 328 d | 77 | 77 | 10 | 8% / 8% (62) | 19% / 19% / 19% / 15% |
| Scotland: prior information and planned-procurement notices on Public… `w4-exhaust-mkt-sco-pcs-pin-construction` | PROVEN | 669 | 47% | 7% | 6.21 | 56 d | 105 | 32 | 10 | 15% / 18% (105) | 47% / 38% / 24% / 10% |
| EBRD: project summary document -> first works tender on ECEPP with th… `w4df-ebrd-psd-works` | PARTIAL | 374 | 18% | 25% | 2.44 | 361 d | 98 | 94 | 10 | 7% / 6% (116) | 19% / 18% / 16% / 13% |
| World Bank procurement plans: a line turns Under Review before any no… `w4df-wbplan-under-review` | PROVEN | 590 | 58% | 11% | 8.22 | 34 d | 59 | 43 | 10 | 22% / 23% (47) | 59% / 43% / 20% / - |
| Spain: rail project put on public display for land occupation in the… `w4pi-es-boe-rail-land-display-placsp` | PROVEN | 436 | 41% | 7% | 5.30 | 311 d | 70 | 68 | 10 | 19% / 18% (134) | 38% / 37% / 36% / 33% |
| Denmark: prior notices on udbud.dk that name no dialogue or hearing,… `w4-exhaust-mkt-dk-udbud-prior-no-words` | PROVEN | 266 | 53% | 8% | 6.22 | 65 d | 76 | 58 | 10 | 19% / 24% (74) | 52% / 47% / 27% / 8% |
| Finland: road or rail plan goes on public display (strict name join) `w4pi-fi-roadplan-display-strict` | PARTIAL | 188 | 21% | 8% | 2.51 | 291 d | 128 | 127 | 10 | 7% / 6% (145) | 19% / 18% / 16% / 13% |
| Massachusetts: school authority invites a school into the eligibility… `w4us-msba-eligibility-design-team` | PROVEN | 168 | 84% | 7% | 10.95 | 441 d | 20 | 13 | 10 | 49% / 36% (36) | 79% / 79% / 79% / 78% |
| Finland: invitation to comment on a draft road or rail plan `w4pi-fi-roadplan-consultation` | PARTIAL | 331 | 18% | 10% | 1.88 | 380 d | 122 | 119 | 10 | 6% / 3% (108) | 17% / 16% / 14% / 12% |
| Japan: survey/design order forecast, notice planned within 4 months -… `w4pw-jp-ppi-design-forecast-geology` | PROVEN | 232 | 59% | 1% | 80.17 | 48 d | 22 | 22 | 10 | no open signals then | 61% / 50% / 21% / - |
| Finland: invitation to comment on a draft road or rail plan (strict n… `w4pi-fi-roadplan-consultation-strict` | PARTIAL | 331 | 15% | 8% | 1.90 | 410 d | 122 | 119 | 9 | 5% / 3% (111) | 13% / 13% / 12% / 12% |
| Spain: state road project finally approved in the official gazette (p… `w4pi-es-boe-road-approval-placsp` | PARTIAL | 147 | 38% | 100% | 1.00 | 272 d | 63 | 52 | 9 | 16% / 3% (74) | 34% / 33% / 29% / 24% |
| IDB: project appears in the pipeline (before Board approval), then th… `idb-pipeline-entry-first-works-goods` | PARTIAL | 499 | 30% | 39% | 1.36 | 660 d | 186 | 69 | 9 | 6% / 7% (268) | 28% / 28% / 28% / 27% |
| World Bank: prequalification notice, then the contract award notice f… `w4bs-iewb-wb-prequal-contract-award` | PROVEN | 431 | 22% | 15% | 2.65 | 643 d | 59 | 53 | 9 | 7% / 40% (70) | 27% / 26% / 26% / 26% |
| Chile: 2026 plan, competitive purchase of any planned month, then lic… `w4pw-cl-pac-unit-words-2026-allmonths` | PARTIAL | 2,172 | 12% | 7% | 1.68 | 47 d | 194 | 192 | 9 | no open signals then | 9% / 6% / - / - |
| Finland: 3 or more different public traces on one public building (la… `w3-construction-ground-stack-fi-k3` | MEASURED by lane w3-construction-ground, no lab card | 363 | 17% | 3% | 6.10 | 332 d | 74 | 74 | 9 | no open signals then |  |
| Netherlands: national prior notice (type VAK) whose title announces a… `w4-exhaust-portal-nl-national-prior-notice-consultation-wording-same-object` | PROVEN | 332 | 26% | 5% | 5.33 | 144 d | 82 | 73 | 9 | 12% / 11% (82) | 24% / 24% / 21% / 11% |
| Texas: Transportation Commission aviation minute order -> TxDOT Aviat… `w4us-tx-airport-order-design` | PARTIAL | 162 | 50% | 10% | 4.88 | 73 d | 22 | 22 | 9 | 37% / 38% (21) | 52% / 47% / 31% / 16% |
| Finland: road or rail plan approved `w4pi-fi-roadplan-approval` | PARTIAL | 169 | 29% | 11% | 2.73 | 119 d | 124 | 124 | 9 | 6% / 5% (113) | 24% / 21% / 16% / 11% |
| Norway: market-dialogue, supplier-conference and RFI notices on Doffi… `w4-exhaust-mkt-no-doffin-dialogue-rfi-only` | PROVEN | 951 | 37% | 6% | 6.04 | 103 d | 250 | 47 | 8 | 16% / 22% (237) | 37% / 36% / 25% / 12% |
| World Bank procurement plans: planned notice date re-set to within 60… `w4df-wbplan-date-moved-near` | PARTIAL | 1,421 | 36% | 11% | 7.27 | 39 d | 125 | 71 | 8 | 13% / 11% (171) | 35% / 23% / 12% / - |
| Norway: advisory notices on Doffin not sent to TED, same object `w4-exhaust-portal-no-doffin-national-advisory-same-object` | PROVEN | 1,018 | 26% | 4% | 5.66 | 83 d | 353 | 93 | 8 | 7% / 10% (295) | 25% / 23% / 13% / 6% |
| Finland: 2 or more different public traces on one public building (la… `w3-construction-ground-stack-fi-k2` | MEASURED by lane w3-construction-ground, no lab card | 463 | 16% | 3% | 6.17 | 332 d | 70 | 70 | 8 | no open signals then |  |
| USA, Virginia: Six-Year Improvement Program line whose construction p… `w4us-vdot-syip-newly-underway` | PARTIAL | 49 | 31% | 100% | 1.00 | 200 d | 41 | 38 | 8 | 15% / 0% (4) | 33% / 33% / 30% / 21% |
| Sweden: Trafikverket procurement schedule, works contracts marked dec… `se-plan-trafikverket-schedule-works-firm` | PROVEN | 225 | 41% | 7% | 6.16 | 154 d | 74 | 45 | 8 | 8% / 9% (23) | 40% / 38% / 35% / 24% |
| Brazil: PCA 2026 line added inside the plan year -> tender, lab `w4pw-br-pca2026-inyear-lab` | PARTIAL | 949 | 8% | 5% | 1.79 | 86 d | 184 | 184 | 8 | no open signals then | 9% / 7% / 4% / - |
| Massachusetts: school authority approves project scope and budget, th… `w4us-msba-scope-budget-construction` | PROVEN | 130 | 75% | 5% | 15.25 | 293 d | 18 | 18 | 8 | 49% / 44% (16) | 71% / 71% / 70% / 67% |
| Texas: yearly Aviation Capital Improvement Programme -> TxDOT Aviatio… `w4us-tx-airport-programme` | PROVEN | 210 | 27% | 10% | 2.58 | 218 d | 28 | 28 | 8 | 17% / 20% (74) | 32% / 32% / 30% / 22% |
| Spain: review tribunal upholds an appeal against the tender documents `frt-es-pliegos-annulled` | PROVEN | 272 | 35% | 11% | 3.17 | 144 d | 48 | 45 | 8 | 15% / 13% (39) | 35% / 31% / 24% / 8% |
| TED market consultation, then a call under the same buyer reference n… `w4-funnel-consultation-same-reference-call` | PROVEN | 753 | 14% | 88% | 1.05 | 115 d | 1,587 | 73 | 8 | 5% / 5% (772) | 14% / 13% / 9% / 4% |
| Italy: works programme lines for transport infrastructure, first year… `it-plan-works-lines-transport` | PROVEN | 12,650 | 15% | 89% | 1.00 | 173 d | 111 | 84 | 8 | 5% / 1% (577) | 15% / 13% / 11% / 8% |
| Korea: KONEPS foreign-goods specification before the tender `w4-exhaust-jpkr-kr-fspec` | PARTIAL | 1,342 | 52% | 7% | 7.66 | 33 d | 34 | 34 | 8 | 19% / 13% (30) | 53% / 36% / - / - |
| Chile: plan purchase then licitacion of the same unit with the purcha… `w4pw-cl-pac-unit-words-3` | PARTIAL | 2,996 | 11% | 6% | 1.90 | 90 d | 202 | 193 | 8 | no open signals then | 11% / 9% / 3% / - |
| USA: Illinois public universities: contract end date `w3-us-pz-il-univ-contract-end` | MEASURED by lane w3-us-patient-zero, no lab card | 30 | 20% | 6% | 3.50 | 88 d | 39 | 39 | 8 | no open signals then |  |
| Texas: commission minute order -> TxDOT Aviation Notice to Consultant… `w4us-tx-airport-orderdate-design` | PROVEN | 136 | 57% | 6% | 9.83 | 71 d | 18 | 18 | 8 | 33% / 41% (17) | 59% / 55% / 36% / 18% |
| Finland: road or rail plan approved (strict name join) `w4pi-fi-roadplan-approval-strict` | PARTIAL | 169 | 25% | 7% | 3.30 | 114 d | 128 | 127 | 7 | 6% / 4% (115) | 21% / 17% / 12% / 10% |
| North Carolina: STIP number in the Central Letting files (two dated l… `codes-us-nc-stip-two-lists` | PARTIAL | 1,772 | 17% | 100% | 1.00 | 844 d | 122 | 121 | 7 | 4% / 0% (240) | 16% / 16% / 15% / 14% |
| IT end of support: product version seen in a buyer's TED notice while… `w4-asset-age-it-eos-sighting-strict` | PARTIAL | 989 | 10% | 4% | 2.26 | 181 d | 277 | 189 | 7 | 3% / 1% (398) | 9% / 9% / 6% / 5% |
| Taiwan: public review of tender documents (PCC), budget of TWD 100 mi… `w4-exhaust-tw-public-review-b100m` | PARTIAL | 2,699 | 75% | 95% | 1.04 | 20 d | 51 | 32 | 7 | 46% / 45% (83) | 74% / 47% / - / - |
| Texas: hearing project list -> TxDOT Aviation Notice to Consultants (… `w4us-tx-airport-hearing-design` | PROVEN | 140 | 61% | 7% | 8.21 | 108 d | 16 | 16 | 7 | 32% / 44% (16) | 61% / 61% / 48% / 26% |
| Denmark: market-dialogue and hearing notices on udbud.dk, then the ca… `w4-exhaust-mkt-dk-udbud-dialogue-hearing-title` | PROVEN | 192 | 65% | 5% | 11.66 | 56 d | 52 | 12 | 7 | 29% / 29% (41) | 64% / 59% / 32% / 8% |
| Norway: market-dialogue, supplier-conference and RFI notices on Doffi… `w4-exhaust-mkt-no-doffin-dialogue-other` | PROVEN | 847 | 45% | 7% | 6.02 | 104 d | 245 | 26 | 7 | 20% / 26% (186) | 44% / 42% / 33% / 16% |
| Chile: competitive purchase planned for a later month in the annual p… `w4pw-cl-pac-unit-words` | PARTIAL | 2,996 | 14% | 8% | 1.67 | 88 d | 194 | 187 | 7 | no open signals then | 13% / 10% / 4% / - |
| Chile: plan purchase of any planned procedure type, then licitacion o… `w4pw-cl-pac-unit-words-anyproc` | PARTIAL | 3,305 | 13% | 8% | 1.61 | 88 d | 200 | 193 | 7 | no open signals then | 12% / 9% / 4% / - |
| World Bank: prequalification notice for works, then any works invitat… `w4bs-iewb-wb-prequal-works-project-invitation` | PARTIAL | 188 | 64% | 9% | 7.20 | 276 d | 20 | 20 | 6 | 31% / 30% (23) | 65% / 64% / 60% / 55% |
| Slovakia: first notice of an EIA procedure (intent "zámer", or notice… `w4pi-sk-eia-intent` | PARTIAL | 418 | 11% | 5% | 2.17 | 375 d | 115 | 112 | 6 | 4% / 3% (156) | 10% / 10% / 9% / 9% |
| Netherlands: national prior notices on TenderNed (vooraankondiging, n… `w4-exhaust-portal-nl-national-prior-notice-same-object` | PROVEN | 726 | 32% | 5% | 6.33 | 59 d | 148 | 55 | 6 | 10% / 13% (157) | 33% / 23% / 15% / 9% |
| Italy: design lot for a hospital, community health house or care home… `w4bs-it-design-lot-works-health` | PARTIAL | 3,116 | 28% | 92% | 1.05 | 269 d | 635 | 63 | 6 | 11% / 12% (633) | 28% / 28% / 25% / 22% |
| EBRD: project summary document -> first works or goods tender on ECEP… `w4df-ebrd-psd-works-goods` | PARTIAL | 374 | 29% | 27% | 2.29 | 337 d | 96 | 32 | 6 | 10% / 7% (109) | 28% / 27% / 24% / 21% |
| World Bank procurement plans: a works line is cancelled after its not… `w4df-wbplan-cancelled-then-back-works` | PARTIAL | 866 | 15% | 29% | 2.69 | 92 d | 108 | 58 | 6 | 6% / 1% (231) | 16% / 10% / 8% / 5% |
| Netherlands: other council document titled with a tender `w4dt-frnl-nl-tender-mention` | PARTIAL | 455 | 10% | 6% | 1.82 | 88 d | 176 | 160 | 6 | 4% / 2% (145) | 9% / 7% / 5% / 3% |
| TED prior notices with a planned date: energy `w4-exhaust-pin-planned-date-sector-energy` | PARTIAL | 633 | 69% | 15% | 4.56 | 27 d | 31 | 15 | 6 | 37% / 29% (35) | 67% / 48% / 13% / - |
| Finland: vehicles named in county plans, calendar-year window (sensit… `fi-budget-lines-vehicles-calyear` | PARTIAL | 110 | 45% | 28% | 1.59 | 476 d | 21 | 21 | 6 | 19% / 7% (29) | 44% / 42% / 36% / 34% |
| World Bank procurement plans: a line is cancelled after its notice wa… `w4df-wbplan-cancelled-then-back` | PARTIAL | 2,030 | 11% | 21% | 4.11 | 64 d | 394 | 154 | 6 | 3% / 2% (544) | 12% / 8% / 5% / 3% |
| ADB: a package planned for international or open competitive bidding… `w4df-adb-pam-package-intl-call` | PARTIAL | 397 | 7% | 10% | 9.04 | 413 d | 123 | 98 | 6 | 1% / 3% (287) | 9% / 9% / 8% / 8% |
| France: a new public body appears in the SIRENE register -> its first… `orgchg-fra-sirene-birth` | PARTIAL | 795 | 58% | 52% | 1.12 | 79 d | 33 | 33 | 6 | 19% / 12% (56) | 60% / 48% / 39% / 35% |
| EBRD: project summary document -> first goods tender on ECEPP with th… `w4df-ebrd-psd-goods` | PARTIAL | 374 | 14% | 26% | 2.32 | 308 d | 107 | 95 | 6 | 4% / 2% (118) | 12% / 12% / 10% / 9% |
| World Bank: any project approved, then the first medical or laborator… `wb-appraisal-doc-medlab-goods` | PARTIAL | 1,670 | 9% | 45% | 1.54 | 665 d | 367 | 129 | 6 | 3% / 6% (514) | 9% / 9% / 9% / 9% |
| Finland: 4 or more different public traces on one public building (la… `w3-construction-ground-stack-fi-k4` | MEASURED by lane w3-construction-ground, no lab card | 229 | 21% | 5% | 4.27 | 332 d | 42 | 42 | 6 | no open signals then |  |
| World Bank procurement plans: new medical and laboratory goods lines… `w4df-wbplan-medlab-goods-rfb` | PROVEN | 647 | 31% | 15% | 5.56 | 47 d | 165 | 56 | 6 | 6% / 5% (205) | 32% / 22% / 12% / 5% |
| Slovakia: decision from the EIA screening procedure (rozhodnutie zo z… `w4pi-sk-eia-screening` | PARTIAL | 377 | 14% | 4% | 3.73 | 293 d | 105 | 99 | 6 | 5% / 2% (156) | 12% / 12% / 11% / 9% |
| Italy: purchase programme lines planned for the first year and not ye… `it-plan-purchase-lines-not-yet-tendered` | PARTIAL | 41,932 | 9% | 93% | 1.00 | 137 d | 182 | 139 | 6 | 3% / 0% (2,643) | 9% / 8% / 6% / 4% |
| Andalusia: regional water directorate puts a construction project on… `w4pi-es-and-water-display` | PARTIAL | 70 | 41% | 4% | 9.22 | 342 d | 20 | 19 | 6 | 20% / 15% (13) | 38% / 38% / 38% / 38% |
| China (Shanghai): procurement intentions, tender expected around the… `w4pw-cn-sh-intent-name-planned-month` | PROVEN | 7,249 | 41% | 4% | 10.61 | 45 d | 28 | 28 | 6 | 10% / 10% (166) | 44% / 40% / - / - |
| ADB: investment project approved, then the first goods notice filed u… `w4df-adb-approval-first-goods-w1095` | PARTIAL | 419 | 16% | 64% | 1.20 | 500 d | 221 | 105 | 5 | 4% / 5% (226) | 15% / 14% / 13% / 12% |
| Italy: the town executive approves a design (CUP quoted), then the wo… `w4dt-it-giunta-project-cup` | PARTIAL | 2,076 | 25% | 95% | 1.00 | 56 d | 472 | 78 | 5 | 8% / 10% (704) | 24% / 18% / 10% / 5% |
| Colombia: royalties project approved under a BPIN code, then a compet… `codes-co-bpin-sgr-late30` | PARTIAL | 637 | 19% | 38% | 1.89 | 78 d | 273 | 76 | 5 | 9% / 7% (216) | 18% / 14% / 9% / 3% |
| Spain: appeal against the tender documents not admitted (control clas… `frt-es-pliegos-inadmitted` | PROVEN | 305 | 19% | 6% | 2.94 | 152 d | 69 | 54 | 5 | 7% / 3% (61) | 18% / 14% / 11% / 5% |
| Norway: equipment, IT and vehicle lines of NOK 2 million or more in m… `no-framsikt-budget-lines-min-2m` | PARTIAL | 340 | 32% | 24% | 1.35 | 189 d | 82 | 75 | 5 | 16% / 12% (176) | 33% / 31% / 26% / 21% |
| USA, Georgia: project line in the Board of Regents capital budget req… `w4us-ga-usg-capital-request` | PROVEN | 145 | 56% | 100% | 1.00 | 304 d | 9 | 9 | 5 | 53% / 56% (18) | 55% / 55% / 55% / 55% |
| Finland: vehicles and boats named in county budgets and investment pl… `fi-budget-lines-vehicles` | PARTIAL | 110 | 50% | 34% | 1.47 | 309 d | 21 | 21 | 5 | 21% / 13% (30) | 47% / 44% / 38% / 33% |
| UK: preliminary market engagement notices (Find a Tender UK2), same p… `w4-exhaust-mkt-uk2-ocid-energy` | PROVEN | 81 | 41% | n/a | n/a | 158 d | 80 | 21 | 5 | 12% / 3% (36) | 39% / 37% / 33% / 22% |
| Netherlands: national prior notice (type VAK) without market-consulta… `w4-exhaust-portal-nl-national-prior-notice-plain-same-object` | PARTIAL | 394 | 37% | 5% | 6.82 | 26 d | 66 | 14 | 5 | 9% / 16% (75) | 37% / 23% / 12% / 6% |
| Spain: rail project put on public display for land occupation in the… `w4pi-es-boe-rail-land-display` | PROVEN | 437 | 26% | 3% | 9.03 | 253 d | 78 | 73 | 5 | 9% / 11% (141) | 25% / 25% / 23% / 19% |
| Japan: survey/design order forecast, notice planned within 4 months -… `w4pw-jp-ppi-design-forecast-building` | PROVEN | 187 | 37% | 0% | 141.00 | 35 d | 38 | 38 | 5 | no open signals then | 36% / 26% / 3% / - |
| Poland: works lines public at least 30 days before their planned star… `pl-plan-early-lines-construction` | PROVEN | 16,280 | 34% | 92% | 1.03 | 135 d | 53 | 28 | 5 | 19% / 13% (2,075) | 34% / 30% / 17% / - |
| Colombia: annual purchase plan line, then a process of the same body… `w4pw-co-paa-org-unspsc` | PARTIAL | 11,859 | 47% | 38% | 1.24 | 8 d | 37 | 31 | 5 | 34% / 43% (54) | 43% / 6% / - / - |
| Sweden: Trafikverket procurement schedule, construction works lines `se-plan-trafikverket-schedule-works` | PARTIAL | 1,627 | 10% | 4% | 2.52 | 168 d | 537 | 75 | 5 | 2% / 3% (211) | 10% / 10% / 9% / 6% |
| Taiwan: public review of tender documents (PCC), medical and lab buye… `w4-exhaust-tw-public-review-medlab` | PARTIAL | 628 | 84% | 95% | 1.05 | 16 d | 50 | 9 | 5 | 44% / 38% (8) | 83% / 54% / - / - |
| World Bank: appraisal document at board approval, then the first good… `wb-appraisal-doc-goods` | PROVEN | 1,861 | 39% | 26% | 2.50 | 418 d | 151 | 26 | 5 | 17% / 17% (264) | 37% / 37% / 37% / 35% |
| Japan: works order forecast, notice planned within 4 months -> tender… `w4pw-jp-ppi-works-forecast-it` | PARTIAL | 106 | 57% | 0% | 121.00 | 42 d | 17 | 17 | 4 | no open signals then | 55% / 44% / 8% / - |
| France: first works call for a named building without installation lo… `w4bs-eu-first-works-systems-apart-fra` | PARTIAL | 377 | 12% | 1% | 10.32 | 95 d | 89 | 87 | 4 | 3% / 5% (110) | 11% / 10% / 6% / 4% |
| Italy: decision to contract (determina a contrarre) in the officers'… `w4dt-it-contrarre-object` | PARTIAL | 6,457 | 8% | 1% | 6.05 | 13 d | 99 | 99 | 4 | 3% / 3% (370) | 8% / 2% / - / - |
| Scotland: prior information and planned-procurement notices on Public… `w4-exhaust-mkt-sco-pcs-pin-engagement-words` | PROVEN | 472 | 31% | 6% | 5.00 | 119 d | 128 | 26 | 4 | 14% / 9% (126) | 32% / 30% / 24% / 12% |
| Drug protection ends in Germany: a public list names the substance, i… `w4s-excl-de-patent-end` | PARTIAL | 375 | 12% | 7% | 1.64 | 166 d | 252 | 252 | 4 | no open signals then | 10% / 9% / 9% / 5% |
| Texas: Transportation Commission aviation minute order -> TxDOT Aviat… `w4us-tx-airport-order-works` | PARTIAL | 154 | 33% | 9% | 3.71 | 101 d | 18 | 18 | 4 | 18% / 23% (30) | 35% / 32% / 22% / 13% |
| Finland: 5 or more different public traces on one public building (la… `w3-construction-ground-stack-fi-k5` | MEASURED by lane w3-construction-ground, no lab card | 111 | 30% | 6% | 4.71 | 332 d | 24 | 24 | 4 | no open signals then |  |
| Denmark: market-dialogue and hearing notices on udbud.dk, then the ca… `w4-exhaust-mkt-dk-udbud-dialogue-other` | PROVEN | 352 | 52% | 6% | 8.57 | 70 d | 117 | 12 | 4 | 25% / 20% (91) | 51% / 46% / 26% / 13% |
| Illinois: IDOT's yearly Proposed Airport Improvement Program -> IDOT'… `w4us-il-airport-programme` | PROVEN | 231 | 30% | 14% | 2.16 | 304 d | 41 | 41 | 4 | 16% / 10% (51) | 30% / 30% / 29% / 27% |
| Taiwan: public request for reference information from suppliers (PCC)… `w4-exhaust-tw-rfi-medlab` | PROVEN | 5,294 | 21% | 92% | 1.07 | 35 d | 492 | 69 | 4 | 10% / 7% (422) | 21% / 12% / - / - |
| Scotland: prior information and planned-procurement notices on Public… `w4-exhaust-mkt-sco-pcs-pin-other` | PROVEN | 1,583 | 47% | 7% | 6.69 | 85 d | 266 | 19 | 4 | 20% / 24% (274) | 47% / 42% / 30% / 16% |
| TED prior notices with a planned date: IRL `w4-exhaust-pin-planned-date-country-irl` | PARTIAL | 621 | 40% | 22% | 1.82 | 52 d | 101 | 28 | 4 | 25% / 5% (66) | 36% / 27% / 9% / - |
| TED prior notices with a planned date: lab (same title start) `w4-exhaust-pin-planned-date-sector-lab-same-object` | PROVEN | 893 | 38% | 2% | 17.84 | 41 d | 122 | 35 | 4 | 11% / 8% (106) | 36% / 25% / 7% / - |
| Vietnam: first notice of a plan -> the remaining competitive packages… `w4pw-vn-khlcnt-followon` | PARTIAL | 285 | 85% | 61% | 1.60 | 7 d | 8 | 8 | 4 | 21% / 0% (3) | 81% / 36% / - / - |
| Finland and Denmark pooled: the procurement review body annuls an awa… `review-body-annulments-pooled` | PARTIAL | 277 | 68% | 50% | 1.36 | 58 d | 10 | 10 | 4 | 36% / 23% (22) | 67% / 58% / 38% / 19% |
| Czechia: joint-procurement agreements in the contract register `w4-precursors-czsk-joint` | PARTIAL | 370 | 16% | 4% | 3.61 | 61 d | 158 | 158 | 4 | 4% / 1% (178) | 13% / 9% / 7% / 5% |
| A direct award bridges the time until the new tender, and no call is… `frt-ted-bridge-direct-award-no-call-yet` | PARTIAL | 403 | 13% | 5% | 2.68 | 81 d | 190 | 66 | 4 | 5% / 4% (113) | 11% / 9% / 6% / 3% |
| Denmark: local plan for a public building is adopted `w4pi-dk-localplan-adopted` | PARTIAL | 446 | 6% | 3% | 2.01 | 202 d | 143 | 136 | 4 | 2% / 2% (140) | 6% / 6% / 4% / 3% |
| TED prior notices with a planned date: medical, all countries but Lat… `w4-exhaust-pin-planned-date-sector-medical-outside-latvia` | PARTIAL | 2,104 | 81% | 61% | 1.32 | 29 d | 120 | 7 | 4 | 33% / 29% (108) | 80% / 62% / 34% / - |
| Chile: plan purchase then licitacion of the same unit with the purcha… `w4pw-cl-pac-unit-words-other` | PARTIAL | 1,700 | 15% | 9% | 1.70 | 94 d | 98 | 95 | 4 | no open signals then | 15% / 12% / 5% / - |
| Colombia: royalties project approved under a BPIN code, then a compet… `codes-co-bpin-sgr-regional` | PARTIAL | 152 | 41% | 58% | 1.34 | 59 d | 34 | 25 | 4 | 15% / 10% (30) | 38% / 31% / 20% / 5% |
| UK: preliminary market engagement notices (Find a Tender UK2), same p… `w4-exhaust-mkt-uk2-ocid-construction` | PROVEN | 779 | 41% | n/a | n/a | 83 d | 766 | 12 | 4 | 16% / 15% (589) | 39% / 36% / 26% / 12% |
| World Bank: first procurement plan of a project, then the first goods… `w4df-wbplan-first-plan-goods` | PARTIAL | 3,327 | 23% | 25% | 2.15 | 183 d | 304 | 28 | 4 | 9% / 13% (262) | 23% / 22% / 19% / 12% |
| France (Brittany): council decision to launch a procurement `w4dt-frnl-fr-launch-deliberation` | PROVEN | 413 | 20% | 4% | 4.44 | 31 d | 120 | 86 | 4 | 3% / 4% (155) | 19% / 10% / 6% / 2% |
| Finland: Market Court annuls a procurement award `market-court-annulments` | PARTIAL | 240 | 71% | 52% | 1.37 | 58 d | 9 | 9 | 4 | 38% / 24% (21) | 70% / 61% / 41% / 20% |
| Norway: Doffin planning notices for medical and laboratory purchases,… `no-doffin-planning-notice-medical-lab-title-three-words` | PROVEN | 667 | 25% | 3% | 8.49 | 122 d | 197 | 43 | 4 | 11% / 10% (231) | 27% / 24% / 17% / 9% |
| Catalonia: water agency project put on public display in the official… `w4pi-cat-dogc-water-display` | PROVEN | 100 | 33% | 2% | 15.49 | 406 d | 24 | 19 | 4 | 12% / 0% (28) | 33% / 33% / 32% / 32% |
| Denmark: local plan for a public building goes on display `w4pi-dk-localplan-display` | PARTIAL | 519 | 6% | 3% | 2.09 | 209 d | 152 | 117 | 4 | 2% / 1% (150) | 6% / 6% / 5% / 4% |
| Finland: Yle reports a named public building damaged, closing or movi… `w4sa-fi-yle-building-unusable` | PROVEN | 249 | 25% | 12% | 2.08 | 128 d | 34 | 34 | 4 | 9% / 8% (37) | 23% / 22% / 19% / 10% |
| Texas: hearing project list -> TxDOT Aviation Notice to Bidders (cons… `w4us-tx-airport-hearing-works` | PROVEN | 123 | 47% | 9% | 5.15 | 110 d | 9 | 9 | 4 | 29% / 46% (26) | 53% / 50% / 41% / 26% |
| Colombia: royalties project approved under a BPIN code, then a compet… `codes-co-bpin-sgr-late30-paz` | PROVEN | 481 | 13% | 28% | 2.54 | 94 d | 236 | 53 | 3 | 7% / 7% (184) | 12% / 11% / 8% / 2% |
| Italy: works programme lines planned for the first year (programma tr… `it-plan-works-lines` | PARTIAL | 45,796 | 14% | 88% | 1.00 | 168 d | 488 | 63 | 3 | 4% / 2% (2,702) | 13% / 12% / 9% / 7% |
| TED market consultation that a later call formally names `w4-funnel-consultation-named-by-call` | PARTIAL | 753 | 3% | 88% | 1.05 | 102 d | 1,697 | 49 | 3 | 2% / 1% (814) | 5% / 4% / 3% / 1% |
| Italy: works programme lines planned for the first year and not yet t… `it-plan-works-lines-not-yet-tendered` | PROVEN | 40,487 | 14% | 87% | 1.00 | 170 d | 336 | 43 | 3 | 4% / 2% (1,954) | 13% / 12% / 10% / 8% |
| Sweden: Trafikverket procurement schedule, services (mostly design an… `se-plan-trafikverket-schedule-services-firm` | PROVEN | 314 | 37% | 5% | 6.73 | 63 d | 96 | 36 | 3 | 8% / 7% (29) | 37% / 31% / 19% / 11% |
| Texas: commission minute order -> TxDOT Aviation Notice to Bidders (c… `w4us-tx-airport-orderdate-works` | PROVEN | 122 | 39% | 7% | 5.55 | 100 d | 12 | 11 | 3 | 17% / 30% (23) | 40% / 37% / 28% / 17% |
| France (Brittany): council joins or creates a joint purchasing group `w4dt-frnl-fr-groupement-commandes` | PARTIAL | 504 | 9% | 4% | 2.59 | 45 d | 153 | 99 | 3 | 2% / 2% (171) | 9% / 7% / 5% / 1% |
| Croatia: plan lines for medical and laboratory supplies (CPV 33, 38) `hr-plan-lines-medlab` | PROVEN | 244 | 53% | 73% | 1.23 | 70 d | 79 | 62 | 3 | 33% / 19% (155) | 48% / 38% / 31% / 20% |
| Italy: works programme lines of EUR 1 million or more, first year, no… `it-plan-works-lines-1m` | PROVEN | 12,300 | 14% | 90% | 1.00 | 182 d | 111 | 50 | 3 | 5% / 3% (596) | 13% / 12% / 11% / 8% |
| ADB: investment project approved and its number not yet on the tender… `w4df-adb-approval-new-first-call` | PARTIAL | 370 | 32% | 44% | 1.64 | 284 d | 94 | 18 | 3 | 15% / 19% (112) | 33% / 31% / 28% / 25% |
| Finland: start of planning announced, then the design tender `w4pi-fi-roadplan-start-design` | PARTIAL | 296 | 14% | 5% | 2.77 | 114 d | 60 | 60 | 3 | 6% / 2% (59) | 13% / 12% / 9% / 4% |
| Finland: Market Court annuls a procurement award (all annulments, 202… `frt-fi-mao-annul-all` | PARTIAL | 125 | 50% | 32% | 1.57 | 121 d | 23 | 21 | 3 | 16% / 12% (33) | 45% / 42% / 35% / 22% |
| Tender that failed as a whole, then a new call that formally names it `w4-funnel-failed-named-by-new-call` | PARTIAL | 40,412 | 1% | 88% | 1.09 | 17 d | 29,615 | 246 | 3 | 0% / 0% (28,851) | 2% / 1% / 0% / 0% |
| Finland: 6 or more different public traces on one public building (la… `w3-construction-ground-stack-fi-k6` | MEASURED by lane w3-construction-ground, no lab card | 47 | 28% | 9% | 3.25 | 332 d | 19 | 19 | 3 | no open signals then |  |
| Italy: interior ministry reception project codes (financing decrees),… `codes-it-sai-ted` | PROVEN | 658 | 12% | 37% | 1.51 | 116 d | 86 | 86 | 3 | 6% / 16% (392) | 11% / 11% / 9% / 3% |
| Germany: a call for temporary premises for a named school or public b… `w4sa-de-temp-premises-then-works` | PARTIAL | 296 | 23% | 15% | 1.54 | 102 d | 54 | 54 | 3 | 6% / 2% (60) | 22% / 16% / 13% / 8% |
| Norway: market-dialogue, supplier-conference and RFI notices on Doffi… `w4-exhaust-mkt-no-doffin-dialogue-medical` | PROVEN | 309 | 52% | 15% | 3.37 | 115 d | 65 | 10 | 3 | 21% / 31% (64) | 50% / 47% / 37% / 21% |
| EBRD: a contract named on its own line in a general procurement notic… `w4df-ebrd-gpn-contract-line` | PARTIAL | 453 | 18% | 21% | 4.24 | 68 d | 43 | 39 | 3 | 4% / 3% (31) | 17% / 11% / 8% / 5% |
| Catalonia: water agency project approved (notice in the official gaze… `w4pi-cat-dogc-water-approval` | PARTIAL | 95 | 31% | 0% | 59.00 | 281 d | 25 | 25 | 3 | 11% / 4% (26) | 32% / 31% / 31% / 27% |
| Brazil: PCA 2026 line added inside the plan year -> tender, energy `w4pw-br-pca2026-inyear-energy` | PARTIAL | 734 | 6% | 3% | 2.17 | 74 d | 84 | 84 | 3 | no open signals then | 8% / 6% / 3% / - |
| France: first generic or biosimilar declared marketed, hospital buyer… `w4s-excl-fr-first-copy-marketed` | PARTIAL | 1,103 | 9% | 4% | 2.44 | 150 d | 1,164 | 25 | 3 | 3% / 2% (856) | 8% / 7% / 6% / 4% |
| Finland: Yle reports a named school or daycare damaged, closing or mo… `w4sa-fi-yle-school-unusable` | PROVEN | 147 | 34% | 13% | 2.55 | 126 d | 19 | 19 | 3 | 12% / 15% (20) | 32% / 31% / 25% / 15% |
| Portugal: procurement advice or feasibility study for a named project… `w4-precursors-ptes-advice` | PARTIAL | 491 | 3% | 1% | 4.01 | 281 d | 188 | 160 | 2 | 1% / 0% (176) | 4% / 4% / 3% / 2% |
| Finland: Yle first reports indoor-air, mould or moisture damage in a… `w4sa-fi-yle-indoor-air-damage` | PARTIAL | 139 | 20% | 10% | 1.94 | 165 d | 25 | 25 | 2 | 7% / 14% (22) | 19% / 19% / 14% / 10% |
| Finland: Yle first reports indoor-air, mould or moisture damage in a… `w4sa-fi-yle-indoor-air-damage-schools` | PROVEN | 82 | 33% | 13% | 2.52 | 189 d | 15 | 15 | 2 | 15% / 21% (14) | 31% / 30% / 25% / 21% |
| Massachusetts: school authority invites a district into a feasibility… `w4us-msba-fs-invite-design-team` | PROVEN | 143 | 93% | 4% | 24.20 | 70 d | 7 | 5 | 2 | 77% / 83% (6) | 79% / 77% / 58% / 7% |
| Germany: council paper establishes the need for a purchase (Bedarfsfe… `w4dt-de-need-established` | PARTIAL | 82 | 30% | 17% | 1.79 | 151 d | 21 | 19 | 2 | 16% / 0% (18) | 27% / 24% / 20% / 12% |
| Germany: council paper approves a purchase -> EU-level tender only (T… `w4dt-de-purchase-approved-ted-only` | PARTIAL | 352 | 7% | 3% | 2.24 | 136 d | 80 | 61 | 2 | 3% / 1% (80) | 8% / 7% / 5% / 4% |
| Italy: decision to contract that names an open or negotiated procedur… `w4dt-it-contrarre-explicit` | PARTIAL | 1,641 | 15% | 2% | 6.95 | 13 d | 28 | 28 | 2 | 5% / 6% (83) | 15% / 4% / - / - |
| Poland, September 2024 flood: a buyer publishes an award without a ca… `w4sa-disasters-pl-own-direct-award-then-competitive` | PARTIAL | 50 | 52% | 6% | 7.27 | 169 d | 9 | 7 | 2 | 28% / 40% (5) | 43% / 38% / 36% / 25% |
| Finland: Market Court annuls an award and orders a new competition `frt-fi-mao-newcall` | PARTIAL | 73 | 62% | 38% | 1.61 | 126 d | 13 | 13 | 2 | 37% / 14% (7) | 56% / 56% / 43% / 29% |
| IDB: general procurement notice while no works or goods tender exists… `idb-gpn-no-prior-call-first-works-goods` | PARTIAL | 847 | 32% | 23% | 1.83 | 133 d | 27 | 13 | 2 | 13% / 14% (51) | 35% / 32% / 25% / 16% |
| Finland: Market Court annuls a procurement award (sensitivity check:… `market-court-annulments-cleanobj` | PARTIAL | 196 | 68% | 49% | 1.39 | 68 d | 7 | 7 | 2 | 35% / 18% (17) | 67% / 60% / 40% / 20% |
| Italy: hospital orders a large scanner under its device project code… `w4bs-it-device-order-room-works` | PROVEN | 1,536 | 31% | 99% | 1.01 | 340 d | 15 | 15 | 2 | 8% / 8% (85) | 31% / 31% / 28% / 24% |
| ADB: a goods or works package named in the project administration man… `w4df-adb-pam-package-call` | PARTIAL | 555 | 7% | 15% | 6.09 | 567 d | 199 | 51 | 2 | 1% / 2% (402) | 8% / 8% / 8% / 7% |
| France (Brittany): council approves the programme or final design of… `w4dt-frnl-fr-programme-approval` | PARTIAL | 305 | 10% | 5% | 1.81 | 52 d | 84 | 67 | 2 | 2% / 5% (112) | 9% / 8% / 5% / 2% |
| World Bank: not-yet-launched plan lines under an open market approach… `wb-procurement-plan-lines-all-sectors-open-market` | PARTIAL | 5,539 | 19% | 30% | 2.82 | 86 d | 1,869 | 90 | 2 | 2% / 2% (6,478) | 19% / 14% / 9% / 6% |
| Italy: works programme lines for school and social buildings, first y… `it-plan-works-lines-schools` | PROVEN | 6,070 | 16% | 88% | 1.00 | 142 d | 49 | 27 | 2 | 4% / 2% (316) | 15% / 13% / 10% / 8% |
| Fleet age: tram series reach age 30 (transphoto.org rosters, archived… `w4-asset-age-trams` | PARTIAL | 145 | 37% | 25% | 1.48 | 648 d | 21 | 21 | 2 | 11% / 0% (17) | 35% / 34% / 32% / 28% |
| Germany: council paper authorises or prepares a tender -> the tender `w4dt-de-tender-authorised` | PROVEN | 220 | 26% | 12% | 2.23 | 58 d | 39 | 32 | 2 | 6% / 8% (36) | 25% / 18% / 11% / 6% |
| Czechia: device commission opinions (permission to buy a named device) `cz-device-commission` | PARTIAL | 872 | 46% | 38% | 1.22 | 149 d | 15 | 15 | 2 | 29% / 33% (95) | 49% / 45% / 37% / 27% |
| TED prior notices with a planned date: lab `w4-exhaust-pin-planned-date-sector-lab` | PARTIAL | 906 | 68% | 38% | 1.78 | 29 d | 71 | 8 | 2 | 26% / 21% (58) | 66% / 43% / 16% / - |
| Germany: council paper before a purchase, sector other -> the tender `w4dt-de-preaward-other` | PARTIAL | 314 | 20% | 8% | 2.34 | 62 d | 64 | 57 | 2 | 4% / 3% (68) | 19% / 13% / 9% / 6% |
| Brazil: annual purchase plan (PCA 2025) line -> tender of the same un… `w4pw-br-pca2025` | PARTIAL | 15,180 | 11% | 8% | 1.42 | 109 d | 381 | 361 | 2 | 4% / 3% (5,137) | 11% / 9% / 7% / 4% |
| Poland: hospital on a Fundusz Medyczny result list -> its own medical… `w4-device-lists-pl-fm-org` | PARTIAL | 369 | 5% | 1% | 5.78 | 188 d | 104 | 104 | 2 | 3% / 3% (67) | 4% / 4% / 3% / 3% |
| TED tender that failed as a whole, then a call under the same buyer r… `w4-funnel-failed-same-reference-call` | PARTIAL | 40,412 | 3% | 88% | 1.09 | 18 d | 29,422 | 171 | 2 | 0% / 0% (28,427) | 3% / 1% / 1% / 0% |
| Spain: first generic or biosimilar on the market, regional health ser… `w4s-excl-es-clean-regional` | PROVEN | 404 | 18% | 2% | 8.18 | 223 d | 375 | 13 | 2 | 10% / 7% (316) | 16% / 16% / 13% / 10% |
| World Bank: prequalification notice, then the public invitation for b… `w4bs-iewb-wb-prequal-same-contract-invitation` | PARTIAL | 463 | 7% | 16% | 4.35 | 352 d | 65 | 53 | 2 | 3% / 0% (66) | 7% / 7% / 6% / 6% |
| Chile: plan purchase then licitacion of the same unit with the purcha… `w4pw-cl-pac-unit-words-construction` | PARTIAL | 792 | 10% | 7% | 1.58 | 78 d | 55 | 55 | 2 | no open signals then | 10% / 8% / 3% / - |
| World Bank: project enters the pipeline, then the first works tender `wb-pipeline-entry-works` | PROVEN | 2,471 | 16% | 43% | 1.70 | 762 d | 256 | 28 | 2 | 5% / 7% (446) | 17% / 17% / 16% / 16% |
| Italy: purchase programme lines planned for the first year (goods and… `it-plan-purchase-lines-all` | PARTIAL | 45,234 | 9% | 92% | 1.00 | 136 d | 211 | 56 | 2 | 3% / 0% (3,102) | 9% / 8% / 6% / 4% |
| Italy: purchase programme lines for laboratory and measuring instrume… `it-plan-purchase-lines-lab-2025` | PROVEN | 718 | 22% | 99% | 1.01 | 112 d | 44 | 44 | 2 | 7% / 4% (498) | 21% / 18% / 12% / 8% |
| EBRD: general procurement notice -> first works or goods tender for t… `w4df-ebrd-gpn-works-goods` | PROVEN | 372 | 56% | 19% | 4.91 | 50 d | 24 | 9 | 2 | 24% / 18% (28) | 56% / 41% / 30% / 13% |
| Denmark: local plan naming a school, care home, hall or plant goes on… `w4pi-dk-localplan-display-named` | PARTIAL | 208 | 9% | 2% | 4.27 | 205 d | 54 | 46 | 2 | 3% / 3% (61) | 9% / 9% / 8% / 6% |
| United States (New York): Certificate of Need application, then the p… `w4us-ny-con-application-hh` | PROVEN | 67 | 34% | 8% | 4.01 | 240 d | 10 | 10 | 2 | 10% / 33% (12) | 33% / 32% / 29% / 26% |
| Colombia: royalties project approved under a BPIN code, then a compet… `codes-co-bpin-sgr-late0` | PROVEN | 634 | 21% | 41% | 1.62 | 94 d | 270 | 80 | 2 | 13% / 12% (170) | 20% / 16% / 11% / 3% |
| United States: military construction project number (DD Form 1391), t… `codes-us-milcon` | PROVEN | 78 | 18% | n/a | n/a | 330 d | 18 | 18 | 2 | 3% / 2% (52) | 17% / 17% / 17% / 15% |
| Norway: equipment, IT and vehicle lines of NOK 5 million or more in m… `no-framsikt-budget-lines-min-5m` | PARTIAL | 135 | 41% | 29% | 1.42 | 145 d | 29 | 29 | 2 | 16% / 8% (64) | 40% / 38% / 33% / 24% |
| Poland: medical and laboratory supply lines of the yearly procurement… `pl-plan-lines-medlab` | PARTIAL | 6,873 | 45% | 93% | 1.03 | 28 d | 23 | 12 | 2 | 17% / 7% (901) | 43% / 28% / 15% / - |
| Netherlands: college or council decision to tender `w4dt-frnl-nl-tender-decision` | PARTIAL | 205 | 16% | 5% | 3.29 | 26 d | 62 | 36 | 2 | 1% / 5% (63) | 13% / 8% / 5% / 3% |
| Finland: a call for temporary premises for a named school or public b… `w4sa-fi-temp-premises-then-works` | PROVEN | 76 | 36% | 5% | 5.68 | 170 d | 14 | 14 | 2 | 10% / 9% (23) | 36% / 32% / 26% / 21% |
| Connecticut: a named school is put on the state school construction p… `w4us-ct-priority-list-construction` | PARTIAL | 63 | 52% | 29% | 1.80 | 321 d | 5 | 5 | 2 | 26% / 25% (4) | 52% / 51% / 46% / 39% |
| Sweden: Region Skåne procurement plan, device and lab rows `se-skane-procurement-plan` | PARTIAL | 172 | 58% | 40% | 1.42 | 182 d | 8 | 8 | 2 | 16% / 18% (11) | 58% / 54% / 47% / 40% |
| TED prior notices with a planned date 60 days or more ahead: lab `w4-exhaust-pin-planned-date-sector-lab-two-months-or-more-ahead` | PARTIAL | 223 | 61% | 45% | 1.36 | 78 d | 35 | 2 | 2 | 30% / 27% (26) | 61% / 36% / 25% / - |
| ADB: investment project approved, then the first works notice filed u… `w4df-adb-approval-first-works` | PARTIAL | 502 | 27% | 43% | 1.57 | 278 d | 130 | 14 | 2 | 9% / 12% (153) | 27% / 26% / 22% / 21% |
| United States (Texas): state building-work registration of USD 500,00… `w4us-tx-tabs-health-building-500k` | PARTIAL | 239 | 8% | 3% | 2.96 | 70 d | 74 | 54 | 2 | 2% / 2% (66) | 7% / 6% / 3% / 1% |
| Ireland: school project first shown at Stage 2b (Detailed Design), th… `w4bs-iewb-ie-stage2b-main-works` | PARTIAL | 113 | 21% | 2% | 8.35 | 330 d | 22 | 21 | 1 | 7% / 0% (38) | 20% / 19% / 19% / 18% |
| ADB: infrastructure project enters the pipeline and its number is not… `w4df-adb-pipeline-infra-new-first-call-d140` | PROVEN | 307 | 24% | 50% | 1.51 | 535 d | 30 | 19 | 1 | 5% / 3% (74) | 23% / 22% / 21% / 20% |
| United States: FEMA disaster declaration number, then the FEMA notice… `codes-us-fema-dr` | PARTIAL | 435 | 15% | 100% | 1.00 | 16 d | 51 | 51 | 1 | 2% / 5% (22) | 13% / 6% / 1% / - |
| Croatia: plan lines for design and engineering services (CPV 71) `hr-plan-lines-design` | PROVEN | 170 | 40% | 42% | 1.50 | 60 d | 29 | 24 | 1 | 6% / 0% (62) | 39% / 33% / 14% / 6% |
| IDB: general procurement notice, then the first works or goods tender… `idb-gpn-first-works-goods` | PARTIAL | 929 | 33% | 24% | 1.79 | 125 d | 29 | 7 | 1 | 12% / 13% (53) | 34% / 30% / 23% / 14% |
| TED prior notices with a planned date: lab, same 8-digit CPV `w4-exhaust-pin-planned-date-sector-lab-cpv8` | PROVEN | 906 | 64% | 34% | 1.88 | 32 d | 78 | 5 | 1 | 26% / 19% (62) | 63% / 40% / 13% / - |
| Italy: a substance enters the AIFA transparency list for the first ti… `w4s-excl-it-aifa-clean` | PARTIAL | 768 | 22% | 17% | 1.30 | 63 d | 19 | 19 | 1 | 9% / 10% (52) | 22% / 16% / 9% / - |
| Italy: a substance enters the AIFA transparency list for the first ti… `w4s-excl-it-aifa-clean-regional` | PARTIAL | 567 | 29% | 21% | 1.36 | 63 d | 14 | 14 | 1 | 12% / 17% (23) | 28% / 22% / 11% / - |
| New York City: capital project ID in the City Record solicitation `codes-us-nyc-capital` | PARTIAL | 1,644 | 2% | 100% | 1.00 | 987 d | 144 | 141 | 1 | 1% / 2% (250) | 3% / 3% / 3% / 3% |
| Croatia: plan lines for construction works (CPV 45) `hr-plan-lines-construction` | PROVEN | 627 | 44% | 68% | 1.23 | 52 d | 81 | 7 | 1 | 5% / 2% (234) | 41% / 30% / 21% / 11% |
| UK: planned procurement notices (Find a Tender UK3), same procurement… `w4-exhaust-mkt-uk3-ocid-it` | PROVEN | 86 | 58% | n/a | n/a | 48 d | 50 | 17 | 1 | 20% / 32% (22) | 55% / 42% / 26% / 8% |
| France: architect call for a named building, then the works call (BOA… `w4bs-fr-architect-call-works` | PROVEN | 14,370 | 26% | 5% | 5.80 | 435 d | 115 | 114 | 1 | 9% / 7% (1,840) | 26% / 26% / 25% / 24% |
| World Bank: first procurement plan of a project, then the first works… `w4df-wbplan-first-plan-works` | PARTIAL | 3,327 | 10% | 34% | 1.60 | 186 d | 331 | 17 | 1 | 4% / 6% (287) | 10% / 9% / 8% / 6% |
| Germany: council paper authorises a tender -> EU-level tender only (T… `w4dt-de-tender-authorised-ted-only` | PARTIAL | 239 | 15% | 6% | 2.51 | 60 d | 44 | 33 | 1 | 4% / 3% (39) | 13% / 9% / 6% / 3% |
| Italy: AIFA transparency list, regional purchasing bodies, lists from… `w4s-excl-it-aifa-clean-regional-from2023` | PARTIAL | 247 | 35% | 19% | 1.83 | 68 d | 14 | 14 | 1 | 13% / 17% (23) | 34% / 25% / 12% / - |
| Denmark: market-dialogue and hearing notices on udbud.dk, then the ca… `w4-exhaust-mkt-dk-udbud-dialogue-transport` | PROVEN | 54 | 48% | 8% | 5.25 | 113 d | 9 | 5 | 1 | 17% / 0% (6) | 47% / 37% / 28% / 22% |
| UK: the buyer advertises for a design team or adviser for a named pro… `w4-precursors-uk-adviser-call-works` | PARTIAL | 1,143 | 8% | 2% | 3.59 | 299 d | 46 | 22 | 1 | 2% / 0% (151) | 8% / 8% / 8% / 6% |
| ADB: project enters the pipeline (first concept-stage document), then… `w4df-adb-pipeline-first-call` | PARTIAL | 666 | 18% | 56% | 1.32 | 363 d | 56 | 25 | 1 | 3% / 2% (122) | 16% / 14% / 12% / 11% |
| Italy: an officer approves a design for a CUP not yet tendered, then… `w4dt-it-project-approval-cup-fresh` | PROVEN | 200 | 26% | 89% | 0.99 | 43 d | 22 | 7 | 1 | 14% / 11% (44) | 25% / 17% / 8% / - |
| ADB health projects: a goods package named in the project administrat… `w4df-adb-pam-package-medgoods-call` | PARTIAL | 171 | 6% | 16% | 4.94 | 720 d | 73 | 31 | 1 | 1% / 3% (90) | 8% / 8% / 8% / 7% |
| Portugal: favourable environmental impact statement (DIA) for a publi… `w4pi-pt-aia-dia` | PROVEN | 79 | 32% | 6% | 4.78 | 239 d | 11 | 10 | 1 | 11% / 4% (23) | 34% / 31% / 29% / 24% |
| USA, Georgia: design-team solicitation for a University System of Geo… `w4us-ga-usg-design-to-construction` | PROVEN | 114 | 72% | 100% | 1.00 | 44 d | 5 | 5 | 1 | 15% / 100% (1) | 70% / 63% / 31% / 15% |
| World Bank: appraisal document at board approval, then the first work… `wb-appraisal-doc-works` | PROVEN | 1,861 | 22% | 34% | 1.81 | 448 d | 163 | 10 | 1 | 9% / 11% (297) | 22% / 22% / 22% / 21% |
| World Bank: every not-yet-launched line in borrowers' published procu… `wb-procurement-plan-lines-all-sectors` | PARTIAL | 19,507 | 5% | 31% | 2.27 | 89 d | 5,929 | 225 | 1 | 1% / 0% (24,658) | 6% / 4% / 3% / 2% |
| Canada (federal): cancelled call for tenders, then a new call with th… `ca-canadabuys-cancelled-call-same-solicitation-root` | PARTIAL | 2,478 | 39% | 66% | 1.49 | 28 d | 304 | 14 | 1 | 9% / 9% (270) | 38% / 23% / 10% / 4% |
| Czechia: the competition office (UOHS) cancels a tender procedure `frt-cz-uohs-cancel-procedure` | PROVEN | 67 | 54% | 14% | 3.72 | 70 d | 4 | 3 | 1 | 20% / 0% (6) | 55% / 44% / 36% / 12% |
| IDB: the project hires a design or studies consultant, then the first… `idb-design-consultant-first-works` | PARTIAL | 390 | 15% | 12% | 1.92 | 278 d | 28 | 19 | 1 | 5% / 9% (35) | 15% / 14% / 13% / 11% |
| IT end of support: product version seen in a buyer's TED notice while… `w4-asset-age-it-eos-sighting-award-strict` | PARTIAL | 293 | 7% | 4% | 2.18 | 248 d | 56 | 30 | 1 | 2% / 0% (81) | 7% / 6% / 6% / 4% |
| Sweden: requests for information on e-Avrop, then any call of the buy… `w4-exhaust-mkt-se-eavrop-rfi-any-call` | PARTIAL | 1,699 | 67% | 45% | 1.49 | 71 d | 13 | 8 | 1 | 32% / 38% (221) | 66% / 59% / 46% / 28% |
| UK: preliminary market engagement notices (Find a Tender UK2), same p… `w4-exhaust-mkt-uk2-ocid-lab` | PARTIAL | 72 | 31% | n/a | n/a | 72 d | 94 | 5 | 1 | 11% / 15% (34) | 29% / 24% / 15% / 4% |
| Taiwan: public review of tender documents (PCC), budget of TWD 500 mi… `w4-exhaust-tw-public-review-b500m` | PARTIAL | 715 | 67% | 92% | 1.07 | 29 d | 21 | 6 | 1 | 44% / 44% (25) | 66% / 47% / - / - |
| Latvia: the final report of a tender that ended with no contract `w4cd-baltbg-lv-cancelled-final-report` | PARTIAL | 1,467 | 55% | 6% | 8.67 | 14 d | 8 | 8 | 1 | 17% / 20% (76) | 56% / 23% / - / - |
| Spain: expropriation notices for a state road project (project key) `w4pi-es-boe-road-expropriation` | PARTIAL | 147 | 33% | 100% | 1.00 | 45 d | 22 | 8 | 1 | 7% / 0% (20) | 30% / 23% / 10% / 6% |
| Spain: first generic or biosimilar on the market -> call by a regiona… `w4s-excl-es-nat-regional` | PARTIAL | 898 | 12% | 2% | 6.96 | 240 d | 577 | 9 | 1 | 6% / 6% (507) | 11% / 11% / 9% / 8% |
| A direct award or contract change that gives the buyer's own merger a… `orgchg-eu-merger-bridge-award` | PARTIAL | 63 | 59% | 29% | 1.90 | 256 d | 5 | 3 | 1 | 19% / 14% (7) | 59% / 57% / 51% / 45% |
| UK: preliminary market engagement notices (Find a Tender UK2), same p… `w4-exhaust-mkt-uk2-ocid-it` | PROVEN | 717 | 24% | n/a | n/a | 108 d | 1,009 | 10 | 1 | 10% / 10% (641) | 22% / 21% / 14% / 9% |
| Finland: Yle reports a named public building closing or moving to tem… `w4sa-fi-yle-move-to-temporary` | PARTIAL | 110 | 31% | 13% | 2.27 | 122 d | 9 | 8 | 1 | 11% / 0% (15) | 30% / 29% / 23% / 10% |
| England: school named in the School Rebuilding Programme -> DfE contr… `w4sa-uk-srp-list-dfe-calloff` | PARTIAL | 517 | 14% | 0% | 1.00 | 517 d | 7 | 7 | 1 | 2% / 1% (104) | 13% / 13% / 13% / 13% |
| Delaware: a school is named in the yearly bond act, then the district… `w4us-de-bond-bill-school-renovation-bid` | PARTIAL | 36 | 53% | 6% | 7.06 | 606 d | 9 | 9 | 1 | 4% / 0% (9) | 17% / 15% / 15% / 15% |
| World Bank: plan lines with status Pending Implementation under an op… `wb-procurement-plan-lines-all-sectors-open-market-pending-notice-open-a-week-when-posted-one-per-activity-number` | PROVEN | 4,663 | 16% | 28% | 2.83 | 76 d | 1,217 | 54 | 1 | 1% / 1% (5,176) | 16% / 12% / 8% / 4% |
| Colombia: royalties project approved under a BPIN code, then a compet… `codes-co-bpin-sgr-late14` | PARTIAL | 633 | 19% | 38% | 1.91 | 82 d | 271 | 10 | 1 | 9% / 8% (232) | 18% / 15% / 9% / 3% |
| Slovakia: recovery-plan project code in the Central Register of Contr… `codes-sk-poo` | PARTIAL | 657 | 5% | 82% | 1.10 | 400 d | 210 | 62 | 1 | 4% / 1% (800) | 5% / 5% / 5% / 4% |
| Scotland: prior information and planned-procurement notices on Public… `w4-exhaust-mkt-sco-pcs-pin-transport` | PROVEN | 105 | 51% | 10% | 5.17 | 86 d | 13 | 5 | 1 | 24% / 17% (24) | 52% / 47% / 35% / 22% |
| Denmark: board agenda item that starts or approves a tender (Udbud af… `w4dt-nordic-dk-udbud-start` | PARTIAL | 82 | 50% | 25% | 2.01 | 78 d | 4 | 4 | 1 | 32% / 20% (5) | 50% / 42% / 32% / 22% |
| France: environmental screening decision (examen au cas par cas) for… `w4pi-fr-screening-works` | PARTIAL | 239 | 35% | 23% | 1.50 | 83 d | 12 | 11 | 1 | 9% / 13% (15) | 35% / 30% / 21% / 12% |
| Connecticut: a school project of 5 million dollars or more is put on… `w4us-ct-priority-list-major-construction` | PARTIAL | 48 | 58% | 28% | 2.06 | 340 d | 5 | 5 | 1 | 4% / 0% (1) | 37% / 37% / 33% / 25% |
| World Bank: plan lines with status Pending Implementation under an op… `wb-procurement-plan-lines-all-sectors-open-market-pending` | PARTIAL | 5,236 | 19% | 30% | 2.83 | 92 d | 1,774 | 36 | 1 | 2% / 2% (6,155) | 18% / 14% / 9% / 6% |
| World Bank: plan lines Pending Implementation under an open market ap… `wb-procurement-plan-lines-all-sectors-open-market-pending-unannounced` | PARTIAL | 5,123 | 19% | 29% | 2.89 | 92 d | 1,713 | 130 | 1 | 2% / 2% (5,986) | 19% / 14% / 9% / 6% |
| Portugal: the buyer closes a works contract (empreitada) in BASE as t… `frt-pt-base-works-terminated` | PARTIAL | 57 | 54% | 26% | 2.09 | 126 d | 8 | 8 | 1 | 6% / 10% (10) | 46% / 39% / 35% / 15% |
| Norway: market-dialogue, supplier-conference and RFI notices on Doffi… `w4-exhaust-mkt-no-doffin-dialogue-construction` | PROVEN | 351 | 37% | 9% | 3.91 | 99 d | 91 | 5 | 1 | 16% / 8% (90) | 36% / 35% / 24% / 11% |
| ADB: investment project approved, then the first goods notice filed u… `w4df-adb-approval-first-goods` | PARTIAL | 508 | 12% | 61% | 1.18 | 362 d | 148 | 5 | 1 | 4% / 6% (167) | 12% / 11% / 10% / 9% |
| Spain: rail expropriation notices (owners called, payments) for a nam… `w4pi-es-boe-rail-expropriation-placsp` | PARTIAL | 193 | 21% | 6% | 3.54 | 87 d | 18 | 11 | 1 | 9% / 6% (78) | 21% / 18% / 11% / 8% |
| Portugal: environmental impact public consultation opened for a publi… `w4pi-pt-aia-consultation` | PROVEN | 89 | 25% | 8% | 2.99 | 338 d | 8 | 8 | 1 | 9% / 0% (18) | 24% / 24% / 22% / 21% |
| Norway: a call for temporary premises for a named school or public bu… `w4sa-no-temp-premises-then-works-2017` | PARTIAL | 106 | 23% | 11% | 1.99 | 140 d | 13 | 12 | 1 | 3% / 6% (17) | 24% / 21% / 16% / 12% |
| Central Europe (CZ, PL, SK, HU, SI): the review body cancels the whol… `frt-cee-review-cancel-procedure-5` | PROVEN | 130 | 46% | 17% | 2.74 | 36 d | 6 | 2 | 0 | 19% / 0% (15) | 48% / 35% / 22% / 9% |
| Czechia: trailers reaching their usual exit age in a public buyer's f… `w4-asset-age-cz-fleet-cohort-trailer` | PARTIAL | 73 | 25% | 10% | 2.85 | 176 d | 14 | 14 | 0 | 14% / 0% (14) | 25% / 23% / 19% / 9% |
| Denmark: market-dialogue and hearing notices on udbud.dk, then the ca… `w4-exhaust-mkt-dk-udbud-dialogue-dialogue-title` | PROVEN | 292 | 32% | 7% | 4.67 | 110 d | 114 | 5 | 0 | 12% / 11% (106) | 31% / 29% / 21% / 12% |
| Sweden: requests for information on e-Avrop, then the buyer's call on… `w4-exhaust-mkt-se-eavrop-rfi` | PROVEN | 1,702 | 42% | 6% | 7.11 | 116 d | 24 | 15 | 0 | 19% / 26% (388) | 39% / 37% / 29% / 17% |
| Ireland: school project first shown On Site, then a fit-out supply ca… `w4bs-iewb-ie-onsite-fitout` | PARTIAL | 101 | 14% | 1% | 8.13 | 292 d | 12 | 10 | 0 | 6% / 0% (30) | 12% / 12% / 12% / 11% |
| ADB: investment project approved and its number not yet on the tender… `w4df-adb-approval-new-first-works` | PARTIAL | 363 | 22% | 52% | 1.42 | 280 d | 104 | 6 | 0 | 9% / 14% (120) | 23% / 22% / 21% / 18% |
| AfDB: project approved, then the first goods notice on the AfDB site… `w4df-afdb-approval-site-first-goods` | PARTIAL | 838 | 9% | n/a | n/a | 436 d | 258 | 14 | 0 | 4% / 4% (272) | 9% / 8% / 8% / 8% |
| Germany: council paper on a fire or rescue purchase -> the tender `w4dt-de-fire-rescue-purchase` | PARTIAL | 59 | 25% | 10% | 2.48 | 66 d | 15 | 8 | 0 | 8% / 0% (13) | 22% / 15% / 12% / 10% |
| Slovakia: EIA screening decision for a project of the motorway compan… `w4pi-sk-eia-screening-road-rail` | PARTIAL | 122 | 29% | 10% | 2.93 | 284 d | 8 | 6 | 0 | 10% / 3% (36) | 28% / 27% / 25% / 22% |
| Colombia: science project approved by OCAD CTeI under a BPIN code, th… `codes-co-bpin-ctei-late30` | PARTIAL | 117 | 27% | 77% | 0.97 | 191 d | 2 | 2 | 0 | 18% / 19% (36) | 27% / 27% / 24% / 17% |
| IDB: health or science operation approved, then the first tender for… `idb-approval-health-science-first-medlab-goods` | PARTIAL | 111 | 19% | 46% | 1.17 | 665 d | 18 | 5 | 0 | 6% / 9% (22) | 21% / 21% / 21% / 20% |
| UK: research-council equipment grants (Gateway to Research) (Contract… `uk-research-equipment-grants-cf-fts` | PARTIAL | 164 | 43% | 30% | 1.40 | 74 d | 6 | 4 | 0 | 11% / 7% (15) | 40% / 33% / 23% / 13% |
| Norway: advisory notices on Doffin not sent to TED, same object (othe… `w4-exhaust-portal-no-doffin-national-advisory-same-object-other` | PROVEN | 391 | 27% | 4% | 7.36 | 96 d | 145 | 5 | 0 | 10% / 12% (111) | 27% / 25% / 16% / 8% |
| France: architect call for a named building, then the works call (BOA… `w4bs-fr-architect-call-works-public-other` | PARTIAL | 6,802 | 25% | 4% | 5.72 | 418 d | 42 | 41 | 0 | 8% / 6% (845) | 25% / 24% / 24% / 23% |
| Italy, Regione Lazio: the region's own register of decisions to contr… `w4dt-it-lazio-contrarre-register` | PARTIAL | 123 | 31% | 5% | 6.12 | 6 d | 3 | 3 | 0 | 9% / 20% (10) | 31% / 7% / - / - |
| Italy: officer approves the final or executive design (CUP quoted), t… `w4dt-it-project-approval-cup` | PARTIAL | 325 | 22% | 93% | 0.96 | 43 d | 26 | 5 | 0 | 12% / 10% (60) | 22% / 13% / 7% / - |
| Spain: rail expropriation notices (owners called, payments) for a nam… `w4pi-es-boe-rail-expropriation` | PARTIAL | 193 | 11% | 3% | 3.48 | 96 d | 21 | 13 | 0 | 4% / 3% (91) | 10% / 9% / 6% / 4% |
| Spain: land of a state water project called for occupation or payment… `w4pi-es-boe-statewater-expropriation` | PARTIAL | 160 | 8% | 3% | 2.86 | 42 d | 29 | 9 | 0 | 1% / 0% (29) | 9% / 7% / 2% / 0% |
| Italy: purchase programme lines for IT, first year, not yet tendered `it-plan-purchase-lines-it` | PARTIAL | 6,714 | 6% | 96% | 0.99 | 160 d | 19 | 15 | 0 | 2% / 0% (311) | 6% / 6% / 5% / 3% |
| Denmark: market-dialogue and hearing notices on udbud.dk, then the ca… `w4-exhaust-mkt-dk-udbud-dialogue-it` | PARTIAL | 102 | 28% | 8% | 3.39 | 91 d | 46 | 6 | 0 | 10% / 10% (49) | 24% / 22% / 15% / 9% |
| France: architect call for a named building, then the works call (BOA… `w4bs-fr-architect-call-works-school` | PROVEN | 2,526 | 31% | 4% | 7.03 | 454 d | 24 | 24 | 0 | 12% / 8% (324) | 31% / 31% / 31% / 30% |
| Chile: plan purchase then licitacion of the same unit with the purcha… `w4pw-cl-pac-unit-words-medlab` | PARTIAL | 121 | 19% | 9% | 2.06 | 65 d | 8 | 7 | 0 | no open signals then | 20% / 15% / 6% / - |
| France: first generic or biosimilar declared marketed, non-university… `w4s-excl-fr-first-copy-marketed-other-hospitals` | PARTIAL | 352 | 11% | 3% | 3.90 | 175 d | 354 | 4 | 0 | 4% / 1% (261) | 9% / 9% / 8% / 6% |
| Illinois: airport item with all bids rejected -> the same contract nu… `w4us-il-airport-rejected-relet` | PROVEN | 65 | 51% | 5% | 9.03 | 88 d | 4 | 2 | 0 | no open signals then | 59% / 37% / 7% / - |
| Norway: equipment, IT and vehicle lines of NOK 2 million or more in m… `no-framsikt-budget-lines-min-2m-365d` | PARTIAL | 433 | 26% | 18% | 1.45 | 141 d | 15 | 4 | 0 | 19% / 16% (117) | 26% / 24% / 21% / 12% |
| UK: pipeline notices, construction works (Find a Tender UK1, main CPV… `uk-pipeline-notices-construction` | PARTIAL | 947 | 12% | n/a | n/a | 127 d | 630 | 5 | 0 | 0% / 1% (820) | 12% / 10% / 8% / 4% |
| UK: research-council equipment grants (Gateway to Research) (Contract… `uk-research-equipment-grants-cf-fts-cpv38` | PARTIAL | 164 | 32% | 21% | 1.49 | 76 d | 7 | 4 | 0 | 6% / 0% (19) | 31% / 24% / 16% / 9% |
| Poland: hospital on a Ministry of Health ranking list of National Rec… `w4-device-lists-pl-kpo-org` | PROVEN | 494 | 37% | 1% | 39.23 | 98 d | 5 | 5 | 0 | 21% / 23% (343) | 36% / 33% / 24% / 10% |
| Japan: notice of a planned tender (type 07) before national tenders,… `w4-exhaust-jpkr-jp-planned-tender-notice` | PARTIAL | 711 | 12% | 7% | 1.63 | 62 d | 2 | 2 | 0 | no open signals then | 11% / 9% / 2% / - |
| France: architect call for a named building, then the works call (BOA… `w4bs-fr-architect-call-works-hospital-ehpad` | PARTIAL | 1,128 | 26% | 3% | 8.33 | 426 d | 17 | 15 | 0 | 9% / 9% (177) | 26% / 25% / 25% / 24% |
| ADB: investment project approved and its number not yet on the tender… `w4df-adb-approval-new-first-goods` | PARTIAL | 368 | 11% | 58% | 1.20 | 406 d | 113 | 3 | 0 | 5% / 6% (129) | 12% / 11% / 10% / 9% |
| Italy: purchase programme lines for laboratory and measuring instrume… `it-plan-purchase-lines-lab` | PROVEN | 1,235 | 25% | 99% | 1.01 | 118 d | 1 | 1 | 0 | 4% / 0% (50) | 25% / 22% / 16% / 9% |
| Japan: every line of the important-asset clause in hospital budget bi… `jp-hospital-budget-lines-wide` | PROVEN | 75 | 49% | 7% | 6.52 | 105 d | 2 | 2 | 0 | no open signals then | 56% / 55% / 40% / 19% |
| Norway: equipment, IT and vehicle lines of NOK 5 million or more in m… `no-framsikt-budget-lines-min-5m-365d` | PARTIAL | 173 | 34% | 22% | 1.52 | 123 d | 3 | 1 | 0 | 19% / 14% (43) | 36% / 34% / 26% / 17% |
| Norway: vehicles named in municipal investment budgets (Framsikt), 36… `no-framsikt-budget-lines-vehicles-365d` | PARTIAL | 137 | 22% | 10% | 2.06 | 128 d | 10 | 1 | 0 | 16% / 22% (36) | 22% / 21% / 17% / 9% |
| Denmark: market-dialogue and hearing notices on udbud.dk, then the ca… `w4-exhaust-mkt-dk-udbud-dialogue-construction` | PROVEN | 58 | 45% | 13% | 3.18 | 115 d | 17 | 1 | 0 | 12% / 14% (7) | 47% / 42% / 31% / 12% |
| Norway: market-dialogue, supplier-conference and RFI notices on Doffi… `w4-exhaust-mkt-no-doffin-dialogue-transport` | PROVEN | 203 | 27% | 7% | 3.55 | 108 d | 55 | 3 | 0 | 8% / 12% (49) | 26% / 24% / 18% / 8% |
| Norway: advisory notices on Doffin not sent to TED, same object (cons… `w4-exhaust-portal-no-doffin-national-advisory-same-object-construction` | PROVEN | 185 | 26% | 6% | 4.20 | 74 d | 61 | 6 | 0 | 5% / 4% (67) | 25% / 22% / 9% / 3% |
| TED tender with some lots left without a winner, then a call under th… `w4-funnel-no-winner-lots-same-reference-call` | PARTIAL | 24,059 | 1% | 91% | 1.05 | 35 d | 17,613 | 18 | 0 | 0% / 0% (17,114) | 1% / 1% / 1% / 0% |
| UK: the buyer advertises for a design team, project manager or cost c… `w4-precursors-uk-designteam-call-works` | PARTIAL | 458 | 12% | 3% | 4.48 | 294 d | 18 | 8 | 0 | 2% / 0% (55) | 12% / 11% / 10% / 9% |
| France: architect call for a named building, then the works call (BOA… `w4bs-fr-architect-call-works-sports-pool` | PROVEN | 1,498 | 33% | 4% | 7.40 | 422 d | 8 | 8 | 0 | 11% / 7% (166) | 33% / 33% / 33% / 31% |
| ADB: infrastructure project enters the pipeline (first concept-stage… `w4df-adb-pipeline-infra-first-call` | PARTIAL | 363 | 29% | 45% | 1.66 | 343 d | 20 | 1 | 0 | 4% / 0% (55) | 27% / 25% / 22% / 20% |
| NL: water board, project plan under the Water Act, step "on display"… `w4pi-nl-waterboard-display` | PARTIAL | 342 | 4% | 2% | 2.82 | 167 d | 7 | 7 | 0 | 2% / 12% (16) | 6% / 5% / 4% / 3% |
| Australia: planned procurements in annual procurement plans, it `w4pw-au-planned-it` | PROVEN | 94 | 39% | 98% | 1.00 | 70 d | 3 | 3 | 0 | 2% / 0% (3) | 37% / 30% / 18% / 8% |
| Australia: planned procurements in annual procurement plans, other `w4pw-au-planned-other` | PROVEN | 394 | 27% | 94% | 1.03 | 105 d | 7 | 4 | 0 | 13% / 14% (21) | 26% / 22% / 16% / 10% |
| Australia: planned procurements whose planned quarter has not passed… `w4pw-au-planned-procurements-fresh` | PROVEN | 862 | 32% | 97% | 1.02 | 113 d | 3 | 3 | 0 | 15% / 20% (15) | 32% / 27% / 21% / 12% |
| UK: NHS hospital site on the confirmed-RAAC list, then a notice that… `w4sa-uk-raac-hospitals-raac-notice` | PARTIAL | 60 | 15% | 2% | 5.50 | 221 d | 1 | 1 | 0 | 2% / 0% (14) | 14% / 12% / 10% / 9% |
| United Kingdom: a call for temporary premises for a named school or p… `w4sa-uk-temp-premises-then-works` | PARTIAL | 83 | 13% | 3% | 3.77 | 175 d | 1 | 1 | 0 | 2% / 14% (7) | 12% / 12% / 9% / 7% |
| United States (New York): Certificate of Need application for imaging… `w4us-ny-con-application-imaging-equipment` | PARTIAL | 68 | 57% | 38% | 1.50 | 175 d | 3 | 3 | 0 | 15% / 0% (3) | 58% / 55% / 46% / 37% |
| World Bank: plan lines with status Pending Implementation under an op… `wb-procurement-plan-lines-all-sectors-open-market-pending-notice-open-a-week-when-posted` | PROVEN | 5,236 | 15% | 28% | 2.80 | 78 d | 1,832 | 7 | 0 | 2% / 1% (6,351) | 13% / 11% / 8% / 4% |
| World Bank: plan lines with status Pending Implementation under an op… `wb-procurement-plan-lines-all-sectors-open-market-pending-notice-open-when-posted` | PROVEN | 5,236 | 16% | 29% | 2.86 | 80 d | 1,818 | 8 | 0 | 2% / 1% (6,285) | 15% / 12% / 8% / 5% |
| Canada (federal): request for information on a file that has no call… `ca-canadabuys-rfi-same-solicitation-root-first-document` | PROVEN | 3,345 | 20% | 86% | 1.15 | 148 d | 364 | 1 | 0 | 7% / 4% (335) | 20% / 19% / 14% / 9% |
| A tender ends with no winner, and the same object comes back (stricte… `cancelled-tenders-same-object-whole-title` | PARTIAL | 86,504 | 22% | 4% | 4.85 | 22 d | 0 | 0 | 0 | 6% / 7% (12,789) |  |
| Bulgaria: approved list of the housing-renovation call BG-RRP-4.023 `codes-bg-housing-list` | PARTIAL | 756 | 17% | 96% | 1.03 | 440 d | 0 | 0 | 0 | no open signals then |  |
| Bulgaria: Labour ministry list of funding decisions for homes for the… `codes-bg-mlsp` | PARTIAL | 81 | 35% | 97% | 1.03 | 234 d | 0 | 0 | 0 | no open signals then |  |
| Bulgaria: ranking lists (evaluation results) in the UMIS public module `codes-bg-umis-ranking` | PARTIAL | 555 | 23% | 94% | 0.99 | 375 d | 336 | 0 | 0 | 11% / 2% (155) | 21% / 21% / 20% / 17% |
| Brazil: federal transfer agreement number, then a tender of the grant… `codes-br-convenio` | PROVEN | 43,992 | 66% | 92% | 1.04 | 289 d | 0 | 0 | 0 | no open signals then |  |
| Colombia (Boyaca): project bank code (BPIN), then a competitive SECOP… `codes-co-bpin` | PARTIAL | 75 | 19% | n/a | n/a | 13 d | 0 | 0 | 0 | no open signals then |  |
| Colombia: science project approved by OCAD CTeI under a BPIN code, th… `codes-co-bpin-ctei` | PARTIAL | 107 | 25% | 77% | 0.97 | 213 d | 2 | 0 | 0 | 14% / 19% (36) | 25% / 25% / 24% / 18% |
| Colombia: royalties project approved under a BPIN code, then a compet… `codes-co-bpin-sgr` | PROVEN | 633 | 20% | 38% | 1.72 | 87 d | 270 | 2 | 0 | 13% / 11% (166) | 19% / 15% / 10% / 3% |
| Colombia: royalties project approved under a BPIN code, then a compet… `codes-co-bpin-sgr-paz` | PROVEN | 481 | 14% | 28% | 2.09 | 116 d | 236 | 0 | 0 | 11% / 11% (136) | 12% / 12% / 9% / 2% |
| Spain: Carlos III Health Institute file numbers (ICI, PMP, PMPTA, IFE… `codes-es-isciii` | PARTIAL | 344 | 12% | 73% | 1.09 | 344 d | 18 | 0 | 0 | 6% / 0% (18) | 11% / 11% / 10% / 9% |
| Spain: Carlos III Health Institute equipment and infrastructure file… `codes-es-isciii-equipment` | PROVEN | 126 | 21% | 61% | 1.32 | 283 d | 0 | 0 | 0 | no open signals then |  |
| Guatemala: public investment project code (SNIP), then a Guatecompras… `codes-gt-snip` | PARTIAL | 5,850 | 12% | 100% | 1.00 | 33 d | 0 | 0 | 0 | 1% / 0% (279) |  |
| Guatemala: public investment project code (SNIP), then a Guatecompras… `codes-gt-snip-title` | PARTIAL | 5,850 | 77% | 100% | 1.00 | 33 d | 0 | 0 | 0 | 6% / 0% (132) |  |
| Interreg Lithuania-Poland: project number on the approved-projects pa… `codes-interreg-ltpl` | PARTIAL | 104 | 20% | 89% | 0.85 | 268 d | 0 | 0 | 0 | no open signals then |  |
| Italy: infrastructure ministry water-loss project codes (funded propo… `codes-it-mit-water-funded-ted` | PARTIAL | 97 | 24% | 86% | 1.04 | 141 d | 0 | 0 | 0 | no open signals then |  |
| Italy: infrastructure ministry water-loss project codes (admitted pro… `codes-it-mit-water-ted` | PARTIAL | 117 | 25% | 100% | 1.00 | 171 d | 0 | 0 | 0 | no open signals then |  |
| Italy: research ministry recovery-plan project codes (IR, ITEC, PE, P… `codes-it-mur-pnrr` | PROVEN | 76 | 55% | 87% | 1.13 | 357 d | 0 | 0 | 0 | no open signals then |  |
| Italy: interior ministry reception project codes (financing decrees),… `codes-it-sai-ted-150` | PARTIAL | 747 | 6% | 25% | 1.43 | 78 d | 0 | 0 | 0 | 3% / 9% (373) |  |
| Romania: 2014-20 lists of contracted projects on data.gov.ro (SMIS co… `codes-ro-smis-2014-20` | PARTIAL | 3,651 | 2% | n/a | n/a | 70 d | 6 | 3 | 0 | 0% / 0% (965) | 2% / 2% / 1% / 1% |
| Rwanda: procurement-plan line on Umucyo, then the Umucyo tender with… `codes-rw-umucyo-plan` | PARTIAL | 270 | 42% | 89% | 1.13 | 26 d | 0 | 0 | 0 | 21% / 9% (23) |  |
| California: SHOPP project EA number, then the Caltrans advertisement… `codes-us-ca-shopp` | PARTIAL | 1,039 | 20% | 100% | 1.00 | 498 d | 0 | 0 | 0 | 10% / 2% (322) |  |
| Florida: STIP item number in the FDOT letting `codes-us-fl-fpn` | PARTIAL | 987 | 21% | n/a | n/a | 180 d | 0 | 0 | 0 | no open signals then |  |
| Indiana: STIP project DES number in the INDOT letting notice `codes-us-in-des` | PROVEN | 1,971 | 33% | 100% | 1.00 | 497 d | 0 | 0 | 0 | 3% / 4% (334) |  |
| North Carolina: STIP number in the Central Letting files `codes-us-nc-stip` | PARTIAL | 1,351 | 20% | 100% | 1.00 | 823 d | 0 | 0 | 0 | 3% / 2% (62) |  |
| Texas: STIP project CSJ number, then the TxDOT letting under the same… `codes-us-tx-csj` | PARTIAL | 424 | 21% | 100% | 1.00 | 206 d | 0 | 0 | 0 | 26% / 11% (352) |  |
| Zambia: plan line not tendered last year, then the tender on that pla… `codes-zm-zppa-plan-new` | PARTIAL | 17,945 | 9% | 83% | 1.04 | 33 d | 0 | 0 | 0 | no open signals then |  |
| Spain: research agency equipment grants (EQC code), lists of 2018 and… `es-eqc-grants-2018-2019-one-year` | PROVEN | 1,070 | 14% | 67% | 1.00 | 244 d | 0 | 0 | 0 | no open signals then |  |
| Spain (Catalonia): planned contracts of the Generalitat for 2026 `es-plan-cat-programada-2026` | PARTIAL | 7,676 | 11% | 96% | 1.00 | 69 d | 0 | 0 | 0 | no open signals then |  |
| Spain (Catalonia): planned works contracts of the Generalitat for 2026 `es-plan-cat-programada-2026-construction` | PARTIAL | 918 | 12% | 98% | 0.99 | 66 d | 0 | 0 | 0 | no open signals then |  |
| Spain (Catalonia): planned medical supplies contracts of the Generali… `es-plan-cat-programada-2026-medlab` | PARTIAL | 1,171 | 8% | 100% | 0.99 | 69 d | 0 | 0 | 0 | no open signals then |  |
| Spain (Catalonia): planned contracts of the Generalitat for 2026 with… `es-plan-cat-programada-2026-no-earlier-tender` | PARTIAL | 6,731 | 12% | 96% | 1.01 | 109 d | 0 | 0 | 0 | no open signals then |  |
| Central Europe (PL, SK, HU, SI): the review body cancels the whole pr… `frt-cee-review-cancel-procedure` | PARTIAL | 81 | 42% | 19% | 2.16 | 24 d | 2 | 0 | 0 | 24% / 0% (7) | 43% / 27% / 15% / 4% |
| Czechia: UOHS cancels a tender procedure (TED-numbered decisions only… `frt-cz-uohs-cancel-procedure-ted` | PROVEN | 49 | 51% | 18% | 2.72 | 65 d | 4 | 0 | 0 | 17% / 0% (4) | 41% / 32% / 20% / - |
| Italy, mechanism test: works contract of 150,000 EUR or more on a CUP… `frt-it-works-termination-legal-date` | PARTIAL | 511 | 15% | 4% | 3.77 | 120 d | 0 | 0 | 0 | 4% / 4% (92) |  |
| Poland: BZP contract performance notice says a WORKS contract was not… `frt-pl-bzp-works-not-performed` | PARTIAL | 52 | 46% | 21% | 2.16 | 66 d | 0 | 0 | 0 | no open signals then |  |
| Poland, January to April 2025: BZP contract performance notice says a… `frt-pl-bzp-works-not-performed-4m` | PARTIAL | 125 | 37% | 20% | 2.25 | 58 d | 0 | 0 | 0 | no open signals then |  |
| Slovenia: the review commission annuls the whole procedure `frt-si-dkom-annul-procedure` | PARTIAL | 43 | 47% | 18% | 2.44 | 21 d | 2 | 0 | 0 | no open signals then | 37% / 12% / - / - |
| Hungary: annual plan lines with a notice-based procedure (EKR) `hu-plan-lines` | PARTIAL | 2,582 | 19% | 2% | 8.98 | 126 d | 10 | 8 | 0 | 3% / 2% (2,064) | 20% / 16% / 12% / 8% |
| Hungary: plan lines for construction works (title key words) `hu-plan-lines-construction` | PARTIAL | 430 | 11% | 1% | 7.50 | 119 d | 2 | 0 | 0 | 2% / 2% (342) | 11% / 9% / 8% / 5% |
| IDB: general procurement notice of a health or science project with n… `idb-gpn-health-science-first-medlab-goods` | PARTIAL | 81 | 14% | 30% | 1.29 | 179 d | 3 | 0 | 0 | 9% / 25% (4) | 12% / 12% / 11% / 7% |
| Italy: purchase programme lines (CUI) for medical and lab equipment `it-cui-programme-lines` | PROVEN | 1,984 | 15% | 99% | 1.01 | 152 d | 0 | 0 | 0 | no open signals then |  |
| Italy: purchase programme lines for design, engineering and construct… `it-plan-purchase-lines-construction` | PARTIAL | 3,666 | 4% | 89% | 1.00 | 123 d | 19 | 0 | 0 | 1% / 1% (181) | 5% / 4% / 3% / 2% |
| Italy: purchase programme lines for medical and laboratory supplies,… `it-plan-purchase-lines-medlab` | PARTIAL | 8,865 | 10% | 98% | 0.99 | 143 d | 24 | 0 | 0 | 3% / 0% (799) | 9% / 9% / 7% / 4% |
| Italy: works programme lines for health buildings, first year, not ye… `it-plan-works-lines-health` | PARTIAL | 1,742 | 8% | 94% | 1.01 | 198 d | 15 | 0 | 0 | 3% / 7% (86) | 9% / 8% / 7% / 5% |
| Germany: hospitals that had not tendered their mandatory digital serv… `law-de-khzg-deadline` | PARTIAL | 543 | 15% | 8% | 1.86 | 160 d | 0 | 0 | 0 | no open signals then |  |
| Germany: cities over 50,000 after the heat planning law took effect (… `law-de-wpg-in-force` | PARTIAL | 172 | 9% | 0% | 13.08 | 192 d | 0 | 0 | 0 | no open signals then |  |
| Spain: towns named with a low-emission-zone project in the Transport… `law-es-zbe-grant-list` | PARTIAL | 108 | 45% | 9% | 4.70 | 118 d | 0 | 0 | 0 | no open signals then |  |
| Spain: every town over 50,000 people must have a low-emission zone be… `law-es-zbe-population` | PARTIAL | 149 | 33% | 10% | 3.16 | 180 d | 0 | 0 | 0 | no open signals then |  |
| Finland: charging points at existing non-residential buildings by 31… `law-fi-ev-charging` | PARTIAL | 290 | 6% | 1% | 4.66 | 148 d | 0 | 0 | 0 | no open signals then |  |
| Finland: employment services move to 45 municipal employment areas on… `law-fi-te2024` | PARTIAL | 45 | 73% | 26% | 2.75 | 357 d | 0 | 0 | 0 | no open signals then |  |
| France: bio-waste sorting at source, deadline 1 Jan 2024 (AGEC law, C… `law-fr-biowaste` | PARTIAL | 777 | 8% | 3% | 2.35 | 165 d | 0 | 0 | 0 | no open signals then |  |
| France: ADEME recovery-plan grant list for bio-waste sorting at source `law-fr-biowaste-grant` | PARTIAL | 317 | 42% | 12% | 3.36 | 283 d | 0 | 0 | 0 | no open signals then |  |
| France: bio-waste sorting at source, authorities that passed the 1 Ja… `law-fr-biowaste-late` | PARTIAL | 731 | 18% | 3% | 7.03 | 84 d | 0 | 0 | 0 | no open signals then |  |
| Lithuania: every 2023 and 2024 plan line (international and simplifie… `lt-plan-cvpis-line` | PROVEN | 40,698 | 18% | 7% | 2.60 | 50 d | 0 | 0 | 0 | no open signals then |  |
| Lithuania: 2023-2024 plan lines, design and engineering (CPV 71) `lt-plan-cvpis-line-design` | PARTIAL | 5,190 | 11% | 3% | 3.87 | 60 d | 0 | 0 | 0 | no open signals then |  |
| Lithuania: 2023-2024 plan lines, energy (CPV 09, 31, 65) `lt-plan-cvpis-line-energy` | PARTIAL | 1,988 | 9% | 4% | 2.36 | 47 d | 0 | 0 | 0 | no open signals then |  |
| Lithuania: 2023-2024 plan lines marked as international procedure, co… `lt-plan-cvpis-line-intl-construction` | PARTIAL | 1,867 | 15% | 3% | 4.98 | 52 d | 0 | 0 | 0 | no open signals then |  |
| Lithuania: 2023-2024 plan lines marked as international procedure, de… `lt-plan-cvpis-line-intl-design` | PROVEN | 2,745 | 18% | 4% | 4.66 | 49 d | 0 | 0 | 0 | no open signals then |  |
| Lithuania: 2023-2024 plan lines marked as international procedure, en… `lt-plan-cvpis-line-intl-energy` | PROVEN | 1,111 | 14% | 5% | 2.83 | 39 d | 0 | 0 | 0 | no open signals then |  |
| Lithuania: 2023-2024 plan lines marked as international procedure, IT… `lt-plan-cvpis-line-intl-it` | PROVEN | 2,772 | 31% | 7% | 4.65 | 42 d | 0 | 0 | 0 | no open signals then |  |
| Lithuania: 2023-2024 plan lines marked as international procedure, me… `lt-plan-cvpis-line-intl-medlab` | PROVEN | 4,543 | 41% | 19% | 2.13 | 41 d | 0 | 0 | 0 | no open signals then |  |
| Lithuania: 2023-2024 plan lines marked as international procedure, tr… `lt-plan-cvpis-line-intl-transport` | PROVEN | 1,168 | 36% | 11% | 3.36 | 48 d | 0 | 0 | 0 | no open signals then |  |
| Lithuania: 2023-2024 plan lines, IT (CPV 30, 48, 72) `lt-plan-cvpis-line-it` | PROVEN | 5,112 | 19% | 5% | 3.85 | 46 d | 0 | 0 | 0 | no open signals then |  |
| Lithuania: 2023 and 2024 plan lines whose planned procedure is not in… `lt-plan-cvpis-line-nonintl` | PARTIAL | 19,339 | 5% | 4% | 1.27 | 124 d | 0 | 0 | 0 | no open signals then |  |
| Netherlands: Rijkswaterstaat purchase plan lines (inkoopplanning), al… `nl-plan-rws-inkoopplanning` | PROVEN | 300 | 27% | 100% | 1.00 | 164 d | 0 | 0 | 0 | 19% / 12% (167) |  |
| Netherlands: Rijkswaterstaat purchase plan lines, civil works (GWW we… `nl-plan-rws-inkoopplanning-construction` | PROVEN | 134 | 40% | 100% | 1.00 | 202 d | 0 | 0 | 0 | 28% / 21% (47) |  |
| Norway: vehicle lines of NOK 1 million or more in municipal investmen… `no-framsikt-budget-lines-vehicles-min-1m-365d` | PARTIAL | 87 | 32% | 12% | 2.60 | 121 d | 4 | 0 | 0 | 23% / 35% (23) | 33% / 31% / 25% / 13% |
| Norway: Statens vegvesen list of contracts to be advertised in the ye… `no-plan-vegvesen-contract-list` | PROVEN | 37 | 43% | 8% | 4.76 | 148 d | 0 | 0 | 0 | no open signals then |  |
| Finland: employment services move from the state to 45 municipal empl… `orgchg-fi-employment-area-host` | PARTIAL | 44 | 66% | 16% | 3.88 | 246 d | 0 | 0 | 0 | no open signals then |  |
| Finland: a law founds a new public body -> it tenders its set-up kit… `orgchg-fi-newbody-setup-kit` | PARTIAL | 84 | 61% | 40% | 1.52 | 371 d | 0 | 0 | 0 | no open signals then |  |
| England: a new integrated care board is founded -> its first own call `orgchg-gbr-icb-founding` | PARTIAL | 40 | 55% | 19% | 2.81 | 176 d | 0 | 0 | 0 | 25% / 67% (3) |  |
| England: a new integrated care board is founded -> quiet for 9 months… `orgchg-gbr-icb-wave-q3q5` | PARTIAL | 40 | 62% | 15% | 3.86 | 400 d | 0 | 0 | 0 | no open signals then |  |
| Netherlands: a merger law founds a new municipality -> insurance and… `orgchg-nld-herindeling-insurance-accountant` | PARTIAL | 36 | 69% | 37% | 1.86 | 154 d | 0 | 0 | 0 | no open signals then |  |
| Poland: lines of the FIRST version of each yearly procurement plan (B… `pl-plan-first-lines` | PROVEN | 81,885 | 45% | 99% | 1.01 | 84 d | 0 | 0 | 0 | 28% / 20% (6,683) |  |
| Poland: works lines of the FIRST version of each yearly procurement p… `pl-plan-first-lines-construction` | PROVEN | 27,020 | 52% | 96% | 1.02 | 87 d | 0 | 0 | 0 | 35% / 30% (1,961) |  |
| Poland: medical and laboratory supply lines of the FIRST version of e… `pl-plan-first-lines-medlab` | PROVEN | 4,176 | 45% | 96% | 1.01 | 84 d | 0 | 0 | 0 | 28% / 19% (307) |  |
| Romania: annual plan (PAAP) lines with a published procedure (SEAP) `ro-plan-lines` | PARTIAL | 256 | 16% | n/a | n/a | 22 d | 8 | 0 | 0 | 2% / 0% (187) | 15% / 8% / 4% / 3% |
| Romania: PAAP lines for construction works (CPV 45) `ro-plan-lines-construction` | PARTIAL | 86 | 17% | n/a | n/a | 27 d | 2 | 0 | 0 | 2% / 0% (23) | 18% / 9% / 2% / 0% |
| Romania: PAAP lines for medical and laboratory supplies (CPV 33, 38) `ro-plan-lines-medlab` | PARTIAL | 34 | 15% | n/a | n/a | 12 d | 1 | 0 | 0 | no open signals then | 13% / 6% / 0% / 0% |
| Serbia: procurement plan lines with a public procedure (Portal javnih… `rs-plan-lines` | PROVEN | 51,519 | 69% | 71% | 1.30 | 67 d | 616 | 0 | 0 | 34% / 2% (15,878) | 68% / 59% / 47% / 33% |
| Serbia: procurement plan lines with a public procedure (Portal javnih… `rs-plan-lines-2026` | PROVEN | 41,307 | 49% | 58% | 1.27 | 54 d | 4,625 | 0 | 0 | 0% / 4% (5,312) | 52% / 37% / 23% / - |
| Serbia: plan lines for construction works (CPV 45), plan year 2026 `rs-plan-lines-2026-construction` | PROVEN | 3,387 | 48% | 60% | 1.24 | 42 d | 761 | 0 | 0 | 0% / 0% (311) | 54% / 36% / 20% / - |
| Serbia: plan lines for construction works (CPV 45) `rs-plan-lines-construction` | PROVEN | 5,157 | 61% | 69% | 1.34 | 38 d | 108 | 0 | 0 | 26% / 1% (1,984) | 61% / 44% / 31% / 16% |
| Serbia: plan lines for design and engineering services (CPV 71) `rs-plan-lines-design` | PROVEN | 3,276 | 55% | 72% | 1.24 | 62 d | 71 | 0 | 0 | 32% / 3% (1,505) | 55% / 43% / 31% / 19% |
| Serbia: plan lines for energy (CPV 09, 31, 65) `rs-plan-lines-energy` | PROVEN | 5,493 | 78% | 63% | 1.37 | 58 d | 35 | 0 | 0 | 35% / 2% (1,196) | 76% / 67% / 58% / 41% |
| Serbia: plan lines for IT (CPV 48, 72, 30) `rs-plan-lines-it` | PROVEN | 4,612 | 66% | 73% | 1.25 | 94 d | 40 | 0 | 0 | 31% / 2% (1,533) | 66% / 59% / 49% / 35% |
| Serbia: plan lines for medical and laboratory supplies (CPV 33, 38) `rs-plan-lines-medlab` | PROVEN | 5,738 | 59% | 86% | 1.09 | 42 d | 106 | 0 | 0 | 20% / 1% (2,372) | 59% / 43% / 30% / 20% |
| Serbia: plan lines for transport (CPV 34, 60) `rs-plan-lines-transport` | PROVEN | 3,164 | 69% | 61% | 1.49 | 60 d | 32 | 0 | 0 | 28% / 2% (919) | 68% / 58% / 45% / 31% |
| ESP: codes of prefix MN- (shape AA-AA-99-9999) seen in a non-call not… `shape-esp-mn` | PARTIAL | 52 | 94% | 14% | 0.32 | 219 d | 0 | 0 | 0 | no open signals then |  |
| FIN: codes of prefix BC (shape AA99999) seen in a non-call notice, th… `shape-fin-bc-aa99999` | PARTIAL | 47 | 51% | 81% | 1.24 | 139 d | 1 | 0 | 0 | 42% / 0% (1) | 50% / 39% / 39% / 22% |
| Ukraine: Prozorro plans published before their planned start month `ua-plan-ahead` | PARTIAL | 324 | 69% | n/a | n/a | 111 d | 0 | 0 | 0 | 49% / 97% (71) |  |
| Ukraine: plans ahead of their start month, construction works (CPV 45) `ua-plan-ahead-construction` | PARTIAL | 34 | 65% | n/a | n/a | 161 d | 0 | 0 | 0 | no open signals then |  |
| Ukraine: plans ahead of their start month, open tenders only `ua-plan-ahead-open` | PROVEN | 240 | 85% | n/a | n/a | 111 d | 0 | 0 | 0 | 45% / 63% (70) |  |
| Ukraine: Prozorro plans published 30+ days before their planned start… `ua-plan-ahead30` | PROVEN | 324 | 69% | n/a | n/a | 111 d | 0 | 0 | 0 | 49% / 97% (71) |  |
| Ukraine: plans 30+ days ahead, construction works (CPV 45) `ua-plan-ahead30-construction` | PARTIAL | 34 | 65% | n/a | n/a | 161 d | 0 | 0 | 0 | no open signals then |  |
| UK: pipeline notices, anchored on the planned tender date stated in t… `uk-pipeline-planned-date-construction` | PARTIAL | 184 | 13% | 75% | 0.92 | 133 d | 6 | 0 | 0 | 9% / 0% (56) | 10% / 9% / 8% / 0% |
| UK: pipeline notices whose planned tender date is at most 12 months a… `uk-pipeline-planned-within-12-months` | PROVEN | 920 | 17% | 93% | 1.00 | 121 d | 0 | 0 | 0 | 4% / 4% (329) |  |
| Czech Republic: hospital on the dated list of REACT-EU project applic… `w4-asset-age-cz-react-eu-hospital-list` | PARTIAL | 113 | 19% | 7% | 2.50 | 291 d | 0 | 0 | 0 | no open signals then |  |
| Italy: project code to buy buses, trains, fire vehicles or ambulances… `w4-asset-age-it-fleet-renewal-cup-holdout2024` | PARTIAL | 317 | 15% | 57% | 1.08 | 112 d | 0 | 0 | 0 | 7% / 2% (243) |  |
| Italy: project code held by a municipality, province or metropolitan… `w4-asset-age-it-fleet-renewal-cup-municipal` | PARTIAL | 190 | 14% | 38% | 2.17 | 273 d | 0 | 0 | 0 | no open signals then |  |
| Italy: project code held by a municipality, province or metropolitan… `w4-asset-age-it-fleet-renewal-cup-municipal-anylot` | PARTIAL | 190 | 28% | 41% | 2.06 | 368 d | 0 | 0 | 0 | no open signals then |  |
| Italy: project code held by a municipality, province, metropolitan ci… `w4-asset-age-it-fleet-renewal-cup-territorial-anylot` | PARTIAL | 303 | 24% | 44% | 2.02 | 307 d | 0 | 0 | 0 | no open signals then |  |
| Italy: project code to buy trains -> vehicle tender lot under a non-d… `w4-asset-age-it-fleet-renewal-cup-train` | PARTIAL | 107 | 4% | 47% | 2.01 | 290 d | 0 | 0 | 0 | no open signals then |  |
| Italy: project code registered to replace a large hospital device mor… `w4-asset-age-it-pnrr-old-device-cup` | PARTIAL | 1,856 | 9% | 49% | 1.79 | 226 d | 0 | 0 | 0 | no open signals then |  |
| Italy: several project codes for one large device type registered by… `w4-asset-age-it-pnrr-region-device` | PARTIAL | 138 | 17% | 7% | 2.22 | 159 d | 0 | 0 | 0 | no open signals then |  |
| Poland: hospital on the Ministry of Health list of applicants for an… `w4-asset-age-pl-cardio-angiograph-applicant-list` | PARTIAL | 87 | 61% | 26% | 2.32 | 63 d | 0 | 0 | 0 | no open signals then |  |
| Poland: hospital on a Ministry of Health list of applicants for a gra… `w4-asset-age-pl-cardio-applicant-list` | PROVEN | 192 | 48% | 23% | 2.05 | 64 d | 0 | 0 | 0 | no open signals then |  |
| Poland: hospital on a Ministry of Health list of grants for a named c… `w4-asset-age-pl-cardio-device-list` | PARTIAL | 115 | 54% | 23% | 2.33 | 13 d | 0 | 0 | 0 | no open signals then |  |
| Poland: hospital on a Ministry of Health list of grants for a named d… `w4-asset-age-pl-nso-replacement-list` | PROVEN | 157 | 66% | 29% | 2.31 | 70 d | 0 | 0 | 0 | no open signals then |  |
| Portugal: hospital entity listed in a recovery-plan heavy-equipment n… `w4-asset-age-pt-prr-heavy-equipment-list` | PROVEN | 112 | 73% | 4% | 15.41 | 170 d | 0 | 0 | 0 | no open signals then |  |
| Asset age from the buyer's own past award: refuse and road maintenanc… `w4-asset-age-ted-award-clock-refuse-trucks-11y` | PARTIAL | 1,214 | 33% | 28% | 1.15 | 214 d | 0 | 0 | 0 | 6% / 5% (193) |  |
| Czech Republic: any REACT-EU project (hospitals, emergency services,… `w4-device-lists-cz-react-eu-all-regno` | PARTIAL | 638 | 35% | 80% | 1.07 | 144 d | 0 | 0 | 0 | no open signals then |  |
| Czech Republic: a REACT-EU hospital project whose public name or summ… `w4-device-lists-cz-react-eu-health-device` | PARTIAL | 104 | 81% | 62% | 1.29 | 114 d | 0 | 0 | 0 | no open signals then |  |
| Czech Republic: a hospital's REACT-EU application is on the programme… `w4-device-lists-cz-react-eu-health-reglist-regno` | PARTIAL | 100 | 61% | 94% | 1.00 | 271 d | 0 | 0 | 0 | no open signals then |  |
| Czech Republic: a hospital's REACT-EU equipment project is on a publi… `w4-device-lists-cz-react-eu-health-regno` | PARTIAL | 212 | 75% | 96% | 1.01 | 177 d | 0 | 0 | 0 | no open signals then |  |
| Poland: hospital on the Fundusz Medyczny emergency-department (SOR) l… `w4-device-lists-pl-fm-sor` | PARTIAL | 140 | 46% | 11% | 4.20 | 199 d | 0 | 0 | 0 | no open signals then |  |
| Poland: KPO application number on the Ministry of Health ranking list… `w4-device-lists-pl-kpo-id` | PARTIAL | 199 | 7% | 82% | 1.11 | 78 d | 2 | 0 | 0 | 0% / 0% (104) | 7% / 6% / 3% / 2% |
| Poland: KPO application number on the Ministry of Health ranking list… `w4-device-lists-pl-kpo-id-anycpv` | PARTIAL | 199 | 7% | 91% | 1.03 | 78 d | 2 | 0 | 0 | 0% / 0% (104) | 7% / 6% / 3% / 2% |
| Poland: hospital on a KPO health ranking list -> its own construction… `w4-device-lists-pl-kpo-org-works` | PARTIAL | 494 | 8% | 1% | 13.06 | 74 d | 7 | 0 | 0 | 7% / 2% (392) | 8% / 6% / 4% / 1% |
| Poland: hospital on the published list of offerors of a Ministry of H… `w4-device-lists-pl-npchuk-applicants-narrow` | PARTIAL | 168 | 43% | 14% | 3.04 | 64 d | 0 | 0 | 0 | no open signals then |  |
| Poland: hospital on a result list of a Ministry of Health cardiology… `w4-device-lists-pl-npchuk-results` | PARTIAL | 108 | 46% | 26% | 1.79 | 14 d | 0 | 0 | 0 | no open signals then |  |
| Romania: on a Ministry of Health list of PNRR-funded medical equipmen… `w4-device-lists-ro-pnrr-health-list-org-anycpv` | PROVEN | 184 | 35% | 7% | 4.80 | 193 d | 0 | 0 | 0 | no open signals then |  |
| Romania: on a Ministry of Health list of PNRR-funded medical equipmen… `w4-device-lists-ro-pnrr-health-list-org-object` | PROVEN | 184 | 68% | 24% | 2.88 | 152 d | 0 | 0 | 0 | no open signals then |  |
| Romania: on the Ministry of Health I2.4 list (infection-control equip… `w4-device-lists-ro-pnrr-i24-org` | PARTIAL | 116 | 37% | 9% | 3.78 | 159 d | 0 | 0 | 0 | no open signals then |  |
| Korea: KONEPS order plan published a month or more ahead, medical nam… `w4-exhaust-jpkr-kr-orderplan-medical-ahead` | PARTIAL | 1,563 | 36% | 7% | 4.81 | 16 d | 412 | 0 | 0 | 13% / 2% (289) | 36% / 16% / 9% / 1% |
| Korea: KONEPS order plan published a month or more ahead, medical and… `w4-exhaust-jpkr-kr-orderplan-medlab-ahead` | PARTIAL | 2,217 | 33% | 6% | 5.02 | 24 d | 480 | 0 | 0 | 13% / 3% (366) | 34% / 17% / 10% / 1% |
| Norway: market-dialogue, supplier-conference and RFI notices on Doffi… `w4-exhaust-mkt-no-doffin-dialogue-it` | PROVEN | 586 | 30% | 7% | 4.22 | 116 d | 197 | 1 | 0 | 13% / 12% (142) | 31% / 29% / 22% / 11% |
| Scotland: prior information and planned-procurement notices on Public… `w4-exhaust-mkt-sco-pcs-pin-site-only` | PROVEN | 1,333 | 35% | 5% | 6.42 | 61 d | 245 | 1 | 0 | 11% / 16% (254) | 36% / 29% / 16% / 7% |
| Sweden: requests for information on e-Avrop, then the buyer's call on… `w4-exhaust-mkt-se-eavrop-rfi-medical` | PROVEN | 255 | 51% | 8% | 5.90 | 155 d | 7 | 0 | 0 | 29% / 45% (94) | 49% / 48% / 39% / 30% |
| UK: planned procurement notices (Find a Tender UK3), same procurement… `w4-exhaust-mkt-uk3-ocid-transport` | PROVEN | 35 | 66% | n/a | n/a | 46 d | 27 | 0 | 0 | 13% / 0% (2) | 51% / 39% / 9% / - |
| Norway: advisory notices on Doffin not sent to TED, same object (it) `w4-exhaust-portal-no-doffin-national-advisory-same-object-it` | PROVEN | 280 | 24% | 3% | 7.15 | 88 d | 99 | 0 | 0 | 8% / 11% (73) | 22% / 22% / 13% / 7% |
| Norway: advisory notices on Doffin not sent to TED, same object (medi… `w4-exhaust-portal-no-doffin-national-advisory-same-object-medical` | PARTIAL | 64 | 23% | 8% | 2.76 | 62 d | 11 | 0 | 0 | 2% / 20% (15) | 29% / 22% / 13% / 6% |
| Norway: advisory notices on Doffin not sent to TED, same object (tran… `w4-exhaust-portal-no-doffin-national-advisory-same-object-transport` | PROVEN | 52 | 27% | 5% | 4.68 | 74 d | 22 | 0 | 0 | 10% / 9% (11) | 23% / 20% / 10% / 2% |
| Taiwan: public review of tender documents (PCC), budget of TWD 1 bill… `w4-exhaust-tw-public-review-large` | PROVEN | 427 | 62% | 93% | 1.07 | 32 d | 12 | 0 | 0 | 42% / 41% (17) | 62% / 45% / - / - |
| Taiwan: public request for reference information from suppliers (PCC)… `w4-exhaust-tw-rfi-org-low` | PARTIAL | 20,163 | 3% | 97% | 1.01 | 31 d | 4,178 | 1 | 0 | 1% / 1% (3,615) | 3% / 2% / - / - |
| Italy: school project on the ministry's funded ranking list -> works… `w4bs-it-school-ranking-works-anylot` | PROVEN | 3,777 | 85% | 98% | 1.02 | 229 d | 0 | 0 | 0 | 21% / 1% (215) |  |
| Estonia: a procedure ends with no winner in any lot `w4cd-baltbg-ee-cancel-relaunch` | PARTIAL | 2,416 | 36% | 6% | 5.64 | 13 d | 0 | 0 | 0 | 4% / 4% (294) |  |
| Latvia: every bid at the opening is above the buyer's planned price `w4cd-baltbg-lv-over-budget-opening` | PARTIAL | 266 | 24% | 4% | 5.87 | 23 d | 0 | 0 | 0 | 8% / 5% (40) |  |
| Slovakia: the buyer itself stops a tender (needs changed or no money)… `w4cd-czsk-sk-buyer-stopped-relaunch` | PARTIAL | 202 | 37% | 23% | 1.62 | 29 d | 0 | 0 | 0 | 3% / 10% (50) |  |
| Slovakia: a result notice in the ÚVO bulletin says no winner was chos… `w4cd-czsk-sk-cancel-relaunch` | PARTIAL | 718 | 43% | 21% | 2.04 | 18 d | 0 | 0 | 0 | 5% / 5% (202) |  |
| Spain: a PLACSP tender that was open in the feed ends deserted (no va… `w4cd-ites-es-placsp-desierto-seen-open` | PROVEN | 13,691 | 35% | 12% | 3.07 | 31 d | 0 | 0 | 0 | 6% / 5% (2,170) |  |
| Spain: a PLACSP tender ends deserted, withdrawn or annulled and the s… `w4cd-ites-es-placsp-failed-same-object` | PARTIAL | 23,239 | 29% | 9% | 3.16 | 28 d | 0 | 0 | 0 | 5% / 4% (3,761) |  |
| Spain (clean cohort): a PLACSP tender that was open in the feed ends… `w4cd-ites-es-placsp-failed-seen-open` | PARTIAL | 17,125 | 37% | 11% | 3.34 | 28 d | 0 | 0 | 0 | 6% / 5% (2,624) |  |
| Italy: a tender lot ends without a winner and the project code (CUP)… `w4cd-ites-it-cup-failed-lot` | PARTIAL | 2,267 | 32% | 11% | 2.95 | 20 d | 0 | 0 | 0 | 4% / 5% (372) |  |
| Italy: a whole procedure ends without a winner and the same buyer ope… `w4cd-ites-it-failed-same-object` | PARTIAL | 7,495 | 17% | 4% | 4.06 | 18 d | 0 | 0 | 0 | 2% / 2% (1,547) |  |
| Italy: a whole procedure ends not awarded or with no operator selecte… `w4cd-ites-it-noaward-same-object` | PARTIAL | 2,677 | 16% | 5% | 3.43 | 28 d | 0 | 0 | 0 | 2% / 2% (682) |  |
| Poland, national bulletin: the whole procedure was cancelled, the sam… `w4cd-pl-bzp-cancel` | PARTIAL | 29,531 | 51% | 19% | 2.73 | 11 d | 0 | 0 | 0 | 13% / 12% (8,255) |  |
| Poland, national bulletin: cancelled because every price was over the… `w4cd-pl-bzp-cancel-overbudget` | PARTIAL | 11,762 | 57% | 19% | 2.95 | 10 d | 0 | 0 | 0 | 13% / 13% (2,899) |  |
| Poland: on opening day every bid is above the stated budget `w4cd-pl-opening-over-budget` | PARTIAL | 250 | 24% | 14% | 1.68 | 26 d | 0 | 0 | 0 | no open signals then |  |
| The buyer publishes a change notice saying it intends to cancel a run… `w4cd-ted-cancel-intent` | PARTIAL | 1,103 | 37% | 5% | 7.10 | 20 d | 0 | 0 | 0 | 7% / 7% (241) |  |
| A construction tender (works, materials or machinery) ends with no wi… `w4cd-ted-construction-long-lead` | PARTIAL | 2,230 | 36% | 8% | 4.83 | 27 d | 0 | 0 | 0 | 11% / 11% (324) |  |
| A tender for construction materials or machinery ends with no winner,… `w4cd-ted-construction-supplies-nowinner` | PARTIAL | 1,308 | 29% | 5% | 5.39 | 24 d | 0 | 0 | 0 | 7% / 8% (220) |  |
| A tender ends with no winner in a country where the re-run takes long… `w4cd-ted-long-lead-countries` | PARTIAL | 6,000 | 39% | 11% | 3.49 | 30 d | 0 | 0 | 0 | 13% / 13% (933) |  |
| A medical or laboratory tender ends with no winner in central, easter… `w4cd-ted-medical-lab-east-south` | PARTIAL | 6,000 | 43% | 18% | 2.39 | 22 d | 0 | 0 | 0 | 14% / 12% (884) |  |
| A medical tender ends with no winner in Poland, Bulgaria or Romania `w4cd-ted-medical-pl-bg-ro` | PARTIAL | 3,421 | 45% | 27% | 1.63 | 24 d | 0 | 0 | 0 | 16% / 11% (466) |  |
| Nobody bid: the result notice says no tenders were received, and the… `w4cd-ted-no-bids` | PARTIAL | 6,000 | 31% | 10% | 3.00 | 27 d | 0 | 0 | 0 | 9% / 8% (1,086) |  |
| Nobody bid, in a country where the re-run takes long (Spain, Bulgaria… `w4cd-ted-no-bids-long-lead` | PARTIAL | 6,000 | 39% | 16% | 2.39 | 28 d | 0 | 0 | 0 | 13% / 13% (1,023) |  |
| A construction works tender ends with no winner, and the same works c… `w4cd-ted-works-nowinner` | PARTIAL | 6,000 | 33% | 7% | 5.09 | 23 d | 0 | 0 | 0 | 10% / 11% (879) |  |
| ADB: a medical or laboratory equipment package named in the project a… `w4df-adb-pam-package-medtech-call` | PARTIAL | 43 | 5% | 19% | 4.05 | 772 d | 23 | 0 | 0 | 3% / 8% (25) | 7% / 7% / 7% / 7% |
| ADB: the project administration manual lists works packages planned a… `w4df-adb-pam-works-project-call` | PROVEN | 34 | 32% | 45% | 1.72 | 249 d | 4 | 0 | 0 | 14% / 100% (1) | 21% / 19% / 16% / 11% |
| ADB: infrastructure project enters the pipeline and its number is not… `w4df-adb-pipeline-infra-new-first-call` | PROVEN | 345 | 27% | 47% | 1.61 | 392 d | 20 | 0 | 0 | 4% / 0% (54) | 25% / 24% / 22% / 19% |
| Spain: state road project finally approved in the official gazette (p… `w4pi-es-boe-road-approval` | PARTIAL | 147 | 36% | 100% | 1.00 | 272 d | 63 | 0 | 0 | 15% / 4% (76) | 32% / 31% / 28% / 22% |
| Spain: state road project finally approved in the official gazette (p… `w4pi-es-boe-road-approval-newkey` | PROVEN | 141 | 37% | 100% | 1.00 | 274 d | 55 | 0 | 0 | 15% / 4% (68) | 33% / 33% / 29% / 23% |
| Spain: state road project put on public display in the official gazet… `w4pi-es-boe-road-display` | PARTIAL | 146 | 35% | n/a | n/a | 471 d | 104 | 0 | 0 | 11% / 3% (119) | 29% / 29% / 29% / 27% |
| Spain: state road project put on public display in the official gazet… `w4pi-es-boe-road-display-newkey` | PROVEN | 144 | 35% | n/a | n/a | 471 d | 93 | 0 | 0 | 11% / 3% (110) | 30% / 30% / 30% / 28% |
| Spain: state road project put on public display in the official gazet… `w4pi-es-boe-road-display-placsp` | PARTIAL | 146 | 36% | n/a | n/a | 446 d | 104 | 0 | 0 | 12% / 2% (118) | 29% / 29% / 29% / 28% |
| Spain: state water project approved after public display (BOE notice) `w4pi-es-boe-statewater-approval` | PARTIAL | 45 | 33% | 0% | 24.11 | 90 d | 19 | 0 | 0 | 9% / 0% (12) | 30% / 24% / 16% / 7% |
| France: building permit of a public body outside its seat town, then… `w4pi-fr-permit-site-works` | PARTIAL | 1,645 | 23% | 12% | 1.92 | 86 d | 0 | 0 | 0 | 7% / 6% (366) |  |
| Australia: planned procurements in annual procurement plans, construc… `w4pw-au-planned-construction` | PARTIAL | 432 | 26% | 100% | 1.00 | 126 d | 0 | 0 | 0 | 3% / 0% (1) |  |
| Australia: planned procurements in annual procurement plans, energy `w4pw-au-planned-energy` | PROVEN | 30 | 23% | 100% | 1.00 | 178 d | 0 | 0 | 0 | 4% / 0% (1) |  |
| Australia: planned procurements in AusTender annual procurement plans… `w4pw-au-planned-procurements` | PROVEN | 1,029 | 28% | 97% | 1.01 | 113 d | 13 | 3 | 0 | 11% / 10% (30) | 28% / 24% / 18% / 11% |
| Australia: planned procurements, counted from the planned quarter `w4pw-au-planned-procurements-quarter` | PROVEN | 1,105 | 24% | 83% | 1.03 | 101 d | 0 | 0 | 0 | 16% / 25% (12) |  |
| Australia: planned procurements in annual procurement plans, transport `w4pw-au-planned-transport` | PROVEN | 34 | 41% | 97% | 1.00 | 159 d | 3 | 0 | 0 | 12% / 0% (4) | 23% / 22% / 14% / - |
| China (Shanghai): procurement intentions, all sectors, join on the pr… `w4pw-cn-sh-intent-name` | PROVEN | 7,289 | 55% | 8% | 6.89 | 54 d | 0 | 0 | 0 | 13% / 6% (752) |  |
| China (Shanghai): procurement intentions, rule A with a minimum budget `w4pw-cn-sh-intent-name-budget` | PROVEN | 6,304 | 63% | 9% | 7.01 | 54 d | 0 | 0 | 0 | 17% / 8% (594) |  |
| China (Shanghai): procurement intentions, construction, join on the p… `w4pw-cn-sh-intent-name-construction` | PROVEN | 2,568 | 60% | 5% | 12.49 | 54 d | 0 | 0 | 0 | 14% / 5% (282) |  |
| China (Shanghai): procurement intentions, it, join on the project name `w4pw-cn-sh-intent-name-it` | PROVEN | 1,197 | 59% | 11% | 5.49 | 63 d | 0 | 0 | 0 | 23% / 7% (113) |  |
| China (Shanghai): procurement intentions, lab, join on the project na… `w4pw-cn-sh-intent-name-lab` | PROVEN | 152 | 69% | 6% | 10.62 | 65 d | 0 | 0 | 0 | no open signals then |  |
| China (Shanghai): procurement intentions, medical, join on the projec… `w4pw-cn-sh-intent-name-medical` | PROVEN | 214 | 61% | 8% | 7.41 | 77 d | 0 | 0 | 0 | 19% / 15% (13) |  |
| China (Shanghai): procurement intentions, other, join on the project… `w4pw-cn-sh-intent-name-other` | PROVEN | 2,885 | 48% | 9% | 5.11 | 49 d | 0 | 0 | 0 | 8% / 6% (325) |  |
| China (Shanghai): procurement intentions, all sectors, strict join on… `w4pw-cn-sh-intent-name-strict` | PROVEN | 6,945 | 54% | 7% | 7.32 | 55 d | 0 | 0 | 0 | 13% / 6% (763) |  |
| China (Shanghai): procurement intentions, lab, strict join on the pro… `w4pw-cn-sh-intent-name-strict-lab` | PROVEN | 150 | 67% | 6% | 10.80 | 65 d | 0 | 0 | 0 | no open signals then |  |
| China (Shanghai): procurement intentions, medical, strict join on the… `w4pw-cn-sh-intent-name-strict-medical` | PROVEN | 209 | 59% | 8% | 7.05 | 75 d | 0 | 0 | 0 | 16% / 17% (12) |  |
| China (Shanghai): procurement intentions, transport, join on the proj… `w4pw-cn-sh-intent-name-transport` | PROVEN | 244 | 48% | 12% | 3.90 | 47 d | 0 | 0 | 0 | 7% / 8% (13) |  |
| China (Zhejiang): procurement intentions, all sectors, join on the pr… `w4pw-cn-zj-intent-name` | PROVEN | 21,947 | 56% | 9% | 6.23 | 55 d | 0 | 0 | 0 | 14% / 7% (2,416) |  |
| Colombia: annual purchase plan line, then the process created from th… `w4pw-co-paa-line-link` | PROVEN | 7,499 | 18% | 98% | 1.00 | 40 d | 0 | 0 | 0 | 0% / 0% (45) |  |
| Colombia: any plan line, then the open competitive process created fr… `w4pw-co-paa-open-all` | PARTIAL | 8,125 | 2% | 36% | 1.05 | 84 d | 0 | 0 | 0 | 0% / 0% (45) |  |
| Colombia: plan line with an open planned method, then the open compet… `w4pw-co-paa-open-method` | PARTIAL | 742 | 10% | 89% | 0.98 | 91 d | 0 | 0 | 0 | no open signals then |  |
| Japan: works order forecast, notice planned within 4 months -> tender… `w4pw-jp-ppi-works-forecast-energy` | PARTIAL | 103 | 57% | 0% | 119.00 | 45 d | 0 | 0 | 0 | no open signals then |  |
| Japan: works order forecast, notice planned within 4 months -> tender… `w4pw-jp-ppi-works-forecast-transport` | PARTIAL | 695 | 57% | 1% | 76.93 | 54 d | 0 | 0 | 0 | no open signals then |  |
| Vietnam: package planned for competitive bidding in a contractor-sele… `w4pw-vn-khlcnt-open-package` | PARTIAL | 960 | 78% | 70% | 1.41 | 9 d | 0 | 0 | 0 | 24% / 33% (3) |  |
| Vietnam: planned competitive package -> invitation to bid (constructi… `w4pw-vn-khlcnt-open-package-construction` | PARTIAL | 486 | 80% | 61% | 1.59 | 8 d | 0 | 0 | 0 | no open signals then |  |
| Vietnam: planned competitive package -> invitation to bid (energy) `w4pw-vn-khlcnt-open-package-energy` | PARTIAL | 119 | 74% | 95% | 1.05 | 10 d | 0 | 0 | 0 | no open signals then |  |
| Vietnam: planned competitive package -> invitation to bid (it) `w4pw-vn-khlcnt-open-package-it` | PARTIAL | 36 | 89% | 55% | 1.74 | 8 d | 0 | 0 | 0 | no open signals then |  |
| Vietnam: planned competitive package whose planned start is 30 days o… `w4pw-vn-khlcnt-open-package-later-start` | PARTIAL | 55 | 15% | 86% | 1.10 | 64 d | 0 | 0 | 0 | no open signals then |  |
| Vietnam: planned competitive package -> invitation to bid (medical) `w4pw-vn-khlcnt-open-package-medical` | PARTIAL | 85 | 80% | 88% | 1.14 | 17 d | 0 | 0 | 0 | no open signals then |  |
| Vietnam: planned competitive package -> invitation to bid (other) `w4pw-vn-khlcnt-open-package-other` | PARTIAL | 183 | 73% | 69% | 1.42 | 9 d | 0 | 0 | 0 | no open signals then |  |
| Vietnam: planned competitive package -> invitation to bid (transport) `w4pw-vn-khlcnt-open-package-transport` | PARTIAL | 47 | 81% | 71% | 1.38 | 12 d | 0 | 0 | 0 | no open signals then |  |
| Timing study: 120 days before a generic or biosimilar becomes availab… `w4s-excl-de-patent-end-actual` | PARTIAL | 115 | 59% | 9% | 6.52 | 84 d | 0 | 0 | 0 | 35% / 44% (18) |  |
| Spain head to head: EU opinion date of the first copy (clean list, co… `w4s-excl-es-clean-h2h-eu-date` | PARTIAL | 191 | 13% | 3% | 3.57 | 358 d | 0 | 0 | 0 | 1% / 0% (17) |  |
| Spain head to head: Spanish market date of the first copy (clean list… `w4s-excl-es-clean-h2h-market-date` | PROVEN | 191 | 24% | 1% | 21.27 | 244 d | 0 | 0 | 0 | 8% / 8% (66) |  |
| Spain: first generic or biosimilar on the market, regional health ser… `w4s-excl-es-clean-regional-no-osakidetza` | PROVEN | 341 | 13% | 2% | 7.34 | 308 d | 351 | 0 | 0 | 8% / 6% (296) | 12% / 12% / 10% / 9% |
| Spain: first generic or biosimilar on the market -> call by a regiona… `w4s-excl-es-nat-regional-outside-three` | PARTIAL | 716 | 6% | 1% | 5.20 | 338 d | 502 | 0 | 0 | 4% / 4% (438) | 7% / 7% / 6% / 5% |
| France: first generic or biosimilar declared marketed, hospital buyer… `w4s-excl-fr-first-copy-marketed-corpus-text` | PARTIAL | 1,103 | 4% | 1% | 4.91 | 133 d | 1,202 | 0 | 0 | 2% / 0% (876) | 3% / 3% / 2% / 2% |
| France: first generic or biosimilar declared marketed, a targeted cal… `w4s-excl-fr-first-copy-marketed-targeted-purchasing-groups` | PARTIAL | 283 | 5% | 1% | 4.65 | 85 d | 252 | 0 | 0 | 1% / 0% (199) | 4% / 3% / 2% / 1% |
| Germany: a federal road bridge with a poor condition grade, a tender… `w4sa-disasters-de-bridge-grade-tender` | PARTIAL | 1,975 | 2% | n/a | n/a | 427 d | 0 | 0 | 0 | no open signals then |  |
| Spain, DANA of October 2024: listed municipality, competitive reconst… `w4sa-disasters-es-dana-list-competitive` | PARTIAL | 104 | 48% | 1% | 27.60 | 326 d | 0 | 0 | 0 | 0% / 0% (25) |  |
| Spain, DANA of October 2024: listed municipality, emergency or direct… `w4sa-disasters-es-dana-list-emergency` | PARTIAL | 104 | 39% | 4% | 8.13 | 44 d | 0 | 0 | 0 | no open signals then |  |
| Italy, May 2023 floods: the Commissioner funds a named repair, a comp… `w4sa-disasters-it-commissioner-list-competitive` | PROVEN | 480 | 21% | 92% | 0.94 | 249 d | 0 | 0 | 0 | 3% / 0% (174) |  |
| Italy, May 2023 floods: the Commissioner funds a named repair, a dire… `w4sa-disasters-it-commissioner-list-direct` | PROVEN | 3,796 | 31% | 93% | 1.02 | 147 d | 0 | 0 | 0 | no open signals then |  |
| Italy, May 2023 floods: listed municipality, competitive reconstructi… `w4sa-disasters-it-flood-list-competitive` | PARTIAL | 91 | 22% | 1% | 13.00 | 568 d | 0 | 0 | 0 | no open signals then |  |
| Poland, September 2024 flood: gmina or powiat inside the state-of-dis… `w4sa-disasters-pl-disaster-area-direct` | PARTIAL | 198 | 11% | 1% | 8.05 | 66 d | 0 | 0 | 0 | no open signals then |  |
| UK: school on the DfE confirmed-RAAC list, then a DfE construction ca… `w4sa-uk-raac-schools-dfe-calloff` | PARTIAL | 240 | 8% | 7% | 0.33 | 505 d | 0 | 0 | 0 | 0% / 0% (3) |  |
| UK: RAAC school put on the School Rebuilding Programme route (8 Feb 2… `w4sa-uk-raac-srp-route-dfe-calloff` | PARTIAL | 119 | 17% | 0% | 1.00 | 456 d | 0 | 0 | 0 | no open signals then |  |
| Connecticut: a school project of 5 million dollars or more is put on… `w4us-ct-priority-list-major-construction-cut202104` | PARTIAL | 35 | 54% | 22% | 2.32 | 321 d | 5 | 0 | 0 | no open signals then | 22% / 21% / 11% / 6% |
| USA, New York City: capital project in the Design phase on the Capita… `w4us-nyc-dashboard-phase` | PARTIAL | 445 | 4% | 100% | 1.00 | 149 d | 392 | 0 | 0 | no open signals then | 6% / 4% / 3% / 2% |
| USA, Virginia: Six-Year Improvement Program line with the constructio… `w4us-vdot-syip-cn-underway` | PARTIAL | 270 | 29% | 100% | 1.00 | 244 d | 0 | 0 | 0 | no open signals then |  |
| World Bank: health project approved, then the first hospital, clinic… `wb-appraisal-health-facility-works` | PARTIAL | 148 | 12% | 31% | 1.62 | 811 d | 1 | 0 | 0 | 6% / 0% (13) | 12% / 12% / 11% / 11% |
| World Bank: health project approved, then the first medical or labora… `wb-appraisal-health-medlab-goods` | PARTIAL | 149 | 19% | 31% | 1.48 | 528 d | 0 | 0 | 0 | no open signals then |  |
| World Bank: general procurement notice, then the first tender (projec… `wb-gpn-fresh-first-bid` | PARTIAL | 1,446 | 37% | 16% | 3.31 | 172 d | 100 | 0 | 0 | 22% / 25% (113) | 37% / 36% / 31% / 22% |
| World Bank: health project enters the pipeline, then the first medica… `wb-pipeline-health-medlab-goods` | PROVEN | 174 | 24% | 31% | 1.88 | 788 d | 0 | 0 | 0 | 5% / 17% (6) |  |
| World Bank: medical and lab goods lines in borrowers' published procu… `wb-procurement-plan-lines-medical` | PARTIAL | 360 | 6% | 35% | 1.64 | 70 d | 125 | 0 | 0 | 1% / 1% (437) | 6% / 4% / 3% / 2% |

The last column is what silence does: the likelihood of the whole signal on the day it appears, and after 30, 90 and 180 days with no tender (same correction as the forecast; "-" = the window is shorter).

For identifier joins the baseline column is the card's control figure, not a chance rate: a code cannot be quoted by chance.

## Hand check of this lane's PROVEN cards (lead's note of 22:15 UTC)

For each of the 10 PROVEN cards this lane made, 20 hits were drawn in a fixed pseudo-random order from the card's event list and read by hand: 200 hits. 7 cards hold; 3 do not hold as proven and are shown as PARTIAL (caveat files in `hackathon/wave4/caveats/`; the cards themselves are unchanged).

| Card | Hits read | Same purchase | Another purchase | Unclear | Outcome | What the reading found |
|---|---|---|---|---|---|---|
| `w4f-fi-hilma-prior-notices-same-object` | 20 | 18 | 2 | 0 | holds | Both wrong hits share only the buyer's name at the start of the title (a notice channel against a backup call; nurse-call systems against camera surveillance). |
| `w4f-fi-buyer-calendars-same-object` | 20 | 18 | 1 | 1 | holds | Wrong hit: translation services against kitchen machines, both titles start with the city's name. Unclear: a one-word title (school transport). 3 hits come 2 to 6 days after the calendar row. |
| `w4f-fi-hilma-plan-entries-same-object` | 20 | 17 | 2 | 1 | holds | Both wrong hits are one buyer's rehabilitation lines for adults matched to its call for children and young people. |
| `w4f-us-sam-sources-sought-office-title` | 20 | 17 | 2 | 1 | holds | Wrong hits: a blood bank analyser against hospital beds (the two rare words are the hospital system's name) and grave liners for another cemetery. |
| `w4f-us-sam-sources-sought` | 20 | 20 | 0 | 0 | holds | Every hit carries the notice's own solicitation number. |
| `w4f-es-eqc-grants-all` | 20 | 20 | 0 | 0 | holds | Every hit quotes the grant's own EQC code; one of the 20 is the building work for the funded facility, not the instrument. |
| `w4f-contract-end-same-object-timing-all` | 20 | 16 | 1 | 3 | shown as PARTIAL | Wrong hit: one cancer drug against another (titles share their first 30 characters). Unclear: a generic title (supply of medical equipment), a wider drug lot, the same service at other stations. Lane w4-near-miss read 20 hits of the sample card of the same rule and found 10 same, 8 different, 2 unclear: 26 of 40 together. Against the window just before the signal the lift is 1.36 (32% against 24%), under the 1.5 bar. Rows keep a number (still above baseline), multiplied by 26/40. |
| `w4f-fi-hilma-prior-notices` | 20 | 8 | 12 | 0 | shown as PARTIAL | Counts any call of the buyer in the CPV class; replaced in the forecast by its same-object twin. |
| `w4f-ted-prior-notices-all` | 20 | 12 | 8 | 0 | shown as PARTIAL | Counts any call of the buyer in the CPV class; replaced in the forecast by its same-object twin, whose 43% matches this reading (12 of 20 of 74% is 44%). |
| `w4f-ted-prior-notices-same-object` | 20 | 16 | 1 | 3 | holds | Built and benched at 22:23 UTC as the same-object twin of the class-level card: 43% of 55,606 against 8.8% on random days. Wrong hit: another work package of the same school building project. Unclear: a generic title (supply of software licences) and two bus-service calls whose scope may differ. |

- Thin early tender list (check a). Tender lists by quarter: TED corpus 161,648 to 231,948 calls a quarter from 2021 Q1 to 2026 Q3; Hilma list about 1,900 to 3,750 a quarter from 2021 Q1; SAM.gov list 3,356 to 9,970 a quarter from 2022 Q4. None has a thin early stretch, so no random-day baseline is lowered that way.
- First-sighting rules (check b). No card is a first-sighting rule about an organisation: every buyer has calls on the list before its signal. But on a same-object card the object is named by the signal, so random days before it are mostly empty by construction and the card's lift over random days is too high. The fair comparison is the same window just before the signal: contract end 32% after against 24% before (lift 1.36, under the bar: shown as PARTIAL); TED prior notices 43% against 11%; Finnish prior notices 36% against 3.1%; Finnish calendars 34% against 7.8%; Finnish plan entries 18% against 3.0%; US sources sought by office and title 29% against 5.0%. Those five stay far above the bar. 723 calendar rows are dated by their first Internet Archive capture; that dates the signal late, not early, so it shortens leads and cannot lower a baseline.
- Bundles and pairs. None of the different-purchase hits is in a bundle or in the pairs file: the bundles are open cases (no tender yet) and the 34 pairs join on an identifier and were opened at both ends.
- What changed in the forecast. Finnish prior-notice rows now carry the same-object likelihood (card `w4f-fi-hilma-prior-notices-same-object`), not the class-level one. For TED prior notices a same-object twin was built from the same 74,240 notices and benched after the hand read: `w4f-ted-prior-notices-same-object`, PROVEN, 43% of 55,606 got a call with the same title start against 8.8% on random days (lift 4.83, median lead 45 days). TED prior-notice rows now carry that likelihood; the class-level card `w4f-ted-prior-notices-all` is no longer used. Contract-end rows keep a number (32% against 24% in the window before is still above baseline) but every likelihood is multiplied by 26/40, the share of hits that two lanes' hand reads found to be the same purchase coming back. The sealed copies of 20:00, 20:01 and 21:56 UTC still carry the class-level likelihoods for these rows; the latest seal carries the new ones.

### Caveat files of all lanes (lead's note of 22:36 UTC)

The directory `hackathon/wave4/caveats/` is read again at every build; 155 files matched a card at the last one. A card shown as DEAD carries no likelihood (14 cards). A card shown as PARTIAL keeps a number only if it still passes this lane's rule for PARTIAL cards (exact identifier join with a hit rate above 1%, or a lift over the same organisations on random days whose lower end is above 1), counted with the caveat's own tighter figures where it gives them. That was read by hand from each caveat's reason for the cards the forecast uses: 34 such cards are now "watch, not scored", 80 keep a number (for 29 of them every row's likelihood is multiplied by the share of the card's hits that its lane found to be the purchase itself), and 3 class-level cards are replaced by their same-object twin.

Rows changed, the sealed copy of 21:56 UTC against the latest one: 59,852 scored rows were led by a card that now has a caveat (10,802 expected tenders). 4,696 of them no longer carry a number or were replaced by a same-object row; 55,156 still do, 51,692 with a lower likelihood, 1,042 unchanged, 2,422 higher (another signal on the same purchase now leads). Expected tenders on the rows that stay: 7,002. The whole forecast went from 290,797 scored rows (34,071 expected tenders) to 485,798 (49,547).

| Card with a caveat | Lane | Shown as | Scored rows at 21:56 | Still scored | Expected before | Expected after | What happens now |
|---|---|---|---|---|---|---|---|
| `w4f-contract-end-same-object-timing-all` | w4-forecast | PARTIAL | 51,470 | 51,441 | 8,657 | 6,254 | number kept, multiplied by 0.65 (26 of 40 hits read by hand by two lanes are the same purchase coming back) |
| `w4f-ted-prior-notices-all` | w4-forecast | PARTIAL | 4,705 | 749 | 1,245 | 266 | replaced by `w4f-ted-prior-notices-same-object`: 8,841 rows, 889 expected |
| `w4s-excl-ema-substance-buyers` | w4-supplier-side | PARTIAL | 936 | 936 | 53 | 54 | number kept: still above baseline, caveat gives no tighter count of hits |
| `w4f-fi-hilma-prior-notices` | w4-forecast | PARTIAL | 807 | 142 | 391 | 56 | replaced by `w4f-fi-hilma-prior-notices-same-object`: 1,857 rows, 310 expected |
| `w4-exhaust-pin-planned-date-all` | w4-exhaust | PARTIAL | 176 | 176 | 80 | 85 | watch, not scored: class-level card; its lane says to use the same-title cards (w4-exhaust-pin-planned-date-all-same-object) |
| `wb-supervision-consultant-works` | w4-devfinance | PARTIAL | 167 | 167 | 52 | 27 | number kept, multiplied by 0.47 (30.5% follow at object level, against 64% on the card) |
| `w4-precursors-czsk-joint` | w4-precursors | PARTIAL | 158 | 158 | 5 | 4 | number kept, multiplied by 0.67 (22 of 33 hits read by hand name the same purchase) |
| `wb-design-consultant-works` | w4-devfinance | PARTIAL | 153 | 153 | 53 | 19 | number kept, multiplied by 0.33 (19.6% follow when the works tender must name the designed object, against 59% on the card) |
| `idb-approval-first-goods` | lead (hand reader of w4-devfinance recommended PARTIAL) | PARTIAL | 132 | 122 | 20 | 16 | number kept: still above baseline, caveat gives no tighter count of hits |
| `w4pi-fi-roadplan-approval` | w4-permits-infra | PARTIAL | 124 | 124 | 9 | 9 | number kept: still above baseline, caveat gives no tighter count of hits |
| `w4pi-fi-roadplan-display` | w4-permits-infra | PARTIAL | 123 | 123 | 11 | 11 | number kept: still above baseline, caveat gives no tighter count of hits |
| `w4pi-fi-roadplan-consultation` | w4-permits-infra | PARTIAL | 119 | 119 | 10 | 10 | number kept: still above baseline, caveat gives no tighter count of hits |
| `w4-exhaust-mkt-uk2-planned-date` | w4-exhaust | PARTIAL | 114 | 96 | 27 | 16 | watch, not scored: 181 of 1,150 sampled were edited, median 90 days later), so a back-test anchored on it flatters the rule |
| `idb-approval-first-works` | lead (hand reader of w4-devfinance recommended PARTIAL) | PARTIAL | 88 | 85 | 21 | 21 | number kept: still above baseline, caveat gives no tighter count of hits |
| `idb-pipeline-entry-first-works-goods` | lead (hand reader of w4-devfinance recommended PARTIAL) | PARTIAL | 69 | 69 | 10 | 9 | number kept: still above baseline, caveat gives no tighter count of hits |
| `w4-exhaust-pin-planned-date-sector-services` | w4-exhaust | PARTIAL | 62 | 61 | 24 | 22 | watch, not scored: class-level card; its lane says to use the same-title cards (w4-exhaust-pin-planned-date-all-same-object) |
| `w4pi-fi-roadplan-start-design` | w4-permits-infra | PARTIAL | 60 | 60 | 3 | 3 | number kept: still above baseline, caveat gives no tighter count of hits |
| `w4-exhaust-pin-planned-date-two-months-or-more-ahead` | w4-exhaust | PARTIAL | 56 | 56 | 23 | 24 | watch, not scored: class-level card; its lane says to use the same-title cards (w4-exhaust-pin-planned-date-all-same-object) |
| `w4-exhaust-pin-planned-date-pin-rtl` | w4-exhaust | PARTIAL | 53 | 53 | 24 | 21 | watch, not scored: class-level card; its lane says to use the same-title cards (w4-exhaust-pin-planned-date-all-same-object) |
| `w4-exhaust-pin-planned-date-sector-it` | w4-exhaust | PARTIAL | 42 | 42 | 18 | 18 | watch, not scored: class-level card; its lane says to use the same-title cards (w4-exhaust-pin-planned-date-all-same-object) |
| `w4-exhaust-pin-planned-date-sector-transport` | w4-exhaust | PARTIAL | 40 | 40 | 18 | 17 | watch, not scored: class-level card; its lane says to use the same-title cards (w4-exhaust-pin-planned-date-all-same-object) |
| `w4-exhaust-pin-planned-date-sector-other` | w4-exhaust | PARTIAL | 38 | 38 | 16 | 15 | watch, not scored: class-level card; its lane says to use the same-title cards (w4-exhaust-pin-planned-date-all-same-object) |
| `w4-exhaust-pin-planned-date-pin-only` | w4-exhaust | PARTIAL | 34 | 34 | 12 | 12 | watch, not scored: class-level card; its lane says to use the same-title cards (w4-exhaust-pin-planned-date-all-same-object) |
| `wb-gpn-fresh-first-works` | w4-devfinance | PARTIAL | 32 | 29 | 5 | 5 | watch, not scored: 24.5% against 24.4% for a random day of an approved project with no works tender yet |
| `idb-design-consultant-first-works` | w4-devfinance | PARTIAL | 22 | 21 | 2 | 1 | number kept, multiplied by 0.75 (43 of 57 hits read by hand hold) |
| `w4-exhaust-pin-planned-date-sector-furniture` | w4-exhaust | PARTIAL | 11 | 11 | 4 | 3 | watch, not scored: class-level card; its lane says to use the same-title cards (w4-exhaust-pin-planned-date-all-same-object) |
| `w4pi-es-boe-rail-expropriation-placsp` | w4-permits-infra | PARTIAL | 11 | 11 | 1 | 1 | number kept: still above baseline, caveat gives no tighter count of hits |
| `wb-site-safeguard-doc-works` | w4-devfinance | DEAD | 10 | 0 | 3 | 0 | no likelihood (DEAD) |
| `idb-approval-health-science-first-medlab-goods` | w4-devfinance | PARTIAL | 9 | 9 | 1 | 1 | number kept, multiplied by 0.86 (18 of 21 hits read by hand hold) |
| `w4sa-fi-yle-move-to-temporary` | w4-shocks-audits | PARTIAL | 8 | 8 | 1 | 1 | number kept, multiplied by 0.88 (30 of 34 hits read by hand are the same purchase) |
| `w4df-ebrd-psd-fresh-works-goods` | w4-devfinance | PARTIAL | 7 | 7 | 1 | 1 | watch, not scored: the same projects on a random later day do at least as well (36% against 25.5%) |
| `w4sa-uk-srp-list-dfe-calloff` | w4-shocks-audits | PARTIAL | 7 | 7 | 1 | 1 | number kept, multiplied by 0.89 (65 of 73 hits stand once awards decided before the announcement are taken out) |
| `idb-gpn-no-prior-call-first-works-goods` | w4-devfinance | PARTIAL | 5 | 5 | 1 | 1 | number kept, multiplied by 0.95 (19 of 20 hits read by hand hold) |
| `w4dt-nordic-dk-udbud-start` | w4-decisions-text | PARTIAL | 4 | 4 | 1 | 1 | number kept, multiplied by 0.88 (36 of 41 hits read by hand are the same purchase) |

### UK planned-date rows (lead's note of 22:36 UTC)

Lane w4-plans-europe found that UK buyers edit the planned tender date after publishing and that the public files keep only the latest value; it withdrew its first planned-date card and rebuilt the signal file on the date first printed (final card `uk-pipeline-planned-date`: PROVEN, 17% of 921). This lane's event lists for the three cards of that file were re-run from the final file at the last build: they led 1679 scored rows (250 expected tenders) in the sealed copy of 21:56 UTC and lead 139 (14) now; the final file is a one-in-five sample, so fewer rows are open. The 50 W4FC bundles this lane had built in that card's evidence folder from the edited-date file were deleted, and bundles are rebuilt only for rows of the final file. Two cards of lane w4-exhaust anchor on the same edited date field (`w4-exhaust-mkt-uk2-planned-date`, `w4-exhaust-mkt-uk3-planned-date`): their 127 rows (33 expected) are now "watch, not scored" and this lane's 12 bundles for them were deleted. UK pipeline rows that count from the notice's publication date (`uk-pipeline-notices-all`) do not use the planned date and are unchanged.

## Depth: Finland, the United States, Italy, Spain, Czechia, Poland

### Finland

Finland is read from Hilma, the national portal, which also holds purchases below the EU threshold (tender list: 70,288 calls since 2021). Four Finnish signals carry a number: prior notices followed by the call for the same object (36% of 9,099, lift 12.8, median lead 80 days; the class-level card, 82% against 54% on random days, is no longer used because 12 of 20 of its hits read by hand were another purchase of the same buyer), stopped procedures (48% of 5,119 came back, lift 8.9, median lead 12 days), plan entries with the same object (18%, lift 5.8, lead 82 days) and buyers' own tender calendars with the same object (34%, lift 5.5, lead 94 days). A stopped procedure goes cold fast: 48% at the start, 18% after 30 silent days, 11% after 60, 6% after 90. 24 of 24 sampled pairs were confirmed on Hilma's own API.

Today: 8,423 rows, 1054 tenders expected (620 within 90 days, 988 within 365). On the 31 Dec 2025 cut we said 9.6% for 14,189 open signals of this country and 9.8% got their tender.

Signals behind most of these rows, this lane's and other lanes' (rows, expected tenders): `w4f-fi-hilma-prior-notices-same-object` (1,857, 310); `w4-funnel-consultation-linked-call` (296, 69); `market-consultation-notices` (162, 60); `w4-funnel-pin-linked-call` (339, 57); `w4f-fi-buyer-calendars-same-object` (624, 54); `w4f-fi-hilma-stopped` (352, 49); `w4f-fi-hilma-plan-entries` (134, 33).

| # | Buyer | What | Stated value | Likelihood | Most likely date | Signal |
|---|---|---|---|---|---|---|
| 1 | Ålands landskapsregering | Färjetrafik 2028-2042 | EUR 340.0 m | 46% | 2026-12-11 | [2026-11-24](https://www.hankintailmoitukset.fi/fi/public/procedure/33793/enotice/62804/) |
| 2 | Finnish Defence Forces Logistics Command | Request for Information / High-Explosive Fragmentation mines and High-Explosive Blas… | EUR 100.0 m | 43% | 2027-01-05 | [2026-09-29](https://ted.europa.eu/en/notice/-/detail/670193-2026) |
| 3 | Puolustusvoimien logistiikkalaitos | 5068/2025 - Tietokoneet 2023-2027 (DPS) (contract ends 2027-11-01) | EUR 800.0 m | 5% | 2027-08-30 | [2026-01-08](https://ted.europa.eu/en/notice/-/detail/8783-2026) |
| 4 | European Chemicals Agency | Framework Service Contract for the provision of software development services for EC… | EUR 160.0 m | 25% | 2027-03-01 | [2026-09-29](https://ted.europa.eu/en/notice/-/detail/670648-2026) |
| 5 | Puolustusvoimien logistiikkalaitos | Tietopyyntö; Sirpalevaikutteinen miina ja painevaikutteinen miina | EUR 100.0 m | 28% | 2026-12-13 | [2026-09-29](https://ted.europa.eu/en/notice/-/detail/668545-2026) |
| 6 | Puolustusvoimien logistiikkalaitos | Puolustusvoimien logistiikkalaitos - Terveydenhuollon tarvikkeet ja laitteet 2024-20… | EUR 100.0 m | 18% | 2026-12-24 | [2026-11-19](https://ted.europa.eu/en/notice/-/detail/805417-2026) |
| 7 | Tredu-Kiinteistöt Oy | Hankinnan keskeyttäminen: Tredu - kampuskehityshanke | EUR 75.0 m | 21% | 2027-01-01 | [2026-11-08](https://www.hankintailmoitukset.fi/fi/public/procedure/31389/enotice/61074/) |
| 8 | Päijät-Hämeen hyvinvointialue | Ikääntyneiden kotihoidon palvelut ostopalveluina | EUR 80.0 m | 20% | 2026-12-16 | [2026-11-19](https://www.hankintailmoitukset.fi/fi/public/plan/1416) |

### United States

The United States is read from SAM.gov (tender list: 98,928 solicitations, 1 Oct 2022 to 27 Nov 2026). Three signals carry a number: a presolicitation followed by a solicitation with the same number (42% of 28,829, median lead 19 days), a sources-sought notice followed by a solicitation with the same number (14% of 39,322, lead 40 days) and a sources-sought notice followed by a solicitation from the same office with the same title (29% of 39,242 against 4.1% by chance, lift 7.2, lead 48 days). After 90 silent days these fall to 6%, 3% and 10%. Live check on SAM.gov: 8 of 8 by number, 39 of 40 by office and title. Values are the lower end of the stated range, at a flat 0.92 euro per dollar.

Today: 26,716 rows, 1880 tenders expected (1126 within 90 days, 1837 within 365). On the 31 Dec 2025 cut we said 6.4% for 30,823 open signals of this country and 6.3% got their tender.

Signals behind most of these rows, this lane's and other lanes' (rows, expected tenders): `w4f-us-sam-sources-sought-office-title` (7,704, 554); `w4f-us-sam-sources-sought` (8,763, 221); `w4f-us-sam-presolicitation` (3,661, 196); `us-dhs-acquisition-forecast-title-words` (1,180, 189); `us-dhs-acquisition-forecast-title-words-coast-guard` (623, 150); `w3-us-pz-va-design-notice` (974, 115); `w4us-vdot-24m-adschedule` (88, 63).

| # | Buyer | What | Stated value | Likelihood | Most likely date | Signal |
|---|---|---|---|---|---|---|
| 1 | DEPARTMENT OF DEFENSE, DEPT OF THE ARMY, W2S… | MARKET INTELLIGENCE NOTICE / REQUEST FOR INFORMATION (RFI) / NAICS 236220 / PSC - /… | EUR 349.6 m | 35% | 2027-02-14 | [2026-11-23](https://sam.gov/opp/ba493d6aa0d14ac290c14031e8ddeff0/view) |
| 2 | DEPARTMENT OF DEFENSE, DEPT OF THE ARMY, W2S… | Market Intelligence for EIE483 and EIE484 / NAICS 236220 / PSC - / solicitation no.… | EUR 229.3 m | 27% | 2027-02-09 | [2026-10-15](https://sam.gov/opp/9229dbd820324f9397bc72c24b84dfd2/view) |
| 3 | DEPARTMENT OF DEFENSE, DEPT OF THE NAVY, NAV… | Design-Bid-Build (DBB) P-200, Aircraft Maintenance Hangar, Marine Corps Air Station… | EUR 92.0 m | 62% | 2027-02-07 | [2026-11-02](https://sam.gov/opp/d330c6b6f46d4834ae5f8c0224eb4e6e/view) |
| 4 | DEPARTMENT OF DEFENSE, DEPT OF THE NAVY, NAV… | AIRCRAFT PARKING APRON, RAAF TINDAL, AUSTRALIA / NAICS 237310 / PSC Y1BD / set-aside… | EUR 138.0 m | 25% | 2027-02-09 | [2026-10-02](https://sam.gov/opp/61bdcabd2db549f18289d1edacd0c9b4/view) |
| 5 | DEPARTMENT OF DEFENSE, DEPT OF THE ARMY, W07… | Port Everglades USCG Reconfiguration Project / NAICS 236220 / PSC Y1AZ / set-aside:… | EUR 92.0 m | 34% | 2027-02-09 | [2026-11-16](https://sam.gov/opp/51724fc8424c4e12b4860403f1363af0/view) |
| 6 | DEPARTMENT OF DEFENSE, DEPT OF THE ARMY, W2S… | Sources Sought: Liberty State Park Ecosystem Restoration Project, Jersey City, NJ /… | EUR 92.0 m | 27% | 2027-02-09 | [2026-10-15](https://sam.gov/opp/a9dae7fa60624775af71d5b5812dceee/view) |
| 7 | DEPARTMENT OF DEFENSE, DEPT OF THE NAVY, NAV… | P801 A School Dormitory at NAS Pensacola, FL / NAICS 236220 / PSC - / solicitation n… | EUR 92.0 m | 26% | 2027-02-07 | [2026-10-09](https://sam.gov/opp/24176c244dce40f3a2f4ba47a345a00d/view) |
| 8 | DEPARTMENT OF DEFENSE, DEPT OF THE ARMY, W07… | Progressive Design-Build (PDB) - RENOVATE HQ AFMC B/10262 PH 2 at WPAFB / NAICS 2362… | EUR 128.8 m | 18% | 2027-02-08 | [2026-08-17](https://sam.gov/opp/784eda874abc4f28aec90b4c7b12f1d6/view) |

### Italy

Italy is read from the project-code register (CUP) against ANAC's tender data, joined on the code itself. Share of codes later quoted in a call: works of EUR 5.4 m or more 20% of 3,019 (median lead 192 days), works of EUR 2.16 to 5.4 m 15% of 5,968 (230 days), supplies 23% of 4,225 (66 days), services 9% of 22,208 (113 days). All four cards are PARTIAL: in 10 to 26% of hits the call is out within days of the code, so the bench's test that the signal is really ahead fails; the rates themselves match the earlier cards. ANAC's file for November is not out yet, so after 30 Oct 2026 the tender list is a floor and some Italian rows may already be tendered.

Today: 89,942 rows, 8959 tenders expected (4456 within 90 days, 8138 within 365). On the 31 Dec 2025 cut we said 7.0% for 196,902 open signals of this country and 6.1% got their tender.

Signals behind most of these rows, this lane's and other lanes' (rows, expected tenders): `w4-precursors-it-design-works-invited` (20,887, 3,239); `w4bs-it-design-lot-works-infrastructure` (9,784, 1,465); `w4bs-it-design-lot-works-buildings-anylot` (4,561, 1,423); `w4f-it-cup-services` (22,768, 679); `w4f-it-cup-works-design` (5,073, 354); `w4f-it-cup-supplies` (3,977, 297); `w4bs-it-design-lot-works-buildings` (2,121, 296).

| # | Buyer | What | Stated value | Likelihood | Most likely date | Signal |
|---|---|---|---|---|---|---|
| 1 | CONSORZIO ENERGIA VENETO IN SIGLA CEV | [school] design lot CIG BD159A94D7 (procedura aperta): ACCORDO QUADRO CON UN UNICO O… | EUR 230.0 m | 60% | 2027-01-27 | [2026-09-24](https://dettaglio-cig.anticorruzione.it/cig/BD159A94D7) |
| 2 | ACEA ATO 2 S.P.A. | MESSA IN SICUREZZA E AMMODERNAMENTO DEL SISTEMA IDRICO DEL PESCHIERA L. N. 108/2021,… | EUR 853.1 m | 15% | 2027-05-12 | [2026-07-04](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/G32E21002950005) |
| 3 | E-DISTRIBUZIONE S.P.A. | INTERVENTI DI RESILIENZA SULLA RETE ELETTRICA*TERRITORIO NAZIONALE*IL PROGETTO PREVE… | EUR 500.0 m | 22% | 2027-02-24 | [2026-10-01](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/F52E26000100006) |
| 4 | PROVINCIA AUTONOMA DI TRENTO | Servizi di trasporto speciale a favore degli alunni e utenti con disabilità della pr… | EUR 190.0 m | 53% | 2027-01-25 | [2026-11-24](https://ted.europa.eu/en/notice/-/detail/816577-2026) |
| 5 | PROVINCIA AUTONOMA DI BOLZANO | SERVIZIO DI TRASPORTO PUBBLICO FERROVIARIO DI PERSONE IN ALTO ADIGE PER GLI ANNI 202… | EUR 1.7 bn | 5% | 2027-04-14 | [2026-09-10](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/B39I23004740003) |
| 6 | CONSIP SPA | Gara a procedura aperta ai sensi del D.Lgs. 36/2023 e s.m.i., suddivisa in 7 Lotti,… | EUR 3.2 bn | 3% | 2026-12-31 | [2026-07-27](https://ted.europa.eu/en/notice/-/detail/517136-2026) |
| 7 | RETE FERROVIARIA ITALIANA S.P.A. | IMPIANTO ACC STAZIONE TERMINI*TERRITORIO COMUNALE*RINNOVO TECNOLOGICO IMPIANTO ACC D… | EUR 384.0 m | 22% | 2027-06-03 | [2026-10-23](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/J84J26000850001) |
| 8 | ANAS S.P.A. | NUOVO COLLEGAMENTO RAVENNA - MESTRE. TRATTO VENETO*VIA NUOVO COLLEGAMENTO RAVENNA -… | EUR 553.6 m | 14% | 2027-04-24 | [2026-06-05](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/F11B26000130001) |

### Spain

Spain: equipment grants of the state research agency (EQC codes) against the national platform PLACSP and TED, joined on the grant code. 52% of 532 granted codes were later quoted in a call (PROVEN, median lead 310 days); TED alone had shown 29%, so the national platform nearly doubles the measured rate. The remaining Spanish rows come from the TED-wide rules (contract ends, prior notices, cancelled tenders) and the PLACSP market consultations.

Today: 21,187 rows, 1864 tenders expected (957 within 90 days, 1704 within 365). On the 31 Dec 2025 cut we said 6.9% for 50,031 open signals of this country and 6.4% got their tender.

Signals behind most of these rows, this lane's and other lanes' (rows, expected tenders): `w4-precursors-ptes-es-design` (7,203, 510); `w4-funnel-pin-linked-call` (2,163, 290); `w4f-ted-prior-notices-same-object` (1,914, 260); `w4f-contract-end-same-object-timing-all` (2,197, 113); `w4f-es-eqc-grants-all` (247, 111); `w4f-cancelled-same-object-all` (575, 63); `w4-precursors-ted-design-works-allnames` (661, 39).

| # | Buyer | What | Stated value | Likelihood | Most likely date | Signal |
|---|---|---|---|---|---|---|
| 1 | Generalitat Valenciana | Corrección de errores de la Resolución de 15 de junio de 2026, por la que se resuelv… | EUR 742.5 m | 38% | 2027-01-09 | [2026-09-29](https://ted.europa.eu/en/notice/-/detail/667713-2026) |
| 2 | Gobierno Vasco - Salud | Servicios de transporte sanitario derivado de urgencias y emergencias no previsibles… | EUR 781.5 m | 19% | 2027-01-12 | [2026-11-24](https://ted.europa.eu/en/notice/-/detail/816767-2026) |
| 3 | Ayuntamiento de Reus | Servicio residencial de estancia limitada del Centro Social El Roser | EUR 1.5 bn | 7% | 2027-01-23 | [2026-04-10](https://ted.europa.eu/en/notice/-/detail/246344-2026) |
| 4 | Generalitat Valenciana | Anuncio sobre la resolución de prórroga de los acuerdos de acción concertada en mate… | EUR 742.7 m | 13% | 2027-01-31 | [2026-07-01](https://ted.europa.eu/en/notice/-/detail/450814-2026) |
| 5 | SERVEI CATALÀ DE LA SALUT | SCS-2027-22: Contratación coordinada, por parte del CatSalut y del CC de Médicos de… | EUR 280.3 m | 21% | 2027-01-17 | [2026-08-03](https://ted.europa.eu/en/notice/-/detail/534706-2026) |
| 6 | Consejería de Familia, Juventud y Asuntos So… | Servicio de ayuda a domicilio dirigido a las personas en situación de dependencia en… | EUR 848.6 m | 6% | 2027-06-17 | [2025-09-03](https://ted.europa.eu/en/notice/-/detail/575316-2025) |
| 7 | Junta de Contratación del Ministerio de Defe… | Acuerdo Marco de servicios de auxiliares de servicio y control (ASC) para el Ministe… | EUR 85.1 m | 54% | 2027-01-28 | [2026-11-20](https://ted.europa.eu/en/notice/-/detail/809851-2026) |
| 8 | Administración de Infraestructuras Ferroviar… | Mantenimiento de infraestructura y vía para líneas convencionales y de ancho métrico… | EUR 659.6 m | 6% | 2027-05-15 | [2025-10-20](https://ted.europa.eu/en/notice/-/detail/686734-2025) |

### Czechia

Czechia: the EU-fund list of operations is joined on the project code against TED only (2.0% of 24,133), so that rate is a floor; the device commission's opinions (46% of 872, lift 1.22) and the relaunch of cancelled Czech tenders (53% of 8,500, lift 2.93) carry most of the likelihood. The rest are the TED-wide rules.

Today: 34,786 rows, 1477 tenders expected (804 within 90 days, 1328 within 365). On the 31 Dec 2025 cut we said 3.5% for 52,216 open signals of this country and 3.7% got their tender.

Signals behind most of these rows, this lane's and other lanes' (rows, expected tenders): `w4-precursors-czsk-design` (9,772, 472); `w4cd-czsk-cz-cancel-relaunch` (1,503, 245); `w4f-contract-end-same-object-timing-all` (2,784, 228); `cz-eu-fund-operations-all` (14,474, 113); `w4f-cancelled-same-object-all` (605, 75); `w4-precursors-ted-design-works-allnames` (861, 51); `w4f-ted-prior-notices-same-object` (116, 41).

| # | Buyer | What | Stated value | Likelihood | Most likely date | Signal |
|---|---|---|---|---|---|---|
| 1 | Fakultní nemocnice Motol a Homolka | Výzva č. 293 - Filgrastim – Dynamický nákupní systém na dodávky léčivých přípravků | EUR 2.0 bn | 8% | 2027-01-13 | [2026-09-02](https://ted.europa.eu/en/notice/-/detail/603888-2026) |
| 2 | Krajská zdravotní, a.s. | Dynamický nákupní systém na dodávky léčivých přípravků - 5209 | EUR 640.0 m | 11% | 2027-01-17 | [2026-10-05](https://ted.europa.eu/en/notice/-/detail/682393-2026) |
| 3 | European Union Agency for the Space Programme | EUSPA/RP/21/26 - External Engineering Service Support | EUR 130.0 m | 51% | 2027-01-20 | [2026-10-23](https://ted.europa.eu/en/notice/-/detail/734828-2026) |
| 4 | European Union Agency for the Space Programme | Market and economic research; polling and statistics EUSPA/OP/06/26 Provision of tec… | EUR 93.3 m | 69% | 2027-01-23 | [2026-11-18](https://ted.europa.eu/en/notice/-/detail/802417-2026) |
| 5 | Ředitelství silnic a dálnic s. p. | Záchranný archeologický výzkum většího rozsahu (contract ends 2027-10-28) | EUR 160.0 m | 36% | 2027-07-26 | [2025-12-01](https://ted.europa.eu/en/notice/-/detail/796099-2025) |
| 6 | ČEPRO, a.s. | Rámcová dohoda na poskytování dodávek určených druhů minerálních olejů na paritě ITT… | EUR 800.0 m | 5% | 2027-10-28 | [2026-09-22](https://ted.europa.eu/en/notice/-/detail/651104-2026) |
| 7 | Lesy České republiky, s.p. | Provádění pěstebních činností 2021+ (DNS) (contract ends 2027-12-31) | EUR 320.0 m | 12% | 2027-10-14 | [2025-10-28](https://ted.europa.eu/en/notice/-/detail/712903-2025) |
| 8 | Fakultní nemocnice Motol a Homolka | Výzva č. 276 – Nivolumab – Dynamický nákupní systém na dodávky léčivých přípravků | EUR 2.0 bn | 2% | 2026-12-02 | [2026-06-18](https://ted.europa.eu/en/notice/-/detail/418106-2026) |

### Poland

Poland: the EU-fund selection lists are joined on the project number against TED only (5.2%), a floor: the national bulletin BZP prints project numbers too (27 of 644 contract notices of 27 Nov 2026 quote one) but is not in the tender list. Most Polish rows come from the TED-wide rules, where Poland has the highest rates (cancelled tenders come back in 42% of cases).

Today: 31,379 rows, 4143 tenders expected (1539 within 90 days, 3646 within 365). On the 31 Dec 2025 cut we said 15.5% for 143,645 open signals of this country and 11.2% got their tender.

Signals behind most of these rows, this lane's and other lanes' (rows, expected tenders): `w4f-contract-end-same-object-timing-all` (8,869, 2,159); `contract-end-same-object-timing-whole-title` (4,668, 909); `w4f-cancelled-same-object-all` (1,537, 230); `w4-funnel-pin-linked-call` (1,161, 126); `w4f-ted-prior-notices-same-object` (937, 86); `pl-plan-early-lines` (318, 84); `w4-exhaust-bt95-stated-month-or-quarter` (103, 72).

| # | Buyer | What | Stated value | Likelihood | Most likely date | Signal |
|---|---|---|---|---|---|---|
| 1 | Wojewódzki Szpital Zespolony im. L. Rydygier… | Dostawa produktów leczniczych i wyrobów medycznych do Aptek Szpitalnych (contract en… | EUR 3.3 bn | 60% | 2027-01-26 | [2025-06-11](https://ted.europa.eu/en/notice/-/detail/375999-2025) |
| 2 | 16 WOJSKOWY ODDZIAŁ GOSPODARCZY | Usługa w zakresie doraźnego wynajmu dźwigu wraz z obsługą i operatorem(EDCA) (contra… | EUR 760.3 m | 33% | 2027-10-22 | [2026-06-11](https://ted.europa.eu/en/notice/-/detail/400181-2026) |
| 3 | Centrum Zakupów dla Sądownictwa Instytucja G… | Świadczenie usług pocztowych w obrocie krajowym i zagranicznym w zakresie przyjmowan… | EUR 494.9 m | 33% | 2027-09-26 | [2026-01-29](https://ted.europa.eu/en/notice/-/detail/66208-2026) |
| 4 | Komenda Wojewódzka Państwowej Straży Pożarne… | Ciężki samochód ratownictwa chemicznego - 8 sztuk (contract ends 2027-05-22) | EUR 606.2 m | 20% | 2027-03-26 | [2026-09-15](https://ted.europa.eu/en/notice/-/detail/635310-2026) |
| 5 | Gmina Poczesna | „Świadczenie usługi odbierania odpadów komunalnych i zagospodarowania tych odpadów o… | EUR 172.6 m | 33% | 2026-12-27 | [2026-03-30](https://ted.europa.eu/en/notice/-/detail/217161-2026) |
| 6 | Naukowa i Akademicka Sieć Komputerowa - Pańs… | Dostawa Zestawów Laboratoriów Sztucznej Inteligencji (Laboratoria AI) (contract ends… | EUR 383.8 m | 13% | 2027-03-11 | [2026-05-28](https://ted.europa.eu/en/notice/-/detail/364311-2026) |
| 7 | Zarząd Dróg Wojewódzkich w Krakowie | Letnie i zimowe utrzymanie dróg wojewódzkich na terenie województwa małopolskiego w… | EUR 146.7 m | 33% | 2028-02-20 | [2026-10-13](https://ted.europa.eu/en/notice/-/detail/707048-2026) |
| 8 | Zespół Obsługi Placówek Oświatowych | Zakup energii elektrycznej przez uczestników Grupy Zakupowej Górnośląsko-Zagłębiowsk… | EUR 120.5 m | 38% | 2027-10-14 | [2026-02-27](https://ted.europa.eu/en/notice/-/detail/138737-2026) |

## Totals

**By sector** (expected = sum of likelihoods; the columns 30, 90, 180, 365 are the tenders expected within that many days from 28 Nov 2026; value only where the signal states one):

| Sector | Rows | Expected tenders | in 30 d | in 90 d | in 180 d | in 365 d | Rows with a value | Expected value |
|---|---|---|---|---|---|---|---|---|
| other | 203,730 | 22036 | 7461 | 12264 | 15773 | 20054 | 73,912 | EUR 47.8 bn |
| construction | 163,233 | 15089 | 4353 | 7243 | 10104 | 13368 | 85,674 | EUR 25.2 bn |
| medical | 44,552 | 4809 | 1642 | 2602 | 3412 | 4371 | 11,494 | EUR 12.0 bn |
| it | 31,272 | 3051 | 1115 | 2030 | 2492 | 2880 | 9,095 | EUR 8.1 bn |
| transport | 21,186 | 2223 | 570 | 1064 | 1487 | 1966 | 4,973 | EUR 6.3 bn |
| energy | 11,533 | 1544 | 561 | 833 | 1020 | 1406 | 3,389 | EUR 6.5 bn |
| lab | 10,292 | 795 | 247 | 450 | 596 | 731 | 2,631 | EUR 339.7 m |

**By country** (depth countries first, then the 14 largest):

| Country | Rows | Expected tenders | in 30 d | in 90 d | in 180 d | in 365 d | Rows with a value | Expected value |
|---|---|---|---|---|---|---|---|---|
| FIN | 8,423 | 1054 | 298 | 620 | 842 | 988 | 1,273 | EUR 839.5 m |
| USA | 26,716 | 1880 | 605 | 1126 | 1546 | 1837 | 1,204 | EUR 1.4 bn |
| ITA | 89,942 | 8959 | 2947 | 4456 | 6138 | 8138 | 86,988 | EUR 11.1 bn |
| ESP | 21,187 | 1864 | 455 | 957 | 1353 | 1704 | 12,249 | EUR 2.3 bn |
| CZE | 34,786 | 1477 | 511 | 804 | 1036 | 1328 | 19,037 | EUR 1.3 bn |
| POL | 31,379 | 4143 | 717 | 1539 | 2334 | 3646 | 6,101 | EUR 4.3 bn |
| PER | 34,934 | 5627 | 1638 | 2425 | 3334 | 4907 | 30 | EUR 318.2 m |
| FRA | 45,255 | 4103 | 462 | 1081 | 1843 | 2996 | 13,899 | EUR 626.8 m |
| KOR | 21,884 | 3560 | 3117 | 3476 | 3545 | 3556 | 0 |  |
| JPN | 5,409 | 2272 | 1134 | 2203 | 2272 | 2272 | 0 |  |
| DEU | 35,708 | 2057 | 405 | 820 | 1214 | 1748 | 3,242 | EUR 867.7 m |
| GBR | 9,873 | 1685 | 438 | 997 | 1449 | 1673 | 5,671 | EUR 66.3 bn |
| TWN | 7,276 | 1115 | 807 | 1115 | 1115 | 1115 | 200 | EUR 447.8 m |
| BGR | 9,637 | 1030 | 146 | 342 | 551 | 870 | 4,616 | EUR 1.5 bn |
| GRC | 7,294 | 1030 | 204 | 464 | 729 | 986 | 1,267 | EUR 272.6 m |
| ROU | 7,677 | 998 | 164 | 357 | 561 | 852 | 3,066 | EUR 1.8 bn |
| NOR | 6,261 | 766 | 220 | 478 | 661 | 750 | 1,018 | EUR 2.6 bn |
| NLD | 5,896 | 718 | 178 | 396 | 564 | 672 | 692 | EUR 841.5 m |
| LVA | 12,270 | 715 | 375 | 594 | 676 | 710 | 305 | EUR 4.2 m |
| SWE | 5,837 | 459 | 115 | 231 | 324 | 425 | 3,401 | EUR 750.4 m |

Expected value is likelihood times the stated value, summed. Many stated values are ceilings of frameworks or dynamic purchasing systems, so read it as an upper figure. 220 countries in all; the full table is in `hackathon/explorer/data/forecast.json` under `totals`.

## The three views

Each view is the top 100 rows by likelihood times stated value (rows without a value fill up by likelihood). "Next" marks the horizon in which the most likely date falls. The first 12 of each are shown; all 100 are in `forecast.json` under `views`.

### Medical and lab

Of the 100 rows, most likely date within 30 days: 4; within 90: 49; within 180: 73; within 365: 95.

| # | Buyer | What | Stated value | Likelihood | Next | Chance within 30 / 90 / 180 / 365 d |
|---|---|---|---|---|---|---|
| 1 | Wojewódzki Szpital Zespolony im. L. Rydygiera w T… (POL) | Dostawa produktów leczniczych i wyrobów medycznych do Aptek Szpitalnych (contract ends 2027-05… | EUR 3.3 bn | 60% | 90 d | 20% / 40% / 58% / 60% |
| 2 | Leeds Teaching Hospitals NHS Trust (GBR) | NEYPPC Pharmacy - ULM Aseptic Compounded Specials / CPV 33600000 | EUR 2.0 bn | 37% | 180 d | 6% / 14% / 31% / 37% |
| 3 | SUPPLY CHAIN COORDINATION LIMITED (GBR) | Managed Equipment & Clinical Service Solutions / CPV 85110000 33100000 45200000 48000000 48180… | EUR 2.5 bn | 26% | 90 d | 9% / 19% / 24% / 26% |
| 4 | SUPPLY CHAIN COORDINATION LIMITED (GBR) | Non-Invasive Ventilation Sleep Therapy CPAP and Sleep Monitoring Diagnostics / CPV 33140000 33… | EUR 1.0 bn | 40% | 180 d | 7% / 14% / 32% / 40% |
| 5 | Imperial College Healthcare NHS Trust (GBR) | Managed Equipment Services / CPV 33140000 33100000 33111710 33195000 33110000 79991000 | EUR 1.2 bn | 31% | 90 d | 8% / 21% / 27% / 31% |
| 6 | МИНИСТЕРСТВО НА ЗДРАВЕОПАЗВАНЕТО - ЦЕНТРАЛЕН ОРГА… (BGR) | “Сключване на рамково споразумение за доставка на лекарствени продукти за нуждите на лечебните… | EUR 1.3 bn | 27% | 365 d | 0% / 0% / 7% / 27% |
| 7 | Leeds Teaching Hospitals NHS Trust (GBR) | NEYPPC Pharmacy - Unlicensed Manufactured Parenteral Specials / CPV 33600000 | EUR 1.5 bn | 22% | 90 d | 9% / 16% / 22% / 22% |
| 8 | SUPPLY CHAIN COORDINATION LIMITED (GBR) | Minimally Invasive Surgery / CPV 33140000 33141120 33141126 33169000 33161000 33112200 | EUR 819.0 m | 35% | 180 d | 5% / 16% / 30% / 35% |
| 9 | NHS Shared Business Services Limited (GBR) | Clinical Managed Services and Managed Maintenance Services / CPV 33100000 85110000 85150000 | EUR 848.2 m | 30% | 90 d | 8% / 20% / 27% / 30% |
| 10 | Guy's and St Thomas' NHS Foundation Trust (GBR) | Clinical Digital Health Solutions 2.0 Framework Agreement / CPV 72260000 | EUR 2.3 bn | 8% | 90 d | 1% / 5% / 8% / 8% |
| 11 | SUPPLY CHAIN COORDINATION LIMITED (GBR) | Insulin pumps, continuous glucose monitoring products contributing to the delivery of hybrid c… | EUR 3.5 bn | 5% | 90 d | 3% / 5% / 5% / 5% |
| 12 | SUPPLY CHAIN COORDINATION LIMITED (GBR) | Renal Replacement Therapies Services Technologies and Consumables / CPV 33181000 33141324 3314… | EUR 702.0 m | 23% | 90 d | 9% / 16% / 22% / 23% |

### Construction and fit-out

Of the 100 rows, most likely date within 30 days: 4; within 90: 58; within 180: 82; within 365: 98.

| # | Buyer | What | Stated value | Likelihood | Next | Chance within 30 / 90 / 180 / 365 d |
|---|---|---|---|---|---|---|
| 1 | YORKSHIRE WATER SERVICES LIMITED (GBR) | CM 3548 Infrastructure​ / CPV 38421100 39350000 45221230 45221250 45231110 45231300 | EUR 3.5 bn | 35% | 90 d | 9% / 21% / 31% / 35% |
| 2 | High Speed Two (HS2) Limited (GBR) | HS2 Residual Works Framework / CPV 45000000 71320000 | EUR 2.6 bn | 44% | 90 d | 9% / 24% / 35% / 44% |
| 3 | Birmingham City Council (GBR) | Works Framework / CPV 45000000 | EUR 3.8 bn | 20% | 90 d | 5% / 13% / 20% / 20% |
| 4 | Great Places Housing Group Limited (GBR) | Innovation Chain North Framework ("ICN") for construction and associated professional services… | EUR 1.5 bn | 47% | 90 d | 9% / 24% / 37% / 47% |
| 5 | NHMF (NPC) LIMITED (GBR) | Planned Maintenance Framework - NI / CPV 45400000 50000000 | EUR 1.8 bn | 37% | 90 d | 9% / 22% / 33% / 37% |
| 6 | SOUTH EAST WATER LIMITED (GBR) | Network Maintenance Services and Network Capital Works / CPV 44161200 45231110 45231300 452321… | EUR 1.6 bn | 41% | 90 d | 8% / 23% / 35% / 41% |
| 7 | National Highways Limited (GBR) | A46 Newark Bypass / CPV 45000000 45233130 71320000 71356300 | EUR 819.0 m | 42% | 90 d | 9% / 24% / 35% / 42% |
| 8 | Secretary of State for Health and Social Care act… (GBR) | UK Health Security Campus, Harlow – Major science, headquarters and campus infrastructure work… | EUR 1.2 bn | 29% | 90 d | 7% / 17% / 27% / 29% |
| 9 | Dwr Cymru Cyfyngedig (GBR) | Cynllun Caffael Strategaeth Cyflenwi Dŵr Cwm Taf - Caffael Uniongyrchol i Gwsmeriaid (DPC) / C… | EUR 650.5 m | 50% | 90 d | 10% / 25% / 38% / 50% |
| 10 | Dwr Cymru Cyfyngedig (GBR) | Cwm Taf Water Supply Strategy Procurement Scheme - Direct Procurement for Customers (DPC) / CP… | EUR 650.5 m | 50% | 90 d | 10% / 25% / 38% / 50% |
| 11 | Deutsche Bahn AG Konzernleitung (Bukr 10) (DEU) | Regelmäßige nichtverbindliche Bekanntmachung zur Fristverkürzung A&I | EUR 3.7 bn | 9% | 90 d | 3% / 6% / 8% / 9% |
| 12 | Defence Infrastructure Organisation (GBR) | Fountain Lake Jetty - Main Works Contract / CPV 45244000 | EUR 585.0 m | 54% | 180 d | 11% / 26% / 39% / 54% |

### IT

Of the 100 rows, most likely date within 30 days: 5; within 90: 63; within 180: 91; within 365: 98.

| # | Buyer | What | Stated value | Likelihood | Next | Chance within 30 / 90 / 180 / 365 d |
|---|---|---|---|---|---|---|
| 1 | Government Commercial Agency (GBR) | Cyber Security 4 / CPV 72000000 | EUR 3.5 bn | 21% | 90 d | 4% / 9% / 17% / 21% |
| 2 | FORSVARSMATERIELL (NOR) | Leverandørkonferanse om Forsvarets digitale transformasjon 5 oktober 2026 | EUR 2.6 bn | 25% | 90 d | 6% / 13% / 21% / 25% |
| 3 | Leeds and York Partnership NHS Foundation Trust,… (GBR) | NOE CPC Total Technology Solutions II / CPV 32400000 72000000 30200000 30210000 48000000 72222… | EUR 2.6 bn | 21% | 180 d | 4% / 9% / 18% / 21% |
| 4 | Government Commercial Agency (GBR) | Digital and IT Professional Services 2 / CPV 72000000 | EUR 2.8 bn | 15% | 180 d | 0% / 8% / 13% / 15% |
| 5 | NHS England (GBR) | Digital Primary Care Open Framework / CPV 48180000 48311000 72300000 72263000 73100000 | EUR 981.3 m | 39% | 90 d | 12% / 31% / 37% / 39% |
| 6 | Home Office (GBR) | Public cloud hosting / CPV 72000000 | EUR 1.0 bn | 36% | 90 d | 8% / 19% / 26% / 36% |
| 7 | Southern Universities Management Services (SUMS) (GBR) | Framework Agreement for Servers, Storage, High Performance Computing & Managed Infrastructure… | EUR 3.5 bn | 9% | 90 d | 5% / 9% / 9% / 9% |
| 8 | NDMA (NOR) | Supplier conference on the Norwegian Defence ́s digital transformation 5 October 2026. | EUR 2.6 bn | 7% | 90 d | 2% / 4% / 6% / 7% |
| 9 | Government Commercial Agency (GBR) | Print Management, Digital Communications and Print Marketplace / CPV 22000000 | EUR 2.0 bn | 8% | 180 d | 2% / 3% / 6% / 8% |
| 10 | Kent County Council trading as Procurement Servic… (GBR) | ICT Managed & Professional Services / CPV 72100000 72110000 72120000 72140000 72200000 72210000 | EUR 585.0 m | 27% | 180 d | 8% / 13% / 22% / 27% |
| 11 | HM Revenue & Customs (GBR) | Architecture, Design and Product Services / CPV 72000000 | EUR 351.0 m | 35% | 90 d | 8% / 19% / 26% / 35% |
| 12 | Defence Equipment and Support (GBR) | 715855513 - UK2 - Preliminary Market Engagement / CPV 30200000 31000000 32000000 35000000 3800… | EUR 936.0 m | 13% | 90 d | 4% / 10% / 13% / 13% |

## Building rows from two final wave-3 files (lead's note of 20:58 UTC)

**Finland, traces stacked per building (lane w3-construction-ground).** That lane's table has one row per Finnish public building with the first date of every public trace (energy certificate, permit decision, recorded start, bare ground seen from orbit, map edit, earlier calls naming the building) and the first fit-out call that names it: 1,507 buildings, 819 public with a searchable name. Its open list of 28 Nov 2026 (231 buildings with two or more traces and no fit-out call yet) is in the forecast as 229 rows, 12 of them hospitals, health centres or laboratories. These rows fit the method (a complete table, an outcome, a mirrored before-count as baseline) but are **not Signal Lab cards and not part of the two calibration cuts**; each row says so.

The likelihood of a row is the share of buildings with the same number of traces that were still without a call as long as this one and then got one before 3 years from that trace, counted here on that table; it is never above the lane's own dial rate for the slice. A building whose trace is old has used up part of its window, so most rows sit below the dial rate.

| Traces | Lane's dial: fit-out call within 3 years | Same search, 3 years before | Counted here: no call yet at the trace, first call within 3 years | Rows today |
|---|---|---|---|---|
| 2 or more | 74 of 463 (16%) | 12 of 463 | 72 of 452 (16%) | 70 |
| 3 or more | 61 of 363 (17%) | 10 of 363 | 60 of 351 (17%) | 74 |
| 4 or more | 47 of 229 (21%) | 11 of 229 | 43 of 217 (20%) | 42 |
| 5 or more | 33 of 111 (30%) | 7 of 111 | 30 of 104 (29%) | 24 |
| 6 or more | 13 of 47 (28%) | 4 of 47 | 10 of 42 (24%) | 19 |

Own check, because these rows are outside the main calibration: the same forecast made as of 28 Nov 2023 with only what was dated up to then said 10.5% on average for 216 open buildings; 20 (9.3%) got their call inside the window. By band: 0-10%: said 4%, 2 of 82 came; 10-20%: said 14%, 15 of 125 came; 20-40%: said 21%, 3 of 9 came. Together the 229 rows expect 30.4 calls. The lane's two-key rules (40 to 45%) rest on 20 to 22 buildings each, under 30, and carry no number here.

What a row promises is narrow: a call that **names the building** (furniture, kitchen, AV, equipment). Purchases inside framework agreements never name it, so the true chance of a purchase is higher. Building rows state no value, so they would never enter a view ranked by likelihood x value: the construction view gives its last 15 places and the medical and lab view its last 10 to the most likely building rows.

| Building | Owner | View | Traces | Rule fired | Likelihood | Slice (lane's count) | Most likely | Signal |
|---|---|---|---|---|---|---|---|---|
| Tampereen ammattikorkeakoulu | Tampereen ammattikorkeakoulu Oy | medical and lab | 7 | 2026-08-04 | 19% | 28% of 47 | 2027-07-02 | [link](https://www.openstreetmap.org/way/1547154843/history) |
| Peijaksen sairaala | HUS Kiinteistöt Oy | medical and lab | 6 | 2026-07-19 | 19% | 28% of 47 | 2027-06-16 | [link](https://www.openstreetmap.org/way/1540736992/history) |
| Kuumasairaala | Pori (municipality of the site; owner not confirmed) | medical and lab | 3 | 2026-11-26 | 16% | 17% of 363 | 2027-10-24 | [link](https://paikkatiedot.ymparisto.fi/geoserver/ryhti_building/ogc/features/v1/collections/avoimet_lupa_rakennukset/items?f=application/geo%2Bjson&filter-lang=cql-text&filter=pysyva_lupatunnus=%27302404639B%27) |
| EKHVA Uusi sotekeskus, M-Rakennus | Lappeenranta (municipality of the site; owner not confirmed) | medical and lab | 3 | 2026-10-06 | 16% | 17% of 363 | 2027-09-03 | [link](https://paikkatiedot.ymparisto.fi/geoserver/ryhti_building/ogc/features/v1/collections/avoimet_lupa_rakennukset/items?f=application/geo%2Bjson&filter-lang=cql-text&filter=pysyva_lupatunnus=%273024085971%27) |
| TAYS C-rakennus, Kaupn Sote-asema | Tampere (municipality of the site; owner not confirmed) | medical and lab | 2 | 2026-10-27 | 16% | 16% of 463 | 2027-09-24 | [link](https://paikkatiedot.ymparisto.fi/geoserver/ryhti_building/ogc/features/v1/collections/avoimet_lupa_rakennukset/items?f=application/geo%2Bjson&filter-lang=cql-text&filter=pysyva_lupatunnus=%273024140520%27) |
| Sotekeskus Rauma, D-rakennus | Satakunnan hyvinvointialue | medical and lab | 2 | 2026-10-22 | 15% | 16% of 463 | 2027-09-19 | [link](https://www.energiatodistusrekisteri.fi/api/public/energiatodistukset?where=[[["=","energiatodistus.id",1160849]]]) |
| Kantvikin koulu Uusi | Kirkkonummen kunta | construction | 5 | 2026-11-20 | 25% | 30% of 111 | 2027-04-04 | [link](https://www.hankintailmoitukset.fi/fi/public/procedure/40565/enotice/62716/) |
| Sastamalan uimahalli ja Sylvään liikuntahalli | Sastamala (municipality of the site; owner not confirmed) | construction | 5 | 2026-10-22 | 24% | 30% of 111 | 2027-09-19 | [link](https://www.openstreetmap.org/way/1570604983/history) |
| Pattasten koulun kotitalousluokat | Raahen kaupunki | construction | 5 | 2026-11-18 | 24% | 30% of 111 | 2027-10-16 | [link](https://paikkatiedot.ymparisto.fi/geoserver/ryhti_building/ogc/features/v1/collections/avoimet_lupa_rakennukset/items?f=application/geo%2Bjson&filter-lang=cql-text&filter=pysyva_lupatunnus=%27302415336D%27) |
| Turun musiikkitalo Fuuga | Turku (municipality of the site; owner not confirmed) | construction | 5 | 2026-10-08 | 24% | 30% of 111 | 2026-11-29 | [link](https://www.openstreetmap.org/way/4693969/history) |
| Takahuhdin koulu - B-talo | Tampere (municipality of the site; owner not confirmed) | construction | 5 | 2026-09-06 | 24% | 30% of 111 | 2027-08-04 | [link](https://www.openstreetmap.org/way/1556472659/history) |
| Turku Lyseon koulu | Turun kaupunki | construction | 5 | 2026-08-11 | 23% | 30% of 111 | 2027-07-09 | [link](https://paikkatiedot.ymparisto.fi/geoserver/ryhti_building/ogc/features/v1/collections/avoimet_lupa_rakennukset/items?f=application/geo%2Bjson&filter-lang=cql-text&filter=pysyva_lupatunnus=%27302409432Y%27) |

**Works seen from orbit (lane w3-orbit-sota): 41 live leads, watch, not scored.** 5 are hospitals or health centres, 36 other public buildings (30 of the 41 are schools or day cares, which that lane found are mostly furnished without a call naming them). The lane's counts are too small for a likelihood under this lane's rule of 30: its forward check is 22 hand-checked public buildings (4 got a named fit-out notice after the signal, 7 opened with none, 1 had tendered before, 10 are still live), and its imaging result is an order, not a chance: at 10 of 11 hospital buildings the first imaging tender came after the orbit start, a median 12 months later (n=11, small). The leads are listed with the views (`views_watch` in the forecast file) with that lane's expected window, and carry no number.

| Building (orbit lead) | Owner | Works seen | Lane's window ends |
|---|---|---|---|
| Etelä-Karjalan hyvinvointialueen uusi sote-keskus | Etelä-Karjalan hyvinvointialue | 2025-06 | 2027-04 |
| HUS Meilahden apteekin, keskuskeittiön ja pysäköinnin uudisrakennus | HUS Kiinteistöt Oy (HUS-yhtymä) | 2025-03 | 2027-01 |
| Kaskia health and social centre, Turku | Varsinais-Suomen hyvinvointialue (Varha): tenant, ran the works tender and buys the equipment. The building owners are two private foundations (Stiftelsen Eschnerska frilasarettet sr, Kommunalrådet C.G. Sundells stiftelse sr) | 2026-05 | 2028-03 |
| Malmi children's home, Helsinki | Helsingin kaupunki, kaupunkiympäristön toimiala (builder); sosiaali-, terveys- ja pelastustoimiala (user) | 2026-01 | 2027-11 |
| New care building, Skellefteå hospital | Region Västerbotten | 2026-07 | 2028-05 |

## US rows from lane w3-us-patient-zero's open predictions (lead's note of 21:12 UTC)

That lane's file holds 1,447 open predictions on its US links, each with an all-years count and a test frozen on 28 Nov 2025 (6,066 rows that were open that day, counted to 28 Nov 2026). The frozen test asks what this forecast asks (a row is still open on a given day: does its tender come in the next 12 months?), so **its rate is used, not the all-years count**. A link carries a number only with 30 or more frozen rows and a rate above its comparison group. Where the lane's rows split into slices of 30 or more, the slice rate is used: design notices by age, contracts by time to expiry. **1,202 rows are scored and expect 166 tenders; 145 are watch rows; 100 are left out because their stale group had 0 tenders in the frozen test.** They are not Signal Lab cards and not part of the two calibration cuts; each row says so.

| Link (lane w3-us-patient-zero) | Frozen test: open on 28 Nov 2025, tender within 12 months | Comparison group | Lane's all-years count | Open today | Here |
|---|---|---|---|---|---|
| Illinois public universities: contract end date | 6 of 30 (20%) | contracts with renewals left 4 of 70; end date moved 730 days later 2 of 63 | 283 of 847 (33%) | 39 | scored |
| Montgomery County, Maryland: contract expiration in the register | 38 of 162 (23%) | contracts with room to extend 18 of 317 | 167 of 352 (47%) | 189 | scored |
| Texas A&M University System: Board project number | 11 of 25 (44%) | signals older than 365 days 2 of 21 | 47 of 85 | 26 | watch: fewer than 30 frozen rows |
| Texas A&M University System: Board project number (stale signal, older than 365 days) | 2 of 21 (10%) | signals older than 365 days 2 of 21 | 47 of 85 | 33 | watch: fewer than 30 frozen rows |
| University System of Georgia: capital request line | 8 of 21 (38%) | requests older than 730 days 0 of 35; lines of the other request sections 0 of… | 79 of 124 | 14 | watch: fewer than 30 frozen rows |
| University System of Georgia: capital request line (stale signal, older than 730 days) | 0 of 35 (0%) | requests older than 730 days 0 of 35; lines of the other request sections 0 of… | 79 of 124 | 42 | left out: 0 came |
| University System of Georgia: J- number first printed in an agenda (stale signal, older than 3… | 0 of 58 (0%) | numbers older than 365 days 0 of 58 | 99 of 200 | 58 | left out: 0 came |
| Madison, Wisconsin: council item "advertise and receive bids" | 8 of 27 (30%) | same title match in the year before the item 0 of 27 | 126 of 175 (72%) | 32 | watch: fewer than 30 frozen rows |
| San Diego County, California: Board item that authorises a solicitation | 8 of 13 (62%) | same title match in the year before the item 0 of 13 | 46 of 85 (54%) | 21 | watch: fewer than 30 frozen rows |
| New York Certificate of Need: NYC public hospitals | 4 of 17 (24%) | same match in the 36 months before the application 3 of 17 | 22 of 62 | 12 | watch: fewer than 30 frozen rows |
| New York Certificate of Need: other public hospitals (list of the health part) | not run | none | 34 of 93 | 4 | watch: no frozen test |
| Virginia Certificate of Public Need: University of Virginia (list of the vcon part) | not run | none | 4 of 7 | 3 | watch: no frozen test |
| New York City capital plan: project ID flagged near bid (stale: last plan edition on disk is 2… | 16 of 4658 (0%) | none |  | 0 | not in the open list |
| Department of Veterans Affairs: design notice with a project number | 128 of 999 (13%) | construction notice first, design later 2 of 2,109 | 212 of 571 (37%) | 974 | scored |

Slices used. Veterans Affairs design notice, by age on the test date: under 1 year old 13 of 145 (9%); 1 to 2 years old 22 of 133 (17%); 2 to 3 years old 43 of 282 (15%); 3 to 5 years old 44 of 332 (13%); 5 years or older 6 of 107 (6%). Montgomery County contract, by time to expiry: expiry within 90 days or past 3 of 24 (12%); expiry in 90 to 180 days 13 of 44 (30%); expiry in 180 to 365 days 22 of 94 (23%) (a slice under 30 falls back to the whole link, cut to the days the row's rule window still has). The Montgomery count is the 38 tenders inside the rule's window; 7 more came after it.

**Where the two lanes agree and differ.** Agree: the all-years counts of the three scored links (33%, 47%, 37%) are about twice to three times what came for rows still open on the test date (20%, 23%, 13%). The main forecast measured the same gap on the 31 Dec 2025 cut: plain card rates said 24%, 7% came. Agree: stale signals are dead (Georgia 0 of 35 and 0 of 58), which is why this forecast lets a likelihood fall with the days of silence. Differ: that lane's headline rates count from the signal date and suit a fresh signal; a row in this forecast carries the open-row rate. This lane's own 48 scored US signals use other documents and other rules, so no row is counted twice; none of the lane's dead ideas (grant numbers in grantee tenders, four federal forecasts, bond votes as a timer, donor namings) is a signal here.

| Buyer | What | View | Signal | Likelihood | Slice (lane's frozen count) | Most likely | Latest |
|---|---|---|---|---|---|---|---|
| Montgomery County, Maryland - Department of General Services | Construction Services for 6th District Police Station (contract ends 2027-03-29) | construction | [2026-11-28](https://data.montgomerycountymd.gov/resource/vmu2-pnrc.json?contractno=1150676) | 30% | 30% of 44 | 2027-04-03 | 2027-06-27 |
| Montgomery County, Maryland - Department of General Services | Time and Material kitchen hood, Laundry exhaust systems & HVAC duct cleaning services (co… | construction | [2026-11-28](https://data.montgomerycountymd.gov/resource/vmu2-pnrc.json?contractno=1144549) | 30% | 30% of 44 | 2027-04-03 | 2027-06-27 |
| Montgomery County, Maryland - Department of Transportation | Emulsified Liquid Asphalt and Distributor Services (contract ends 2027-03-30) | other | [2026-11-28](https://data.montgomerycountymd.gov/resource/vmu2-pnrc.json?contractno=1154811) | 30% | 30% of 44 | 2027-04-04 | 2027-06-28 |
| Montgomery County, Maryland - Department of Transportation | Metropolitan Branch Trail (contract ends 2027-03-31) | other | [2026-11-28](https://data.montgomerycountymd.gov/resource/vmu2-pnrc.json?contractno=1143948) | 30% | 30% of 44 | 2027-04-05 | 2027-06-29 |
| Southern Illinois University Carbondale | Electrical Supplies (contract ends 2027-06-30) | other | [2024-08-14](https://www.procure.stateuniv.state.il.us/viewNotice.cfm?mName=findNotice&i=SIU&p=A051624B) | 20% | 20% of 30 | 2027-05-24 | 2027-09-28 |
| Southern Illinois University Carbondale | Unleaded Gasohol (contract ends 2027-06-30) | other | [2024-05-16](https://www.procure.stateuniv.state.il.us/viewNotice.cfm?mName=findNotice&i=SIU&p=A032524R) | 20% | 20% of 30 | 2027-05-24 | 2027-09-28 |
| Southern Illinois University Carbondale | Fresh Meat Delivery Backup (contract ends 2027-06-30) | other | [2025-03-07](https://www.procure.stateuniv.state.il.us/viewNotice.cfm?mName=findNotice&i=SIU&p=T062123) | 20% | 20% of 30 | 2027-05-24 | 2027-09-28 |
| Southern Illinois University Carbondale | Food Delivery Backup (contract ends 2027-06-30) | other | [2023-08-15](https://www.procure.stateuniv.state.il.us/viewNotice.cfm?mName=findNotice&i=SIU&p=T041023) | 20% | 20% of 30 | 2027-05-24 | 2027-09-28 |
| Department of Veterans Affairs - 247-NETWORK CONTRACT OFFIC… | Construction notice for Project 521-25-102: 521-25-102 / Correct Steam Deficiencies (VA-2… | construction | [2024-12-06](https://sam.gov/opp/b94e15750e6a4aa2981aed1a7397da30/view) | 17% | 17% of 133 | 2027-11-28 | 2027-11-28 |
| Department of Veterans Affairs - 247-NETWORK CONTRACT OFFIC… | Construction notice for Project 544-25-125: Project# 544-25-125, Replace Dental Vacuum Sy… | medical and lab | [2024-12-13](https://sam.gov/opp/7a94c2d51fdd4f5d94aaa2990e901a77/view) | 17% | 17% of 133 | 2027-11-28 | 2027-11-28 |
| Department of Veterans Affairs - 260-NETWORK CONTRACT OFFIC… | Construction notice for Project 668-25-102: AE 668-25-102 Replace Asphalt Drywells and Si… | construction | [2024-12-13](https://sam.gov/opp/d3e27e37c0774bb7a463c3da04600620/view) | 17% | 17% of 133 | 2027-11-28 | 2027-11-28 |
| Department of Veterans Affairs - 247-NETWORK CONTRACT OFFIC… | Construction notice for Project 508-19-103: 508-19-103, CPS - Correct FCA Roof Deficienci… | construction | [2024-12-16](https://sam.gov/opp/2d2f9f64b3254f72a141c01eb7e654d6/view) | 17% | 17% of 133 | 2027-11-28 | 2027-11-28 |

These rows state no value, so the views give them fixed last places by likelihood: 8 in construction, 6 in medical and lab, 4 in IT, and 5 in the US depth list. Watch rows (Texas A&M 11 of 25, Georgia 8 of 21, Madison 8 of 27, San Diego 8 of 13, New York hospital permits 4 of 17 against 3 of 17 before) are under 30 frozen rows or not above their comparison and carry no number.

## Rows taken out because the tender already exists

- Signals whose tender was already in the corpus (inside the window, or before the window opened): not in the forecast at all. 33,698 of them had the tender before the rule's window opened.
- 126,387 open signals whose slice has no measured chance left (watched to the end with no further tender): dropped, not shown as 0%.
- **Screen for the same purchase under another class or wording**: 2,774 rows dropped because the same buyer published a call since the signal whose title shares at least 70% of the row's words (the rule itself only looks at one CPV class or one identifier). They are listed in `forecast.json` under `dropped_by_screen`.
- **Live check on 28 Nov 2026** of the top rows against the live sources: 33 rows found published and dropped:
  - Sanctions Enforcement Directorate ­ Ministry of Justice (MKD): signal https://ted.europa.eu/en/notice/-/detail/567205-2026 of 2026-08-17, found https://ted.europa.eu/en/notice/-/detail/683172-2026 of 2026-10-05.
  - Gemeente Noordoostpolder (NLD): signal https://www.tenderned.nl/aankondigingen/overzicht/437517 of 2026-08-27, found https://ted.europa.eu/en/notice/-/detail/775953-2026 of 2026-11-09.
  - Veiligheidsregio Drenthe (NLD): signal https://ted.europa.eu/en/notice/-/detail/315457-2026 of 2026-05-07, found https://ted.europa.eu/en/notice/-/detail/789586-2026 of 2026-11-13.
  - Infraestruturas de Portugal S.A. (PRT): signal https://ted.europa.eu/en/notice/-/detail/128454-2026 of 2026-02-24, found https://ted.europa.eu/en/notice/-/detail/396706-2026 of 2026-06-10.
  - Deutscher Bundestag, Referat ZR 3 - Vergaben (DEU): signal https://ted.europa.eu/en/notice/-/detail/245234-2026 of 2026-04-10, found https://ted.europa.eu/en/notice/-/detail/800789-2026 of 2026-11-18.
  - Universitätsklinikum Münster (DEU): signal https://ted.europa.eu/en/notice/-/detail/337188-2026 of 2026-05-18, found https://ted.europa.eu/en/notice/-/detail/665513-2026 of 2026-09-28.
  - Senaatti-kiinteistöt (FIN): signal https://ted.europa.eu/en/notice/-/detail/268768-2026 of 2026-04-20, found https://www.hankintailmoitukset.fi/fi/public/procedure/36671/enotice/56206/ of 2026-09-04.
  - Tampereen Infra Oy (FIN): signal https://ted.europa.eu/en/notice/-/detail/636563-2026 of 2026-09-16, found https://ted.europa.eu/en/notice/-/detail/689505-2026 of 2026-10-07.
  - Vimpelin kunta (FIN): signal https://ted.europa.eu/en/notice/-/detail/686854-2026 of 2026-10-06, found https://www.hankintailmoitukset.fi/fi/public/procedure/38545/enotice/59234/ of 2026-11-08.
  - Helsingin kaupunki, kaupunkiympäristön toimiala (FIN): signal https://ted.europa.eu/en/notice/-/detail/587668-2026 of 2026-08-26, found https://www.hankintailmoitukset.fi/fi/public/procedure/37904/enotice/58231/ of 2026-10-01.
  - Department for Science, Innovation & Technology / DCMS (GBR): signal https://www.find-tender.service.gov.uk/Notice/085379-2026 of 2026-09-09, found https://www.find-tender.service.gov.uk/Notice/109402-2026 of 2026-11-18.
  - Defence Infrastructure Organisation (GBR): signal https://www.find-tender.service.gov.uk/Notice/083764-2025 of 2025-12-17, found https://www.find-tender.service.gov.uk/Notice/001236-2026 of 2026-01-07.

## Already come true

Rule for this list: we opened both ends ourselves today (signal document and tender notice), dates read from the documents. The Tender Watch agent's old "12 hits" are not reused.

- **Tender published after the prediction was written down: 0 confirmed.** The first ledger was written on 28 Nov 2026 at 13:05 and 13:58 UTC, a few hours before this report; 2 candidate(s) were read and rejected (listed below).
- **Signal first, tender later, both before the ledger was written: 34 cases.** The signal was public on its date, the tender followed, and the ledger row was written today from the signal list while its tender was already out. These show the rules working on fresh 2026 cases; they are not forecasts that came true after being made.

| Case | Buyer | What | Signal | Tender | Lead | Link | Prediction written |
|---|---|---|---|---|---|---|---|
| W3F-B-006 | NTT東日本株式会社 (NTT East; operates its own hospi… (JPN) | Rental of uniforms for medical staff (医療従事者用ユニフォームの賃貸借 一式) | [2026-07-13](https://www.jetro.go.jp/gov_procurement/national/articles/398234/2026071300860001.html) | [2026-09-04](https://www.jetro.go.jp/gov_procurement/national/articles/402101/2026090400250001.html) | 53 d | same buyer and same object (identical title) | Tender Watch ledger 13:58 UTC (maritime-agent app/seed/fore… |
| W3F-A-016 | Secretaría General de la Agencia Estatal Con… (ESP) | Suministro de electrónicas de última generación para el sistema de ad… | [2026-07-14](https://www.uma.es/media/files/Resoluci%C3%B3n_definitiva_EQC_2025.pdf) | [2026-09-18](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=b%2Fpk0mDOH1N6nTs9LZ9RhQ%3D%3D) | 66 d | exact shared identifier (grant code in the tender… | Tender Watch ledger 13:58 UTC (maritime-agent app/seed/fore… |
| W3F-A-018 | Gerencia del Instituto Tecnológico y de Ener… (ESP) | Espectrómetro de masas para el análisis isotópico de argón. | [2026-07-14](https://www.uma.es/media/files/Resoluci%C3%B3n_definitiva_EQC_2025.pdf) | [2026-10-07](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=ze17%2BdO8uCES7pcxhTeWOg%3D%3D) | 85 d | exact shared identifier (grant code in the tender… | Tender Watch ledger 13:58 UTC (maritime-agent app/seed/fore… |
| W3F-A-001 | COMUNE DI CASTELLAMMARE DI STABIA (ITA) | Avviso pubblico di manifestazione di interesse per l’individuazione d… | [2026-07-21](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/E89I26001230002) | [2026-10-13](https://pubblicitalegale.anticorruzione.it/avvisi/8feba407-adbf-495f-84bb-17f4afcf846b) | 84 d | exact shared identifier (CUP quoted in the notice) | first-build ledger 13:05 UTC (maritime-agent app/seed/ledge… |
| W3H-007 | Helsingin kaupunki, kaupunkiympäristön toimi… (FIN) | Suutarilan kunnossapidon alueurakka 2027 - 2033 | [2026-02-23](https://ted.europa.eu/en/notice/-/detail/127396-2026) | [2026-10-15](https://www.hankintailmoitukset.fi/fi/public/procedure/38663/enotice/59421/) | 234 d | same buyer and same object | history-rule list frozen 16:13 UTC (open_predictions_histor… |
| W3H-008 | Helsingin kaupunki, kaupunkiympäristön toimi… (FIN) | Mellunkylän kunnossapidon alueurakka 2027 - 2032 | [2026-02-23](https://ted.europa.eu/en/notice/-/detail/127396-2026) | [2026-10-15](https://www.hankintailmoitukset.fi/fi/public/procedure/38662/enotice/59420/) | 234 d | same buyer and same object | history-rule list frozen 16:13 UTC (open_predictions_histor… |
| W3F-A-020 | Rectorado de la Universidad Jaume I (ESP) | Suministro, montaje, instalación y puesta en marcha de equipos de aná… | [2026-07-14](https://www.uma.es/media/files/Resoluci%C3%B3n_definitiva_EQC_2025.pdf) | [2026-10-20](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=G%2FoH7xNOk0B%2FP7lJ7Fu0SA%3D%3D) | 98 d | exact shared identifier (grant code in the tender… | Tender Watch ledger 13:58 UTC (maritime-agent app/seed/fore… |
| W3F-A-015 | Presidencia de la Agencia Estatal Consejo Su… (ESP) | Suministro e instalación de una mesa de puntas criogénica, destinada… | [2026-07-14](https://www.uma.es/media/files/Resoluci%C3%B3n_definitiva_EQC_2025.pdf) | [2026-10-27](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=CtGjJycmr7OTylGzYmBF9Q%3D%3D) | 105 d | exact shared identifier (grant code in the tender… | Tender Watch ledger 13:58 UTC (maritime-agent app/seed/fore… |
| W3F-A-003 | COMUNE DI GUASTALLA; UNIONE DEI COMUNI BASSA… (ITA) | AFFIDAMENTO IN CONCESSIONE DEL SERVIZIO DI GESTIONE DEL CIRCOLO DI TA… | [2026-10-16](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/F84J26001260004) | [2026-10-28](https://pubblicitalegale.anticorruzione.it/avvisi/6fbfde4c-0963-4748-ad2a-38a6e1e83dc4) | 12 d | exact shared identifier (CUP quoted in the notice) | first-build ledger 13:05 UTC (maritime-agent app/seed/ledge… |
| W3F-A-013 | Gerencia de la Universidad de Castilla-La Ma… (ESP) | Suministro, entrega e instalación de un sistema de Fluorescencia de R… | [2026-07-14](https://www.uma.es/media/files/Resoluci%C3%B3n_definitiva_EQC_2025.pdf) | [2026-10-28](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=NhYx6ZOkty6ExvMJXBMHHQ%3D%3D) | 106 d | exact shared identifier (grant code in the tender… | Tender Watch ledger 13:58 UTC (maritime-agent app/seed/fore… |
| W3F-A-004 | PROVINCIA DI CUNEO (ITA) | Fornitura n. 2 sollevatori telescopici per i magazzini di reparto set… | [2026-09-17](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/I30A26000010003) | [2026-11-02](https://pubblicitalegale.anticorruzione.it/avvisi/0edca8b6-4300-44f5-a972-f635915d3bb6) | 46 d | exact shared identifier (CUP quoted in the notice) | first-build ledger 13:05 UTC (maritime-agent app/seed/ledge… |
| W3F-A-005 | PROVINCIA DI CUNEO (ITA) | Fornitura n. 2 sollevatori telescopici per i magazzini di reparto set… | [2026-09-17](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/I80A26000000003) | [2026-11-02](https://pubblicitalegale.anticorruzione.it/avvisi/babc756a-046c-427a-a8c1-6b6843654306) | 46 d | exact shared identifier (CUP quoted in the notice) | first-build ledger 13:05 UTC (maritime-agent app/seed/ledge… |
| W3F-A-006 | PROVINCIA DI SAVONA; COMUNE DI CAIRO MONTENO… (ITA) | Affidamento della gestione del servizio di segretariato sociale, soci… | [2026-09-26](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/F91H25000370001) | [2026-11-03](https://pubblicitalegale.anticorruzione.it/avvisi/f4d57978-2478-46c7-8015-fea23b0e7ba6) | 38 d | exact shared identifier (CUP quoted in the notice) | first-build ledger 13:05 UTC (maritime-agent app/seed/ledge… |
| W3H-002 | Lounais-Suomen Jätehuolto Oy (FIN) | Lounais-Suomen Jätehuolto Oy:n Rauhalan jätekeskuksen keräysvälineide… | [2025-03-14](https://ted.europa.eu/en/notice/-/detail/166651-2025) | [2026-11-06](https://www.hankintailmoitukset.fi/fi/public/procedure/39738/enotice/61273/) | 602 d | same buyer and same object | history-rule list frozen 16:13 UTC (open_predictions_histor… |
| W3F-A-007 | COMUNE DI FIRENZE (ITA) | 2 Accordi Quadro da stipularsi con un solo operatore economico ai sen… | [2026-10-16](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/H17H26001190004) | [2026-11-09](https://pubblicitalegale.anticorruzione.it/avvisi/04fe3fd1-b82b-404e-8e48-c0fcbec5942f) | 24 d | exact shared identifier (CUP quoted in the notice) | first-build ledger 13:05 UTC (maritime-agent app/seed/ledge… |
| W3F-A-014 | Rectorado de la Universidad de les Illes Bal… (ESP) | Suministro de equipamiento científico-tecnológico para un servicio co… | [2026-07-14](https://www.uma.es/media/files/Resoluci%C3%B3n_definitiva_EQC_2025.pdf) | [2026-11-10](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=0cxIeeyKngl9PLkba5eRog%3D%3D) | 119 d | exact shared identifier (grant code in the tender… | Tender Watch ledger 13:58 UTC (maritime-agent app/seed/fore… |
| W3F-A-022 | Rectorado de la Universidad Jaume I (ESP) | Suministro, montaje, instalación y puesta en marcha plataforma Integr… | [2026-07-14](https://www.uma.es/media/files/Resoluci%C3%B3n_definitiva_EQC_2025.pdf) | [2026-11-10](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=ia4qZx0vq0pQFSeKCRun4Q%3D%3D) | 119 d | exact shared identifier (grant code in the tender… | Tender Watch ledger 13:58 UTC (maritime-agent app/seed/fore… |
| W3H-004 | Pohjois-Pohjanmaan hyvinvointialue (FIN) | Pelastuslaitosten virkavaatteet | [2026-10-15](https://ted.europa.eu/en/notice/-/detail/711703-2026) | [2026-11-13](https://www.hankintailmoitukset.fi/fi/public/procedure/40085/enotice/61822/) | 29 d | same buyer and same object | history-rule list frozen 16:13 UTC (open_predictions_histor… |
| W3F-A-008 | CITTA' DI MAZARA DEL VALLO (ITA) | Redazione del Progetto di Fattibilità Tecnico Economica, del Progetto… | [2026-10-23](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/C94J26000530006) | [2026-11-17](https://pubblicitalegale.anticorruzione.it/avvisi/6572f4ee-ee9e-4d25-b319-44cd18c30475) | 25 d | exact shared identifier (CUP quoted in the notice) | first-build ledger 13:05 UTC (maritime-agent app/seed/ledge… |
| W3F-A-009 | COMUNE DI TERGU (ITA) | Avviso pubblico di manifestazione di interesse per l’espletamento di… | [2026-07-15](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/H23C26000270009) | [2026-11-24](https://pubblicitalegale.anticorruzione.it/avvisi/9615be52-895d-4c15-a19c-e7eadaabaf9c) | 132 d | exact shared identifier (CUP quoted in the notice) | first-build ledger 13:05 UTC (maritime-agent app/seed/ledge… |
| W3F-A-017 | Rectorado de la Universidad de Córdoba (ESP) | Servic de Asistenc Tca especi en Bioseg y Biocont para la def, revis,… | [2026-07-14](https://www.uma.es/media/files/Resoluci%C3%B3n_definitiva_EQC_2025.pdf) | [2026-11-24](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=rczK%2B9GJY3o7u6%2B%2FR7DUoA%3D%3D) | 133 d | exact shared identifier (grant code in the tender… | Tender Watch ledger 13:58 UTC (maritime-agent app/seed/fore… |
| W3F-B-007 | HOSPITAL UNIVERSITARIO DE GETAFE (ESP) | Single-shot ablation equipment for atrial fibrillation | [2026-11-06](https://ted.europa.eu/en/notice/-/detail/772404-2026) | [2026-11-26](https://ted.europa.eu/en/notice/-/detail/822977-2026) | 20 d | same buyer and same object | Tender Watch ledger 13:58 UTC (maritime-agent app/seed/fore… |
| W4F-SK-001 | Univerzita Pavla Jozefa Šafárika v Košiciach (SVK) | Instrument infrastructure for project Slovak GRIPonMASH: transient el… | [2026-06-05](https://api.itms21.sk/public/v1/zonfp/NFP401101F614) | [2026-11-26](https://ted.europa.eu/en/notice/-/detail/821377-2026) | 174 d | exact shared identifier (project code, printed wi… | Tender Watch ledger 13:58 UTC (maritime-agent app/seed/fore… |
| W3F-A-012 | CONSORZIO DEI SERVIZI SOCIALI AMBITO A/6 -RE… (ITA) | PROCEDURA APERTA TELEMATICA AI SENSI DEGLI ARTT. 71 E 108 COMMA 2 LET… | [2026-07-16](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/E29G26000040001) | [2026-11-27](https://pubblicitalegale.anticorruzione.it/avvisi/a7d89816-76f0-4afb-b59f-93988b4e6b64) | 134 d | exact shared identifier (CUP quoted in the notice) | first-build ledger 13:05 UTC (maritime-agent app/seed/ledge… |
| W3F-B-001 | Somerset Council (GBR) | Highways Structures Urgent & Minor Works Framework 2027 | [2026-03-24](https://www.find-tender.service.gov.uk/Notice/026899-2026) | [2026-11-27](https://www.find-tender.service.gov.uk/Notice/112731-2026) | 248 d | exact shared identifier (same procurement record,… | not a ledger row (rule pool of 8,526 UK planning notices; t… |
| W3F-B-002 | Ministry of Defence (GBR) | Serve Successor | [2026-09-01](https://www.find-tender.service.gov.uk/Notice/082655-2026) | [2026-11-27](https://www.find-tender.service.gov.uk/Notice/112728-2026) | 87 d | exact shared identifier (same procurement record,… | not a ledger row (rule pool of 8,526 UK planning notices; t… |
| W3F-B-003 | Greater Manchester Combined Authority (GBR) | GMCA1832 Breathing Apparatus | [2026-05-11](https://www.find-tender.service.gov.uk/Notice/043212-2026) | [2026-11-27](https://www.find-tender.service.gov.uk/Notice/112550-2026) | 200 d | exact shared identifier (same procurement record,… | not a ledger row (rule pool of 8,526 UK planning notices; t… |
| W3F-B-004 | NORTHERN STAR ACADEMIES TRUST (GBR) | Invitation to Tender for the Cleaning Services Contract at Northern S… | [2026-11-13](https://www.find-tender.service.gov.uk/Notice/107789-2026) | [2026-11-27](https://www.find-tender.service.gov.uk/Notice/112487-2026) | 14 d | exact shared identifier (same procurement record,… | not a ledger row (rule pool of 8,526 UK planning notices; t… |
| W3F-B-005 | Ministry of Defence (GBR) | Tactical Communications Logistics Support | [2025-08-27](https://www.find-tender.service.gov.uk/Notice/051655-2025) | [2026-11-27](https://www.find-tender.service.gov.uk/Notice/112403-2026) | 457 d | exact shared identifier (same procurement record,… | not a ledger row (rule pool of 8,526 UK planning notices; t… |
| W3F-B-008 | Region Uppsala (SWE) | Surgical microscope for hand and spine surgery | [2026-05-22](https://ted.europa.eu/en/notice/-/detail/352540-2026) | [2026-11-27](https://ted.europa.eu/en/notice/-/detail/827071-2026) | 189 d | same buyer and same object | Tender Watch ledger 13:58 UTC (maritime-agent app/seed/fore… |
| W3H-001 | Iisalmen kaupunki (FIN) | Kunnallistekniikan rakentamisessa ja kunnossapidossa tarvittavien kon… | [2023-11-22](https://ted.europa.eu/en/notice/-/detail/710809-2023) | [2026-11-27](https://www.hankintailmoitukset.fi/fi/public/procedure/40895/enotice/63205/) | 1101 d | same buyer and same object | history-rule list frozen 16:13 UTC (open_predictions_histor… |
| W3H-003 | Istekki Oy (FIN) | Pätevyyksienhallintajärjestelmä | [2026-07-10](https://ted.europa.eu/en/notice/-/detail/479258-2026) | [2026-11-27](https://www.hankintailmoitukset.fi/fi/public/procedure/40922/enotice/63261/) | 140 d | same buyer and same object | history-rule list frozen 16:13 UTC (open_predictions_histor… |
| W3H-005 | HUS-yhtymä (FIN) | Astiat ja keittiötarvikkeet | [2026-08-26](https://ted.europa.eu/en/notice/-/detail/589467-2026) | [2026-11-27](https://www.hankintailmoitukset.fi/fi/public/procedure/40909/enotice/63242/) | 93 d | same buyer and same object | history-rule list frozen 16:13 UTC (open_predictions_histor… |
| W3H-006 | Servica Oy (FIN) | Formaliinit | [2026-10-08](https://ted.europa.eu/en/notice/-/detail/693952-2026) | [2026-11-27](https://www.hankintailmoitukset.fi/fi/public/procedure/40903/enotice/63226/) | 50 d | same buyer and same object | history-rule list frozen 16:13 UTC (open_predictions_histor… |

By rule family: italy-cup 9, es-aei-equipment 8, w3-all-sector history rules 8, anglo-pipelines 5, recurrence-field 2, us-japan-identifiers 1, kohesio-eu 1. Evidence bundles: `/bulk3/runs/prompthack-viran/evidence/w4-forecast-came-true/<case>/`.

Read and **not** counted:

- NOT A HIT (same buyer and same new laboratory, different object): The Hilma notice published at 2026-11-28T16:18:10.977Z (after registration) is a call for laboratory precision balances; its record does not name incubators (word "incubat" in the record: False). The registered prediction is the re-tender of the incubators. Same buyer, same new laboratory facility, different device: by the strict rule this is not a hit. It does show the fit-out of that laboratory is being tendered l…
- NOT CONFIRMED (tender end could not be opened): The Taiwan procurement portal (web.pcc.gov.tw) answers HTTP 500 "Web Page Blocked" from this machine and from the home proxy, so the tender end was not opened live; the two rows of the earlier list are not carried over.
- NOT A HIT (result notice, not a call): The only TED notice quoting project code 401101F893 after the signal is a result notice (can-standard) under a dynamic purchasing system for laboratory consumables, dated 2026-11-25; not a call for competition, not counted.
- NOT A HIT (same buyer and programme, different object, far outside the predicted window): The only notice published after the seal that shares a buyer with a sealed row and is close in subject. Sealed row: next call for the contract 'Avinor AS - T-192938 - Demonstration of zero and low emission aircraft suitable for the regional aviation sector' (TED contract award notice 283372-2026 of 2026-04-24, contract concluded 2026-04-21, contract ends 2028-04-20), expected between 2027-11-24 and 2028-06-13. New n…

## Watch, not scored

33,107 open signals carry no number. The reasons, by signal (from the gate):

| Reason | Open signals | Signals |
|---|---|---|
| shown as PARTIAL by lane w4-exhaust and, with the caveat's own count, not above its baseline: class-level card; its lane says to use the same-title cards (w4-exhaust-pin-planned-date-all-same-object) | 8,239 | w4-exhaust-pin-planned-date-all, w4-exhaust-pin-planned-date-country-deu, w4-exhaust-pin-planned-date-country-dnk, w4-exhaust-pin-planned-date-country-esp, w4-exhaust-pin-planned-date-country-fin, w4-exhaust-pin-planned-date-country-fra, w4-exhaust-pin-planned-date-country-ita, w4-exhaust-pin-plann… |
| the tender list for this source holds matched tenders only, so a silent signal cannot be told from a missed tender | 7,820 | fr-plan-approch-projects, tw-public-review-of-tender-documents, w4df-afdb-approval-first-call, w4pw-nz-gets-fpo, w4pw-nz-gets-fpo-construction, w4pw-nz-gets-fpo-it, w4pw-nz-gets-fpo-medlab, w4pw-nz-gets-fpo-other, w4pw-nz-gets-fpo-quarter, w4pw-nz-gets-fpo-seen |
| earlier list of this project; its rule has no complete back-test in the Signal Lab | 6,133 | anglo-pipelines, calendar-and-events, cee-fund-registers, citation-waves, cyber-shocks, dfg-instruments, donor-funded-equipment, east-asia-prespec, erc-horizon-instruments, es-aei-equipment, facility-pipeline, fi-device-investments, fr-heavy-equipment, global-plans, greece-kimdis, incumbent-distres… |
| this lane's own test failed for the same list one year earlier: redone as of 31 Dec 2025 the forecast said 34% for 15878 plan lines still open at the end of their plan year and 1.9% got their tender; the 2026 lines are in that position now | 4,625 | rs-plan-lines-2026, rs-plan-lines-2026-construction |
| identifier join but hit rate not above 1% | 1,544 | codes-lv-cfla |
| the planned date in the UK public files is the buyer's latest edit, not the date first printed (lane w4-plans-europe: 181 of 1,150 sampled were edited, median 90 days later), so a back-test anchored on it flatters the rule | 1,099 | w4-exhaust-mkt-uk2-planned-date, w4-exhaust-mkt-uk3-planned-date |
| this lane's own test failed for the rule: redone as of 31 Dec 2025 its forecast said 34% for 15878 open signals and 1.9% got their tender | 591 | rs-plan-lines |
| shown as PARTIAL by lane w4-corpora and, with the caveat's own count, not above its baseline: same word rule as the 180-day card: about 41% of hits are the requirement itself, which leaves about 8% against 11% on random days | 530 | us-dhs-acquisition-forecast-title-words-180-days-calls-only |
| shown as PARTIAL by lane w4-corpora and, with the caveat's own count, not above its baseline: about 12% of records are followed by their own notice, under the 17% on random days | 496 | us-dhs-acquisition-forecast-title-words-180-days |
| this lane's own test failed for the rule: redone as of 31 Dec 2025 its forecast said 13% for 366 open signals and 2.7% got their tender | 453 | w4-exhaust-jpkr-kr-orderplan-medlab-ahead |
| this lane's own test failed for the rule: redone as of 31 Dec 2025 its forecast said 13% for 289 open signals and 2.1% got their tender | 389 | w4-exhaust-jpkr-kr-orderplan-medical-ahead |
| this lane's own test failed for the rule: redone as of 31 Dec 2025 its forecast said 11% for 155 open signals and 1.9% got their tender | 290 | codes-bg-umis-ranking |
| shown as PARTIAL by lane w4-devfinance and, with the caveat's own count, not above its baseline: 24.5% against 24.4% for a random day of an approved project with no works tender yet | 237 | wb-gpn-fresh-first-works |
| shown as PARTIAL by lane w4-devfinance and, with the caveat's own count, not above its baseline: the same projects on a random later day do at least as well (36% against 25.5%) | 87 | w4df-ebrd-psd-fresh-works-goods |
| shown as PARTIAL by lane w4-decisions-text and, with the caveat's own count, not above its baseline: 30 of 56 hits are the same purchase: 9% against 7% on random days, interval 6% to 13% | 79 | w4dt-de-purchase-approved |
| shown as PARTIAL by lane w4-decisions-text and, with the caveat's own count, not above its baseline: 15 of 117 followed by the same purchase; lower end of the lift about 1.0 | 78 | w4dt-frnl-nl-procurement-strategy |
| this lane's own test failed for the rule: redone as of 31 Dec 2025 its forecast said 12% for 118 open signals and 1.7% got their tender | 48 | w4pi-es-boe-road-display-placsp |
| the history of this signal is shorter than the time this one has already been silent | 41 | frt-si-dkom-annul-procedure, orgchg-eu-merger-bridge-award, ro-plan-lines-medlab, shape-fin-bc-aa99999, w4-exhaust-mkt-dk-udbud-dialogue-transport, w4-exhaust-mkt-uk3-ocid-transport, w4df-adb-pam-works-project-call, w4pw-au-planned-transport, w4sa-disasters-pl-own-direct-award-then-competitive, w4u… |
| lane w3-orbit-sota's list of works seen from orbit with no fit-out tender yet; its forward check is 22 hand-checked public buildings (4 got a named fit-out notice after the signal, 7 opened with none, 1 had tendered before, 10 still live) and its imaging count is 10 of 11 hospital buildings with the first imaging tender after the orbit start, median 12 months (n=11, small): fewer than 30 events, so no number | 41 | w3-orbit-sota-works-start |
| lane w3-us-patient-zero's open prediction; its frozen test of 28 Nov 2025 has 2 of 21 rows with the tender in the 12 months after: fewer than 30, so no number; the lane's all-years count is 47 of 85 | 33 | w3-us-pz-tamus-board-project-number-stale |
| lane w3-us-patient-zero's open prediction; its frozen test of 28 Nov 2025 has 8 of 27 rows with the tender in the 12 months after: fewer than 30, so no number; the lane's all-years count is 126 of 175 (72%) | 32 | w3-us-pz-madison-advertise-bids |
| shown as PARTIAL by lane w4-budget-lines and, with the caveat's own count, not above its baseline: 13 of 20 hits are the same purchase, which leaves about 15% against 15.8% on all other days | 28 | no-framsikt-budget-lines-min-amount |
| shown as PARTIAL by lane w4-us-permissions and, with the caveat's own count, not above its baseline: the part not used to choose the filter is 24 signals, fewer than 30 | 28 | w4us-tx-tabs-health-renovation-500k-5m |
| lane w3-us-patient-zero's open prediction; its frozen test of 28 Nov 2025 has 11 of 25 rows with the tender in the 12 months after: fewer than 30, so no number; the lane's all-years count is 47 of 85 | 26 | w3-us-pz-tamus-board-project-number |
| this lane's own test failed for the rule: redone as of 31 Dec 2025 its forecast said 11% for 119 open signals and 2.5% got their tender | 24 | w4pi-es-boe-road-display |
| lane w3-us-patient-zero's open prediction; its frozen test of 28 Nov 2025 has 8 of 13 rows with the tender in the 12 months after: fewer than 30, so no number; the lane's all-years count is 46 of 85 (54%) | 21 | w3-us-pz-san-diego-board-solicitation |
| shown as PARTIAL by lane w4-decisions-text and, with the caveat's own count, not above its baseline: 12 of 23 hits are the same purchase: 12 of 103, too few to show a lift above 1 | 17 | w4dt-de-preaward-transport |
| lane w3-us-patient-zero's open prediction; its frozen test of 28 Nov 2025 has 8 of 21 rows with the tender in the 12 months after: fewer than 30, so no number; the lane's all-years count is 79 of 124 | 14 | w3-us-pz-usg-capital-request |
| shown as PARTIAL by lane w4-us-permissions and, with the caveat's own count, not above its baseline: 23 of 38 after the grant against 17 of 38 before; the same test in Massachusetts gave 21 against 22 of 57 | 12 | w4us-ny-fta-grant-named-object |
| lane w3-us-patient-zero's open prediction; its frozen test of 28 Nov 2025 has 4 of 17 rows with the tender in the 12 months after: fewer than 30, so no number; the lane's all-years count is 22 of 62 | 12 | w3-us-pz-ny-con-nyc-hospitals |
| taken back by lane w4-devfinance: The works tender usually comes first: 39% after the document (223 of 572) against 45% in the same span before it. The card passes only on a random-day baseline that is too low, because the works tender file is thin before 2017 (256 of 16,562 rows). | 11 | wb-site-safeguard-doc-works |
| this lane's own test failed for the rule: redone as of 31 Dec 2025 its forecast said 31% for 1533 open signals and 2.0% got their tender | 8 | rs-plan-lines-it |
| shown as PARTIAL by lane w4-permits-infra (caveat written after this lane's last full build) and, with the caveat's own count, not above its baseline: 15 of 45 followed against 3 of 30 in the same window before, lower end of the lift about 1.0 | 7 | w4pi-es-boe-statewater-approval |
| this lane's own test failed for the rule: redone as of 31 Dec 2025 its forecast said 20% for 2372 open signals and 1.4% got their tender | 5 | rs-plan-lines-medlab |
| lane w3-us-patient-zero's open prediction; no frozen test was run for this link (back-test not run for this row (health part: same match before the signal 20 of 93)); the lane's all-years count is 34 of 93 | 4 | w3-us-pz-ny-con-other-hospitals |
| lane w3-us-patient-zero's open prediction; no frozen test was run for this link (not measured in this back-test (see ../vcon/RESULT.md)); the lane's all-years count is 4 of 7 | 3 | w3-us-pz-va-copn-uva |
| this lane's own test failed for the rule: redone as of 31 Dec 2025 its forecast said 35% for 1196 open signals and 1.5% got their tender | 1 | rs-plan-lines-energy |
| this lane's own test failed for the rule: redone as of 31 Dec 2025 its forecast said 32% for 1505 open signals and 3.0% got their tender | 1 | rs-plan-lines-design |

### The two wave-3 lists, checked against the lab cards

- **Cancelled tenders** (`w3-cancellations-open-predictions.csv`; its report: 27.1% come back within a year against 5.8% for awarded tenders). The lab card for the same rule, on the full list, says 29.0% of 89,604 within 180 days against 9.0% for the same buyers on random days (lift 3.21, PARTIAL and above baseline). The two agree, so these signals may carry a number, but not 27%: 630 of the list's rows are the same notices as scored rows here and carry our likelihood, which counts the days already silent (an open cancellation that has been silent for 90 days is far below 27%). The rest stay on the watch list.
- **Construction chain** (`w3-construction-chain-watchlist.csv`: 3,787 new public buildings, 1,720 with the fit-out window open; its report: 10.0% of 15,910 buildings got a named fit-out call within 36 months, 35.6% for buildings with 5 or more works calls in the first 6 months). No lab card with a baseline covers this rule: the Finnish card `fi-construction-chain-fit-out` says 12.5% of 458 with no baseline measured, the French permit card `w4pi-fr-permit-site-fitout` is DEAD (7.1% against 8.4% by chance). 10% is in line with the Finnish 12.5%, but a rate with no measured baseline does not pass our gate, so the buildings are **watch, not scored**; the list's own rank and rate are kept in its file.

### Checked against the matrix lane

w4-matrix runs the unchanged bench on slices of each signal (`matrix.json`, built 2026-11-28T20:04:42Z). Where both measure the same thing, the rates agree: whole signal, 37 signals, median difference 0.0 points, 97% within 5 points; country slice, 31 slices, median difference 0.0 points, 100% within 5 points. The matrix's sector slices answer another question (it narrows the tender side to the sector's CPV codes; we split the signals by their own sector), so they are not compared; our split is the one the calibration above tested.

## Evidence bundles

- Open predictions (outcome "open"): **728 bundles** for the top rows, each validated with `hackathon/evidence/validate.py`: `/bulk3/runs/prompthack-viran/evidence/<signal>/W4FC-<row id>/`. By signal: w4-exhaust-mkt-uk2-ocid-with-value 188, w4f-contract-end-same-object-timing-all 78, w4f-ted-prior-notices-all 57, w4f-ted-prior-notices-same-object 36, w4f-cancelled-same-object-all 34, w4bs-it-design-lot-works-buildings-anylot 33, w4f-it-cup-works-large 25, w3-us-pz-montgomery-contract-expiry 21, w4f-us-sam-sources-sought-office-title 20, idb-approval-first-works 19, uk-pipeline-notices-all 18, w4-exhaust-mkt-uk3-ocid 14, w3-construction-ground-stack-fi-k5 12, market-consultation-notices 11, w4f-fi-hilma-stopped 11, w4f-fi-hilma-prior-notices-same-object 10, contract-end-same-object-timing-whole-title 9, w4f-fi-hilma-prior-notices 8, w4-exhaust-mkt-uk2-ocid 7, idb-approval-first-goods 6.
- What the saved signal file is: the fetched source document (TED PDF, Find a Tender notice page, portal page or open-data record) in 586 bundles. In 142 the source page is drawn by script in the browser and holds no text when fetched (SAM.gov, Hilma, OpenCUP detail pages), or is a register record keyed by number that does not name the building (the Finnish building rows), so the saved file is the event's record as stored in the signal file and the bundle's note says so.
- Already come true: 34 bundles in `/bulk3/runs/prompthack-viran/evidence/w4-forecast-came-true/`.

## Sealed copy

| File | Sealed (UTC) | Scored rows | Watch rows | SHA-256 |
|---|---|---|---|---|
| `hackathon/submission/forecast_sealed_20261128T200008Z.csv` (kept as .csv.gz; the hash is of the unpacked file) | 20261128T200008Z | 155,500 | 6,847 | `c83e179fe770cb9e415f81b2e9cba360efd4bdfb8435c4f47294c4f1462a6b93` |
| `hackathon/submission/forecast_sealed_20261128T200132Z.csv` (kept as .csv.gz; the hash is of the unpacked file) | 20261128T200132Z | 155,500 | 6,847 | `c14297e24dec6cbb68c0a19f686395619fb2e29e9f8ab88c3d42fd9f3d8ee7ad` |
| `hackathon/submission/forecast_sealed_20261128T215604Z.csv` (kept as .csv.gz; the hash is of the unpacked file) | 20261128T215604Z | 290,797 | 15,559 | `224281528fc8b96696f0c3a57517fdbda137552cf57aad6f130b4b288a31ae4b` |
| `hackathon/submission/forecast_sealed_20261128T230111Z.csv` (kept as .csv.gz; the hash is of the unpacked file) | 20261128T230111Z | 434,730 | 15,739 | `0ab2a0922bd11ed1ba396e1c9f6cd0c65b5c94cfc41a8f9ca2cc16136c34d04e` |
| `hackathon/submission/forecast_sealed_20261129T001619Z.csv` (kept as .csv.gz; the hash is of the unpacked file) | 20261129T001619Z | 492,240 | 26,665 | `699e56605c4807e36b8164631281539dad191e94b67a043f4ae9d2514fd6a325` |
| `hackathon/submission/forecast_sealed_20261129T002735Z.csv` | 20261129T002735Z | 485,805 | 33,100 | `b0eaec2d964eb28411e11ee364750d8756502675bb8809920daf2f2c8b692e2b` |
| `hackathon/submission/forecast_sealed_20261129T003241Z.csv` | 20261129T003241Z | 485,798 | 33,107 | `04228677266a1970e263663816b8f6b4db9870252cdeeb6cd91a6508732fba20` |

The last line is the latest forecast. Each file has its hash in a `.sha256` file beside it.

Some buyers print a mailbox inside their name. The rule here is organisations only, so e-mail patterns were cut out of the copies sealed earlier (4 strings in the copy of 20:00, 4 strings in the copy of 20:01, 9 strings in the copy of 21:56, 10 strings in the copy of 23:01; done 23:16 UTC): nothing else in a row was changed. For these files the table shows the hash as sealed; the hash of the file now on disk is in its `.sha256` file. The latest copy was written without them and its hash is of the file as it stands.

## What contradicts earlier claims

- **A card's hit rate is not the chance for a signal that is open today.** On the 31 Dec 2025 cut the plain card rates said 24% on average; 7% came. Earlier lists of this project that put the card's hit rate on open rows overstate them.
- **Three of this lane's own PROVEN cards did not hold the hand check.** Prior notices scored at CPV-class level (Finland 82%, TED 74%) count any call by the buyer in that class; read by hand, 12 and 8 of 20 hits were another purchase. The forecast now uses the same-object rule for both (Finland 36%, TED 43%). The contract-end card (32% against 21% on random days) falls to a lift of 1.36 against the window just before the signal, and 26 of 40 hits read by two lanes are the same purchase; its rows keep a number, multiplied by 26/40. Earlier lists and the first three sealed copies that put 60% and more on prior-notice rows overstate the chance of the announced purchase.
- **Caveat files written after this lane's last full build (23:38 UTC).** 68 more files were in the caveat directory at 00:31 UTC. 67 are for slice cards of lane w4-matrix (`mx-...`), which this forecast does not use. One touches a rule that carried a number: `w4pi-es-boe-statewater-approval` (7 rows), shown as PARTIAL by lane w4-permits-infra (caveat written after this lane's last full build) and, with the caveat's own count, not above its baseline: 15 of 45 followed against 3 of 30 in the same window before, lower end of the lift about 1.0. Its rows are now "watch, not scored".
- **Rules taken out by this lane's own test (00:25 UTC).** 6,435 rows that had carried 1,295 expected tenders are now "watch, not scored": `rs-plan-lines-2026` (3,892 rows); `rs-plan-lines-2026-construction` (733 rows); `rs-plan-lines` (591 rows); `w4-exhaust-jpkr-kr-orderplan-medlab-ahead` (453 rows); `w4-exhaust-jpkr-kr-orderplan-medical-ahead` (389 rows); `codes-bg-umis-ranking` (290 rows); `w4pi-es-boe-road-display-placsp` (48 rows); `w4pi-es-boe-road-display` (24 rows); `rs-plan-lines-it` (8 rows); `rs-plan-lines-medlab` (5 rows); `rs-plan-lines-energy` (1 rows); `rs-plan-lines-design` (1 rows). The rule: on the 31 Dec 2025 cut the forecast for the rule had 100 or more open signals, said 10% or more, and under a quarter of that came. The Serbian 2026 plan lines go with the Serbian 2025 list: they are late in their plan year now, as the 2025 lines were on the test day.
- **Earlier versions of this report (to 23:01 UTC) said the likelihoods hold when tested on the past. With the rules added since, that is true only on average and below 20%.** On the 31 Dec 2025 cut the forecast said 28% where 21% came (20 to 40% band), 49% where 36% came (40 to 60%) and 69% where 44% came (60% or more). The correction curve from the 30 Jun 2025 cut did not repair it (squared error 0.0567 with it, 0.0569 without). Plan lines still open at the end of their plan year are the largest part of the excess. Likelihoods above 40% in the forecast should be read as too high by ten to twenty-five points.

## Limits

- A row says a matching call is expected, measured on the rule's own join (same buyer and CPV class, same buyer and object, or the same identifier). It does not say the tender will be open to every supplier.
- The back-test counts tenders in the Signal Lab corpus (TED and the national lists that were loaded). A tender published only on a portal that is not in the corpus counts as not come, so the likelihoods are, if anything, low for below-threshold purchases.
- Values are what the signal states. Framework and dynamic purchasing system ceilings are large and are not what one tender will pay.
- Windows longer than what a signal has been watched for are cut to the watched length.
- Finnish tender dates (wave lead's note of 20:50 UTC). Hilma's index shows the correction date for a corrected call. This lane's own Finnish tender list (`corpus_extra/fi-hilma-calls-first-2021.jsonl`, 70,288 calls) was built on first-publication dates from the start (16,972 recovered behind a corrected notice), so its Finnish cards, likelihoods, pairs and bundles needed no change. The Finnish lists of other lanes still held later dates for some calls (w4sa-fi-hilma-calls-2021-firstpub: 439 of 69,893; fi-hilma-calls-2021: 439 of 56,946; w4-precursors-fi-hilma-calls: 0 of 96,737; w4frt-fi-no-calls: 439 of 132,882; w4-near-miss-fi-hilma-calls-2021-firstpub: 439 of 63,099); for the 10 scored signals that use them (law-fi-te2024, market-court-annulments-hilma, w4sa-fi-yle-indoor-air-damage-schools, w4sa-fi-yle-move-to-temporary, law-fi-ev-charging, w4sa-fi-yle-school-unusable, w4sa-fi-yle-building-unusable, frt-fi-mao-annul-all, fi-budget-lines-vehicles, w4sa-fi-temp-premises-then-works) the events were re-run here against the first-publication date before any likelihood was set.
- The live check read the top rows only (1,001 row ids, lists in `live_check.csv`). 39 of them (35 distinct calls) already had their call out and were taken out of the forecast as "out before registration"; they are not counted as hits. Among them: in 5 the call came on the signal's own day, in 3 the call is older than the signal, and in 5 the "signal" is itself a call notice, so those rules give no lead in these cases.
- Five pairs of top rows turned out to be one purchase under two row ids (the same notice reached through two signal files). Below the top rows such pairs were not searched for, so the row count overstates the number of distinct purchases somewhat.
- The forward sweep for tenders published after the first sealed copy (Hilma, SAM.gov, Find a Tender, Doffin, PNCP, KIMDIS) found no forward hit. 383 strict title matches from the UK list were not read by hand, so "none" holds for what was read; one near miss (a Norwegian airport operator's call on Doffin) was rejected because the object differs.

## Files

- `hackathon/explorer/data/forecast.json`: the forecast for the explorer (rows, views, calibration, came true, totals, signals, watch list, dropped rows).
- `hackathon/signals/proof/w4-forecast.csv`: the forecast for the Tender Watch agent (buyer, country, sector, object, expected_from, expected_to, likelihood, rule, signal_date, signal_url, backtest_hit_rate, backtest_n).
- `hackathon/signals/proof/w4-forecast-reliability.png`: reliability chart, 1920x1080.
- `hackathon/signals/proof/w4-forecast-pairs.csv`: the already-come-true pairs.
- `hackathon/submission/forecast_sealed_<UTC>.csv` and `.sha256`: sealed copies.
- Work files: `/bulk2/runs/prompthack-viran/work/w4-forecast/` (scripts in `scripts/`: engine.py, gate.py, calibrate.py, choose.py, build.py, screen.py, emit.py, bundles.py, chart.py, report.py; `calib.json`, `choice.json`, `rows_full.json`, `stats.json`, `live_check.csv`, `came_true.json`).
- Signal files and cards made by this lane: `hackathon/lab/signals/w4/w4f-*.json`, `hackathon/lab/cards/w4/w4f-*.json`.

