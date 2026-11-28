# Signal: first invoice from a procurement consultancy in open purchase-invoice data

Measured 28 Nov 2026 (about 40 min). Scripts: `hackathon/signals/proof/purchase-invoices/`. Data: `/bulk2/runs/prompthack-viran/work/purchase-invoices/`.

## Verdict
PARTIAL (lift 2.3x over baseline, low absolute rate). Real pairs exist with an exact link (the tender notice names the same consultancy that invoiced the buyer weeks before), median lead about 2 to 6 months. But the hit rate is low: 6 of 79 new consultant engagements (8%) were followed within a year by a TED notice naming that consultant. And for medtech the open invoice data misses the big hospital buyers (HUS, Fimlab, Tuomi).

## Rule
If a buyer starts paying a specialist procurement consultancy (PTCServices, Suomen Hankintajuristit, Dominus Hankinnat, Hankintakumppanit, Vaikuttavat Hankinnat, Hankintakulma) after at least 12 months without invoices from it, and pays at least EUR 2,000 in the first 90 days (expert-service accounts only, not training fees), expect a tender run by that consultancy within 2 to 7 months. Contact: the buyer's procurement unit, and the consultancy itself. It is named as the tender contact point (e.g. `@ptcs.fi`, `@hankintajuristit.fi`), so it is the one writing the specification.

## Sources
- **Finnish state, plus some cities, wellbeing counties and a university: Tutkihankintoja open data** (Hansel / Valtiokonttori). https://www.avoindata.fi/data/fi/dataset/tutkihankintoja-data , one file per year, e.g. 2023: https://avoindata.suomi.fi/data/dataset/ba96a638-67bf-4747-b084-c78ccfe052e9/resource/fdc83caf-bd53-40ec-82d9-3549562b9660/download/th_data_2023.csv . Fields: `lasku_id; tili; tiliointisumma; tositepvm; toimittaja_y_tunnus; toimittaja_nimi; hankintayksikko_tunnus; hankintayksikko; ylaorganisaatio; ...`. **Invoice (voucher) date = `tositepvm`, supplier business ID = `toimittaja_y_tunnus`.** Coverage: all state budget agencies since 2016 (not defence, police, border guard or the security police), Helsinki 2018 to Apr 2026, Vantaa 2016 to 2021, Pirkanmaa and Pohjois-Pohjanmaa wellbeing counties from 2023, Tampere University 2021, 2022 and 2025, Järvenpää, Forssa. 19.2m rows for 2019 to 2026 loaded. Some Helsinki and 2026 state rows carry a month-start date (e.g. 2026-03-01), so their day is not exact.
- **How we know it was public:** the dataset says it is updated monthly (weekly since 2020) and the 2026 file was last modified 2026-11-23 with rows up to 2026-11-23. **The first-publication date of each historical row was not checked** (no archive snapshot pulled). The defensible public date is the invoice date plus at most one update cycle (about 1 month). That cuts 1 month off the leads below.
- **Municipal ostolaskut on avoindata.fi:** 213 datasets (Oulu, Lappeenranta, Salo, Kaarina, Lieto, Naantali, ...), plus wellbeing counties Pohjois-Savo and Varsinais-Suomi (2023 to 2025). They follow the Kuntaliitto recommendation (date and Y-tunnus columns). Fields per file not checked; not used here.
- **Tenders:** TED full-text search (API, `FT~"ptcs.fi" AND buyer-country=FIN` and the same for 9 other consultant names and domains). It returned 2,099 Finnish notices that name one of the consultancies (cached in `work/purchase-invoices/tedft/`). Plus Viran's `notices.parquet` and `documents.parquet`.

