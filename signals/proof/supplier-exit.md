# Supplier exit: a maker leaves a product line, the owners must re-buy

Researched 28 Nov 2026, 13:08 to 13:45 EET. Everything here was queried on the local TED copy (/bulk2/runs/prompthack-viran/ted, all notices 2023-01-01 to 2026-11-27) or fetched today, unless marked "not checked". Builds on [stock-releases.md](stock-releases.md) (Getinge case) and [device-age-recalls.md](device-age-recalls.md) (end-of-service propagation); does not redo them.
Notice URL: https://ted.europa.eu/en/notice/-/detail/<number>

## Verdict
PARTIAL. It works for **capital equipment whose support actually ends** (heart-lung machines: tenders x3.0 against four control classes, 18 to 21 months after Getinge's exit, and one tender text names a second, unannounced exit). It does **not** show for implants and reagent-rental systems (TAVI after Boston Scientific's Acurate exit: x1.0; lab analysers after Siemens' ADVIA/Dimension end of support: x1.0) or where the maker keeps servicing for years (Medtronic ventilators: x1.05). Most tenders do not name the exit, so the link is usually "inferred" from device class and timing.

## Rule
1. Watch maker announcements (year-end reports, 8-K, press releases, customer letters) and regulator notices for "exit / wind down / discontinue / end of service / spare parts no longer produced" on a **capital device** (console, analyser platform, machine). Signal date = announcement date.
2. Fire only if the device needs the maker's spare parts or service (consoles, not implants or consumables). Expected window: from **end of service/parts**, not from the announcement: 0 to 12 months after parts stop; about 18 to 24 months after an exit announcement that phases out within a year.
3. Owners = every public buyer whose earlier TED notice names the model (service contracts, spare parts, consumables "compatible with", "existing equipment"). Each owner is a predicted replacement tender. Confidence high when a tender from one owner already cites the parts stop (propagation, as in device-age-recalls).

**Whom to contact.** The owner's perfusion / cardiac-surgery department and biomedical engineering (Medizintechnik, dział aparatury medycznej, ingénierie biomédicale, medicoteknik), and the central purchasing body where one exists (Sykehusinnkjøp in Norway, Region Hovedstaden in Denmark, KAGes in Styria). Sellers to brief: the remaining makers in the class (for heart-lung machines LivaNova, Terumo, Medtronic, Spectrum Medical; Getinge is gone and LivaNova's own S5 is losing parts, so S5 owners are open to Terumo too).

