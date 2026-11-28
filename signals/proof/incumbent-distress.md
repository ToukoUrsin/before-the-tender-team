# Incumbent supplier distress → emergency award / re-tender

Checked 28 Nov 2026 (about 40 minutes of work). Everything not marked otherwise was read today.

## Verdict

PARTIAL. 9 dated cases (8 hard, 3 of them with tender text that names the bankruptcy, 2 to 4 weeks lead; 1 inferred) and 16 open predictions, but the automated Finnish backtest shows **no lift**: the same buyer publishes a similar notice no more often after an incumbent's bankruptcy than a year before. Use it as a short-lead alert on sole-supplier contracts, not as a volume source.

## Rule

IF the sole (or one of at most 3) winner(s) named in an award notice gets a bankruptcy entry in the national company register (FI PRH `KONK`, NO Brønnøysund `konkursdato`) while the contract runs, THEN expect the same buyer to publish an emergency direct award within 2 to 4 weeks or a new competition for the same object within 2 to 4 months.
Upstream warning in Finland: removal from the prepayment register (ennakkoperintärekisteri) 30+ days before; this came before 30% of Finnish bankruptcies, median 257 days earlier.
Whom to contact: the buyer's contact person on the original award notice (the buyer needs a replacement supplier now and may ask a few suppliers directly, as Muurame did, case 2), and for goods the bankruptcy administrator named in the court announcement. Sole-supplier service and supply contracts first, multi-supplier frameworks last.

## Sources

- **FI PRH/YTJ open data**, no key. Bulk: https://avoindata.prh.fi/opendata-ytj-api/v3/all_companies (daily zip; used all_companies_20261127.zip, 466,904 companies). Per company: https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=<id>. Fields: `companySituations[].type` (KONK bankruptcy, SANE restructuring, SELTILA liquidation) with `registrationDate`; `registeredEntries[]` with `register` (5 prepayment register, 6 VAT, 7 employer; code list https://avoindata.prh.fi/opendata-ytj-api/v3/description?code=REK&lang=en) and `registrationDate`/`endDate`. How the date is known: the register's own registration date, served by the API; it lags the court decision by 0 to 3 days (case 2: court 10.2.2023, PRH 13.2.2023).
- **NO Brønnøysund Enhetsregisteret**, no key: https://data.brreg.no/enhetsregisteret/api/enheter?konkurs=true (also `underAvvikling=true`, `underTvangsavviklingEllerTvangsopplosning=true`); field `konkursdato` = court date. 12,478 entities pulled, 3,283 in bankruptcy.
- **Award winners**: TED search API field `winner-identifier` (national business ID; only in eForms notices, from late 2023) and Viran's dataset `awards.company_id` (FI and NO).
- **Tender side**: TED API (FI result notices 2023–2026, 22,595, of which 14,856 carry winner IDs; FI competition notices 2024–2026, 21,787), Doffin and Hilma URLs from Viran's dataset `url`, TED notice XML (https://ted.europa.eu/en/notice/<no>/xml) for the text.
- **Buyer statement**: Statens vegvesen project news (case 5).

## Measured numbers

- PRH, bankruptcies registered since 2024 (n=2,869 companies still on the register): 865 (30%) were removed from the prepayment register at least 30 days before (698 at least 90 days); median lead among those 257 days. 1,184 (41%) had prepayment, VAT or employer registration ended at least 30 days before.
- FI TED winners × PRH: 243 award/winner pairs where the winner got a distress entry after the award (KONK 119, prepayment end only 74, SANE 27, SELTILA 23), 147 distinct companies. Most were one of many winners in multi-supplier frameworks (Kela rehabilitation, taxi and transport pools); only 7 bankruptcies hit a sole winner with a full 180-day follow-up window.
- Backtest (events with a full window, data 2024-01 to 2026-11): share followed by a same-buyer, same-CPV-3-digit competition or direct award in [−30, +180] days, against the same test one year earlier (placebo):
  - Bankruptcy, all: 45% vs 62% placebo (n=60). With a title match (≥50% shared words): 13% vs 36%.
  - Bankruptcy, sole winner: 57% vs 86% (n=7); title match 29% vs 43%.
  - Prepayment register end only: 63% vs 74% (n=41); title match 27% vs 37%.
  So at TED level there is **no measurable lift**. Reasons seen in the rows: big buyers tender in the same CPV all the time; many contracts had already ended; replacements go below the EU threshold, to the national portal, or to another supplier on the same framework.
