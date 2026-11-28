# Poland: EU-fund project numbers in tenders, traced to the dated list that published them

Researcher run, 28 Nov 2026 (about 12:40 to 13:05 EET). Everything below was measured today unless marked "not checked".

## Verdict

**PROVEN for the backward test (180 exact-identifier pairs plus 83 cardiology-hospital pairs). PARTIAL as a live watchlist:** most numbered lists we found are from 2023 to early 2026, and the KPO (recovery plan) part, which holds the hospital money, is winding down.

## Rule

1. When a Polish funding body publishes a list of projects selected for funding (a "lista projektów wybranych do dofinansowania" or "lista przedsięwzięć rekomendowanych do objęcia wsparciem"), each number on it of the form `PROG.PP.MM-XX.NN-NNNN/YY` is a coming purchase. The applicant named on the row is the future buyer. Its first tender is expected a median 7 months later (4 months for hospital equipment) and quotes the same number.
2. Four digits before the slash mean a project (`FENG.02.04-IP.04-0005/24`). Three digits mean a call (nabór, `KPOD.07.02-IP.10-001/25`) and are not a project signal. A tender that quotes only a call number can still be tied to a list by the applicant's name; we did this for the KPO cardiology lists.

Contact: the applicant on the list (hospital, institute or university). Its procurement unit (dział zamówień publicznych) and the project lead named in the application run the tender. For the hospital lists, the hospital director's office.

## Sources (exact URLs, fields, how the date is known)

Signal side. These are dated lists, each fetched today and parsed with `pdftotext`. The public date is the server's `Last-Modified` header on the official file, which is the upload time. The PDF CreationDate is used only when that header is missing. It is usually the same day or 1 to 3 days earlier. All lead times are therefore measured from the earliest copy we found. An earlier publication of the same list could exist, so the leads are lower bounds.

- KPO list for agricultural research institutes (investment code not checked), call `KPOD.01.19-IP.04-001/23`: https://www.gov.pl/attachment/01066b2d-cf75-4f15-a909-0e45d054d840 ("Tabela nr 1 Lista rankingowa – przedsięwzięcia, które spełniły kryteria i uzyskały rekomendację", Last-Modified 2023-08-25).
- KPO D1.1.1, hospital infrastructure and equipment (onkologia, SOLO I/II/III), call `KPOD.07.02-IP.10-001/24`. Recommended lists: https://www.gov.pl/attachment/a70f214c-3f24-43e2-89f1-51fcf21bdbaa (SOLO I, 2025-03-10) and https://www.gov.pl/attachment/0abc785b-6a9d-4453-abfd-fe45621bd4a3 (SOLO II, 2025-03-10). Updated lists on 2025-04-24 and 2025-06-04 (attachments 59b7a850…, 2d483ba6…, 3d2ef9f4…).
- KPO D1.1.1 cardiology (OK I / OK II / OK III), calls `KPOD.07.02-IP.10-001/25` and `-002/25`. The lists carry applicant names, not project numbers: https://www.gov.pl/attachment/5476d19a-10b8-4470-8a62-38f7465ae83d (OK I, 2025-11-07), https://www.gov.pl/attachment/ed00d224-7ed9-46ba-a667-85e5831f39f5 (OK II, 2025-11-07), https://www.gov.pl/attachment/426b1eea-831c-4d3b-a743-1cbf5449746a (OK III, 2025-10-31).
- KPO D4.1.1, long-term and geriatric care in county hospitals, `KPOD.07.08-IP.10-*/24`: https://www.gov.pl/attachment/61862a35-f875-4e61-8918-a3b823976096 (2025-02-28) and the update https://www.gov.pl/attachment/01ccb2f8-ba9a-444f-a783-bbff6bc32e11 (2026-01-16).
- KPO research grants run by ABM (Agencja Badań Medycznych), `KPOD.07.07-IW.07-*/24`: https://abm.gov.pl/download/1/8620/Listawnioskowskierowanychdoocenymerytorycznej.pdf (list of applications sent to merit review, 2024-10-10; an application-stage signal, not a selection).
- FENG 2.4 research infrastructure (OPI PIB): https://opi.org.pl/feng/wp-content/uploads/2024/10/Lista-projektow-wybranych-do-II-etapu-oceny-PMIB.pdf and …/Lista-projektow-wybranych-do-II-etapu-oceny-inst.-sieciowe.pdf (2024-10-11); https://opi.org.pl/feng/wp-content/uploads/2025/10/Lista-rankingowa-projekty-wybrane.pdf (2025-10-31).
- FEnIKS 6.1 health, ambulatory care (CUPT), `FENX.06.01-IP.03-*/25`: list of projects sent to merit review, gov.pl attachment abb9c008-db5d-4acc-bac4-c644547cf779 (2025-11-24), plus later ranking lists.
- Plus about 30 more FENG, FERS and regional lists. All 2,084 project numbers with their documents are in `reg/doc_ids.jsonl`.
- Enrichment, not dates: the national list of all signed 2021-2027 projects, https://api.dane.gov.pl/resources/2912686 (as of 2026-11-01, 36,496 rows: number, beneficiary, title, value, start and end). It has **no signature date**, and dane.gov.pl keeps only the latest monthly file (Wayback: none). It covers 1,223 of the 1,751 project numbers quoted in Polish TED notices, but cannot date them. KPO projects are not in it.

