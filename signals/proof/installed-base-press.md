# Installed-base clock: device installation announcements, and the Czech device commission that works

Researcher: installed-base-press. Written 2026-11-28, 12:42–13:20 UTC. Everything below was checked today unless marked "not checked".

## Verdict
PARTIAL. Installation press releases as a replacement clock: weak. Replacement age runs 10 to 25 years, so the forecast window is years wide, and I found no press release for a unit that was later replaced. The nearest variant is PROVEN: the Czech Ministry of Health device commission ("Přístrojová komise") publishes a dated opinion on each hospital's request to renew or add a CT, MR, angiograph, linac or PET-CT. 20 dated pairs with TED tenders. Median lead from upload to the first TED notice: 294 days.

## Rule
1. **Czech device commission (works).** When the commission's opinion for an "obnova" (renewal) or "nová kapacita" (new capacity) of a CT, MR, angiograph, linear accelerator, PET-CT or C-arm appears on ppo.mzcr.cz for a public hospital, expect a TED tender from that hospital for that device class in 4 to 12 months (IQR 128 to 352 days, median 294). Contact the hospital's radiology, cardiology or oncology department head and its procurement office (the "applicant" in the opinion), and the incumbent's service team.
2. **Installation clock (weak).** An announced installation of an MRI, CT or linac at a public hospital predicts a replacement tender 10 to 15 years later; some units run 18 to 25 years. Use it only to rank a watchlist, not to time a call.

## Sources
- **Commission opinions (signal).** `https://ppo.mzcr.cz/upload/files/jednani-<day>-<month>-<year>-obnovy|nove-kapacity-<n>-stanovisko-pk-<hospital>-<device>-<13-hex uniqid>.pdf`. Fields in the filename: meeting date, type (renewal or new capacity), opinion number, applicant hospital, device. According to search-engine summaries of the PDFs (I could not open them), each one also gives the old unit's year and serial number. Example: Zlín MR, "Ingenia 1,5T z roku 2016, v.č. 70778".
  - **How the date is known.** The last 13 characters of the filename are a PHP uniqid. Its first 8 hex digits are the Unix upload time. For example, `6a0f169b` decodes to 2026-05-21, three weeks after the meeting of 2026-04-30. The upload lags the meeting by 2 to 7 weeks in every case, which fits. Signal date = upload date: conservative, an estimate, and not a server header. One exception: a 2018 opinion carries a 2023 timestamp, because files were migrated that year, so pre-2023 timestamps are not usable.
  - **Access.** ppo.mzcr.cz now redirects (301) to ppo.mzd.gov.cz, which timed out from this box and was refused by the fetch proxy. The 64 opinions used here were collected from search-engine results (10 searches like `site:ppo.mzcr.cz jednani obnovy stanovisko CT 2025`). Older opinions (2015 and earlier) are at mzd.gov.cz pages like https://mzd.gov.cz/stanoviska-ze-dne-20-4-2015/ (fetched OK: 8 opinions on angiography, MR, CT, SPECT/CT).
- **Tenders (outcome).** The local TED mirror `/bulk2/runs/prompthack-viran/ted/notices` (2023-01 to 2026-11), Czech buyers, CPV 331*/384*/385*: 21,724 notices. Match = same buyer (name key) + same device class in the title, lots or description + notice published after the signal.
- **Installation year stated in tender text (age).** TED mirror, competition and PIN notices for CPV 33113/33115/33151/33111/33114/38433/38511, Jul 2025 to Nov 2026 (6,372 notices). I scanned their text for a year next to "replaces / Baujahr / hv. / z roku / Altgerät".

