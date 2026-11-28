# Nordic device-level procurement and investment plans → TED tenders

Worked 2026-11-28. Everything was checked today against the local TED copy (/bulk2/runs/prompthack-viran/ted/notices), unless it is marked "not checked". This file extends fi-device-investments.md (Finland: 16 pairs) and portal-lag-exhaust.md (VGR: 29 pairs) and does not redo them.

## Verdict
**PROVEN** for Swedish regions that publish a procurement plan by quarter (Region Skåne and Region Halland): 65 new plan-row → TED pairs (57 distinct tenders), median lead 247 days, and no tender came before its plan. **DEAD** for Norwegian board approvals (they come after the tender) and for the Danish and most Finnish budget documents (totals or categories only).

## Rule
1. Every year, fetch the procurement plan PDF ("upphandlingsplan") from each Swedish region that publishes one: Skåne yearly in January; Halland, a two-year plan, in January.
2. Keep the rows in the medical-technology and laboratory sections (Skåne categories MT, Lab and "NSx MT Lab"; Halland sections 10.01–10.04 and the device rows in 07). Each row names one device type and the quarter the tender is planned to start.
3. Every row is a prediction: this region will publish a tender for this device, usually within 3 to 12 months of the planned quarter. Rows marked "*" in Skåne have been carried over from the year before and are slower and less certain.
4. Alert a client 2 quarters before the planned quarter. A "remiss" or RFI PIN on TED with the same name is the second step and usually comes 1 to 4 months before the call for competition.
5. The plan is not the full list: in 2025, the 2025 plan covered 14 of the 46 Skåne device and lab tenders on TED (30%). So use it as an early warning for the rows it lists, not as a complete forecast.

## Sources
| Source | URL | How it is dated | Device rows |
|---|---|---|---|
| Region Skåne Upphandlingsplan 2024 | http://web.archive.org/web/20240425110914/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2024.pdf | first Wayback capture 2024-04-25 (PDF created 2024-03-15) | 30 |
| Region Skåne Upphandlingsplan 2025 | http://web.archive.org/web/20250218101642/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2025.pdf | Wayback 2025-02-18 (PDF 2025-01-17) | 26 |
| Region Skåne Upphandlingsplan 2026 | http://web.archive.org/web/20260120181106/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2026.pdf | Wayback 2026-01-20 (PDF 2026-01-19) | 18 MT/lab rows, plus consumables |
| Region Halland Upphandlingsplan 2024–25 | https://www.regionhalland.se/download/18.9b316b518fa43314f345503/1716540104470/Upphandlingsplan_2024-25.pdf | upload timestamp in the URL, 1716540104470 = 2024-05-24 (Wayback 2024-06-02) | 55 in section 10, 12 in section 07 |
| Region Halland Upphandlingsplan 2025–26 | https://www.regionhalland.se/download/18.4f9e503c1948379e6054eb2a/1737453354934/Upphandlingsplan_2025-26.pdf | URL timestamp 2025-01-21 | 52 / 15 |
| Region Halland Upphandlingsplan 2026–27 | https://www.regionhalland.se/download/18.21debff419bfc8effc06a780/1769593457899/Upphandlingsplan_2026_27.pdf | URL timestamp 2026-01-28 (Wayback 2026-05-20) | 55 / 21 |
| Region Syddanmark, "Godkendelse af medicotekniske anskaffelser 2025" (sag 25/14723, committee meeting 2025-04-04) | https://dagsordener-referater.regionsyddanmark.dk/pdf/GetDagsorden/a441cbc4-41a7-46cc-9099-e44ee5af6b44 | meeting date | categories only: lab system, dose planning, whole-genome sequencing, defibrillators, telemetry, haematology analysers |
| Region Nordjylland, apparatur pool 2026 | regionsraad agenda (dl3/rn_dag) | meeting date | totals by hospital only (AUH 87 MDKK, RHN 12, DPV 1) |
| Pohjanmaan hyvinvointialue, hallitus 17.11.2025 § 216 | https://ovph-d10julk.oncloudos.com/kokous/2025649-7.PDF | meeting date | SPECT-CT replacement 2027 (1.7 M€); heart-unit fluoroscopy 2028 (1.5 M€); CT Pietarsaari 2028 (0.63 M€) |
| Keski-Pohjanmaa (Soite), investment plan 2026–2029, valtuusto 16.12.2024 | https://kpshp-hva.oncloudos.com/kokous/2024861-12-72584.PDF | meeting date | gamma camera / SPECT 2026 (1.2 M€); CT 2027 (1.5 M€) |
| OUS (Oslo universitetssykehus) økonomisk langtidsplan 2027–2030, appendix | dl5/ous2730 (board papers 2026-04-23) | meeting date | PET/CT to be replaced (moved from Ullevål to Radiumhospitalet); fleet renewal of EEG, CTG, infusion pumps, spirometry, incubators |
| UNN board cases (Helse Nord investments over 10 MNOK) | 29/2025 (2025-04-29), 104/2024 (2024-12-17) | meeting date | approval comes after the tender: radiotherapy CN 174748-2025 on 2025-03-18, 42 days before the board case; angio award 39973-2025 |