## Sources (exact; how the date is known)
| Exit | Date | URL | How dated |
|---|---|---|---|
| Getinge leaves surgical perfusion (HL 40 heart-lung machine, HCU 40), phase-out by end 2025 | 2025-01-28 | https://news.cision.com/getinge/r/getinge-year-end-report-2024--strong-order-intake-and-increased-sales-contributed-to-sharp-improveme,c4090524 ; ANSM notice https://ansm.sante.fr/uploads/2025/04/07/20250407-rs-dm-cec-getinge-information-importante-perfusion.pdf | Nasdaq Stockholm release timestamp (from stock-releases.md); ANSM file path date 2025-04-07 |
| LivaNova stops producing spare parts for S5 heart-lung machines commissioned before 2016 | July 2026 (first public record: the tender, 2026-10-26) | https://ted.europa.eu/en/notice/-/detail/740918-2026 | TED publication date. No public LivaNova notice found (two searches today); the tender is the first public statement |
| Medtronic exits ventilators (Puritan Bennett 840/980); PB980 manufacturing stopped March 2024, support 10 years from manufacture, none after 2034-12-31 | 2024-02-20 | https://news.medtronic.com/Ventilator-Business-Changes-February-2024 ; https://www.medtronic.com/content/dam/medtronic-wide/public/united-states/products/respiratory/pb980-ventilator-manufacturing-service-support-customer-letter.pdf | press release date (search snippet, page not fetched) |
| Boston Scientific ends worldwide sales of ACURATE neo2 / Prime TAVI valves | 2025-05-28 | https://citoday.com/news/boston-scientific-discontinues-acurate-neo2-and-acurate-prime-tavr-systems (8-K filed same day) | 8-K filing date via search snippet |
| Siemens Healthineers ends support for ADVIA Chemistry, ADVIA Centaur, Dimension, Dimension Vista (Vista Europe 2025; Centaur/EXL by 2030) | report Dec 2024 | https://www.genomeweb.com/node/621116 (via aggregator; not fetched) ; ANSM 2024-12-03 https://ansm.sante.fr/uploads/2024/12/03/20241203-rlp-reactifdimensionvista-siemens.pdf | ANSM file path date |
| LivaNova winds down Advanced Circulatory Support (LifeSPARC, Hemolung) | 2024-01-08 | https://www.businesswire.com/news/home/20240108962289/en/LivaNova-to-Wind-Down-Advanced-Circulatory-Support-Business-Unit | wire timestamp |
| Getinge CS300 intra-aortic balloon pump: no longer manufactured (FDA letter May 2024); global service end moved from 2026-12-31 to Dec 2027 | 2026-02-15 update | https://www.getinge.com/dam/hospital/documents/english/dms-0014894_cs300_service_support_extension_through_2027-98929-en.pdf | document date per search snippet (not fetched) |
| Siemens Healthineers stops selling general imaging ultrasound (Acuson Sequoia, Redwood, Juniper, Maple); service continues | 2026-10-12 | https://www.medtechdive.com/news/siemens-healthineers-to-stop-selling-general-ultrasound-systems/832976/ ; https://www.siemens-healthineers.com/ultrasound/news-stories/procedural-ultrasound | press release date (search snippet) |
| Siemens Healthineers exits cardiology robotics (CorPath GRX) | May 2023 | https://www.fiercebiotech.com/medtech/siemens-healthineers-profits-plummet-81-amid-exit-cardiology-robotics-slowed-covid-test | not checked exactly |
| Medtronic stops HVAD sales | 2021-06-03 | https://news.medtronic.com/2021-06-03-Medtronic-to-Stop-Distribution-and-Sale-of-HVAD-TM-System | before the TED copy; not measured |
| CONMED exits gastroenterology lines (US/Canada) | 2025-12-05 | https://www.businesswire.com/news/home/20251205036683/en/ | not measured (US only) |

Tender side: local TED copy, fields pub_number, pub_date, kind, buyer_name, buyer_country, cpvs, title, description, lot_titles, lot_descriptions, all_text. Device class = regex on title+description+lot texts of competition notices with any CPV 33*/38*, deduplicated by procedure_id (scripts below).

## Measured numbers
Competition notices per half-year by device class (TED, all countries, deduplicated by procedure; 2026H2 = 1 Jul to 27 Nov, 149 of 184 days):

| Class | 23H1 | 23H2 | 24H1 | 24H2 | 25H1 | 25H2 | 26H1 | 26H2 |
|---|---|---|---|---|---|---|---|---|
| heart-lung machine (exit 2025-01-28) | 8 | 17 | 14 | 9 | 8 | 12 | 11 | **33** |
| same, without Poland | 5 | 8 | 12 | 9 | 8 | 7 | 5 | **16** |
| ICU ventilator (exit 2024-02-20) | 341 | 280 | 297 | 326 | 329 | 357 | 379 | 292 |
| TAVI (exit 2025-05-28) | 30 | 28 | 48 | 37 | 49 | 43 | 47 | 40 |
| ECMO (LivaNova ACS 2024-01-08) | 43 | 47 | 33 | 46 | 57 | 51 | 66 | 45 |
| IABP (CS300 not made from 2024) | 45 | 36 | 41 | 28 | 24 | 31 | 52 | 26 |
| clinical chemistry/immunoassay (Siemens EoS Dec 2024) | 125 | 106 | 128 | 106 | 132 | 119 | 114 | 96 |
| control: anaesthesia machines | 87 | 81 | 62 | 54 | 59 | 93 | 91 | 58 |
| control: defibrillators | 251 | 242 | 236 | 245 | 211 | 273 | 403 | 211 |
| control: patient monitors | 147 | 158 | 115 | 158 | 118 | 194 | 278 | 149 |
| control: coronary stents | 45 | 29 | 46 | 24 | 42 | 42 | 42 | 35 |