## Measured numbers
- **Lead time.** 20 commission-to-TED pairs. Days from upload to the first TED notice (PIN or contract notice): 14, 29, 87, 88, 123, 133, 140, 281, 282, 294, 295, 305, 307, 308, 348, 355, 393, 423, 579, 755. Median 294, IQR 128 to 352. 18 of 20 are at least 30 days ahead; 16 of 20 are at least 90 days ahead.
- **Hard date proof (Internet Archive).** 13 of 20 commission PDFs have a Wayback Machine capture dated before the TED tender: first capture from the CDX API, `https://web.archive.org/cdx/search/cdx?url=<url>&limit=1`, checked today. Days from the first capture to the tender: 32, 49, 134, 153, 184, 190, 251, 255, 263, 265, 266, 280, 662; median 251. This is a lower bound; the uniqid upload date is earlier.
- **Conversion, older cohort.** Public-hospital opinions uploaded 2023-03 to 2025-07, at least 16 months to observe: n = 27 (private operators excluded: Multiscan, AGEL, Jessenia, Centrum nukleární medicíny).
  - 13 have a TED tender from the same buyer for the same device after the upload (48%, strict).
  - 16 (59%) if you also count three looser matches: the Chomutov linac under the same Krajská zdravotní linac tender; Znojmo's CT simulator under the "linac workplace renewal" tender; MOÚ's photon-counting CT under the MOÚ CT tender 189705-2025.
  - 1 tender came 12 days after the meeting but before the upload: IKEM angiography, 383605-2023, 2023-06-27.
  - Misses include the FNKV linac (2023), Pelhřimov SPECT/CT/PET, the VFN PET-CT, the SZÚ electron microscope, the ÚVN angiograph, the VN Olomouc CT and the Na Františku MR.
- **Conversion, Oct to Dec 2025 cohort.** 10 public opinions. 6 converted, 3 have no tender yet, and 1 tender preceded the upload (Motol mobile 3D X-ray: TED 856184-2025 on 2025-12-23, meeting 2025-12-12, upload 2025-12-31).
- **Tenders without a signal (incomplete).** Czech TED contract notices for big imaging and radiotherapy devices, 2024-03 to 2026-11: 125 procedures, 27 of them preceded by an opinion in my index. My index holds only the 64 opinions that search engines surfaced, not the full register, so this undercounts coverage. Some devices (for example MR upgrades and C-arms) may also need no opinion. Not measured on the full register.
- **Replacement age, installation year stated in TED text, 7 units:**

| Unit | Installed | Replacement notice | Age (years) |
|---|---|---|---|
| HUS CT GE Revolution EVO | 2015 | https://ted.europa.eu/en/notice/-/detail/302877-2026 | 11 |
| Zlín MR Philips Ingenia | 2015/16 | https://ted.europa.eu/en/notice/-/detail/421822-2026 | 10 |
| Vaasa CT | 2013 | https://ted.europa.eu/en/notice/-/detail/153858-2023 (found via web search) | 10 |
| Klinikum Mittelbaden MRT Siemens Symphony | 2000 | https://ted.europa.eu/en/notice/-/detail/857833-2025 | 25 |
| Fraunhofer IMWS ICP-MS | 2008 | https://ted.europa.eu/en/notice/-/detail/10-2026 | 18 |
| Universitätsklinikum Würzburg confocal microscope | 2010 | https://ted.europa.eu/en/notice/-/detail/738804-2025 | 15 |
| IPB Halle 400 MHz NMR | 2011 | https://ted.europa.eu/en/notice/-/detail/333640-2026 | 15 (console upgrade, magnet kept) |

  - Not tight: 10 to 25 years. Wealthier Nordic and Czech hospitals replace CT and MR at about 10 to 11 years; German hospitals and research institutes run units for 15 to 25 years.
  - So an installation press release fixes "which buyer, which device class" but not the year.
- **Press-release-to-replacement pairs: 0 found.** About 35 searches in Finnish, Swedish, Danish, German, Polish, Dutch, Italian, Spanish, French, Czech and English found many installation announcements, but none for a unit whose replacement tender I could then pin down in time. Example: no press item for the 2013 Vaasa CT or the 2015 Zlín MR. Negative result, time-boxed, not proof that none exist.

## Cases (commission opinion, then TED tender)
Signal URL = commission PDF; the upload date is decoded from the uniqid. "Days" counts from the upload; "days from meeting" in brackets.