## Measured numbers
- **Pairs:** 65 plan rows → 57 distinct TED notices. Region Skåne 34 (31 tenders); Region Halland 31 (26 tenders).
- **Link types:** 44 "tender names the signal" (same device wording, same buyer); 20 "same buyer + same object"; 1 inferred. No case shares an exact identifier, because the plans carry no reference numbers.
- **Lead from public plan to TED notice:** median 247 days, range 3–932. 16 of 65 came within 120 days. No negative leads.
  - Skåne by plan: 2024 median 286 days (n=16); 2025: 259.5 (n=14); 2026: 175 (n=4, still running).
  - Halland by plan: 2024/25 median 292.5 days (n=14); 2025/26: 248 (n=9); 2026/27: 116 (n=8, still running).
- **Hit rate in Skåne** (plan rows that reached TED):
  - 2024 plan: 17/30 = 57% hard, including 1 result-only notice; 23/30 = 77% with 6 inferred.
  - 2025 plan: 14/26 = 54% hard; 18/26 = 69% with inferred.
- **Hit rate in Halland:** about 22% of section-10 rows, 2024/25 plan (12/55). Many Halland rows are small purchases below the EU threshold and are published only on Swedish portals (e-Avrop, Visma), which were not checked.
- **Coverage (recall):** in the year after the 2025 Skåne plan, 46 distinct Skåne competition procedures on TED had a device CPV (33*, excluding 336*, or 38*). 14 of them were plan rows: 30%.
- **Leads are lower bounds:** each PDF was created 0–4 months before the date used here, and the Wayback capture may be later than the real publication.
- **Denmark, Region Syddanmark, as a check:** sequencing VEAT 374190-2025 came 68 days after the 2025-04-04 decision, but PIN 51184-2025 (2025-01-24) was already earlier. The defibrillator CN 35461-2025 (2025-01-17) came before the decision. So Denmark is weak.

## Cases
Signal date = the date the plan was public, as described under Sources. Days = TED publication date minus signal date.

