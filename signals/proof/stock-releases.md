# Incumbent statements (stock-exchange releases, profit warnings, market exits) as a pre-tender signal

Researched 28 Nov 2026, about 40 minutes. Everything marked "checked" was fetched or queried that day. Scripts: `hackathon/signals/proof/stock-releases/`; TED cache: `/bulk2/runs/prompthack-viran/work/stock-releases/ted-cache/`.

## Verdict
PARTIAL. The source is real and timestamped to the minute, and it gives 3 checked pairs plus 1 statistical medtech case. But in Finland the release usually just relays the buyer's own board proposal, so it comes the same day as the minutes, not earlier. Half the terminations ended in insourcing, not a tender. Supplier-initiated exits in Sweden (Attendo) fall under freedom-of-choice (LOV) systems, which produce no tender at all.

## Rule
1. **Outsourcing contracts (services).** A listed provider publishes inside information that a public buyer proposes or decides to end an outsourcing contract, or it announces an exit itself. Expect, from the same buyer for the same area: interim direct awards (VEAT) in the 0 to 30 days around the end date, and a new competition within 4 to 6 months when the release says "starts preparing a tender". If the release says "transfer to the county", expect only small spin-off tenders (supplies, cleaning, premises), not the service.
2. **Medtech (product exits).** A listed device maker announces it is leaving a product category (Getinge, heart-lung machines, 28 Jan 2025; Medtronic, ventilators, 20 Feb 2024). Expect replacement tenders for that device type from hospitals with the installed base, 12 to 24 months after the announcement, around the end of production or service.

**Whom to contact.** For outsourcing contracts: the buyer's procurement unit (in Finland the county's own unit or Tuomi Logistiikka for Pirkanmaa) and the service director named in the board item, with the incumbent's competitors as the bidders. For device exits: the perfusion or cardiac surgery department and biomedical engineering at university hospitals with the discontinued model installed. Competing device makers sell to them (LivaNova, Terumo, Medtronic, Spectrum for heart-lung machines).

## Sources (how the date is known)
- **Nasdaq Helsinki / Stockholm company releases via Cision.** Pages `news.cision.com/<company>/r/...` and mirrors at mfn.se and inderes.fi carry a header timestamp, e.g. "Wed, Oct 23, 2024 14:10 CET". Under EU MAR Art. 17, inside information must be disclosed as soon as possible, so the timestamp is the public date. Fields used: title, time, buyer named, contract end date, any "tender" sentence.
- **Company year-end and interim reports.** Example: Getinge Year-End Report 2024, 28 Jan 2025, https://news.cision.com/getinge/r/getinge-year-end-report-2024--strong-order-intake-and-increased-sales-contributed-to-sharp-improveme,c4090524 (date checked through a search snippet and trade press: medtechdive https://www.medtechdive.com/news/getinge-exits-surgical-perfusion-livanova/738581/ ; ANSM safety notice 2025-04-07 https://ansm.sante.fr/uploads/2025/04/07/20250407-rs-dm-cec-getinge-information-importante-perfusion.pdf).
- **Tender side.** TED search API (expert query, e.g. `buyer-name ~ "Pirkanmaan hyvinvointialue" AND publication-date>=20241020` and full-text `FT ~ "Pihlajalinna"`), with each response cached as JSONL. Fields: publication-number, publication-date, notice-type, buyer-name, notice-title, description-proc, classification-cpv.

## Measured numbers
- **Pihlajalinna series, 2023 to 2026.** Its insider releases about a public outsourcing contract ending: 2 terminations (South Ostrobothnia 30 Aug 2023; Pirkanmaa 23 Oct 2024), plus Jämsä ending at the end of its term on 31 Aug 2025 (no Pihlajalinna release found).
  - Followed by a TED competition for the same service: **1 of 2** terminations (Pirkanmaa, 141 days). South Ostrobothnia took the services in-house (Pihlajalinna profit warning 30 May 2025 cites "earlier transfer of services ... to the county"): a miss.
  - Followed by any TED notice that names the incumbent or covers the same object: **2 of 3** (Pirkanmaa; Jämsä interim direct award).
  - n is tiny. This is a series, not a rate you can rely on.
