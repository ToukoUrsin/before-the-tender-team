# Germany / Austria / Switzerland: hospital plans and grant hand-overs as tender signals

Status: written 2026-11-28 ~14:00 UTC, 40-minute time box. Everything marked "not checked" was not verified today.

## Verdict
**PARTIAL.** Plans, budgets and council papers mostly name buildings, not devices, so that route is weak. One variant works: a dated state-ministry press release about a grant hand-over for a named Großgerät (Sachsen-Anhalt, Saxony). 9 of 10 named large devices got a TED tender after the release. Median lead is 503 days for the Corona fund and 70 days for university grants. Small items (0 of 5) do not show up on TED.

## Rule
When a Land ministry publishes a *Förderbescheid / Zuwendungsbescheid* press release that names a device (MRT, CT, Röntgen, HLM/ECMO, robotic imaging, pathology scanner, OP tables), expect a TED tender from that hospital for that device:
- for a university hospital (Wissenschaftsministerium), within about 4 months;
- for the Corona-Sondervermögen or KHG Einzelförderung (Sozial-/Gesundheitsministerium), within about 17 to 20 months.

But in about 1 in 5 large-device cases the tender or VEAT came *before* the hand-over. Read the release as "will tender, or has just tendered".

Who to contact, at the organisation level:
- the hospital's Medizintechnik / Biomedizintechnik department. Dessau publishes its tenders as "Städtisches Klinikum Dessau / BMT", so BMT is the buying unit;
- the Einkauf / Vergabestelle, at UK Halle the "Kaufmännische Direktion";
- the radiology or clinic chief named in the release, for the clinical specification;
- for a linac in a new bunker, also the Staatliches Bauamt (Bavaria) or the hospital holding's building department (KAGes, NÖ LGA), because the bunker tenders come first.