| Buyer | Plan | Plan row (planned quarter) | Signal date | Signal URL | TED date | TED URL | Days | Link type — evidence |
|---|---|---|---|---|---|---|---|---|
| Region Halland | 2024/25 | Kardiologiska ultraljud (2025:3) | 2024-05-24 | https://www.regionhalland.se/download/18.9b316b518fa43314f345503/1716540104470/Upphandlingsplan_2024-25.pdf | 2024-09-10 | https://ted.europa.eu/en/notice/-/detail/543589-2024 | 109 | same buyer + same object — same object (Kärl och Kardiologiska Ultraljud), came 1 year before planned quarter |
| Region Halland | 2024/25 | Flödescytometer - analysinstrument (2024:3) | 2024-05-24 | https://www.regionhalland.se/download/18.9b316b518fa43314f345503/1716540104470/Upphandlingsplan_2024-25.pdf | 2024-10-08 | https://ted.europa.eu/en/notice/-/detail/604307-2024 | 137 | tender names the signal — exact title |
| Region Halland | 2024/25 | Borr och såg (2024:2) | 2024-05-24 | https://www.regionhalland.se/download/18.9b316b518fa43314f345503/1716540104470/Upphandlingsplan_2024-25.pdf | 2024-12-09 | https://ted.europa.eu/en/notice/-/detail/750312-2024 | 199 | tender names the signal — exact (Borr och sågutrustning för ortopedisk verksamhet) |
| Region Halland | 2024/25 | CPAP-utrustning obstruktiv sömnapnésyndrom (OSAS) (2024:4) | 2024-05-24 | https://www.regionhalland.se/download/18.9b316b518fa43314f345503/1716540104470/Upphandlingsplan_2024-25.pdf | 2025-01-10 | https://ted.europa.eu/en/notice/-/detail/15627-2025 | 231 | tender names the signal — exact (CPAP-utrustning inkl. distansmonitorering ...) |
| Region Halland | 2024/25 | Disk- och Spoldesinfektorer (2025:2) | 2024-05-24 | https://www.regionhalland.se/download/18.9b316b518fa43314f345503/1716540104470/Upphandlingsplan_2024-25.pdf | 2025-01-24 | https://ted.europa.eu/en/notice/-/detail/50322-2025 | 245 | tender names the signal — exact title |
| Region Halland | 2024/25 | Scanning digital patologi, inklusive bildanalyssystem (2024:1) | 2024-05-24 | https://www.regionhalland.se/download/18.9b316b518fa43314f345503/1716540104470/Upphandlingsplan_2024-25.pdf | 2025-01-28 | https://ted.europa.eu/en/notice/-/detail/57716-2025 | 249 | tender names the signal — exact (Skanner, digital patologi) |
| Region Halland | 2024/25 | Instrument för automatisk resistensbestämning (2024:4) | 2024-05-24 | https://www.regionhalland.se/download/18.9b316b518fa43314f345503/1716540104470/Upphandlingsplan_2024-25.pdf | 2025-03-07 | https://ted.europa.eu/en/notice/-/detail/150588-2025 | 287 | tender names the signal — exact (Automatiserad resistensbestämning) |
| Region Halland | 2024/25 | Sjukhussängar o Madrasser, Sängbord och tillbehör (2025:2) | 2024-05-24 | https://www.regionhalland.se/download/18.9b316b518fa43314f345503/1716540104470/Upphandlingsplan_2024-25.pdf | 2025-03-18 | https://ted.europa.eu/en/notice/-/detail/173592-2025 | 298 | tender names the signal — exact title |
| Region Halland | 2024/25 | Utrustning för flexibel endoskopi (2024:4) | 2024-05-24 | https://www.regionhalland.se/download/18.9b316b518fa43314f345503/1716540104470/Upphandlingsplan_2024-25.pdf | 2025-04-03 | https://ted.europa.eu/en/notice/-/detail/214855-2025 | 314 | tender names the signal — exact (Flexibel Endoskopi) |
| Region Halland | 2024/25 | Koagulationsinstrument (2025:3) | 2024-05-24 | https://www.regionhalland.se/download/18.9b316b518fa43314f345503/1716540104470/Upphandlingsplan_2024-25.pdf | 2025-09-22 | https://ted.europa.eu/en/notice/-/detail/616492-2025 | 486 | tender names the signal — exact title |
| Region Halland | 2024/25 | Läkemedelsvagnar och POC-vagnar (2025:1) | 2024-05-24 | https://www.regionhalland.se/download/18.9b316b518fa43314f345503/1716540104470/Upphandlingsplan_2024-25.pdf | 2025-09-24 | https://ted.europa.eu/en/notice/-/detail/625187-2025 | 488 | same buyer + same object — same object (Läkemedelsvagnar) |
| Region Halland | 2024/25 | EKG-apparat (2024:4) | 2024-05-24 | https://www.regionhalland.se/download/18.9b316b518fa43314f345503/1716540104470/Upphandlingsplan_2024-25.pdf | 2025-09-25 | https://ted.europa.eu/en/notice/-/detail/627873-2025 | 489 | same buyer + same object — same object (Vilo-EKG utrustning) |
| Region Halland | 2024/25 | OCT ögonbottenkamera (2024:3) | 2024-05-24 | https://www.regionhalland.se/download/18.9b316b518fa43314f345503/1716540104470/Upphandlingsplan_2024-25.pdf | 2025-09-26 | https://ted.europa.eu/en/notice/-/detail/629909-2025 | 490 | tender names the signal — exact (RFI PIN 204562-2025 on 2025-03-31 first) |
| Region Halland | 2024/25 | Lungfysiologiska undersökningar (avancerade) (2024:4) | 2024-05-24 | https://www.regionhalland.se/download/18.9b316b518fa43314f345503/1716540104470/Upphandlingsplan_2024-25.pdf | 2026-07-07 | https://ted.europa.eu/en/notice/-/detail/466337-2026 | 774 | same buyer + same object — same object (Avancerad lungfunktionsutrustning) |
| Region Halland | 2025/26 | Disk- och Spoldesinfektorer (2025:3) | 2025-01-21 | https://www.regionhalland.se/download/18.4f9e503c1948379e6054eb2a/1737453354934/Upphandlingsplan_2025-26.pdf | 2025-01-24 | https://ted.europa.eu/en/notice/-/detail/50322-2025 | 3 | tender names the signal — exact title |
| Region Halland | 2025/26 | G-båge biplan (2025:3) | 2025-01-21 | https://www.regionhalland.se/download/18.4f9e503c1948379e6054eb2a/1737453354934/Upphandlingsplan_2025-26.pdf | 2025-02-12 | https://ted.europa.eu/en/notice/-/detail/95661-2025 | 22 | tender names the signal — exact (voluntary ex-ante transparency notice = direct award; PIN 42158-2025 on 2025-01-21) |
| Region Halland | 2025/26 | Läkemdelsvagnar och POC-vagnar (2025:3) | 2025-01-21 | https://www.regionhalland.se/download/18.4f9e503c1948379e6054eb2a/1737453354934/Upphandlingsplan_2025-26.pdf | 2025-09-24 | https://ted.europa.eu/en/notice/-/detail/625187-2025 | 246 | same buyer + same object — same object |
| Region Halland | 2025/26 | EKG-apparater (2025:4) | 2025-01-21 | https://www.regionhalland.se/download/18.4f9e503c1948379e6054eb2a/1737453354934/Upphandlingsplan_2025-26.pdf | 2025-09-25 | https://ted.europa.eu/en/notice/-/detail/627873-2025 | 247 | same buyer + same object — same object (Vilo-EKG) |
| Region Halland | 2025/26 | OCT ögonbottenkamera (2025:3) | 2025-01-21 | https://www.regionhalland.se/download/18.4f9e503c1948379e6054eb2a/1737453354934/Upphandlingsplan_2025-26.pdf | 2025-09-26 | https://ted.europa.eu/en/notice/-/detail/629909-2025 | 248 | tender names the signal — exact title |
| Region Halland | 2025/26 | D-dimer-apparatur för patientnära analys (2025:4) | 2025-01-21 | https://www.regionhalland.se/download/18.4f9e503c1948379e6054eb2a/1737453354934/Upphandlingsplan_2025-26.pdf | 2025-11-14 | https://ted.europa.eu/en/notice/-/detail/754873-2025 | 297 | tender names the signal — exact (D-dimer för patientnära analys) |
| Region Halland | 2025/26 | CPAP Neonatal (2026:3) | 2025-01-21 | https://www.regionhalland.se/download/18.4f9e503c1948379e6054eb2a/1737453354934/Upphandlingsplan_2025-26.pdf | 2025-11-18 | https://ted.europa.eu/en/notice/-/detail/762660-2025 | 301 | tender names the signal — exact (CPAP för neonatalvård) |
| Region Halland | 2025/26 | Stel endoskopi (2026:2) | 2025-01-21 | https://www.regionhalland.se/download/18.4f9e503c1948379e6054eb2a/1737453354934/Upphandlingsplan_2025-26.pdf | 2026-02-09 | https://ted.europa.eu/en/notice/-/detail/92240-2026 | 384 | tender names the signal — exact title |
| Region Halland | 2025/26 | Lungfysiologiska undersökningar (avancerade) (2025:4) | 2025-01-21 | https://www.regionhalland.se/download/18.4f9e503c1948379e6054eb2a/1737453354934/Upphandlingsplan_2025-26.pdf | 2026-07-07 | https://ted.europa.eu/en/notice/-/detail/466337-2026 | 532 | same buyer + same object — same object |
| Region Halland | 2026/27 | Nutritionspumpar (2026:2) | 2026-01-28 | https://www.regionhalland.se/download/18.21debff419bfc8effc06a780/1769593457899/Upphandlingsplan_2026_27.pdf | 2026-03-05 | https://ted.europa.eu/en/notice/-/detail/155170-2026 | 36 | tender names the signal — exact (Nutritionspumpar och sondmatningsaggregat) |
| Region Halland | 2026/27 | Ultraljud (2026:1) | 2026-01-28 | https://www.regionhalland.se/download/18.21debff419bfc8effc06a780/1769593457899/Upphandlingsplan_2026_27.pdf | 2026-05-05 | https://ted.europa.eu/en/notice/-/detail/307613-2026 | 97 | inferred — same object (Avancerad ultraljud röntgen), inferred-strength |
| Region Halland | 2026/27 | Allergiinstrument (2026:4) | 2026-01-28 | https://www.regionhalland.se/download/18.21debff419bfc8effc06a780/1769593457899/Upphandlingsplan_2026_27.pdf | 2026-05-12 | https://ted.europa.eu/en/notice/-/detail/324963-2026 | 104 | tender names the signal — exact title (Allergiinstrument) |
| Region Halland | 2026/27 | Dentala behandlingsenheter (2026:2) | 2026-01-28 | https://www.regionhalland.se/download/18.21debff419bfc8effc06a780/1769593457899/Upphandlingsplan_2026_27.pdf | 2026-05-22 | https://ted.europa.eu/en/notice/-/detail/353071-2026 | 114 | tender names the signal — exact (Dentala behandlingsstolar och dental inredning) |
| Region Halland | 2026/27 | PCR-instrument (2026:2) | 2026-01-28 | https://www.regionhalland.se/download/18.21debff419bfc8effc06a780/1769593457899/Upphandlingsplan_2026_27.pdf | 2026-05-26 | https://ted.europa.eu/en/notice/-/detail/356075-2026 | 118 | same buyer + same object — same object (Kassettbaserat PCR-system för snabbdiagnostik) |
| Region Halland | 2026/27 | Intraorala scanners (2026:4) | 2026-01-28 | https://www.regionhalland.se/download/18.21debff419bfc8effc06a780/1769593457899/Upphandlingsplan_2026_27.pdf | 2026-08-24 | https://ted.europa.eu/en/notice/-/detail/581768-2026 | 208 | tender names the signal — exact (Intraoral 3D-skanner) |
| Region Halland | 2026/27 | Digitala röntgensensorer och sensorboxar (2026:3) | 2026-01-28 | https://www.regionhalland.se/download/18.21debff419bfc8effc06a780/1769593457899/Upphandlingsplan_2026_27.pdf | 2026-09-11 | https://ted.europa.eu/en/notice/-/detail/628171-2026 | 226 | tender names the signal — exact (Röntgensensorer) |
| Region Halland | 2026/27 | Dialysmaterial (2026:4) | 2026-01-28 | https://www.regionhalland.se/download/18.21debff419bfc8effc06a780/1769593457899/Upphandlingsplan_2026_27.pdf | 2026-09-21 | https://ted.europa.eu/en/notice/-/detail/650043-2026 | 236 | same buyer + same object — same object (Dialyskatetrar, fistelkanyler och övrigt dialysförbrukningsmaterial) |
| Region Skåne | 2024 | Autoklaver (Q1) | 2024-04-25 | http://web.archive.org/web/20240425110914/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2024.pdf | 2024-05-10 | https://ted.europa.eu/en/notice/-/detail/274505-2024 | 15 | tender names the signal — exact title |
| Region Skåne | 2024 | Flödescytometer (Q1) | 2024-04-25 | http://web.archive.org/web/20240425110914/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2024.pdf | 2024-05-21 | https://ted.europa.eu/en/notice/-/detail/296387-2024 | 26 | tender names the signal — exact title |
| Region Skåne | 2024 | Bärbar sprutpump (Q1) | 2024-04-25 | http://web.archive.org/web/20240425110914/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2024.pdf | 2024-07-08 | https://ted.europa.eu/en/notice/-/detail/405289-2024 | 74 | tender names the signal — exact title |
| Region Skåne | 2024 | Dematoskopidokumentation (Q1) | 2024-04-25 | http://web.archive.org/web/20240425110914/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2024.pdf | 2024-12-12 | https://ted.europa.eu/en/notice/-/detail/760983-2024 | 231 | same buyer + same object — same object (helkroppsfotografering inkl. dermatoskopi) |
| Region Skåne | 2024 | Komponentsframställningssystem (samupphandling andra regioner) (Q1) | 2024-04-25 | http://web.archive.org/web/20240425110914/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2024.pdf | 2024-12-20 | https://ted.europa.eu/en/notice/-/detail/785705-2024 | 239 | same buyer + same object — same object (Automatiserat komponentframställningssystem) |
| Region Skåne | 2024 | Mobil c-båge (Q1) | 2024-04-25 | http://web.archive.org/web/20240425110914/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2024.pdf | 2024-12-23 | https://ted.europa.eu/en/notice/-/detail/790388-2024 | 242 | tender names the signal — exact title |
| Region Skåne | 2024 | Färg- och monteringsinstrument till cytologi (Q3) | 2024-04-25 | http://web.archive.org/web/20240425110914/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2024.pdf | 2025-01-14 | https://ted.europa.eu/en/notice/-/detail/23622-2025 | 264 | tender names the signal — exact title |
| Region Skåne | 2024 | Kontrastinjektorer till datatomograf (CT) (Q1) | 2024-04-25 | http://web.archive.org/web/20240425110914/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2024.pdf | 2025-01-31 | https://ted.europa.eu/en/notice/-/detail/69646-2025 | 281 | tender names the signal — exact (Kontrastinjektorer för DT) |
| Region Skåne | 2024 | TMS (Q1) | 2024-04-25 | http://web.archive.org/web/20240425110914/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2024.pdf | 2025-02-10 | https://ted.europa.eu/en/notice/-/detail/89189-2025 | 291 | tender names the signal — exact (Transkraniell magnetstimuleringsutrustning (TMS)) |
| Region Skåne | 2024 | Kapselendoskopi (Q2) | 2024-04-25 | http://web.archive.org/web/20240425110914/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2024.pdf | 2025-02-25 | https://ted.europa.eu/en/notice/-/detail/125113-2025 | 306 | tender names the signal — exact title |
| Region Skåne | 2024 | Angiografisystem monoplan (Q3) | 2024-04-25 | http://web.archive.org/web/20240425110914/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2024.pdf | 2025-03-21 | https://ted.europa.eu/en/notice/-/detail/182550-2025 | 330 | same buyer + same object — same object (Angioutrustning, 4 angio systems) |
| Region Skåne | 2024 | Ultraljudsbad integrerat med diskdesinfektorer (Q3) | 2024-04-25 | http://web.archive.org/web/20240425110914/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2024.pdf | 2025-05-16 | https://ted.europa.eu/en/notice/-/detail/315756-2025 | 386 | same buyer + same object — same object (Disklinje inklusive ultraljudsbad); also in 2025 plan |
| Region Skåne | 2024 | HPV testning (Q3) | 2024-04-25 | http://web.archive.org/web/20240425110914/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2024.pdf | 2025-05-20 | https://ted.europa.eu/en/notice/-/detail/324716-2025 | 390 | same buyer + same object — same object (Instrument för analys och typning av HPV; RFI 741313-2024 on 2024-12-04 first) |
| Region Skåne | 2024 | System för digital cytologi (Q2) | 2024-04-25 | http://web.archive.org/web/20240425110914/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2024.pdf | 2025-05-20 | https://ted.europa.eu/en/notice/-/detail/323294-2025 | 390 | tender names the signal — exact title (RFI PIN 94001-2025 on 2025-02-12 first) |
| Region Skåne | 2024 | Operationsbord (Q1) | 2024-04-25 | http://web.archive.org/web/20240425110914/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2024.pdf | 2025-10-30 | https://ted.europa.eu/en/notice/-/detail/717035-2025 | 553 | tender names the signal — exact (Extern remiss PIN 406955-2024 on 2024-07-08 first) |
| Region Skåne | 2024 | SPECT-CT (Q4) | 2024-04-25 | http://web.archive.org/web/20240425110914/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2024.pdf | 2026-11-13 | https://ted.europa.eu/en/notice/-/detail/792003-2026 | 932 | tender names the signal — exact (re-listed 2025 plan; remiss PIN 276291-2026 on 2026-04-22) |
| Region Skåne | 2025 | Moduler till filmarray (Q2) | 2025-02-18 | http://web.archive.org/web/20250218101642/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2025.pdf | 2025-03-11 | https://ted.europa.eu/en/notice/-/detail/156060-2025 | 21 | tender names the signal — exact title, result notice only (can-social), no CN on TED |
| Region Skåne | 2025 | Masspektrometer till specialkemi (Q1) | 2025-02-18 | http://web.archive.org/web/20250218101642/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2025.pdf | 2025-05-14 | https://ted.europa.eu/en/notice/-/detail/308546-2025 | 85 | same buyer + same object — same object (Masspektrometer - Aminosyror) |
| Region Skåne | 2025 | Ultraljudsbad integrerat i automattion (Q1) | 2025-02-18 | http://web.archive.org/web/20250218101642/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2025.pdf | 2025-05-16 | https://ted.europa.eu/en/notice/-/detail/315756-2025 | 87 | same buyer + same object — same object (Disklinje inklusive ultraljudsbad) |
| Region Skåne | 2025 | Linjäracceleratorer för strålbehandling (Q1) | 2025-02-18 | http://web.archive.org/web/20250218101642/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2025.pdf | 2025-05-22 | https://ted.europa.eu/en/notice/-/detail/329151-2025 | 93 | tender names the signal — exact (Linjäracceleratorer till Skånes Universitetssjukhus) |
| Region Skåne | 2025 | Syntesmoduler för radiofarmaka (Q1) | 2025-02-18 | http://web.archive.org/web/20250218101642/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2025.pdf | 2025-09-11 | https://ted.europa.eu/en/notice/-/detail/592505-2025 | 205 | tender names the signal — exact (remiss PIN 325632-2025 on 2025-05-21) |
| Region Skåne | 2025 | Ultraljud kvinnosjukvård (Q1) | 2025-02-18 | http://web.archive.org/web/20250218101642/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2025.pdf | 2025-09-17 | https://ted.europa.eu/en/notice/-/detail/608427-2025 | 211 | tender names the signal — exact (Ramavtal ultraljudssystem för Kvinnosjukvård och mödravård) |
| Region Skåne | 2025 | Immunhistokemi instrument (Q1) | 2025-02-18 | http://web.archive.org/web/20250218101642/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2025.pdf | 2025-10-23 | https://ted.europa.eu/en/notice/-/detail/699440-2025 | 247 | tender names the signal — exact title |
| Region Skåne | 2025 | CT dosplan för strålbehandling (Q1) | 2025-02-18 | http://web.archive.org/web/20250218101642/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2025.pdf | 2025-11-17 | https://ted.europa.eu/en/notice/-/detail/760651-2025 | 272 | same buyer + same object — same object (Datortomografer ... för användning inom strålbehandling) |
| Region Skåne | 2025 | Instrument och reagens för specialproteinanalyser (Q2) | 2025-02-18 | http://web.archive.org/web/20250218101642/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2025.pdf | 2025-12-18 | https://ted.europa.eu/en/notice/-/detail/841474-2025 | 303 | tender names the signal — exact title |
| Region Skåne | 2025 | Instrument och reagens för specialendokrinanalyser (Q2) | 2025-02-18 | http://web.archive.org/web/20250218101642/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2025.pdf | 2026-01-20 | https://ted.europa.eu/en/notice/-/detail/40351-2026 | 336 | same buyer + same object — same object (Analyser inom endokrinologi ... instrument) |
| Region Skåne | 2025 | Angioinjektorer (Q2) | 2025-02-18 | http://web.archive.org/web/20250218101642/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2025.pdf | 2026-03-09 | https://ted.europa.eu/en/notice/-/detail/163649-2026 | 384 | same buyer + same object — same object (Kontrastinjektorer till angiografi) |
| Region Skåne | 2025 | Operationslampor (Q3) | 2025-02-18 | http://web.archive.org/web/20250218101642/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2025.pdf | 2026-03-16 | https://ted.europa.eu/en/notice/-/detail/178751-2026 | 391 | tender names the signal — exact (remiss PINs 89771-2026 on 2026-02-09) |
| Region Skåne | 2025 | Instrument för kapillärelektrofores (Q1) | 2025-02-18 | http://web.archive.org/web/20250218101642/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2025.pdf | 2026-05-27 | https://ted.europa.eu/en/notice/-/detail/359392-2026 | 463 | tender names the signal — exact title |
| Region Skåne | 2025 | SPECT-CT (Q2) | 2025-02-18 | http://web.archive.org/web/20250218101642/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2025.pdf | 2026-11-13 | https://ted.europa.eu/en/notice/-/detail/792003-2026 | 633 | tender names the signal — exact (remiss PIN 276291-2026 on 2026-04-22) |
| Region Skåne | 2026 | Datatomografer (CT) (Q2) | 2026-01-20 | http://web.archive.org/web/20260120181106/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2026.pdf | 2026-05-20 | https://ted.europa.eu/en/notice/-/detail/343530-2026 | 120 | same buyer + same object — same object (klinisk testperiod inkl. option på diagnostisk datortomograf) |
| Region Skåne | 2026 | Instrument för kapillärelektrofores (Q2) | 2026-01-20 | http://web.archive.org/web/20260120181106/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2026.pdf | 2026-05-27 | https://ted.europa.eu/en/notice/-/detail/359392-2026 | 127 | tender names the signal — exact title |
| Region Skåne | 2026 | Multiplex - FL assay instrument (Q1) | 2026-01-20 | http://web.archive.org/web/20260120181106/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2026.pdf | 2026-08-31 | https://ted.europa.eu/en/notice/-/detail/598383-2026 | 223 | tender names the signal — exact title |
| Region Skåne | 2026 | Hjärt-Lungmaskiner (Q1) | 2026-01-20 | http://web.archive.org/web/20260120181106/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2026.pdf | 2026-10-15 | https://ted.europa.eu/en/notice/-/detail/713286-2026 | 268 | tender names the signal — exact (Upphandling av hjärt-lungmaskin och kyl-/värmeaggregat) |

