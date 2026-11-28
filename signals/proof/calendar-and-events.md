# Calendar and fixed-date signals: new-facility opening dates (plus events)

Researcher: calendar-and-events. Written 28 Nov 2026, everything checked that day unless marked "not checked".
Scripts: `hackathon/signals/proof/calendar-and-events/`. Downloads and caches: `/bulk2/runs/prompthack-viran/work/calendar-and-events/`.

## Verdict
PARTIAL, strong on the instrument and medtech part. A published opening date for a new hospital or research building
predicts its equipment tenders, and the equipment class sets the lead time: built-in equipment about 4 years before
opening, big imaging about 27 months, lab instruments, furniture and devices 0 to 13 months. 43 tenders from 12 facilities in
5 countries measured; 20 dated signal-then-tender pairs, median 611 days. The events part (Capital of Culture, presidencies)
has a clean timing rule (presidency: 20 to 3 months before) but buys services and cars, so it is worthless for Viran's instrument clients.

## Rule
1. When a public owner states an opening (move-in, commissioning) date for a new hospital, hospital wing or research
   building, put it on a watchlist with that date T.
2. Expect tenders in this order. Built-in clinical equipment (ceiling pendants, surgical lights, bed and bedpan washers,
   patient lifts, pharmacy and lab automation): T minus 16 to 57 months, median 48. Large imaging (MRI, CT, PET/CT): T minus
   15 to 47 months, median 27. Lab instruments for research buildings: T minus 3 to 13 months, median 10. Furniture and beds:
   T minus 5 to 13 months. Small devices (ultrasound, dialysis, ventilators): from T minus 7 months to after opening.
3. Once the first equipment tender naming the facility appears, the rest follow. In the Norwegian cases the first tender's
   own annex states the opening year ("Normal drift regnes fra ibruktakelse i 2031"), so later tenders can be dated from it.

Who to contact: the building owner's equipment project team, not the hospital's normal purchasing. In Norway that is
Helse Sør-Øst RHF or Sykehusbygg HF (central "Utstyrsanskaffelse K9xxx" packages, and Statsbygg "brukerutstyr K9xx" for
university buildings). In Finland it is the wellbeing county's new-hospital project (for example Kanta-Häme's Assi). In Denmark
it is the region's construction organisation (for example Region Hovedstaden's Nyt Hospital Nordsjælland). In Germany it is the
Klinikum gGmbH running the Neubau. Contact them 6 to 12 months before each class window opens: market dialogues and
prequalification come first.