| # | Buyer | Object | Signal date (upload; meeting) | Wayback first capture | Signal URL | Tender date | Tender URL | Days (from meeting) | Link type |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Krajská nemocnice T. Bati (Zlín) | MR 1.5T renewal (old unit Philips Ingenia 2015/16) | 2026-05-21 (2026-04-30) | none | https://ppo.mzcr.cz/upload/files/jednani-30-dubna-2026-obnovy-27-stanovisko-pk-krajska-nemocnice-t-bati-a-s-mr-1-5t-6a0f169b6b5a4.pdf | 2026-06-19 | https://ted.europa.eu/en/notice/-/detail/421822-2026 | 29 (50) | tender text names the same unit (serial 70778, "z roku 2015") |
| 2 | Nemocnice Vyškov | CT renewal | 2024-04-05 (2024-03-06) | 2024-10-12, after the tender | https://ppo.mzcr.cz/upload/files/jednani-6-brezna-2024-obnovy-12-stanovisko-pk-nemocnice-vyskov-p-o-ct-660fd7020a0b0.pdf | 2024-04-19 | https://ted.europa.eu/en/notice/-/detail/232280-2024 | 14 (44) | same buyer, same object (PIN; CN 328089-2024 on 2024-06-04) |
| 3 | FN Plzeň | multidetector CT renewal | 2024-04-05 (2024-03-06) | 2024-10-12, after the tender | https://ppo.mzcr.cz/upload/files/jednani-6-brezna-2024-obnovy-4-stanovisko-pk-fakultni-nemocnice-plzen-multidetektorove-ct-660fd6b007bde.pdf | 2024-07-01 | https://ted.europa.eu/en/notice/-/detail/390237-2024 | 87 (117) | same buyer, same object |
| 4 | FN Hradec Králové | MR 1.5T renewal (Apr 2025) | 2025-04-28 (2025-04-02) | 2025-06-06, before the tender | https://ppo.mzcr.cz/upload/files/jednani-2-dubna-2025-obnovy-23-stanovisko-pk-fakultni-nemocnice-hradec-kralove-mr-1-5t-680f162dad8fc.pdf | 2025-07-25 | https://ted.europa.eu/en/notice/-/detail/487886-2025 | 88 (114) | same buyer, same object (also 488261-2025 MR upgrade) |
| 5 | FN Hradec Králové | MR 1.5T renewal (Apr 2026) | 2026-05-21 (2026-04-30) | none | https://ppo.mzcr.cz/upload/files/jednani-30-dubna-2026-obnovy-42-stanovisko-pk-fakultni-nemocnice-hradec-kralove-mr-1-5t-6a0f18aeee8c4.pdf | 2026-09-21 | https://ted.europa.eu/en/notice/-/detail/650123-2026 | 123 (144) | same buyer, same object ("upgrade or new MR") |
| 6 | FN Motol | 2x CT, new capacity | 2025-07-02 (2025-06-11) | 2026-02-13, after the tender | https://ppo.mzcr.cz/upload/files/jednani-11-cervna-2025-nove-kapacity-6-stanovisko-pk-fakultni-nemocnice-v-motole-2x-ct-6864e8608b3fd.pdf | 2025-11-12 | https://ted.europa.eu/en/notice/-/detail/748392-2025 | 133 (154) | same buyer, same object ("CT 2 ks") |
| 7 | FN Hradec Králové | CT renewals (2 opinions, Oct 2025) | 2025-10-29 (2025-10-08) | 2026-02-14, before the tender | https://ppo.mzcr.cz/upload/files/jednani-8-rijna-2025-obnovy-57-stanovisko-pk-fakultni-nemocnice-hradec-kralove-ct-pio-690215f07f760.pdf | 2026-03-18 | https://ted.europa.eu/en/notice/-/detail/186341-2026 | 140 (161) | same buyer, same object class (PIN; CN 358582-2026 on 2026-05-27, photon-counting CT) |
| 8 | Masarykův onkologický ústav | CT simulator renewal | 2024-07-04 (2024-06-14) | 2024-10-03, before the tender | https://ppo.mzcr.cz/upload/files/jednani-14-cervna-2024-obnovy-39-stanovisko-pk-masarykuv-onkologicky-ustav-ct-simulator-6686a6f564298.pdf | 2025-04-11 | https://ted.europa.eu/en/notice/-/detail/235733-2025 | 281 (301) | same buyer, same object |
| 9 | Centrum kardiovaskulární a transplantační chirurgie Brno | cardio-angiograph renewal | 2024-12-16 (2024-11-27) | 2024-12-18, before the tender | https://ppo.mzcr.cz/upload/files/jednani-27-listopadu-2024-obnovy-25-stanovisko-pk-centrum-kardiovaskularni-a-transplantacni-chirurgie-brno-kardioangiograf-67601085f102f.pdf | 2025-09-24 | https://ted.europa.eu/en/notice/-/detail/625703-2025 | 282 (301) | same buyer, same object |
| 10 | FN Motol | angiograph renewal | 2025-04-28 (2025-04-02) | 2025-06-06, before the tender | https://ppo.mzcr.cz/upload/files/jednani-2-dubna-2025-obnovy-31-stanovisko-pk-fakultni-nemocnice-v-motole-angiograficky-pristroj-680f16a5deab1.pdf | 2026-02-16 | https://ted.europa.eu/en/notice/-/detail/107037-2026 | 294 (320) | same buyer, same object ("Obnova angiografického systému") |
| 11 | FN Královské Vinohrady | angiograph renewal | 2025-04-28 (2025-04-02) | 2025-06-06, before the tender | https://ppo.mzcr.cz/upload/files/jednani-2-dubna-2025-obnovy-25-stanovisko-pk-fakultni-nemocnice-kralovske-vinohrady-angiograficky-pristroj-680f16475f054.pdf | 2026-02-27 | https://ted.europa.eu/en/notice/-/detail/141046-2026 | 305 (331) | same buyer, same object |
| 12 | FN Hradec Králové | CT renewal (Dec 2025) | 2025-12-31 (2025-12-12) | 2026-02-14, before the tender | https://ppo.mzcr.cz/upload/files/jednani-12-prosince-2025-obnovy-24-stanovisko-pk-fakultni-nemocnice-hradec-kralove-ct-6954e0f47f5a2.pdf | 2026-11-04 | https://ted.europa.eu/en/notice/-/detail/766393-2026 | 308 (327) | same buyer, same object |
| 13 | Oblastní nemocnice Kolín | CT, new capacity | 2025-10-29 (2025-10-08) | 2026-02-17, before the tender | https://ppo.mzcr.cz/upload/files/jednani-8-rijna-2025-nove-kapacity-1-stanovisko-pk-oblastni-nemocnice-kolin-a-s-ct-69020867d700e.pdf | 2026-08-20 | https://ted.europa.eu/en/notice/-/detail/577618-2026 | 295 (316) | same buyer, same object (photon-counting CT) |
| 14 | FN u sv. Anny v Brně | biplane angiograph renewal | 2025-10-29 (2025-10-08) | none | https://ppo.mzcr.cz/upload/files/jednani-8-rijna-2025-obnovy-41-stanovisko-pk-fakultni-nemocnice-u-sv-anny-v-brne-angiograficky-dvourovinny-pristroj-6902146d25445.pdf | 2026-10-12 | https://ted.europa.eu/en/notice/-/detail/703256-2026 | 348 (369) | same buyer, same object |
| 15 | FN Hradec Králové | 3D perioperative C-arm renewal | 2025-12-31 (2025-12-12) | 2026-02-11, before the tender | https://ppo.mzcr.cz/upload/files/jednani-12-prosince-2025-obnovy-23-stanovisko-pk-fakultni-nemocnice-hradec-kralove-rtg-3d-perioperacni-c-rameno-6954e0e5304a9.pdf | 2026-11-03 | https://ted.europa.eu/en/notice/-/detail/762513-2026 | 307 (326) | same buyer, same object |
| 16 | Nemocnice Pelhřimov | multidetector CT renewal | 2025-07-02 (2025-06-11) | 2026-02-08, before the tender | https://ppo.mzcr.cz/upload/files/jednani-11-cervna-2025-obnovy-24-stanovisko-pk-nemocnice-pelhrimov-p-o-multidetektorove-ct-6864e9282c039.pdf | 2026-06-22 | https://ted.europa.eu/en/notice/-/detail/425776-2026 | 355 (376) | same buyer, same object |
| 17 | Vojenská nemocnice Brno | CT renewal | 2024-12-16 (2024-11-27) | 2025-06-06, before the tender | https://ppo.mzcr.cz/upload/files/jednani-27-listopadu-2024-obnovy-24-stanovisko-pk-vojenska-nemocnice-brno-ct-676010793d34a.pdf | 2026-02-12 | https://ted.europa.eu/en/notice/-/detail/102054-2026 | 423 (442) | same buyer, same object (PIN "obměna CT"; CN 219513-2026 on 2026-03-31) |
| 18 | Masarykův onkologický ústav | linear accelerator, new capacity | 2023-03-22 (2023-02-22) | 2024-10-12, after the tender | https://ppo.mzcr.cz/upload/files/jednani-22-2-2023-nove-kapacity-obnovy-stanovisko-masarykuv-onkologicky-ustav-linearni-urychlovac-lu-nova-kapacita-641abef610d23.pdf | 2024-04-18 | https://ted.europa.eu/en/notice/-/detail/230680-2024 | 393 (421) | same buyer, same object |
| 19 | Krajská zdravotní (Ústí nad Labem) | linear accelerator renewal | 2023-08-04 (2023-06-15) | 2024-10-03, before the tender | https://ppo.mzcr.cz/upload/files/jednani-15-6-2023-obnovy-18-stanovisko-krajska-zdravotni-a-s-linearni-urychlovac-i-usti-nad-labem-obnova-64cd15e53611e.pdf | 2025-03-05 | https://ted.europa.eu/en/notice/-/detail/144767-2025 | 579 (629) | same buyer, same object (PIN; CN 253152-2025 on 2025-04-17, "1 linac + upgrade of a second") |
| 20 | Nemocnice Kyjov | CT renewal | 2024-07-04 (2024-06-14) | 2024-10-05, before the tender | https://ppo.mzcr.cz/upload/files/jednani-14-cervna-2024-obnovy-28-stanovisko-pk-nemocnice-kyjov-p-o-ct-6686a1647b0f6.pdf | 2026-07-29 | https://ted.europa.eu/en/notice/-/detail/525753-2026 | 755 (775) | same buyer, same object (755 days: slow, maybe an earlier national tender exists, not checked) |