**Three best cases**
1. Skåne 2025 plan (public 2025-02-18): "Linjäracceleratorer för strålbehandling (Q1)" → TED 329151-2025, "Linjäracceleratorer till Skånes Universitetssjukhus", 2025-05-22: 93 days, the same device named.
2. Skåne 2024 plan (public 2024-04-25): "Flödescytometer (Q1)" → TED 296387-2024, 2024-05-21: 26 days, exact title. Also "Mobil C-båge" → 790388-2024 "Mobila C-bågar" after 242 days.
3. Halland 2024/25 plan (public 2024-05-24): "Scanning digital patologi, inklusive bildanalyssystem (2024:1)" → TED 57716-2025 "Skanner, digital patologi", 2025-01-28: 249 days.

Also: Skåne 2026 plan "Hjärt-lungmaskiner (Q1)" → 713286-2026 (2026-10-15, 268 days), and Skåne "SPECT-CT", in both the 2024 and 2025 plans, → 792003-2026 (2026-11-13): a lead of about 2.5 years for one big imaging tender.

## Open predictions
Rows public now with no TED notice yet, as of 2026-11-28: **65 in total**.

**Region Skåne, 2026 plan (14):** DXA bentäthetsmätning (Q1); Genomlysningslab (Q1); PET-CT (Q2); Integrationslösning MT (Q1); Pendlar (Q1); Ultraljud (unspecified); Automationsplattform laboratoriemedicin (Q3); Blododlingssystem (Q3, carried over); Provpreparerings-/antikroppsberednings- och lyseringsrobot (Q2); hs-TnI POC-instrument (Q2); LC-MS/MS mjukvara (Q1); Pipettspetsar (Q1, carried over); Automation av preanalys (Q2, carried over); Vävnadsprovtagning (Q1).