Tender side: TED bulk monthly packages from 2023-06 to 2026-10, plus daily packages for Nov 2026 (`/bulk2/runs/prompthack-viran/work/ted-mirror/dl/`), with every XML scanned for the number pattern (BT-5010 and free text). Polish competition notices (`cn-*`) only. URL pattern: https://ted.europa.eu/en/notice/-/detail/<pub>.

## Measured numbers

- Polish TED competition notices, Jun 2023 to Nov 2026, quoting a project number: **10,942 notices, 1,751 distinct project numbers**. Another 1,652 notices quote only a call number (excluded).
- **Exact-identifier proof table: n = 180 project numbers** found on a dated list that came before or around their first TED tender:
  - **median lead 212 days; 94% at least 30 days ahead; 4 of 180 at 0 days or later** (the tender came first).
  - Only "selected/recommended" lists: n = 100, median 203 days, 93% at least 30 days ahead.
  - Medical and lab CPV (33* or 38*): **n = 143, median 215 days, 135 of 143 at least 30 days ahead.**
  - By programme: KPO D1.1.1 hospitals (KPOD.07.02 /24) n=41, median 116 d; KPO D4.1.1 county hospitals n=23, median 294 d; KPO ABM medical research n=49, median 222 d; KPO agricultural institutes n=14, median 319 d; FENG 2.4 research infrastructure n=17, median 291 d; FEnIKS 6.1 health n=26, median 122 d (85% at least 30 d).
- **Cardiology name-match: 83 hospitals** on the OK I to III lists (2025-10-31 / 2025-11-07) later tendered on TED with a `KPOD.07.02-IP.10-xxxx/25` number. **Median 103 days, 78 of 83 at least 30 days ahead, 2 tendered before the list.** 83 of the 120 TED project numbers in those calls match a listed applicant.
- Conversion, the honest part: of the projects on a list, how many reached a TED tender quoting the number:
  - KPO D1.1.1 SOLO I: 24 of 66, median 111 d.
  - KPO D1.1.1 SOLO II: 10 of 25.
  - KPO D4.1.1: 20 of 83, median 302 d.
  - KPO agricultural institutes: 14 of 28 (50%), median 322 d.
  - FENG 2.4 (2024): 8 of 13 and 4 of 6.
  - FEnIKS 6.1 (2025): 24 of 42 TED projects matched.

  Misses include purchases below the EU threshold, which go only to the national BZP (e-Zamówienia, not scanned here), so these shares are lower bounds.
- Viran's dataset: 42 Polish project numbers in 91 procedures (19 numbers only in the tender documents, not in the notice). 2 of them are on a dated list we fetched: `KPOD.07.02-IP.10-0002/24` (list 2025-03-10, dataset tender ted:PL:350841-2026 on 2026-05-22) and `FENX.06.01-IP.03-0007/24` (list 2025-02-27, ted:PL:595720-2026 on 2026-08-28). These are later tenders of projects that already had a first TED tender.
- Coverage miss, from the other side: only 180 of the 1,751 numbers quoted on TED were found on a dated list we fetched. That is a crawling limit (we fetched about 450 documents through search), not proof that the other numbers had no list. Inside the calls we did crawl, coverage is high: D1.1.1 /24 41 of 42, D4.1.1 23 of 23, FENG 2.4 /24 12 of 12, ABM 49 of 63, FEnIKS 6.1 /25 24 of 42.