- Hard text-linked cases: 3 of 3 FI emergency notices checked state the bankruptcy and its date; lead 14, 14 and 27 days.
- Norway, Viran's dataset: 16 companies that won NO awards are now in bankruptcy or liquidation; 2 of them (Bertelsen & Garpestad, Real Eiendomsforvaltning) have a same-object re-tender in the dataset (56 to 112 and 95 days). Most others went bankrupt in Aug–Nov 2026, so it is too early to tell.
- Counter-examples: Bertelsen & Garpestad's E134 Røldal–Seljestad contract: the joint-venture partner Metrostav took it over, no tender (https://www.vegvesen.no/vegprosjekter/europaveg/e134vagsliseljestad/e134roldalseljestad/nyheitsarkiv/konkursen-til-bertelsen-og-garpestad). MKR-Yhtiöt Oy entered restructuring 2025-10-28 and Pori still awarded it a contract on 2026-08-28 (https://ted.europa.eu/en/notice/-/detail/595896-2026): restructuring alone does not trigger a re-tender. Hansel accommodation framework hotels (Primehotels, Huone Kamppi) went bankrupt with no re-tender (multi-supplier framework).

## Cases (checked 28 Nov 2026)

Dates: FI register date = PRH `companySituations.registrationDate` (KONK/SANE) or prepayment-register `endDate`, read today from https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=<id>. Court date where the notice itself states it. NO = Brønnøysund `konkursdato` from https://data.brreg.no/enhetsregisteret/api/enheter/<orgnr>. Tender date = TED/Doffin/Hilma publication date.

