# Follow the money and the designers (lane w3-construction-money)

Status: IN PROGRESS, last written 17:31 UTC 28 Nov 2026. Sections marked "running" are still being measured.

**The idea in one paragraph.** A public building leaves a paper trail long before its works tender: someone agrees to pay (a bank appraisal, a ministry permit, a budget line, a loan guarantee) and someone is hired to draw it (a design contest, an architect, engineers, a project manager). Each of those steps is public, dated, and names the building. We measured how many months each step comes before the works call and before each kind of fit-out call, and how often the chain actually completes. A furniture, AV, lab or medical supplier reads the clock backwards: "the architect for this school was tendered in March, so the works call comes next spring and the furniture call the spring after".

Pairs file: `/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/w3-construction-money-pairs.csv` (same columns as the main proof table). Pictures: `/bulk2/runs/prompthack-viran/work/w3-construction-money/img/`.

## The money-and-design clock

![the money-and-design clock](/bulk2/runs/prompthack-viran/work/w3-construction-money/img/clock_money.png)

Picture: `/bulk2/runs/prompthack-viran/work/w3-construction-money/img/clock_money.png`. Every row is measured; "of" counts are how many signals were followed by the tender. Months are medians (days divided by 30.44). Where a row has fewer than 5 cases it says so.

### Hospitals and health buildings

| public trace | country | months to the works call | months to the first equipment call | how often the tender followed |
|---|---|---|---|---|
| Hospital property board, first study decision | Sweden (Stockholm) | 40 (12 matched cases) | none found: Swedish equipment calls do not name the building (0 of 449) | no rate (cases found from the tender side) |
| Medical-technology planner tendered | Germany | not measured | **37** (n=12) | 11 of 46 planner calls, a floor |
| First loan in the state budget | Norway | 13 (11 cases) | **36** (n=10) | works 11 of 17 (6 wrong order); equipment **10 of 10** |
| Designer or project manager tendered | Finland | 11 (n=6, read by hand) | | 6 of 11 big hospital projects had the call on Hilma |
| Hospital property board, final decision | Sweden (Stockholm) | 11 (n=11) | none found | 11 of 13 found; 20 of 35 decisions with no named call |
| Government raises the county's borrowing limit | Finland | **8** (n=23) | 15 (n=3) | **23 of 44** buildings; 3 wrong order |
| Ministry exemption permit (2021 to Feb 2022, law ended) | Finland | 7 (n=15) | 26 (n=8) | 15 of 18 |
| The works call itself | Finland | 0 | 14 to built-in equipment (n=8); 39 to loose furniture (n=3) | 8 of 11 projects |
| Contractor's stock-exchange release | Finland; Sweden, Norway, Denmark | comes after the works call | 18 in Finland; 9 in the other Nordics | Finland **10 of 12** hospitals; Nordic 10 of 13 |
| Foundation-stone news | Finland | after | 11 (all building types, n=12) | 10 of 12 |

Earliest reliable trace for a hospital: **in Norway the loan line in the state budget (3 years before the first equipment call, never wrong in 10)**; in Germany the planner call (3 years, but only seen for a quarter); in Finland the borrowing-limit report for the works call (8 months, right about half the time) and the contractor's release for the equipment (18 months, 10 of 12).

### Schools and kindergartens (Finland)

| public trace | months to the works call | how often the works call followed | then, months from the works call to fit-out |
|---|---|---|---|
| Needs study or project plan tendered | 25 (n=9) | 8 of 23 fresh signals (all building types) | |
| Design contest | 16.5 (n=14) | **14 of 21 (67%)** | |
| Architect or main designer tendered | 16 (n=36) | 35 of 72 (49%, all building types) | |
| Engineering designers tendered | 14.5 (n=47) | 43 of 101 (43%, all building types) | |
| Owner's project manager tendered | 9 (n=14) | 14 of 41 (34%, all building types) | |
| Adviser for a life-cycle contract tendered | 6.4 (n=9) | 9 of 13 | |
| Any design-stage notice naming a school | 14 (median 424 days) | **61 of 133 (46%)** | furniture 12 (n=12), cleaning 13 (n=5), AV and IT 22 (n=5), sports equipment 49 (n=2) |

From a school's first design notice to its first fit-out call: 21 months (median 631 days), seen for 21 of 133 schools (16%); the whole chain design, works, fit-out completes on Hilma for 13. Most school furniture is bought through framework contracts and never names the school: that is why the fit-out share is low, and it is a limit of tender data, not of the clock. Earliest reliable trace for a school: **the architect or design-team tender** (about 14 to 16 months, right for about half; with the wider name rule and an eye-check, 51 to 56%).

### Universities, colleges and lab buildings

| public trace | country | months to the works call | months to equipment or fit-out | how often |
|---|---|---|---|---|
| Design team tendered | Finland | 9.5 (n=5) | | 10 of 22 fresh signals had a works call (45%), median 11.4 months |
| Engineering designers tendered | Finland | 8 (n=5) | | |
| Start grant for a state building in the budget | Norway | 4 (n=3) | **24** to the first user-equipment call (n=5) | works 3 of 4; equipment **5 of 5** |
| The works call itself | Finland | 0 | furniture 34 (n=3), AV and IT 35 (n=3), medical and teaching devices 24.5 (n=2) | 5 of 22 had a named fit-out call |
| Investment news of the state university landlord | Sweden | minus 5: the contractor call comes first | | dead: 2 of 9 |

Earliest reliable trace for a state university or lab building: **Norway's start grant** (2 years before the first equipment call, 5 of 5, and the project number in the tender title makes the join exact). In Finland universities build through their own property companies, with no public money decision per building; the design-team tender is the first trace.

## The designers' clock, measured on all of Hilma