Lift = (after/before for the class) / (mean after/before of the four controls, same periods):
- **Heart-lung machines**: before 2023H1-2024H2 mean 12.0/half; 2026H2 scaled to a full half 40.7: x3.4; controls x1.14 → **lift 3.0** (without Poland x2.3, lift about 2.0). Lead: 18 to 22 months after the announcement, 6 to 11 months after the phase-out end (end 2025). No lift in the first 17 months (2025H1-2026H1 mean 10.3).
- ICU ventilators: after (2024H2-2026H1) / before (2023) x1.12; controls x1.07 → **lift 1.05, none**. Medtronic supports PB980 to 10 years from manufacture, so no forced re-buy yet.
- TAVI: x1.06 vs stents x1.03 → **none**. TAVI frameworks are multi-supplier; hospitals switch valve inside existing lots. TED text never names Acurate (0 notices 2023-2026).
- Clinical chemistry/immunoassay: x1.05 vs controls x1.07 → **none**. Siemens-owning labs keep buying reagents "for ADVIA Centaur / Dimension EXL" through 2026 (dozens of BG, RO, MK, SI, HR notices; table in brand_groups.json).
- ECMO: x1.22 vs x1.07 → lift 1.14, weak, inferred.
- IABP: no lift (x0.83), service end now Dec 2027.