## Sources (where the dates come from)
- **Opening dates.** These are official, dated documents. Helse Sør-Øst publishes a "Tertialrapport for regionale byggeprosjekter"
  three times a year as a board paper, listing every project's phase and opening timing. Saved copies:
  [T1 2026, dated 2026-06-11](https://www.helse-sorost.no/49d010/siteassets/documents/styret/styremoter/2026/0618/074-2026-tertialrapport-t1-2026-for-regionale-byggeprosjekter.pdf),
  [T2 2024, board 2024-10-25](https://helse-sorost.no/4a9a7a/siteassets/documents/styret/styremoter/2024/1025/106-2024-tertialrapport-t2-2024-for-regionale-byggeprosjekter.pdf),
  and the [Drammen pre-project report, board 2019-03-14](https://helse-sorost.no/49a049/siteassets/documents/styret/styremoter/2019/20190314/017-2019-vedlegg-1---forprosjektrapport.pdf).
  The Drammen report also states the equipment policy: buy "utstyr så nært innflytting som mulig" (equipment as close to
  move-in as possible). Other dated sources: Region Hovedstaden quarterly reports per hospital project (edagsorden.regionh.dk),
  Icelandic ministry news, wellbeing-county press releases on STT Info, Yle, ing.dk, and university news pages. The date we
  defend is the publication date printed on the document or article.
- **Tenders.** Viran's dataset `notices.parquet` (titles and descriptions; Hilma, Doffin, TED, empulia, EU-Supply) and
  `documents.parquet` (tender annexes). TED search API full text (`FT ~ (name)`) for the older cases (Gødstrup, Nye SUS).
- **Link type.** In every case the tender title or description names the new facility ("Ahveniston (Assi) sairaalaan",
  "Nye Aker og Nye Rikshospitalet", "New Stavanger University Hospital - IO-9xxx", "Nyt OUH", "for new laboratory facility").
  So the facility is the shared key, and the buyer is the same body that announced the opening.

### Facilities and opening dates
| Facility | Opening (T) used | Opening source | Earliest dated signal used |
|---|---|---|---|
| Assi hospital, Hämeenlinna (Kanta-Häme wellbeing county, FI) | 2026-03-09 | https://www.sttinfo.fi/tiedote/71861402/ (press release 2026-03-07: units move 9-15.3.2026) | https://yle.fi/a/74-20110420 (Yle 2024-09-10: Assi in use spring 2026, earlier plan end 2025) |
| Gødstrup regional hospital (Region Midtjylland, DK) | 2022-01-31 | https://www.dknyt.dk/artikel/nu-er-goedstrups-flyttedato-paa-plads (2021-08-30: move 31.1-20.3.2022) | not checked |
| New Stavanger University Hospital, Ullandhaug (Helse Stavanger, NO) | 2025-11-16 | https://www.helse-stavanger.no/en/steder/ullandhaug/ ("SUS Ullandhaug åpnet 16. november 2025") | not checked |
| New clinic building, Radiumhospitalet (Oslo University Hospital, NO) | 2024-09-23 | Helse Sør-Øst board case 106-2024, 2024-10-25: full clinical operation from 23.9.2024 | not checked |
| New Drammen hospital (Vestre Viken, NO) | 2025-10-01 | HSØ board 106-2024 (clinical operation planned October 2025); HSØ 074-2026 ("tatt i bruk høsten 2025") | https://helse-sorost.no/49a049/siteassets/documents/styret/styremoter/2019/20190314/017-2019-vedlegg-1---forprosjektrapport.pdf (HSØ board 2019-03-14: full operation planned May 2025) |
| Life Science Building, UiO/OUS Oslo (Statsbygg, NO) | 2026-12-15 | https://www.uio.no/for-ansatte/arbeidsstotte/prosjekter/livsvitenskapsbygget/beskjed/innflytting-i-livsvitenskapsbygget.html (published 2025-09-15: stage 1 2.3, stage 2 29.6, stage 3 15.12.2026) | same UiO page, published 2025-09-15 |
| Noodi / Sähkötalo research hub, Tampere University (FI) | 2027-04-30 | https://yle.fi/a/74-20224969 (2026-05-08: building completed April 2027) | https://tuni.fi/en/news/construction-set-begin-new-experimental-research-hub-hervanta-campus-tampere-university (2024-05-07: construction June 2024 until 2027) |
| New Monopoli-Fasano hospital (ASL Bari, IT) | 2026-06-30 | https://www.quotidianosanita.it/puglia/nuovo-ospedale-di-monopoli-fasano-pentassuglia-attivo-entro-fine-giugno-lospedale-di-putignano-non-chiudera/ (2026-05-13: active by end of June); inaugurated 2025-07-26 per https://www.agi.it/cronaca/news/2025-07-26/inaugurato-nuovo-ospedale-monopoli-fasano-299-posti-32465098/ | https://www.agi.it/cronaca/news/2025-07-26/inaugurato-nuovo-ospedale-monopoli-fasano-299-posti-32465098/ |
| Nye Aker + Nye Rikshospitalet (Oslo University Hospital, NO) | 2031-01-01 | tender annex Bilag C2U of Doffin 2026-112738 / 2026-113837: "Normal drift regnes fra ibruktakelse i 2031" | HSØ board case 106-2024 (2024-10-25) lists both projects in execution phase with timeline |
| Gesamtklinikum Heidekreis, Bad Fallingbostel (DE) | 2028-12-31 | https://implenia.com/referenzen/detail/ref/neubau-heidekreisklinikum-in-bad-fallingbostel/pdf ("soll Ende 2028 fertig sein"; statement date unknown) | https://www.volksstimme.de/panorama/100-millionen-euro-fur-neubau-des-heidekreis-klinikums-3707650 (dpa 2023-10-10: funding notice, new-build tender can start) |
| Nyt OUH, Odense (Region Syddanmark, DK) | 2027-12-31 | https://ing.dk/artikel/nyt-supersygehus-i-odense-bliver-yderligere-forsinket-og-naesten-en-milliard-dyrere-region-paatager (2024-11-26: commissioning delayed to end 2027) | same ing.dk article 2024-11-26 |
| Nyt Hospital Nordsjælland, Hillerød (Region Hovedstaden, DK) | 2026-09-01 | Region H quarterly report Q4 2025 (https://edagsorden.regionh.dk/cms/HtmlPublication-10416/enclosures/12.pdf): clinical biochemistry handed over 2.3.2026, validation by clinical staff from 1.9.2026 (lab only; full hospital opening not checked) | not checked |

## Measured numbers
Lead time from tender publication to opening, by equipment class (43 tenders, 12 facilities):

| Class | n | Median months before opening | Range |
|---|---|---|---|
| imaging | 5 | 27.3 | 14.7 to 46.6 |
| other device | 12 | 7.1 | -1.9 to 55.6 |
| built-in | 10 | 47.7 | 16.1 to 56.9 |
| furniture/beds | 3 | 10.7 | 5.4 to 13.1 |
| lab | 13 | 10.0 | 2.8 to 41.8 |

("other device" mixes Gødstrup's 2018 sterilisation and general medical-equipment tenders with small devices bought around
opening, so its range is wide.)

- Signal-to-tender pairs where the opening-date statement was public before the tender: **20 pairs, median 611 days**, range 19
  to 1,094 days.
- **Rate on one register.** Helse Sør-Øst's board report of 2024-10-25 lists 8 projects in execution. All 6 somatic or research
  projects (Drammen, Radiumhospitalet clinic and proton building, Nye Aker, Nye Rikshospitalet, the Life Science Building) have
  equipment tenders that name them, found in Viran's dataset or on TED. The 2 psychiatric projects (secure psychiatry, Nordbyhagen)
  have none, which fits: they need no instruments. So 6 of 6 where medtech is relevant, a small sample.
- Every facility on the list with a dated opening that we searched for had equipment tenders naming it: 12 of 12. This is not a
  rate. We picked facilities we knew had been built, so there is survivorship bias; see Limits.
- Coverage of the dataset: only 5 of 12 facilities' tenders are visible in Viran's dataset before 2026, because it holds few
  pre-2026 notices. TED full text added Gødstrup (93 notices naming it) and Nye SUS (61).
- Delays are the norm. Gødstrup's move date was set 5 months ahead. Assi moved earlier than planned (end 2025 became spring 2026, then
  9 Mar 2026). Nyt OUH slipped from 2022 to end 2027. Nye SUS was branded "SUS2023" and opened 16 Nov 2025. Use the latest
  official date; built-in packages follow the construction contract, so they slip less than imaging and devices.

## Cases
Columns: tender date and URL; opening month T; months before T (negative means after opening); signal date (earliest dated
opening statement we hold); days from signal to tender.

| Facility | What was tendered | Tender date | Tender URL | T | Months before T | Signal date | Days signal to tender | Link |
|---|---|---|---|---|---|---|---|---|
| Assi hospital, Hämeenlinna | imaging (prior information notice) | 2022-04-22 | https://www.hankintailmoitukset.fi/fi/public/procurement/69354/notice/98976/overview | 2026-03 | 46.6 | 2024-09-10 | — | tender text names the facility; same buyer |
| Assi hospital, Hämeenlinna | RFID tracking | 2023-06-11 | https://www.hankintailmoitukset.fi/fi/public/procurement/89442/notice/130653/overview | 2026-03 | 32.9 | 2024-09-10 | — | tender text names the facility; same buyer |
| Assi hospital, Hämeenlinna | imaging: PET/CT, SPECT/CT | 2023-11-29 | https://www.hankintailmoitukset.fi/fi/public/procedure/2169/enotice/2500/ | 2026-03 | 27.3 | 2024-09-10 | — | tender text names the facility; same buyer |
| Assi hospital, Hämeenlinna | imaging: 3T + 1.5T MRI, CT | 2023-11-30 | https://www.hankintailmoitukset.fi/fi/public/procedure/2208/enotice/2552/ | 2026-03 | 27.3 | 2024-09-10 | — | tender text names the facility; same buyer |
| Assi hospital, Hämeenlinna | pharmacy automation (built-in) | 2023-12-15 | https://www.hankintailmoitukset.fi/fi/public/procedure/2700/enotice/3162/ | 2026-03 | 26.8 | 2024-09-10 | — | tender text names the facility; same buyer |
| Assi hospital, Hämeenlinna | furniture (award notice date) | 2025-04-18 | https://www.hankintailmoitukset.fi/fi/public/procedure/15992/enotice/23570/ | 2026-03 | 10.7 | 2024-09-10 | 220 | tender text names the facility; same buyer |
| Assi hospital, Hämeenlinna | ICU ultrasound (small device) | 2026-03-19 | https://www.hankintailmoitukset.fi/fi/public/procedure/29520/enotice/44270/ | 2026-03 | -0.3 | 2024-09-10 | 555 | tender text names the facility; same buyer |
| Assi hospital, Hämeenlinna | haemodialysis (prior information) | 2026-05-05 | https://ted.europa.eu/en/notice/-/detail/306904-2026 | 2026-03 | -1.9 | 2024-09-10 | 602 | tender text names the facility; same buyer |
| Gødstrup regional hospital | lifting equipment (built-in) | 2017-10-27 | https://ted.europa.eu/en/notice/-/detail/427438-2017 | 2022-01 | 51.1 | — | — | tender text names the facility; same buyer |
| Gødstrup regional hospital | laboratory equipment | 2018-08-09 | https://ted.europa.eu/en/notice/-/detail/348600-2018 | 2022-01 | 41.8 | — | — | tender text names the facility; same buyer |
| Gødstrup regional hospital | sterilisation / disinfection | 2018-09-20 | https://ted.europa.eu/en/notice/-/detail/409512-2018 | 2022-01 | 40.4 | — | — | tender text names the facility; same buyer |
| Gødstrup regional hospital | medical equipment | 2018-11-06 | https://ted.europa.eu/en/notice/-/detail/487995-2018 | 2022-01 | 38.8 | — | — | tender text names the facility; same buyer |
| Gødstrup regional hospital | imaging (VEAT) | 2020-02-10 | https://ted.europa.eu/en/notice/-/detail/64514-2020 | 2022-01 | 23.7 | — | — | tender text names the facility; same buyer |
| Gødstrup regional hospital | tunnel washer | 2020-06-17 | https://ted.europa.eu/en/notice/-/detail/281084-2020 | 2022-01 | 19.5 | — | — | tender text names the facility; same buyer |
| Gødstrup regional hospital | CT scanners (VEAT) | 2020-11-11 | https://ted.europa.eu/en/notice/-/detail/540330-2020 | 2022-01 | 14.7 | — | — | tender text names the facility; same buyer |
| New Stavanger University Hospital, Ullandhaug | surgical lights / OR devices (built-in) | 2021-02-19 | https://ted.europa.eu/en/notice/-/detail/88754-2021 | 2025-11 | 56.9 | — | — | tender text names the facility; same buyer |
| New Stavanger University Hospital, Ullandhaug | medical equipment | 2021-03-29 | https://ted.europa.eu/en/notice/-/detail/155969-2021 | 2025-11 | 55.6 | — | — | tender text names the facility; same buyer |
| New Stavanger University Hospital, Ullandhaug | laboratory equipment (user equipment "IO") | 2024-02-28 | https://ted.europa.eu/en/notice/-/detail/123531-2024 | 2025-11 | 20.6 | — | — | tender text names the facility; same buyer |
| New Stavanger University Hospital, Ullandhaug | laboratory equipment (IO, 12 notices Aug-Sep 2024) | 2024-08-13 | https://ted.europa.eu/en/notice/-/detail/485829-2024 | 2025-11 | 15.1 | — | — | tender text names the facility; same buyer |
| New Stavanger University Hospital, Ullandhaug | medical furniture | 2024-10-14 | https://ted.europa.eu/en/notice/-/detail/617325-2024 | 2025-11 | 13.1 | — | — | tender text names the facility; same buyer |
| New Stavanger University Hospital, Ullandhaug | hospital beds | 2025-06-05 | https://ted.europa.eu/en/notice/-/detail/365362-2025 | 2025-11 | 5.4 | — | — | tender text names the facility; same buyer |
| New Stavanger University Hospital, Ullandhaug | ventilators | 2025-09-12 | https://ted.europa.eu/en/notice/-/detail/596235-2025 | 2025-11 | 2.1 | — | — | tender text names the facility; same buyer |
| New clinic building, Radiumhospitalet | bed washers K9630 (built-in) | 2021-01-18 | https://doffin.no/en/Notice/Details/2021-369198 | 2024-09 | 44.2 | — | — | tender text names the facility; same buyer |
| New clinic building, Radiumhospitalet | patient lifts K9650 (built-in) | 2021-02-23 | https://doffin.no/en/Notice/Details/2021-363292 | 2024-09 | 43 | — | — | tender text names the facility; same buyer |
| New Drammen hospital | bed washers K9630 (built-in) | 2021-01-18 | https://doffin.no/en/Notice/Details/2021-369198 | 2025-10 | 56.4 | 2019-03-14 | 676 | tender text names the facility; same buyer |
| Life Science Building, UiO/OUS Oslo | pipetting robot | 2026-05-06 | https://doffin.no/en/Notice/Details/2026-108315 | 2026-12 | 7.3 | 2025-09-15 | 233 | tender text names the facility; same buyer |
| Life Science Building, UiO/OUS Oslo | microscopes | 2026-06-02 | https://doffin.no/en/Notice/Details/2026-109909 | 2026-12 | 6.4 | 2025-09-15 | 260 | tender text names the facility; same buyer |
| Life Science Building, UiO/OUS Oslo | MEA system | 2026-06-30 | https://doffin.no/en/Notice/Details/2026-111575 | 2026-12 | 5.5 | 2025-09-15 | 288 | tender text names the facility; same buyer |
| Life Science Building, UiO/OUS Oslo | automated freezer storage (OUS lab medicine) | 2026-09-22 | https://doffin.no/en/Notice/Details/2026-114931 | 2026-12 | 2.8 | 2025-09-15 | 372 | tender text names the facility; same buyer |
| Noodi / Sähkötalo research hub, Tampere University | lab washers | 2026-03-17 | https://www.hankintailmoitukset.fi/fi/public/procedure/29325/enotice/43988/ | 2027-04 | 13.4 | 2024-05-07 | 679 | tender text names the facility; same buyer |
| Noodi / Sähkötalo research hub, Tampere University | lab cold storage | 2026-04-22 | https://ted.europa.eu/en/notice/-/detail/274661-2026 | 2027-04 | 12.3 | 2024-05-07 | 715 | tender text names the facility; same buyer |
| Noodi / Sähkötalo research hub, Tampere University | biosafety cabinets, glove boxes | 2026-05-19 | https://ted.europa.eu/en/notice/-/detail/340043-2026 | 2027-04 | 11.4 | 2024-05-07 | 742 | tender text names the facility; same buyer |
| Noodi / Sähkötalo research hub, Tampere University | incubators | 2026-06-30 | https://ted.europa.eu/en/notice/-/detail/448371-2026 | 2027-04 | 10 | 2024-05-07 | 784 | tender text names the facility; same buyer |
| Noodi / Sähkötalo research hub, Tampere University | freeze dryers, vacuum ovens | 2026-10-19 | https://www.hankintailmoitukset.fi/fi/public/procedure/38853/enotice/59741/ | 2027-04 | 6.3 | 2024-05-07 | 895 | tender text names the facility; same buyer |
| New Monopoli-Fasano hospital | pharmacy storage/dispensing systems | 2025-08-14 | http://www.empulia.it/ (bando 1791890) | 2026-06 | 10.5 | 2025-07-26 | 19 | tender text names the facility; same buyer |
| New Monopoli-Fasano hospital | sterilisation centre equipment | 2026-05-22 | http://www.empulia.it/ (bando 2562998, CUP D65F23000400003) | 2026-06 | 1.3 | 2025-07-26 | 300 | tender text names the facility; same buyer |
| New Monopoli-Fasano hospital | operating-table accessories | 2026-05-28 | http://www.empulia.it/ (bando 2572134) | 2026-06 | 1.1 | 2025-07-26 | 306 | tender text names the facility; same buyer |
| Nye Aker + Nye Rikshospitalet | ceiling pendants 9430 (built-in) | 2026-07-06 | https://ted.europa.eu/en/notice/-/detail/463921-2026 | 2031-01 | 53.9 | 2024-10-25 | 619 | tender text names the facility; same buyer |
| Nye Aker + Nye Rikshospitalet | surgical and examination lamps 9405 (built-in) | 2026-09-03 | https://ted.europa.eu/en/notice/-/detail/606426-2026 | 2031-01 | 51.9 | 2024-10-25 | 678 | tender text names the facility; same buyer |
| Gesamtklinikum Heidekreis, Bad Fallingbostel | ceiling supply units + medical lights (built-in) | 2026-10-08 | https://ted.europa.eu/en/notice/-/detail/695332-2026 | 2028-12 | 26.8 | 2023-10-10 | 1094 | tender text names the facility; same buyer |
| Nyt OUH, Odense | bedpan washers (built-in) | 2026-08-27 | https://ted.europa.eu/en/notice/-/detail/593031-2026 | 2027-12 | 16.1 | 2024-11-26 | 639 | tender text names the facility; same buyer |
| Nyt Hospital Nordsjælland, Hillerød | audiology sound booths | 2026-05-11 | https://ted.europa.eu/en/notice/-/detail/322875-2026 | 2026-09 | 3.7 | — | — | tender text names the facility; same buyer |
| Nyt Hospital Nordsjælland, Hillerød | lab sample-reception robot | 2026-06-08 | https://ted.europa.eu/en/notice/-/detail/391176-2026 | 2026-09 | 2.8 | — | — | tender text names the facility; same buyer |
| Grensás rehabilitation building, Landspítali (IS) | HUR rehabilitation and resistance-training equipment (prior information notice) | 2026-11-26 | https://ted.europa.eu/en/notice/-/detail/824516-2026 | 2027-01 (ministry: "early 2027") | about 1.5 | 2026-08-21 (https://www.stjornarradid.is/efst-a-baugi/frettir/stok-frett/2026/08/21/Stefnt-ad-verklokum-framkvaemda-vid-Nyjan-Landspitala-arid-2029/) | 97 | names Grensás; same owner |

Best three for instrument and medtech clients:
1. **Assi, Hämeenlinna (FI).** The 3T and 1.5T MRI plus CT tender (2023-11-30) and the PET/CT tender (2023-11-29) came 27 months before the
   9 Mar 2026 move-in. The imaging prior information notice came 47 months before (2022-04-22).
2. **Nye Aker and Nye Rikshospitalet, Oslo (NO).** Ceiling pendants (TED 463921-2026, 2026-07-06) and surgical lamps (TED 606426-2026,
   2026-09-03), about 4.5 years before opening. The annex says operation starts at "ibruktakelse i 2031". Everything else
   (imaging, lab, devices) is still to come.
3. **New Stavanger University Hospital (NO).** Surgical lights and OR devices in Feb 2021 (57 months before), 13 lab-equipment
   notices in Feb to Sep 2024 (14 to 21 months), ventilators in Sep 2025 (2 months). It opened 16 Nov 2025.

## Open predictions (official opening date public, instrument or medtech tenders not yet seen)
| Facility | Opening (source) | Seen so far | Expected next, by the rule | Contact |
|---|---|---|---|---|
| Grensás rehabilitation building, Reykjavík | early 2027 (Icelandic Ministry of Health, 2026-08-21) | prior information notice 2026-11-26 | **Contract notice for rehab equipment within weeks; more rehab and furniture tenders before about Mar 2027** | NLSH ohf / Landspítali |
| Gesamtklinikum Heidekreis, Bad Fallingbostel (DE) | end 2028 (Implenia reference; statement date not known) | pendants and lights, Oct and Nov 2026 | **Imaging (MRI, CT) now: T minus 27 months is about Sep 2026**; lab and devices 2028 | Heidekreis-Klinikum gGmbH |
| Nyt OUH, Odense (DK) | end 2027 (ing.dk 2024-11-26) | bedpan washers Aug 2026 | **Lab, devices and furniture from about Feb 2027**; imaging overdue by the rule (not found in the dataset; may sit in older frameworks) | Region Syddanmark, Nyt OUH |
| Noodi / Sähkötalo, Tampere University (FI) | April 2027 (Yle 2026-05-08) | 10+ lab-equipment tenders Mar to Oct 2026 | **Remaining lab instruments by about Feb 2027** (short lead) | Tampere University Foundation |
| Life Science Building, Oslo (NO) | stage 3 2026-12-15; OUS clinical start Q1 2027 (HSØ 2026-06-11) | Statsbygg "brukerutstyr" K9xx series, May to Oct 2026; delivery plans July to Sep 2026 | **Last OUS lab packages within weeks** | Statsbygg; Sykehusbygg HF for OUS |
| Nyt Hospital Nordsjælland, Hillerød (DK) | lab validation from 2026-09-01 (Region H Q4 2025 report); full opening not checked | audiology booths, lab robot (2026) | devices and furniture; imaging not seen | Region Hovedstaden |
| Akuttbygg Kristiansand, Sørlandet sykehus (NO) | May 2029 (HSØ T1 2026, 2026-06-11): ORs, ICU, dialysis, neonatal ICU | **none in the dataset** | built-in OR and ICU equipment now (T minus 48 months is May 2025); imaging about Feb 2027; devices 2028-29 | Helse Sør-Øst RHF / Sørlandet sykehus HF |
| Nye Aker + Nye Rikshospitalet, Oslo (NO) | 2031 (tender annex) | pendants, lamps | imaging about 2028-29; lab and devices 2030 | Helse Sør-Øst RHF |
| New National Hospital treatment core and research building, Reykjavík (IS) | treatment core end 2029; research building earlier (Ministry 2026-08-21) | elevators and modular rooms only | built-in clinical equipment now; imaging about Q3 2027; lab instruments for the research building 2027-28 | NLSH ohf |
| Sjúkrahúsið á Akureyri new building (IS) | 2031 (same ministry news) | none seen | built-in about 2027; imaging about 2028-29 | Sjúkrahúsið á Akureyri / NLSH |
| Mjøssykehuset, Moelv (NO) | 2032/2033 (HSØ T1 2026) | market dialogue (works), Apr 2026 | built-in about 2028-29; imaging about 2030 | Sykehusbygg HF / Sykehuset Innlandet |
| Malmi new hospital, Helsinki (FI) | 2035 (hel.fi project page; preliminary) | works tender 2026-03-13 | built-in about 2031; imaging about 2032-33 | City of Helsinki / HUS |

That is 12 open predictions. The short-lead ones (weeks to about 3 months) are Grensás, Heidekreis imaging, Noodi, the Life Science Building and Nyt OUH.

## Events and other fixed dates (secondary, little value for Viran's clients)
- **EU Council presidency.** The rotation order is fixed years ahead by Council decision (EU) 2016/1316 (order not re-checked today).
  TED full text, measured as months from the presidency start (call-type notices only: contract notices, prior information
  notices, voluntary ex-ante transparency notices):
  - Denmark, Jul to Dec 2025: `buyer-country = DNK AND FT ~ (formandskab)` gives 34 call-type notices in 2023-25.
    By window: {"<=-13":7,"-12..-7":12,"-6..-1":14,"0..+6":1}. In order: market dialogue for a professional congress organiser and conference
    venues (PIN 647391-2023, 2023-10-25, 20 months before); conference services contract notices (TED 112060-2024, 2024-02-22, 16
    months); host broadcaster, interpretation and cars (TED 591323-2024, 600413-2024, 621140-2024, Oct 2024, 9 months); armoured
    and VIP vehicles, temporary conference tents (TED 68999-2025, 183208-2025, Jan to Mar 2025, 5 to 3 months).
  - Poland, Jan to Jun 2025: `buyer-country = POL AND FT ~ (prezydencji)` gives 19 call-type notices. By window: {"-12..-7":2,"-6..-1":10,"0..+6":7}. The pattern is congress
    organisation 7 to 3 months before, then IT and promotion 2 months before, then cars and interpretation during the presidency.
  - Rule: venue and congress-organiser market dialogue about 20 months before, conference services 16 months, broadcast,
    interpretation and cars 9 to 7 months, armoured cars and tents 5 to 3 months. Open predictions (order not re-checked): Greece,
    Jul to Dec 2027, is now in the 9-to-7-month window for broadcast, interpretation and cars. Italy, Jan to Jun 2028, is near the
    16-month conference-services window. Lithuania, Jan to Jun 2027, is late, with mainly vehicles and tents left. None of this
    is instrument or medtech business.
- **European Capital of Culture, Oulu 2026** (designated 2021). `buyer-country = FIN AND FT ~ (kulttuuripääkaupunki)` gives 8 notices,
  2022-02 to 2023-09: R&D consultancy (VEAT 55862-2022), venue architecture (106480-2022, 327562-2022), communications (614576-2022).
  These are services 3 to 4 years before the year, with low volume. Dead for Viran's clients.
- **Bulgarian euro switch-over (1 Jan 2026).** `buyer-country = BGR AND FT ~ (еврото)` matches 28,976 notices, because almost every Bulgarian tender mentions prices in euro. It is useless as a key, and a narrower phrase was not tried. One visible example is banknote-counting machines (TED 2486-2025, 2025-01-03, 12 months before), but this is not measured.
- **Reform start dates** (Finnish wellbeing counties 2023): not measured.

## Other countries
The same source, a dated owner statement of an opening date, exists wherever public hospitals are built by a public owner:
- **Norway:** regional health authorities' tertial reports (Helse Sør-Øst, Vest, Midt, Nord) and Sykehusbygg project pages.
  Equipment is bought centrally with K9xxx codes.
- **Denmark:** quarterly reports per super-hospital project (Region H edagsorden, Region Syddanmark).
- **Finland:** wellbeing-county investment plans and press releases.
- **Iceland:** NLSH ohf and the Ministry of Health.
- **Germany:** Land hospital-investment programmes and Klinikum press releases.
- **Italy:** project CUP codes. The Monopoli sterilisation tender quotes CUP D65F23000400003, so this joins with the CUP pipeline
  in `measured.md`.
- **Outside Europe, not checked:** UK New Hospital Programme scheme list; US state Certificate-of-Need approvals; Japan
  prefectural hospital plans; Singapore MOH hospital openings (for example Woodlands, Tengah); Australian state health
  infrastructure pipelines.

## Limits
- Survivorship bias: we searched for facilities we knew were built, so "12 of 12 had tenders" is not a hit rate. Measuring a
  real rate needs the full HSØ project list (about 15 projects per report) joined to all Doffin notices. That is not done here;
  it is the next step.
- Opening dates move (by up to 5 years for Nyt OUH). Lead times are measured against the actual or latest date, not the
  first one announced.
- Gødstrup's TED matches come from a full-text search on "Gødstrup". Some notices are by the Region Midtjylland central unit
  (Viborg, Aarhus) and their text was not opened one by one. Inferred: they belong to the project because they name it.
- For several facilities the earliest dated signal was not found (Gødstrup, Nye SUS, Radiumhospitalet, NHN). Their rows give
  months before opening, not days from signal.
- The Heidekreis "end 2028" statement has no publication date. Assi's furniture row uses the award date, not the call date.
- The Malmi (2035) and Akureyri (2031) dates are preliminary.
- Delivered small devices (ultrasound, dialysis) are bought after opening as well, so the rule for small devices is weak.

## How to rerun
```
PY=/bulk2/runs/prompthack-viran/venv/bin/python
D=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/calendar-and-events
$PY -I $D/hf_scan3.py           # dataset: notices naming new facilities (titles)
$PY -I $D/hf_scan2.py           # dataset: equipment CPVs with new-building wording
$PY -I $D/hf_docs_dates.py '(?i)(Nye Aker|New Aker)'   # opening year stated in tender annexes
$PY -I $D/hf_check.py '(?i)Heidekreis'                 # has a facility had equipment tenders yet?
$PY -I $D/tedq.py godstrup2 'buyer-country = DNK AND FT ~ (Gødstrup)'   # TED full text, cached, 2.1 s spacing
$PY -I $D/tedq.py sus3 'buyer-country = NOR AND FT ~ ("Nye SUS" OR Ullandhaug)'
```
The TED cache is in `/bulk2/runs/prompthack-viran/work/calendar-and-events/tedcache/` and the saved PDFs are in `.../pdf/`.
The case table is computed in the REPL from the dates listed above. The facility list and opening dates are hand-entered from the
sources in the facilities table.