**Region Halland, 2026/27 plan (45 device rows due 2026:3 or later):** Patientövervakning MR 2026:4; PDMS 2026:4; Autoklav 2026:4; Videolaryngoskop med extern monitor 2027:3; Ventilatorer Neonatal 2027:4; Ventilatorer IVA 2027:4; Xeleris bildgranskning nuklearmedicin 2026:3; Hematologi cellräknare, bildanalys 2026:4; C-Båge avancerad (pacemaker) 2027:2; Blodgasinstrument 2027:2; Bild- och videolagringsutrustning 2027:3; Kapillärelfores 2027:3; AI-system för granskning av hudförändringar 2027:4; Operationsbord 2026:3; Ryggmikroskop ortopedi 2026:4; Laserkirurgiutrustning ögon 2027:3; Operationsrobot 2027:3; Operationsbord till robot 2027:3; Anestesistationer 2027:3; Förlossningssängar 2027:3; Öppenvårdskuvös 2027:3; C-båge & Avancerad C-båge 2027:4; Laparaskopis ultraljud för gallor 2027:4; C-båge mini 2027:4; Snittningsrobot 2027:4; CTG-apparater 2026:3; Koagulationsmätare 2026:3; Endoskopidiskmaskin + torkskåp+ endoskopidiskbänk 2026:3; Transrektalt ultraljud (TRUL) 2026:3; Skanner till patientövervakning för överföring till Cosmic. 2026:3; Hematologiinstrument 2026:3; Sömnregisteringsutrustning 2026:4; Trombosprofylax med intermittent pneumatisk kompression IPC 2026:4; 24-h blodtryck 2026:4; NAT instrument 2027:1; Undersökningslampor 2027:2; BilevelPAP och distansmonitorering i hemsjukvård 2027:2; WGS (whole genome sequencing)-instrument 2027:2; Värmetak 2027:3; Biometer för optisk lågkoherensreflektometri (OLCR) 2027:3; Dialysbäddar 2027:3; Typningsinstrument för bakterier 2027:3; Utodlningsrobot bakteriologi 2027:3; Scanner för storsnittsglas 2027:3; Vitala parametrar 2027:4.
The strongest of these for instrument and medtech clients: Operationsrobot plus robot table (2027:3), Anestesistationer (2027:3), C-bågar (2027:2–4), Ventilatorer IVA and neonatal (2027:4), WGS instrument (2027:2), NAT instrument (2027:1), Blodgas (2027:2), Utodlningsrobot bakteriologi (2027:3), Typningsinstrument (2027:3), Snittningsrobot (2027:4).

