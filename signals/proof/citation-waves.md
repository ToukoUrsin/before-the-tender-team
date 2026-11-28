# Citation waves: dated external deadlines that tenders cite

Researcher: citation-waves. Measured 2026-11-28 on the TED search API and Viran's dataset. Everything not marked "not checked" was checked today.

## Verdict

PARTIAL. Vendor end-of-support dates work as a dated, explainable trigger (SAP ECC 2027: 30 buyers cite it, all before the date, median 839 days ahead), but the installed-base forward list converts poorly on TED (6%), and network shutdowns and statute numbers are too thin or too generic in TED text to stand alone.

## Rule

1. A vendor or operator publishes an end date for a product (SAP ECC mainstream maintenance ends 2027-12-31; Windows 10 support ended 2025-10-14; Drupal 7 ended 2025-01-05; a 2G/3G network closes). Every public buyer whose own earlier notices show that it runs the product must replace or migrate before the date. Expect its tender between 2 years and 3 months before the date, and expect it to cite the date as the reason.
2. Discovery: search tender text for phrases like "support ends / Wartung endet / tuki päättyy / släcks + a date". Each named product that comes back from several buyers is a new trigger. Then list who runs it and has not tendered yet.

Whom to contact: the buyer's IT or ERP owner (CIO, head of finance systems) for software triggers. For medical-grade PCs and instruments running Windows 10 (LMU case), contact the hospital's medical-technology department. For 2G/3G, contact whoever runs telecare / safety phones (municipal elderly care) and lift and telemetry owners.

## Sources (exact, with how the date is known)