![The designers' clock](/bulk2/runs/prompthack-viran/work/w3-construction-money/img/clock_design.png)

Picture: `/bulk2/runs/prompthack-viran/work/w3-construction-money/img/clock_design.png`

What we did. Hilma (the Finnish notice portal) holds 164,075 notices from 2018 to 27 Nov 2026. We took every notice that buys design-stage services for a building (4,395 notices: needs studies, architects, engineering designers, owner's project managers, BIM and cost consultants, alliance partners, design contests). 876 of them name a building; they describe 384 buildings. For each building we looked for a later works call and later fit-out calls from the same buyer with the same building name in the title.

**Forward test (signal first, then look what happened).** Design-stage notices published by the end of 2023, so each has had at least 35 months to play out:

| What we saw first | Buildings | Already had a works call (wrong order, dropped) | Fresh | Works call followed | Share | Median days to works call | Middle half |
|---|---|---|---|---|---|---|---|
| Any design-stage notice | 279 | 59 | 220 | 85 | 39% | 424 | 269 to 673 |
| Architect or main designer tendered | | | 72 | 35 | 49% | 425 | 264 to 635 |
| Design team tendered (type not stated) | | | 53 | 26 | 49% | 358 | |
| Engineering designers tendered | | | 101 | 43 | 43% | 378 | |
| Needs study or project plan tendered | | | 23 | 8 | 35% | 673 | |
| Owner's project manager or supervisor tendered | | | 41 | 14 | 34% | 319 | |
| BIM, cost or safety consultant tendered | | | 7 | 4 | | | |

By building type (first design-stage notice, fresh buildings only):

| Building type | Fresh buildings | Works call followed | Median days | Fit-out call followed | Median days signal to fit-out | Whole chain (design, works, fit-out) |
|---|---|---|---|---|---|---|
| Schools and kindergartens | 133 | 61 (46%) | 424 (middle half 269 to 679) | 21 (16%) | 631 | 13 |
| Universities, colleges and labs | 22 | 10 (45%) | 348 | 5 (23%) | 861 | |
| Other public buildings | 41 | 12 (29%) | 434 | | | |
| Hospitals and health centres | 16 | 2 | | | | |
| Care homes | 8 | 0 | | | | |
| All | 220 | 85 (39%) | 424 | 31 (14%) | 822 | 21 |

Read it like this: when a Finnish municipality tenders the architect for a named school, a works call for that school follows in about one case in two, a median 14 months later, and a furniture call a median 12 months after the works call. The architect notice is the earliest reliable procurement trace for schools; the needs study is earlier (22 to 25 months before works) but only one in three becomes a works call under the strict rule.

**The 39% is a floor, not the true rate.** The strict rule needs the same name in both titles. Loosening it (name stem in the works title, same buyer or same municipality) gives 109 of 179 fresh buildings = 61%. We read 39 of the extra matches by hand: 22 clearly the same building, 9 clearly not, 8 unclear. Taking the wrong ones out leaves 92 to 100 of 179, so the true follow-through is about 51% to 56%. This is the knob to tune: strict name match gives few false pairs and misses real ones; the loose rule finds more and about one in four of the extra ones is wrong.

**Hospitals do not work with the name rule.** Hospital projects carry brand names (Nova, Assi, Bridge hospital, Future hospital) and the equipment calls rarely repeat the design notice's wording. They are handled one by one below.

**The other direction (coverage).** Of the sister lane's new-build projects with a works call since 2020, 46 of 274 had a design-stage notice on Hilma that our rule finds (17%); renovations 27 of 384. Most small buildings buy design under the national threshold or through framework designers, so the design notice sees about one building in six. When it is there it is early; it is not a complete radar.

**Pairs.** 277 pairs from this test are in the CSV (208 design notice to works call, 69 design notice to fit-out call: furniture 24, IT and AV 12, sports and play 7, cleaning 6, kitchen 6, medical 5, security 3, lab 2, signage 2, textiles and art 2). Both ends of all 277 were re-read live from Hilma's public API on 28 Nov 2026: the building name and the date were found on every one.

A bug worth knowing for the sister lane: the chain lane's matcher (fi_chain.py) looks names up by 6-letter prefix but stores 5-letter stems, so names like "Tuiran" never match. Fixing it here raised strict hits from 74 to 85. Its counts are therefore slightly low, not wrong.

## Design contests in Finland: read by hand, 21 building contests 2019 to 2023

A design contest is the first procurement notice a building ever gets. Hilma has no separate notice type for it, so we took every notice 2019 to 2023 whose title says architecture or design contest for a named building (21 buildings), and read each building's later notices by hand.

**Result: 14 of 21 had a works call for the same building by 27 Nov 2026 (67%). Median 502 days (16.5 months) from contest notice to works call; range 91 to 1,088 days.** Seven have not had a works call yet (Kumpulanmäki 2019, Vuosaari senior centre 2020, Lintulammenpuisto kindergarten 2021, Oulu museum and science centre 2022, Espoolaistentalo 2022 where the design team was tendered in March 2024, Kotka town hall 2.0 2023, Turku Museum of History and the Future 2023). That is the false-alarm rate a supplier should expect: one contest in three is still not a building site three to seven years later.

| Building | Contest notice | Works call | Days | First fit-out call naming the building |
|---|---|---|---|---|
| Kruunuvuorenranta service block, Helsinki | [2020-04-30](https://www.hankintailmoitukset.fi/fi/public/procurement/35270/notice/45292/overview) | [2023-04-23](https://www.hankintailmoitukset.fi/fi/public/procurement/86768/notice/126542/overview) | 1088 | none yet |
| Karstula fire station | [2020-11-27](https://www.hankintailmoitukset.fi/fi/public/procurement/44350/notice/59334/overview) | [2022-04-11](https://www.hankintailmoitukset.fi/fi/public/procurement/68372/notice/98379/overview) | 500 | [2022-10-18](https://www.hankintailmoitukset.fi/fi/public/procurement/76881/notice/110898/overview) fit-out: other supply or service (690 days after the contest) |
| Kaijonharju kindergarten, Oulu | [2021-04-14](https://www.hankintailmoitukset.fi/fi/public/procurement/51373/notice/70261/overview) | [2022-07-14](https://www.hankintailmoitukset.fi/fi/public/procurement/73563/notice/105407/overview) | 456 | [2023-08-27](https://www.hankintailmoitukset.fi/fi/public/procurement/91987/notice/135212/overview) fit-out: cleaning (865 days after the contest) |
| Turku ferry terminal | [2021-11-12](https://www.hankintailmoitukset.fi/fi/public/procurement/59185/notice/83501/overview) | [2022-02-11](https://www.hankintailmoitukset.fi/fi/public/procurement/64844/notice/92212/overview) | 91 | none yet |
| Tuira multi-purpose school, Oulu | [2021-11-18](https://www.hankintailmoitukset.fi/fi/public/procurement/60354/notice/85284/overview) | [2023-02-24](https://www.hankintailmoitukset.fi/fi/public/procurement/83182/notice/120949/overview) | 463 | [2024-11-06](https://www.hankintailmoitukset.fi/fi/public/procurement/103523/notice/150738/overview) fit-out: other supply or service (1084 days after the contest) |
| Karhula school centre, Kotka | [2022-02-25](https://www.hankintailmoitukset.fi/fi/public/procurement/64413/notice/91623/overview) | [2025-01-22](https://www.hankintailmoitukset.fi/fi/public/procedure/13386/enotice/19438/) | 1062 | [2026-02-06](https://www.hankintailmoitukset.fi/fi/public/procedure/26786/enotice/40170/) fit-out: furniture (1442 days after the contest) |
| Alakylä school, Oulu | [2022-03-23](https://www.hankintailmoitukset.fi/fi/public/procurement/67608/notice/96424/overview) | [2023-09-13](https://www.hankintailmoitukset.fi/fi/public/procurement/92750/notice/136479/overview) | 539 | none yet |
| Aleksinkulma, Oulu | [2023-04-28](https://www.hankintailmoitukset.fi/fi/public/procurement/85709/notice/124867/overview) | [2024-06-04](https://www.hankintailmoitukset.fi/fi/public/procurement/100513/notice/146927/overview) | 403 | none yet |
| Kouvola theatre | [2023-05-04](https://www.hankintailmoitukset.fi/fi/public/procurement/87358/notice/127387/overview) | [2025-02-12](https://www.hankintailmoitukset.fi/fi/public/procedure/13988/enotice/20367/) | 650 | none yet |
| Puolivälinkangas multi-purpose school, Oulu | [2023-05-12](https://www.hankintailmoitukset.fi/fi/public/procurement/84327/notice/122715/overview) | [2025-03-28](https://www.hankintailmoitukset.fi/fi/public/procurement/107470/notice/155709/overview) | 686 | none yet |
| Meri-Rastila multi-purpose school, Helsinki | [2023-11-28](https://www.hankintailmoitukset.fi/fi/public/procedure/1188/enotice/1319/) | [2025-11-06](https://www.hankintailmoitukset.fi/fi/public/procedure/22410/enotice/33469/) | 709 | none yet |
| Karstula library | [2023-12-05](https://www.hankintailmoitukset.fi/fi/public/procurement/95091/notice/140128/overview) | [2024-05-31](https://www.hankintailmoitukset.fi/fi/public/procurement/100426/notice/146826/overview) | 178 | none yet |
| Pöllönkangas kindergarten, Oulu | [2023-12-22](https://www.hankintailmoitukset.fi/fi/public/procedure/2936/enotice/3461/) | [2025-05-09](https://www.hankintailmoitukset.fi/fi/public/procedure/16571/enotice/24533/) | 504 | none yet |

Join rule: same buyer and the building's name in both titles. Both ends of every row were re-read live from Hilma's public API on 28 Nov 2026 (name and date found).

Two things to know. The Turku ferry terminal works call 91 days after the contest was for the pier, not the building, so the short end of the range is site works. And the contest does not tell you the size of the fit-out: it tells you that a named building with a named owner has entered the pipe.

## Design contests elsewhere in the Nordics (TED): worked cases only, no rate

TED carries 9,260 design-contest notices for 2015 to 2022 in the whole EU (query `notice-type=cn-desg`). We pulled the 288 Nordic ones with a building in the title and looked for a later works call by the same buyer. The automatic match was too loose (same town, different building: a hospital contest matched a church), so only pairs read by eye are kept. **This gives a clock, not a hit rate**: old TED notices carry no title in the search API and the API returns at most 100 hits per buyer, so a missing works call proves nothing.

10 Nordic buildings outside Finland, contest call to first works call: median **686.5 days (23 months)**, shortest 112, longest 1073. That is slower than the Finnish contests on Hilma (median 502 days), and slower than a plain architect tender (about 14 months).

| building | country | contest call | first works call | days | fit-out call |
|---|---|---|---|---|---|
| Bytoften day-care centre, Hvidovre | DNK | [2017-01-10](https://ted.europa.eu/en/notice/-/detail/8873-2017) | [2019-12-19](https://ted.europa.eu/en/notice/-/detail/601834-2019) | 1073 |  |
| Hogsnes nursing home, Tønsberg | NOR | [2017-10-06](https://ted.europa.eu/en/notice/-/detail/395112-2017) | [2019-10-03](https://ted.europa.eu/en/notice/-/detail/465308-2019) | 727 | [2021-12-20 medical equipment](https://ted.europa.eu/en/notice/-/detail/651681-2021) (+1536 d) |
| Finnish-Russian School new building, Helsinki | FIN | [2017-10-27](https://ted.europa.eu/en/notice/-/detail/428979-2017) | [2018-09-01](https://ted.europa.eu/en/notice/-/detail/381790-2018) | 309 |  |
| Fjelltun school, Strand | NOR | [2018-04-27](https://ted.europa.eu/en/notice/-/detail/185896-2018) | [2020-05-15](https://ted.europa.eu/en/notice/-/detail/228226-2020) | 749 |  |
| New Dybkær school, Silkeborg | DNK | [2019-06-18](https://ted.europa.eu/en/notice/-/detail/283300-2019) | [2021-03-15](https://ted.europa.eu/en/notice/-/detail/127475-2021) | 636 | [2023-03-17 furniture](https://ted.europa.eu/en/notice/-/detail/160438-2023) (+1368 d) |
| Lagmansgården reform school, Pedersöre | FIN | [2019-12-06](https://ted.europa.eu/en/notice/-/detail/579828-2019) | [2023-04-24](https://ted.europa.eu/en/notice/-/detail/241323-2023) | 1235 |  |
| Vordingborg town hall (Borgernes Hus) | DNK | [2020-02-21](https://ted.europa.eu/en/notice/-/detail/88298-2020) | [2021-06-01](https://ted.europa.eu/en/notice/-/detail/272751-2021) | 466 |  |
| New Vendelbo centre, Sindal | DNK | [2020-04-07](https://ted.europa.eu/en/notice/-/detail/164943-2020) | [2022-01-25](https://ted.europa.eu/en/notice/-/detail/39624-2022) | 658 |  |
| Maatulli school and day-care, Helsinki | FIN | [2020-06-25](https://ted.europa.eu/en/notice/-/detail/297083-2020) | [2020-11-06](https://ted.europa.eu/en/notice/-/detail/528943-2020) | 134 |  |
| New church at Højvangen, Skanderborg | DNK | [2020-12-11](https://ted.europa.eu/en/notice/-/detail/599130-2020) | [2022-10-07](https://ted.europa.eu/en/notice/-/detail/545838-2022) | 665 |  |
| Oceanbadet swimming hall, Helsingborg | SWE | [2021-09-17](https://ted.europa.eu/en/notice/-/detail/471361-2021) | [2023-10-18](https://ted.europa.eu/en/notice/-/detail/631844-2023) | 761 |  |
| Tårnet centre, Bærum | NOR | [2022-05-27](https://ted.europa.eu/en/notice/-/detail/287507-2022) | [2022-09-16](https://ted.europa.eu/en/notice/-/detail/508101-2022) | 112 |  |
| Kiiminkipuisto school extension, Oulu | FIN | [2024-10-23](https://ted.europa.eu/en/notice/-/detail/642808-2024) | [2025-12-23](https://ted.europa.eu/en/notice/-/detail/858151-2025) | 426 |  |
| NEXT Campus Nørrebro new building, Copenhagen | DNK | [2024-12-16](https://ted.europa.eu/en/notice/-/detail/767242-2024) | [2026-11-24](https://ted.europa.eu/en/notice/-/detail/815212-2026) | 708 |  |
| New museum building at Domkirkeodden, Hamar | NOR | [2021-04-19](https://ted.europa.eu/en/notice/-/detail/193176-2021) | not found in this run | | [2025-03-20 furniture](https://ted.europa.eu/en/notice/-/detail/180496-2025) (+1431 d), [2025-03-20 AV equipment](https://ted.europa.eu/en/notice/-/detail/181870-2025) (+1431 d) |

What we saw, predicted, got, for one of them. **Saw:** 18 June 2019, Silkeborg municipality opens a design contest for the new Dybkær school. **Predicted:** a main works call about two years later, loose furniture about two years after that. **Happened:** works call 15 March 2021 (+636 days), loose furniture call 17 March 2023 (+1,368 days), same buyer, the school's name in both titles.

The freshest one is a prediction that just came true: NEXT Campus Nørrebro contest 16 December 2024, demolition call 24 November 2026 and main contract call 26 November 2026 (+708 and +710 days), two days before this was written. By this clock the furniture and workshop-equipment calls fall in 2028.

All 19 pairs were checked by fetching both notices from ted.europa.eu on 28 November 2026 (script `/bulk2/runs/prompthack-viran/work/w3-construction-money/scripts/nordic_pairs.py`).

## The life-cycle adviser: a small notice that says "a big works call is six months away"

Rule in one sentence: when a Finnish city tenders an adviser or consultant "for the life-cycle project" (elinkaarihanke: one firm designs, builds and maintains the building for about 20 years), the life-cycle works call for the same building follows.

Source: Hilma index, services notices whose title has "elinkaari" plus adviser words (script `/bulk2/runs/prompthack-viran/work/w3-construction-money/scripts/fin_notices.py`). 13 such adviser notices name a building, 2018 to 2025.

- **How often right: 9 of 13** had the life-cycle works call found afterwards. 2 clear false alarms (Lappeenranta arena and Hiedanranta: no call), 1 went ahead but the call was not found (Vääksy), 1 unclear (Spesia).
- **How early: median 196 days (6 months)**, shortest 62, longest 540 (n=9).
- **Who else sees it:** anyone reading Hilma, but it is a 100,000 euro services notice with no CPV for construction; a works alert never fires on it.
- **What a supplier does:** these are the biggest school contracts in the country and the life-cycle firm buys the furniture, kitchen and AV itself for 20 years of service. So the customer is not the city but the three or four bidding consortia: get specified by them during the call, which this notice dates six months ahead.

| building | adviser tender | life-cycle works call | days |
|---|---|---|---|
| Lauritsala new school, Lappeenranta | [2018-09-21](https://www.hankintailmoitukset.fi/fi/public/procurement/9065/notice/10697/overview) | [2018-11-22](https://www.hankintailmoitukset.fi/fi/public/procurement/11201/notice/35578/overview) | 62 |
| Language and adult upper secondary school, Helsinki | [2019-04-04](https://www.hankintailmoitukset.fi/fi/public/procurement/17298/notice/19997/overview) | [2019-10-31](https://www.hankintailmoitukset.fi/fi/public/procurement/27159/notice/29528/overview) | 210 |
| Renkomäki multi-purpose building, Lahti | [2019-04-18](https://www.hankintailmoitukset.fi/fi/public/procurement/17642/notice/20414/overview) | [2019-10-31](https://www.hankintailmoitukset.fi/fi/public/procurement/24198/notice/29141/overview) | 196 |
| Myllypuro campus of Helsinki Vocational College | [2019-10-07](https://www.hankintailmoitukset.fi/fi/public/procurement/27528/notice/34063/overview) | [2020-04-19](https://www.hankintailmoitukset.fi/fi/public/procurement/34533/notice/44169/overview) | 195 |
| Valkeala multi-purpose school, Kouvola | [2020-01-24](https://www.hankintailmoitukset.fi/fi/public/procurement/29827/notice/37140/overview) | [2020-06-26](https://www.hankintailmoitukset.fi/fi/public/procurement/38232/notice/49786/overview) | 154 |
| Roihupelto campus of Helsinki Vocational College | [2020-04-02](https://www.hankintailmoitukset.fi/fi/public/procurement/32359/notice/43017/overview) | [2020-12-03](https://www.hankintailmoitukset.fi/fi/public/procurement/40568/notice/59562/overview) | 245 |
| Melkinlaituri school and kindergarten, Helsinki | [2022-01-21](https://www.hankintailmoitukset.fi/fi/public/procurement/63815/notice/90745/overview) | [2023-04-14](https://www.hankintailmoitukset.fi/fi/public/procurement/86217/notice/125649/overview) | 448 |
| Kindergarten renewal programme, Turku | [2022-11-03](https://www.hankintailmoitukset.fi/fi/public/procurement/77599/notice/112042/overview) | [2024-04-26](https://www.hankintailmoitukset.fi/fi/public/procedure/6819/enotice/8854/) | 540 |
| Nissniku school, Kirkkonummi | [2023-05-28](https://www.hankintailmoitukset.fi/fi/public/procurement/88756/notice/129515/overview) | [2023-12-10](https://www.hankintailmoitukset.fi/fi/public/procedure/2490/enotice/2900/) | 196 |

## Hospitals: read one by one

Hospitals are the building type Viran cares about most and the one where automatic name matching fails, so we read the notices of each big Finnish hospital project by hand on Hilma (2018 on) and on TED (older notices), keeping only notices that carry the project's own name.

| Hospital project | Designer or project manager tendered | Main works or alliance call | First equipment call naming the project | Days after works call | First loose-furniture call | Days after works call |
|---|---|---|---|---|---|---|
| Lapland central hospital extension | before 2018 or not found | [2019-01-03](https://www.hankintailmoitukset.fi/fi/public/procurement/12780/notice/14608/overview) | [2020-03-19](https://www.hankintailmoitukset.fi/fi/public/procurement/33010/notice/41848/overview) instrument washers (prior notice) | 441 | [2021-06-25](https://www.hankintailmoitukset.fi/fi/public/procurement/55604/notice/77623/overview) | 904 |
| Päijät-Häme central hospital, phase RV7 | before 2018 or not found | [2018-09-24](https://www.hankintailmoitukset.fi/fi/public/procurement/9358/notice/10759/overview) | [2020-01-12](https://www.hankintailmoitukset.fi/fi/public/procurement/28723/notice/35790/overview) cart washers | 475 |  |  |
| Ratamo centre, Kouvola | before 2018 or not found | [2019-05-17](https://www.hankintailmoitukset.fi/fi/public/procurement/18755/notice/23032/overview) | [2020-01-12](https://www.hankintailmoitukset.fi/fi/public/procurement/28451/notice/35788/overview) kitchen equipment and furniture | 240 |  |  |
| Bridge hospital, Helsinki | [2018-03-23](https://ted.europa.eu/en/notice/-/detail/128211-2018) (after the works call) | [2016-12-30](https://ted.europa.eu/en/notice/-/detail/464028-2016) | [2019-07-03](https://www.hankintailmoitukset.fi/fi/public/procurement/13900/notice/15875/overview) fixed hospital equipment lots 1-2 | 915 | [2021-06-04](https://ted.europa.eu/en/notice/-/detail/279252-2021) | 1617 |
| New Heart main hospital renewal, Kuopio | [2017-03-23](https://ted.europa.eu/en/notice/-/detail/107949-2017) (156 days before) | [2017-08-26](https://ted.europa.eu/en/notice/-/detail/336404-2017) | [2018-11-02](https://www.hankintailmoitukset.fi/fi/public/procurement/10725/notice/12299/overview) bed washing machines | 433 |  |  |
| Future hospital OYS 2030, Oulu | before 2018 or not found | [2018-09-26](https://www.hankintailmoitukset.fi/fi/public/procurement/9439/notice/10857/overview) | [2018-12-19](https://www.hankintailmoitukset.fi/fi/public/procurement/26410/notice/32134/overview) pneumatic tube system | 84 | [2021-12-12](https://www.hankintailmoitukset.fi/fi/public/procurement/61283/notice/88196/overview) | 1173 |
| Laakso joint hospital, Helsinki | [2018-03-03](https://ted.europa.eu/en/notice/-/detail/96395-2018) (1000 days before) | [2020-11-27](https://www.hankintailmoitukset.fi/fi/public/procurement/40931/notice/59082/overview) | [2025-04-03](https://www.hankintailmoitukset.fi/fi/public/procedure/15456/enotice/22765/) dose boxes | 1588 |  |  |
| ESPER hospital renewal, Mikkeli | before 2018 or not found | [2018-12-17](https://www.hankintailmoitukset.fi/fi/public/procurement/12638/notice/31785/overview) | [2019-04-12](https://www.hankintailmoitukset.fi/fi/public/procurement/17646/notice/20419/overview) fixed hospital equipment | 116 |  |  |
| Psychiatry new building, Turku (phase 1) | [2020-10-07](https://www.hankintailmoitukset.fi/fi/public/procurement/41436/notice/54905/overview) (368 days before) | [2021-10-10](https://www.hankintailmoitukset.fi/fi/public/procurement/59246/notice/83594/overview) | not yet |  |  |  |
| Psychiatry new building, Turku (phase 2) | [2024-10-10](https://www.hankintailmoitukset.fi/fi/public/procedure/10626/enotice/15021/) (244 days before) | [2025-06-11](https://www.hankintailmoitukset.fi/fi/public/procedure/17410/enotice/25886/) | not yet |  |  |  |
| Malmi new hospital, Helsinki | [2022-11-14](https://ted.europa.eu/en/notice/-/detail/631255-2022) (1215 days before) | [2026-03-13](https://ted.europa.eu/en/notice/-/detail/177746-2026) | not yet |  |  |  |

**The hospital clock, from these cases:**
- Designer tendered to main works call: median 334 days (11 months), 6 cases, range 156 to 1215 days. Big new hospitals take 33 to 40 months (Laakso, Malmi); extensions and second phases 5 to 12 months.
- Main works call to the first equipment call that names the project: median 437 days (14 months), 8 hospitals, middle half 209 to 585 days. What comes first is always equipment that is built into the walls: pneumatic tube, instrument washers, fixed hospital equipment lots, kitchen machines.
- Main works call to loose furniture: 3 hospitals, 904, 1173, 1617 days (30 to 53 months).
- These are counts on 11 projects read by hand, not a sample of all hospitals. Projects whose main works call was before 2017 (Nova, Kainuu, Turku T3, Assi) are left out because their start is outside the data we could read; their equipment calls are in the Finland lane's files.

**What a medical supplier does with it.** When the main works or alliance call for a named hospital appears, put the first built-in equipment call in the diary 7 to 19 months out (the middle half of cases) and the loose equipment and furniture 2.5 to 4.5 years out, then watch that one buyer and its property company. The project name is the search key: every one of the 31 Lapland equipment notices starts with the same four words.

All 37 hospital pairs are in the CSV; every Hilma end was re-read live on 28 Nov 2026 and every TED end came from the TED search API the same day.

## Finland: who must say yes with money, and when (measured on the Government's own decision register)

A subagent crawled all 740 Government sessions from January 2021 to 27 November 2026 (10,967 decisions, https://valtioneuvosto.fi/paatokset) and paired every money decision that names a building with the Hilma tenders for that building. 100 pairs, every tender end re-fetched live. Full report: `/bulk2/runs/prompthack-viran/work/w3-construction-money/fistate/RESULT.md`.

![order check](/bulk2/runs/prompthack-viran/work/w3-construction-money/fistate/img/01_order_check.png)
![lead times](/bulk2/runs/prompthack-viran/work/w3-construction-money/fistate/img/02_lead_times.png)

| money decision | verdict | buildings named | decision came first | months to works call | months to first equipment or fit-out call |
|---|---|---|---|---|---|
| Government raises a wellbeing county's borrowing authority; the attached report names each building with euros | **WORKS, live** | 44 | 23 of 44 (3 wrong order, 18 no tender found) | **8.3** (median 253 days, middle half 148 to 381, n=23) | 14.7 (n=3: 147, 446, 693 days) |
| Ministry exemption permit for a hospital or care building (2021 to Feb 2022; the law has ended) | **WORKED, now historic** | 18 | 15 of 18 | **6.5** (median 199 days, 35 to 563, n=15) | **25.8** (median 785 days, n=8) |
| Government finance committee lease decision for a state building (police, courts, labs, state schools) | **WEAK for works, usable for fit-out** | 50 | 11 of 50 (23 tender first, 16 none found) | 3.0 when right (n=11) | 25.0 (median 760 days, n=5) |
| City loan guarantee for a building company | **DEAD** | 11 | 1 of 11 | the guarantee comes a median 90 days after the works call | |
| ARA special-group housing grant | **DEAD** | 7 | 0 of 7 | the grant comes a median 185 days after the works call | |
| Financing tendered on Hilma | **DEAD by rarity** | 2 notices in 8 years | 1 of 2 | | |

**The live one, in plain words.** Since 2023 a wellbeing county cannot borrow for a hospital, health centre or fire station beyond its limit without the Government saying yes. The yes is a public decision, about 15 a year, and its attached report lists each building with its cost and judges it "necessary" or not. The building name is only inside the PDF, not in the decision title, so a keyword alert on the register never sees it.

- **How early:** works call a median 8.3 months later; equipment a year or more after that.
- **How often right:** 23 of 44 buildings (52%). The 18 "nothing found" are mostly small works bought under framework contracts, buildings a municipality or private lessor builds, and conditional approvals.
- **False alarms, and the knob:** all 3 wrong-order cases were described in the report itself as already running; dropping those leaves 23 of 41.
- **What a supplier does:** read each report the day it is published. It names device and ICT money per building (for example "ICT fit-out 2026 to 2032, 2.03 million euro" for two HUS renovations).

**Worked case: Peijas hospital operating department (HUS).** Saw: 14 November 2024, the Government raises HUS's borrowing authority and the report names the extension and renovation of the Peijas operating department ([decision](https://valtioneuvosto.fi/paatokset/paatos?decisionId=2505)). Predicted: works call within a year, fixed hospital equipment after it. Happened: [works call 26 January 2025](https://www.hankintailmoitukset.fi/fi/public/procedure/13517/enotice/19664/) (+73 days), [fixed hospital equipment call 3 February 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/26542/enotice/39822/) (+446 days). Caveat: a works prior notice was out 48 days before the decision.

**Worked case: HUS Naistenklinikka.** Permit 18 February 2021, works call +91 days, fixed hospital equipment call +736 days; then wing B: borrowing decision 4 September 2025, works call +348 days. Picture: `/bulk2/runs/prompthack-viran/work/w3-construction-money/fistate/img/04_story_hospital_naistenklinikka.png`

![Naistenklinikka](/bulk2/runs/prompthack-viran/work/w3-construction-money/fistate/img/04_story_hospital_naistenklinikka.png)

**Worked case: Lagmansgården state school home.** Design contest on TED 6 December 2019, lease decision 8 April 2021, works call +743 days, kitchen +1,009, furniture +1,146. Picture: `/bulk2/runs/prompthack-viran/work/w3-construction-money/fistate/img/05_story_state_school_lagmansgarden.png`

**Open predictions from 2026 decisions (no works call on Hilma by 27 November 2026):** Mäntsälä new fire station (decision 19 February 2026), Lohja hospital wing C renovation (11 June), OYS psychiatric inpatient centre (3 September), Pirkkala housing unit for the elderly, 17.7 million euro (8 October), Kitee 120-place housing unit and Uuro fire station (8 October), helicopter landing place at Kymenlaakso central hospital (15 October), Sukeva fire station (29 October), Vainikkala fire station (12 November), Kolari health and social centre, 20.6 million euro (26 November). By the measured clock their works calls fall 5 to 13 months after each date.

**One case, not a rule: the hospital asks banks for the loan in a public tender.** Lapland central hospital tendered "arranging the financing of the investment" on Hilma on [11 December 2018](https://www.hankintailmoitukset.fi/fi/public/procurement/12691/notice/14510/overview), 23 days before the alliance works call and 15 to 30 months before 31 medical-equipment notices that carry the project's name. Only 2 such notices exist in 8 years, so it is a curiosity.

## Odd public traces of a building: the contractor's stock-exchange release, the foundation stone, the project's own web domain and company

A subagent tested the strange ones on real records (95 pairs, both ends checked live). Full report with all cases, wrong-way cases and a survey of what the best commercial products do: `/bulk2/runs/prompthack-viran/work/w3-construction-money/mad/RESULT.md`.

![scoreboard](/bulk2/runs/prompthack-viran/work/w3-construction-money/mad/img/07_scoreboard.png)

| idea | verdict | n | how early | how often right | who else can see it |
|---|---|---|---|---|---|
| Contractor stock-exchange / press release names the building -> buyer's equipment and fit-out notices | **WORKS** for hospitals, **WEAK** for schools | Finland: 89 buildings, 57 testable. Nordic: 13 hospital projects | Finland: median 534 days to the first fit-out notice (quartiles 338 / 872, min 86, max 1,817). Nordic: median 270.5 days (139 / 574.5, min 9, max 1,084) | Finland hospitals 10 of 12, schools and other 16 of 45, all 26 of 57. Nordic hospitals 10 of 13 | Anyone can read the release. Paid project databases record the contractor. We found no one selling the link to the buyer's later equipment tenders |
| "Ready in ..." date in that release, used as a clock | **WORKS** | 21 buildings, 122 notices | First furniture notice a median 618 days before the stated date (n=8), first medical 393 days (n=6), first notice of any kind 186 days (n=21) | 100 of 122 fit-out notices came before the stated date, 68 in its last 24 months, 40 in its last 12 | Same as above |
| Foundation-stone news | **WORKS**, small n | 18 ceremonies, 12 with a named equipment notice | Median 338 days (256 / 435, min -570, max 466) | First equipment notice came after the stone in 10 of 12 | Local press and the contractor's feed. No vendor found using it as a timer |
| Project .fi domain | **WEAK** | 28 project domains, 21 testable, 7 hospitals | Hospitals: median 1,284 days to the first fit-out notice (n=5). All: 692 days (n=12). To the first works call after it: 642 days (n=10) | A fit-out notice followed in 10 of 21 (hospitals 5 of 7). The works call came BEFORE the domain in 3 of 21 | The registry is open data. We found no one watching it for buildings |
| Building gets its own company (trade register) | **WEAK**: exact when it happens, rare | 16 named single-building companies; 72 property companies among Hilma buyers; blind watch list 138 | Median 194 days to the company's first notice (16 named); 440 days (72) | Registered before its first notice: 15 of 16 (71 of 72). Blind keyword watch: only 7 of 138 ever tender under their own ID | Register is free. Credit bureaus sell new-company alerts. Who owns the company is paid data |
| Topping-out news | **WEAK**: too late | 11 ceremonies, 5 with a named notice | Median 69 days (5 / 100, min -620, max 147) | 4 of 5 | Same as foundation stone |
| Designer's own release | **ONE CASE** each way | 3 releases | 231 days to the works prior notice, 652 days to the first medical prior notice (Lapland) | 2 right, 1 wrong way | Paid project databases record the designers |
| Elevator order release (KONE) | **ONE CASE** | 1 | 632 days to the first medical prior notice | 1 of 1, but the buyer's lift works call was 337 days BEFORE the release | Public news |
| Domain shows the building's name before the press does | **ONE CASE** | 1 | 15 days before the national broadcaster reported the name | 1 of 1 | Open registry |
| TLS certificate logs (crt.sh) | **DEAD** | 12 project domains | Never earlier than the domain itself: same day 1, next day 1, 85 to 1,576 days later 5, no certificate at all 5 | 0 of 12 add any lead | Free |
| Moving, signage, art, locking notices on Hilma | **DEAD** | 11 buildings | Late | Such a notice was the first fit-out notice in 1 of 11 buildings. Only 17 moving, 7 signage, 12 art and 25 locking notices exist among 8,981 notices that name a building | Everyone on Hilma |
| Norway: building company in Bronnoysund | **ONE CASE**, not usable | 1 | - | The company is the operator; tenders go out under the municipality | Free |
| Crane / aviation-obstacle permits, grid and district-heat connections, project EPDs, trademarks | **UNTESTED** | 0 | - | No open, dated, per-building register found today (details in section 2.9) | - |

**The one that works: the listed contractor says it will build a named hospital.** A stock-exchange release is dated to the minute, names the building, the price and the "ready in" date. It comes after the works tender is won, so it says nothing about the works call, but it leads the buyer's equipment tenders: Finnish hospitals 10 of 12, first fit-out notice a median 534 days later; Sweden, Norway and Denmark 10 of 13 on TED. Order check: 151 fit-out notices after the release against 7 before in Finland. The "ready in" date in the release is a clock of its own: the first furniture notice comes a median 618 days before it (n=8), the first medical one 393 days before (n=6).

**Worked case: Assi hospital, Hämeenlinna.** Saw: 16 October 2018 the hospital district registered [ahvenistonsairaala.fi](https://rdap.fi/rdap/rdap/domain/ahvenistonsairaala.fi); 29 January 2021 [Skanska's release](https://mfn.se/cis/a/skanska/skanska-builds-hospital-in-hameenlinna-finland-for-eur-272m-about-sek-2-8-billion-d3c63efc): 272 million euro, ready by the end of 2025. Predicted: imaging, monitoring, beds and furniture calls naming the hospital 1 to 4 years before the end of 2025. Happened: [imaging prior notice 22 April 2022](https://www.hankintailmoitukset.fi/fi/public/procurement/69354/notice/98976/overview) (+1,284 days from the domain, +448 from the release), then [PET and SPECT cameras 29 November 2023](https://www.hankintailmoitukset.fi/fi/public/procedure/2169/enotice/2500/), [MRI and CT 30 November 2023](https://www.hankintailmoitukset.fi/fi/public/procedure/2208/enotice/2552/), [mammography 6 March 2024](https://www.hankintailmoitukset.fi/fi/public/procedure/5177/enotice/6495/).

![Assi](/bulk2/runs/prompthack-viran/work/w3-construction-money/mad/img/01_case_assi_hospital.png)

**Worked case, Sweden: Västerås new emergency hospital.** [NCC release 19 May 2022](https://mfn.se/cis/a/ncc/ncc-to-construct-new-emergency-hospital-in-vasteras-planning-now-initiated-0ad5a852), [medical equipment prior notice 28 September 2022](https://ted.europa.eu/en/notice/-/detail/528465-2022) (+132 days), [MRI call 3 March 2023](https://ted.europa.eu/en/notice/-/detail/129156-2023) (+288 days). Picture: `/bulk2/runs/prompthack-viran/work/w3-construction-money/mad/img/06_case_vasteras_sweden.png`

Other pictures: `/bulk2/runs/prompthack-viran/work/w3-construction-money/mad/img/02_case_kirkkonummi.png`, `/bulk2/runs/prompthack-viran/work/w3-construction-money/mad/img/03_case_oys_hospital.png`, `/bulk2/runs/prompthack-viran/work/w3-construction-money/mad/img/04_lead_time_distributions.png`, `/bulk2/runs/prompthack-viran/work/w3-construction-money/mad/img/05_completion_date_clock.png`.

**What a supplier does:** subscribe to the release feeds of the ten listed Nordic contractors (free), keep only releases naming a hospital or campus, and put the buyer on a call list with the "ready in" date minus 13 to 20 months as the tender window.

**Open predictions from this sub-study (signal seen, equipment tender not yet out):**

- Pori hospital building: Skanska release 2026-11-02 (https://mfn.se/cis/a/skanska/skanska-to-build-hospital-building-in-pori-finland-for-eur-78m-about-sek-850m-acf605e3).
- Oulu, new hospital building: NCC release 2025-10-08 (https://mfn.se/cis/a/ncc/ncc-to-construct-new-hospital-building-in-oulu-finland-e58fdd75).
- Turku hospital project, second phase: Skanska release 2026-01-21 (https://mfn.se/cis/a/skanska/skanska-builds-the-second-phase-of-a-hospital-project-in-turku-finland-for-eur-50m-about-sek-540m-3647d773).
- Tampere university hospital, new building complex: SRV release 2026-09-25 (https://news.cision.com/fi/srv-yhtiot-oyj/r/srv-ja-pirkanmaan-hyvinvointialue-allekirjoittaneet-toteutussopimuksen-tampereen-yliopistollisen-sai,c4400666).
- Hyvinkaa Areena: foundation stone 2025-08-28, topping out 2026-09-09, completion stated for spring 2027 (https://news.cision.com/fi/srv-yhtiot-oyj/r/hyvinkaa-areena-saavutti-harjakorkeutensa---rakentaminen-etenee-kohti-kevaan-2027-valmistumista,c4393660).
- Rovaniemi main police station: foundation stone 2026-09-28 (https://news.cision.com/fi/srv-yhtiot-oyj/r/rovaniemen-uuden-paapoliisiaseman-rakentaminen-etenee---rakennuksen-peruskivi-muurattiin-tanaan,c4401475).
- Kiruna new hospital: NCC release 2026-04-15 (https://mfn.se/cis/a/ncc/ncc-awarded-contract-for-new-hospital-in-kiruna-4c89cd4b). Karlstad emergency hospital: Skanska release 2026-06-15 (https://mfn.se/cis/a/skanska/skanska-builds-emergency-hospital-and-associated-buildings-at-karlstad-central-hospital-for-about-sek-4-4-billion-1d3a31db).
- Domains with no named tender yet: hipposareena.fi (2026-02-05), kuusamokampus.fi (2026-03-24), kauhajoenkampus.fi (2026-06-01), levikampus.fi (2025-03-10), keskustakampus.fi (2024-11-07), riihimaensotekeskus.fi (2024-02-29). Each grant date can be read at https://rdap.fi/rdap/rdap/domain/<name>.

## Norway, Sweden, Denmark: the national budget as an equipment calendar

A subagent measured the money gates of the other Nordic countries against Doffin (Norway's tender portal), TED and Hilma: 189 strict pairs, 79 of them medical or lab equipment. Full report: `/bulk2/runs/prompthack-viran/work/w3-construction-money/nordic/RESULT.md`. Across everything, 36 pairs ran the wrong way, and **none of them was an equipment tender**: the designer and the partnering contractor are sometimes hired before the money, the equipment never is.

![how early is the money](/bulk2/runs/prompthack-viran/work/w3-construction-money/nordic/img/lead_days_by_gate.png)

| idea | verdict | n | how early | how often right | who else can see it |
|---|---|---|---|---|---|
| 1. Norway: state hospital loan in the budget -> named equipment tenders (medical, lab, furniture, AV) | WORKS | 10 hospitals with a first equipment call; 43 equipment pairs | first equipment call: median 1,090 days after the loan (quartiles 979 and 1,479; min 694, max 2,045) | 10 of 10 after the loan; of 18 loans older than 5 years, 13 have a named equipment call | Anyone: the budget is public. Few read the loan table as a 3-year equipment calendar |
| 2. Norway: state hospital loan -> named works call | WEAK | 17 hospitals with a works call since 2017 | median 91 days over all 17; median 393 days over the 11 that ran loan-first (min 72, max 1,211) | 11 of 17; 6 works calls came 35 to 307 days before the loan | Anyone; contractors already follow the health trusts' own plans |
| 4. Norway: Statsbygg start grant -> works call and user-equipment tenders (universities, labs, museum) | WORKS, small n | 6 buildings, 35 pairs | works call 39, 126 and 267 days after; first equipment call median 742 days (min 66, max 941) | works 3 of 4; equipment 5 of 5 | Anyone; the project number in the tender title makes the join exact |
| 7. Denmark: quality-fund final commitment -> equipment tenders | WORKS, very long | 3 hospitals, 29 pairs (26 equipment) | equipment calls median 3,562 days (about 10 years) after the commitment was public | 3 of 3 hospitals have named equipment calls; order check not possible before 2017 | Anyone; the 16 projects are a closed, known list |
| 10. Sweden: Locum board implementation decision -> named works call | WORKS for the call date, WEAK for coverage | 13 buildings (15 of 35 decisions) | median 278 days over 13; 350 days over the 11 decision-first (min 14, max 1,555) | 11 of 13; 20 of 35 decisions have no named call | Anyone; PDFs sit in a board archive nobody indexes |
| 11. Sweden: Locum early gates (study, direction, planning decision) -> named works call | WORKS on matched cases | 12 buildings | median 1,222 days (3.3 years); min 336, max 2,182 | 12 of 12 matched cases; cases were found from the tender side, so this is not a hit rate | Anyone |
| 12. Sweden: Akademiska Hus investment news -> named works call | DEAD (runs backwards) | 9 buildings | median -146 days: the contractor call comes first | 2 of 9 | - |
| 13. Sweden: equipment tenders that name a new hospital building | DEAD | 449 Region Stockholm equipment calls 2023-2026 checked | - | 0 name a building under construction | - |

| country | building type | gate | where it is published | n projects | gate -> first works call | gate -> first equipment call | chain complete |
|---|---|---|---|---|---|---|---|
| Norway | hospital | first loan frame in the state budget (Kap. 732 post 82) | Prop. 1 S of the health ministry, or the revised budget in May; regjeringen.no, dates on stortinget.no | 27 loans 2012-2026 (20 since 2017) | 17 projects: 11 after, 6 before; median 3.0 months over all, 12.9 months over the 11 after | 10 projects: 10 after; median 35.8 months (first medical or lab call: 44.6 months) | 13 of 27 |
| Norway | hospital | regional health board approval of concept or pre-project | board papers of Helse Sør-Øst, Helse Vest, Helse Nord | 4 | 4 projects: 3 after, 1 before; median 2.2 months | 4 projects: 4 after; median 21.4 months | 4 of 4 |
| Norway | university, lab, museum | Statsbygg start grant in the state budget | budget proposal and ministry press release on budget day | 6 (5 since 2017) | 4 projects: 3 after, 1 before; median 2.7 months | 5 projects: 5 after; median 24.4 months | 4 of 6 |
| Denmark | hospital (quality fund) | final commitment (endeligt tilsagn) | ministry letter, reported in region agendas and press; all letter dates in the ministry evaluation of May 2024 | 3 | not observable (TED search starts December 2016); named works calls 507 to 1,902 days after the proven-public date | 3 projects: 3 after; 1,719, 1,894 and 3,287 days (median 62.2 months) | 3 of 3 |
| Denmark | hospital (quality fund) | payment request approved | ministry press release | 1 | 9.0 months | 20.0 months | 1 of 1 |
| Sweden | hospital (Region Stockholm) | implementation decision of the property company board | Locum AB board papers | 13 | 13 projects: 11 after, 2 before; median 9.1 months | none found | 0 of 13 |
| Sweden | hospital (Region Stockholm) | early gate: study, direction or planning decision | Locum AB board papers | 12 | 12 projects: 12 after; median 40.1 months | none found | 0 of 12 |
| Sweden | university | investment announcement | Akademiska Hus press releases | 9 | 9 projects: 2 after, 7 before; median -4.8 months | none found | 0 of 9 |
| Finland | state building (labs, police, prisons, courts) | government finance committee approval of the lease | valtioneuvosto.fi decisions | 13 | 13 projects: 4 after, 9 before; median -2.0 months over all; 1.2 to 3.3 months over the 4 after | 1 project: 24.4 months (gym equipment, one case) | - |

**Norway, in plain words.** No Norwegian hospital is built without a state loan, and the loan first appears as one line in a table of the health ministry's budget (Prop. 1 S, chapter 732 post 82), with the hospital's name and the kroner. From that line to the first equipment call naming the hospital: a median 36 months, 10 of 10 after. It is useless for the builder (6 of 17 works calls came before the loan) and exact for the scanner seller. For state university and lab buildings the same holds for the start grant: first user-equipment call a median 24 months later, 5 of 5, and the Statsbygg project number in the tender title makes the join exact.

**Worked case: Drammen hospital.** Saw: 11 May 2017, the revised national budget gives the new hospital a loan frame of 8,460 million kroner ([Prop. 129 S](https://www.regjeringen.no/no/dokumenter/prop.-129-s-20162017/id2553020/)). Predicted: equipment calls from about year 3, medical from year 4. Happened: [transport robots 24 February 2020](https://doffin.no/notices/2020-339908) (+1,019 days), [first medical equipment 18 February 2022](https://doffin.no/notices/2022-375469) (+1,744), [lab automation 5 March 2022](https://doffin.no/notices/2022-307533), [PET-CT 10 July 2023](https://doffin.no/notices/2023-626926) (+2,251), [ophthalmoscopes 4 February 2025](https://doffin.no/notices/2025-101503) (+2,826). A scanner supplier who noted the loan had 6 years and 2 months before the PET-CT call.

![Drammen](/bulk2/runs/prompthack-viran/work/w3-construction-money/nordic/img/timeline_drammen_hospital.png)

**Worked case: Livsvitenskapsbygget (life science building), University of Oslo.** Saw: 12 October 2017, start grant in the 2018 state budget ([university news](https://www.uio.no/forskning/satsinger/livsvitenskap/aktuelt/aktuelle-saker/2017/livsvitenskapsbygget_statsbudsjettet.html)). Happened: [main contractor call 6 July 2018](https://doffin.no/notices/2018-403511) (+267 days), [AV equipment 6 December 2019](https://doffin.no/notices/2019-370285) (+785), [safety cabinets 1 July 2020](https://doffin.no/notices/2020-376724), and instrument calls still arriving this month: [super-resolution microscope 6 October 2026](https://doffin.no/notices/2026-115466), [freeze-substitution system 13 November 2026](https://doffin.no/notices/2026-117664).

![Livsvitenskap](/bulk2/runs/prompthack-viran/work/w3-construction-money/nordic/img/timeline_livsvitenskap_lab_building.png)

Other pictures: `/bulk2/runs/prompthack-viran/work/w3-construction-money/nordic/img/norway_hospital_loans_ladder.png`, `/bulk2/runs/prompthack-viran/work/w3-construction-money/nordic/img/locum_decision_ladder.png`, `/bulk2/runs/prompthack-viran/work/w3-construction-money/nordic/img/timeline_nordsjaelland_hospital.png`.

**Sweden.** Stockholm's hospital property company (Locum) decides each building in three public board steps. The last one (implementation decision) is followed by a named works call in 11 of 13 found, median 9 months, but 20 of 35 decisions have no named call at all, and no Swedish equipment call names a building (0 of 449), so the chain to equipment cannot be closed from tender text in Sweden. **Denmark.** The 16 quality-fund hospitals are a closed list; equipment calls come about 10 years after the commitment, which is too long to act on.

**Open predictions, Norway (loans first shown in the budgets of 2024 to 2026; window = the middle half of the measured clock, 979 to 1,479 days):**

- Akuttbygg Kristiansand (Sørlandet sykehus): first loan frame public 2024-10-07 ([budget](https://www.regjeringen.no/contentassets/6aa02b79155b44278bf5bf9e817fbfc5/no/pdfs/prp202420250001hoddddpdfs.pdf)); first equipment call expected 2027-06 to 2028-10.
- Årstadhuset, Haukeland universitetssjukehus: first loan frame public 2024-10-07 ([budget](https://www.regjeringen.no/contentassets/6aa02b79155b44278bf5bf9e817fbfc5/no/pdfs/prp202420250001hoddddpdfs.pdf)); first equipment call expected 2027-06 to 2028-10.
- Nye Stavanger universitetssjukehus byggetrinn 2, fase 1: first loan frame public 2024-10-07 ([budget](https://www.regjeringen.no/contentassets/6aa02b79155b44278bf5bf9e817fbfc5/no/pdfs/prp202420250001hoddddpdfs.pdf)); first equipment call expected 2027-06 to 2028-10.
- Mjøssykehuset (Sykehuset Innlandet): first loan frame public 2025-10-15 ([budget](https://www.regjeringen.no/contentassets/a0340b65b5bf46aea7ba280a0c3f4059/no/pdfs/prp202520260001hoddddpdfs.pdf)); first equipment call expected 2028-06 to 2029-11.
- Stråle- og somatikkbygg Kalnes (Sykehuset Østfold): first loan frame public 2025-10-15 ([budget](https://www.regjeringen.no/contentassets/a0340b65b5bf46aea7ba280a0c3f4059/no/pdfs/prp202520260001hoddddpdfs.pdf)); first equipment call expected 2028-06 to 2029-11.
- Nytt somatikkbygg (KSB), Akershus universitetssykehus: first loan frame public 2025-10-15 ([budget](https://www.regjeringen.no/contentassets/a0340b65b5bf46aea7ba280a0c3f4059/no/pdfs/prp202520260001hoddddpdfs.pdf)); first equipment call expected 2028-06 to 2029-11.
- Nye UNN Åsgård, psykisk helse og rus (Tromsø): first loan frame public 2025-10-15 ([budget](https://www.regjeringen.no/contentassets/a0340b65b5bf46aea7ba280a0c3f4059/no/pdfs/prp202520260001hoddddpdfs.pdf)); first equipment call expected 2028-06 to 2029-11.
- Sunnaas sykehus byggetrinn 3: first loan frame public 2025-10-15 ([budget](https://www.regjeringen.no/contentassets/a0340b65b5bf46aea7ba280a0c3f4059/no/pdfs/prp202520260001hoddddpdfs.pdf)); first equipment call expected 2028-06 to 2029-11.
- Senter for psykisk helse, St. Olavs hospital: first loan frame public 2026-10-07 ([budget](https://www.regjeringen.no/contentassets/c36fce3c607444e89d5d40c5695f420f/no/pdfs/prp202620270001hoddddpdfs.pdf)); first equipment call expected 2029-06 to 2030-10.

**What a supplier does:** each October read one table (Norway's hospital loans) and one list (Statsbygg start grants): about 3 to 5 new names a year, each a dated 2-to-4-year equipment forecast with the budget printed next to it.

## Germany: the hospital hires its medical-technology planner (new idea, measured on TED)

German hospitals do not write their own equipment lists for a new building. They tender a specialist planner ("Fachplanung Medizintechnik", fee group 7 of the German fee scale), and that firm writes every equipment specification. The planner call is a services notice (CPV 71) that names the building. **The planner being hired is the earliest dated proof that an equipment list will be tendered, and the award notice names the firm that will write it.**

Rule in one sentence: a call for a medical-technology planner that names a building is followed by medical-equipment calls from the same hospital naming the same building.

Source: TED search API, full text `Medizintechnikplanung`, `"Fachplanung Medizintechnik"` and 10 similar terms with CPV 71, 2015 onward (script `/bulk2/runs/prompthack-viran/work/w3-construction-money/scripts/planner_pull.py`): 1,298 notices, 769 of them calls. 83 calls up to mid-2025 have medical-technology planning in the title (66 buyers). For each buyer we pulled every later supply call with a medical CPV (33) and kept a pair only when the full text of both notices names the same project (`planner_chain.py`, `planner_verify.py`, then read by hand).

- **How often right:** of 46 building-specific planner calls from 2016 to 2022 (old enough to judge; 4 framework agreements left out), **11 had a later equipment call on TED naming the same project (24%)**. This is a floor: 7 of the 46 hospitals have no medical supply notice on TED at all and 12 more have five or fewer (church and private hospitals buy outside TED), and an equipment call that does not repeat the project's words is not counted.
- **How early:** planner call to first equipment call, **median 1125 days (37 months)**, middle half 874 to 1263, shortest 301, longest 1706 (n=12 projects, 32 pairs).
- **False alarms:** 6 candidate pairs were thrown out by hand: the same hospital bought the same kind of device for a different building (Düsseldorf: planner for one new building, equipment calls for another), or the project word was missing from the supply notice. So 6 of 18 candidate projects failed the name check: a join on "same hospital later bought medical equipment" alone would be wrong for a third of them.
- **Who else sees it:** anyone can read TED, but the notice is a planning service; a medical-equipment alert (CPV 33) never fires on it. We found no product that uses it.
- **What a supplier does:** two things. Put the building on the forecast with a window of about 2.5 to 3.5 years after the planner call (the middle half; 4.5 years at the longest). And read the planner's award notice: it names the firm that will write the specifications. For the new Heidekreis hospital the [award notice](https://ted.europa.eu/en/notice/-/detail/381016-2021) names SANA-Medizintechnisches Servicezentrum GmbH; for Ortenau's Agenda 2030 the [award notice](https://ted.europa.eu/en/notice/-/detail/310858-2021) names Hospitaltechnik Planungsgesellschaft mbH. A supplier who wants to be in the specification talks to that firm, not to the hospital's purchasing desk.

| building | planner call | first equipment call naming it | days | equipment calls found |
|---|---|---|---|---|
| Hybrid operating rooms, Carl-Thiem-Klinikum Cottbus | [2016-12-03](https://ted.europa.eu/en/notice/-/detail/426586-2016) | [2019-07-02](https://ted.europa.eu/en/notice/-/detail/305030-2019) H65/M/1 | 941 | 1 |
| Bone-marrow transplant centre extension, University Hospital Münster | [2017-02-04](https://ted.europa.eu/en/notice/-/detail/44782-2017) | [2019-12-18](https://ted.europa.eu/en/notice/-/detail/599111-2019) Universitätsklinikum Münster — Gebäude 7610 — Knochenmarktransplantati | 1047 | 1 |
| Extension and restructuring of the operating department, Klinikum Osnabrück | [2017-05-27](https://ted.europa.eu/en/notice/-/detail/201761-2017) | [2018-10-19](https://ted.europa.eu/en/notice/-/detail/458043-2018) Erw. u. Neustrukturierung OP, ITS, ZSVA – Wandversorgungseinheiten | 510 | 7 |
| New building parts 1A and 1B (phase 1, north), Klinikum Traunstein | [2017-11-24](https://ted.europa.eu/en/notice/-/detail/471028-2017) | [2021-04-02](https://ted.europa.eu/en/notice/-/detail/163185-2021) Klinikum Traunstein, BA 1 Neubau Nord, Stahlblechmöbel | 1225 | 1 |
| New building A5 (second construction phase), University Hospital Jena | [2018-11-15](https://ted.europa.eu/en/notice/-/detail/503814-2018) | [2022-03-02](https://ted.europa.eu/en/notice/-/detail/111070-2022) Patientenmonitoring OP/ITS/IMC - Erweiterung A5 / Erneuerung-Ergänzung | 1203 | 2 |
| Vocational school "Alexander Schmorell" extension, Rostock | [2020-08-19](https://ted.europa.eu/en/notice/-/detail/390221-2020) | [2022-06-22](https://ted.europa.eu/en/notice/-/detail/334633-2022) Erweiterung der Beruflichen Schule "A. Schmorell", Schleswiger Str. 5, | 672 | 2 |
| New hospital building Achern (Agenda 2030), Ortenau Klinikum | [2020-12-09](https://ted.europa.eu/en/notice/-/detail/593610-2020) | [2024-09-02](https://ted.europa.eu/en/notice/-/detail/525561-2024) Ortenau Klinikum Achern - Neubau Klinikgebäude 81022 (AC 20-30), VE515 | 1363 | 5 |
| New Heidekreis hospital, Bad Fallingbostel | [2021-01-04](https://ted.europa.eu/en/notice/-/detail/1072-2021) | [2025-05-13](https://ted.europa.eu/en/notice/-/detail/305159-2025) Neubau GESAMTKLINIKUM Heidekreis in Bad Fallingbostel - Patientenhebes | 1590 | 3 |
| New Mindelheim hospital, Klinikverbund Allgäu | [2021-04-23](https://ted.europa.eu/en/notice/-/detail/202714-2021) | [2025-12-24](https://ted.europa.eu/en/notice/-/detail/860682-2025) Med. Großgeräte | 1706 | 1 |
| New heart centre, University Hospital Bonn | [2022-06-03](https://ted.europa.eu/en/notice/-/detail/300266-2022) | [2023-03-31](https://ted.europa.eu/en/notice/-/detail/191544-2023) Neubau Herzzentrum HM - medizinische Funktionsschrankanlagen | 301 | 4 |
| Nuclear medicine centralisation in Haus 3, University Hospital Leipzig | [2022-07-20](https://ted.europa.eu/en/notice/-/detail/395004-2022) | [2025-12-01](https://ted.europa.eu/en/notice/-/detail/793467-2025) Lieferung, Montage und Integration Radiopharmazeutischer Anlagen am Un | 1230 | 1 |
| Extension building, Klinikum Bad Salzungen | [2023-05-19](https://ted.europa.eu/en/notice/-/detail/296963-2023) | [2026-01-08](https://ted.europa.eu/en/notice/-/detail/10145-2026) Medizinische Geräte und Mobiliar | 965 | 4 |

**Worked case: the new Heidekreis hospital, Bad Fallingbostel.** Saw: 4 January 2021, [call for the medical-technology planner, all phases, "for the new building of the Heidekreis-Klinikum"](https://ted.europa.eu/en/notice/-/detail/1072-2021); 27 July 2021, award to the planning firm. Predicted: equipment calls naming the new hospital about 2.5 to 4.5 years later. Happened: [patient lifting systems 13 May 2025](https://ted.europa.eu/en/notice/-/detail/305159-2025) (+1,590 days), [bedpan washers 5 June 2025](https://ted.europa.eu/en/notice/-/detail/364083-2025) (+1,613), [two angiography systems 18 September 2025](https://ted.europa.eu/en/notice/-/detail/610859-2025) (+1,718).

**Worked case: Ortenau Klinikum, new hospital building in Achern.** Saw: 9 December 2020, [planner call "Agenda 2030, medical-technology planning"](https://ted.europa.eu/en/notice/-/detail/593610-2020). Happened: in September 2024 five calls in three weeks, each titled with the Achern new building and cost group 474 (medical equipment): [supply units](https://ted.europa.eu/en/notice/-/detail/525561-2024), [angiography system](https://ted.europa.eu/en/notice/-/detail/551060-2024), [operating lights](https://ted.europa.eu/en/notice/-/detail/551351-2024), [operating tables](https://ted.europa.eu/en/notice/-/detail/581432-2024), [cabinets and worktops](https://ted.europa.eu/en/notice/-/detail/582085-2024) (+1,363 to +1,388 days).

**Open predictions (planner called, no equipment call naming the building yet):** new women's clinic of Evangelisches Krankenhaus Oldenburg ([4 October 2023](https://ted.europa.eu/en/notice/-/detail/596860-2023)), construction stage 2 of Universitätsmedizin Göttingen ([8 May 2024](https://ted.europa.eu/en/notice/-/detail/273672-2024)), new ward building of Thüringen-Klinik Saalfeld ([1 July 2024](https://ted.europa.eu/en/notice/-/detail/390283-2024)), the new hospital in Lübbecker Land of Mühlenkreiskliniken ([12 July 2024](https://ted.europa.eu/en/notice/-/detail/419791-2024)), second phase of the pathology centre at Universitätsklinikum Münster ([25 November 2024](https://ted.europa.eu/en/notice/-/detail/718093-2024)). By the measured clock their equipment calls fall about 2.5 to 3.5 years after each date (4.5 at the longest).

Not done: the same test for laboratory planners (170 calls with lab planning in the title were found; the buyer is usually a state building office and the equipment buyer a university, so the join needs more work), and the same idea in other languages. Where paid data would do better: the planning firms' reference lists and commercial project databases show which planner works on which hospital without waiting for an award notice.

![planner to equipment](/bulk2/runs/prompthack-viran/work/w3-construction-money/img/planner_ladder.png)

Picture: `/bulk2/runs/prompthack-viran/work/w3-construction-money/img/planner_ladder.png`

## Building life stories, every dated step linked

Each step below is a public notice re-read live on 28 Nov 2026. Pictures are in `/bulk2/runs/prompthack-viran/work/w3-construction-money/img/story_*.png`.

### Lapland central hospital extension, Rovaniemi

The hospital district of Lapland extended its central hospital in Rovaniemi. **What we saw:** on 11 Dec 2018 the district published a call for lenders to finance the investment. A buyer does not shop for a loan for a building it is not going to build. **What happened:** the alliance works call came 23 days later, the first equipment notice (instrument washers) 15 months after the loan call, operating tables at 16 months, lab cabinets at 24 months, loose furniture at 30 months. 31 medical-equipment notices carry the project name.

![Lapland central hospital extension, Rovaniemi](/bulk2/runs/prompthack-viran/work/w3-construction-money/img/story_lapland.png)

| Date | Step | Months from first trace | Source |
|---|---|---|---|
| 2018-10-12 | Request for information: parking house and laundry | 0 | [Hilma: Tietopyyntö: Lapin keskussairaalan pysäköintitalon ja pesulan rakentam](https://www.hankintailmoitukset.fi/fi/public/procurement/10342/notice/11860/overview) |
| 2018-12-11 | Lenders asked to bid: financing for the investment | 2 | [Hilma: Lapin keskussairaalan laajennushanke, investointihankkeen rahoituksen ](https://www.hankintailmoitukset.fi/fi/public/procurement/12691/notice/14510/overview) |
| 2019-01-02 | Acoustic designer tendered | 3 | [Hilma: Lapin keskussairaalan laajennushanke, akustiikkasuunnittelu](https://www.hankintailmoitukset.fi/fi/public/procurement/12824/notice/14662/overview) |
| 2019-01-03 | Works: alliance contract for the extension | 3 | [Hilma:  Lapin keskussairaalan laajennushanke, allianssiurakka](https://www.hankintailmoitukset.fi/fi/public/procurement/12780/notice/14608/overview) |
| 2019-03-12 | Works: parking house, turnkey | 5 | [Hilma: Lapin keskussairaalan laajennushanke / Pysäköintitalo KVR-urakkana](https://www.hankintailmoitukset.fi/fi/public/procurement/13582/notice/18758/overview) |
| 2019-04-12 | Site supervision tendered | 6 | [Hilma: Lapin keskussairaalan laajennushanke / Työmaavalvontatyöt](https://www.hankintailmoitukset.fi/fi/public/procurement/17892/notice/20726/overview) |
| 2020-03-19 | Instrument washers and disinfectors, prior notice | 17 | [Hilma: Lapin keskussairaalan laajennushanke / Välinehuollon istrumenttienpesu](https://www.hankintailmoitukset.fi/fi/public/procurement/33010/notice/41848/overview) |
| 2020-03-22 | Pharmacy picking automation, prior notice | 17 | [Hilma: ENNAKKOTIETOILMOITUS: Lapin keskussairaalan laajennushanke / Sairaala-](https://www.hankintailmoitukset.fi/fi/public/procurement/33225/notice/42164/overview) |
| 2020-04-22 | Operating tables, prior notice | 18 | [Hilma: ENNAKKOTIETOILMOITUS: Lapin keskussairaalan laajennushanke / Leikkaust](https://www.hankintailmoitukset.fi/fi/public/procurement/34744/notice/44512/overview) |
| 2020-12-11 | Biosafety cabinets and fume cupboards, prior notice | 26 | [Hilma: Lapin keskussairaalan laajennushanke / Biologiset suojakaapit ja vetok](https://www.hankintailmoitukset.fi/fi/public/procurement/44816/notice/60106/overview) |
| 2021-06-25 | Loose furniture, prior notice | 32 | [Hilma: ENNAKKOTIETOILMOITUS: Lapin keskussairaalan laajennushanke / Irtokalus](https://www.hankintailmoitukset.fi/fi/public/procurement/55604/notice/77623/overview) |
| 2022-01-21 | Office and waiting-area furniture, prior notice | 39 | [Hilma: ENNAKKOTIETOILMOITUS: Lapin keskussairaalan laajennushanke / Toimistok](https://www.hankintailmoitukset.fi/fi/public/procurement/63849/notice/90800/overview) |

The loan call is not early against the works call (three weeks), but it is 15 to 30 months early against every equipment call, and it is a harder commitment than a design notice: the money is being arranged.

### Karhula school centre, Kotka

A new school centre for about 1,000 pupils in Kotka. **What we saw:** an architecture contest notice on 25 Feb 2022. **What we would have predicted** from the contest clock: works call in 14 to 22 months, fit-out a year after that. **What happened:** the main contract was tendered 35 months after the contest (slower than the median; the design was tendered in two more rounds first), and the kitchen machines, equipment and furniture call came 12 months after the main contract, from the city's catering company rather than the city.

![Karhula school centre, Kotka](/bulk2/runs/prompthack-viran/work/w3-construction-money/img/story_karhula.png)

| Date | Step | Months from first trace | Source |
|---|---|---|---|
| 2022-02-25 | Architecture contest announced | 0 | [Hilma: Arkkitehtuurikilpailu Karhulan keskustaan rakennettavan koulukeskuksen](https://www.hankintailmoitukset.fi/fi/public/procurement/64413/notice/91623/overview) |
| 2023-04-01 | Main and architect design, prior notice | 13 | [Hilma: Karhulan koulukeskuksen pää- ja arkkitehtisuunnittelu](https://www.hankintailmoitukset.fi/fi/public/procurement/85541/notice/124614/overview) |
| 2023-11-03 | Structural, HVAC and electrical designers tendered | 20 | [Hilma: Karhulan koulukeskuksen rakenne-, LVIA- ja sähkösuunnittelu, Kotka](https://www.hankintailmoitukset.fi/fi/public/procedure/1287/enotice/1443/) |
| 2024-06-13 | Works: surrounding streets and pipes | 28 | [Hilma: Karhulan koulukeskuksen ympäröivän infran saneeraus](https://www.hankintailmoitukset.fi/fi/public/procurement/100755/notice/147222/overview) |
| 2024-10-20 | Sports hall design tendered | 32 | [Hilma: Karhulan koulukeskuksen liikuntahallin kokonaissuunnittelu](https://www.hankintailmoitukset.fi/fi/public/procedure/11069/enotice/15662/) |
| 2025-01-22 | Works: main contract (with electrical and HVAC contracts the same day) | 35 | [Hilma: Karhulan Koulukeskus, pääurakka](https://www.hankintailmoitukset.fi/fi/public/procedure/13386/enotice/19438/) |
| 2026-02-01 | Works: sports hall contracts | 47 | [Hilma: Karhulan Koulukeskuksen liikuntahalli, LVIA-urakka](https://www.hankintailmoitukset.fi/fi/public/procedure/26393/enotice/39644/) |
| 2026-02-06 | Kitchen machines, equipment and furniture for the school centre | 47 | [Hilma: Palvelukeittiön koneet ja laitteet  sekä kalusteet Karhulan koulukesku](https://www.hankintailmoitukset.fi/fi/public/procedure/26786/enotice/40170/) |

Lesson: the fit-out buyer is not always the building's owner. Here the kitchen came from the municipal catering company, so a watch on the city alone would have missed it; the building name in the title caught it.

### Alakylä school renovation and extension, Seinäjoki

A school renovation and extension in Seinäjoki. **What we saw:** the architect tendered on 4 Feb 2025 and the engineers five weeks later. **Predicted:** works call about 14 months later (school median), furniture call about 12 months after the works call. **What happened:** works call 11 months later (16 Jan 2026), a furniture request for information 8 months after that and the furniture call on 6 Nov 2026, 21 months after the first trace.

![Alakylä school renovation and extension, Seinäjoki](/bulk2/runs/prompthack-viran/work/w3-construction-money/img/story_alakyla.png)

| Date | Step | Months from first trace | Source |
|---|---|---|---|
| 2025-02-04 | Architect and main designer tendered | 0 | [Hilma: Alakylän koulu ARK ja PS suunnittelu](https://www.hankintailmoitukset.fi/fi/public/procurement/105502/notice/153240/overview) |
| 2025-03-14 | HVAC, electrical and structural designers tendered | 1 | [Hilma: Alakylän koulu, LVIA suunnittelu](https://www.hankintailmoitukset.fi/fi/public/procurement/106898/notice/154999/overview) |
| 2026-01-16 | Works: main building contract (with four trade contracts) | 11 | [Hilma: Alakylän koulun peruskorjaus ja laajennus, RAKENNUSURAKKA pääurakkana](https://www.hankintailmoitukset.fi/fi/public/procedure/25478/enotice/38196/) |
| 2026-05-15 | Works: main contract tendered again | 15 | [Hilma: Alakylän koulun peruskorjaus ja laajennus, RAKENNUSURAKKA pääurakkana](https://www.hankintailmoitukset.fi/fi/public/procedure/25478/enotice/48954/) |
| 2026-09-16 | Loose furniture: request for information | 19 | [Hilma: TIETOPYYNTÖ: Alakylän koulun irtokalusteet 26086](https://www.hankintailmoitukset.fi/fi/public/procedure/37322/enotice/57241/) |
| 2026-11-06 | Loose furniture: call for tenders | 21 | [Hilma: 26068 Alakylän koulun irtokalusteet](https://www.hankintailmoitukset.fi/fi/public/procedure/39822/enotice/61411/) |

This is the whole chain inside two years, and the furniture call is three weeks old today. A furniture supplier who read the architect notice had 19 months of warning before the request for information.

### Kotka campus of the South-Eastern Finland University of Applied Sciences

A new campus for a university of applied sciences in Kotka, owned by a campus property company and used by the university. **What we saw:** the architect tendered on 5 Oct 2018, eight more design lots on 8 Apr 2019. **Predicted** from the university clock: works call 9 to 14 months after the design team, fit-out about three years after the works call. **What happened:** the works call took 30 months (2 Apr 2021, and the main contract was tendered again in June). The first fit-out call was medical: ceiling supply units, care pillars and patient panels for the nursing-teaching wards on 11 Apr 2023, 24 months after the works call. Gym equipment and library shelving followed.

![Kotka campus of the South-Eastern Finland University of Applied Sciences](/bulk2/runs/prompthack-viran/work/w3-construction-money/img/story_kotkacampus.png)

| Date | Step | Months from first trace | Source |
|---|---|---|---|
| 2018-10-05 | Architect tendered by the campus property company | 0 | [Hilma: Arkkitehtisuunnittelu, Kotkan kampushanke](https://www.hankintailmoitukset.fi/fi/public/procurement/9028/notice/11404/overview) |
| 2019-04-08 | HVAC designer tendered (with seven other design lots) | 6 | [Hilma: LVIA-suunnittelu, Kotkan kampushanke](https://www.hankintailmoitukset.fi/fi/public/procurement/16336/notice/20358/overview) |
| 2020-01-17 | Clean-construction designer tendered | 15 | [Hilma: P1-puhtaussuunnittelu, Kotkan kampushanke](https://www.hankintailmoitukset.fi/fi/public/procurement/29222/notice/36358/overview) |
| 2021-04-02 | Works: main building contract (with nine trade contracts) | 30 | [Hilma: Rakennusurakka, pääurakka, Kotkan kampushanke](https://www.hankintailmoitukset.fi/fi/public/procurement/49934/notice/69478/overview) |
| 2021-06-18 | Works: main contract tendered again | 32 | [Hilma: Rakennusurakka, pääurakka, Kotkan kampushanke](https://www.hankintailmoitukset.fi/fi/public/procurement/55249/notice/76038/overview) |
| 2023-04-11 | Ceiling supply units, care pillars and patient panels for the nursing-teaching wards | 54 | [Hilma: Kotkan kampuksen kattokeskusten, hoitopilarien, potilaspaneelien ja va](https://www.hankintailmoitukset.fi/fi/public/procurement/86188/notice/125607/overview) |
| 2023-08-16 | Gym equipment for the campus | 58 | [Hilma: Kuntosalilaitteet, Kotkan kampus](https://www.hankintailmoitukset.fi/fi/public/procurement/91601/notice/134513/overview) |
| 2024-02-08 | Library shelving and service points for the new campus | 64 | [Hilma: Kirjaston kirjahyllyt, lehtihylly, palautuspisteet ja tiedonhakupistee](https://www.hankintailmoitukset.fi/fi/public/procurement/96660/notice/142048/overview) |

Two lessons. The owner (a property company) buys the design and the works; the user (the university) buys the fit-out, so a watch keyed on the buyer alone breaks at exactly the point where the supplier's tender appears. And a teaching building can carry a medical-equipment call: nursing schools build simulated wards.

### Laakso joint hospital, Helsinki

A joint hospital of the City of Helsinki and the HUS hospital district, the biggest hospital site in Finland this decade. **What we saw:** architect and main design tendered in early 2018 (TED 96395-2018, 3 Mar 2018), hospital logistics design in Oct 2018. **What happened:** the main contractor (alliance) call came on 27 Nov 2020, 33 months after the architect call. A project company, Kiinteistöosakeyhtiö Laakson yhteissairaala, appeared as a buyer in Nov 2021 and tendered its own finance and cost experts. The first equipment calls naming the hospital came in Apr 2025 (dose boxes) and Apr 2026 (psychiatric beds), 52 and 65 months after the works call.

![Laakso joint hospital, Helsinki](/bulk2/runs/prompthack-viran/work/w3-construction-money/img/story_laakso.png)

| Date | Step | Months from first trace | Source |
|---|---|---|---|
| 2018-10-10 | Hospital logistics design tendered | 0 | [Hilma: Laakson yhteissairaalan logistiikkasuunnittelun hankinta](https://www.hankintailmoitukset.fi/fi/public/procurement/10195/notice/11696/overview) |
| 2020-09-19 | Market dialogue for the main contractor | 23 | [Hilma: MARKKINAVUOROPUHELU: Laakson yhteissairaalan päätoteuttajan hankinta](https://www.hankintailmoitukset.fi/fi/public/procurement/40931/notice/54124/overview) |
| 2020-11-27 | Works: main contractor sought (alliance) | 26 | [Hilma: Laakson yhteissairaalan päätoteuttajan hankinta](https://www.hankintailmoitukset.fi/fi/public/procurement/40931/notice/59082/overview) |
| 2021-04-20 | Works: temporary substation | 30 | [Hilma: Laakson yhteissairaalan väliaikaismuuntamo, kokonaisurakka](https://www.hankintailmoitukset.fi/fi/public/procurement/51880/notice/70988/overview) |
| 2021-11-20 | Alliance: finance expert tendered by the new property company | 37 | [Hilma: LYS Laakson yhteissairaalan allianssi; talousasiantuntija](https://www.hankintailmoitukset.fi/fi/public/procurement/60443/notice/86432/overview) |
| 2022-04-13 | Alliance: cost expert tendered | 42 | [Hilma: LYS Laakson yhteissairaalan allianssi; kustannusasiantuntija](https://www.hankintailmoitukset.fi/fi/public/procurement/68692/notice/98053/overview) |
| 2024-09-08 | Geothermal energy for the hospital, prior notice | 71 | [Hilma: Geotermisen energian hankinta Koy Laakson yhteissairaalalle](https://www.hankintailmoitukset.fi/fi/public/procedure/9691/enotice/13603/) |
| 2025-04-03 | Dose boxes for the hospital | 78 | [Hilma: Laakson yhteissairaalan annosrasiat](https://www.hankintailmoitukset.fi/fi/public/procedure/15456/enotice/22765/) |
| 2026-04-14 | Psychiatric beds for the hospital | 90 | [Hilma: Laakson yhteissairaalan psykiatrian sängyt](https://www.hankintailmoitukset.fi/fi/public/procedure/30864/enotice/46292/) |

A big hospital runs on a slower clock than the median: 33 months design to works and more than five years works to beds. The appearance of a new project company as a buyer is itself a dated signal (see the project-company idea below).

### Psychiatry new building, Turku University Hospital

A new psychiatric hospital on the Turku university hospital campus, built in two phases. **What we saw:** the whole design team, including the designer of fixed hospital equipment, tendered on 7 Oct 2020. **What happened:** phase 1 works call 12 months later; phase 2 designers tendered 10 Oct 2024 and phase 2 works call 8 months later, with trade contracts still being tendered in Aug 2026. No equipment call naming the building has appeared yet.

![Psychiatry new building, Turku University Hospital](/bulk2/runs/prompthack-viran/work/w3-construction-money/img/story_tykspsy.png)

| Date | Step | Months from first trace | Source |
|---|---|---|---|
| 2020-10-07 | Whole design team tendered (incl. fixed hospital equipment design) | 0 | [Hilma: TYKS PSYKIATRIAN UUDISRAKENNUHANKKEEN ARKKITEHTI-, RAKENNE-, LVIA-, SÄ](https://www.hankintailmoitukset.fi/fi/public/procurement/41436/notice/54905/overview) |
| 2021-10-10 | Works: phase 1 construction management contract | 12 | [Hilma: TYKS PSYKIATRIAN UUDISRAKENNUSHANKKEEN 1.VAIHEEN RAKENNUSTEKNISET  TYÖ](https://www.hankintailmoitukset.fi/fi/public/procurement/59246/notice/83594/overview) |
| 2022-06-24 | Works: phase 1 trade contracts (plumbing first) | 21 | [Hilma: TYKS Psykiatrian uudisrakennus 1.vaihe putkiurakka](https://www.hankintailmoitukset.fi/fi/public/procurement/63962/notice/104159/overview) |
| 2024-10-10 | Phase 2 design team tendered | 48 | [Hilma: Psykiatrian uudisrakennuksen II-vaiheen arkkitehti-, pää-, paloteknine](https://www.hankintailmoitukset.fi/fi/public/procedure/10626/enotice/15021/) |
| 2025-06-11 | Works: phase 2 construction management contract | 56 | [Hilma: Psykiatrian uudisrakennuksen II-vaiheen projektinjohtourakka](https://www.hankintailmoitukset.fi/fi/public/procedure/17410/enotice/25886/) |
| 2025-12-05 | Works: phase 2 trade contracts | 62 | [Hilma: Psykiatrian uudisrakennuksen II-vaiheen sprinkleriurakka](https://www.hankintailmoitukset.fi/fi/public/procedure/23823/enotice/35529/) |
| 2026-08-20 | Works: phase 2 building automation | 70 | [Hilma: Psykiatrian uudisrakennuksen II-vaiheen rakennusautomaatiourakka, tarj](https://www.hankintailmoitukset.fi/fi/public/procedure/36025/enotice/55021/) |

The same building gives the signal twice: the phase 2 design notice repeated the pattern with a shorter gap (8 months instead of 12). Equipment for phase 2 is an open prediction for 2027.

### Unioninkatu 37 renovation, University of Helsinki

A renovation of a University of Helsinki building. **What we saw:** architect and three engineering lots tendered in Oct 2019 by the university's property company. **What happened:** construction management contract call 7 months later, loose furniture call from the university itself 28 months after that.

![Unioninkatu 37 renovation, University of Helsinki](/bulk2/runs/prompthack-viran/work/w3-construction-money/img/story_unioninkatu.png)

| Date | Step | Months from first trace | Source |
|---|---|---|---|
| 2019-10-15 | Architect and main designer tendered | 0 | [Hilma: Unioninkatu 37 peruskorjaus, pää- ja arkkitehtisuunnittelu](https://www.hankintailmoitukset.fi/fi/public/procurement/23780/notice/28607/overview) |
| 2020-05-27 | Works: construction management contract | 7 | [Hilma: Unioninkatu 37 peruskorjaus, projektinjohtourakka](https://www.hankintailmoitukset.fi/fi/public/procurement/22735/notice/47417/overview) |
| 2022-09-16 | Loose furniture | 35 | [Hilma: Unioninkatu 37 irtokalusteet](https://www.hankintailmoitukset.fi/fi/public/procurement/75234/notice/108365/overview) |

Short and complete: design, works, furniture in 35 months, with the same owner-then-user switch of buyer.

## Open predictions: contests and designer selections with no works call yet

These are live. Each is a design contest or designer selection published on Hilma with no works call for the building as of 27 Nov 2026. From the 14 completed Finnish cases the works call comes a median 16.5 months after the contest (middle half 14 to 22 months), and for schools the furniture call a median 12 months after the works call.

| Building | Signal | Date | What we expect |
|---|---|---|---|
| Kurikkatalo (Kurikka) | [open architecture contest](https://www.hankintailmoitukset.fi/fi/public/procedure/8110/enotice/10819/) | 2024-06-09 | works call by mid 2026 was the median; now overdue, watch |
| Malmi new hospital, Helsinki | [designer selection, prior notice](https://www.hankintailmoitukset.fi/fi/public/procedure/23629/enotice/35255/) | 2025-12-04 | designer chosen 2026-06-07; alliance or works call 2027; medical equipment planning 2028 on |
| University of Oulu new campus | [architecture contest](https://www.hankintailmoitukset.fi/fi/public/procedure/33149/enotice/49808/) | 2026-05-27 | works call around autumn 2027 to spring 2028; lab and teaching fit-out from 2029 |
| Häme University of Applied Sciences city campus | [invited architecture contest](https://www.hankintailmoitukset.fi/fi/public/procedure/39334/enotice/60608/) | 2026-10-29 | works call around early to mid 2028 |

Kurikkatalo is already past the median, which is the honest picture: a third of contests stall.

## Files and how to rerun

- Pairs: `/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/w3-construction-money-pairs.csv`
- Scripts: `/bulk2/runs/prompthack-viran/work/w3-construction-money/scripts/` (design_clock.py and design_stats.py build the designers' clock from the Hilma index; mkpairs_design.py builds and live-checks the pairs; dossier.py lists every notice for a named project; ted_contests.py and ted_hospitals.py query the TED search API; clock_chart.py and story_chart.py draw the pictures; mkcsv.py writes the CSV)
- Data: `/bulk2/runs/prompthack-viran/work/w3-construction-money/design/` (buildings.parquet, pairs_design.parquet, clock_design.json, dossiers.json), `/bulk2/runs/prompthack-viran/work/w3-construction-money/contests/`, `/bulk2/runs/prompthack-viran/work/w3-construction-money/hospitals/`, and one folder per sub-study (`banks`, `fistate`, `nordic`, `mad`)
- Hilma index used: `/bulk2/runs/prompthack-viran/work/w3-finland-deep/hilma/index.parquet` (from the Finland lane)