**Finland (5):**
- Pohjanmaa: SPECT-CT replacement 2027; heart-unit fluoroscopy 2028; CT Pietarsaari 2028.
- Keski-Pohjanmaa: gamma camera / SPECT 2026 (no TED notice yet, so it is late or below the threshold); CT 2027.

**Norway (1):** OUS PET/CT replacement at Radiumhospitalet, from the 2027–2030 plan.

## Other countries
- **Sweden:** Skåne, Halland and VGR publish plans with rows. No public plan was found for Stockholm, Östergötland, Uppsala, Jönköping, Kalmar, Kronoberg, Blekinge, Gävleborg, Dalarna, Värmland, Västmanland, Sörmland or Norrbotten (web searches only; their websites were not crawled). ADDA (national purchasing body) publishes adda_upphandlingsplan_2026 (not checked).
- **Norway:** Sykehusinnkjøp's anskaffelsesplan is shown only at supplier days and is not public (not checked). The early public signal is the TED market-dialogue PIN instead, for example:
  - PET/CT St. Olavs: PIN 800225-2024 → CN 141877-2026.
  - CT lab St. Olavs: PIN 140156-2025 → CN 404273-2025.
  - Open PINs: 273329-2026 (Linac, Helse Sør-Øst) and 355555-2026 (angio lab, Sørlandet).
