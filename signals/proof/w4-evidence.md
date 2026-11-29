# w4-evidence: the evidence store (tools and the re-count of our old pairs)

Lane w4-evidence, wave 4. This lane tests no new signal. It builds the store that makes every claim on the site openable, and it re-counts the pairs of the earlier waves the hard way: both documents fetched again, the joining passage found on both ends by script. No bench cards of its own (the bundles reuse the signal ids of the existing cards and lanes).

## What exists

- Format: hackathon/evidence/SCHEMA.md (v1, extended compatibly; the additions are listed at its top).
- `validate.py <bundle dir or root>`: schema, each quote an exact substring of the saved text, signal date before tender date, identifier token on both ends, not the same document, no e-mail address. Writes validate.json next to pair.json.
- `capture.py <bundle dir or root>`: signal.png and tender.png (1400 px wide) and the highlight box "bbox": [x, y, w, h] in pair.json, plus thumb_signal.jpg / thumb_tender.jpg (360 px). PDF: the page is rendered and the words of the quote are located (PyMuPDF). HTML: headless Chrome finds the text node, scrolls to it and takes the box. Both show the region around the passage, not the whole page. JSON, XML, CSV: a clean text card around the passage. Audio and video: waveform with the time span and clip.mp3 (20 to 40 s). Images as they are. E-mail addresses and contact-person lines are painted over. All rendering runs on Fly (drun); the box only stages files.
- `index.py`: /bulk3/runs/prompthack-viran/evidence/index.json (one compact row per bundle), <signal_id>/index.json (full rows with quotes, links, pictures, boxes), counts.json (totals and the pass rate per old family).
- The three index files never carry an e-mail address or a contact-person value (blanked when written; raw bundle files stay as fetched).
- `scrub_store.py` (added 23:40 UTC on the wave lead's request): blanks e-mail addresses, phone numbers after a phone label and contact-person values in every text, HTML, JSON, XML and CSV copy of the two documents in the store, all lanes. First full pass 23:39 to 00:03 UTC: 305,767 text copies read, 67,953 files changed in 42,064 bundles (711,777 e-mail addresses, 656,275 phone numbers); two later passes (00:20 and 00:31 UTC, bundles written meanwhile): 4,902 more files, none left. A change is kept only when the bundle still validates; where an address-like string runs into a quote (a file name with an at-sign inside a quoted link, 29 bundles) only the at-sign is replaced. No picture was re-made (PDF and web-page pictures already paint these over, text cards blank them). It runs with every index pass, so later bundles are cleaned within about 10 minutes. PDFs are not changed.
- A loop runs scrub, capture and index every few minutes until 02:00 UTC on 29 Nov. hackathon/evidence/READY has the one-line usage (ready since 18:55 UTC).
- Backfill by 8 workers, split by source (brief: hackathon/evidence/BACKFILL.md; their reports: /bulk2/runs/prompthack-viran/work/w4-evidence/bf-*/REPORT.md).

## The store now (29 Nov 00:32 UTC)

- Bundles in the store, all lanes: **97698**, of them valid **97698** (82325 hits, 12115 misses, 3258 open predictions). With pictures: 97698. Signals: 1218 (443 of them have at least 30 hits and 10 misses).
- Made by this lane (the backfill of old pairs): **58485 valid bundles in 402 signals**. By the other wave-4 lanes: 39213.
- By sector (valid, all lanes): construction 46681, other 13060, medical 12659, services 5940, it 5669, transport 5572, lab 3383, energy 2695, furniture 2039.
- By country (valid, top 15): GTM 13204, USA 11580, FIN 8762, HUN 8304, ITA 4403, NOR 4402, POL 4372, DEU 3854, CZE 3802, GRC 3714, BGR 3354, GBR 3268, ESP 2977, FRA 2144, LTU 1525.
- By join type: identifier 45064, organisation+object 42500, named building 9161, image 699, spoken sentence 151, same procedure 123.

## The honest re-count of our old pairs

A pair passes only if both documents could be fetched again now and the passage that joins them was found on both by a plain search, with the signal dated before the tender. Tried so far: **68486** old pairs, **58518 passed (85%)**, 9968 rejected. Every rejected pair is one line in /bulk3/runs/prompthack-viran/evidence/_rejected.csv with the reason.

| old family | old pairs file | tried | passed | pass rate | main reasons for rejection |
|---|---|---:|---:|---:|---|
| w3-codes-wide | w3-codes-wide | 40186 | 37226 | 93% | other 2528, join_token_missing_on_signal 269, join_token_missing_on_tender 136 |
| w3-cancellations | w3-cancellations-nordic, w3-cancellation | 5130 | 4886 | 95% | join_not_on_page 235, other 5, join_token_missing_on_tender 4 |
| w3-all-sector: BUYER-HABIT | w3-forward-all-sector | 1371 | 589 | 43% | join_not_on_page 371, tender_quote_not_found 339, other 72 |
| w3-construction-chain | w3-construction-chain | 1330 | 1160 | 87% | join_not_on_page 98, other 72 |
| market-consultation | market-consultation-notices, w3-finland- | 977 | 285 | 29% | join_not_on_page 583, signal_not_before_tender 89, other 19 |
| buyer-calendar: calendar_hankintakalenteri_fi | w3-finland-deep | 821 | 762 | 93% | join_not_on_page 58, other 1 |
| recurrence-field | proof_table.csv, recurrence-bt95-next-te | 787 | 605 | 77% | join_not_on_page 176, join_token_missing_on_tender 4, signal_quote_not_found 2 |
| italy-cup | it-cup-services, it-cup-supplies, it-cup | 778 | 760 | 98% | join_token_missing_on_tender 11, other 7 |
| w3-satellite-wide | w3-satellite-wide | 651 | 560 | 86% | other 70, join_not_on_page 19, tender_fetch_failed 2 |
| prior-notices | ted-prior-notices | 464 | 191 | 41% | join_not_on_page 251, signal_not_before_tender 19, other 2 |
| us-moco-contract-expiration | w3-us-patient-zero | 421 | 394 | 94% | join_not_on_page 19, signal_quote_not_found 7, other 1 |
| us-contract-end-quoted-all-agencies | w3-us-patient-zero | 391 | 388 | 99% | tender_fetch_failed 3 |
| us-contract-end-successor | w3-us-patient-zero | 388 | 131 | 34% | join_not_on_page 256, tender_fetch_failed 1 |
| w3-all-sector: NO-WINNER-RELAUNCH | w3-forward-all-sector | 385 | 184 | 48% | join_not_on_page 107, tender_quote_not_found 70, other 24 |
| us-va-design-then-build | w3-us-patient-zero | 380 | 374 | 98% | same_document 6 |
| us-il-univ-contract-end | w3-us-patient-zero | 371 | 351 | 95% | join_not_on_page 20 |
| anglo-pipelines | uk-pipeline-notices-all, uk-pipeline-not | 341 | 325 | 95% | join_not_on_page 16 |
| w3-all-sector: CYCLE-STATED-DURATION | w3-forward-all-sector | 333 | 153 | 46% | join_not_on_page 103, tender_quote_not_found 42, other 34 |
| us-regents-project-number | w3-us-patient-zero | 325 | 323 | 99% | join_token_missing_on_tender 2 |
| us-regents-capital-request | w3-us-patient-zero | 299 | 278 | 93% | join_not_on_page 21 |
| contract-end | contract-end-same-object-timing, w4-near | 297 | 193 | 65% | join_not_on_page 86, bundle removed after hand read at 22 14, signal_not_before_tender 3 |
| se-trafikverket-inkopstidsplan | w3-gates-wide | 277 | 276 | 100% | join_not_on_page 1 |
| meetings-wide | w3-meetings-wide | 267 | 150 | 56% | join_not_on_page 48, tender_fetch_failed 38, other 21 |
| w3-all-sector: PRIOR-NOTICE (TED, not in dataset) | w3-forward-all-sector | 254 | 182 | 72% | join_not_on_page 42, other 15, tender_quote_not_found 15 |
| w3-all-sector: ANNUAL-TWO-IN-A-ROW | w3-forward-all-sector | 249 | 182 | 73% | join_not_on_page 25, tender_quote_not_found 24, other 18 |
| w3-all-sector: CONTRACT-END-DATE | w3-forward-all-sector | 245 | 115 | 47% | join_not_on_page 67, tender_quote_not_found 40, other 23 |
| w3-construction-money-design-notice | w3-construction-money | 244 | 229 | 94% | other 11, join_not_on_page 4 |
| buyer-calendar: plan_vayla_hankintaohjelma | w3-finland-deep | 228 | 189 | 83% | join_not_on_page 32, signal_quote_not_found 5, other 2 |
| statutory-plans-europe | it-cui-programme-lines, proof_table.csv | 208 | 207 | 100% | join_token_missing_on_tender 1 |
| us-contract-end-quoted | w3-us-patient-zero | 194 | 193 | 100% | tender_fetch_failed 1 |
| us-nyc-capital-plan-bid-milestone | w3-us-patient-zero | 172 | 164 | 95% | join_token_missing_on_tender 8 |
| de-by-gigabit-register | w3-gates-wide | 157 | 150 | 96% | join_not_on_page 5, signal_quote_not_found 2 |
| dfg-instruments | proof_table.csv | 156 | 0 | 0% | signal_quote_not_found 155, no_signal_url 1 |
| new public body in the entity register -> its own first calls (same or | w3-construction-ground | 139 | 139 | 100% | - |
| w3-construction-money-eib | w3-construction-money | 136 | 14 | 10% | join_not_on_page 122 |
| us-univ-board-project-number | w3-us-patient-zero | 127 | 127 | 100% | - |
| court-annulment: court-annulment | w3-finland-deep | 126 | 109 | 86% | join_not_on_page 14, other 3 |
| energy certificate at building-permit stage (FI register) | w3-construction-ground | 125 | 108 | 86% | join_not_on_page 16, signal_not_before_tender 1 |
| orbit-phase | w3-orbit-sota | 123 | 86 | 70% | other 20, tender_fetch_failed 9, join_not_on_page 7 |
| se-sthlm-upphandling | w3-gates-wide | 120 | 101 | 84% | join_not_on_page 19 |
| us-council-authorise-advertise | w3-us-patient-zero | 118 | 108 | 92% | other 9, join_not_on_page 1 |
| cancellations | cancelled-tenders-same-object, w4-cancel | 114 | 57 | 50% | other 39, join_token_missing_on_signal 5, signal_quote_not_found 5 |
| us-regents-authorise | w3-us-patient-zero | 108 | 107 | 99% | join_token_missing_on_tender 1 |
| w3-construction-money-nib | w3-construction-money | 108 | 39 | 36% | join_not_on_page 69 |
| us-dhs-forecast-cutter-availability | w3-gates-wide | 105 | 102 | 97% | signal_quote_not_found 2, join_not_on_page 1 |
| pt-portugal2030-list-of-operations-dated-edition | w3-gates-wide | 104 | 102 | 98% | join_not_on_page 2 |
| buyer-calendar: calendar_hus | w3-finland-deep | 103 | 100 | 97% | join_not_on_page 2, signal_not_before_tender 1 |
| us-pw-project-register | w3-us-patient-zero | 102 | 94 | 92% | other 6, join_token_missing_on_tender 2 |
| us-dhs-forecast-named-requirement | w3-gates-wide | 101 | 101 | 100% | - |
| us-ny-con-newbuilding-fitout | w3-us-patient-zero | 101 | 0 | 0% | join_not_on_page 101 |
| winners-curse | proof_table.csv, w4-near-miss find_pairs | 99 | 70 | 71% | other 20, signal_quote_not_found 4, signal_not_before_tender 4 |
| facility-pipeline | facility-pipeline-new-build-notices | 98 | 48 | 49% | join_not_on_page 46, signal_not_before_tender 4 |
| cee-fund-registers | proof_table.csv | 95 | 94 | 99% | signal_not_before_tender 1 |
| new public body in the company register -> its own first calls (same r | w3-construction-ground | 94 | 94 | 100% | - |
| de-by-fire-vehicle-grant-release-2021-22 | w3-gates-wide | 91 | 8 | 9% | signal_quote_not_found 80, join_not_on_page 3 |
| nl-rws-inkoopplanning | w3-gates-wide | 91 | 76 | 84% | join_not_on_page 9, tender_quote_not_found 4, signal_quote_not_found 2 |
| us-erate-contract-expiry | w3-us-patient-zero | 90 | 50 | 56% | join_not_on_page 40 |
| us-nyc-capital-plan-new-project | w3-gates-wide | 88 | 88 | 100% | - |
| building permit granted (EE building register) | w3-construction-ground | 87 | 85 | 98% | signal_quote_not_found 1, tender_quote_not_found 1 |
| de-bund-ebus-foerderliste | w3-gates-wide | 84 | 74 | 88% | join_not_on_page 8, signal_quote_not_found 1, personal_data 1 |
| fi-municipal-project-plan | w3-gates-wide | 84 | 72 | 86% | join_not_on_page 8, signal_quote_not_found 2, tender_quote_not_found 2 |
| de-bund-sjk-2022 | w3-gates-wide | 82 | 53 | 65% | join_not_on_page 15, signal_quote_not_found 14 |
| w3-construction-eyes | w3-construction-eyes | 82 | 53 | 65% | join_not_on_page 29 |
| us-sam-prenotice | w3-us-patient-zero | 80 | 80 | 100% | - |
| w3-construction-money-pl-medical-fund-emergency-dept | w3-construction-money | 80 | 80 | 100% | - |
| fi-state-budget-authorisation | w3-gates-wide | 79 | 77 | 98% | join_not_on_page 2 |
| us-tx-bond-election-named | w3-us-patient-zero | 76 | 76 | 100% | - |
| w3-construction-money-design-to-fitout | w3-construction-money | 73 | 67 | 92% | join_not_on_page 6 |
| building-start notice (EE building register) | w3-construction-ground | 70 | 68 | 97% | signal_quote_not_found 1, tender_quote_not_found 1 |
| contract-end-date | w3-finland-deep | 70 | 63 | 90% | join_not_on_page 7 |
| es-aei-equipment | lab/signals/w4/es-eqc-grants-2018-2019-o | 70 | 12 | 17% | no_signal_url 51, join_token_missing_on_signal 6, false match, bundle withdrawn 1 |
| us-ny-con-application-nyscr | w3-us-patient-zero | 70 | 46 | 66% | join_not_on_page 24 |
| us-tx-bond-project-list | w3-us-patient-zero | 70 | 61 | 87% | join_not_on_page 9 |
| buyer-calendar: calendar_tuomi | w3-finland-deep | 69 | 66 | 96% | join_not_on_page 2, signal_not_before_tender 1 |
| us-milcon-c1 | w3-gates-wide | 69 | 69 | 100% | - |
| devbank-plans | /bulk2/runs/prompthack-viran/work/w4-dev | 68 | 0 | 0% | hand read 28 Nov 41, object is not a medical or laboratory object 23, signal date moved to the upload stamp of the document id (2026-02-13); the tender (2026-01-26) is not after it 1 |
| us-council-authorise-sandiego | w3-us-patient-zero | 67 | 47 | 70% | join_not_on_page 20 |
| fi-helsinki-procurement-terms | w3-gates-wide | 64 | 61 | 95% | signal_quote_not_found 2, join_not_on_page 1 |
| de-by-fire-vehicle-grant-release | w3-gates-wide | 63 | 42 | 67% | signal_quote_not_found 13, join_not_on_page 8 |
| w3-construction-money-no-hospital-loan | w3-construction-money | 63 | 44 | 70% | join_not_on_page 19 |
| medtech-planners | proof_table.csv | 62 | 2 | 3% | join_not_on_page 58, other 2 |
| nl-rvb-inkoopplanning | w3-gates-wide | 62 | 56 | 90% | join_not_on_page 6 |
| w3-all-sector: PROJECT-SERIES | w3-forward-all-sector | 62 | 30 | 48% | tender_quote_not_found 16, other 9, join_not_on_page 7 |
| dk-defence-acquisition-plan | w3-gates-wide | 61 | 31 | 51% | join_not_on_page 30 |
| us-japan-identifiers | w3-forward-all-sector | 58 | 1 | 2% | the tender detail carries another order plan number (none) 14, removed after hand read 3, signal quote or date not found on page 2 |
| de-sachsen-anhalt-efre-jtf-list-dated-edition | w3-gates-wide | 55 | 53 | 96% | join_not_on_page 2 |
| us-dot-forecast-flh | w3-gates-wide | 54 | 50 | 93% | join_not_on_page 3, tender_quote_not_found 1 |
| nl-raad-krediet | w3-gates-wide | 52 | 49 | 94% | join_not_on_page 1, signal_quote_not_found 1, tender_quote_not_found 1 |
| italy-cup (lead signal, first-build) | proof_table.csv | 51 | 51 | 100% | - |
| us-regents-authorise-name | w3-us-patient-zero | 51 | 48 | 94% | join_not_on_page 3 |
| w3-construction-money-firi-fi | w3-construction-money | 51 | 0 | 0% | join_token_missing_on_signal 45, join_not_on_page 6 |
| portal-lag-exhaust | proof_table.csv | 48 | 17 | 35% | join_not_on_page 31 |
| w3-construction-money-contractor-release | w3-construction-money | 48 | 20 | 42% | join_not_on_page 28 |
| w3-construction-money-stm-permit | w3-construction-money | 48 | 16 | 33% | join_not_on_page 32 |
| OSM construction-tag edit (volunteer mapper) | w3-construction-ground | 47 | 22 | 47% | join_not_on_page 25 |
| buyer-calendar: calendar_hansel | w3-finland-deep | 47 | 45 | 96% | join_not_on_page 2 |
| de-eba-plan-approval | w3-gates-wide | 47 | 43 | 92% | join_not_on_page 2, signal_fetch_failed 1, signal_quote_not_found 1 |
| w3-construction-money-munifin | w3-construction-money | 47 | 13 | 28% | join_not_on_page 34 |
| w3-construction-money-medtech-planner | w3-construction-money | 46 | 14 | 30% | join_not_on_page 29, other 3 |
| dk-energinet-lup | w3-gates-wide | 45 | 28 | 62% | join_not_on_page 17 |
| hilma-plan-entry | w3-finland-deep | 45 | 43 | 96% | join_not_on_page 2 |
| se-sthlm-genomforande | w3-gates-wide | 45 | 42 | 93% | join_not_on_page 3 |
| state-or-eu-project-money: okm_sports_facility_grant | w3-finland-deep | 45 | 39 | 87% | join_not_on_page 6 |
| us-forecasts | proof_table.csv | 44 | 40 | 91% | join_not_on_page 4 |
| citation-waves | proof_table.csv | 43 | 0 | 0% | signal_quote_not_found 40, join_not_on_page 3 |
| w3-construction-money-bavaria-vorweg-list | w3-construction-money | 43 | 23 | 54% | join_not_on_page 20 |
| fi-municipal-procurement-start | w3-gates-wide | 42 | 33 | 79% | signal_quote_not_found 3, signal_fetch_failed 3, join_not_on_page 2 |
| fi-road-rail-plan-approval | w3-gates-wide | 41 | 9 | 22% | other 30, signal_quote_not_found 2 |
| buyer-calendar: calendar_senaatti | w3-finland-deep | 39 | 36 | 92% | join_not_on_page 3 |
| us-va-budget-year-project-list | w3-gates-wide | 39 | 39 | 100% | - |
| erc-horizon-instruments | proof_table.csv | 38 | 34 | 90% | join_token_missing_on_tender 2, join_token_missing_on_signal 1, join_not_on_page 1 |
| w3-construction-money-bavaria-programme-list | w3-construction-money | 37 | 24 | 65% | join_not_on_page 13 |
| w3-construction-money-hse-capital-plan | w3-construction-money | 37 | 35 | 95% | join_not_on_page 2 |
| de-bund-sjk-2023 | w3-gates-wide | 36 | 24 | 67% | signal_quote_not_found 9, join_not_on_page 3 |
| de-fkz | proof_table.csv | 36 | 9 | 25% | join_token_missing_on_signal 18, no_signal_url 5, signal_not_before_tender 2 |
| state-or-eu-project-money: okm_sports_facility_financing_plan | w3-finland-deep | 36 | 29 | 81% | join_not_on_page 7 |
| us-ny-con-application | w3-us-patient-zero | 35 | 25 | 71% | join_not_on_page 10 |
| w3-construction-money-no-statsbygg-start-grant | w3-construction-money | 35 | 30 | 86% | join_not_on_page 5 |
| calendar-and-events | proof_table.csv | 34 | 1 | 3% | no_signal_url 33 |
| de-he-fire-vehicle-grant-release | w3-gates-wide | 34 | 22 | 65% | signal_quote_not_found 10, join_not_on_page 2 |
| dk-anlaegslov | w3-gates-wide | 34 | 33 | 97% | tender_quote_not_found 1 |
| research-infrastructure funding decision (Research Council of Finland, | w3-construction-moonshots | 34 | 15 | 44% | join_not_on_page 19 |
| topping_out_release | w3-construction-moonshots | 34 | 19 | 56% | join_not_on_page 15 |
| building permit, authorisation taken into account in the national perm | w3-construction-ground | 33 | 11 | 33% | join_token_missing_on_tender 22 |
| w3-construction-money-design-contest | w3-construction-money | 33 | 30 | 91% | join_not_on_page 3 |
| borehole register (NADAG ground investigation named after the building | w3-construction-ground | 32 | 27 | 84% | join_not_on_page 5 |
| demolition call naming the building (Hilma) | w3-construction-ground | 32 | 31 | 97% | join_not_on_page 1 |
| w3-construction-money-pl-medical-fund-strategic-projects | w3-construction-money | 31 | 31 | 100% | - |
| buyer-calendar: calendar_lapha | w3-finland-deep | 30 | 25 | 83% | join_not_on_page 5 |
| w3-construction-money-borrowing-authority | w3-construction-money | 30 | 7 | 23% | join_not_on_page 23 |
| grant-registers-europe | proof_table.csv | 29 | 21 | 72% | signal_quote_not_found 5, join_not_on_page 2, signal_not_before_tender 1 |
| w3-construction-money-dk-quality-fund-final-commitment | w3-construction-money | 29 | 18 | 62% | join_not_on_page 11 |
| B3 parliament budget motion | w3-construction-moonshots | 28 | 20 | 71% | join_not_on_page 8 |
| helsinki noise decision | w3-construction-moonshots | 28 | 7 | 25% | join_not_on_page 21 |
| plan | pairs.csv | 28 | 0 | 0% | read by eye 16, sister purchase 7, umbrella notice (framework or dynamic purchasing system for a class of works), not the planned job itself 4 |
| us-federal-register-notice-of-intent | w3-gates-wide | 28 | 12 | 43% | join_not_on_page 16 |
| w3-all-sector: SIBLING-CODE | w3-forward-all-sector | 28 | 16 | 57% | tender_quote_not_found 8, join_token_missing_on_tender 4 |
| cyber-shocks | proof_table.csv | 27 | 9 | 33% | join_not_on_page 13, signal_quote_not_found 5 |
| se-sthlm-inriktning | w3-gates-wide | 27 | 27 | 100% | - |
| w3-construction-money-rcn-infrastruktur-no | w3-construction-money | 27 | 8 | 30% | join_not_on_page 19 |
| us-council-intent-assessment-district | w3-us-patient-zero | 26 | 26 | 100% | - |
| us-ttus-facilities-item | w3-us-patient-zero | 26 | 23 | 88% | join_not_on_page 3 |
| ee-rtk-hankeplaan | w3-gates-wide | 25 | 25 | 100% | - |
| election machine: elected councillors agree on a named building | w3-construction-moonshots | 25 | 5 | 20% | join_not_on_page 20 |
| fi-helsinki-project-plan | w3-gates-wide | 25 | 23 | 92% | join_not_on_page 2 |
| se-regsthlm-upphandling | w3-gates-wide | 25 | 20 | 80% | join_not_on_page 5 |
| trade register: new project company named after a building or line | w3-construction-ground | 25 | 25 | 100% | - |
| us-lease-prospectus-committee-resolution | w3-gates-wide | 25 | 21 | 84% | join_not_on_page 4 |
| buyer-calendar: plan_varha | w3-finland-deep | 24 | 19 | 79% | signal_not_before_tender 5 |
| demolition call naming the building (Doffin) | w3-construction-ground | 23 | 20 | 87% | join_not_on_page 3 |
| fi-hva-investplan | w3-gates-wide | 23 | 5 | 22% | join_not_on_page 17, signal_quote_not_found 1 |
| donor-funded-equipment | proof_table.csv | 22 | 11 | 50% | join_not_on_page 7, signal_quote_not_found 3, signal_fetch_failed 1 |
| fi-vayla-investment-programme | w3-gates-wide | 22 | 21 | 96% | join_not_on_page 1 |
| research-grant-or-donation: Business Finland funding decision (researc | w3-finland-deep | 22 | 18 | 82% | join_not_on_page 4 |
| w4s-excl-it-aifa-first-equivalent | sub-italy-drugs/pairs.csv | 22 | 0 | 0% | wrong product 7, spurious signal 6, not a new substance 3 |
| FAA obstruction evaluation filing (building or crane, OE/AAA case) | w3-construction-ground | 21 | 7 | 33% | join_not_on_page 14 |
| OpenStreetMap edit history (volunteer mapper tags the site as under co | w3-construction-ground | 21 | 10 | 48% | join_not_on_page 11 |
| de-bnetza-hydrogen-core-network-approval | w3-gates-wide | 21 | 2 | 10% | join_not_on_page 14, signal_quote_not_found 5 |
| de-koeln-ratsbeschluss | w3-gates-wide | 21 | 0 | 0% | signal_fetch_failed 21 |
| fi-traficom-walkcycle-grant | w3-gates-wide | 21 | 20 | 95% | join_not_on_page 1 |
| nordic-device-plans | proof_table.csv | 21 | 3 | 14% | signal_fetch_failed 10, signal_quote_not_found 5, join_not_on_page 3 |
| se-byggstartsbeslut | w3-gates-wide | 21 | 13 | 62% | join_not_on_page 5, signal_quote_not_found 3 |
| state-or-eu-project-money: cef_transport_selection_decision | w3-finland-deep | 21 | 21 | 100% | - |
| w3-construction-money-no-rhf-board-gate | w3-construction-money | 21 | 20 | 95% | join_not_on_page 1 |
| eu-cef-transport-grant-list | w3-gates-wide | 20 | 14 | 70% | join_not_on_page 5, signal_quote_not_found 1 |
| installed-base-press | proof_table.csv | 20 | 0 | 0% | signal_fetch_failed 20 |
| no-sykehusinnkjop-anskaffelsesplan-legemidler | w3-gates-wide | 20 | 16 | 80% | join_not_on_page 3, signal_quote_not_found 1 |
| us-doe-forecast | w3-gates-wide | 20 | 15 | 75% | join_not_on_page 5 |
| us-instrument-grant-univ-notice | w3-us-patient-zero | 20 | 11 | 55% | join_not_on_page 8, other 1 |
| us-tx-board-design-agreement | w3-us-patient-zero | 20 | 14 | 70% | join_not_on_page 6 |
| fi-water-permit | w3-gates-wide | 19 | 19 | 100% | - |
| nl-waterboard-draft-plan | w3-gates-wide | 19 | 18 | 95% | join_not_on_page 1 |
| trade register: new fibre co-operative or network company | w3-construction-ground | 19 | 19 | 100% | - |
| us-nasa-forecast | w3-gates-wide | 19 | 18 | 95% | join_not_on_page 1 |
| us-ttus-capital-plan | w3-us-patient-zero | 19 | 13 | 68% | join_not_on_page 6 |
| w3-construction-money-hospital-works-to-equipment | w3-construction-money | 19 | 15 | 79% | other 4 |
| de-bnetza-par21-docs-filed | w3-gates-wide | 18 | 6 | 33% | join_not_on_page 12 |
| no-ks2-quality-assurance | w3-gates-wide | 18 | 13 | 72% | join_not_on_page 5 |
| poland-ids | proof_table.csv | 18 | 13 | 72% | join_token_missing_on_signal 4, signal_not_before_tender 1 |
| purchase-invoices | proof_table.csv | 18 | 0 | 0% | not_attempted_time 8, join_not_on_page 6, signal_quote_not_found 2 |
| spec-prediction | proof_table.csv | 18 | 2 | 11% | signal_quote_not_found 7, signal_fetch_failed 6, join_not_on_page 3 |
| w3-construction-money-nnf-infra-dk | w3-construction-money | 18 | 4 | 22% | join_not_on_page 14 |
| w3-construction-money-state-lease-decision | w3-construction-money | 18 | 9 | 50% | join_not_on_page 9 |
| ee-rkik-hankeplaan | w3-gates-wide | 17 | 17 | 100% | - |
| fi-regional-council-funding-notice-dated | w3-gates-wide | 17 | 17 | 100% | - |
| fire | w3-construction-moonshots | 17 | 14 | 82% | join_not_on_page 3 |
| germany-hospital-plans | proof_table.csv | 17 | 2 | 12% | signal_fetch_failed 5, no_signal_url 4, signal_quote_not_found 3 |
| inhouse-loss | proof_table.csv | 17 | 4 | 24% | no_signal_url 6, signal_quote_not_found 4, join_not_on_page 3 |
| kohesio-eu | proof_table.csv | 17 | 15 | 88% | join_token_missing_on_tender 2 |
| us-dot-forecast | w3-gates-wide | 17 | 17 | 100% | - |
| us-gaoa-lrf-list | w3-gates-wide | 17 | 13 | 76% | join_not_on_page 4 |
| w3-construction-money-project-domain | w3-construction-money | 17 | 11 | 65% | tender_quote_not_found 6 |
| w4-precursors | /bulk2/runs/prompthack-viran/work/w4-pre | 17 | 0 | 0% | signal date differs 7, no signal quote 3, tender date differs live 2026-11-25 data 2026-11-16 2 |
| I1 public mail journal (eInnsyn): Statsbygg 'brukerutstyr' line or fol | w3-construction-moonshots | 16 | 8 | 50% | join_not_on_page 8 |
| I4 other countries: Swedish region's public web diary, case titled 'Up | w3-construction-moonshots | 16 | 15 | 94% | join_not_on_page 1 |
| de-he-fire-grant-yearly-list | w3-gates-wide | 16 | 3 | 19% | join_not_on_page 8, signal_quote_not_found 5 |
| energy_certificate_permit_stage | w3-construction-moonshots | 16 | 9 | 56% | join_not_on_page 7 |
| inhouse-10pct | proof_table.csv | 16 | 0 | 0% | signal_quote_not_found 12, join_not_on_page 4 |
| no-vegvesen-kontraktsliste | w3-gates-wide | 16 | 15 | 94% | signal_quote_not_found 1 |
| state-or-eu-project-money: traficom_walking_cycling_grant | w3-finland-deep | 16 | 14 | 88% | join_not_on_page 2 |
| w3-construction-money-ni-investment-programme | w3-construction-money | 16 | 11 | 69% | join_not_on_page 5 |
| buyer-calendar: calendar_sarastia | w3-finland-deep | 15 | 14 | 93% | join_not_on_page 1 |
| hta-coverage | proof_table.csv | 15 | 4 | 27% | signal_quote_not_found 7, join_not_on_page 4 |
| us-usace-work-plan-construction | w3-gates-wide | 15 | 10 | 67% | join_not_on_page 5 |
| w3-construction-money-project-company | w3-construction-money | 15 | 15 | 100% | - |
| D1 public mail journal (eInnsyn) | w3-construction-moonshots | 14 | 11 | 79% | join_not_on_page 3 |
| OpenStreetMap construction tag on a named public building site | w3-construction-moonshots | 14 | 8 | 57% | join_not_on_page 6 |
| buyer-calendar: calendar_hankintakalenteri_fi_buyer_pages | w3-finland-deep | 14 | 11 | 79% | join_not_on_page 3 |
| buyer-calendar: plan_hyvaks | w3-finland-deep | 14 | 13 | 93% | join_not_on_page 1 |
| dk-energinet-par4-committee | w3-gates-wide | 14 | 10 | 71% | join_not_on_page 4 |
| fi-device-investments | proof_table.csv | 14 | 1 | 7% | signal_quote_not_found 7, join_not_on_page 6 |
| fi-okm-sports-plan | w3-gates-wide | 14 | 10 | 71% | signal_quote_not_found 4 |
| greece-kimdis | proof_table.csv | 14 | 4 | 29% | join_token_missing_on_tender 10 |
| helsinki-noise-notification | w3-construction-ground | 14 | 12 | 86% | join_not_on_page 2 |
| planning application names the device room | w3-construction-ground | 14 | 5 | 36% | join_not_on_page 7, signal_fetch_failed 2 |
| angle-miner-ted | proof_table.csv | 13 | 0 | 0% | no_signal_url 13 |
| buyer-calendar: calendar_kuha | w3-finland-deep | 13 | 13 | 100% | - |
| contract-end-date: contract_register_ekhva | w3-finland-deep | 13 | 13 | 100% | - |
| de-eba-public-display | w3-gates-wide | 13 | 9 | 69% | join_not_on_page 3, signal_quote_not_found 1 |
| de-th-planned-fire-vehicle-list | w3-gates-wide | 13 | 1 | 8% | join_not_on_page 6, signal_quote_not_found 4, tender_fetch_failed 2 |
| fi-psr-fire-fund-grant | w3-gates-wide | 13 | 9 | 69% | join_not_on_page 4 |
| fi-vn-finance-committee-lease | w3-gates-wide | 13 | 11 | 85% | join_not_on_page 2 |
| foundation_stone_release | w3-construction-moonshots | 13 | 8 | 62% | join_not_on_page 5 |
| no-einnsyn-kostnadsramme | w3-gates-wide | 13 | 10 | 77% | join_not_on_page 3 |
| no-rhf-board-concept-approval | w3-gates-wide | 13 | 12 | 92% | signal_quote_not_found 1 |
| no-storting-vegprop | w3-gates-wide | 13 | 9 | 69% | join_not_on_page 3, signal_quote_not_found 1 |
| no-winner | w4-near-miss.md | 13 | 0 | 0% | bundle removed after hand read at 22 13 |
| us-nasa-forecast-title | w3-us-patient-zero | 13 | 12 | 92% | join_not_on_page 1 |
| I2 radiation regulator journal (DSA on eInnsyn): consent to build or f | w3-construction-moonshots | 12 | 4 | 33% | join_not_on_page 8 |
| de-bund-sks-2026 | w3-gates-wide | 12 | 9 | 75% | join_not_on_page 3 |
| district_child_forecast | w3-construction-moonshots | 12 | 7 | 58% | join_not_on_page 5 |
| job-ads | proof_table.csv | 12 | 0 | 0% | signal_quote_not_found 5, join_not_on_page 5, signal_not_before_tender 2 |
| new door addresses (address register mirrored in OpenStreetMap) | w3-construction-moonshots | 12 | 5 | 42% | join_not_on_page 7 |
| stack of traces, Finland (recorded start) | w3-construction-ground | 12 | 0 | 0% | join_not_on_page 12 |
| stock-releases | proof_table.csv | 12 | 2 | 17% | signal_quote_not_found 4, no_signal_url 3, join_not_on_page 3 |
| supplier-exit | proof_table.csv | 12 | 0 | 0% | no_signal_url 12 |
| ted-mirror | proof_table.csv | 12 | 9 | 75% | join_not_on_page 2, signal_quote_not_found 1 |
| w3-construction-money-ceb | w3-construction-money | 12 | 7 | 58% | join_not_on_page 5 |
| w3-construction-money-se-locum-board-early-gate | w3-construction-money | 12 | 11 | 92% | other 1 |
| w3-construction-money-vr-infra-se | w3-construction-money | 12 | 0 | 0% | join_not_on_page 12 |
| w4-budget-lines | /bulk2/runs/prompthack-viran/work/w4-bud | 12 | 0 | 0% | hand check 12 |
| de-bund-klimaanpassung-2024 | w3-gates-wide | 11 | 10 | 91% | join_not_on_page 1 |
| eos-contagion | proof_table.csv | 11 | 0 | 0% | no_signal_url 11 |
| nordic-research-infra | proof_table.csv | 11 | 3 | 27% | signal_quote_not_found 7, join_not_on_page 1 |
| research-grant-or-donation: Research Council of Finland research-infra | w3-finland-deep | 11 | 8 | 73% | join_not_on_page 3 |
| temporary_premises_tender | w3-construction-moonshots | 11 | 7 | 64% | other 3, join_not_on_page 1 |
| uk-research-equipment-grants | w4-corpora/pairs-uk.csv | 11 | 0 | 0% | cannot show the grant was public before the tender 9, tender notice (2020-11-06) is not after the grant start date (2020-11-06) 1, tender notice (2021-10-14) is not after the grant start date (2021-12-01) 1 |
| us-ndaa-milcon-add | w3-gates-wide | 11 | 10 | 91% | join_not_on_page 1 |
| w3-construction-money-se-locum-board-implementation-decision | w3-construction-money | 11 | 11 | 100% | - |
| nl-waterboard-adopted-plan | w3-gates-wide | 10 | 10 | 100% | - |
| zoned_public_plot | w3-construction-moonshots | 10 | 0 | 0% | join_not_on_page 10 |
| citation-census | proof_table.csv | 9 | 1 | 11% | no_signal_url 8 |
| de-muenster-ratsvorlage | w3-gates-wide | 9 | 9 | 100% | - |
| dk-aktstykke | w3-gates-wide | 9 | 6 | 67% | join_not_on_page 3 |
| fi-env-permit | w3-gates-wide | 9 | 9 | 100% | - |
| fi-hsl-bus-round-start | w3-gates-wide | 9 | 9 | 100% | - |
| italy-cup (ANAC PVL, forward sweep) | w3-forward-all-sector | 9 | 9 | 100% | - |
| new municipal property company named after a site -> later call by the | w3-construction-ground | 9 | 7 | 78% | join_not_on_page 2 |
| us-gsa-gateway-forecast | w3-us-patient-zero | 9 | 8 | 89% | join_not_on_page 1 |
| w3-construction-money-foundation-stone | w3-construction-money | 9 | 3 | 33% | join_not_on_page 6 |
| w3-construction-money-life-cycle-adviser | w3-construction-money | 9 | 8 | 89% | join_not_on_page 1 |
| w4s-excl-es-first-copy-marketed-regional | sub-spain-drugs/data/es_bundle_rows.json | 9 | 0 | 0% | not the first copy, or its date cannot be trusted 7, buyer is a unit of a national ministry (prisons health), not a regional health service 2 |
| B4 government programme (Finland) | w3-construction-moonshots | 8 | 4 | 50% | join_not_on_page 4 |
| D6 supplier reference news (frame order) | w3-construction-moonshots | 8 | 4 | 50% | join_not_on_page 4 |
| de-by-krankenhausbau | w3-gates-wide | 8 | 7 | 88% | signal_quote_not_found 1 |
| de-grid-public-display | w3-gates-wide | 8 | 4 | 50% | join_not_on_page 4 |
| device-age-recalls | proof_table.csv | 8 | 0 | 0% | join_not_on_page 8 |
| es-aei-equipment (PLACSP, forward sweep) | w3-forward-all-sector | 8 | 8 | 100% | - |
| facility_design_document_then_tender | w3-construction-moonshots | 8 | 4 | 50% | join_not_on_page 4 |
| flood_event_then_repair_tender | w3-construction-moonshots | 8 | 6 | 75% | join_not_on_page 2 |
| new school record in the national education organisation register (cre | w3-construction-ground | 8 | 7 | 88% | join_not_on_page 1 |
| se-regsthlm-genomforande | w3-gates-wide | 8 | 8 | 100% | - |
| w3-all-sector: PRIOR-NOTICE (forward check on Hilma) | w3-forward-all-sector | 8 | 8 | 100% | - |
| w3-construction-money-bw-programme-list | w3-construction-money | 8 | 7 | 88% | join_not_on_page 1 |
| w3-construction-money-fi-government-finance-committee | w3-construction-money | 8 | 4 | 50% | join_not_on_page 4 |
| B1 EU waste-water infringement | w3-construction-moonshots | 7 | 0 | 0% | join_not_on_page 7 |
| B4/B5 prison capacity plan (Sweden) | w3-construction-moonshots | 7 | 4 | 57% | join_not_on_page 3 |
| D5 event award (venue needed) | w3-construction-moonshots | 7 | 2 | 29% | join_not_on_page 5 |
| de-by-opf-school-early-start-consent | w3-gates-wide | 7 | 3 | 43% | join_not_on_page 3, signal_quote_not_found 1 |
| de-plan-approval-decision | w3-gates-wide | 7 | 3 | 43% | join_not_on_page 4 |
| dk-itraad-status | w3-gates-wide | 7 | 2 | 29% | join_not_on_page 4, signal_quote_not_found 1 |
| national screening decree (colorectal cancer screening added to the na | w3-construction-moonshots | 7 | 0 | 0% | join_not_on_page 7 |
| new public body in the company register -> its own first calls (same c | w3-construction-ground | 7 | 4 | 57% | same_document 3 |
| new sub-unit (new school or care home) in the register of sub-units -> | w3-construction-ground | 7 | 7 | 100% | - |
| no-einnsyn-anskaffelse | w3-gates-wide | 7 | 5 | 71% | tender_quote_not_found 2 |
| no-nve-grid-licence | w3-gates-wide | 7 | 7 | 100% | - |
| seismic_blasts | w3-construction-moonshots | 7 | 0 | 0% | join_not_on_page 7 |
| state-or-eu-project-money: eura2021_grant_announcement_named_project | w3-finland-deep | 7 | 0 | 0% | join_not_on_page 7 |
| us-federal-register-record-of-decision | w3-gates-wide | 7 | 3 | 43% | join_not_on_page 4 |
| us-ga-sales-tax-referendum-named | w3-us-patient-zero | 7 | 6 | 86% | signal_not_before_tender 1 |
| us-nasa-forecast-exact | w3-us-patient-zero | 7 | 4 | 57% | join_not_on_page 3 |
| us-va-copn-letter-of-intent | w3-us-patient-zero | 7 | 2 | 29% | other 4, join_not_on_page 1 |
| w3-construction-money-loan-tender | w3-construction-money | 7 | 0 | 0% | other 7 |
| w3-construction-money-ufm-pool-dk | w3-construction-money | 7 | 3 | 43% | join_not_on_page 4 |
| w4sa-uk-rsh-failed-grade-stock-survey | /home/ubuntu/work/prompthack-viran/hacka | 7 | 0 | 0% | tender page not fetched, title object not found on it, or date outside window 6, title match is a housing consultant for a regeneration scheme (Better Queensway), not a response to the grade 1 |
| I5 forward list 2026 (eInnsyn): Statsbygg K-coded equipment purchase f | w3-construction-moonshots | 6 | 6 | 100% | - |
| buyer-calendar: calendar_sansia_own | w3-finland-deep | 6 | 5 | 83% | join_not_on_page 1 |
| buyer-calendar: plan_pshva | w3-finland-deep | 6 | 6 | 100% | - |
| cancelled | w4-near-miss.md | 6 | 0 | 0% | bundle removed after hand read at 22 6 |
| de-plan-approval-application | w3-gates-wide | 6 | 5 | 83% | join_not_on_page 1 |
| demolition call naming the building (Hilma) -> fit-out call | w3-construction-ground | 6 | 6 | 100% | - |
| energy certificate at permit stage | w3-construction-ground | 6 | 6 | 100% | - |
| fi-road-rail-plan-display | w3-gates-wide | 6 | 2 | 33% | signal_quote_not_found 2, other 2 |
| maintenance-end | proof_table.csv | 6 | 3 | 50% | join_not_on_page 2, other 1 |
| national health technology decision (Nye metoder, Norway) | w3-construction-moonshots | 6 | 5 | 83% | join_not_on_page 1 |
| refrigerant on the F-gas ban list in the sports-facility register | w3-construction-moonshots | 6 | 0 | 0% | join_not_on_page 6 |
| research-grant-or-donation: Foundation or association donation announc | w3-finland-deep | 6 | 1 | 17% | join_not_on_page 3, other 2 |
| road rut depth (open measurement) | w3-construction-moonshots | 6 | 0 | 0% | join_not_on_page 6 |
| stack of traces, Finland (map edit) | w3-construction-ground | 6 | 2 | 33% | join_not_on_page 4 |
| us-board-release-rfp | w3-us-patient-zero | 6 | 0 | 0% | other 6 |
| us-ky-con-newsletter | w3-us-patient-zero | 6 | 0 | 0% | join_not_on_page 6 |
| us-ndaa-milcon-design-add | w3-gates-wide | 6 | 5 | 83% | join_not_on_page 1 |
| us-state-forecast | w3-gates-wide | 6 | 5 | 83% | join_not_on_page 1 |
| w4sa-uk-srp-list-dfe-calloff | /home/ubuntu/work/prompthack-viran/hacka | 6 | 0 | 0% | tender record not fetched, title not found on it, or first publication outside the window 4, award decided before the signal date (decision date in the notice precedes the list); late publication of an older award is not a response 1, hand check 28 Nov 1 |
| borehole register (NADAG) -> fit-out call | w3-construction-ground | 5 | 5 | 100% | - |
| buyer-calendar: calendar_keusote | w3-finland-deep | 5 | 4 | 80% | join_not_on_page 1 |
| care-queues | proof_table.csv | 5 | 0 | 0% | join_not_on_page 4, no_signal_url 1 |
| condition_survey_or_indoor_air_repair_tender | w3-construction-moonshots | 5 | 4 | 80% | join_not_on_page 1 |
| de-bochum-ratsvorlage | w3-gates-wide | 5 | 4 | 80% | join_not_on_page 1 |
| de-bw-schulbau-2024 | w3-gates-wide | 5 | 4 | 80% | join_not_on_page 1 |
| de-rp-building-grant-release | w3-gates-wide | 5 | 5 | 100% | - |
| dk-kk-udbud | w3-gates-wide | 5 | 4 | 80% | join_not_on_page 1 |
| fi-grid-operator-press-release | w3-gates-wide | 5 | 3 | 60% | join_not_on_page 2 |
| fi-hsy-water-project-plan | w3-gates-wide | 5 | 5 | 100% | - |
| se-byggstart-forbered | w3-gates-wide | 5 | 5 | 100% | - |
| se-trafikplikt-buss | w3-gates-wide | 5 | 4 | 80% | join_not_on_page 1 |
| stack of traces, Finland (certificate) | w3-construction-ground | 5 | 4 | 80% | join_not_on_page 1 |
| stack of traces, Finland (satellite bare ground) | w3-construction-ground | 5 | 0 | 0% | join_not_on_page 5 |
| us-council-authorise-redondo | w3-us-patient-zero | 5 | 5 | 100% | - |
| us-nyc-concept-paper | w3-us-patient-zero | 5 | 4 | 80% | join_not_on_page 1 |
| us-tx-board-bond-election-order | w3-us-patient-zero | 5 | 1 | 20% | join_not_on_page 4 |
| w3-construction-money-fitout-designer | w3-construction-money | 5 | 5 | 100% | - |
| w3-construction-money-no-statsbygg-planning-grant | w3-construction-money | 5 | 5 | 100% | - |
| w3-construction-money-topping-out | w3-construction-money | 5 | 4 | 80% | join_not_on_page 1 |
| w4bs-iewb-ie-stage-ladder | ie_events.json | 5 | 0 | 0% | tender end not opened 5 |
| B2 court lifts last obstacle | w3-construction-moonshots | 4 | 2 | 50% | join_not_on_page 2 |
| D2 project domain name (whois.fi) | w3-construction-moonshots | 4 | 0 | 0% | no_signal_url 4 |
| E1 PFAS limit plus measurement | w3-construction-moonshots | 4 | 2 | 50% | join_not_on_page 2 |
| buyer-calendar: calendar_hyvaep | w3-finland-deep | 4 | 4 | 100% | - |
| buyer-calendar: plan_pirha | w3-finland-deep | 4 | 4 | 100% | - |
| de-bw-fire-grant-list | w3-gates-wide | 4 | 1 | 25% | join_not_on_page 3 |
| de-by-hospital-building-programme | w3-gates-wide | 4 | 1 | 25% | join_not_on_page 2, tender_quote_not_found 1 |
| demolition call naming the building (Doffin) -> fit-out call | w3-construction-ground | 4 | 2 | 50% | join_not_on_page 2 |
| energy_certificate_bad_class_existing_building | w3-construction-moonshots | 4 | 2 | 50% | join_not_on_page 2 |
| eu-eib-project-under-appraisal | w3-gates-wide | 4 | 1 | 25% | join_not_on_page 3 |
| fi-vn-energy-aid-commitment | w3-gates-wide | 4 | 1 | 25% | join_not_on_page 3 |
| nl-dmp-brief | w3-gates-wide | 4 | 3 | 75% | tender_quote_not_found 1 |
| no-state-budget-hospital-loan | w3-gates-wide | 4 | 2 | 50% | signal_quote_not_found 2 |
| noise_decision | w3-construction-moonshots | 4 | 3 | 75% | join_not_on_page 1 |
| project web domain registered by the public owner (.fi register) | w3-construction-ground | 4 | 0 | 0% | no_signal_url 4 |
| radiation-regulator | proof_table.csv | 4 | 2 | 50% | join_not_on_page 2 |
| register_age_clock | w3-construction-moonshots | 4 | 1 | 25% | join_not_on_page 3 |
| se-regsthlm-inriktning | w3-gates-wide | 4 | 4 | 100% | - |
| se-regsthlm-planering | w3-gates-wide | 4 | 4 | 100% | - |
| seismic_blast_cluster | w3-construction-moonshots | 4 | 0 | 0% | join_not_on_page 4 |
| sick_building_list | w3-construction-moonshots | 4 | 4 | 100% | - |
| us-council-authorise-napa | w3-us-patient-zero | 4 | 4 | 100% | - |
| use_ban | w3-construction-moonshots | 4 | 0 | 0% | join_not_on_page 4 |
| w4-law-deadlines | de/out/khzg_cohort.jsonl, pairs-de.csv | 4 | 0 | 0% | buyer of the TED call is in Daun (Rheinland-Pfalz), not the NRW operator of the same name 1, second name variant of the hospital in W4LD-DE-0047 (Klinik/Klinikum Seefeld) 1, the call buys storage units for an archive of care and treatment documentation, not one of the five digital services of § 19 Abs. 1 Nr. 2-6 KHSFV; the buyer is a group of several hospitals 1 |
| w4s-excl-es-clean-regional | sub-audit-spain/data/clean_pairs.json | 4 | 0 | 0% | not the first copy, or its date cannot be trusted 4 |
| w4sa-uk-raac-hospitals-raac-notice | /home/ubuntu/work/prompthack-viran/hacka | 4 | 0 | 0% | tender page not fetched or RAAC not found on it or date outside window 4 |
| E6 coal ban law | w3-construction-moonshots | 3 | 0 | 0% | join_not_on_page 3 |
| I3 municipal mail journal (eInnsyn): building + furniture or equipment | w3-construction-moonshots | 3 | 3 | 100% | - |
| dk-erhvervsstyrelsen-supported-projects-list | w3-gates-wide | 3 | 2 | 67% | signal_quote_not_found 1 |
| helsinki-street-area-permit | w3-construction-ground | 3 | 2 | 67% | join_not_on_page 1 |
| nl-acict-advies | w3-gates-wide | 3 | 2 | 67% | join_not_on_page 1 |
| nl-implementation-decisions-final | w3-gates-wide | 3 | 1 | 33% | signal_quote_not_found 2 |
| nl-state-route-decision | w3-gates-wide | 3 | 2 | 67% | join_not_on_page 1 |
| no-digdir-medfinansiering | w3-gates-wide | 3 | 0 | 0% | signal_quote_not_found 3 |
| no-einnsyn-forprosjekt | w3-gates-wide | 3 | 1 | 33% | join_not_on_page 2 |
| permit to build a new building (LT Infostatyba open data) | w3-construction-ground | 3 | 3 | 100% | - |
| recurrence | w4-near-miss.md | 3 | 0 | 0% | bundle removed after hand read at 22 3 |
| research-grant-or-donation: EU Horizon / ERC grant agreement (CORDIS) | w3-finland-deep | 3 | 3 | 100% | - |
| se-sthlm-utredning | w3-gates-wide | 3 | 3 | 100% | - |
| stack of traces, Finland (permit decision) | w3-construction-ground | 3 | 0 | 0% | join_not_on_page 3 |
| us-state-forecast-title | w3-us-patient-zero | 3 | 1 | 33% | join_not_on_page 2 |
| us-va-copn-activity-report | w3-us-patient-zero | 3 | 0 | 0% | join_not_on_page 3 |
| w3-construction-money-dk-quality-fund-payment-approval | w3-construction-money | 3 | 3 | 100% | - |
| w4sa-uk-raac-srp-route-dfe-calloff | /home/ubuntu/work/prompthack-viran/hacka | 3 | 0 | 0% | award decided before the signal date (decision date in the notice precedes the list); late publication of an older award is not a response 3 |
| E4 weight-restricted bridge list | w3-construction-moonshots | 2 | 2 | 100% | - |
| I4 other countries: Finnish hospital-owner meeting item naming a devic | w3-construction-moonshots | 2 | 1 | 50% | join_not_on_page 1 |
| ais_dredgers | w3-construction-moonshots | 2 | 0 | 0% | other 2 |
| aviation obstacle register (FAA Digital Obstacle File, new building re | w3-construction-ground | 2 | 0 | 0% | join_not_on_page 2 |
| clinical trial registration naming a machine class at the buyer's own  | w3-construction-moonshots | 2 | 0 | 0% | join_not_on_page 2 |
| de-by-hospital-cabinet-list | w3-gates-wide | 2 | 1 | 50% | join_not_on_page 1 |
| de-fba-motorway-screening | w3-gates-wide | 2 | 1 | 50% | signal_quote_not_found 1 |
| de-grid-plan-approval | w3-gates-wide | 2 | 1 | 50% | join_not_on_page 1 |
| de-he-fire-station-grant-release | w3-gates-wide | 2 | 0 | 0% | signal_quote_not_found 1, join_not_on_page 1 |
| design-stage energy label notice (EE building register) | w3-construction-ground | 2 | 2 | 100% | - |
| design-stage energy label notice in the national building register | w3-construction-ground | 2 | 2 | 100% | - |
| ground-investigation call naming the building (Doffin) | w3-construction-ground | 2 | 1 | 50% | join_not_on_page 1 |
| helsinki-noise-notification-before-works-call | w3-construction-ground | 2 | 2 | 100% | - |
| measured-md: EIB loan pipeline | proof_table.csv | 2 | 0 | 0% | no_signal_url 2 |
| measured-md: Finnish board decision | proof_table.csv | 2 | 0 | 0% | no_signal_url 2 |
| naming_contest_release | w3-construction-moonshots | 2 | 0 | 0% | join_not_on_page 2 |
| new public body in the company register -> its own first calls (same o | w3-construction-ground | 2 | 0 | 0% | other 2 |
| no-einnsyn-konsept | w3-gates-wide | 2 | 1 | 50% | join_not_on_page 1 |
| special architectural requirements for a new building (LT Infostatyba  | w3-construction-ground | 2 | 2 | 100% | - |
| stack of traces, Finland (opening date typed) | w3-construction-ground | 2 | 1 | 50% | join_not_on_page 1 |
| us-county-authorise-advertise | w3-us-patient-zero | 2 | 0 | 0% | other 2 |
| us-ed-forecast | w3-gates-wide | 2 | 2 | 100% | - |
| us-nc-con-exemption-or-decision | w3-us-patient-zero | 2 | 0 | 0% | join_not_on_page 2 |
| w3-all-sector: CONTRACT-END-DATE (forward check on Hilma) | w3-forward-all-sector | 2 | 2 | 100% | - |
| w3-all-sector: CYCLE-STATED-DURATION (forward check on Hilma) | w3-forward-all-sector | 2 | 2 | 100% | - |
| w3-construction-money-se-akademiska-hus-investment | w3-construction-money | 2 | 2 | 100% | - |
| w4-asset-age-sct-school-condition | sct_rows.json | 2 | 0 | 0% | school name not on page 2 |
| w4-permits-infra | w4-permits-infra | 2 | 0 | 0% | TED PDF not fetched or name not found 2 |
| w4-plans-world | /bulk2/runs/prompthack-viran/work/w4-pla | 2 | 0 | 0% | loose 2 |
| w4sa-uk-cif-list-school-works-call | /home/ubuntu/work/prompthack-viran/hacka | 2 | 0 | 0% | false join 2 |
| w4sa-uk-rsh-regulatory-notice-stock-survey | /home/ubuntu/work/prompthack-viran/hacka | 2 | 0 | 0% | false join 2 |
| D3 foundation gift for a building | w3-construction-moonshots | 1 | 0 | 0% | join_not_on_page 1 |
| E2 work-environment inspector order | w3-construction-moonshots | 1 | 0 | 0% | join_not_on_page 1 |
| archaeology decision register (RAA Uppdragsregistret, County Board dec | w3-construction-ground | 1 | 0 | 0% | join_not_on_page 1 |
| building permit in the national building register | w3-construction-ground | 1 | 1 | 100% | - |
| construction case opened in the building information system (LV BIS op | w3-construction-ground | 1 | 0 | 0% | other 1 |
| council-audio | proof_table.csv | 1 | 1 | 100% | - |
| de-fba-motorway-plan-approval | w3-gates-wide | 1 | 0 | 0% | signal_not_before_tender 1 |
| dk-kk-projektforslag | w3-gates-wide | 1 | 1 | 100% | - |
| family | source_file | 1 | 0 | 0% | reason 1 |
| frt-ted-bridge-direct-award | w4-forced-retender | 1 | 0 | 0% | signal phrase not found in TED PDF 1 |
| frt-ted-bridge-extension | w4-forced-retender | 1 | 0 | 0% | signal phrase not found in TED PDF 1 |
| helsinki demolition decision | w3-construction-moonshots | 1 | 1 | 100% | - |
| helsinki temporary-premises decision | w3-construction-moonshots | 1 | 1 | 100% | - |
| law that names hospitals losing round-the-clock emergency duty | w3-construction-moonshots | 1 | 1 | 100% | - |
| measured-md: Bridge extension in a modification notice | proof_table.csv | 1 | 0 | 0% | no_signal_url 1 |
| measured-md: Finnish board decision, cited in the dataset's own tender | proof_table.csv | 1 | 0 | 0% | no_signal_url 1 |
| measured-md: Finnish council decision | proof_table.csv | 1 | 0 | 0% | no_signal_url 1 |
| municipal_child_forecast_NO | w3-construction-moonshots | 1 | 0 | 0% | join_not_on_page 1 |
| nl-national-siting-plan-adopted | w3-gates-wide | 1 | 0 | 0% | tender_quote_not_found 1 |
| nl-state-draft-project-decision | w3-gates-wide | 1 | 1 | 100% | - |
| no-ks1-concept-review | w3-gates-wide | 1 | 0 | 0% | join_not_on_page 1 |
| permission-registers | proof_table.csv | 1 | 1 | 100% | - |
| research funding decision: flagship programme names the unit | w3-construction-moonshots | 1 | 0 | 0% | join_not_on_page 1 |
| satellite-construction | proof_table.csv | 1 | 1 | 100% | - |
| school_founded_on_paper | w3-construction-moonshots | 1 | 1 | 100% | - |
| se-sthlm-investering | w3-gates-wide | 1 | 1 | 100% | - |
| state-or-eu-project-money: eura2021_regional_council_funded_project_li | w3-finland-deep | 1 | 1 | 100% | - |
| us-fed-grant-number-quoted | w3-us-patient-zero | 1 | 1 | 100% | - |
| w3-all-sector: NO-WINNER-RELAUNCH (forward check on Hilma) | w3-forward-all-sector | 1 | 1 | 100% | - |
| w3-construction-money-elevator-order | w3-construction-money | 1 | 1 | 100% | - |
| w3-construction-money-financing-tender | w3-construction-money | 1 | 1 | 100% | - |
| w3-construction-money-municipal-guarantee | w3-construction-money | 1 | 1 | 100% | - |
| w4-asset-age-ie-school-stage | ie_obs.json | 1 | 0 | 0% | school name not found in notice ted 1 |

All rejections by reason: join_not_on_page 4443, other 3106, tender_quote_not_found 580, signal_quote_not_found 492, join_token_missing_on_signal 349, join_token_missing_on_tender 212, no_signal_url 164, signal_not_before_tender 141, signal_fetch_failed 90, tender_fetch_failed 63, hand read 28 Nov 41, bundle removed after hand read at 22 36, object is not a medical or laboratory object 23, read by eye 16, the tender detail carries another order plan number (none) 14, hand check 12, not the first copy, or its date cannot be trusted 11, same_document 9, cannot show the grant was public before the tender 9, not_attempted_time 8, sister purchase 7, signal date differs 7, wrong product 7, spurious signal 6, tender page not fetched, title object not found on it, or date outside window 6, tender end not opened 5, umbrella notice (framework or dynamic purchasing system for a class of works), not the planned job itself 4, false join 4, tender page not fetched or RAAC not found on it or date outside window 4, award decided before the signal date (decision date in the notice precedes the list); late publication of an older award is not a response 4, tender record not fetched, title not found on it, or first publication outside the window 4, personal_data 3, removed after hand read 3, no signal quote 3, not a new substance 3, signal phrase not found in TED PDF 2, signal quote or date not found on page 2, tender detail not fetched 2, school name not on page 2, TED PDF not fetched or name not found 2, loose 2, tender date differs live 2026-11-25 data 2026-11-16 2, removed after the check 2, buyer is a unit of a national ministry (prisons health), not a regional health service 2, signal date moved to the upload stamp of the document id (2026-02-13); the tender (2026-01-26) is not after it 1, signal date moved to the upload stamp of the document id (2023-06-29); the tender (2023-06-12) is not after it 1, signal date moved to the upload stamp of the document id (2023-01-31); the tender (2023-01-27) is not after it 1, the rule predicts a works or goods notice; the notice of this case is for non-consulting services (hotel management) 1, false match, bundle withdrawn 1, reason 1, duplicate 1, tender notice (2020-11-06) is not after the grant start date (2020-11-06) 1, tender notice (2021-10-14) is not after the grant start date (2021-12-01) 1, the tender detail carries another order plan number (R25DD20272236) 1, the tender detail carries another order plan number (R25DD20245831) 1, the tender detail carries another order plan number (R26DD20835101) 1, the tender detail carries another order plan number (R25DD20215427) 1, the tender detail carries another order plan number (R25DD20229999) 1, the tender detail carries another order plan number (R26DD20712625) 1, the tender detail carries another order plan number (R26DD20652438) 1, the tender detail carries another order plan number (R25DD20315881) 1, the tender detail carries another order plan number (R25DD20273655) 1, the tender detail carries another order plan number (R26DD20729980) 1, the tender detail carries another order plan number (R26DD20652324) 1, the tender detail carries another order plan number (R26DD20854009) 1, the tender detail carries another order plan number (R26DD20672577) 1, the tender detail carries another order plan number (R25DD20449195) 1, the tender detail carries another order plan number (R26DD20739954) 1, the tender detail carries another order plan number (R25DD20271584) 1, the tender detail carries another order plan number (R25DD20370126) 1, the tender detail carries another order plan number (R26DD20787372) 1, the tender detail carries another order plan number (R26DD20771977) 1, the tender detail carries another order plan number (R25DD20451576) 1, the tender detail carries another order plan number (R26DD20754212) 1, the tender detail carries another order plan number (R26DD20514209) 1, the tender detail carries another order plan number (R26DD20791236) 1, the tender detail carries another order plan number (R26DD20787308) 1, the tender detail carries another order plan number (R26DD20718324) 1, the tender detail carries another order plan number (R26DD20742036) 1, the tender detail carries another order plan number (R26DD20743232) 1, the tender detail carries another order plan number (R25DD20328781) 1, the tender detail carries another order plan number (R25DD20480665) 1, the tender detail carries another order plan number (R26DD20670122) 1, the tender detail carries another order plan number (R25DD20173102) 1, the tender detail carries another order plan number (R26DD20775515) 1, the tender detail carries another order plan number (R24DD10526176) 1, the tender detail carries another order plan number (R26DD20759387) 1, the tender detail carries another order plan number (R26DD20701704) 1, the tender detail carries another order plan number (R26DD20673580) 1, school name not found in notice ted 1, buyer of the TED call is in Daun (Rheinland-Pfalz), not the NRW operator of the same name 1, second name variant of the hospital in W4LD-DE-0047 (Klinik/Klinikum Seefeld) 1, the call buys storage units for an archive of care and treatment documentation, not one of the five digital services of § 19 Abs. 1 Nr. 2-6 KHSFV; the buyer is a group of several hospitals 1, the call is IT security (KHZG funding object 10), which the 2% deduction of § 5 Abs. 3h KHEntgG does not require; not the mandated thing for this rule 1, tender date differs live 2026-11-23 data 2026-10-29 1, tender page names a person 1, tender date differs 1, outcome changes at the corrected list date (was hit with CIG 91511274E5, now miss) 1, outcome changes at the corrected list date (was hit with CIG BD2234A888, now open) 1, outcome changes at the corrected list date (was hit with CIG 9141328E7E, now miss) 1, outcome changes under the clean rules (was open, now hit) 1, outcome changes at the corrected list date (was hit with CIG BD1CD09AB6, now open) 1, duplicate body 1, title match is a housing consultant for a regeneration scheme (Better Queensway), not a response to the grade 1, hand check 28 Nov 1.

## Signals with bundles made by this lane

| signal_id | valid | hits | misses | median lead (days) | countries | rule |
|---|---:|---:|---:|---:|---|---|
| gt-snip-project-title | 10826 | 10826 | 0 | 33 | GTM | If SEGEPLAN approves a public investment project in the SNIP register, expect a Guatecompras tender from the project's executing unit with the identical title that attaches a SNIP slip. |
| hu-supported-projects-ekr | 7118 | 7118 | 0 | 631 | HUN | If a project is in Hungary's register of supported EU projects with a project number, expect a national tender notice in the e-procurement system EKR that quotes the same project number. |
| hilma-cancelled-relaunch | 2320 | 2320 | 0 | 13 | FIN | If a Hilma tender is cancelled before award (result notice with no winner, award notice marked not awarded, or call re-published as cancelled), expect a new call from the same buyer (same business ID) |
| gt-snip-project-code | 2283 | 2283 | 0 | 33 | GTM | If SEGEPLAN approves a public investment project under a SNIP code, expect a Guatecompras tender tied to the same code (the SNIP slip attached to the tender is named with the code, or the register row |
| gr-diavgeia-inclusion-decision-kimdis | 1716 | 1716 | 0 | 230 | GRC | If a Greek inclusion decision with a 7-digit project code (MIS / Κωδικός ΟΠΣ) is posted on Diavgeia, expect a notice in the national register KIMDIS that carries the same code. |
| us-indot-stip-des-number | 1655 | 1655 | 0 | 553 | USA | If the Indiana DOT STIP project listing prints a DES number with construction-phase funds, expect a Notice to Highway Contractors listing the same DES number as Project Control No. (median 553 days la |
| doffin-cancelled-relaunch | 1469 | 1469 | 0 | 14 | NOR | If a Doffin notice says a tender was cancelled or closed without a contract, expect a new competition notice from the same buyer (same organisation number) under the same title within 365 days. |
| cz-dotaceeu-list-of-operations-vvz | 1257 | 1257 | 0 | 301 | CZE | If a project appears on the Czech monthly List of Operations with its registration number, expect a notice in the national procurement journal (VVZ) from the beneficiary that quotes the same registrat |
| bg-umis-list-of-operations | 1197 | 1197 | 0 | 261 | BGR | If a project is on the public UMIS list of operations 2021-27 with its project number, expect a tender of the beneficiary that quotes the same number. |
| ted-construction-chain-fit-out | 1001 | 1001 | 0 | 492 | DEU AUT CHE POL FRA CZE | If a buyer publishes its first works call for a building it names in the title, expect a later call from the same buyer whose title carries the same building name for the fit-out (furniture, equipment |
| gr-diavgeia-inclusion-decision-ted | 976 | 976 | 0 | 267 | GRC | If a Greek inclusion decision with a 7-digit project code (MIS / Κωδικός ΟΠΣ) is posted on Diavgeia, expect a TED tender that quotes the same code. |
| cz-dotaceeu-list-of-operations-nen | 930 | 930 | 0 | 405 | CZE | If a project appears on the Czech monthly List of Operations with its registration number, expect a procurement procedure in NEN from the beneficiary that quotes the same registration number. |
| us-sam-cancelled-relaunch | 924 | 924 | 0 | 28 | USA | If a SAM.gov notice says a federal solicitation is cancelled before award, expect a new solicitation from the same contracting office with nearly the same title (at least 60% of the title words) or qu |
| lt-esinvesticijos-project-number-cvpis | 858 | 858 | 0 | 234 | LTU | If a project is in Lithuania's EU-funds project register with a project number, expect a national notice in the central procurement portal (CVP IS) that quotes the same project number. |
| pl-funding-lists-project-number-bzp | 850 | 850 | 0 | 368 | POL | If a project is on a published Polish list of projects selected for funding with its project number, expect a national tender notice in BZP that quotes the same number. |
| fi-hankintakalenteri-row | 773 | 773 | 0 | 78 | FIN | When a buyer lists an object on its own tender calendar or procurement plan, expect a call for tenders from the same buyer (or the purchasing body acting for it) whose title names the same object by t |
| gr-diavgeia-pde-collective-decision-kimdis | 698 | 698 | 0 | 132 | GRC | If a new Public Investment Programme project code is listed in a collective decision posted on Diavgeia, expect a notice in the national register KIMDIS that carries the same code. |
| zm-zppa-annual-procurement-plan-line | 638 | 638 | 0 | 61 | ZMB | If an entity's published annual procurement plan holds a line with a reference number and a description, expect an e-GP tender of that entity that hangs on the same plan line and names the same object |
| us-fdot-stip-item-number | 601 | 601 | 0 | 487 | USA | If the FDOT statewide STIP workbook lists a work-programme item (financial project number) with construction funds, expect an FDOT letting that quotes the same financial project number. |
| ted-buyer-habit | 589 | 589 | 0 | 84 | FIN NOR PRT LTU DNK IRL | If a buyer published calls in the same 4-digit CPV class in each of the last two years, expect another call from that buyer in that class within 365 days. |
| hu-palyazat-project-number | 585 | 585 | 0 | 482 | HUN | If a project is in Hungary's register of supported EU projects with a project number, expect a TED tender that quotes the same project number. |
| us-contract-end-quoted | 581 | 581 | 0 | 1079 | USA | If a federal contract record on USAspending shows the end date of a running contract, expect a SAM.gov notice for the follow-on purchase that quotes the old contract number around that date (VA: media |
| w3-satellite-wide | 560 | 560 | 0 | 1313 | NOR DEU POL FIN DNK AUT | Sentinel-2 shows ground cleared inside an OpenStreetMap construction polygon (third bare scene in a row) -> a later tender names the building |
| us-caltrans-shopp-ea | 523 | 523 | 0 | 862 | USA | If the adopted California SHOPP prints a project with its district and 5-character EA, expect a Caltrans advertisement under contract number district-EA + '4' (median 862 days later). |
| lv-kpvis-project-number-iub | 467 | 467 | 0 | 170 | LVA | If a project is in Latvia's open EU-funds project list with a project number, expect a national notice of the Procurement Monitoring Bureau (IUB) that quotes the same project number. |
| us-ncdot-stip-number | 424 | 424 | 0 | 991 | USA | If the NCDOT STIP project list carries a STIP number with a construction row, expect a Central Letting file that quotes the same STIP number in its name or description (median 991 days later). |
| ted-prior-notices | 407 | 367 | 40 | 62 | LVA FIN POL ESP DNK MDA | If a buyer publishes a prior information notice, expect its call in the same CPV class (first 4 digits) within 365 days. |
| ted-pin-planned-date | 401 | 401 | 0 | 35 | LVA DEU FIN DNK NLD BEL | If a prior information notice states the planned publication date of the contract notice, expect the contract notice of that buyer for that object around that date. |
| bg-fni-signed-contracts | 397 | 397 | 0 | 694 | BGR | If the National Science Fund lists a signed contract with its UMIS number, expect TED tenders of that university quoting the same number. |
| us-moco-contract-expiration | 394 | 394 | 0 | 198 | USA | When the Montgomery County (Maryland) contract register shows a contract with an expiration date, expect a new county solicitation with the same title around that date. |
| eu-ftportal-grant-number | 392 | 392 | 0 | 303 | POL ROU HRV HUN SVK BGR | If a grant under a directly managed EU programme is signed and listed on the Funding & Tenders Portal with its 9-digit number, expect a TED tender from a beneficiary quoting the same number. |
| bg-umis-list-of-operations-eop | 381 | 381 | 0 | 214 | BGR | If a project is on the public UMIS list of operations 2021-27 with its project number, expect a national notice of the beneficiary in CAIS EOP that quotes the same number. |
| us-va-design-then-build | 374 | 374 | 0 | 890 | USA | If the Department of Veterans Affairs posts an architect-engineer design notice with a VA project number in the title, expect a construction notice with the same project number in the title (median 87 |
| market-consultation-notices | 372 | 321 | 40 | 98 | FIN NLD CZE NOR HUN HRV | If a buyer publishes a market consultation notice, expect its call in the same CPV group (first 3 digits) within 365 days. |
| us-il-univ-contract-end | 351 | 351 | 0 | 393 | USA | When an Illinois public university publishes an award or renewal notice that states the end date of a contract, expect a new Invitation for Bid or Request for Proposal of the same university with the  |
| cancelled-tenders-same-object | 333 | 304 | 29 | 26 | POL CZE DNK FIN ROU NOR | If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. |
| us-regents-project-number | 323 | 323 | 0 | 126 | USA | When a capital project number is first printed in a University System of Georgia Board of Regents agenda, expect a Georgia Procurement Registry event whose ID carries the same project number. |
| winners-curse-no-winner | 295 | 266 | 29 | 43 | POL FIN DNK BGR SWE LTU | If a TED result notice reports a lot with no winner, expect a new competition notice from the same buyer in the same CPV group (3 digits) with the same title start within 90 days. |
| bg-mrrb-approved-list | 286 | 286 | 0 | 546 | BGR | If a proposal is on the ministry's approved list with its UMIS proposal number, expect a TED tender from that municipality quoting the same number. |
| us-regents-capital-request | 278 | 278 | 0 | 338 | USA | When a project is listed in the yearly capital request of the University System of Georgia Board of Regents, expect a design or construction event for the same institution and project name on the Geor |
| se-trafikverket-inkopstidsplan | 276 | 276 | 0 | 186 | SWE | Trafikverket procurement plan -> tender: same buyer and the contract notice title is the plan line name (near-identical after normalisation; non-identical ones read by hand) |
| lt-esinvesticijos-project-number | 259 | 259 | 0 | 214 | LTU | If a project is in Lithuania's EU-funds project register with a project number, expect a TED tender that quotes the same project number. |
| it-cup-supplies | 254 | 202 | 52 | 76 | ITA | If a project code for a supplies project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP withi |
| it-cui-programme-lines | 251 | 199 | 52 | 133 | ITA | If a buyer publishes a programme line for medical or lab equipment worth EUR 140,000 or more, expect a tender lot (ANAC register, non-direct procedure, CPV 33 or 38) or TED contract notice quoting the |
| it-cup-services | 251 | 199 | 52 | 117 | ITA | If a project code for a services project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP withi |
| it-cup-works-design | 250 | 198 | 52 | 272 | ITA | If a project code for a works project of EUR 2.16m to 5.404m (design-services tender expected) appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract no |
| it-cup-works-large | 234 | 182 | 52 | 198 | ITA | If a project code for a works project of EUR 5,404,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within |
| contract-end-same-object-timing | 233 | 179 | 54 | 272 | POL ROU BGR CZE DEU HUN | If an award notice states the contract's end date and no renewal, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 6 months before and 2 months |
| hilma-design-notice-works | 225 | 225 | 0 | 424 | FIN | If a Finnish buyer publishes a design-stage notice (needs study, architect, engineering designers, project manager) for a building it names, expect the works call for the same building from the same b |
| uk-pipeline-notices-all | 219 | 161 | 40 | 139 | GBR | If a buyer publishes a pipeline notice, expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. |
| recurrence-bt95-next-tender-wording | 202 | 162 | 40 | 363 | POL BGR DEU HUN FRA FIN | If a buyer's notice states when the next call comes (BT-95), expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. |
| fi-vayla-procurement-programme | 189 | 189 | 0 | 81 | FIN | When a buyer lists an object on its own tender calendar or procurement plan, expect a call for tenders from the same buyer (or the purchasing body acting for it) whose title names the same object by t |
| ted-annual-two-in-a-row | 182 | 182 | 0 | 364 | POL FIN FRA PRT LTU SVK | If a buyer published a call with the same title in the same 4-digit CPV class a year earlier, expect the same call again about a year after the last one. |
| us-txdot-stip-csj | 181 | 181 | 0 | 423 | USA | If the TxDOT STIP highway project listing prints a control-section-job number (CSJ), expect a TxDOT letting of the same CSJ. |
| cl-bip-favourable-recommendation | 168 | 168 | 0 | 203 | CHL | If an investment project gets the favourable recommendation (RATE = RS) in Chile's Banco Integrado de Proyectos, expect a tender on Mercado Publico that quotes the same BIP code. |
| us-nyc-capital-plan-bid-milestone | 164 | 164 | 0 | 578 | USA | If the NYC Capital Commitment Plan milestone data gives a capital project a planned bid month, expect a City Record solicitation carrying the same project ID around that month. |
| ted-cycle-stated-duration | 154 | 154 | 0 | 472 | POL PRT LTU FRA ROU BGR | If a buyer's call states how long the contract runs, expect the same buyer's next call for the same object (same 4-digit CPV, same title) when that length has passed. |
| bg-mrrb-approved-list-eop | 151 | 151 | 0 | 502 | BGR | If a proposal is on the ministry's approved list with its UMIS proposal number, expect a national tender notice in CAIS EOP from that municipality quoting the same number. |
| council-meeting-spoken-tender | 150 | 150 | 0 | 82 | DNK GBR EST SWE FIN NOR | If a speaker in a council or board meeting webcast says that a named purchase will be put out to tender (or the meeting approves doing so), expect the tender notice of that buyer for that object after |
| de-by-gigabit-register | 150 | 150 | 0 | 527 | DEU | Bavarian broadband centre, funding progress register -> tender: rule: same Bavarian municipality (name + Bavarian code in buyer id) and operator-selection tender for the broadband network |
| fi-construction-chain-fit-out | 146 | 146 | 0 | 524 | FIN | If a Finnish buyer publishes a works call for a building it names, expect a call from the same buyer for furniture, equipment, IT or cleaning that names the same building within 36 months. |
| no-brreg-new-public-body | 139 | 139 | 0 | 661 | NOR | Signal: new public body in the entity register -> its own first calls (same organisation number). Expect a later tender joined by: exact shared identifier. |
| us-contract-end-successor | 131 | 131 | 0 | 238 | USA | If a VA contract with option years reaches its ultimate end date on USAspending, expect a SAM.gov notice from the same contracting office for the same service or product (similar description) between  |
| uk-pipeline-notices-medlab | 129 | 89 | 40 | 169 | GBR | If a buyer publishes a pipeline notice, expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. |
| us-tamus-board-project-number | 127 | 127 | 0 | 201 | USA | When a Texas A&M University System Board of Regents document first prints a capital project number, expect a solicitation on the Texas state bid board (ESBD) whose ID carries the same project number. |
| interreg-plua-selected-projects | 125 | 125 | 0 | 489 | POL UKR | If a project is on the Interreg programme's published list of selected projects with its project number, expect a tender from a partner quoting the same number. |
| fi-energy-certificate-permit-stage | 123 | 123 | 0 | 130 | FIN | Signal: energy_certificate_permit_stage. Expect a later tender joined by: same building name and municipality. |
| us-dhs-forecast-named-requirement | 118 | 118 | 0 | 192 | USA | If the Department of Homeland Security forecast of planned contracts lists a named requirement of one component, expect a SAM.gov notice of the same component whose title names the same requirement (m |
| contract-end-date | 116 | 116 | 0 | 350 | POL FIN BGR ROU FRA CZE | If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) between 12 months before and 3 months after that date. |
| us-madison-council-authorise-advertise | 108 | 108 | 0 | 29 | USA | When a City of Madison resolution approves plans and authorises the Board of Public Works to advertise a project, expect the advertisement for bids of the public works contract with the same project t |
| us-regents-authorise | 107 | 107 | 0 | 55 | USA | When the University System of Georgia Board of Regents authorises a project and prints its project number, expect a Georgia Procurement Registry event whose ID carries the same project number. |
| interreg-robg-selected-projects | 105 | 105 | 0 | 285 | BGR ROU | If a project is on the Interreg programme's published list of selected projects with its project number, expect a tender from a partner quoting the same number. |
| interreg-rohu-selected-projects | 105 | 105 | 0 | 482 | HUN ROU | If a project is on the Interreg programme's published list of selected projects with its project number, expect a tender from a partner quoting the same number. |
| pt-portugal2030-list-of-operations-dated-edition | 102 | 102 | 0 | 170 | PRT | Portugal 2030 list of approved operations -> tender: same buyer (tax number = TED buyer id) and the contract notice title names the funded operation itself or its specific site/object; every match rea |
| us-dhs-forecast-cutter-availability | 102 | 102 | 0 | 238 | USA | If the Department of Homeland Security forecast of planned contracts lists a Coast Guard cutter dry dock or dockside availability for a fiscal year, expect the Coast Guard solicitation for the same cu |
| se-sthlm-upphandling | 101 | 101 | 0 | 75 | SWE | City of Stockholm meeting records / trafiknamnden -> tender: same city group (City of Stockholm department or wholly owned company) and the tender title names the same project or object as the decisio |
| fi-hus-upcoming-tenders | 100 | 100 | 0 | 108 | FIN | When HUS lists a tender with its HUS number on its spreadsheet of upcoming tenders, expect the Hilma call that carries the same HUS number within 180 days. |
| ground-new-public-body-in-the-company-register-its | 98 | 98 | 0 | 473 | EST GBR | Signal: new public body in the company register -> its own first calls (same registry code). Expect a later tender joined by: exact shared identifier. |
| market-court-annulments-hilma | 97 | 97 | 0 | 107 | FIN | If the Market Court annuls a Finnish buyer's award, expect a new call for tenders from the same buyer for the same object within 365 days (lab rule: 240 days). |
| hilma-market-consultation-call | 95 | 95 | 0 | 93 | FIN | If a buyer publishes a prior information notice or a market consultation notice on Hilma, expect a call by the same buyer for the same object within 12 months. |
| hr-fondovieu-funding-decision | 95 | 95 | 0 | 146 | HRV | If a project is in a funding decision published on Croatia's EU-funds portal with its project reference, expect a TED tender from the beneficiary quoting the same reference. |
| us-madison-pw-register-contract-number | 94 | 94 | 0 | 129 | USA | When a contract number first shows in the City of Madison 'All Projects' register of public works contracts, expect the advertisement for bids of that contract. |
| us-nyc-capital-plan-new-project | 88 | 88 | 0 | 526 | USA | If a project ID appears for the first time in an edition of the NYC Capital Commitment Plan milestone data, expect a City Record solicitation whose title or PIN carries the same project ID. |
| orbit-phase | 86 | 86 | 0 | 502 | FIN NOR DNK EST | Works start seen from orbit over a named building plot (fixed rule on the Sentinel-1/Sentinel-2 time series) -> a later fit-out tender names the building |
| ground-building-permit-granted-ee-building-register | 85 | 85 | 0 | 426 | EST | Signal: building permit granted (EE building register). Expect a later tender joined by: notice text names the street address of the building (In-ADS geocoder gives the EHR code). |
| us-nyc-capital-plan-project-id | 85 | 85 | 0 | 1338 | USA | If the NYC Capital Commitment Plan lists a capital project ID, expect a City Record solicitation whose title or PIN carries the same project ID. |
| money-pl-medical-fund-emergency-dept | 80 | 80 | 0 | 254 | POL | Signal: w3-construction-money-pl-medical-fund-emergency-dept. Expect a later tender joined by: Tender is published by the hospital on ranking-list row 109 and its title names the emergency department  |
| us-sam-prenotice | 80 | 80 | 0 | 48 | USA | If a contracting office posts a Sources Sought, Presolicitation or Special Notice on SAM.gov, expect the Solicitation or Combined Synopsis/Solicitation with the same solicitation number (median 19 day |
| fi-state-budget-authorisation | 77 | 77 | 0 | 378 | FIN | State budget proposal, line 31.10.77 -> tender: Buyer is the transport infrastructure agency and the tender title names the project that the budget line authorises by name. |
| lv-kpvis-project-number | 76 | 76 | 0 | 212 | LVA | If a project is in Latvia's open EU-funds project list with a project number, expect a TED tender that quotes the same project number. |
| nl-rws-inkoopplanning | 76 | 76 | 0 | 210 | NLD | Inkoopplanning Rijkswaterstaat, edition 2023-12 -> tender: exact identifier: the Zaak ID (8-digit case number) printed in the plan line is in the title of the contract notice of the same buyer |
| us-tx-bond-election-named | 76 | 76 | 0 | 1148 | USA | When the voters of a Texas local government pass a bond election, expect solicitations of that government on the Texas state bid board (ESBD) whose title names the bond of that year. |
| de-bund-ebus-foerderliste | 74 | 74 | 0 | 125 | DEU | Federal transport ministry list of grant recipients, bus funding call 2025 -> tender: The tender buyer is the grant recipient named in the list and the tender is for buses with electric or hydrogen dr |
| ro-datagov-contracted-projects-smis-ted | 73 | 73 | 0 | 322 | ROU | If a project is on the ministry's published list of contracted projects with its SMIS code, expect a TED tender that quotes the same SMIS code. |
| fi-municipal-project-plan | 72 | 72 | 0 | 230 | FIN | Municipal or wellbeing-county decision system on cloudnc.fi -> tender: Same buyer (or its premises company) and the tender title names the building or street whose needs assessment or plan was approve |
| cz-dotaceeu-list-of-operations | 70 | 70 | 0 | 112 | CZE | If a project appears on the Czech monthly List of Operations with its registration number, expect a TED tender from the beneficiary that quotes the same registration number. |
| us-milcon-c1 | 69 | 69 | 0 | 336 | USA | If the Defense budget construction list (C-1) names a military construction project at an installation, expect a SAM.gov construction notice that names the same project at the same installation. |
| fi-okm-sports-facility-money | 68 | 68 | 0 | 272 | FIN | When a ministry list names a sports-facility project, expect the funded municipality to publish a tender whose title names that project within 24 months. |
| ground-building-start-notice-ee-building-register | 68 | 68 | 0 | 226 | EST | Signal: building-start notice (EE building register). Expect a later tender joined by: notice text names the street address of the building (In-ADS geocoder gives the EHR code). |
| bg-mlsp-funding-decisions | 66 | 66 | 0 | 314 | BGR | If a proposal is on the ministry's list of funding decisions with its UMIS number, expect a TED tender from that municipality quoting the same number. |
| fi-tuomi-tender-calendar | 66 | 66 | 0 | 116 | FIN | When a buyer lists an object on its own tender calendar or procurement plan, expect a call for tenders from the same buyer (or the purchasing body acting for it) whose title names the same object by t |
| hilma-design-notice-fitout | 64 | 64 | 0 | 726 | FIN | If a Finnish buyer publishes a design-stage notice for a building it names, expect the fit-out call (furniture, cleaning, AV and IT) that names the same building, a median of 21 months later. |
| interreg-rors-selected-projects | 64 | 64 | 0 | 294 | ROU SRB | If a project is on the Interreg programme's published list of selected projects with its project number, expect a tender from a partner quoting the same number. |
| hilma-contract-end-retender | 63 | 63 | 0 | 1427 | FIN | If a Hilma call states the contract's end date and its options, expect the same buyer's re-tender (same business ID, same 4-digit CPV, matching title) in the 12 months before the end with options. |
| sk-crz-recovery-plan-project | 63 | 63 | 0 | 385 | SVK | If a recovery-plan funding contract with a project number is published in Slovakia's Central Register of Contracts, expect a TED tender that quotes the same project number. |
| fi-helsinki-procurement-terms | 61 | 61 | 0 | 9 | FIN | Helsinki decision register -> tender: Exact identifier: the tender cites the Helsinki case number HEL-2022-006716 of the board decision. |
| us-tx-bond-project-list | 61 | 61 | 0 | 1133 | USA | When a Texas city has a voter-approved bond with a published project list, expect solicitations of that city on the Texas state bid board (ESBD) whose title names a project from the list. |
| nl-rvb-inkoopplanning | 56 | 56 | 0 | 307 | NLD | Inkoopplanning Rijksvastgoedbedrijf, edition October 2023 -> tender: exact identifier: the project number printed in the plan line is at the start of the title of the contract notice of the same buyer |
| interreg-romd-selected-projects | 54 | 54 | 0 | 368 | ROU MDA | If a project is on the Interreg programme's published list of selected projects with its project number, expect a tender from a partner quoting the same number. |
| sk-crz-recovery-plan-project-uvo | 54 | 54 | 0 | 299 | SVK | If a recovery-plan funding contract with a project number is published in Slovakia's Central Register of Contracts, expect a notice in the national procurement journal (Vestník, UVO) that quotes the s |
| de-bund-sjk-2022 | 53 | 53 | 0 | 507 | DEU | BMWSB project list SJK 2022 -> tender: Tender buyer is the listed grant recipient (the municipality, its utility or its agent) and the tender title or description names the same facility as the grant  |
| de-sachsen-anhalt-efre-jtf-list-dated-edition | 53 | 53 | 0 | 100 | DEU | Sachsen-Anhalt EFRE/JTF 2021-2027, Liste der Vorhaben -> tender: same buyer (normalised name) and the contract notice title names the funded operation itself or its specific site/object; every match r |
| w3-construction-eyes | 53 | 53 | 0 | 163 | FIN NLD DNK NOR | A public picture shows the building site at a construction stage -> a later tender names the building |
| fi-wellbeing-county-tender-plan | 50 | 50 | 0 | 218 | FIN | When a buyer lists an object on its own tender calendar or procurement plan, expect a call for tenders from the same buyer (or the purchasing body acting for it) whose title names the same object by t |
| it-opencup-cup-code | 50 | 50 | 0 | 252 | ITA | If a public investment project gets a CUP code in the OpenCUP register, expect a TED tender that quotes the same CUP. |
| us-dot-forecast-flh | 50 | 50 | 0 | 184 | USA | If the Department of Transportation procurement forecast lists a Federal Lands Highway project, expect a SAM.gov notice of the Federal Highway Administration whose title carries the same project code. |
| us-erate-contract-expiry | 50 | 50 | 0 | 293 | USA | When a school or library states in its E-Rate funding request (FCC Form 471) that the service contract ends with no extension left, expect a new FCC Form 470 (request for bids) from the same billed en |
| nl-raad-krediet | 49 | 49 | 0 | 154 | NLD | Council, provincial or water-board meeting document with a credit decision -> tender: Same public body (municipality, province or water board) and the same named project in the credit document title a |
| facility-pipeline-new-build-notices | 48 | 33 | 15 | 346 | DEU POL CZE ESP CHE SWE | If a buyer publishes a works or design notice for a new hospital, clinic or lab building, expect a competition notice from the same buyer for medical, lab or furnishing equipment that mentions the new |
| us-regents-authorise-name | 48 | 48 | 0 | 34 | USA | When the University System of Georgia Board of Regents authorises a named project, expect a Georgia Procurement Registry event of the same institution whose title names that project. |
| interreg-romd-selected-projects-seap | 47 | 47 | 0 | 355 | ROU | If a project is on the Interreg programme's published list of selected projects with its project number, expect a notice from a Romanian partner in the national system SEAP quoting the same number. |
| interreg-roua-selected-projects | 47 | 47 | 0 | 367 | ROU UKR | If a project is on the Interreg programme's published list of selected projects with its project number, expect a tender from a partner quoting the same number. |
| us-sandiego-board-authorise-advertise | 47 | 47 | 0 | 142 | USA | When the San Diego County Board of Supervisors takes up an item that authorises advertising a named project or procurement, expect a solicitation with the same name on the county's BuyNet portal. |
| interreg-ltpl-approved-projects | 46 | 46 | 0 | 324 | POL LTU | If a project is on the Interreg Lithuania-Poland list of approved projects with its project number, expect a TED tender from a partner quoting the same number. |
| us-ny-con-application-nyscr | 46 | 46 | 0 | 278 | USA | When a public hospital files a Certificate of Need application with the New York State Department of Health for a construction or equipment project, expect a tender of the same hospital for the same c |
| fi-hansel-joint-procurement-page | 45 | 45 | 0 | 167 | FIN | When a Hansel joint-procurement page is first seen in pre-study or preparation, expect Hansel's call for that framework within 365 days. |
| money-no-hospital-loan | 44 | 44 | 0 | 1465 | NOR | Signal: w3-construction-money-no-hospital-loan. Expect a later tender joined by: Tender title or description names the project that the budget document names; buyer is the health trust that owns it or |
| us-va-budget-year-project-list | 44 | 44 | 0 | 1034 | USA | If the Veterans Affairs budget submission (Volume 4) lists a construction project for a site, expect a SAM.gov notice from Veterans Affairs that names the same project at the same site. |
| de-eba-plan-approval | 43 | 43 | 0 | 179 | DEU | Eisenbahn-Bundesamt -> tender: DB works tender title names the same place and the same kind of structure as the EBA file name, line numbers not in conflict; read by hand |
| hilma-plan-entry | 43 | 43 | 0 | 139 | FIN | If a buyer publishes a planned procurement entry on Hilma, expect its call for the same object around the planned notice date. |
| hu-palyazat-project-number-ekr | 43 | 43 | 0 | 699 | HUN | If a project is in Hungary's register of supported EU projects with a project number, expect a national tender notice in EKR that quotes the same project number. |
| de-by-fire-vehicle-grant-release | 42 | 42 | 0 | 150 | DEU | Press release of the Regierung von Unterfranken -> tender: The buyer is the municipality named in the press release and the tender is for the vehicle type named in it; no tender of that type by that b |
| se-sthlm-genomforande | 42 | 42 | 0 | 152 | SWE | City of Stockholm meeting records / trafiknamnden -> tender: same city group (City of Stockholm department or wholly owned company) and the tender title names the same project or object as the decisio |
| fi-prh-project-company | 40 | 40 | 0 | 232 | FIN | Signal: w3-construction-money-project-company. Expect a later tender joined by: Exact identifier: the business ID of the newly registered building company is the buyer business ID on the notice.. |
| interreg-plsk-selected-projects | 39 | 39 | 0 | 479 | POL SVK | If a project is on the Interreg programme's published list of selected projects with its project number, expect a tender from a partner quoting the same number. |
| money-nib | 39 | 39 | 0 | 846 | FIN SWE | Signal: w3-construction-money-nib. Expect a later tender joined by: The buyer is the promoter the lender names (or its property company or legal successor) and the tender title names the building that |
| fi-senaatti-tender-calendar | 36 | 36 | 0 | 161 | FIN | When a buyer lists an object on its own tender calendar or procurement plan, expect a call for tenders from the same buyer (or the purchasing body acting for it) whose title names the same object by t |
| money-hse-capital-plan | 35 | 35 | 0 | 620 | IRL | Signal: w3-construction-money-hse-capital-plan. Expect a later tender joined by: Tender title names the same facility and project as the plan row with Capital Reference No. 11188A (hand-checked). |
| us-dhs-acquisition-forecast | 35 | 25 | 10 | 115 | USA | If DHS publishes a forecast record, expect a SAM.gov notice quoting that forecast number within 540 days. |
| us-nasa-forecast | 34 | 34 | 0 | 204 | USA | If the NASA acquisition forecast (spreadsheet) lists a planned purchase, expect a SAM.gov notice of the same department whose title repeats at least three quarters of the significant words of the fore |
| dk-anlaegslov | 33 | 33 | 0 | 388 | DNK | Folketinget open data -> tender: Tender title names the project that the construction act L 17 (2023-24) authorises (Udbygning af motorvej E20/E45 ved Kolding); buyer is the state builder named in the |
| fi-municipal-procurement-start | 33 | 33 | 0 | 28 | FIN | Municipal or wellbeing-county decision system on cloudnc.fi -> tender: Same buyer and the tender title names the object of the board decision to start the procurement. |
| fi-purchasing-company-calendar | 32 | 32 | 0 | 140 | FIN | When a buyer lists an object on its own tender calendar or procurement plan, expect a call for tenders from the same buyer (or the purchasing body acting for it) whose title names the same object by t |
| no-nadag-borehole | 32 | 32 | 0 | 230 | NOR | Signal: borehole register (NADAG ground investigation named after the building). Expect a later tender joined by: tender text names the building. |
| osm-construction-tag | 32 | 32 | 0 | 378 | FIN POL DEU DNK GBR AUT | Signal: OSM construction-tag edit (volunteer mapper). Expect a later tender joined by: tender text names the building. |
| dk-defence-acquisition-plan | 31 | 31 | 0 | 294 | DNK | FMI Anskaffelsesplan 2024 -> tender: rule: the agency's first contract notice whose title names the same purchase as the plan line (read by hand) |
| es-aei-equipment-grant-code | 31 | 31 | 0 | 232 | ESP | If an equipment grant with its EQC code is on the AEI's published resolution list, expect a TED tender from the grantee quoting the same code. |
| hilma-demolition-call-works | 31 | 31 | 0 | 162 | FIN | When a buyer tenders the demolition of a named school or day-care centre, expect a works call for the same building from the same buyer (median about 180 days later). |
| money-pl-medical-fund-strategic-projects | 31 | 31 | 0 | 344 | POL | Signal: w3-construction-money-pl-medical-fund-strategic-projects. Expect a later tender joined by: Tender title repeats the project title of ranking-list row 13 (hand-checked). |
| us-construction-chain-fit-out | 31 | 31 | 0 | 1150 | USA | If a SAM.gov notice shows the construction contract for a named new federal building, expect later SAM.gov notices of the owning agency for what goes inside (furniture, medical equipment, activation,  |
| hr-fondovieu-funding-decision-eojn | 30 | 30 | 0 | 78 | HRV | If a project is in a funding decision published on Croatia's EU-funds portal with its project reference, expect a notice in the national procurement portal EOJN RH that quotes the same reference. |
| money-no-statsbygg-start-grant | 30 | 30 | 0 | 855 | NOR | Signal: w3-construction-money-no-statsbygg-start-grant. Expect a later tender joined by: Tender title carries the Statsbygg project number and/or the building name that the budget announcement names;  |
| ted-project-series | 30 | 30 | 0 | 87 | BGR SVK CZE POL HRV FRA | If a buyer publishes a call under a project name, expect further calls from the same buyer carrying the same project name within 365 days. |
| dk-energinet-lup | 28 | 28 | 0 | 1222 | DNK | Energinet LUP 2022 appendix H project list -> tender: Project line in Energinet's published LUP project list (phase stated) -> first-per-procedure Energinet TED competition notice whose title or descr |
| ro-datagov-contracted-projects-smis-seap | 28 | 28 | 0 | 404 | ROU | If a project is on the ministry's published list of contracted projects with its SMIS code, expect a notice in the national system SEAP that quotes the same SMIS code. |
| eu-cinea-cef-selected-list | 27 | 27 | 0 | 489 | ESP HRV POL EST AUT HUN | If a project is on CINEA's list of selected CEF Transport projects with its project code, expect a TED tender from the beneficiary quoting the same code. |
| se-sthlm-inriktning | 27 | 27 | 0 | 205 | SWE | City of Stockholm meeting records / exploateringsnamnden -> tender: same city group (City of Stockholm department or wholly owned company) and the tender title names the same project or object as the  |
| interreg-roua-selected-projects-seap | 26 | 26 | 0 | 290 | ROU | If a project is on the Interreg programme's published list of selected projects with its project number, expect a notice from a Romanian partner in the national system SEAP quoting the same number. |
| us-madison-council-assessment-district | 26 | 26 | 0 | 134 | USA | When the City of Madison takes up a resolution on an assessment district for a street project, expect the advertisement for bids of the public works contract with the same project title. |
| ee-rtk-hankeplaan | 25 | 25 | 0 | 66 | EST | RTK central procurement plan 2026 -> tender: Buyer is RTK or the agency named in the plan row and the plan row title matches the TED notice title (word overlap, checked by eye). |
| fi-lapha-tender-calendar | 25 | 25 | 0 | 96 | FIN | When a buyer lists an object on its own tender calendar or procurement plan, expect a call for tenders from the same buyer (or the purchasing body acting for it) whose title names the same object by t |
| us-ny-con-application-cityrecord | 25 | 25 | 0 | 378 | USA | When a public hospital files a Certificate of Need application with the New York State Department of Health for a construction or equipment project, expect a tender of the same hospital for the same c |
| de-bund-sjk-2023 | 24 | 24 | 0 | 341 | DEU | BMWSB project list SJK 2023 -> tender: Tender buyer is the listed grant recipient (the municipality, its utility or its agent) and the tender title or description names the same facility as the grant  |
| money-bavaria-programme-list | 24 | 24 | 0 | 828 | DEU | Signal: w3-construction-money-bavaria-programme-list. Expect a later tender joined by: Tender text names the same hospital and the listed project token '2. bauabschnitt'. |
| fi-helsinki-project-plan | 23 | 23 | 0 | 210 | FIN | Helsinki decision register -> tender: Same buyer (City of Helsinki) and the tender title names the building whose project plan was approved. |
| money-bavaria-vorweg-list | 23 | 23 | 0 | 1066 | DEU | Signal: w3-construction-money-bavaria-vorweg-list. Expect a later tender joined by: Tender text names the same hospital and the listed project token 'Eltern-Kind-Zentrum'. |
| topping-out-release | 23 | 23 | 0 | 147 | FIN DNK | Signal: w3-construction-money-topping-out. Expect a later tender joined by: The contractor release dates the topping out of the named building; the later notice title or lot title names the same build |
| us-ttus-facilities-item | 23 | 23 | 0 | 203 | USA | When the Texas Tech University System Board of Regents takes up a named building project in its Facilities Committee, expect solicitations on the Texas state bid board (ESBD) that name the same buildi |
| de-he-fire-vehicle-grant-release | 22 | 22 | 0 | 216 | DEU | Press release of the Hessen interior ministry on the day it hands the municipality the grant decision -> tender: The buyer is the municipality named in the press release and the tender is for the vehi |
| doffin-demolition-call | 22 | 22 | 0 | 154 | NOR | Signal: demolition call naming the building (Doffin). Expect a later tender joined by: tender text names the building; same buyer. |
| de-thueringen-erdf-list-of-operations | 21 | 21 | 0 | 90 | DEU | If a project is on Thüringen's ERDF list of operations with its project number, expect a TED tender from the beneficiary quoting the same number. |
| eu-cef-transport-decision-fi | 21 | 21 | 0 | 1176 | FIN | When a Commission decision lists a Finnish CEF Transport action by number, expect tenders from the beneficiary that quote the same action number. |
| fi-vayla-investment-programme | 21 | 21 | 0 | 679 | FIN | Finnish Transport Infrastructure Agency -> tender: Road authority (Vayla or the regional ELY centre) as buyer and the tender title names the same road number and place as the project row of the invest |
| us-lease-prospectus-committee-resolution | 21 | 21 | 0 | 336 | USA | If a committee of Congress adopts a resolution approving a lease prospectus of the General Services Administration, expect the SAM.gov lease notice for the same agency space in the same town (the noti |
| fi-traficom-walkcycle-grant | 20 | 20 | 0 | 282 | FIN | Finnish Transport and Communications Agency -> tender: Same municipality as buyer and the works tender title contains the street or route name of the project in the Traficom grant list. |
| money-contractor-release | 20 | 20 | 0 | 530 | FIN | Signal: w3-construction-money-contractor-release. Expect a later tender joined by: Contractor names the building it will build in the release; the buyer of that building later publishes a notice whose |
| money-no-rhf-board-gate | 20 | 20 | 0 | 1034 | NOR | Signal: w3-construction-money-no-rhf-board-gate. Expect a later tender joined by: Tender title or description names the project that the budget document names; buyer is the health trust that owns it o |
| moon-b3-parliament-budget-motion | 20 | 20 | 0 | 370 | FIN | Signal: B3 parliament budget motion. Expect a later tender joined by: same road/object named in motion title and tender title (manual check). |
| pt-portugal2030-approved-operations-dr | 20 | 20 | 0 | 177 | PRT | If an operation is on a Portugal 2030 programme's list of approved operations with its operation code, expect a procedure notice in Diário da República from the beneficiary quoting the same code. |
| se-regsthlm-upphandling | 20 | 20 | 0 | 68 | SWE | Region Stockholm meeting archive -> tender: same region (Region Stockholm, org. no. 232100-0016, or its property company Locum AB) and the tender title names the same contract, project or building as  |
| br-transferegov-agreement-pncp | 19 | 19 | 0 | 774 | BRA | If a federal grant agreement (convenio / contrato de repasse) is published with its number, expect a tender from the grantee on the national portal PNCP that quotes the same agreement number. |
| fi-prh-fibre-coop | 19 | 19 | 0 | 191 | FIN | Signal: trade register: new fibre co-operative or network company. Expect a later tender joined by: same organisation (business ID of the buyer). |
| fi-water-permit | 19 | 19 | 0 | 202 | FIN | Permit information service of the Finnish permit authority -> tender: The tender buyer is the permit applicant and the tender title contains the facility or place name from the permit case title; matc |
| fi-business-finland-decision-cited | 18 | 18 | 0 | 334 | FIN | When research.fi shows a Business Finland funding decision for a named project, expect procurement notices from a funded organisation that cite the decision number or the funded project's name. |
| money-dk-quality-fund-final-commitment | 18 | 18 | 0 | 3384 | DNK | Signal: w3-construction-money-dk-quality-fund-final-commitment. Expect a later tender joined by: The notice text names the hospital project that the state commitment names; buyer is the region that ow |
| nl-waterboard-draft-plan | 18 | 18 | 0 | 164 | NLD | Waterschapsblad -> tender: Same water board, and the works tender title names the same project or place as the gazette plan notice; read by hand |
| ee-rkik-hankeplaan | 17 | 17 | 0 | 133 | EST | RKIK procurement plan web page -> tender: Same buyer (RKIK) and the plan row title equals or nearly equals the TED notice title; row had no procurement number yet when first seen. |
| fi-regional-council-funding-notice-dated | 17 | 17 | 0 | 441 | FIN | Meeting notice of the regional cooperation group -> tender: same buyer (normalised name) and the contract notice title names the funded project itself or its specific site/object; every match read by  |
| hel-noise-notification | 17 | 17 | 0 | 773 | FIN | Signal: noise_decision. Expect a later tender joined by: decision_address_is_site. |
| it-scp-purchase-programme-cui | 17 | 17 | 0 | 158 | ITA | If a planned purchase with its CUI code is in a buyer's published programme of purchases, expect a TED tender from the same buyer quoting the same CUI. |
| portal-lag-exhaust-pairs | 17 | 17 | 0 | 162 | NLD SWE | portal-lag-exhaust -> tender: same buyer and same object |
| ted-design-contest-to-works | 17 | 17 | 0 | 708 | FIN DNK NOR SWE | If a buyer publishes a design contest or design-stage notice for a building it names, expect the works call for the same building from the same buyer. |
| us-dot-forecast | 17 | 17 | 0 | 193 | USA | If the Department of Transportation procurement forecast lists a planned purchase, expect a SAM.gov notice of the same department whose title repeats at least three quarters of the significant words o |
| cz-device-commission | 16 | 12 | 4 | 126 | CZE | If the device commission publishes an opinion for a hospital and a device, expect a TED contract notice (CPV 33 or 38) from the same hospital naming the same device within 365 days of the upload. |
| medtech-planners-planning-notices | 16 | 16 | 0 | 510 | DEU DNK MLT | If a buyer tenders medical-technology or lab planning services for a building project, expect its equipment competition for that project. |
| money-stm-permit | 16 | 16 | 0 | 820 | FIN | Signal: w3-construction-money-stm-permit. Expect a later tender joined by: Same promoter; the ministry press release and the tender title both name the building.. |
| no-sykehusinnkjop-anskaffelsesplan-legemidler | 16 | 16 | 0 | 124 | NOR | Sykehusinnkjøp HF procurement plan for medicines -> tender: exact identifier: the tender number printed in the plan line starts the title of the contract notice of the same buyer; read by hand |
| ted-sibling-project-code | 16 | 16 | 0 | 61 | SVK POL | If a call quotes an EU-funds project code, expect further calls quoting the same project code within 365 days. |
| eu-cordis-grant-number | 15 | 15 | 0 | 111 | FRA ESP CZE NLD POL ROU | If an EU research grant is listed on CORDIS with its 9-digit grant agreement number, expect a TED tender from the host institution quoting the same number. |
| hilma-design-contest-works | 15 | 15 | 0 | 504 | FIN | If a Finnish buyer publishes a design contest for a named building, expect the works call for that building, a median of 16.5 months later. |
| moon-i4-other-countries-swedish-region-s-public-w | 15 | 15 | 0 | 45 | SWE | Signal: I4 other countries: Swedish region's public web diary, case titled 'Upphandling ...'. Expect a later tender joined by: same buyer + same object words in the diary case title and in the TED not |
| moon-research-infrastructure-funding-decision-res | 15 | 15 | 0 | 292 | FIN | Signal: research-infrastructure funding decision (Research Council of Finland, FIRI). Expect a later tender joined by: decision text says the grant buys a cryo-electron transmission microscope; same b |
| no-vegvesen-kontraktsliste | 15 | 15 | 0 | 163 | NOR | Statens vegvesen press release of 14 Jan 2025 listing the contracts to be announced in 2025 -> tender: name: same buyer and the contract notice title names the same road project as the list line; read |
| us-doe-forecast | 15 | 15 | 0 | 391 | USA | If the Department of Energy acquisition forecast (spreadsheet) lists a planned purchase, expect a SAM.gov notice of the same department whose title repeats at least three quarters of the significant w |
| eu-cef-transport-grant-list | 14 | 14 | 0 | 390 | EST FIN NLD | CINEA, list of projects selected for Connecting Europe Facility transport funding -> tender: The grant list names the beneficiary and the funded object, and the contract notice of that beneficiary (or |
| fi-traficom-walking-cycling-grant | 14 | 14 | 0 | 144 | FIN | When Traficom's list of funded walking and cycling projects names a project, expect the funded municipality to publish a tender whose title names that project within 24 months. |
| interreg-rohu-selected-projects-seap | 14 | 14 | 0 | 503 | ROU | If a project is on the Interreg programme's published list of selected projects with its project number, expect a notice from a Romanian partner in the national system SEAP quoting the same number. |
| money-eib | 14 | 14 | 0 | 2076 | IRL | Signal: w3-construction-money-eib. Expect a later tender joined by: The buyer is the promoter the lender names (or its property company or legal successor) and the tender title names the building that |
| moon-fire | 14 | 14 | 0 | 602 | FIN SWE NOR | Signal: fire. Expect a later tender joined by: same school name + city school property company; works. |
| pt-portugal2030-approved-operations | 14 | 14 | 0 | 184 | PRT | If an operation is on a Portugal 2030 programme's list of approved operations with its operation code, expect a TED tender from the beneficiary quoting the same code. |
| us-tx-board-design-agreement | 14 | 14 | 0 | 260 | USA | When a Texas school board approves a design services agreement for a named project, expect a later solicitation on the Texas state bid board (ESBD) whose title names the same project. |
| fi-ekhva-contract-register | 13 | 13 | 0 | 498 | FIN | If a wellbeing county's published contract register shows a contract's end date and option years, expect the county's new call for the same object before the contract ends. |
| interreg-husk-selected-projects | 13 | 13 | 0 | 379 | HUN SVK | If a project is on the Interreg programme's published list of selected projects with its project number, expect a tender from a partner quoting the same number. |
| money-munifin | 13 | 13 | 0 | 1117 | FIN | Signal: w3-construction-money-munifin. Expect a later tender joined by: The buyer is the promoter the lender names (or its property company or legal successor) and the tender title names the building  |
| no-ks2-quality-assurance | 13 | 13 | 0 | 471 | NOR | NTNU Concept programme, public list of external quality assurance reports of large Norwegian state projects -> tender: Tender title names the state project that the quality assurance report reviews, a |
| pl-kpo-feng-project-lists | 13 | 13 | 0 | 100 | POL | If a project is on a published Polish list of selected projects with its application number, expect a TED tender from the applicant quoting the same number. |
| se-byggstartsbeslut | 13 | 13 | 0 | 233 | SWE | Swedish Government decision on construction starts, list "får byggstartas" -> tender: Tender title names the investment object listed in the Government construction-start decision (Väg 50/70 Borlänge- |
| us-gaoa-lrf-list | 13 | 13 | 0 | 552 | USA | If the Interior budget lists a Legacy Restoration Fund project for a park or district, expect a SAM.gov notice that names at least three quarters of the significant words of the project title, in the  |
| us-ttus-capital-plan | 13 | 13 | 0 | 488 | USA | When a building project is listed in the Five-Year Capital Projects Plan of the Texas Tech University System, expect solicitations on the Texas state bid board (ESBD) that name the same building. |
| fi-market-court-annulment-late-call | 12 | 12 | 0 | 304 | FIN | If the Market Court annuls a Finnish buyer's award, expect a new call for tenders from the same buyer for the same object within 365 days (lab rule: 240 days). |
| interreg-rors-selected-projects-seap | 12 | 12 | 0 | 184 | ROU | If a project is on the Interreg programme's published list of selected projects with its project number, expect a notice from a Romanian partner in the national system SEAP quoting the same number. |
| no-rhf-board-concept-approval | 12 | 12 | 0 | 265 | NOR | Helse Sør-Øst RHF board, sak 134-2023 -> tender: The contract notice title names the same hospital building project that the regional health authority board approved. |
| us-federal-register-notice-of-intent | 12 | 12 | 0 | 588 | USA | If the Federal Register prints a notice of intent to prepare an environmental impact statement for a federal building project at a named site, expect a SAM.gov notice whose title names that site or pr |
| donor-funded-equipment-pairs | 11 | 11 | 0 | 501 | ESP PRT | donor-funded-equipment -> tender: same buyer and same object |
| fi-project-domain | 11 | 11 | 0 | 971 | FIN | Signal: w3-construction-money-project-domain. Expect a later tender joined by: The .fi domain named after the project is held by the buyer (or its property company / legal successor); the later notice |
| fi-vn-finance-committee-lease | 11 | 11 | 0 | 132 | FIN | Government Finance Committee -> tender: Senaatti-kiinteistöt (state landlord) tender names the same state building project as the lease approval of the Government Finance Committee. |
| foundation-stone-release | 11 | 11 | 0 | 466 | FIN | Signal: w3-construction-money-foundation-stone. Expect a later tender joined by: The contractor release dates the foundation stone of the named building; the later notice title or lot title names the  |
| ground-building-permit-authorisation-taken-into-acc | 11 | 11 | 0 | 699 | FRA | Signal: building permit, authorisation taken into account in the national permit file (FR Sitadel open data). Expect a later tender joined by: same legal entity (the notice carries a SIRET that starts |
| hilma-hospital-works-equipment | 11 | 11 | 0 | 480 | FIN | When the main works or alliance call for a named hospital project appears on Hilma, expect equipment calls that carry the project's name from the buyer or its property company, from about 7 months on. |
| money-ni-investment-programme | 11 | 11 | 0 | 271 | DEU | Signal: w3-construction-money-ni-investment-programme. Expect a later tender joined by: Tender text names the same hospital and the listed measure ('intensiveinheit'). |
| money-se-locum-board-early-gate | 11 | 11 | 0 | 1322 | SWE | Signal: w3-construction-money-se-locum-board-early-gate. Expect a later tender joined by: Same buyer (Locum AB, the hospital property company of Region Stockholm) and the tender title names the hospit |
| money-se-locum-board-implementation-decision | 11 | 11 | 0 | 350 | SWE | Signal: w3-construction-money-se-locum-board-implementation-decision. Expect a later tender joined by: Same buyer (Locum AB, the hospital property company of Region Stockholm) and the tender title nam |
| moon-d1-public-mail-journal-einnsyn | 11 | 11 | 0 | 295 | NOR | Signal: D1 public mail journal (eInnsyn). Expect a later tender joined by: same building + keyword brukerutstyr. |
| us-instrument-grant-univ-notice | 11 | 11 | 0 | 105 | USA | When a federal agency awards a university a grant to buy a named research instrument, expect a procurement notice of that university for the same instrument. |
| de-bund-klimaanpassung-2024 | 10 | 10 | 0 | 528 | DEU | BMWSB project list climate adaptation programme, round 2023 -> tender: Tender buyer is the listed grant recipient (the municipality, its utility or its agent) and the tender title or description names |
| dk-energinet-par4-committee | 10 | 10 | 0 | 398 | DNK | Folketinget KEF committee document -> tender: Project named in the Folketing committee document on Energinet's section 4 application or approval -> Energinet TED competition notice naming the same pro |
| fi-okm-sports-plan | 10 | 10 | 0 | 246 | FIN | Ministry of Education and Culture -> tender: Same municipality as buyer and the tender title names the facility listed in the OKM sports-facility financing plan (at least 75% of the distinctive projec |
| grant-registers-europe | 10 | 10 | 0 | 122 | IRL NLD NOR | grant-registers-europe -> tender: tender text names the signal |
| nl-waterboard-adopted-plan | 10 | 10 | 0 | 337 | NLD | Waterschapsblad -> tender: Same water board, and the works tender title names the same project or place as the gazette plan notice; read by hand |
| no-einnsyn-kostnadsramme | 10 | 10 | 0 | 114 | NOR | eInnsyn -> tender: same municipality or county (publisher of the meeting item equals the TED buyer or its own unit) and the tender title names the same project or object as the meeting item |
| sk-itms21-project-code | 10 | 10 | 0 | 146 | SVK | If a project is in Slovakia's ITMS21+ register with its code, expect a TED tender that quotes the same code. |
| us-ndaa-milcon-add | 10 | 10 | 0 | 210 | USA | If the defense authorization conference report funds a construction project that the budget request did not ask for, expect a SAM.gov notice that names the same project at the same installation. |
| us-usace-work-plan-construction | 10 | 10 | 0 | 232 | USA | If the Army Corps of Engineers construction work plan funds a named project, expect a SAM.gov notice of the Corps district that names the project. |
| cyber-shocks-attacked-bodies | 9 | 9 | 0 | 87 | DEU POL FRA | cyber-shocks -> tender: tender text names the signal |
| de-bund-sks-2026 | 9 | 9 | 0 | 71 | DEU | BMWSB project list SKS round 1 -> tender: Tender buyer is the listed grant recipient (the municipality, its utility or its agent) and the tender title or description names the same facility as the gra |
| de-eba-public-display | 9 | 9 | 0 | 433 | DEU | Eisenbahn-Bundesamt -> tender: DB works tender title names the same place and the same kind of structure as the EBA file name, line numbers not in conflict; read by hand |
| de-foerderkatalog-fkz | 9 | 9 | 0 | 564 | DEU | If a federally funded project is listed in the Förderkatalog with its funding code (FKZ), expect a TED tender from the grantee quoting the same code. |
| de-muenster-ratsvorlage | 9 | 9 | 0 | 185 | DEU | Stadt Münster council information system -> tender: Same buyer (City of Münster) and the same named building, school or service in the council paper title and the TED notice title; candidate found by  |
| fi-env-permit | 9 | 9 | 0 | 203 | FIN | Permit information service of the Finnish permit authority -> tender: The tender buyer is the permit applicant and the tender title contains the facility or place name from the permit case title; matc |
| fi-hsl-bus-round-start | 9 | 9 | 0 | 6 | FIN | Helsinki Regional Transport Authority board minutes -> tender: Exact identifier: the board decision and the tender carry the same bus tender round number. |
| fi-psr-fire-fund-grant | 9 | 9 | 0 | 123 | FIN | Fire Protection Fund -> tender: Same municipality as buyer and the works tender title names the fire station named in the grant row. |
| fi-road-rail-plan-approval | 9 | 9 | 0 | 97 | FIN | Väylävirasto notices list -> tender: Same road number or rail section and the same place names appear in the plan notice title and in the title of a later tender by Väylävirasto or an ELY centre; matc |
| interreg-robg-selected-projects-seap | 9 | 9 | 0 | 215 | ROU | If a project is on the Interreg programme's published list of selected projects with its project number, expect a notice from a Romanian partner in the national system SEAP quoting the same number. |
| money-state-lease-decision | 9 | 9 | 0 | 437 | FIN | Signal: w3-construction-money-state-lease-decision. Expect a later tender joined by: Same state building; the finance committee decision names the user agency and building and the tender title names t |
| no-storting-vegprop | 9 | 9 | 0 | 128 | NOR | Stortinget vote on Prop. 44 S -> tender: Tender title names the road project whose building and financing or cost frame the Storting approved in Prop. 44 S (2023-2024) (E134 Røldal-Seljestad). |
| ted-mirror-bt95-stated-year | 9 | 9 | 0 | 416 | BGR POL FRA | If a buyer's competition notice names a future year in its recurrence text (BT-95), expect a new competition notice from the same buyer with the same 4-digit CPV in that year. |
| de-by-fire-vehicle-grant-release-2021-22 | 8 | 8 | 0 | 247 | DEU | Press release of the Regierung von Unterfranken -> tender: The buyer is the municipality (or county) named in the press release and the tender is a fire-vehicle contract notice (product code 3414421x) |
| fi-research-council-decision-cited | 8 | 8 | 0 | 345 | FIN | When research.fi shows a Research Council of Finland funding decision for a named research-infrastructure project, expect procurement notices from a funded organisation that cite the decision number o |
| hilma-life-cycle-adviser-works | 8 | 8 | 0 | 203 | FIN | When a Finnish city tenders an adviser for a life-cycle project (elinkaarihanke), expect the life-cycle works call for the same building, a median of 6 months later. |
| interreg-bgtr-selected-projects | 8 | 8 | 0 | 146 | BGR | If a project is on the Interreg programme's published list of selected projects with its project number, expect a tender from a partner quoting the same number. |
| money-rcn-infrastruktur-no | 8 | 8 | 0 | 750 | NOR | Signal: w3-construction-money-rcn-infrastruktur-no. Expect a later tender joined by: host or partner organisation of the funded infrastructure and the Doffin notice names the infrastructure (FoodPilot |
| moon-i1-public-mail-journal-einnsyn-statsbygg-bru | 8 | 8 | 0 | 560 | NOR | Signal: I1 public mail journal (eInnsyn): Statsbygg 'brukerutstyr' line or folder. Expect a later tender joined by: same building named in journal line and in tender heading + word brukerutstyr (user  |
| moon-openstreetmap-construction-tag-on-a-named-pu | 8 | 8 | 0 | 400 | FIN | Signal: OpenStreetMap construction tag on a named public building site. Expect a later tender joined by: tender text names the building that the OSM construction object names. |
| se-regsthlm-genomforande | 8 | 8 | 0 | 162 | SWE | Region Stockholm meeting archive -> tender: same region (Region Stockholm, org. no. 232100-0016, or its property company Locum AB) and the tender title names the same contract, project or building as  |
| us-gsa-gateway-forecast | 8 | 8 | 0 | 96 | USA | If the GSA Acquisition Gateway forecast lists a planned purchase of an agency, expect a SAM.gov notice of the same department whose title carries at least 75% of the forecast title words. |
| de-by-krankenhausbau | 7 | 7 | 0 | 472 | DEU | Bavarian cabinet press release with project list -> tender: Tender buyer is the listed hospital (or its owner) and the tender title, lots or description name the same building project as the cabinet l |
| fi-new-school-record | 7 | 7 | 0 | 85 | FIN | Signal: new school record in the national education organisation register (created before the school opens) -> fit-out call that names the school. Expect a later tender joined by: tender text names th |
| ground-faa-obstruction-evaluation-filing-building-o | 7 | 7 | 0 | 470 | USA | Signal: FAA obstruction evaluation filing (building or crane, OE/AAA case). Expect a later tender joined by: tender text names the building. |
| hilma-temporary-premises-works | 7 | 7 | 0 | 431 | FIN | If a buyer tenders temporary premises for a named school, expect a major works or design tender for the same school (25% within two years). |
| money-borrowing-authority | 7 | 7 | 0 | 217 | FIN | Signal: w3-construction-money-borrowing-authority. Expect a later tender joined by: Same wellbeing county; the report attached to the Government decision and the tender title both name the building.. |
| money-bw-programme-list | 7 | 7 | 0 | 428 | DEU | Signal: w3-construction-money-bw-programme-list. Expect a later tender joined by: Tender text names the same hospital and the listed measure ('neubau'). |
| money-ceb | 7 | 7 | 0 | 720 | EST FIN | Signal: w3-construction-money-ceb. Expect a later tender joined by: The buyer is the promoter the lender names (or its property company or legal successor) and the tender title names the building that |
| moon-district-child-forecast | 7 | 7 | 0 | 1068 | FIN | Signal: district_child_forecast. Expect a later tender joined by: district-level link: forecast for the district -> new building tendered in that district (Laajasalo: +1,251). |
| moon-helsinki-noise-decision | 7 | 7 | 0 | 294 | FIN | Signal: helsinki noise decision. Expect a later tender joined by: building named in tender title. |
| no-brreg-new-subunit | 7 | 7 | 0 | 60 | NOR | Signal: new sub-unit (new school or care home) in the register of sub-units -> fit-out call that names the facility. Expect a later tender joined by: tender text names the building. |
| no-brreg-site-company | 7 | 7 | 0 | 520 | NOR | Signal: new municipal property company named after a site -> later call by the owner that names the site. Expect a later tender joined by: tender text names the building. |
| no-nve-grid-licence | 7 | 7 | 0 | 610 | NOR | NVE licence case 5083 -> tender: The contract notice title names the same line project (Klovning - Haugaland Næringspark) as the NVE licence case. |
| bg-electionsbg-new-umis-contracts | 6 | 6 | 0 | 48 | BGR | If a weekly snapshot commit lists a new UMIS contract with its project number, expect a TED tender from the beneficiary quoting the same number. |
| br-transferegov-agreement-licitacao | 6 | 6 | 0 | 218 | BRA | If a federal grant agreement (convenio) is published with its number, expect the grantee to publish a tender procedure recorded against the same agreement number in Transferegov. |
| de-bnetza-par21-docs-filed | 6 | 6 | 0 | 248 | DEU | Bundesnetzagentur, netzausbau.de -> tender: The contract notice title names the same line and the same approval section (PFA/Abschnitt) as the Bundesnetzagentur step. |
| dk-aktstykke | 6 | 6 | 0 | 451 | DNK | Folketinget open data -> tender: Tender title names the object that Finance Committee aktstykke nr. 95 (2022-23, 2. samling) approved (Renovering af Skoleskibet Danmark). |
| hilma-demolition-call-fitout | 6 | 6 | 0 | 464 | FIN | When a buyer tenders the demolition of a named school or day-care centre, expect fit-out calls for the same building after the works (median 556 days after the demolition call). |
| moon-flood-event-then-repair-tender | 6 | 6 | 0 | 108 | NOR | Signal: flood_event_then_repair_tender. Expect a later tender joined by: tender text names the event Hans and the damaged river, road or building. |
| moon-i5-forward-list-2026-einnsyn-statsbygg-k-cod | 6 | 6 | 0 | 54 | NOR | Signal: I5 forward list 2026 (eInnsyn): Statsbygg K-coded equipment purchase folder. Expect a later tender joined by: same K package code in folder title and tender heading. |
| us-ga-sales-tax-referendum-named | 6 | 6 | 0 | 215 | USA | When the voters of a Georgia county pass a special sales tax (SPLOST, TSPLOST, ESPLOST), expect tenders of that county whose title cites the tax programme. |
| us-state-forecast | 6 | 6 | 0 | 154 | USA | If the Department of State procurement forecast (spreadsheet) lists a planned purchase, expect a SAM.gov notice of the same department whose title repeats at least three quarters of the significant wo |
| de-plan-approval-application | 5 | 5 | 0 | 618 | DEU | Bundesnetzagentur, netzausbau.de -> tender: The contract notice title names the same line and the same approval section (PFA/Abschnitt) as the Bundesnetzagentur step. |
| de-rp-building-grant-release | 5 | 5 | 0 | 26 | DEU | Press release of the Rheinland-Pfalz interior ministry on a state grant decision for a named municipal building -> tender: The tender title names the same building as the press release and the buyer i |
| fi-hsy-water-project-plan | 5 | 5 | 0 | 147 | FIN | Helsinki Region Environmental Services board minutes -> tender: Same buyer (the regional water utility) and the tender title names the water or sewer project whose project plan the board approved. |
| fi-hva-investplan | 5 | 5 | 0 | 245 | FIN | Pirkanmaa wellbeing services county: investment plan 2025-2028, agenda item of the county council or board in the county decision system -> tender: Buyer in the county area, CPV 45 or 71, and the tend |
| ground-planning-application-names-the-device-room | 5 | 5 | 0 | 320 | GBR IRL | Signal: planning application names the device room. Expect a later tender joined by: tender text names the building. |
| hilma-fitout-designer-fitout | 5 | 5 | 0 | 664 | FIN | If a specialist fit-out designer (interior, kitchen, AV) is tendered for a named building, expect the fit-out call for that building (2 of 12 cases). |
| money-no-statsbygg-planning-grant | 5 | 5 | 0 | 106 | NOR | Signal: w3-construction-money-no-statsbygg-planning-grant. Expect a later tender joined by: Tender title carries the Statsbygg project number and/or the building name that the budget announcement name |
| moon-election-machine-elected-councillors-agree-o | 5 | 5 | 0 | 276 | FIN | Signal: election machine: elected councillors agree on a named building. Expect a later tender joined by: same named building, same municipality. |
| moon-national-health-technology-decision-nye-meto | 5 | 5 | 0 | 91 | NOR | Signal: national health technology decision (Nye metoder, Norway). Expect a later tender joined by: notice text cites the Beslutningsforum decision; intent notice = direct award to the one supplier. |
| moon-new-door-addresses-address-register-mirrored | 5 | 5 | 0 | 512 | DNK | Signal: new door addresses (address register mirrored in OpenStreetMap). Expect a later tender joined by: site_named_in_tender. |
| no-einnsyn-anskaffelse | 5 | 5 | 0 | 190 | NOR | eInnsyn -> tender: same municipality or county (publisher of the meeting item equals the TED buyer or its own unit) and the tender title names the same project or object as the meeting item |
| ro-adrse-health-programme-smis-ted | 5 | 5 | 0 | 144 | ROU | If a project is on the regional agency's published list of financed projects with its SMIS code, expect a TED tender that quotes the same SMIS code. |
| se-byggstart-forbered | 5 | 5 | 0 | 469 | SWE | Swedish Government decision on construction starts, list "får förberedas för byggstart" -> tender: Tender title names the investment object listed in the Government construction-start decision (Malmö  |
| us-council-authorise-redondo | 5 | 5 | 0 | 9 | USA | When a city council approves plans and authorises advertising a named public works job, expect the bid notice with the same job number. |
| us-ndaa-milcon-design-add | 5 | 5 | 0 | 923 | USA | If the defense authorization conference report adds design money for a construction project, expect a SAM.gov notice that names the same project at the same installation. |
| de-bochum-ratsvorlage | 4 | 4 | 0 | 258 | DEU | Stadt Bochum council information system -> tender: Same buyer (City of Bochum) and the same named site or facility in the council paper title and the TED notice title; candidate found by shared rare t |
| de-bw-schulbau-2024 | 4 | 4 | 0 | 152 | DEU | Baden-Wuerttemberg ministry of education press release with project tables -> tender: Tender buyer is the listed school authority and the tender title names the same school and measure as the grant ro |
| de-grid-public-display | 4 | 4 | 0 | 150 | DEU | Bundesnetzagentur -> tender: The tender title or a lot title names the same line and plan section as the Bundesnetzagentur section page; read by hand |
| dk-kk-udbud | 4 | 4 | 0 | 74 | DNK | City of Copenhagen meeting minutes -> tender: same city (Københavns Kommune, CVR 64942212) and the tender title names the same project or object as the agenda item |
| gr-kimdis-purchase-request | 4 | 4 | 0 | 6 | GRC | If a purchase request is registered in KIMDIS with its ADAM number, expect a TED tender from the same buyer that quotes the same request number. |
| ground-stack-of-traces-finland-certificate | 4 | 4 | 0 | 422 | FIN | Signal: stack of traces, Finland (certificate). Expect a later tender joined by: tender text names the building. |
| hilma-condition-survey-works | 4 | 4 | 0 | 1158 | FIN | If a buyer tenders a condition survey or an indoor-air repair for a named school, expect a major works or design tender for the same school (median 1,060 days later). |
| hta-coverage-pairs | 4 | 4 | 0 | 182 | ROU | hta-coverage -> tender: tender text names the signal |
| inhouse-loss-pairs | 4 | 4 | 0 | 148 | FIN | inhouse-loss -> tender: tender text names the signal |
| money-fi-government-finance-committee | 4 | 4 | 0 | 70 | FIN | Signal: w3-construction-money-fi-government-finance-committee. Expect a later tender joined by: Same state builder (Senate Properties, named in the government decision) and the tender title names the  |
| money-hospital-works-to-equipment | 4 | 4 | 0 | 766 | FIN | Signal: w3-construction-money-hospital-works-to-equipment. Expect a later tender joined by: both notices carry the hospital project's own name; buyer is the hospital owner, its property company or its |
| money-nnf-infra-dk | 4 | 4 | 0 | 143 | DNK | Signal: w3-construction-money-nnf-infra-dk. Expect a later tender joined by: same organisation and the TED notice says the purchase is paid by the funder's grant for this instrument. |
| moon-b4-b5-prison-capacity-plan-sweden | 4 | 4 | 0 | 446 | SWE | Signal: B4/B5 prison capacity plan (Sweden). Expect a later tender joined by: prison town named in agency decision = prison named in tender title. |
| moon-b4-government-programme-finland | 4 | 4 | 0 | 216 | FIN | Signal: B4 government programme (Finland). Expect a later tender joined by: project named in programme = project named in tender title. |
| moon-d6-supplier-reference-news-frame-order | 4 | 4 | 0 | 293 | FIN | Signal: D6 supplier reference news (frame order). Expect a later tender joined by: same building named in both. |
| moon-facility-design-document-then-tender | 4 | 4 | 0 | 1476 | NLD | Signal: facility_design_document_then_tender. Expect a later tender joined by: same named facility in the document and in the tender title. |
| moon-i2-radiation-regulator-journal-dsa-on-einnsy | 4 | 4 | 0 | 546 | NOR | Signal: I2 radiation regulator journal (DSA on eInnsyn): consent to build or fit out a shielded room. Expect a later tender joined by: same hospital or site + same machine type (regulator case 2018/10 |
| moon-sick-building-list | 4 | 4 | 0 | 1958 | FIN | Signal: sick_building_list. Expect a later tender joined by: same school on the list; replacement school works (prior notice). |
| se-regsthlm-inriktning | 4 | 4 | 0 | 434 | SWE | Region Stockholm meeting archive -> tender: same region (Region Stockholm, org. no. 232100-0016, or its property company Locum AB) and the tender title names the same contract, project or building as  |
| se-regsthlm-planering | 4 | 4 | 0 | 104 | SWE | Region Stockholm meeting archive -> tender: same region (Region Stockholm, org. no. 232100-0016, or its property company Locum AB) and the tender title names the same contract, project or building as  |
| se-trafikplikt-buss | 4 | 4 | 0 | 68 | SWE | Region Värmland, kollektivtrafiknämnden, decision on allmän trafikplikt -> tender: Same regional public transport authority; the committee decision names the bus traffic area (Busstrafik i Värmlands l |
| us-council-authorise-napa | 4 | 4 | 0 | 4 | USA | When a county board approves plans and authorises advertising a named road project, expect the bid notice of the same project. |
| us-nyc-concept-paper | 4 | 4 | 0 | 204 | USA | When a New York City agency publishes a concept paper for a planned programme, expect the request for proposals for the same programme. |
| de-by-opf-school-early-start-consent | 3 | 3 | 0 | 14 | DEU | Press release of the district government -> tender: The tender names the school building of the press release in its title or description; read by hand. |
| de-he-fire-grant-yearly-list | 3 | 3 | 0 | 69 | DEU | Hessen fire service portal: yearly list of fire-protection grants of 2024 -> tender: The buyer is the municipality (or county) in the list row and the tender is for the vehicle type in that row; no te |
| de-plan-approval-decision | 3 | 3 | 0 | 668 | DEU | Bundesnetzagentur, netzausbau.de -> tender: The contract notice title names the same line and the same approval section (PFA/Abschnitt) as the Bundesnetzagentur step. |
| eu-cordis-grant-agreement-fi | 3 | 3 | 0 | 339 | FIN | When CORDIS shows an EU grant agreement of a Finnish research organisation, expect procurement notices from that organisation that quote the grant agreement number. |
| fi-grid-operator-press-release | 3 | 3 | 0 | 135 | FIN | Fingrid press releases -> tender: The substation place name in the title of the Fingrid tender appears in the text of an earlier Fingrid press release about the same grid investment; match made by scr |
| fi-research-infra-grants | 3 | 3 | 0 | 366 | FIN | nordic-research-infra -> tender: tender text names the signal |
| ground-permit-to-build-a-new-building-lt-infostatyb | 3 | 3 | 0 | 534 | LTU | Signal: permit to build a new building (LT Infostatyba open data). Expect a later tender joined by: the permit lists the new buildings Pediatrijos korpusas P1 and P2 at the hospital campus; the tender |
| interreg-huhr-selected-projects | 3 | 3 | 0 | 59 | HUN HRV | If a project is on the Interreg programme's published list of selected projects with its project number, expect a tender from a partner quoting the same number. |
| money-dk-quality-fund-payment-approval | 3 | 3 | 0 | 610 | DNK | Signal: w3-construction-money-dk-quality-fund-payment-approval. Expect a later tender joined by: The notice text names the hospital project that the state commitment names; buyer is the region that ow |
| money-ufm-pool-dk | 3 | 3 | 0 | 1386 | DNK | Signal: w3-construction-money-ufm-pool-dk. Expect a later tender joined by: same organisation (or named partner) and the TED notice names the funded infrastructure. |
| moon-i3-municipal-mail-journal-einnsyn-building-f | 3 | 3 | 0 | 117 | NOR | Signal: I3 municipal mail journal (eInnsyn): building + furniture or equipment folder. Expect a later tender joined by: same school named in folder title and tender heading + word inventar. |
| nl-dmp-brief | 3 | 3 | 0 | 257 | NLD | Letter to parliament, dossier 27830 -> tender: Same buyer (Ministry of Defence) and the TED notice names the project or system described in the letter to parliament. |
| nordic-device-plans | 3 | 3 | 0 | 336 | SWE | nordic-device-plans -> tender: same buyer and same object |
| se-sthlm-utredning | 3 | 3 | 0 | 237 | SWE | City of Stockholm meeting records / fastighetsnamnden -> tender: same city group (City of Stockholm department or wholly owned company) and the tender title names the same project or object as the dec |
| ted-design-contest-to-fitout | 3 | 3 | 0 | 1431 | NOR DNK | If a buyer publishes a design contest or works notice for a building it names, expect the fit-out or equipment call naming the same building from the same buyer. |
| ted-maintenance-end | 3 | 3 | 0 | 97 | POL IRL DEU | If a maintenance contract notice for a named device states its end, expect the buyer's call for the replacement or the next maintenance contract. |
| us-federal-register-record-of-decision | 3 | 3 | 0 | 420 | USA | If the Federal Register prints a record of decision of an environmental review for a federal building project at a named site, expect a SAM.gov notice whose title names that site or programme (at leas |
| de-bnetza-hydrogen-core-network-approval | 2 | 2 | 0 | 396 | DEU | Bundesnetzagentur approval of the hydrogen core network, measure KLN023-01 -> tender: The notice title names the line Peine-Hallendorf, which is approved measure KLN023-01 of the same operator. |
| dk-erhvervsstyrelsen-supported-projects-list | 2 | 2 | 0 | 276 | DNK | Erhvervsstyrelsen -> tender: same buyer (CVR number = TED buyer id) and the contract notice title names the funded operation itself; every match read by hand |
| dk-itraad-status | 2 | 2 | 0 | 356 | DNK | Statens It-råd half-yearly status report -> tender: Project first listed in the Statens It-raad status report -> TED competition notice by the same authority naming the same system or programme in the |
| fi-energy-certificate-bad-class | 2 | 2 | 0 | 557 | FIN | Signal: energy_certificate_bad_class_existing_building. Expect a later tender joined by: same building name and municipality. |
| fi-road-rail-plan-display | 2 | 2 | 0 | 218 | FIN | Väylävirasto notices list -> tender: Same road number or rail section and the same place names appear in the plan notice title and in the title of a later tender by Väylävirasto or an ELY centre; matc |
| germany-hospital-plans | 2 | 2 | 0 | 731 | DEU AUT | germany-hospital-plans -> tender: same buyer and same object |
| ground-design-stage-energy-label-notice-ee-building | 2 | 2 | 0 | 257 | EST | Signal: design-stage energy label notice (EE building register). Expect a later tender joined by: notice text names the street address of the building (In-ADS geocoder gives the EHR code). |
| ground-design-stage-energy-label-notice-in-the-nati | 2 | 2 | 0 | 508 | EST | Signal: design-stage energy label notice in the national building register. Expect a later tender joined by: school name in the tender title; register record at the same address carries the school nam |
| ground-special-architectural-requirements-for-a-new | 2 | 2 | 0 | 749 | LTU | Signal: special architectural requirements for a new building (LT Infostatyba open data). Expect a later tender joined by: the requirements document lists the new buildings Pediatrijos korpusas P1 and |
| ground-stack-of-traces-finland-map-edit | 2 | 2 | 0 | 372 | FIN | Signal: stack of traces, Finland (map edit). Expect a later tender joined by: tender text names the building. |
| hel-street-area-permit | 2 | 2 | 0 | 510 | FIN | Signal: helsinki-street-area-permit. Expect a later tender joined by: tender text names the building. |
| money-design-notice | 2 | 2 | 0 | 734 | FIN | Signal: w3-construction-money-design-notice. Expect a later tender joined by: both notices carry the hospital project's own name; buyer is the hospital owner, its property company or its purchasing un |
| money-se-akademiska-hus-investment | 2 | 2 | 0 | 882 | SWE | Signal: w3-construction-money-se-akademiska-hus-investment. Expect a later tender joined by: Same buyer (Akademiska Hus) and the tender title names the building that the investment announcement names. |
| moon-b2-court-lifts-last-obstacle | 2 | 2 | 0 | 792 | FIN | Signal: B2 court lifts last obstacle. Expect a later tender joined by: bridge named in city news = bridge named in tender title. |
| moon-d5-event-award-venue-needed | 2 | 2 | 0 | 203 | NOR | Signal: D5 event award (venue needed). Expect a later tender joined by: same event named in tender title. |
| moon-e1-pfas-limit-plus-measurement | 2 | 2 | 0 | 612 | SWE | Signal: E1 PFAS limit plus measurement. Expect a later tender joined by: town named on the list = town in tender title; title names PFAS treatment. |
| moon-e4-weight-restricted-bridge-list | 2 | 2 | 0 | 2805 | FIN | Signal: E4 weight-restricted bridge list. Expect a later tender joined by: bridge on the list = bridge named in tender title; notice text says the weight-restricted wooden bridge is demolished and rep |
| nl-acict-advies | 2 | 2 | 0 | 73 | NLD | Adviescollege ICT-toetsing, published advice on a state ICT project -> tender: Same ministry or agency and the tender title names the project the advice is about. |
| nl-state-route-decision | 2 | 2 | 0 | 144 | NLD | Staatscourant -> tender: Same rail project by name (PHS Nijmegen) in the gazette route decision and in the works tender title; read by hand |
| no-state-budget-hospital-loan | 2 | 2 | 0 | 232 | NOR | Helse Sør-Øst RHF news item on the 2026 state budget proposal -> tender: The contract notice title names the same hospital building project that was promised a state investment loan. |
| radiation-regulator-pairs | 2 | 2 | 0 | 340 | FRA | radiation-regulator -> tender: inferred |
| spec-prediction | 2 | 2 | 0 | 594 | FIN | spec-prediction -> tender: same buyer and same object |
| stock-releases-pairs | 2 | 2 | 0 | 442 | FIN | stock-releases -> tender: same buyer and same object |
| us-ed-forecast | 2 | 2 | 0 | 111 | USA | If the Department of Education contract forecast (spreadsheet) lists a planned purchase, expect a SAM.gov notice of the same department whose title repeats at least three quarters of the significant w |
| us-va-copn-letter-of-intent | 2 | 2 | 0 | 467 | USA | When a public hospital files a letter of intent for a Certificate of Public Need in Virginia, expect a tender of that hospital for the same unit or machine. |
| calendar-and-events | 1 | 1 | 0 | 97 | ISL | calendar-and-events -> tender: tender text names the signal |
| citation-census-pairs | 1 | 1 | 0 | 297 | ESP | citation-census -> tender: tender text names the signal |
| de-bw-fire-grant-list | 1 | 1 | 0 | 130 | DEU | Regierungspräsidium Karlsruhe press release of 30 June 2023 on the fire service grants of 2023, annex 2: projects funded directly by the dis -> tender: The buyer is the city or county in the list row  |
| de-by-hospital-building-programme | 1 | 1 | 0 | 205 | DEU | Bavarian official gazette -> tender: Tender title names the hospital and the building phase that the list admits; the buyer is the operator of that hospital; read by hand. |
| de-by-hospital-cabinet-list | 1 | 1 | 0 | 184 | DEU | Bavarian health ministry press release on the cabinet decision of 16 July 2024 that admits new hospital building projects to the yearly hosp -> tender: Tender title names the hospital and the building |
| de-fba-motorway-screening | 1 | 1 | 0 | 339 | DEU | Fernstrassen-Bundesamt, published notice of the screening finding -> tender: Same motorway bridge by name in the notice of the federal motorway office and in the works tender title; read by hand |
| de-grid-plan-approval | 1 | 1 | 0 | 719 | DEU | Bundesnetzagentur -> tender: The tender title or a lot title names the same line and plan section as the Bundesnetzagentur section page; read by hand |
| de-th-planned-fire-vehicle-list | 1 | 1 | 0 | 272 | DEU | Table of planned fire-vehicle tenders -> tender: The tender is from the body named in the list row (for the state: its central procurement office at the state police directorate) and its title names t |
| dk-kk-projektforslag | 1 | 1 | 0 | 318 | DNK | City of Copenhagen meeting minutes -> tender: same city (Københavns Kommune, CVR 64942212) and the tender title names the same project or object as the agenda item |
| doffin-ground-investigation-call | 1 | 1 | 0 | 288 | NOR | Signal: ground-investigation call naming the building (Doffin). Expect a later tender joined by: tender text names the building; same buyer. |
| eu-eib-project-under-appraisal | 1 | 1 | 0 | 161 | SWE | European Investment Bank, project list -> tender: The lender page names the Skandiaporten quay deepening and the contract notice of the same port company is titled Skandiaporten, dredging at the quay. |
| fi-county-investment-plans | 1 | 1 | 0 | 472 | FIN | fi-device-investments -> tender: same buyer and same object |
| fi-donation-news | 1 | 1 | 0 | 151 | FIN | When a donation for named research equipment is announced, expect the receiving university's tender for that equipment. |
| fi-eu-regional-grant-announcement | 1 | 1 | 0 | 110 | FIN | When an EU regional-fund grant for a named investment project is announced, expect the beneficiary's tender that names the project or its code within 24 months. |
| fi-vn-energy-aid-commitment | 1 | 1 | 0 | 672 | FIN | Government Finance Committee -> tender: Same utility as buyer and the tender names the plant that the aid memo attached to the Finance Committee decision names. |
| ground-building-permit-in-the-national-building-reg | 1 | 1 | 0 | 613 | EST | Signal: building permit in the national building register. Expect a later tender joined by: school name in the tender title; register record at the same address carries the school name. |
| ground-stack-of-traces-finland-opening-date-typed | 1 | 1 | 0 | 109 | FIN | Signal: stack of traces, Finland (opening date typed). Expect a later tender joined by: tender text names the building. |
| hilma-financing-tender-works | 1 | 1 | 0 | 66 | FIN | If a buyer tenders the financing or real-estate leasing of a named building, expect the works call for that building (one case). |
| interreg-bgmk-selected-projects | 1 | 1 | 0 | 121 | BGR | If a project is on the Interreg programme's published list of selected projects with its project number, expect a tender from a partner quoting the same number. |
| meetings-fi-spoken-tender-plans | 1 | 1 | 0 | 95 | FIN | If a Finnish council meeting hears that an object will be put out to tender, expect a competition notice from the same body whose title or description contains a keyword stem of that object within 365 |
| money-elevator-order | 1 | 1 | 0 | 632 | DNK | Signal: w3-construction-money-elevator-order. Expect a later tender joined by: Elevator maker names the hospital it will equip; the buyer later publishes a TED notice whose full text contains the hosp |
| money-municipal-guarantee | 1 | 1 | 0 | 78 | FIN | Signal: w3-construction-money-municipal-guarantee. Expect a later tender joined by: Same owner company and building name in the guarantee decision and in the tender title.. |
| moon-helsinki-demolition-decision | 1 | 1 | 0 | 169 | FIN | Signal: helsinki demolition decision. Expect a later tender joined by: building named in decision subject and tender title. |
| moon-helsinki-temporary-premises-decision | 1 | 1 | 0 | 545 | FIN | Signal: helsinki temporary-premises decision. Expect a later tender joined by: building named in decision subject and tender title. |
| moon-i4-other-countries-finnish-hospital-owner-me | 1 | 1 | 0 | 174 | FIN | Signal: I4 other countries: Finnish hospital-owner meeting item naming a device purchase (Dynasty). Expect a later tender joined by: same buyer + same device (digital pathology scanners) in the board  |
| moon-law-that-names-hospitals-losing-round-the-cl | 1 | 1 | 0 | 239 | FIN | Signal: law that names hospitals losing round-the-clock emergency duty. Expect a later tender joined by: same hospital, named in the bill; contract period in the notice starts 1 Oct 2025, the day the  |
| moon-register-age-clock | 1 | 1 | 0 | 891 | FIN | Signal: register_age_clock. Expect a later tender joined by: same hall + same buyer; rule: 20-29 years since last major work. |
| moon-school-founded-on-paper | 1 | 1 | 0 | 865 | FIN | Signal: school_founded_on_paper. Expect a later tender joined by: same school: the decision names it, the tender builds it. |
| nl-implementation-decisions-final | 1 | 1 | 0 | 509 | NLD | Ministry project page at energietransitie.nl: final decisions for Net op zee Nederwiek 2 announced by the minister -> tender: The contract notice title names the same offshore grid connection (Nederwi |
| nl-state-draft-project-decision | 1 | 1 | 0 | 7 | NLD | Staatscourant -> tender: The tender description lists the same four sites (Hel- en Zuilespolder, Gors en Aanwas, Wantij, Avelingen) as the draft project decision; read by hand |
| no-einnsyn-forprosjekt | 1 | 1 | 0 | 232 | NOR | eInnsyn -> tender: same municipality or county (publisher of the meeting item equals the TED buyer or its own unit) and the tender title names the same project or object as the meeting item |
| no-einnsyn-konsept | 1 | 1 | 0 | 129 | NOR | eInnsyn -> tender: same municipality or county (publisher of the meeting item equals the TED buyer or its own unit) and the tender title names the same project or object as the meeting item |
| satellite-groundworks-hospitals | 1 | 1 | 0 | 839 | FIN | If Sentinel-2 shows groundworks starting on a hospital plot, expect the owner's competition notices for imaging equipment (CPV 3311) 730 to 1,100 days later. |
| se-sthlm-investering | 1 | 1 | 0 | 90 | SWE | City of Stockholm meeting records / stockholms-hamn-ab -> tender: same city group (City of Stockholm department or wholly owned company) and the tender title names the same project or object as the de |
| us-fed-grant-number-quoted | 1 | 1 | 0 | 697 | USA | When a federal grant for a building project is awarded to a public body, expect a tender of that body that quotes the grant number. |
| us-tx-board-bond-election-order | 1 | 1 | 0 | 8 | USA | When a Texas school board orders a bond election, expect solicitations on the Texas state bid board (ESBD) whose title names that bond programme. |

## The five headline cases of the stage site (checked again 00:30 UTC, 29 Nov)

| case | bundle | strict test | signal date | tender date | lead | weak point |
|---|---|---|---|---|---|---|
| Leverano (Italian project code) | it-cup-supplies/C1190 | passes | 2026-02-20 (estimated: page generated 12 Feb 2026 + 8 days) | 2026-10-09 | 231 d | the date is not the day the page went public; the tender is furniture and supplies |
| Czech device commission opinion | cz-device-commission/C1123 | passes, date weak | 2024-04-05 (from the upload time coded in the file name) | 2024-07-01 | 87 d | first Internet Archive capture is 2024-10-12, after the tender; the live site did not answer |
| Council sentence (Pirkanmaa, Finland) | meetings-fi-spoken-tender-plans/C0099 | passes | 2025-11-03 | 2026-02-06 | 95 d | caption track says "uusi tarjouspyyntö", the stage text "uus"; 40 s audio clip saved |
| No-winner relaunch (Tarnobrzeg hospital) | none | **FAILS** | | | | TED 610431-2026 lots without a winner: VNG set, two gynaecological chairs. TED 672644-2026 is another procedure with 9 other lots. Same buyer and general title only; no later call for the failed lots found. Logged as other:same_title_but_different_lots |
| Assi hospital (satellite) | satellite-groundworks-hospitals/C0808 | passes as a place match only | 2021-08-13 (scene date, estimated) | 2023-11-30 | 839 d | nothing in the picture names the purchase; the "before" scene does not clearly show forest |

## What contradicts or weakens earlier claims

- The no-winner relaunch shown on the stage site is not a relaunch of the failed lots (see above). The stage should drop or replace it.
- TxDOT and FDOT pairs: the old "tender date" is the bid opening, not the advertisement; true lead is 25 to 33 days shorter. 47 TxDOT rows were "Non-Let" records, not tenders.
- US contract-end pairs with a quoted contract number: 23 of 120 notices print the number with dashes; these are true pairs and pass since the validator ignores punctuation in identifiers (19:16 UTC).
- US contract-end "successor" (office + title words, no number): 44 of 60 pass; 16 share no title words on the page.
- TED-to-TED pairs are the weakest group (4,847 tried, 3,091 pass, 64%). Strong: planned date in a prior notice 401 of 402, cancelled then same object 173 of 176, construction then fit-out 988 of 1,143 (86%). Weak: buyer habit 589 of 1,371 (43%; a passing bundle shows only the same buyer and the same 8-digit product class on both ends, which is a pattern and not the same purchase: drop that signal on the site if this is not enough), stated contract duration 154 of 334 (46%), contract end date 116 of 246 (47%), no-winner relaunch 199 of 407 (49%), planning notices of medical-technology planners 16 of 108 (15%), device-age notices 0 of 8. In 197 pairs a date printed in the document differs from the old file; 13 "tenders" were a later notice of the signal's own procedure. 554 rejects are tenders on other portals whose served page holds neither title nor date.
- Indiana, California and North Carolina road-programme pairs pass at 100% but the join is a bare project number and the signal date is the first Internet Archive capture of the programme book, not a date on the page. The California tender prints the number with a phase digit added (35520 in the book, 07-355204 in the advertisement).
- New York certificate-of-need "fit-out" pairs (101): joined on a number that neither page prints; 0 of 101 pass. The application pairs of the same family join on the hospital name plus one clinical word in 47 of 78 bundles, and some tenders come 2 to 3 weeks after filing.
- Georgia Regents capital requests: 21 old pairs joined the same project name across different institutions; rejected.
- Montgomery County contract-expiry pairs: the signal date is an Internet Archive capture date, and some rows already print an extended expiry.
- The wave-3 lanes renumbered w3-codes-wide and w3-gates-wide while the backfill ran (codes-wide +15,038, gates-wide NYC -4). Bundles of the US state families keep the old case ids; the map is /bulk2/runs/prompthack-viran/work/w4-evidence/bf-us-states/caseid_map.csv.
- Finnish tender dates (the Hilma index trap, wave lead 20:50 UTC): done. Audit at 20:55 UTC: 89 of this lane's 3,232 bundles with a Hilma tender (2.8%) held the corrected notice instead of the first publication of the call. All were re-made on the first publication (shorter leads; for the 19 Finnish-family bundles 0 to 56 days shorter) or removed; the re-run of the audit at 22:10 UTC finds 0 left among 6,116 bundles with a Hilma tender in the whole store, all lanes (script /bulk3/runs/prompthack-viran/w4-evidence/audit_hilma.py). The counts and leads in this report are after that re-count.
- Finnish pairs (4,857 tried, 4,611 pass, 95%): 29 old "tenders" are not calls at all, among them all 7 hospital-loan pairs (prior information notices); hilma-hospital-loan-tender 0 of 7. fi-eu-regional-grant-announcement 1 of 8, fi-donation-news 1 of 6. 45 old pairs share a long string but are not the same purchase (another school, area, lot or contract of the same project); 8 are next year's round taken as a relaunch; MONEY0001 to 0004 joined two different schools. 36 tender-calendar bundles with a lead over 365 days may be the next round of a recurring purchase; the pages do not settle it.
- The lab cards marked PROVEN, strict test on their own bench events (hits tried, 150 or more per card where the card has them): the TED cards that join by buyer and product class link a different purchase in about half of their hits. Passing: market consultation 150 of 842 (18%), prior notices 151 of 421 (36%), "next tender" wording 152 of 322 (47%), contract end 153 of 240 (64%); UK pipeline 151 of 162 (93%) and UK medical-lab 89 of 94 (95%); Italian project codes 150 of 151, 150 of 159, 150 of 158. PARTIAL cards: winner's curse 40 of 61, cancelled 42 of 67, new facility 33 of 63. About 1,130 rejects are "same buyer, another purchase"; about 120 are a change notice of a call that was already out before the signal (about 5% of the bench's tender ends). The winner's-curse card counts lots still in competition as "no winner". The UK medical-lab card is not medical only. For the Italian codes about 88% of the tender ends are the national register row, because the code is rarely printed on the public call notice. This does not change the cards' hit rates (those count buyer and product class by design); it says how many of their hits a visitor can check on the two documents.
- European and other project-code registers (16,890 tried, 13,789 pass, 82%): Greek, Czech, Bulgarian, Lithuanian, Polish, Hungarian and Latvian code joins pass at 98 to 100%. Zambia's annual-plan lines pass at 21% (638 of 3,024): the tender hangs on an unrelated budget line in 2,199 rows. Colombia Boyacá 0 of 97; Croatia loses 92 (scanned decisions whose text lacks the code). Czech NEN: the page prints only the profile publication date, a median 10 days after the procedure start of the old pair, so lead_days in 808 bundles is the longer of the two (each note gives the shorter). In 1,038 bundles a date printed on the document replaced the old pair's date. Bulgarian UMIS rows are cut from the copy fetched at 16:42 UTC (the site was down until 23:54). Not tried, so not in the rate: the Bulgarian UMIS remainder (about 2,450 rows), Brazil Obrasgov 673 (no shared token by the old lane's own note), tenderarena 403, Rwanda 135, and rows on hosts that block us (Romania, Peru).
- Guatemala and Hungary project codes (20,279 tried, 20,227 pass): the Guatemalan signal is the register row cut from the copy the earlier lane fetched the same day, not a fresh fetch (the listing needs 4 to 15 minutes per query), so the near-100% pass rate re-checks that lane's conditions and is not an independent proof. Guatemalan leads are short: median 33 days, 10 to 13% are 7 days or less. Hungary: the tender date differs from the old pair in 5,224 bundles (median 1 day earlier); in 1,258 the notice prints the project number only as a form value, so the tender quote is the number alone.
- Wave-3 "gates", satellite and old proof-table pairs (4,230 tried, 2,837 pass, 67%): gates 2,066 of 2,666 (77%), satellite 560 of 761 (74%), orbit phase 86 of 123, construction eyes 53 of 82, the old proof_table.csv rows only 72 of 598 (12%). About a quarter of the gates pairs have no join on both pages and about 4 in 10 gates signal dates are not printed on the page. Bottom: de-koeln-ratsbeschluss 0 of 21 (pages gone), de-bnetza-hydrogen-core-network-approval 2 of 24, de-by-fire-vehicle-grant-release-2021-22 8 of 91; 25 Czech ministry rows point to a dead site. Satellite: rows that the earlier lane's own eye check called "little change" or "harvest" had been counted as hits (112 rejected as picture_shows_little_change); the orbit chips show no visible change and 20 rows have no site outline. W3G-1445 is kept from the URL that answered earlier although its corrected row now gives 404.
- Nordic and construction pairs (4,115 tried, 3,085 pass, 75%): council-meeting-spoken-tender 150 of 267 (56%), all with an audio clip. The 118 construction signals together 1,466 of 2,377 (62%): money-eib 14 of 136 (10%), money-nib 39 of 108 (36%), money-firi-fi 0 of 51: a loan or grant to a programme does not name the tender on the page. The meetings pairs file was rewritten at 20:54 UTC (case ids from MW087 on moved by 2); bundles carry the new numbers.
- The validator cannot see a person's name inside a quote (it only catches e-mail addresses); the workers re-made the 15 they found by eye. The site should still prefer the pictures and index rows, which blank contact lines.
- us-sam-prenotice is the buyer's own advance notice for the same solicitation number, not an outside signal.
- US federal pairs (SAM.gov, 3,229 tried, 2,905 pass, 90%): the "successor" family passes at 53% (208 of 389): the old rule "same office, similar words" paired different services. Federal Register notice-of-intent pairs 12 of 25 (hand-read links, mostly not on the page). A third of the Federal Lands Highway misses and most NASA "exact" chains are not printed on the two documents.
- Weak word joins (audit of 21:00 UTC, script audit_tok2.py, list /bulk3/runs/prompthack-viran/w4-evidence/weak_token.csv): the validator only checks that the joining string is on both ends, not that it is specific. Of this lane's 10,114 hit bundles joined by a name or by buyer and object (not by a number), 1,799 joined on a single word or a string under 12 characters; 343 of those are fine (the whole title is the same on both ends, same buyer). The rest, and whole families where a sample showed trouble, were read by the workers and re-made or removed (logged as join_not_on_page). Final state: US families 2,441 checked, 797 kept, 1,352 re-made with a better shared string or the stating line as the quote, 292 removed (successor 77 of 208, SAM.gov cancelled-relaunch 134 of 1,058, E-rate contract expiry 39 of 89, Illinois 10, construction chain 7 of 38, lease prospectus 4, State Department forecast 3 of 9: purchase in another country); Nordic and construction 349 checked, 287 kept, 14 re-made, 48 removed; Finnish 173 read, 8 removed, then 37 more removed in a second reading of long shared strings (other school, area, lot or contract under one title pattern); TED-to-TED 392 read, 39 removed, 59 re-made; the gates families were read the same way (removals logged per signal in that worker's report). The register-code families (Greek, Czech, Bulgarian, Guatemalan, Hungarian and so on) have no word joins at all. 43 of 76 Texas bond-election bundles quoted the wrong proposition and were re-made. Kept but weak by their own rule: the Texas bond and Georgia sales-tax families (82) join on the bond or tax programme, not a single project; us-regents-authorise-name PZU0453 has the same project name but numbers one apart (BR-50-2507, BR-50-2508-DP); 107 kept US bundles (New York certificate-of-need one-word tokens, lease city tokens) would fail a strict script rule. Not this lane's and untouched: the three us-dhs-acquisition-forecast-title-* signals of lane w4-corpora (90 hits) carry one-word tokens such as "java" or "basin". The tables above are after these removals.

## What a bundle proves, and what it does not

- It proves that the two documents exist today, that the passage shown is in them word for word, and that the signal's date is before the tender's date. It does not prove the hit rate of a signal: the pairs files of the earlier waves hold mostly hits. Hit rates and baselines are in the lab cards.
- A signal date that is not printed on the saved page is marked "date_on_page": false with its basis (register field, first Internet Archive capture, estimate).
- For portals that render their pages with JavaScript (Hilma, Doffin, SAM.gov) the saved document is the public API record of the notice, shown as a text card, not a screenshot of the web page.
- For registers that are one very large open-data file, the bundle holds the record of the case cut from the file; the note says which file.

## Two cases worth showing (both ends open, both dates printed on the documents)

- Georgia, Board of Regents (us-regents-project-number, PZU0529, 203 days): the agenda of 2015-05-19 prints project "J-283" (https://pxl-usgedu.terminalfour.net/prod01/channel_4/media/usg/regents/board-meetings/agenda_2015_05.pdf#page=75); the state registry notice of 2015-12-08 prints "Project No. J-283 CM, Renovation of King Hall" (https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=1647200J-283-CM&sourceSystemType=doas).
- Pirkanmaa wellbeing county, Finland (meetings-fi-spoken-tender-plans, C0099, 95 days): in the council meeting of 2025-11-03 the county says a new call for the carer-leave and short-term care services will be published early next year (https://www.youtube.com/watch?v=CChCBaIVFrs&t=1749s, caption track and 40 s clip in the bundle); TED 87730-2026 of 2026-02-06 is that call, titled as a re-opening (https://ted.europa.eu/en/notice/-/detail/87730-2026).