Owner join (buyers whose TED notice named the product before the exit date → did they publish a competition in the class afterwards; control = buyers that named a competitor's model):
- PB 840/980 owners: **6 of 10 (60%)** published an ICU-ventilator-class competition after the exit, median 202 days; owners of Dräger/Hamilton/Servo/bellavista: 47 of 162 (29%). Lift 2.1 on n=10, and the class regex also catches ventilator consumables: **not hand-checked, treat as weak**.
- Siemens ADVIA/Dimension owners: 3 of 49 (6%) vs Roche/Abbott/Beckman/Ortho owners 17 of 258 (7%): **no effect**.
- Getinge HL20/HL40 owners named on TED: only 5 buyers (TED rarely names the console), so no rate.

Tender text naming the exit: of 64 heart-lung-machine competitions since 2025-01-28, **1** states a parts/production stop (Magdeburg, LivaNova S5) and **1** names an owned Getinge console as outdated (Passau, HL20). None names Getinge's exit.

## Cases
| # | Signal date | Signal URL | Tender date | Tender URL | Days | Link type |
|---|---|---|---|---|---|---|
| 1 | 2025-01-28 Getinge exit | Getinge year-end report (above) | 2025-08-26 | https://ted.europa.eu/en/notice/-/detail/555926-2025 Klinikum Passau, framework for heart-lung machines: "Die derzeit vorhandenen Geräte (HL20 mit dem Dokumentationssystem JocabXL) sind veraltet" | 210 | tender text names the exiting maker's console (HL20, Getinge/Maquet); exit itself not named |
| 2 | July 2026 LivaNova stops S5 spare parts | (no public notice found) | 2026-10-26 | https://ted.europa.eu/en/notice/-/detail/740918-2026 Univ.-Klinikum Magdeburg, framework for HLM and hypothermia units: "Der Hersteller hat die Ersatzteilproduktion für diese Geräte [S5, LivaNova, vor 2016] ... im Juli 2026 eingestellt" | about 90 to 117 | tender text names the signal (exact). Tender is the first public record, so it is the signal for the other S5 owners |
| 3 | 2025-01-28 | Getinge | 2026-08-27 | https://ted.europa.eu/en/notice/-/detail/592576-2026 UK Halle, two HLM + four ECMO, "dringend erforderlich" | 576 | inferred |
| 4 | 2025-01-28 | Getinge | 2026-08-27 | https://ted.europa.eu/en/notice/-/detail/590951-2026 Universitätsmedizin Greifswald, HLM with hypothermia unit | 576 | inferred |
| 5 | 2025-01-28 | Getinge | 2026-09-03 | https://ted.europa.eu/en/notice/-/detail/609082-2026 UK Düsseldorf, HLM | 583 | inferred |
| 6 | 2025-01-28 | Getinge | 2026-09-22 | https://ted.europa.eu/en/notice/-/detail/650309-2026 Region Hovedstaden, 6 adult + 2 paediatric HLM, option to buy back existing equipment, Region Syddanmark joins | 602 | inferred |
| 7 | 2025-01-28 | Getinge | 2026-09-25 | https://ted.europa.eu/en/notice/-/detail/662671-2026 KAGes Graz, "4 Herzlungenmaschinenplattformen ... zu ersetzen" | 605 | inferred (replacement stated, maker not) |
| 8 | 2025-01-28 | Getinge | 2026-10-15 | https://ted.europa.eu/en/notice/-/detail/713286-2026 Region Skåne, HLM and heater-cooler | 625 | inferred |
| 9 | 2025-01-28 | Getinge | 2026-07-14 / 10-30 / 11-12 | 486949-2026 UZ Brussel; 753282-2026 AZ Delta; 789126-2026 ZAS Antwerp (HLM + heater coolers) | 532 / 640 / 653 | inferred |
| 10 | 2025-01-28 | Getinge | 2026-11-25 | https://ted.europa.eu/en/notice/-/detail/820446-2026 Pohjois-Pohjanmaa (Oulu) VEAT: consumables for its LivaNova Essenz HLM, i.e. a new console is in place | 666 | inferred; console purchase itself not on TED (not checked) |
| miss | none | none | 2024-07-01 | https://ted.europa.eu/en/notice/-/detail/389612-2024 München Klinik replaces 2008/2009 Sorin HLMs, keeps Maquet HCU40 (2017) | before | age-driven, no exit signal |
| miss | 2025-05-28 Acurate exit | citoday URL above | none | 0 TED notices name Acurate 2023-2026; TAVI count flat | | dead for implants |
| miss | Dec 2024 Siemens lab EoS | ANSM URL above | e.g. 2026-10-13 | https://ted.europa.eu/en/notice/-/detail/704546-2026 Timișoara still buys reagents "for ADVIA Centaur XPT" | | no re-buy yet (owner rate 6% vs 7%) |

Count: 2 pairs with a textual link (1, 2), 11 inferred heart-lung pairs, 3 misses or negative classes. Fewer hard pairs than the 10 asked for.

## Open predictions
1. **LivaNova S5 owners (short lead, gold).** Parts production stopped July 2026 (per 740918-2026). 39 public buyers named S5/Stöckert on TED 2023-2026 (list in owners_hlm.py output); 5 have already published an HLM competition since 2025. Expected: replacement tenders within about 12 months, i.e. by end 2027. Examples with no HLM tender yet: Jessa Ziekenhuis Hasselt (346709-2026, 707451-2026), Tartu University Hospital (837131-2025), Lublin SPSK4 (263063-2026, "akcesoria do pompy stockert - własność zamawiającego"), Narodowy Instytut Kardiologii, Craiova county hospital (171236-2026), Brașov county hospital (312971-2026), IBCV Timișoara, Institutul Inimii Cluj, Národný ústav srdcových a cievnych chorôb Bratislava (339716-2025), Stredoslovenský ústav Banská Bystrica, ULS São José Lisbon (575838-2026), Pécs University. Hand-checked today for 9 of them: each names S5 in a consumables lot "compatible with" the hospital's own S5 (e.g. Craiova 171236-2026, Brașov 312971-2026, Bratislava 339716-2025, Lisbon 575838-2026). One false hit removed (Kaunas: "Stockert SmartAblate", an ablation generator). The rest are not hand-checked.
2. **Getinge HL20/HL40 owners** named on TED: ULS São José Lisbon (242693-2025), Timofei Moșneaga Republican Hospital Chișinău (792421-2024), Opole University Hospital (796237-2026, 2026-11-16: spare parts for "pompy maquet hl 20" next to accessories "do konsoli essenz", so it already runs a LivaNova Essenz beside the HL20). Window: now to end 2027.
3. **Getinge CS300 IABP owners** (service ends Dec 2027): Biegański Łódź, 4th Military Hospital Wrocław ("pompą Datascope CS300 i Cardiosave - będące własnością szpitala", 469951-2025), Śląskie Centrum Chorób Serca Zabrze (CS100), UniHA (France, group buyer), Vilnius Santaros (Cardiosave service). Window: 2027.
4. **Medtronic PB980/840 owners**: 38 buyers named PB840/980 on TED after the exit (service/consumables). Window: unit manufacture date + 10 years; long lead.
5. **Siemens general-imaging ultrasound (2026-10-12)**: next ultrasound tender at each Siemens site has no Siemens bid. TED names Acuson Sequoia/Redwood/Juniper/Maple for only 4 buyers (Knappschaft Kliniken Bottrop 535178-2026, Vilnius Santaros, Servicio Murciano de Salud, UMBAL Burgas). Weak: service continues for the full life cycle.

## Other countries
- The exits are global (one maker, all markets), so the same signal applies in the US, Japan and South-East Asia; only the owner list needs a local register. US: FDA 510(k)/recalls and hospital Certificate-of-Need filings name replaced devices (a North Carolina CON for replacing four S5 units turned up in a search, not checked). Japan: PMDA safety notices; device names appear in prefectural hospital tenders (not checked).
- EU regulator notices that date the exit: ANSM (France), BfArM, Swissmedic FSCA list, Danish Lægemiddelstyrelsen (all hold Getinge/Siemens notices found today).
- Owner lists: any national portal where tender text names the model "compatible with" (Poland BZP, Romania SEAP, Bulgaria CAIS EOP are rich; Nordic and German texts rarely name the console).

## Limits
- The heart-lung wave is also fed by Polish recovery-fund money (17 of 33 in 2026H2) and by LivaNova's own S5 parts stop, so Getinge's exit is one of two or three causes; the rule still holds as "end of parts for a console class".
- No tender names Getinge's exit. Device-class regexes are hand-made, multilingual, and miss notices; the ventilator and IABP classes also catch consumables.
- 2023 old-schema notices carry less text, so owner lists before 2024 are thinner.
- Exit dates of several rows come from search snippets, pages not fetched (marked above).
- Not done: per-country lift, hand-check of the 60% PB owner rate, Illumina HiSeq and Abbott Architect (no clean exit date found).

## How to rerun
```
cd /tmp
PY=/bulk2/runs/prompthack-viran/venv/bin/python
S=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/supplier-exit
$PY -I $S/scan.py          # 8 min: brand_hits.parquet + med_lab.parquet (CPV 33/38) into /bulk2/runs/prompthack-viran/work/supplier-exit/
$PY -I $S/classes.py       # 5 min: half-year counts per device class -> class_counts.json, class_lists.json
$PY -I $S/brands.py        # brand mentions per exited product -> brand_groups.json
$PY -I $S/owner_join.py    # owners before exit -> class tender after; control brands
$PY -I $S/class_named.py   # class tenders after exit whose full text names the maker/model
$PY -I $S/owners_hlm.py    # S5 and HL20/HL40 owners, with any HLM tender since 2025-01-28
$PY -I $S/excerpt.py 740918-2026,555926-2025   # print the quoted passages
```