- **Denmark:** the regions' medicoteknisk anskaffelse / apparaturpulje decisions give amounts by hospital or category, not by device. Usable only as a budget flag.
- **Finland:** the wellbeing counties' investment annexes. Device rows exist in Varha, Pirha and Pohde (fi-device-investments.md) and in Pohjanmaa and Keski-Pohjanmaa (this file). Satakunta and Etelä-Karjala give totals only.
- **The same kind of source outside the Nordics** (not checked today):
  - Poland: "plan postępowań" on the e-Zamówienia / BZP platform, mandatory for public buyers.
  - France: the APProch purchase forecasts and the UniHA / Resah buyer plans.
  - Germany: some Länder publish hospital investment lists (Krankenhausinvestitionsprogramm).

## Who to contact
- **Region Skåne:** Koncernstab Inköp och ekonomistyrning, "Enhet IT, MT och lab" (named as the owner in the plan). Contact the regional MT department, Medicinsk teknik Skåne, before the planned quarter, and answer the "remiss" PIN when it appears.
- **Region Halland:** Upphandlingsenheten (Regionkontoret) together with Medicinsk teknik Halland. The plan lists the category owners for MT 10.01–10.04.
- **Finland:** the medical-technology unit of the wellbeing county ("lääkintätekniikka") and the investment owner named in the board decision.