## Cases (all checked today; both URLs per row)

| Project number | Buyer: subject | Signal date (type) | Signal URL | Tender date | Tender URL | Days | Link type |
|---|---|---|---|---|---|---|---|
| `KPOD.01.19-IP.04-0003/23` | Instytut Zootechniki - Państwowy Instytut Badawczy: Zakup Sekwenatora kapilarnego dla Instytutu Zootechniki – Państwowego Instytutu Badawczego | 2023-08-25 (selected) | https://www.gov.pl/attachment/01066b2d-cf75-4f15-a909-0e45d054d840 | 2024-01-18 | https://ted.europa.eu/en/notice/-/detail/35152-2024 | 146 | exact shared identifier |
| `KPOD.01.19-IP.04-0035/23` | Instytut Ogrodnictwa - Państwowy Instytut Badawczy: Dostawa chromatografu gazowego | 2023-08-25 (selected) | https://www.gov.pl/attachment/01066b2d-cf75-4f15-a909-0e45d054d840 | 2024-09-19 | https://ted.europa.eu/en/notice/-/detail/563805-2024 | 391 | exact shared identifier |
| `KPOD.07.02-IP.10-0068/24` | Szpital Wojewódzki im. Prymasa Kardynała Stefana Wyszyńskieg: Dostawa stacjonarnych aparatów RTG-2szt. wraz z modernizacją pomieszczeń oraz aparatów USG | 2025-03-10 (selected) | https://www.gov.pl/attachment/a70f214c-3f24-43e2-89f1-51fcf21bdbaa | 2025-06-18 | https://ted.europa.eu/en/notice/-/detail/392513-2025 | 100 | exact shared identifier |
| `KPOD.07.02-IP.10-0246/24` | Szpital Średzki Serca Jezusowego Sp. z o.o.: Dostawa sprzętu do diagnostyki obrazowej: tomografu komputerowego, aparatu RTG i aparatu U | 2025-03-10 (selected) | https://www.gov.pl/attachment/a70f214c-3f24-43e2-89f1-51fcf21bdbaa | 2025-08-18 | https://ted.europa.eu/en/notice/-/detail/535140-2025 | 161 | exact shared identifier |
| `KPOD.07.02-IP.10-0190/24` | Uniwersytecki Szpital Kliniczny w Białymstoku: Dostawa urządzeń do produkcji cytostatyków wraz z modernizacją pomieszczeń | 2025-03-10 (selected) | https://www.gov.pl/attachment/0abc785b-6a9d-4453-abfd-fe45621bd4a3 | 2025-04-08 | https://ted.europa.eu/en/notice/-/detail/227402-2025 | 29 | exact shared identifier |
| `KPOD.07.02-IP.10-0049/24` | Szpital Specjalistyczny im. J. K. Łukowicza: DOSTAWA APARATURY MEDYCZNEJ NA POTRZEBY ZAKŁADU PATOMORFOLOGII, DZIAŁU CHEMIOTERAPII DZIEN | 2025-03-10 (selected) | https://www.gov.pl/attachment/a70f214c-3f24-43e2-89f1-51fcf21bdbaa | 2025-07-18 | https://ted.europa.eu/en/notice/-/detail/470125-2025 | 130 | exact shared identifier |
| `FENX.06.01-IP.03-0019/25` | 105 Kresowy Szpital Wojskowy z Przychodnią Samodzielny Publi: Zakup dwugłowicowej Gammakamery SPECT na potrzeby Zakładu Medycyny Nuklearnej w 105 Kresow | 2025-11-25 (ranked_or_applied) | https://www.gov.pl/attachment/abb9c008-db5d-4acc-bac4-c644547cf779 | 2026-01-20 | https://ted.europa.eu/en/notice/-/detail/39620-2026 | 56 | exact shared identifier |
| `FENX.06.01-IP.03-0036/25` | Instytut Gruźlicy i Chorób Płuc: Zakup systemów endoskopowych w ramach realizowanego Projektu Nr FENX.06.01-IP.03-0036/25 p | 2025-11-25 (ranked_or_applied) | https://www.gov.pl/attachment/abb9c008-db5d-4acc-bac4-c644547cf779 | 2026-02-16 | https://ted.europa.eu/en/notice/-/detail/109945-2026 | 83 | exact shared identifier |
| `FENG.02.04-IP.04-0005/24` | Uniwersytet Jagielloński - Collegium Medicum: System do analizy proteomu pojedynczej komórki, w ramach realizacji projektu pt. „Centrum  | 2024-10-11 (selected) | https://opi.org.pl/feng/wp-content/uploads/2024/10/Lista-projektow-wybranych-do-II-etapu-oceny-PMIB.pdf | 2025-05-30 | https://ted.europa.eu/en/notice/-/detail/349909-2025 | 231 | exact shared identifier |
| `FENG.02.04-IP.04-0010/24` | Instytut Chemii Bioorganicznej Polskiej Akademii Nauk: DOSTAWA APARATU DO OPTYMALIZACJI SKŁADU BUFORÓW DLA CZĄSTECZEK BIOLOGICZNYCH | 2024-10-11 (selected) | https://opi.org.pl/feng/wp-content/uploads/2024/10/Lista-projektow-wybranych-do-II-etapu-oceny-PMIB.pdf | 2025-05-27 | https://ted.europa.eu/en/notice/-/detail/339582-2025 | 228 | exact shared identifier |
| `FENG.02.02-IP.05-0130/24` | Instytut Wysokich Ciśnień Polskiej Akademii Nauk: Dostawa mikroskopu sił atomowych umożliwiającego pomiary automatyczne | 2025-07-24 (ranked_or_applied) | https://excellenceinresearch.fnp.org.pl/images/documents/Nabor%20FT%201-2024/WYNIKI/Lista%20projektow%20zakwalifikowanych%20do%20I%20etapu%20oceny%20merytorycznej.pdf | 2025-10-17 | https://ted.europa.eu/en/notice/-/detail/685658-2025 | 85 | exact shared identifier |
| `KPOD.07.07-IW.07-0073/24` | Uniwersytet Medyczny im. Piastów Śląskich we Wrocławiu: 104.2024 Dostawa Zestawu do analizy glikanów do Uniwersyteckiego Centrum Badań Omicznych U | 2024-10-10 (ranked_or_applied) | https://abm.gov.pl/download/1/8620/Listawnioskowskierowanychdoocenymerytorycznej.pdf | 2025-01-02 | https://ted.europa.eu/en/notice/-/detail/738-2025 | 84 | exact shared identifier |
| `KPOD.07.08-IP.10-0045/24` | Samodzielny Publiczny Zakład Opieki Zdrowotnej w Łęcznej: Dostawa sprzętu medycznego dla opieki długoterminowej SP ZOZ  w Łęcznej | 2025-02-28 (selected) | https://www.gov.pl/attachment/61862a35-f875-4e61-8918-a3b823976096 | 2025-05-20 | https://ted.europa.eu/en/notice/-/detail/324054-2025 | 81 | exact shared identifier |
| `FENX.06.01-IP.03-0014/25` | Instytut Matki i Dziecka: Dostawa zestawu do histeroskopii oraz aparatu do badań urodynamicznych w związku z realiza | 2025-11-25 (ranked_or_applied) | https://www.gov.pl/attachment/abb9c008-db5d-4acc-bac4-c644547cf779 | 2025-11-07 | https://ted.europa.eu/en/notice/-/detail/740086-2025 | -18 | exact shared identifier |
| `KPOD.07.02-IP.10-0431/25` | Państwowy Instytut Medyczny Ministerstwa Spraw  Wewnętrznych: Zakup, dostawa oraz uruchomienie aparatu ECHO dla Kliniki Kardiochirurgii | 2025-11-07 (cardiology ranking list, names not numbers) | https://www.gov.pl/attachment/5476d19a-10b8-4470-8a62-38f7465ae83d | 2025-10-10 | https://ted.europa.eu/en/notice/-/detail/665139-2025 | -28 | same buyer named on the dated list + tender quotes a project number of that call |
| `KPOD.07.02-IP.10-0426/25` | 4. Wojskowy Szpital Kliniczny z Polikliniką Samodzielny Publ: Dostawa czterech angiografów wraz z adaptacją lub modernizacją pomieszczeń w ramach zwięks | 2025-11-07 (cardiology ranking list, names not numbers) | https://www.gov.pl/attachment/5476d19a-10b8-4470-8a62-38f7465ae83d | 2025-11-28 | https://ted.europa.eu/en/notice/-/detail/792638-2025 | 21 | same buyer named on the dated list + tender quotes a project number of that call |
| `KPOD.07.02-IP.10-0427/25` | COPERNICUS PODMIOT LECZNICZY SPÓŁKA Z OGRANICZONĄ  ODPOWIEDZ: „Dostawa tomografu komputerowego dla Copernicus PL Sp. z o.o. w Gdańsku.” | 2025-11-07 (cardiology ranking list, names not numbers) | https://www.gov.pl/attachment/ed00d224-7ed9-46ba-a667-85e5831f39f5 | 2025-12-22 | https://ted.europa.eu/en/notice/-/detail/854373-2025 | 45 | same buyer named on the dated list + tender quotes a project number of that call |
| `KPOD.07.02-IP.10-0354/25` | Wojewódzki Szpital Specjalistyczny nr 4 w Bytomiu: Zakup i montaż aparatu RTG – Angiograf – do Pracowni Hemodynamiki wraz z modernizacją i do | 2025-11-07 (cardiology ranking list, names not numbers) | https://www.gov.pl/attachment/5476d19a-10b8-4470-8a62-38f7465ae83d | 2026-01-20 | https://ted.europa.eu/en/notice/-/detail/40939-2026 | 74 | same buyer named on the dated list + tender quotes a project number of that call |