## Measured numbers
- 2,099 TED notices from Finnish buyers (2016 to 2026) name one of the 6 consultancies in their text (contact email or name).
- 107 of them are from buyers covered by the invoice data. **96 (90%) had an invoice from the same consultancy to the same buyer before publication**, 7 only after, 11 none. So the link is real, but mostly from standing relationships (Helsinki, the foreign ministry and Migri pay the same consultancy every month).
- Forward test. 79 "engagement starts" (first expert-service invoice after 12 months or more with none, with at least 1 year of data before it and at least 1 year after). **6 (8%) were followed within 365 days by a TED notice naming that consultancy.** With EUR 2,000 or more in the first 90 days: 5 of 41 (12%). Without that: 1 of 38. Leads: 36, 47, 55, 56, 180, 201 days (median 56).
- This is a lower bound. National (Hilma-only) tenders below EU thresholds were not checked, nor tenders where the consultancy works without being named.
- **Baseline** (`baseline.py`): same buyers, calendar months 2020-01 to 2025-11. Share followed within 365 days by a TED notice naming any of the 6 consultancies (the consultancies' own contracts and legal-services awards excluded): **engagement-start months 11/79 = 13.9%, all other months 173/2,903 = 6.0%. Lift 2.3x**, small sample. Buyers with no consultant invoice at all were not used as a baseline: they never appear in consultant-named notices, by construction.
- Second twist (incumbent invoices stopping or rising): not tested.

## Cases
Link type for every row: **the tender text names the consultancy** (contact email or name) **and the same consultancy invoiced the same buyer** (exact supplier ID in the invoice data). The object of the invoice is not in the data, so "this invoice was for this tender" is inferred.

| # | Buyer | Signal date (first invoice of engagement) | Signal source | Tender date | Tender | Days | Note |
|---|---|---|---|---|---|---|---|
| 1 | Forssa (city) | 2023-05-09, PTCServices, first ever (data from 2021-12) | https://avoindata.suomi.fi/data/dataset/ba96a638-67bf-4747-b084-c78ccfe052e9/resource/fdc83caf-bd53-40ec-82d9-3549562b9660/download/th_data_2023.csv | 2023-07-03 | https://ted.europa.eu/en/notice/-/detail/399036-2023 (occupational health services) | 55 | |
| 2 | Valtiontalouden tarkastusvirasto | 2025-02-21, Suomen Hankintajuristit, previous invoice 2023-12-14 | https://avoindata.suomi.fi/data/dataset/ba96a638-67bf-4747-b084-c78ccfe052e9/resource/0609c9b6-6d5a-4a4f-a922-a38800083faf/download/th_data_2025.csv | 2025-04-18 | https://ted.europa.eu/en/notice/-/detail/257759-2025 (translation) | 56 | |
| 3 | Valtiontalouden tarkastusvirasto | 2022-01-13, Suomen Hankintajuristit, first ever (data from 2019) | https://avoindata.suomi.fi/data/dataset/ba96a638-67bf-4747-b084-c78ccfe052e9/resource/2a2e861b-f7a8-4a12-9d87-df66e8f06df9/download/th_data_2022.csv | 2022-02-18 PIN; 2022-10-28 CN | https://ted.europa.eu/en/notice/-/detail/88855-2022 ; https://ted.europa.eu/en/notice/-/detail/594573-2022 | 36 / 288 | IT systems |
| 4 | Opetus- ja kulttuuriministeriö | 2021-12-31, PTCServices, previous 2020-09-09 | th_data_2021.csv (same dataset) | 2022-02-16 | https://ted.europa.eu/en/notice/-/detail/84057-2022 (printed books) | 47 | |
| 5 | Vantaa | 2021-02-08, PTCServices, previous 2019-12-30 | th_data_2021.csv | 2021-08-13 | https://ted.europa.eu/en/notice/-/detail/412996-2021 (consulting) | 186 | |
| 6 | Maahanmuuttovirasto | 2020-01-01, PTCServices, first expert-service invoice (training fees from 2019-09) | th_data_2020.csv | 2020-07-20 | https://ted.europa.eu/en/notice/-/detail/339521-2020 (translation) | 201 | |
| 7 | Helsinki | 2024-12-01, Dominus Hankinnat, previous 2023-07-01 | th_data_2024.csv | 2025-05-30 (PIN/RFI) | https://ted.europa.eu/en/notice/-/detail/346911-2025 (Pihlajasaari water transport) | 180 | The call 726241-2025 (2025-11-03) names Suomen Hankintajuristit, not Dominus |
| 8 | Oikeusrekisterikeskus | 2019-07-08, PTCServices | th_data_2019.csv | 2020-05-20 | https://ted.europa.eu/en/notice/-/detail/234776-2020 (monitoring system) | 317 | Only 6 months of data before, so weak |
| 9 | Tampere University (lab instrument) | Suomen Hankintajuristit on a standing engagement since 2022-02-15; invoices of EUR 6,325 (2025-12-01) and 2,769 (2025-12-23) | https://avoindata.suomi.fi/data/dataset/ba96a638-67bf-4747-b084-c78ccfe052e9/resource/0609c9b6-6d5a-4a4f-a922-a38800083faf/download/th_data_2025.csv | 2026-06-18 | https://ted.europa.eu/en/notice/-/detail/420958-2026 (anechoic RF chamber; contact @hankintajuristit.fi) | 177 from the last invoice | Inferred: not a first invoice |

Full lists: `pairs.csv` (107 notice and consultant rows with the invoice history before each), `episodes.csv` (90 engagement starts, followed or not).

Medtech and lab cases in Viran's dataset where the consultancy is the named contact (no invoice data for these buyers, so they show who to watch, not proof): HUS Video-EEG https://ted.europa.eu/en/notice/-/detail/362382-2026 (Hankintajuristit); HUS stool-capsule machine https://ted.europa.eu/en/notice/-/detail/233838-2026 (PTCServices); Fimlab laboratory automation, Hilma 2024-10-15, `hilma:FI:15396_20241015` (PTCServices); Solar Foods laboratory equipment, Hilma 2023-05-19 (PTCServices); HUS nucleic-acid tests, 2020 modification (PTCServices).

## Open predictions
New engagements since 2025-06 with no TED notice naming the consultancy yet. Expected window: 2 to 7 months after the signal date, so most short-lead ones are already late.
- Väylävirasto: Dominus Hankinnat, first ever invoice 2025-12-31, EUR 7,588 in 90 days. Award notice https://ted.europa.eu/en/notice/-/detail/813666-2025 (2025-12-08) shows it just hired a procurement consultant. A Dominus-run tender is expected by about mid-2026; none found on TED yet.
- Valtiovarainministeriö: Hankintakulma, first ever invoice 2025-12-31, EUR 8,500.
- Museovirasto: Suomen Hankintajuristit, first ever 2025-06-16, EUR 13,840 in 90 days.
- Digi- ja väestötietovirasto: PTCServices, new 2025-08-12, EUR 8,798.
- Pohjois-Pohjanmaan hyvinvointialue (hospital district buyer): PTCServices invoices jumped to EUR 24,700 on 2025-11-20 and 7,443 on 2025-12-29, after years of under EUR 3,000 a month. That is a spike on a standing relationship, not a first invoice; a PTCS-run tender is expected around Q1 to Q2 2026. Not checked whether one appeared on Hilma.
- Others with under EUR 2,000 (KKV, Valtori, Tilastokeskus, SYKE, Pelastusopisto, VM PTCS) are likely training or one-off advice, so low confidence.

## Other countries
- UK: council spend over GBP 500 (Local Government Transparency Code) and central government over GBP 25k files carry payment date and supplier name, sometimes a company number (not checked today).
- Estonia, Slovakia (CRZ contract register) and Czechia (registr smluv) publish contracts rather than invoices; consultancy contracts are visible there (not checked).
- Sweden: some regions publish invoice data (not checked).
- Same method anywhere a consultancy is named as tender contact: TED full text by domain works EU-wide.

## Limits
- Invoice data covers state agencies well but only 7 non-state bodies. The big medtech buyers (HUS, Tuomi Logistiikka, most wellbeing counties) are missing.
- The invoice row has no description, so the object is inferred.
- The per-row public date has not been verified (allow about 1 month of lag).
- National tenders below EU thresholds (Hilma) were not checked, so the rate is a lower bound.
- No baseline yet.
- Buyer matching from invoice-data unit names to TED buyer names is by name regex (`pair.py` ALIASES).
- Many big buyers keep consultants on retainer, so "first invoice" fires rarely there.

## How to rerun
```
# 1. download yearly files (URLs from https://www.avoindata.fi/data/api/3/action/package_show?id=tutkihankintoja-data) to /bulk2/runs/prompthack-viran/work/purchase-invoices/th/
PY=/bulk2/runs/prompthack-viran/venv/bin/python; S=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/purchase-invoices
$PY -I $S/load.py            # CSVs -> th.parquet
$PY -I $S/fetch_ted_ft.py    # TED full-text search per consultancy (cached, 2.5 s spacing)
$PY -I $S/pair.py            # pairs.csv, episodes.csv
$PY -I $S/forward.py         # rates and open predictions
$PY -I $S/baseline.py        # lift vs other months
```