Pair 1 has the strongest link: the TED notice names the existing unit "MR Ingenia Omega HP 1,5T v.č. 70778 z roku 2015", and the commission opinion (per search-engine summary; PDF not opened) cites the same serial 70778. That makes it an exact shared identifier, if the summary is right.

## Open predictions
Commission opinions with no TED tender found by 2026-11-28. Window = upload + 128 to 352 days (median 294).

| Buyer | Object | Meeting | Upload | Expected window (median) | Signal URL |
|---|---|---|---|---|---|
| FN Olomouc | CT renewal | 2026-04-30 | 2026-05-21 | 2026-09-26 to 2027-05-08 (2027-03-11) | https://ppo.mzcr.cz/upload/files/jednani-30-dubna-2026-obnovy-23-stanovisko-pk-fakultni-nemocnice-olomouc-ct-6a0f160de8f4a.pdf |
| Moravskoslezská nemocnice Krnov | MR 1.5T renewal | 2026-04-30 | 2026-05-21 | 2026-09-26 to 2027-05-08 (2027-03-11) | https://ppo.mzcr.cz/upload/files/jednani-30-dubna-2026-obnovy-32-stanovisko-pk-moravskoslezska-nemocnice-krnov-p-o-mr-1-5t-6a0f173d6f6f7.pdf |
| FN Motol a Homolka (Homolka site) | angiography system renewal | 2026-04-30 | 2026-05-21 | 2026-09-26 to 2027-05-08 (2027-03-11) | https://ppo.mzcr.cz/upload/files/jednani-30-dubna-2026-obnovy-22-stanovisko-pk-fakultni-nemocnice-motol-a-homolka-pracoviste-homolka-angiograficky-system-6a0f15c36a288.pdf |
| Nemocnice Na Pleši s.r.o. | linear accelerator renewal (private operator; may not tender on TED) | 2026-04-30 | 2026-05-21 | 2026-09-26 to 2027-05-08 (2027-03-11) | https://ppo.mzcr.cz/upload/files/jednani-30-dubna-2026-obnovy-30-stanovisko-pk-nemocnice-na-plesi-s-r-o-linearni-urychlovac-6a0f16fdbcbdc.pdf |
| Nemocnice AGEL Třinec-Podlesí | angiograph renewal (private group; may not tender on TED) | 2026-04-30 | 2026-05-21 | 2026-09-26 to 2027-05-08 (2027-03-11) | https://ppo.mzcr.cz/upload/files/jednani-30-dubna-2026-obnovy-28-stanovisko-pk-nemocnice-agel-trinec-podlesi-a-s-pracoviste-trinec-angiograficky-pristroj-6a0f16c076dfb.pdf |
| Fakultní Thomayerova nemocnice | PET-CT, new capacity | 2026-04-30 | 2026-05-21 | 2026-09-26 to 2027-05-08 (2027-03-11) | https://ppo.mzcr.cz/upload/files/jednani-30-dubna-2026-nove-kapacity-13-stanovisko-pk-fakultni-thomayerova-nemocnice-pet-ct-6a0f144ef1c14.pdf |
| Oblastní nemocnice Příbram | PET-CT, new capacity | 2026-04-30 | 2026-05-21 | 2026-09-26 to 2027-05-08 (2027-03-11) | https://ppo.mzcr.cz/upload/files/jednani-30-dubna-2026-nove-kapacity-15-stanovisko-pk-oblastni-nemocnice-pribram-a-s-pet-ct-6a0f148a9c95b.pdf |
| IKEM | PET-CT, new capacity | 2026-04-30 | 2026-05-21 | 2026-09-26 to 2027-05-08 (2027-03-11) | https://ppo.mzcr.cz/upload/files/jednani-30-dubna-2026-nove-kapacity-14-stanovisko-pk-institut-klinicke-a-experimentalni-mediciny-pet-ct-6a0f14692d660.pdf |
| Affidea Praha s.r.o. | CT renewal (private; may not tender on TED) | 2026-04-30 | 2026-05-21 | 2026-09-26 to 2027-05-08 (2027-03-11) | https://ppo.mzcr.cz/upload/files/jednani-30-dubna-2026-obnovy-21-stanovisko-pk-affidea-praha-s-r-o-ct-6a0f15a3e1800.pdf |
| Ústřední vojenská nemocnice Praha | angiography system with CT renewal | 2025-12-12 | 2025-12-31 | 2026-05-08 to 2026-12-18 (2026-10-21) | https://ppo.mzcr.cz/upload/files/jednani-12-prosince-2025-obnovy-16-stanovisko-pk-ustredni-vojenska-nemocnice-stacionarni-angiograficky-system-s-ct-vyssi-tridy-6954e07e85d53.pdf |
| Nemocnice Pardubického kraje (Svitavy) | MR 1.5T, new capacity | 2025-12-12 | 2025-12-31 | 2026-05-08 to 2026-12-18 (2026-10-21) | https://ppo.mzcr.cz/upload/files/jednani-12-prosince-2025-nove-kapacity-6-stanovisko-pk-nemocnice-pardubickeho-kraje-a-s-svitavska-nemocnice-mr-1-5t-6954df6d516b0.pdf |
| Nemocnice Nové Město na Moravě | CT renewal | 2025-10-08 | 2025-10-29 | 2026-03-06 to 2026-10-16 (2026-08-19) | https://ppo.mzcr.cz/upload/files/jednani-8-rijna-2025-obnovy-54-stanovisko-pk-nemocnice-nove-mesto-na-morave-p-o-ct-690215b4d8320.pdf |
| Ústřední vojenská nemocnice Praha | angiograph renewal (Apr 2025; overdue vs median) | 2025-04-02 | 2025-04-28 | 2025-09-03 to 2026-04-15 (2026-02-16) | https://ppo.mzcr.cz/upload/files/jednani-2-dubna-2025-obnovy-39-stanovisko-pk-ustredni-vojenska-nemocnice-praha-angiograficky-pristroj-680f172b792a8.pdf |
| Vojenská nemocnice Olomouc | multidetector CT renewal (Apr 2025; overdue) | 2025-04-02 | 2025-04-28 | 2025-09-03 to 2026-04-15 (2026-02-16) | https://ppo.mzcr.cz/upload/files/jednani-2-dubna-2025-obnovy-52-stanovisko-pk-vojenska-nemocnice-olomouc-multidetektorove-objemove-ct-680f17edf2e34.pdf |
| Nemocnice Na Františku | MR 1.5T, new capacity (Jun 2025) | 2025-06-11 | 2025-07-02 | 2025-11-07 to 2026-06-19 (2026-04-22) | https://ppo.mzcr.cz/upload/files/jednani-11-cervna-2025-nove-kapacity-1-stanovisko-pk-nemocnice-na-frantisku-mr-1-5t-6864e8348cc70.pdf |