## Sources (exact URLs, fields, how the date is known)
| Source | What it names | Date basis |
|---|---|---|
| Sachsen-Anhalt MS press release 054/2023: https://presse.sachsen-anhalt.de/wp-content/uploads/pdf/ministerium-fur-arbeit-soziales-gesundheit-und-gleichstellung_21_06_2023_Pressemitteilung_6-millionen-euro-fuer-neue-grossgeraete-am-staedtischen-klinikum-dessau.pdf | Dessau: 1 Kernspin (MRT) + 2 CT, EUR 6.1m, Corona-SV | "Magdeburg, den 21.06.2023" in the PDF (checked today) |
| MS 063/2023: https://presse.sachsen-anhalt.de/wp-content/uploads/pdf/ministerium-fur-arbeit-soziales-gesundheit-und-gleichstellung_25_07_2023_Pressemitteilung_627-330-euro-fuer-neue-medizintechnik-im-krankenhaus-seehausen.pdf | Seehausen: Röntgengerät + OP-Tische | 25.07.2023 in the PDF (checked) |
| MS 046/2024: https://presse.sachsen-anhalt.de/wp-content/uploads/pdf/ministerium-fur-arbeit-soziales-gesundheit-und-gleichstellung_09_04_2024_Pressemitteilung_13-millionen-euro-corona-mittel-fuer-klinikum-in-dessau-rosslau.pdf | Dessau: OP-Tische, Narkosegeräte, Monitoring | 09.04.2024 (checked) |
| MS 047/2024: https://presse.sachsen-anhalt.de/wp-content/uploads/pdf/ressort_12_04_2024_Pressemitteilung_980-000-euro-fuer-neue-technik-im-staedtischen-klinikum-magdeburg.pdf | Klinikum Magdeburg: Infusions-, Ultraschall-, RDG-Geräte | 12.04.2024 (checked) |
| MWU 24.04.2026: https://mwu.sachsen-anhalt.de/fileadmin/tsa_rssinclude/ministerium-fuer-wissenschaft-energie-klimaschutz-und-umwelt_24_04_2026_pressemitteilung_willingmann-ueberreicht-foerderung-ueber-rund-8-millionen-euro-an-universitaetsmedizin-halle.pdf | UK Halle: Dental-MRT, 2 HLM + ECMO, mobile robotic imaging, pathology high-throughput scanner, about EUR 8m | Date in the URL. The PDF returned HTML to this box, so the device list was taken from the copy at zwp-online (https://www.zwp-online.info/zwpnews/dental-news/branchenmeldungen/investition-in-neue-grossgerate-starkt-medizinische-versorgung-der-universitatsmedizin-halle, 26.05.2026) |
| MWU 29.04.2026 (UK Magdeburg PET/CT etc.): https://mwu.sachsen-anhalt.de/fileadmin/tsa_rssinclude/ministerium-fuer-wissenschaft-energie-klimaschutz-und-umwelt_29_04_2026_pressemitteilung_investition-in-spitzenmedizin-willingmann-und-richter-ueberreichen-foerderung-ueber-rund-95-mio-euro-an-univers.pdf | PET/CT (per an earlier search snippet; the PDF returned HTML, so its device text was not checked today) | Date in the URL |
| Saxony Staatskanzlei 06.06.2024: https://medienservice.sachsen.de/medien/news/1076374/download_pdf | Görlitz: OP-Roboter für Wirbelsäulenchirurgie, EUR 1.76m (InvKG Kohleregionen) | 06.06.2024 in the PDF (checked) |
| Saxony, Görlitz second Linksherzkathetermessplatz, EUR 2.78m: https://www.aerztezeitung.de/Nachrichten/Klinikum-Goerlitz-bekommt-zweiten-Linksherzkathetermessplatz-442317.html | LHK | date **not checked** |
| Thüringen Landtag Drucksache 8/312 (16.01.2025), tables of Krankenhausinvestitionsprogramme 2020 to 2024 by hospital and measure | e.g. "§ 12/5 Katholisches Krankenhaus Erfurt Ersatzbeschaffung MRT 848.045", "HELIOS Klinikum Meiningen Ertüchtigung Herzkatheterlabor 4.243.605,74" | The Drucksache date is *after* most of the tenders. The KIP 2021 table says "Stand: 20.10.2021"; the KIP 2022 and 2023 publication dates were **not checked**. Downloaded copy: /bulk2/runs/prompthack-viran/work/germany-hospital-plans/dl6/th312.txt (URL as in the dl6 download log) |
| NÖ Landtag Ltg.-2318/S-5/23-2022: https://noe-landtag.gv.at/fileadmin/gegenstaende/19/23/2318/2318_Ausschussantrag.pdf ; sitting https://noe-landtag.gv.at/sitzungen/XIX/2022-11-17/top-20c0c28a6c | UK Krems radiotherapy extension (linacs) | Sitting date 17.11.2022 |
| Steiermark release: https://news.steiermark.at/cms/beitrag/12964870/154271268 | LINAC-2 at LKH Hochsteiermark Leoben, about EUR 17m, B-ZK and Gesundheitsplattform 15.11.2024 | Release 06.11.2024 |
| Tender side: local TED mirror /bulk2/runs/prompthack-viran/ted/notices (covers 2023-01-02 to 2026-11-27). Notice URL = https://ted.europa.eu/en/notice/-/detail/<pub_number> | pub_date, buyer_name, title, lot_titles | TED publication date |

## Measured numbers
**List A: Sachsen-Anhalt ministry grant releases that name devices.** These are all 6 such releases I found and read today; it is a found set, not a register. 15 named items:
- 9 of 15 tendered after the signal within 24 months (4 of 15 within 12 months). 1 was tendered *before* the signal. 5 were never seen on TED.
- Large devices (MRT, CT, Röntgen, OP-Tisch systems, Dental-MRT, HLM/ECMO, robotic imaging, pathology scanner, PET/CT): **9 of 10 tendered after the signal, 1 before.** Small items (Narkose, Monitoring, Infusion, Ultraschall, RDG): **0 of 5** on TED. They are probably below the threshold, bought nationally, or through frameworks (not checked).
- Lead times: median 503 days (n=9).
  - University grants (MWU, UK Halle): 35, 45, 94 and 125 days, median 70.
  - Corona-SV grants (MS): 503, 503, 534, 549 and 616 days, median 534.