Full tables: `/bulk2/runs/prompthack-viran/work/poland-ids/out/proof_table.csv` (180 rows) and `out/cardiology_name_matches.jsonl` (83 rows).

## Open predictions

There are 283 "selected" project numbers on fetched lists with no TED tender quoting them yet (`out/open_predictions.csv`), and 86 focus rows in `out/open_predictions_focus.csv`. Honest grading:

- **Research infrastructure, FENG 2.4, list of 2025-10-31; no TED tender yet. Expected window: now to about Q2 2027 (median for this call: 291 d from the list = Aug 2026, so these are late).**
  - `FENG.02.04-IP.04-0009/25`: Instytut Chemii Bioorganicznej PAN, "GraviQ" synchronous network of mobile quantum gravimeters, PLN 148.2m.
  - `FENG.02.04-IP.04-0002/25`: Instytut Agrofizyki PAN, inter-institute infrastructure for soil and plant analysis, PLN 12.9m.
  - These are instrument buyers.
- **Health, FEnIKS 6.1, list of 2025-11-25/26; no TED tender yet. Expected window: now to about mid-2027 (median 122 d, so they are late too).**
  - `FENX.06.01-IP.03-0013/25`: 109 Szpital Wojskowy, PLN 21.2m.
  - `-0022/25`: 7 Szpital Marynarki Wojennej, PLN 30.5m.
  - `-0041/25`: SP ZOZ, equipment for a child and youth treatment centre, PLN 11.4m.
  - `-0039/25`: Centrum Medyczne HCP, child psychiatry, refurbishment and equipment, PLN 9.5m.
  - `-0038/25` and `-0040/25`: child psychiatry wards.