- **Short-lead (now inside the window):** FN Olomouc CT, Krnov MR, Homolka angiography, Thomayer, Příbram and IKEM PET-CT; all uploaded 2026-05-21, window 2026-09-26 to 2027-05-08.
- **Also open:** ÚVN angio+CT and Svitavy MR (uploaded 2025-12-31) and Nové Město CT (uploaded 2025-10-29). Their windows are open now.
- **Next meeting:** the commission meets roughly every 2 to 4 months (2025-04-02, 06-11, 10-08, 12-12, 2026-04-30). Its next batch of opinions is the next feed (not checked).

## Other countries
Same kind of source: a public body approves the replacement of one specific large device before purchase. All not checked unless stated.
- **France:** ARS authorisations for heavy equipment (EML, FINESS), covered by the fr-heavy-equipment researcher.
- **Poland:** IOWISZ investment opinions (voivode and Ministry of Health opinions on health investments, published in a register).
- **US:** state Certificate of Need programs. NY, NC, GA, MI and others publish dated CON applications for MRI, CT, PET and linac; application date to purchase.
- **Austria and Switzerland:** device plans (ÖSG Großgeräteplan; cantonal lists) show the installed base by hospital, but give no replacement date.
- **Slovakia:** a Ministry of Health device commission exists (not checked).
- **Japan, South-East Asia:** no equivalent found (not checked).

