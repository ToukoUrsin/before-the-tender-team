# In-house company loses its in-house status (sidosyksikkö) -> owners must tender

Written 28.11.2026 (research sub-agent, about 40 min). TED API was slow (shared, rate-limited): two queries took 20+ minutes. Everything marked checked was read today on TED or the source page.

## Verdict
PARTIAL: the event is public and dated, and TED shows a clear follow-on wave: 11 buyers published bridge direct awards (VEATs) or tenders whose own text cites Numera/Sarastia's lost in-house status or sale. But only 4 competitive tenders/awards are linked so far (2 by text, 2 same-buyer/inferred), lead time to the real tender is 6-18 months, and the objects are finance, payroll, HR and ICT, not lab or medtech.

## Rule
When a court (Market Court MAO, Supreme Administrative Court KHO) rules that an in-house company is not in-house for an owner, or when the competition authority (KKV) clears a sale of the in-house company's business to a private buyer, flag every owner that buys that service from it. Expect a bridge direct award (VEAT "siirtymäajan suorahankinta") within 0 to 10 months and a competitive tender within 6 to 18 months. The VEAT text itself usually says "until the services are tendered", so the VEAT is a second, sharper signal for the real tender.
Contact: the owner's finance director or HR/payroll director and its procurement unit. Suppliers that benefit: payroll and finance outsourcers (e.g. Administer, Talenom, Accountor, Azets), HR/ERP software vendors.