- Placebo, hand count and approximate: for the same buyers and the same 24-month windows I checked about 10 common device categories that the releases did *not* name (MRT, CT, angio, Röntgen, OP-Tische, Narkose, Monitoring, Ultraschall, Infusion, PET/CT). About 4 of 38 had a TED tender (about 11%). The named categories in those four MS releases: 5 of 10 (50%), and 5 of 5 for the large items. UK Halle placebo not checked.
- UK Halle base rate: 5 device notices in total in 2023 to 2025 (all device kinds, regex set). After the 24.04.2026 release, the 4 named devices were all tendered within 125 days.

**List B: Thüringen KIP device lines in Drs. 8/312.** 6 imaging or cardiology lines: Eichsfeld LHK and Bad Berka LHK (KIP 2021), KMG Sömmerda "Erweiterung Radiologie" (KIP 2021), Ilm-Kreis "Erneuerung LHK-Messplatz" (KIP 2022), KKH Erfurt "Ersatzbeschaffung MRT" (KIP 2022), Meiningen "Ertüchtigung Herzkatheterlabor" (KIP 2023).
- 3 of 6 have a matching TED notice:
  - Sömmerda: award notices SMD_RAD_MRT and CT on 2023-02-22, 490 days after "Stand 20.10.2021";
  - Ilm-Kreis: biplane angiography, 2023-05-05;
  - Meiningen: Generalplanung Sanierung Herzkatheterlabore, 2024-02-28. That is planning, not yet a device tender.
- Erfurt MRT: no TED notice from 2023 to 2026, a miss. Eichsfeld and Bad Berka: none in 2023+, but a 2022 tender would be outside the mirror (censored).
- The KIP publication dates for 2022 and 2023 were not checked. **As a dated signal this list is unproven**: the only public copy I found, the 2025 Drucksache, came after the tenders.

**Plans, budgets and councils route: mostly DEAD for devices.**
- Vienna WIGEV Wirtschaftspläne 2024 to 2026: generic "Großgeräte" line only.
- NI Investitionsprogramm 2023 and 2024: "Pauschalansatz kleine Baumaßnahmen und Großgeräte".
- BW lists: building measures, one "Herzkatheterlabor".
- Karlsruhe, Stuttgart, Munich and Vienna councils: building level.
- Exceptions: Eigenbetrieb hospitals (Dessau Wirtschaftsplan 2019: "Beschaffung eines weiteren Herzkatheters", poor OCR, no clean match) and Landtag approvals of linac bunkers (NÖ, Bavaria), which have leads of 2 to 7 years.