- **Getinge exit, heart-lung machine consoles.** TED competition notices for CPV 33186000 whose description names a heart-lung or extracorporeal machine (regex in `hlm_rate.py`), deduplicated by buyer and title:

| Half-year | All countries | Without Poland |
|---|---|---|
| 2024H1 | 5 | 5 |
| 2024H2 | 3 | 3 |
| 2025H1 | 6 | 6 |
| 2025H2 | 4 | 3 |
| 2026H1 | 2 | 2 |
| 2026H2 to 26 Nov | 22 | 10 (about 8 real consoles) |

  A 3 to 4x jump about 18 months after the exit, after the phase-out ended in 2025. **None** of the 24 descriptions checked names Getinge or the HL 40, so the link is inferred. Polish hospitals (12 of 22) are probably driven by EU recovery-fund (KPO) money, which confounds the count. 2023 is excluded because old-schema notices have no description in the API.
- **Overall rate across statements that name a public buyer** (checked): 5 statements. Pihlajalinna and Pirkanmaa; Pihlajalinna and South Ostrobothnia; Attendo Finland Q3 2022 report (26 Oct 2022, "terminated the majority of contracts" for care homes, https://www.inderes.dk/releases/attendo-third-quarter-report-2022-more-customers-and-better-market-conditions-in-finland-ahead-of-2023); Attendo Västerås; Attendo Katrineholm and Nyköping. Followed by a TED competition for the same object: **1 of 5 (20%)**, lead 141 days. The Attendo Finland terminations were mostly a pricing lever: contracts were renegotiated at about +30%, and in North Ostrobothnia the termination was withdrawn from 1 Jan 2023 (Kaleva: https://www.kaleva.fi/pohjois-pohjanmaan-hyvinvointialue-ja-attendo-paas/5098122). That is a miss, not a tender.
- **Negative results.**
  - Attendo terminated freedom-of-choice home care in Västerås (17 Mar 2025) and in Katrineholm and Nyköping (18 Sep 2025). LOV has no tender, so the structural rate is 0.
  - Lassila & Tikanoja (13 Dec 2024) and Mitie (H1 FY25 update, 15 Oct 2024) report onerous or non-renewed public contracts without naming the buyers, so they cannot be matched.
  - Arriva/GoCollective Denmark: the trains were handed to DSB on 1 Sep 2026 without a tender. Serco's Caledonian Sleeper went to the public sector in 2023 (not checked in detail).

## Cases
| # | Signal date | Signal URL | Tender date | Tender URL | Days | Link type |
|---|---|---|---|---|---|---|
| 1 | 2024-10-23 14:10 CET, Pihlajalinna insider info: Pirkanmaa proposes to terminate Kolmostien Terveys (Parkano, Kihniö) and "starts preparing a tender" for North Pirkanmaa | https://news.cision.com/pihlajalinna-oyj/r/insider-information--the-wellbeing-services-county-of-pirkanmaa-proposes-to-terminate-pihlajalinna-s,c4055310 | 2025-03-13 | https://ted.europa.eu/en/notice/-/detail/163708-2025 ("Pohjois-Pirkanmaan sosiaali- ja terveyspalvelut ... ensivaiheessa Parkanon ja Kihniön ...") | 141 | same buyer, same object (municipalities named in both); the release announces the tender |
| 1b | 2024-10-28, termination confirmed, end of 2025 | https://news.cision.com/pihlajalinna-oyj/r/insider-information--the-wellbeing-services-county-of-pirkanmaa-terminates-the-complete-outsourcing-,c4057491 | same | same | 136 | same. Outcome: Pihlajalinna won again on 2025-10-27, https://www.inderes.fi/releases/pihlajalinna-oyj-inside-information-pihlajalinna-has-been-selected-as-the-service-provider-for-the-complete-outsourcing-of-services-in-northern-pirkanmaa |
| 2 | June 2023, Central Finland county board decided not to use the 5-year option of the Jämsä contract (end 31 Aug 2025). This is a buyer decision, not a company release; exact date not checked | (Pihlajalinna release not found) | 2025-09-11 | https://ted.europa.eu/en/notice/-/detail/594304-2025 (VEAT: "Jämsän alueen inkontinenssituotteet ... on tuottanut 31.8.2025 asti Pihlajalinna", direct award to Essity) | about 800 from the decision; 11 from the end date | tender text names the incumbent's exit |
| 2b | same | | 2024-11-18 | https://ted.europa.eu/en/notice/-/detail/702134-2024 (multi-dose drug dispensing, Jämsä and Keuruu) | | inferred (same buyer and area) |
| 2c | same | | 2026-02-26 | https://ted.europa.eu/en/notice/-/detail/137530-2026 (cleaning, Jyväskylä and Jämsä) | | inferred |
| 3 | 2023-08-30, Pihlajalinna insider info: South Ostrobothnia proposes terminating Kuusiolinna (Alavus, Kuortane, Soini, Ähtäri), contract to 2030; decided 2023-10-30 | https://news.cision.com/pihlajalinna-oyj/r/insider-information--the-wellbeing-services-county-of-southern-ostrobothnia-proposes-the-termination,c3826432 ; https://news.cision.com/pihlajalinna-oyj/r/insider-information--pihlajalinna-s-complete-outsourcing-agreement-in-the-wellbeing-services-county-,c3865891 | 2026-05-27 | https://ted.europa.eu/en/notice/-/detail/362438-2026 (structural design of the Alavus health and social care centre) | 1001 | inferred. No TED tender for the service itself: taken in-house (**miss**) |
| 4 | 2025-01-28, Getinge Year-End Report: phase-out of surgical perfusion (HL 40 heart-lung machine, HCU 40) | https://news.cision.com/getinge/r/getinge-year-end-report-2024--strong-order-intake-and-increased-sales-contributed-to-sharp-improveme,c4090524 | 2026-08-27 | https://ted.europa.eu/en/notice/-/detail/592576-2026 (Univ.-Klinikum Halle, two heart-lung machines and four ECMO systems) | 576 | inferred (device-type demand; installed base not checked) |
| 4b | same | same | 2026-09-03 | https://ted.europa.eu/en/notice/-/detail/609082-2026 (Univ.-Klinikum Düsseldorf, heart-lung machine) | 583 | inferred |
| 4c | same | same | 2026-10-26 | https://ted.europa.eu/en/notice/-/detail/740918-2026 (Univ.-Klinikum Magdeburg, framework for heart-lung machines and hypothermia units) | 636 | inferred |
| 4d | same | same | 2026-10-12 | https://ted.europa.eu/en/notice/-/detail/703659-2026 (H.G.U. Gregorio Marañón, perfusion platform) | 622 | inferred |
| 4e | same | same | 2026-07-14 | https://ted.europa.eu/en/notice/-/detail/486949-2026 (UZ Brussel, heart-lung machine) | 532 | inferred |
| 4f | same | same | 2026-10-30 | https://ted.europa.eu/en/notice/-/detail/753282-2026 (AZ Delta, heart-lung machines) | 640 | inferred |
| 5 | 2023-10-19, Lapland board proposes terminating the Mehiläinen Länsi-Pohja hospital outsourcing (press: https://www.kaleva.fi/aluehallitus-esittaa-mehilais-ulkoistuksen-irtisan/5970245). Media, not a company release; the contract was amended instead | | 2025-10-31 and 2025-11-21 | https://ted.europa.eu/en/notice/-/detail/722941-2025 (X-ray system, Länsi-Pohja hospital) ; https://ted.europa.eu/en/notice/-/detail/774084-2025 (mammography, Länsi-Pohja hospital) | 743 / 764 | inferred (same buyer, same hospital, medtech). Shown for context only, not counted |

Checked pairs that hold up: **1, 2, 3 (miss)**. Medtech statistical case: **4** (inferred). Fewer than the 10 asked for; the signal does not produce many clean pairs.

## Open predictions
1. **Lapland wellbeing county, Länsi-Pohja hospital (Kemi).** The regional council decided on 24 Nov 2025 to terminate the Mehiläinen Länsi-Pohja outsourcing contract (Yle, 2025-11-25: https://yle.fi/a/74-20195794). Notice was due by end of June 2026 (status not checked), the contract ends at the end of 2027, and the county takes over and downgrades the hospital to primary care. Expected: tenders for imaging and lab equipment, lab services, IT and support services for the hospital during 2027. Contact: Lapin hyvinvointialue procurement; Länsi-Pohja imaging and lab. Medtech-relevant.
2. **Heart-lung machine replacement after Getinge's exit.** The run of tenders continues (22 in 2026H2 so far). The rest of the HL 40 installed base, Nordics included, is expected to tender within 2027. Hospitals not identified; Getinge's service end date not checked.
3. **Medtronic ventilator exit (20 Feb 2024)** (https://news.medtronic.com/Ventilator-Business-Changes-February-2024): replacement ventilator tenders expected around 7 to 10 years of service life after manufacture. Not measured: `FT ~ "Puritan Bennett"` returns mostly consumables and service notices (134 notices, not classified).

Short-lead ones: none found. The Finnish interim direct awards come within days of the contract end date, but that date is known years ahead.

## Other countries (where the same source exists)
- **EU/EEA:** MAR inside-information releases from every listed provider (Attendo, Ambea, Humana, Coor, ISS, L&T, Nobina, Getinge, Philips, Siemens Healthineers).
- **UK:** RNS trading updates (Serco, Capita, Mitie name contract losses but rarely the buyer).
- **US:** Form 8-K Item 1.02 "Termination of a Material Definitive Agreement", filed within 4 business days. The EDGAR full-text search API works without a key (checked): `https://efts.sec.gov/LATEST/search-index?q="Item 1.02" "Termination of a Material Definitive Agreement" county&forms=8-K&dateRange=custom&startdt=2023-01-01&enddt=2026-11-27` gives 904 hits, each with an `items` field. Mostly noise: the buyer filter still needs a government-buyer word list (state Medicaid, Department of, county hospital). Pairing with SAM.gov or state portals was not checked.
- **Japan:** TDnet timely disclosure. Not checked.
- **Medtech exits:** global. FDA and ANSM field-safety notices date the end of production.

## Limits
- In Finland the company release mostly repeats the buyer's own board proposal, published the same day, and Mercell already sells council minutes. Lead over minutes: 0 days.
- Terminations often end in insourcing: 1 of 2 Pihlajalinna terminations.
- Releases that would be useful (onerous contracts, non-renewals) usually do not name the buyer (L&T, Mitie, Capita, Terveystalo Q4 2025 "end of unprofitable outsourcing agreements").
- The Getinge case is confounded by Polish KPO funding and has no shared identifier. The regex misses some notices (e.g. Region Hovedstaden 650309-2026, heart-lung machines, not counted). 2023 has no descriptions in the API.
- Not checked: UK and US pairs, Japan, the Pirkanmaa 2023 VEAT 384167-2023 that mentions Kolmostien Terveys, the exact date of the Jämsä option decision.

## How to rerun
```
cd /tmp   # never inside a download dir
S=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/stock-releases
C=/bulk2/runs/prompthack-viran/work/stock-releases/ted-cache
python3 -I $S/ted_buyer.py $C 'buyer-name ~ "Pirkanmaan hyvinvointialue" AND publication-date>=20241020 AND publication-date<20251031' | grep -i pohjois-pirkan
python3 -I $S/ted_buyer.py $C 'FT ~ "Pihlajalinna" AND buyer-country=FIN AND publication-date>=20230101' | grep veat
python3 -I $S/ted_buyer.py $C 'classification-cpv=33186000 AND publication-date>=20230101' > /dev/null
python3 -I $S/hlm_rate.py $C | head -1        # per-half-year counts (dedupe step done in the REPL; see Measured numbers)
python3 -I $S/show.py $C 594304-2025 163708-2025   # print descriptions
```