- **Heating networks, FEnIKS 2.1, list Last-Modified 2026-06-19 (the only list inside the last six months), 31 projects with no TED tender.** Works, not Viran's sector, but the freshest: for example `FENX.02.01-IW.01-0019/25` GPEC Tczew, PLN 46.8m.
- **KPO lists (D1.1.1, D4.1.1): 60 or more hospitals selected in 2025 with no TED tender.** KPO investments must be finished by 31 Aug 2026 (not checked today). Treat them as tendered below the threshold on BZP or dropped, not as open.

There are no short-lead (days to weeks) predictions from numbered lists. The shortest measured leads come from the cardiology lists (21 to 45 days, e.g. four angiographs at 21 days). So the gold pattern is: **a new hospital-equipment ranking list appears, then tenders follow within 1 to 3 months.** New lists must be watched as they appear. Not checked today: lists published Jul to Nov 2026 for regional health calls (FE* "ochrona zdrowia").

## Other countries

The same "number on a public selection list, then the same number in the tender" chain exists wherever cohesion or recovery money is spent. eForms BT-5010 carries it, and the id census counted it:

- Croatia: `NPOO.C…` recovery plan and `KK.…` numbers, 1,753 notices.
- Slovakia: ITMS2014+ and ITMS21+ codes, 1,528.
- Hungary: `TOP_PLUSZ-…`, `GINOP_PLUSZ-…` numbers, published in the palyazat.gov.hu winners list, 890.
- Lithuania: `02-022-P-…` numbers, 256.
- Bulgaria: `BG16FFPR…`, the UMIS/2020.eufunds.bg list, 214.
- Czechia: `CZ.31.…` OP numbers, not counted.
- Romania: SMIS codes, not counted.