| Trigger | Announcement (how dated) | Effect date |
|---|---|---|
| SAP Business Suite 7 / ECC | https://news.sap.com/2020/02/sap-s4hana-maintenance-2040-clarity-choice-sap-business-suite-7/, dated 4 Feb 2020 on the page, checked today: "mainstream maintenance ... until the end of 2027", optional extended maintenance to end of 2030 | 2027-12-31 (2030 extended) |
| Drupal 7 | https://www.drupal.org/psa-2023-06-07, dated 2023-06-07 on the page, checked today: "Drupal 7 will reach its end of life on January 5, 2025" | 2025-01-05 |
| Windows 10 | https://learn.microsoft.com/en-us/lifecycle/products/windows-10-home-and-pro; date the end date first appeared: not checked (it followed Microsoft's 10-year policy from the 2015 launch) | 2025-10-14 |
| DNA (FI) 3G | https://www.sttinfo.fi/tiedote/69916236/dna-aloittaa-3g-verkkonsa-sulkemisen-vaiheittain-vuonna-2023?publisherId=1881, release dated 19.8.2021 09:30, checked today: "DNA aloittaa 3G-verkkonsa sulkemisen vuoden 2023 aikana" | during 2023 (phased) |
| Elisa (FI) 3G | announced March 2020 per search snippet (computerweekly 252479963 returned 403): not checked | 2023 |
| Swedish 2G/3G | PTS page dated 2026-05-18 (https://pts.se/en/news-and-press-releases/controlled-shutdown-of-2g-and-3g-networks/): Tele2 and Telenor shut 2G and 3G during 2025, Telia and Tre shut 3G; "Telia ... will maintain its 2G network until the end of 2027". Original operator announcement dates: not checked | 2025; Telia 2G end of 2027 |
| EU F-gas Regulation 2024/573 (SF6 switchgear bans) | regulation dated 7 Feb 2024 (quoted in the Polish notices); OJ publication date and the ban dates per voltage class: not checked today | phased from 2026 (not checked) |

Tender side: TED search API `POST https://api.ted.europa.eu/v3/notices/search`, full-text field `FT`, fields publication-number, publication-date, notice-type, buyer-name, buyer-country, notice-title, description-proc/lot, additional-information-lot. Publication date is TED's own. A notice counts only when a local regex finds the trigger AND a reason word in the notice text (see `stats.py`).

## Measured numbers

The FT search hits first, then the notices whose text gives the trigger as the reason (after the regex filter), then unique buyers:

| Trigger | FT hits | Citing notices | Buyers | Buyers before effect | Median days before effect | Median days after announcement | Countries |
|---|---|---|---|---|---|---|---|
| SAP ECC 2027 | 326 (S/4HANA or SAP ECC) | 60 | 30 | 30 | 839 | 2048 | DEU 24, BEL 2, CHE 1, CZE 1, ROU 1, ESP 1 |
| Drupal 7 EOL | 72 | 7 | 4 | 4 | 403.5 | 174.5 | BE, DE, NO, ES |
| Windows 10 EoS | 1,666 (2023 on) | 8 | 4 | 3 | 93.5 | n/a | DE 3, AT 1 |
| 2G/3G shutdown | 597 (3G AND 2G) | 2 | 1 (Uppsala) | 1 | 756 | not pinned | SE |
| F-gas 2024/573 | 235 | 146 | 22 | 13 (vs 2026-01-01) | 71.5 | 609.5 | DEU 6, POL 5, FRA 2, BGR 2, BEL 1, SVK 1, AUT 1, DNK 1, ITA 1, HUN 1, FIN 1 |
| VMware licence (Broadcom) | 32 | 21 | ~12 | n/a | n/a | n/a | HU, NO, MT, IE, BE, PL, CH, DE |
| IVDR 2017/746 | 330 | 7 | | | | | compliance wording only |
| Accessibility Act 2019/882 | 2,258 FT hits (token noise) | 15 | | | | | compliance wording only |
| NIS2 | 70 | 35 | | | | | compliance wording only |
| Clean vehicles 740/2021 | 399 | 36 with text (32 FI, 4 HU false hits) | | | | | compliance wording only |
| Mercury 2017/852 | 17 | 6 | 1 | | | | lab-test list, not a trigger |
| PFAS foam, Virve/Rakel, PSTN, copper (FR), MS server versions | 0 / 0 / query error / 6 (0 citing) / 0 | | | | | | FT returned nothing usable (see Limits) |

SAP ECC 2027, first citing notice per buyer, by half-year: {"2023H2":1,"2024H1":4,"2024H2":4,"2025H1":4,"2025H2":6,"2026H1":6,"2026H2":5}. The wave is still growing 23 months before the date. 8 of the 30 buyers are university hospitals or universities.

**Backtest (rate) for SAP.** Installed base: 275 buyers whose TED notice before 2024 matches "SAP ERP" in full text. Only 17 of them (6%) published an S/4HANA or ECC notice on TED by 2026-11-28, median 1,707 days after their first SAP ERP notice. The other way round, 19 of the 99 buyers with an S/4HANA notice since 2024 had an earlier SAP ERP notice. So most migrations do not show up on TED as a fresh call (they go through frameworks, existing partners or below the threshold), and buyer names are matched crudely. Confidence for any single buyer on the forward list is low.

**Viran's dataset (55,393 documents, `docs_scan.py`).** True trigger-as-reason citations are rare: MH Teplárenský holding (SK, 2026-10-11): "podpora produktov SAP ERP ECC ... končí v roku 2027"; Sveriges geologiska undersökning (2026-09-10): "2G eller 3G är inte tillåten, eftersom dessa nät successivt avvecklas"; Orkney Islands Council lift works (2026-07-01): "planned 2G and 3G switch off"; Fiskeridirektoratet (NO, 2025-06-11): Fortigate firewalls "end-of-life i løpet av 2025". Most regex hits (248 "end of life", 120 MDR/IVDR, 312 NIS2) are boilerplate.

## Cases

Every pair: the signal is a dated public vendor or operator page, and the tender text cites the deadline.

| Trigger | Signal date | Signal URL | Buyer and object | Tender date | Tender URL | Days | Link type |
|---|---|---|---|---|---|---|---|
| SAP ECC end of mainstream maintenance (2027-12-31) | 2020-02-04 | https://news.sap.com/2020/02/sap-s4hana-maintenance-2040-clarity-choice-sap-business-suite-7/ | Universitätsklinikum Köln | 2023-11-22 | https://ted.europa.eu/en/notice/-/detail/710966-2023 | 1387 | tender text names the signal |
| SAP ECC 2027 | 2020-02-04 | https://news.sap.com/2020/02/sap-s4hana-maintenance-2040-clarity-choice-sap-business-suite-7/ | Berliner Bäder-Betriebe ("Support ... SAP ECC 6.0 endet ... Jahresende 2027") | 2024-03-21 | https://ted.europa.eu/en/notice/-/detail/171551-2024 | 1507 | tender text names the signal |
| SAP ECC 2027 | 2020-02-04 | https://news.sap.com/2020/02/sap-s4hana-maintenance-2040-clarity-choice-sap-business-suite-7/ | LMU Klinikum ("SAP die Wartung dieser Systeme bis 2027 ... einstellt"), VEAT | 2024-07-08 | https://ted.europa.eu/en/notice/-/detail/405209-2024 | 1616 | tender text names the signal |
| SAP ECC 2027 | 2020-02-04 | https://news.sap.com/2020/02/sap-s4hana-maintenance-2040-clarity-choice-sap-business-suite-7/ | Universitätsklinikum Heidelberg ("Wartungsende der SAP Business Suite 7") | 2024-09-25 | https://ted.europa.eu/en/notice/-/detail/576687-2024 | 1695 | tender text names the signal |
| SAP ECC 2027 | 2020-02-04 | https://news.sap.com/2020/02/sap-s4hana-maintenance-2040-clarity-choice-sap-business-suite-7/ | Landkreis Darmstadt-Dieburg ("Standardwartung von SAP ERP 6.0 (SAP ECC) endet zum 31.12.2027"), PIN then award | 2025-06-30 | https://ted.europa.eu/en/notice/-/detail/419481-2025 | 1973 | tender text names the signal |
| SAP ECC 2027 | 2020-02-04 | https://news.sap.com/2020/02/sap-s4hana-maintenance-2040-clarity-choice-sap-business-suite-7/ | Medizinische Universität Lausitz - Carl Thiem ("Ende der Wartungsvereinbarung für das ECC-System zum 31. Dezember 2027"), VEAT | 2025-12-15 | https://ted.europa.eu/en/notice/-/detail/828960-2025 | 2141 | tender text names the signal |
| SAP ECC 2027 | 2020-02-04 | https://news.sap.com/2020/02/sap-s4hana-maintenance-2040-clarity-choice-sap-business-suite-7/ | Universitätsklinikum des Saarlandes, S/4HANA transformation | 2026-06-11 | https://ted.europa.eu/en/notice/-/detail/401803-2026 | 2319 | tender text names the signal |
| Drupal 7 end of life (2025-01-05) | 2023-06-07 | https://www.drupal.org/psa-2023-06-07 | BKK Pfalz website relaunch ("auslaufenden Support von Drupal 7"), award notice | 2023-10-27 | https://ted.europa.eu/en/notice/-/detail/657837-2023 | 142 | tender text names the signal |
| Drupal 7 EOL | 2023-06-07 | https://www.drupal.org/psa-2023-06-07 | Universitetet i Bergen, Drupal 7 to 10 migration | 2023-10-31 | https://ted.europa.eu/en/notice/-/detail/665674-2023 | 146 | tender text names the signal |
| Drupal 7 EOL | 2023-06-07 | https://www.drupal.org/psa-2023-06-07 | VREG ("ondersteuning voor Drupal 7 stopt op 5 januari 2025"), PIN 791793-2023 of 2023-12-27, call | 2024-01-29 | https://ted.europa.eu/en/notice/-/detail/57634-2024 | 236 | tender text names the signal |
| Windows 10 end of support (2025-10-14) | not checked | https://learn.microsoft.com/en-us/lifecycle/products/windows-10-home-and-pro | LMU Klinikum, 130 medical-grade PCs ("Support-Ende für Windows 10 am 14. Oktober 2025 ... KRITIS"), VEAT | 2025-01-27 | https://ted.europa.eu/en/notice/-/detail/55277-2025 | n/a | tender text names the signal |
| Windows 10 EoS | not checked | https://learn.microsoft.com/en-us/lifecycle/products/windows-10-home-and-pro | Kreis Pinneberg notebooks and PCs ("Supportende im Oktober 2025 (Supportende Windows 10)") | 2025-07-02 | https://ted.europa.eu/en/notice/-/detail/427566-2025 | n/a | tender text names the signal |
| Windows 10 EoS | not checked | https://learn.microsoft.com/en-us/lifecycle/products/windows-10-home-and-pro | Austro Control ("Windows 10, welches mit Oktober 2025 den Support verliert"), VEAT | 2025-11-11 | https://ted.europa.eu/en/notice/-/detail/745764-2025 | n/a | tender text names the signal |
| DNA 3G shutdown during 2023 | 2021-08-19 | https://www.sttinfo.fi/tiedote/69916236/dna-aloittaa-3g-verkkonsa-sulkemisen-vaiheittain-vuonna-2023?publisherId=1881 | Oulun kaupunki, replacing 3G-only bus tablets, VEAT (text from catalogue, not re-read today; Oulu operator not known, so link to DNA is inferred) | 2023-01-27 | https://ted.europa.eu/en/notice/-/detail/52058-2023 | 526 | tender text names the signal (operator link inferred) |
| Swedish 2G/3G shutdown 2025 (operator announcement date not pinned) | not checked | https://pts.se/en/news-and-press-releases/controlled-shutdown-of-2g-and-3g-networks/ | Uppsala kommun safety phones ("Då 2G och 3G nätet kommer att släckas 2025") | 2023-12-06 | https://ted.europa.eu/en/notice/-/detail/741062-2023 | n/a | tender text names the signal |

All 30 SAP ECC 2027 buyers (first citing notice; days = before 2027-12-31):

| Date | Buyer | Country | Type | Notice | Days before effect |
|---|---|---|---|---|---|
| 2023-11-22 | Universitätsklinikum Köln AöR | DEU | cn-standard | https://ted.europa.eu/en/notice/-/detail/710966-2023 | 1500 |
| 2024-01-25 | Land Hessen, vertreten durch die Hessische Zentrale für Date | DEU | cn-standard | https://ted.europa.eu/en/notice/-/detail/50928-2024 | 1436 |
| 2024-02-05 | DFS Deutsche Flugsicherung GmbH | DEU | cn-standard | https://ted.europa.eu/en/notice/-/detail/75753-2024 | 1425 |
| 2024-03-12 | SCK CEN Stichting van Openbaar Nut | BEL | cn-standard | https://ted.europa.eu/en/notice/-/detail/150483-2024 | 1389 |
| 2024-03-21 | Berliner Bäder-Betriebe AöR | DEU | cn-standard | https://ted.europa.eu/en/notice/-/detail/171551-2024 | 1380 |
| 2024-07-08 | LMU Klinikum (Klinikum der Universität München) | DEU | veat | https://ted.europa.eu/en/notice/-/detail/405209-2024 | 1271 |
| 2024-09-25 | Universitätsklinikum Heidelberg | DEU | cn-standard | https://ted.europa.eu/en/notice/-/detail/576687-2024 | 1192 |
| 2024-10-28 | Schweiz Tourismus | CHE | cn-standard | https://ted.europa.eu/en/notice/-/detail/654167-2024 | 1159 |
| 2024-11-15 | Berliner Verkehrsbetriebe, Bereich Einkauf/Materialwirtschaf | DEU | veat | https://ted.europa.eu/en/notice/-/detail/698235-2024 | 1141 |
| 2025-03-31 | Stadtwerke Augsburg Holding GmbH Methoden- und Projekteinkau | DEU | cn-standard | https://ted.europa.eu/en/notice/-/detail/204124-2025 | 1005 |
| 2025-06-02 | NEW AG für NEW Netz GmbH | DEU | cn-standard | https://ted.europa.eu/en/notice/-/detail/353486-2025 | 942 |
| 2025-06-05 | VŠEOBECNÁ ZDRAVOTNÍ POJIŠŤOVNA ČESKÉ REPUBLIKY | CZE | cn-standard | https://ted.europa.eu/en/notice/-/detail/365075-2025 | 939 |
| 2025-06-30 | Zentrale Auftragsvergabestelle-Kreisausschuss des Landkreise | DEU | pin-only | https://ted.europa.eu/en/notice/-/detail/419481-2025 | 914 |
| 2025-07-28 | Kreisausschuss des Landkreises Darmstadt-Dieburg für den Fac | DEU | can-standard | https://ted.europa.eu/en/notice/-/detail/489985-2025 | 886 |
| 2025-08-07 | Stuttgarter Straßenbahnen AG | DEU | cn-standard | https://ted.europa.eu/en/notice/-/detail/516614-2025 | 876 |
| 2025-10-20 | Universität zu Köln | DEU | veat | https://ted.europa.eu/en/notice/-/detail/687138-2025 | 802 |
| 2025-10-28 | Water-Link | BEL | cn-standard | https://ted.europa.eu/en/notice/-/detail/709947-2025 | 794 |
| 2025-12-15 | Medizinische Universität Lausitz - Carl Thiem | DEU | veat | https://ted.europa.eu/en/notice/-/detail/828960-2025 | 746 |
| 2025-12-17 | Thüringer Aufbaubank AöR | DEU | can-standard | https://ted.europa.eu/en/notice/-/detail/836799-2025 | 744 |
| 2026-02-16 | Universität Bielefeld | DEU | cn-standard | https://ted.europa.eu/en/notice/-/detail/109225-2026 | 683 |
| 2026-04-13 | Humboldt-Universität zu Berlin | DEU | veat | https://ted.europa.eu/en/notice/-/detail/249250-2026 | 627 |
| 2026-04-13 | BGZ Gesellschaft für Zwischenlagerung mbH | DEU | can-modif | https://ted.europa.eu/en/notice/-/detail/250115-2026 | 627 |
| 2026-04-21 | AOK-Bundesverband eGbR - Arbeitsgemeinschaft von Körperschaf | DEU | pin-only | https://ted.europa.eu/en/notice/-/detail/271703-2026 | 619 |
| 2026-06-08 | RETELE ELECTRICE ROMANIA S.A. | ROU | cn-standard | https://ted.europa.eu/en/notice/-/detail/391262-2026 | 571 |
| 2026-06-11 | Universitätsklinikum des Saarlandes | DEU | cn-standard | https://ted.europa.eu/en/notice/-/detail/401803-2026 | 568 |
| 2026-07-03 | Berliner Stadtreinigungsbetriebe AöR | DEU | cn-standard | https://ted.europa.eu/en/notice/-/detail/460202-2026 | 546 |
| 2026-08-06 | AWB Abfallwirtschaftsbetriebe Köln GmbH Einkauf | DEU | cn-standard | https://ted.europa.eu/en/notice/-/detail/544587-2026 | 512 |
| 2026-10-09 | Landeshauptstadt Hannover | DEU | can-standard | https://ted.europa.eu/en/notice/-/detail/697569-2026 | 448 |
| 2026-10-30 | CONSEJERÍA DE PRESIDENCIA, RETO DEMOGRÁFICO, IGUALDAD Y TURI | ESP | pin-rtl | https://ted.europa.eu/en/notice/-/detail/753402-2026 | 427 |
| 2026-11-12 | Wirtschaftsbetrieb Ludwigshafen (WBL) | DEU | cn-standard | https://ted.europa.eu/en/notice/-/detail/788444-2026 | 414 |

F-gas 2024/573 citing buyers (mostly SF6-free switchgear at grid operators; a few chiller and building jobs at universities): 2024-03-18 Elia Asset (BEL) https://ted.europa.eu/en/notice/-/detail/161098-2024; 2024-05-10 ENERGA-OPERATOR S.A. (POL) https://ted.europa.eu/en/notice/-/detail/275404-2024; 2024-06-14 Stromnetz Berlin GmbH (DEU) https://ted.europa.eu/en/notice/-/detail/354023-2024; 2024-08-12 Erlanger Stadtwerke AG (DEU) https://ted.europa.eu/en/notice/-/detail/482854-2024; 2025-03-13 EAM GmbH & Co KG (DEU) https://ted.europa.eu/en/notice/-/detail/162455-2025; 2025-03-14 Enedis SA (FRA) https://ted.europa.eu/en/notice/-/detail/165966-2025; 2025-04-24 Západoslovenská distribučná, a.s. (SVK) https://ted.europa.eu/en/notice/-/detail/264817-2025; 2025-06-16 Netz Niederösterreich GmbH (AUT) https://ted.europa.eu/en/notice/-/detail/384907-2025; 2025-06-25 Miljøstyrelsen (DNK) https://ted.europa.eu/en/notice/-/detail/410843-2025; 2025-09-01 50Hertz Transmission GmbH (DEU) https://ted.europa.eu/en/notice/-/detail/567635-2025; 2025-09-30 BEW Berliner Energie und Wärme GmbH (DEU) https://ted.europa.eu/en/notice/-/detail/636959-2025; 2025-11-12 Polskie Sieci Elektroenergetyczne Spółka Akcyjna (POL) https://ted.europa.eu/en/notice/-/detail/750794-2025; 2025-11-17 réséda (FRA) https://ted.europa.eu/en/notice/-/detail/761678-2025; 2026-02-20 Електроразпределение Юг ЕАД (BGR) https://ted.europa.eu/en/notice/-/detail/121610-2026; 2026-02-24 IREN S.p.A. in nome e per conto di IRETI S.p.A. (ITA) https://ted.europa.eu/en/notice/-/detail/130101-2026; 2026-04-22 Semmelweis Egyetem (HUN) https://ted.europa.eu/en/notice/-/detail/273716-2026; 2026-04-27 POLITECHNIKA WARSZAWSKA (POL) https://ted.europa.eu/en/notice/-/detail/284180-2026; 2026-06-08 АГЕНЦИЯ "МИТНИЦИ" (BGR) https://ted.europa.eu/en/notice/-/detail/390932-2026; 2026-07-24 PGE Energetyka Kolejowa Operator sp. z o. o. (POL) https://ted.europa.eu/en/notice/-/detail/512633-2026; 2026-10-13 Turku Energia Sähköverkot Oy (FIN) https://ted.europa.eu/en/notice/-/detail/705710-2026; 2026-11-02 Uniwersytet Śląski w Katowicach (POL) https://ted.europa.eu/en/notice/-/detail/756743-2026; 2026-11-06 WSW Energie & Wasser AG (DEU) https://ted.europa.eu/en/notice/-/detail/775070-2026

## Open predictions

1. **SAP ECC 2027, market consultation published, no call yet** (short lead, months). Note that Viran already has PINs.
   - Universitätsklinikum Köln, PIN "Markterkundung SAP S4HANA RISE" 2026-07-07, https://ted.europa.eu/en/notice/-/detail/465440-2026
   - Universitätsklinikum Essen, PIN "SAP Rise with SAP Private Cloud" 2026-10-01, https://ted.europa.eu/en/notice/-/detail/676854-2026
   - Consejería de Presidencia (ES), PIN 2026-10-30, https://ted.europa.eu/en/notice/-/detail/753402-2026
   - Window: call or VEAT before 2027-12-31.
2. **SAP ERP installed base with no S/4HANA notice on TED** (68 buyers, `forward_sap.json`; window to 2027-12-31, or 2030 with extended maintenance; backtest conversion 6%, so low confidence). Health and research buyers:

| Buyer | Country | Last SAP ERP notice | Notice | Title |
|---|---|---|---|---|
| Academisch Ziekenhuis Maastricht | NLD | 2026-01-02 | https://ted.europa.eu/en/notice/-/detail/879-2026 | Netherlands – IT services: consulting, software development, Internet  |
| Technische Universität Darmstadt | DEU | 2025-10-16 | https://ted.europa.eu/en/notice/-/detail/679541-2025 | Germany – Software-related services – IMMO4TU |
| Universität Siegen | DEU | 2025-08-25 | https://ted.europa.eu/en/notice/-/detail/553478-2025 | Germany – Software-related services – SAP |
| Medizinische Hochschule Hannover | DEU | 2025-06-05 | https://ted.europa.eu/en/notice/-/detail/362761-2025 | Germany – Financial analysis and accounting software package – MHH - S |
| Charité - Universitätsmedizin Berlin | DEU | 2025-01-23 | https://ted.europa.eu/en/notice/-/detail/49459-2025 | Germany – Business and management consultancy services – Projektcontro |
| Krankenhaus Bethanien gGmbH | DEU | 2024-11-06 | https://ted.europa.eu/en/notice/-/detail/675046-2024 | Germany – Software package and information systems – KIS Umstellung Lo |
| Klinikum Osnabrück GmbH | DEU | 2024-08-27 | https://ted.europa.eu/en/notice/-/detail/513057-2024 | Germany – Accounting review services – Kontenanalyse im Bereich Finanz |
| Universitätsspital Zürich | CHE | 2024-01-31 | https://ted.europa.eu/en/notice/-/detail/64507-2024 | Switzerland – Software integration consultancy services – Implementier |
| Universitätsklinikum Halle (Saale (AöR) - Kaufmännische Direktion | DEU | 2023-11-03 | https://ted.europa.eu/en/notice/-/detail/672039-2023 | Germany – Time accounting or human resources software package – Bescha |

3. **Telia Sweden 2G closes end of 2027** (PTS, checked). Municipal telecare, lift phones and telemetry still on 2G must be replaced during 2027. Buyer list not built (PTS kommunenkät 2025 PDF exists, not read).
4. **Windows Server 2016 (2027-01-12), SQL Server 2016 (2026-07-14), Exchange 2016/2019 (2025-10-14)**: dates from the catalogue, not checked today; TED query failed (0 hits), so not measured.

## Other countries

- The vendor dates are global (SAP, Microsoft, Drupal). The citing behaviour is strongest in Germany (24 of 30 SAP buyers), because German KRITIS buyers and VEAT justifications must give a reason.
- National portals with full text would add the same pattern: Hilma (FI), Doffin (NO), Mercell/e-Avrop (SE), service.bund.de (DE), SAM.gov (US, "end of life" justifications in sole-source J&As), Japan's 調達ポータル (p-portal.go.jp). None checked today.
- Telecom shutdowns differ by country: FI 3G 2023-24 (done), SE 2025 plus Telia 2G end-2027, DE 3G 2021, NL KPN 3G 2022; FR copper switch-off by 2030 and UK PSTN switch-off are from memory, not checked.

## Limits

- TED full text: for pre-eForms notices (roughly before late 2023) the description fields come back empty, so the local reason filter only sees 2023 onward. Older waves (FI 3G 2023, DE 3G 2021, 740/2021 in 2021-22) are undercounted.
- TED `FT` behaves oddly: hyphenated or long OR'd phrase lists often return 0 ("3G network" OR "2G network" = 0; the Windows/SQL Server OR list = 0; PFAS-foam list = 0). Single phrases and AND of plain tokens work.
- Statute numbers (740/2021, NIS2, 2019/882, IVDR) appear as compliance boilerplate inside tenders that would have happened anyway. Killed as a lead-time signal.
- Lead times are long (median 839 days for SAP), so the trigger says *who must buy* rather than *when*. Timing needs a second signal (PIN, market consultation, budget).
- Buyer de-duplication is by exact name, so one buyer under two names (Darmstadt-Dieburg) counts twice.
- The API is shared and rate-limited; one call took 10 minutes of 429 back-off.

## How to rerun

```
cd /tmp   # never run inside the download dir
P=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/citation-waves
python3 -I $P/fetch_all.py            # queries in $P/queries.json -> /bulk2/runs/prompthack-viran/work/citation-waves/ted_cache/*.jsonl (cached)
python3 -I $P/fetch.py test_cvd 'FT ~ "740/2021"'
python3 -I $P/fetch.py sap_erp 'FT ~ ("SAP ERP") AND publication-date >= 20190101'
python3 -I $P/analyze.py s4hana '<regex>' 40   # citing notices per trigger
python3 -I $P/stats.py                # per-trigger buyers, lead times -> stats.json
python3 -I $P/backtest_sap.py         # installed base -> S/4 conversion rate
python3 -I $P/forward_sap.py          # open SAP list -> forward_sap.json
/bulk2/runs/prompthack-viran/venv/bin/python -I $P/docs_scan.py   # Viran documents -> docs_scan.json (~2 min)
```