## Sources (exact, with how the date is known)
- Market Court decision MAO 154/2024, 15.3.2024: Vantaa and Kerava wellbeing county (VAKE) holding 0.04% of Sarastia is not in control, so its HR-services purchases from Sarastia need a tender; contract must end 12 months after the decision is final; EUR 1,000 sanction. Summary: https://ptcs.fi/odotettu-sidosyksikkoasemaa-koskeva-ratkaisu-markkinaoikeudelta/ (date in decision number/date).
- KHO 8.10.2025/2250 (diary 915/2024): appeal refused, so MAO 154/2024 became final 8.10.2025. https://www.kho.fi/paatokset/kho-8-10-2025-2250/ (decision date on page).
- MAO 500/2024 (Varsinais-Suomi wellbeing county): only the five largest of Numera's 300+ owners meet the control test (from search summary, page not opened; "not checked" for date).
- Numera general meeting decided the sale of the municipal business 30.6.2025 (stated in Riihimäki VEAT [436884-2026](https://ted.europa.eu/en/notice/-/detail/436884-2026)); deal announced as insider information June 2025: https://sarastia.fi/administer-ja-numera-palvelut-ovat-sopineet-sarastian-kunta-asiakkaiden-talous-palkka-ja-ohjelmistoliiketoiminnan-ostamisesta/ ; Numera has 276 owners (municipalities, municipal companies, wellbeing counties): https://www.administer.fi/ajankohtaista/uutiset/administerin-historian-suurin-yrityskauppa-sarastian-kunta-asiakasliiketoiminta-osaksi-konsernia/
- KKV merger clearance KKV/1048/14.00.10/2025, 15.12.2025 (municipal customer business): https://kkv.fi/paatokset/vireilla-olevat-yrityskaupat/kkv-1048-14-00-10-2025 ; KKV/67/14.00.10/2026, notified 20.1.2026, cleared 30.1.2026 (wellbeing-county business). KKV writes that, regardless of the deal, Numera can no longer be in-house for a large share of its owners, so counties must tender finance and payroll or produce in-house: https://www.kkv.fi/paatokset/kilpailuasiat/yrityskauppavalvonta/kkv-67-14-00-10-2026/ (dates on page, checked).
- Deal closed 31.3.2026, business moved to the new Sarastia Oy (Administer subsidiary) 1.4.2026: https://www.sttinfo.fi/announcement/71926813?publisherId=69819028&lang=fi
- Kouvola VEAT [740280-2026](https://ted.europa.eu/en/notice/-/detail/740280-2026) states Numera's in-house status is considered to have ended at the end of 2025, among other reasons because the outside-sales limits were exceeded (hankintalaki 15 §).
- Second company: KHO:2026:76, 29.9.2026: Tiera Oy (ICT service company owned by hundreds of public bodies) is NOT in-house for Lohja (1.5% stake, no board seat); MAO 549/2025 of 10.10.2025 reversed. https://www.kho.fi/paatokset/kho202676/ (checked).
- Notices: TED search API, queries FT~"Sarastia", FT~"Numera", FT~"sidosyksikkö*" (FI), FT~"Administer" (FI), filtered locally for finance/payroll/HR text.

- Law change: hankintalaki amendment 519/2026 (HE 2/2026), in force 18.6.2026. In-house company may serve only owners with at least 10% of its shares; existing contracts may run to 30.6.2027 (main transition date per Kuntaliitto/Waselius, sources differ, see https://www.kuntaliitto.fi/yleiskirjeet/2026/hankintalain-muutoksen-toimeenpano-kunnissa and https://www.waselius.fi/news/2026/08/hankintalaki-muuttui-sidosyksikkohankinnoille-selkea-raja/); health-care in-house entities until 1.7.2029; buyers had to notify the State Treasury (Valtiokonttori) of in-house contracts by 30.9.2026 (whether that list is public: not checked). Kouvola VEAT [740280-2026](https://ted.europa.eu/en/notice/-/detail/740280-2026) cites this reform.
- Heinola news 26.11.2026: Provincia Oy (in-house finance/HR company of Päijät-Häme and Kanta-Häme) can keep only owners with >=10%; Heinola and 8 other minority owners run a joint tender, market dialogue started 25.11.2026, tender spring 2027, new provider chosen by 30.6.2027, switch by 31.12.2028. https://www.heinola.fi/ajankohtaista/talous-ja-henkilostohallinnon-palveluiden-hankintaprosessi-kaynnistetty/ (checked).

## Measured numbers
- TED notices whose text cites the Numera/Sarastia status change or sale, finance/payroll/HR, 2025-2026: 18 notices from 11 buyers (Länsi-Uusimaa county, Espoo, Järvenpää, Kerava, Pori, Riihimäki, Pälkäne, HSL, Satakunta county, Kouvola, plus Kotka and Kotka-Hamina consortium by inference). Out of 276 Numera owners that is about 4% on TED; small owners publish below EU threshold on Hilma only (not checked).
- Of 10 buyers that published a bridge VEAT, 2 have a competitive finance/payroll/HR tender on TED by 28.11.2026 (Länsi-Uusimaa, before the VEAT; Kotka, inferred). 8 are open.
- All Finnish TED notices with finance/payroll CPV (79211*, 79200000, 79210000 etc.) since 1.6.2025: about 150 with a finance/HR title; at least 25 municipal ones in 2026. Only those listed in Cases cite the in-house change in the fields fetched (title, description); many 2026 municipal tenders (Tuusula, Nurmijärvi, Hattula, Siuntio, Muurame, Suonenjoki, Sipoo, Inari, Salo) have no such text in those fields, so whether they were Numera customers is not checked.
- Lag from KKV clearance 15.12.2025 to VEATs: Espoo 94 d, Länsi-Uusimaa 101 d, Kerava 116 d, Kotka 116 d, Pori 119 d, Kotka-Hamina 140 d, Järvenpää 28 d, Riihimäki 192 d, Satakunta 291 d, Kouvola 315 d. Median about 116 days. Most VEATs cluster around the 1.4.2026 transfer date.
- Lag from court ruling to tender: VAKE MAO 15.3.2024 -> not checked whether VAKE tendered HR services (not found on TED in this run).
- Tenders with no such signal: not measured (needs all FI finance/payroll tenders, CPV 79211*, query was still running when time ran out).

## Cases
| Signal | Signal date | Signal URL | Notice | Notice date | Days | Link type |
|---|---|---|---|---|---|---|
| Numera/Sarastia deal + lost status | 15.12.2025 (KKV) | https://kkv.fi/paatokset/vireilla-olevat-yrityskaupat/kkv-1048-14-00-10-2025 | Kerava VEAT, finance and payroll, says tender follows | 10.4.2026 | 116 | text names signal (KKV date) | 
| same | 15.12.2025 | same | Kerava VEAT [255293-2026](https://ted.europa.eu/en/notice/-/detail/255293-2026) | 15.4.2026 | 121 | text names signal |
| same + MAO/KHO rulings | 15.12.2025 | same | Pori VEAT [249441-2026](https://ted.europa.eu/en/notice/-/detail/249441-2026) | 13.4.2026 | 119 | text names signal (MAO, KHO) |
| same | 15.12.2025 | same | Pori VEAT [391238-2026](https://ted.europa.eu/en/notice/-/detail/391238-2026) | 8.6.2026 | 175 | text names signal |
| same | 15.12.2025 | same | Riihimäki VEAT [436884-2026](https://ted.europa.eu/en/notice/-/detail/436884-2026) "until the services are tendered" | 25.6.2026 | 192 | text names signal (KKV date, Numera AGM 30.6.2025) |
| same | 15.12.2025 | same | Länsi-Uusimaa county VEAT [208398-2026](https://ted.europa.eu/en/notice/-/detail/208398-2026) "in-house basis ends" | 26.3.2026 | 101 | text names signal |
| same | 15.12.2025 | same | Espoo VEAT HR/payroll system [190760-2026](https://ted.europa.eu/en/notice/-/detail/190760-2026), award [297382-2026](https://ted.europa.eu/en/notice/-/detail/297382-2026) | 19.3.2026 | 94 | text names Sarastia; same buyer same object |
| same | 15.12.2025 | same | Kotka VEAT finance services [246622-2026](https://ted.europa.eu/en/notice/-/detail/246622-2026) | 10.4.2026 | 116 | inferred (same object, same week as Kerava; text not read) |
| same | 15.12.2025 | same | Kotka-Hamina education consortium VEAT [302317-2026](https://ted.europa.eu/en/notice/-/detail/302317-2026) | 4.5.2026 | 140 | inferred (text not read) |
| same | 15.12.2025 | same | Satakunta county VEAT, Sarastia365 ERP [678402-2026](https://ted.europa.eu/en/notice/-/detail/678402-2026) | 2.10.2026 | 291 | text names in-house origin |
| same (status ended end-2025, outside-sales limit) | 15.12.2025 | same | Kouvola VEAT [740280-2026](https://ted.europa.eu/en/notice/-/detail/740280-2026), says finance services will be tendered "as soon as possible" | 26.10.2026 | 315 | text names signal |
| Numera sale + status | 30.6.2025 (AGM) / 15.12.2025 | Sarastia press release above | HSL competitive award, finance and HR services [656353-2026](https://ted.europa.eu/en/notice/-/detail/656353-2026) | 23.9.2026 | 282 from KKV | text names signal (competitive tender, CN date not checked) |
| Numera sale + status | 15.12.2025 | KKV URL above | Järvenpää VEAT [18641-2026](https://ted.europa.eu/en/notice/-/detail/18641-2026) "to secure continuity" | 12.1.2026 | 28 | text names signal (KKV date, AGM 30.6.2025) |
| Numera sale (Pälkäne market consultation names Sarastia365 systems in use) | 15.12.2025 | KKV URL above | Pälkäne market consultation [232846-2026](https://ted.europa.eu/en/notice/-/detail/232846-2026) 3.4.2026 -> competitive tender [710211-2026](https://ted.europa.eu/en/notice/-/detail/710211-2026) | 14.10.2026 | 303 (194 from consultation) | same buyer same object; consultation text names Sarastia |
| Kotka bridge VEAT [246622-2026](https://ted.europa.eu/en/notice/-/detail/246622-2026) | 10.4.2026 | TED | Kotka HR and payroll services tender [568459-2026](https://ted.europa.eu/en/notice/-/detail/568459-2026), [616818-2026](https://ted.europa.eu/en/notice/-/detail/616818-2026) | 17.8.2026 | 129 | inferred (same buyer, neighbouring object; Kotka's link to Numera not read in text) |
| Law 519/2026, 10% owner rule (in force 18.6.2026) | 18.6.2026 | https://www.kuntaliitto.fi/yleiskirjeet/2026/hankintalain-muutoksen-toimeenpano-kunnissa | Salpaus education consortium payroll tender [774305-2026](https://ted.europa.eu/en/notice/-/detail/774305-2026), text: current provider Provincia Oy (in-house) | 6.11.2026 | 141 | text names in-house provider; reason (10% rule) inferred |
| HSL market dialogue (Hilma 2026-055731) | 27.8.2026 | Hilma (not opened) | HSL award [656353-2026](https://ted.europa.eu/en/notice/-/detail/656353-2026) | 23.9.2026 | 27 | text names signal |
| Numera in-house status (MAO 2024 rulings) | 15.3.2024 (MAO 154/2024) | ptcs.fi summary | Länsi-Uusimaa county market dialogue [541616-2025](https://ted.europa.eu/en/notice/-/detail/541616-2025) 19.8.2025, HR/payroll system tender [633631-2025](https://ted.europa.eu/en/notice/-/detail/633631-2025) 29.9.2025, [675089-2025](https://ted.europa.eu/en/notice/-/detail/675089-2025), purchase-invoice system [834421-2025](https://ted.europa.eu/en/notice/-/detail/834421-2025) 16.12.2025 | 19.8.2025 | 522 | inferred (texts name Sarastia as current provider; ruling concerned VAKE, not Länsi-Uusimaa) |

## Open predictions
1. Bridge VEATs that promise a tender, no competitive tender found yet on TED (28.11.2026): Kerava, Pori, Riihimäki, Järvenpää, Kouvola ("as soon as possible"), Kotka-Hamina consortium, Satakunta county (D365 ERP), Espoo (HR system), Länsi-Uusimaa (finance basic functions). Window: Q1 2027 for Kouvola, Oct 2026-Oct 2027 for the rest. Watch CPV 79211000/79211110/79200000/48450000 from these buyers.
2. Heinola-led joint tender of Provincia's minority owners (Heinola, Päijät-Häme Regional Council and 5+ municipalities): market dialogue now (25.11.2026), tender spring 2027. Short lead, public news. 
3. Every owner holding <10% of any in-house company (Numera's ~265 other owners, Provincia, Tiera, Monetra, KuntaPro and others): existing contracts may run to 30.6.2027, so tenders cluster in Dec 2026-Jun 2027. Owner shares are in each company's annual report and in owners' group accounts; not collected here.
4. Health-care in-house companies get to 1.7.2029 (date per Kuntaliitto/Waselius; the Finance Committee report of 27.5.2026 limited the 10% rule to limited companies with direct ownership, final text not read). Fimlab Laboratoriot Oy (in-house laboratory company): main owners Pirkanmaa, Kanta-Häme, Central Finland, Päijät-Häme and Ostrobothnia counties; smaller owners Satakunta, Varsinais-Suomi and Etelä-Pohjanmaa counties and NordLab (https://fimlab.fi/en/fimlab-as-a-company/, checked by search summary; exact shares not checked). If a smaller owner is under 10%, it must tender laboratory services or raise its stake before 1.7.2029; lab-instrument and reagent suppliers would follow the new lab operator. For Viran's clients the interesting ones are laboratory and device-service companies owned by several wellbeing counties (e.g. Fimlab Laboratoriot, Istekki); minority owners below 10% would have to tender lab services or device maintenance. Ownership shares and any follow-up: not checked. This is the medtech hook and the next thing to verify.
5. Tiera Oy (KHO:2026:76, 29.9.2026): owners without a board seat cannot buy ICT directly; Lohja and Pori land-use system first. Not matched to a notice yet.

## Other countries (from law; cases not checked)
- EU-wide: Art. 12 of Directive 2014/24 (80% activity test, joint control). Any national court ruling denying Teckal status has the same effect.
- Sweden: LOU 3 kap. 12-17 §§ (Teckal); förvaltningsrätt rulings and Konkurrensverket cases. Not checked.
- Spain: encargos a medios propios (LCSP art. 32); a medio propio that fails the 80% test loses status, and encargos are published on PLACSP. Not checked.
- Italy: in-house register at ANAC (art. 192 d.lgs. 50/2016, now d.lgs. 36/2023 art. 7) and d.lgs. 201/2022 reviews of local public services. Not checked.
- Germany: Inhouse-Vergabe under § 108 GWB; Vergabekammer decisions are published. Not checked.

## Where to get the owner register automatically
- KKV research report 2/2024 on the in-house market (list of in-house companies and owner structure): https://www.kkv.fi/uploads/sites/2/2024-02-sidosyksikkomarkkina-versio-9-2024.pdf (not opened).
- Owner shares: each in-house company's annual report; each owner's group accounts (konsernitilinpäätös) list share percentages.
- Buyers had to report in-house contracts to Valtiokonttori by 30.9.2026; if published, this is the ready-made list of contracts at risk (not checked).

## Limits
- Not lab or medtech. The signal is about back-office and ICT services.
- Most follow-ups are bridge direct awards, not open tenders; the open tender is the real prize and comes 6-18 months later.
- TED only shows above-threshold notices; small owners publish on Hilma only (not checked).
- Owner list of Numera (276) not retrieved, so the hit rate per owner is not measured.

## How to rerun
```
PY=/bulk2/runs/prompthack-viran/venv/bin/python
S=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/inhouse-loss
D=/bulk2/runs/prompthack-viran/work/inhouse-loss/ted
$PY -I $S/tedc.py 'FT~"Sarastia" AND publication-date>=20240101' $D/sarastia.json
$PY -I $S/tedc.py 'FT~"Numera" AND publication-date>=20240601' $D/numera.json
$PY -I $S/tedc.py 'FT~"sidosyksikkö*" AND buyer-country=FIN AND publication-date>=20250101' $D/sidos.json
$PY -I $S/tedc.py 'FT~"Administer" AND buyer-country=FIN AND publication-date>=20250101' $D/administer.json
$PY -I $S/tedc.py '(classification-cpv IN (79211000 79211100 79211110 79211120 79211200 79200000 79210000 79212000 79221000 79631000 79410000)) AND buyer-country=FIN AND publication-date>=20240101' $D/cpvfin.json
$PY -I $S/cpvlist.py $D/cpvfin.json 2025-06-01     # finance/HR tenders, flags NUM/SID/SIIRT
$PY -I $S/snip.py $D/cpvfin.json 18641-2026,232846-2026,774305-2026   # text around provider names
$PY -I $S/filt.py $D/sarastia.json $D/sidos.json $D/administer.json $D/numera.json
```