The registers for these were not checked today. Outside the EU (not checked): World Bank and ADB project numbers in national tenders (South-East Asia), and NIH S10/NSF MRI award numbers (US).

## Limits

- The signal date is the upload time of the earliest copy we fetched, not a guaranteed first publication. Lists appear in several versions (original, after appeal, after allocation change).
- Many lists are rankings with both selected and rejected rows. We classify by document title (recommended/selected vs negative). Rows inside a mixed ranking were not checked one by one.
- "Applied" lists (sent to merit review) are earlier but weaker. They are marked `ranked_or_applied`, and 80 of the 180 pairs use them.
- The cardiology matches are name-based: 90% of a buyer's distinctive name tokens must be found on the list. Spot checks looked right; no full manual check.
- TED only. Below-threshold tenders sit on BZP (ezamowienia.gov.pl) and were not scanned, so conversion rates are lower bounds.
- The register crawl went through web search: about 450 documents, about 70 call lists. A production crawler would walk funduszeeuropejskie.gov.pl call pages ("nabory") and gov.pl/web/zdrowie KPO pages directly.

## How to rerun

```bash
S=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/poland-ids
W=/bulk2/runs/prompthack-viran/work/poland-ids
uv venv $W/venv && uv pip install --python $W/venv/bin/python openpyxl duckdb pandas
# 1. tenders: scan TED bulk packages (monthly 2023-06..2026-10 + daily Nov 2026), ~5 min on 24 cores
cd /tmp && $W/venv/bin/python -I $S/scan_tarballs.py $W/tedscan /bulk2/runs/prompthack-viran/work/ted-mirror/dl/monthly/202[3-6]-*.tar.gz /bulk2/runs/prompthack-viran/work/ted-mirror/dl/daily/*.tar.gz
# 2. registers: list documents were downloaded to $W/reg/docs (map url->file in $W/reg/docmap.json), then
$W/venv/bin/python -I $S/doc_ids.py $W/reg/docmap.json $W/reg/doc_ids.jsonl
curl -sL -o $W/reg/fe2127/lista_20261101.xlsx "https://api.dane.gov.pl/resources/2912686,lista-projektow-realizowanych-z-funduszy-europejskich-w-polsce-w-latach-2021-2027-1-listopada-2026-r/file"
$W/venv/bin/python -I $S/fe_list.py $W/reg/fe2127/lista_20261101.xlsx $W/reg/fe2127_list.csv
# 3. join, stats, open predictions
$W/venv/bin/python -I $S/join.py $W $W/out          # proof_table.csv, open_predictions.csv, summary.json
$W/venv/bin/python -I $S/show.py $W/out/proof_table.csv
$W/venv/bin/python -I $S/miss.py $W
$W/venv/bin/python -I $S/open_extra.py $W          # open_predictions_focus.csv
# 4. cardiology lists (names, no numbers)
$W/venv/bin/python -I $S/ok_match.py $W "<OKI.pdf>|2025-11-07|<url>" "<OKII.pdf>|2025-11-07|<url>" "<OKIII.pdf>|2025-10-31|<url>"
```
Other scripts: `harvest_ted.py` (TED API harvest; too slow under the shared rate limit, replaced by step 1), `extract.py` (numbers from API pages and Viran's dataset), `calls.py`.