## Cases
| # | Signal date | Signal URL | Tender date | Tender URL | Days | Link type |
|---|---|---|---|---|---|---|
| 1 | 2026-04-24 | MWU release (URL above) / zwp-online copy | 2026-05-29 | https://ted.europa.eu/en/notice/-/detail/369102-2026 (Dental-MRT; re-run 445677-2026) | 35 | tender text names the signal object (Dental-MRT), same buyer |
| 2 | 2026-04-24 | same | 2026-06-08 | https://ted.europa.eu/en/notice/-/detail/388772-2026 (digital mobile robotic imaging system) | 45 | same buyer and same object |
| 3 | 2026-04-24 | same | 2026-07-27 | https://ted.europa.eu/en/notice/-/detail/517650-2026 (infrastructure extension for high-throughput scanners, digital pathology) | 94 | same buyer and same object (inferred: "Erweiterung") |
| 4 | 2026-04-24 | same | 2026-08-27 | https://ted.europa.eu/en/notice/-/detail/592576-2026 (2 HLM + 4 ECMO) | 125 | tender text names the signal object |
| 5 | 2023-06-21 | MS 054/2023 (URL above) | 2024-11-05 | https://ted.europa.eu/en/notice/-/detail/673547-2024 (MRT, Dessau) | 503 | same buyer and same object |
| 6 | 2023-06-21 | MS 054/2023 | 2024-11-05 | https://ted.europa.eu/en/notice/-/detail/671862-2024 (2 CT, Dessau) | 503 | same buyer, same object and count (2 CT) |
| 7 | 2023-07-25 | MS 063/2023 | 2025-01-09 | https://ted.europa.eu/en/notice/-/detail/11766-2025 (OP-Tischsysteme, KH Seehausen) | 534 | same buyer and same object |
| 8 | 2023-07-25 | MS 063/2023 | 2025-01-24 | https://ted.europa.eu/en/notice/-/detail/50557-2025 (Röntgensysteme KH Seehausen + Gardelegen, by the holding) | 549 | same hospital and same object (the buyer is the parent holding) |
| 9 | 2024-04-09 | MS 046/2024 | 2025-12-16 | https://ted.europa.eu/en/notice/-/detail/836647-2025 (Ersatz OP-Tische Zentral-OP, Dessau) | 616 | same buyer and same object |
| 10 | 2022-11-17 | NÖ Landtag Ltg.-2318 (URLs above) | 2025-03-12 | https://ted.europa.eu/en/notice/-/detail/159093-2025 (VEAT, linear accelerator systems for UK Krems) | 846 | tender text names the hospital and the object |
| 11 | 2021-10-20 ("Stand", Thüringen KIP 2021) | Drs. 8/312 (publication 2025-01-16) | 2023-02-22 (award) | https://ted.europa.eu/en/notice/-/detail/111103-2023 (SMD_RAD_MRT) and 112560-2023 (Röntgen + CT) | 490 to the award | inferred: same buyer, "RAD" = Erweiterung Radiologie. The public date of the signal was not checked |
| 12 | KIP 2022 (date not checked) | Drs. 8/312 | 2023-05-05 | https://ted.europa.eu/en/notice/-/detail/267256-2023 (biplane angiography, Ilm-Kreis-Kliniken) | n/a | inferred: the line says "LHK-Messplatz", the tender is a biplane angio |
| 13 | KIP 2023 (date not checked) | Drs. 8/312 | 2024-02-28 | https://ted.europa.eu/en/notice/-/detail/123096-2024 (Generalplanung Sanierung Herzkatheterlabore, Helios Meiningen) | n/a | same buyer and same object; planning, not the device |
| 14 | 2017-12-06 (Bavarian Haushaltsausschuss, date per search snippet, **not checked**) | bayern.de printpdf id=27660 (did not load) | 2024-12-20 | https://ted.europa.eu/en/notice/-/detail/783706-2024 and 791311-2024 (two beam-matched linacs, new building, bunkers 2 and 3, UK Würzburg) | ~2571 | same buyer and same object; signal date unverified |
| N1 | 2026-04-29 | MWU 29.04.2026 | 2026-03-18 | https://ted.europa.eu/en/notice/-/detail/188202-2026 (LAFOV PET/CT, UK Magdeburg) | **-42** | the tender came BEFORE the hand-over |
| N2 | 2024-06-06 | Saxony StK 1076374 | 2024-05-29 | https://ted.europa.eu/en/notice/-/detail/316413-2024 (VEAT, OP robot for spine surgery, Görlitz) | **-8** | the tender came BEFORE the hand-over |
| N3 | date not checked | aerztezeitung 442317 | 2024-02-22 | https://ted.europa.eu/en/notice/-/detail/110681-2024 (Linksherzkathetermessplatz, Görlitz; later monoplane LHK 312847-2025) | ? | same buyer and same object; lead unknown |

## Open predictions (short lead first)
1. **LKH Hochsteiermark Leoben, LINAC-2 device** (KAGes). Funding decision 15.11.2024. The building tenders (General-ÖBA 167557-2026; "Errichtung LINAC 2 / MRT-Provisorium" 665646-, 667218- and 671763-2026, Sept 2026) are out, and no device tender is in TED. Expect a linac supply tender, or a call-off from a KAGes framework, in H1 2027. Requirements: a second linac to pair with the existing one, built alongside an interim MRT.
2. **Helios Klinikum Meiningen, Herzkatheterlabor** (KIP 2023, EUR 4.24m funded through about 2029). The planning tender went out 2024-02-28; no device notice yet. Expect HKL system tenders (1 or 2 labs, "Herzkatheterlabore", plural) once the building is done; the timing is not known.
3. **Städtisches Klinikum Dessau, Narkosegeräte and Monitoring** (grant 09.04.2024). Not on TED after 31 months. Low confidence: these may be bought below the threshold or in frameworks.
4. **Klinikum Magdeburg, Infusions-, Ultraschall- and RDG-Geräte** (grant 12.04.2024). Not on TED. Same caveat.
5. **KKH Erfurt, Ersatzbeschaffung MRT** (KIP 2022, EUR 848k). Not on TED from 2023 to 2026: either bought nationally or still pending (not checked).