| # | Incumbent (contract it held) | Signal date | Signal URL | Buyer action | Tender date | Tender URL | Days | Link type |
|---|---|---|---|---|---|---|---|---|
| 1 | Pirkanmaan Ensihoitopalvelu Oy (ambulance services, Tuomi Logistiikka) | 2018-03-13 bankruptcy (court date in notice; PRH prepayment + employer register end 2018-03-13) | https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=2110935-5 | emergency direct award | 2018-03-27 | https://ted.europa.eu/en/notice/-/detail/133292-2018 | 14 | tender text names the signal ("Aikaisempi sopimuskumppani ... asetettu konkurssiin ... 13.3.2018") |
| 2 | Jätehuolto Laine Oy (waste collection, Muurame; buyer Mustankorkea Oy) | 2023-02-10 court; PRH KONK 2023-02-13 | https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=1524220-5 | quick mini-competition to 5 hauliers 10.2., direct-award decision 17.2. | 2023-02-24 | https://ted.europa.eu/en/notice/-/detail/114873-2023 | 14 (11 from PRH) | tender text names the signal |
| 3 | Unnamed Pirkanmaa cleaning contractor (construction cleaning) | 2022-06-15 court (stated in notice) | not checked in PRH (company not named) | emergency direct award | 2022-07-12 | https://ted.europa.eu/en/notice/-/detail/377473-2022 | 27 | tender text names the signal |
| 4 | Bertelsen & Garpestad AS (E39 Betna–Stormyra design-build, Statens vegvesen; award https://doffin.no/en/Notice/Details/2021-342755) | 2026-03-04 konkursdato | https://data.brreg.no/enhetsregisteret/api/enheter/939015159 | tender for remaining/defect works | 2026-04-29 | https://doffin.no/en/Notice/Details/2026-107857 | 56 | same buyer, same object; buyer's news page names the bankruptcy |
| 5 | Bertelsen & Garpestad AS (K3 Stormyra–Staurset; award https://doffin.no/en/Notice/Details/2024-106317) | 2026-03-04 | as above | direct agreement with HAK Entreprenør for structures (no notice found), then completion tender | 2026-06-24 (Doffin 2026-06-19) | https://ted.europa.eu/en/notice/-/detail/430990-2026 | 112 | buyer page names the signal: "Vi har jobbet med nytt konkurransegrunnlag siden Bertelsen & Garpestad AS gikk konkurs i mars" https://www.vegvesen.no/vegprosjekter/europaveg/e39betnastormyra/nyhetsarkiv/fullforing-utlyst/ |
| 6 | Real Eiendomsforvaltning AS (Statsbygg framework, simple operations services Bodø; award https://doffin.no/en/Notice/Details/2025-110456, 2025-07-01) | 2026-05-04 konkursdato | https://data.brreg.no/enhetsregisteret/api/enheter/921572298 | new framework tender, one year into the old one | 2026-08-07 | https://doffin.no/en/Notice/Details/2026-112772 (TED https://ted.europa.eu/en/notice/-/detail/552585-2026) | 95 | same buyer, same object (same title, new case number) |
| 7 | Sähköliike SähköWaasa Oy (Teuva outdoor lighting maintenance 2026–2027; award https://www.hankintailmoitukset.fi/fi/public/procedure/22674/enotice/42476/, 2026-03-02) | 2026-07-10 PRH KONK | https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=1844133-0 | re-tender of the same contract 6 months after award | 2026-09-15 | https://www.hankintailmoitukset.fi/fi/public/procedure/37259/enotice/57151/ | 67 | same buyer, same object (identical title) |
| 8 | C&C Finland Oy (Adobe licence reseller for Meidän IT ja talous; award https://www.hankintailmoitukset.fi/fi/public/procedure/25929/enotice/44415/, 2026-03-24) | 2026-11-10 PRH KONK | https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=0728151-1 | new open tender | 2026-11-12 | https://ted.europa.eu/en/notice/-/detail/788132-2026 | 2 | same buyer, same object (identical title). The buyer clearly knew before the register did |
| 9 | Trony oy, now IH Solutions Oy (Tuomi Logistiikka goods transport Kanta-Häme; award https://www.hankintailmoitukset.fi/fi/public/procedure/9588/enotice/17915/, 2024-12-12) | VAT + employer register end 2025-12-31; prepayment register end 2026-03-11 (no bankruptcy) | https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=2502507-9 | new open tender | 2026-04-29 | https://ted.europa.eu/en/notice/-/detail/293990-2026 | 119 (49 from prepayment end) | inferred: same buyer, same title; could also be a normal term end |


Not counted: ABA Skol Oy (furniture, bankrupt 2025-07-24): the later Seinäjoki furniture tenders are for other schools (one-off delivery, already done).

## Open predictions (public now, no replacement notice found in TED or in Viran's dataset on 28 Nov 2026; Doffin and Hilma not checked directly)

Expected window from the cases: direct award in 2 to 4 weeks, new competition in 2 to 4 months.

| Incumbent | Signal (date, register) | Live contract it holds (award) | Expected |
|---|---|---|---|
| C&C Finland Oy, sole winner | KONK 2026-11-10 PRH | Yle, Adobe licences (https://ted.europa.eu/en/notice/-/detail/679495-2024); Kela, Adobe licences (https://ted.europa.eu/en/notice/-/detail/376739-2026); DigiFinland, software licences (https://ted.europa.eu/en/notice/-/detail/376281-2024) | new reseller tender within weeks; a fourth customer, Meidän IT ja talous, re-tendered in 2 days (case 8) |
| Bossons Group Oy Ab, sole winner | prepayment register end 2025-11-30, KONK 2026-11-24 PRH | Porvoo, library material transport 2025–2027 (https://ted.europa.eu/en/notice/-/detail/682892-2025) | direct award in Dec 2026 |
| 3DBear Oy, sole winner | KONK 2026-11-20 PRH | Oulu UAS, immersive space control system (https://ted.europa.eu/en/notice/-/detail/846567-2025) | low (delivery may be done) |
| JHS Hankerakennus Oy | KONK 2026-11-11 PRH | Tampereen Tilapalvelut, building works framework (https://www.hankintailmoitukset.fi/fi/public/procedure/16583/enotice/32302/) | call-offs move to other framework members; re-tender possible |
| Bus Travel Oy Reissu Ruoti, sole winner | KONK 2026-08-14 PRH | Finnish Defence Forces, charter buses 2021–2026 (https://ted.europa.eu/en/notice/-/detail/136858-2024) | overdue; check Hilma |
| Stremia Oy, sole winner | SANE 2026-09-24 PRH | THL communications (https://ted.europa.eu/en/notice/-/detail/690978-2025); Finnish Institute of International Affairs, conference tech (https://ted.europa.eu/en/notice/-/detail/373580-2026) | low (restructuring) |
| F-Musiikki Oy | SANE 2026-09-30 PRH | Turku city theatre LED stage lights, sole winner (https://ted.europa.eu/en/notice/-/detail/734534-2023); instrument frameworks in Turku, Helsinki, Lappeenranta, North Karelia, Uniarts | low (restructuring) |
| Heco Laboratorieutstyr AS (lab equipment) | konkurs 2026-08-14 Brønnøysund (orgnr 936711707) | Statsbygg, autoclaves for UiO-OUS Life Science, awarded 2026-08-13 (https://ted.europa.eu/en/notice/-/detail/562578-2026) | new autoclave award or tender; overdue, check Doffin |
| F8 Entreprenør AS | konkurs 2026-08-04 (922693471) | Helse Sør-Øst, carpentry contract 1, Nye Aker hospital (https://doffin.no/en/Notice/Details/2026-111154) | replacement contractor |
| Ruta Entreprenør AS | konkurs 2026-11-02 (983830196) | Oslobygg design-build: Kjelsås Omsorg+ (https://doffin.no/en/Notice/Details/2024-111834), Engebråten school (https://doffin.no/en/Notice/Details/2025-100072), Ellingsrudåsen school (https://doffin.no/en/Notice/Details/2025-114291) | completion tenders, Dec 2026 to Mar 2027 |
| Røynstrand Entreprenør AS | konkurs 2026-11-12 (987020075) | Ullensvang, Odda town hall (https://doffin.no/en/Notice/Details/2025-102612) | completion tender or direct award |
| Endúr Maritime AS | konkurs 2026-11-24 (993452084) | Forsvarsmateriell, former coast-guard vessels (https://doffin.no/en/Notice/Details/2025-111345) | direct award or new competition |
| Kraft Anlegg AS | konkurs 2026-10-05 (932748576) | Statens vegvesen rock safety Oslo/Viken (https://doffin.no/en/Notice/Details/2024-115655); Vestland Fv. 614 (https://doffin.no/en/Notice/Details/2025-107298); Telemark Maristigen tunnel (https://doffin.no/en/Notice/Details/2025-109673) | replacement contracts |
| Helsesupport AS | liquidation 2026-11-05 (932541785) | Voss, locum doctors framework (https://doffin.no/en/Notice/Details/2025-110019) | framework re-tender |
| Norsk Bibliotek Transport AS | konkurs 2026-04-15 (984704828) | Sykehusinnkjøp, outgoing mail for Helse Vest (https://doffin.no/en/Notice/Details/2025-113881); Police, transport from Jaren (https://doffin.no/en/Notice/Details/2025-108302) | overdue; check Doffin |
| Kontorrama AS | konkurs 2026-08-31 (936537049) | Ministry of Foreign Affairs, furniture framework (https://doffin.no/en/Notice/Details/2025-102305) | framework re-tender |

Count: 16 incumbents (7 FI, 9 NO); the C&C Finland rows (3 buyers) are the shortest-lead, best-founded ones.

## Other countries

- Norway: works (above), open API, no key, court date in the record.
- Denmark: CVR holds status and dates, but its open Elasticsearch feed needs free registered credentials; Statstidende publishes bankruptcy decrees by date. Not checked.
- Sweden: Bolagsverket's open API needs registered client credentials; Post- och Inrikes Tidningar (https://poit.bolagsverket.se) publishes konkursbeslut by date, web search only. Not checked.
- UK: Companies House API needs a key (skipped). The Gazette insolvency notices are open; Contracts Finder winners carry company numbers. Not checked. Historic case: Carillion, liquidation 15 Jan 2018, then TED 348264-2018 (2018-08-09), whose text cites the liquidation.
- Germany: insolvenzbekanntmachungen.de (form search only), not checked. US, Japan, South-East Asia: not checked.

## Limits

- The PRH bulk file holds only companies still on the register and only the current situation (a restructuring that ended in bankruptcy shows as KONK only). Older bankruptcies (e.g. case 1, deregistered 2022) are missing, so the backtest starts in 2023.
- TED carries winner business IDs only in eForms notices (from late 2023). Many Finnish replacements go to Hilma only or below threshold, and were not pulled here.
- The backtest matches on buyer ID + 3-digit CPV (+ title words), not on the exact contract, and the placebo is the same buyer a year earlier. Neither is hand-checked.
- The tax debt register (verovelkarekisteri) shows only today's state, no history, so it has no defensible past date. It is usable only going forward, with daily snapshots.
- In case 8 the buyer published 2 days after the register entry, so it knew earlier. The register is not always first.
- 5 of 8 TED XML downloads for extra text checks failed (rate limit); those links are not checked.

## How to rerun

Scripts: /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/incumbent-distress/ ; data: /bulk2/runs/prompthack-viran/work/incumbent-distress/
```
S=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/incumbent-distress; W=/bulk2/runs/prompthack-viran/work/incumbent-distress
curl -s -o $W/prh/all_companies.zip https://avoindata.prh.fi/opendata-ytj-api/v3/all_companies
python3 -I $S/prh_extract.py $W/prh/all_companies.zip $W/prh/distress.csv          # distress register events
/bulk2/runs/prompthack-viran/venv/bin/python -I $S/upstream.py $W/prh/distress.csv     # prepayment-removal lead stats
python3 -I $S/pull_ted.py $W/ted/aw2 FIN result 2023 2027                              # FI award notices (TED API, cached)
python3 -I $S/pull_ted.py $W/ted/cn FIN competition 2024 2027                          # FI competition notices
python3 -I $S/analyse_fi.py $W/ted/aw2 $W/prh/distress.csv $W/fi_pairs.csv             # distressed incumbents
python3 -I $S/outcome_fi.py $W/fi_pairs.csv $W/ted/aw2 $W/ted/cn $W/fi_outcome.csv 2024-01-01 2026-11-27 0.5   # backtest + placebo
python3 -I $S/recent.py $W/fi_pairs.csv                                                # open predictions (FI)
/bulk2/runs/prompthack-viran/venv/bin/python -I $S/join_hf.py $W/prh/distress.csv       # Viran dataset FI join
/bulk2/runs/prompthack-viran/venv/bin/python -I $S/follow_hf.py $W/prh/distress.csv     # FI follow-up notices in dataset
# Norway: brreg pages are fetched into $W/brreg/ (see REPL code: konkurs=true, underAvvikling=true, underTvangsavvikling...=true, size=1000)
/bulk2/runs/prompthack-viran/venv/bin/python -I $S/brreg_join.py $W                    # NO winners now bankrupt
/bulk2/runs/prompthack-viran/venv/bin/python -I $S/follow_no.py $W                     # NO follow-up notices
python3 -I $S/xmlgrep.py $W/tedxml/133292-2018.xml ...                                 # text that names the bankruptcy
```
Outputs: $W/fi_pairs.csv (243 rows), $W/fi_outcome_sim0.csv and $W/fi_outcome_sim0.5.csv (backtest rows with first follow-up notice).