Organisations only; no individuals were profiled.

## Limits
- Leads are lower bounds: Wayback or URL timestamps are later than or equal to the real publication date.
- Only TED was checked. Halland rows below the EU threshold, and national-only notices on e-Avrop, Visma TendSign, Mercell or Kommers, were not checked, so the Halland hit rate is a floor.
- Matching used stems plus hand review. The "same object" links rely on wording; one case (Halland Ultraljud → 307613-2026 "Avancerad ultraljud röntgen") is inferred.
- Skåne's live site returns 403 to datacenter and home IPs alike (Akamai), so the plans came from Wayback. Skåne plans older than 2024 were not checked.
- A plan names the device type, not the hospital site, budget or technical requirements. The tender's requirements must still come from the RFI/remiss PIN.
- About 70% of a region's device tenders are not on its plan, so the plan raises precision but has low recall.
- Rows that missed: Skåne 2024 (7) and 2025 (8) both included Pipettspetsar, PNA drogtester, Blododlingssystem and preanalysis automation. Several of these were carried over to the next plan, which marks slow procurements.

## How to rerun
Scripts are in /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/nordic-device-plans/. Downloads go to a new empty directory under /bulk2/runs/prompthack-viran/work/nordic-device-plans/.

```bash
S=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/nordic-device-plans
D=/bulk2/runs/prompthack-viran/work/nordic-device-plans/dlN && mkdir -p $D
PY="/bulk2/runs/prompthack-viran/venv/bin/python -I"
# 1. plans (Skåne via Wayback; the live site returns 403)
curl -sL -o $D/skane2026.pdf 'http://web.archive.org/web/20260120181106id_/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2026.pdf'
curl -sL -o $D/halland2627.pdf 'http://web.archive.org/web/2026id_/https://www.regionhalland.se/download/18.21debff419bfc8effc06a780/1769593457899/Upphandlingsplan_2026_27.pdf'
pdftotext -layout $D/skane2026.pdf $D/skane2026.txt; pdftotext -layout $D/halland2627.pdf $D/halland2627.txt
# 2. rows
$PY $S/parse_skane.py $D/skane2026.txt > $D/skane2026_rows.json
$PY $S/parse_halland.py $D/halland2627.txt > $D/halland2627_rows.json
# 3. TED notices per buyer (local mirror; duckdb SET threads=6 inside)
$PY $S/ted_buyer.py '%region skåne%' SWE,SE 2023-01-01 $D/skane.jsonl
$PY $S/ted_buyer.py '%region halland%' SWE,SE 2023-01-01 $D/halland.jsonl
# 4. candidate matches (stem overlap from plan_date-60d), then review by hand
$PY $S/match.py $D/skane2026_rows.json $D/skane.jsonl 2026-01-20 'MT|Lab'
$PY $S/match.py $D/halland2627_rows.json $D/halland.jsonl 2026-01-28
# 5. full-text spot check
$PY $S/ft.py '%region skåne%' 2026-01-01 '(?i)PET.?CT|DXA|bentäthet'
```