Monitor: every new release on presse.sachsen-anhalt.de, mwu.sachsen-anhalt.de and medienservice.sachsen.de that contains "Bescheid" together with a device word. Each one is a new prediction, with a 4-month window for university grants and 20 months for the MS Corona-SV and KHG.

## Other countries
Each has the same kind of source: a dated public decision that names a device before the tender. None of them was checked today.
- **Austria**: Landes-Zielsteuerungskommission / Gesundheitsplattform decisions (Steiermark, Burgenland) and NÖ Landtag Ltg. items.
- **Switzerland**: cantonal Grossrat / Regierungsrat Verpflichtungskredite for Spital equipment.
- **Italy**: regional DGR and Decreti assigning PNRR or art. 20 funds to named "grandi apparecchiature".
- **Poland**: Fundusz Medyczny and Marshal's office grant decisions.
- **Czech Republic**: MZ dotace decisions (see permission-registers.md).
- **France**: ARS "autorisations d'équipements matériels lourds", which is a permit register rather than a grant.
- **Every German Land** issues "Förderbescheid übergeben" releases. Sachsen-Anhalt and Saxony are proven here; Brandenburg, MV and Thüringen are not checked.

## Limits
- n is small: 9 after-signal pairs with hard dates, plus 1 Landtag pair. The list is a *found* set of releases, not a full register; Sachsen-Anhalt's Maßnahmenkatalog PDFs (mf.sachsen-anhalt.de) returned 404 to this box.
- About 1 in 5 large-device releases comes after the tender (N1, N2). Grant ceremonies are PR events, sometimes held once the procurement is already running.
- The TED mirror starts 2023-01-02, so pre-2023 tenders are invisible and Thüringen KIP 2021 is censored.
- The placebo is a hand count over about 10 categories, approximate; the UK Halle placebo was not checked.
- Small devices are invisible on TED, so the rule is only for EU-threshold Großgeräte.
- The Würzburg 2017 date and the Görlitz LHK release date are not checked. The UK Magdeburg 29.04.2026 PDF device text is not checked (the PDF served HTML to this box).
- The plans and budgets route (Wirtschaftspläne, KH-Investitionsprogramme of NI, BW, Bremen and Vienna) names buildings or lump sums: negative result.

## How to rerun
```
PY=/bulk2/runs/prompthack-viran/venv/bin/python
S=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/germany-hospital-plans
# all DE/AT/CH device notices into a parquet file
$PY -I $S/ted_devices.py /bulk2/runs/prompthack-viran/work/germany-hospital-plans/ted_devices.parquet
# match one grant release: buyer regex, object regex, signal date -> TED notices with lead days
$PY -I $S/match_release.py 'universitätsklinikum halle' 'mrt|robot|herz-lungen|ecmo|hochdurchsatzscanner' 2026-04-24
$PY -I $S/match_release.py 'seehausen|salus altmark' 'op-tisch|röntgen' 2023-07-25
$PY -I $S/match_release.py 'klinikum dessau' 'mrt|ct-|computertom|op-tisch|narkose|monitor' 2023-06-21
$PY -I $S/match_release.py 'görlitz' 'robot|herzkath' 2024-06-06
# release text (download into a fresh, empty dir; run pdftotext from outside it)
D=/bulk2/runs/prompthack-viran/work/germany-hospital-plans/dlN; mkdir -p $D
curl -sL -o $D/x.pdf '<release URL>'; pdftotext -layout $D/x.pdf - | head -40
```
To find new releases, search `site:presse.sachsen-anhalt.de Bescheid (Computertomograph|MRT|Großgeräte)` and the medienservice.sachsen.de "Förderbescheid" feed. Each hit gets one match_release.py run.