The installation clock (press releases) works in every country with hospital or vendor press rooms: STT Info, Cision, MyNewsdesk, presseportal.de, Siemens Healthineers, Philips and Elekta news pages. Its value is limited by the wide age spread.

## Early talk and used-equipment sales
- **Fundraising appeals exist, but no pair yet:** the Gloucestershire Hospitals charity CT Gamma scanner appeal (https://www.gloshospitals.nhs.uk/charity/what-we-do/campaigns/our-ct-gamma-scanner-appeal-help-us-bring-the-latest-imaging-technology-to-gloucestershire), the Olgäle-Stiftung's EUR 750,000 toward a replacement MRT at Klinikum Stuttgart Olgahospital (https://www.stuttgarter-zeitung.de/gesund-in-stuttgart/moderne-medizin/hightech-mrt-unterstuetzt-die-kinderradiologie-im-olgahospital-78977623.html). A UK NHS charity buys outside TED in many cases; not checked.
- **WOŚP (Poland)** gives equipment directly (newsroom.wosp.org.pl), which replaces a tender rather than announcing one. Not paired.
- **Kiertonet (Finland):** no public-hospital sale of an MRI or CT found. Only general surplus, e.g. furniture and buckets from old OYS (Kaleva). Not useful.

## Limits
- The upload date is decoded from the filename uniqid, not from an HTTP header or archive snapshot. 13 of 20 have an archive capture before the tender (see Measured numbers). I could not open the PDF contents: web.archive.org and ppo.mzd.gov.cz are both refused from this box.
- The register was only partly harvested (64 opinions, via search engine). The source site is blocked from this box (proxy refused, curl timeout). The full register is needed for a real conversion rate.
- Matching uses buyer name plus device class, not an identifier (except pair 1). Hospitals with several devices of one class can mismatch. FN Hradec Králové has 4 CT opinions and 2 CT tenders.
- Private operators (AGEL, Affidea, Multiscan, Na Pleši) often do not tender on TED.
- Czech national below-threshold tenders (NEN, Věstník) were not searched.
- The replacement-age sample (7) is small and comes from tenders that state the year, so it is biased toward hospitals that write it down.
- The initial TED API pull (CPV-wide, 2019+) was stopped: the API returned only a few fields for old notices and was too slow under shared rate limits.

## How to rerun
```
# 1. replacement-age scan of TED text (local mirror)
/bulk2/runs/prompthack-viran/venv/bin/python -I /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/installed-base-press/mirror_scan.py
#    -> /bulk2/runs/prompthack-viran/work/installed-base-press/mirror_hits.json (filter: replace-word within 120 chars before the year)
# 2. Czech TED notices for matching
/bulk2/runs/prompthack-viran/venv/bin/python -I /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/installed-base-press/mirror_cz.py
#    -> /bulk2/runs/prompthack-viran/work/installed-base-press/mirror_cz.json
# 3. Commission index (64 opinions; meeting date, type, hospital, device, upload date from uniqid)
#    /bulk2/runs/prompthack-viran/work/installed-base-press/ppo/ppo_index.json ; pairs in .../ppo/pairs.json
#    upload date: python -c "import datetime;print(datetime.datetime.utcfromtimestamp(int('6a0f169b',16)))"
# 4. Dataset document scan (Viran's documents.parquet; 1 useful hit: HUS Jorvi CT "Siemens Definition AS, hv. 2015")
/bulk2/runs/prompthack-viran/venv/bin/python -I /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/installed-base-press/docscan.py
```
Matching logic (buyer key plus device regex, tender after signal) was run in the REPL. Re-implement from `ppo_index.json` and `mirror_cz.json`: a buyer-name substring plus a device-class regex on the title, lots and description.
