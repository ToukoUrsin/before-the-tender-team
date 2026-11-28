# AUDIT: our own claims, attacked before a judge does

Lane: the skeptic. Started 2026-11-28 15:35 UTC. Status: **COMPLETE** at 16:12 UTC.
Everything below was recomputed or re-fetched today by this lane. "Not re-checked" means exactly that. Scripts: `/tmp/w3audit/*.py`. Captures: `/bulk2/runs/prompthack-viran/work/w3-audit/`.

## Fix list (what to change before submitting)

1. Film n15: "twelve of sixteen attacked bodies went to tender afterwards" is false as worded. 12 of 16 later named the attack in a notice; IT tendering did not rise (14 of 16 before, 13 of 16 after).
2. Film n07 and write-up: Italy "about half, six months out" counts direct awards. Competitive: 33%. Large competitive: 16% at 108.5 days.
3. Film n07 and write-up: Spain "68%, eleven months" mixes the 2021 rate with the 2024 lead. 2021 call: 59% to a tender or prior notice (68% any notice), median 371 days.
4. Write-up section 4, CNIO row: 63 days from the linked list (2026-07-14), not 151.
5. Film n17: "2,577 pairs ... nine in ten confirmed". In a random re-fetch of 80 rows, 29% hold exactly, 68% in substance, 31% fail. Strict count from the table itself: 1,897; from outside the tender portal: 1,497.
6. Write-up section 1: medical-and-lab new warnings are Finland 18 of 267 and Sweden 19 of 166 (not 24 and 20).
7. signals_summary.csv: cyber cell (use the 12 of 16 wording and the 14-before, 13-after baseline), Sweden (22% to 63% by region), specifications (94%, not 96%), Spain hit-rate cell (59% / 68%, 2021 call).
8. Dead count: 3 families dead by their own verdict; the README's five is a different list. Pick one definition and use it in all three files.
9. Film n18: "607 more" holds, but say that 406 of them come from the buyer's own failed tender or stated next date, as the write-up table already does.

Holds as said: sixty traces, sixteen countries, registers in nine countries, 239 days (Leverano), Czech 47 against 26, Japan 62 against 10 (small), 28% against 4.7%, 95 days, Assi 28 months (one hospital), 8,615 / 545 / 607 / 111, 5,281 predictions and six portals.

## 0. Film narration: say-now verdicts

| Line | Says | Verdict | Say instead |
|---|---|---|---|
| n03 | "sixty kinds of trace" | **holds** | 60 named families in signals_summary.csv (plus one catch-all row). 3 of the 60 are methods, not traces (angle-miner-ted, ted-mirror, spec-prediction), and 3 pairs of families share data. |
| n03 | "in sixteen countries" | **holds** | Section 2 of the write-up names 16 countries plus World Bank borrowers. The proof table has 38 country codes. |
| n05 | "Two hundred and thirty-nine days later" (Leverano) | **holds** | 2026-02-12 to 2026-10-09 is 239 days. Both ends fetched live today. Counted from the day the code became public (creation + 8 days) it is 231. |
| n07 | "registers in nine countries" | **holds** | Exact-code rows in section 2: IT, ES, CZ, PL, SK, GB, GR, TW, CO = 9, plus World Bank. |
| n07 | "Italian project codes: about half lead to a tender, six months out" | **wrong as worded** | 53% (2,019 of 3,804) is "any purchase lot on the code", and 989 of those start with a direct award. Non-direct procedure: 33% (1,251). Large competitive tender: 16% (608), median 108.5 days. The 190 days comes from another sample (901 codes found backward from TED). Say: "one in three goes to a competitive procedure; one in six to a large one, about four months out." |
| n07 | "Spanish research grants: sixty-eight percent, eleven months out" | **mixes two cohorts** | 68% (148 of 217) is the 2021 call and counts award-only notices; a competition or prior notice follows for 59% (129 of 217), median 371 days. The 337 days is the 2024 call, whose rate so far is 23% (73 of 315). Say: "six in ten, about a year out." |
| n09 | Czech "47 against 26" | **holds** | 166 of 355 against 93 of 355, recomputed. The proof file's own eye-check (29 of 35 hits true) puts it at about 40% against 22%. |
| n09 | Japan "62 against 10" | **holds, tiny sample, mixed units** | 13 of 21 budget lines (14 by the automatic rule, 13 after a hand check) from 7 buyers, one fiscal year. The 10% is at class level (14 of 134); the like-for-like figure is 65% (13 of 20) against 10%. |
| n10 | "sixteen councils" | **holds** | 16 wellbeing-county YouTube channels listed in council-audio.md. Not re-fetched. |
| n11 | "Ninety-five days later" | **holds on the tender end** | TED 87730-2026 fetched: published 2026-02-06, title carries "Uudelleen avaus 2026". 2025-11-03 to 2026-02-06 is 95 days. The video's date could not be re-read today (YouTube served a consent page to the box and to the home IP). |
| n13 | "July 2021: forest. August: bare soil. Twenty-eight months later come its MRI and CT tenders" | **holds, n=1** | Sentinel-2 scenes of 2021-07-26 and 2021-08-13 exist (fetched). TED 727330-2023 (3T and 1.5T MRI, CT) published 2023-11-30 and names the new hospital: 839 days = 27.6 months. But the buyer's first imaging notice (a prior notice on Hilma, 2022-04-22) came 8 months after the clearing, and the forest/bare-soil reading itself was not recomputed. |
| n14 | "twenty-seven hospitals under construction" | **holds as 27 map polygons** | The saved query result has 27 OpenStreetMap ways. They carry 15 distinct names (some unnamed), so "27 sites" is safer than "27 hospitals". |
| n15 | "twelve of sixteen attacked bodies went to tender afterwards" | **wrong as worded** | 12 of 16 later *named the attack* in a procurement notice (re-fetched, 12 of 12 confirmed). "Went to tender": 13 of 16 published a competitive IT call in the 12 months after, but 14 of 16 did in the 12 months before. No lift. Say: "twelve of sixteen attacked bodies later named the attack in their own procurement notices." |
| n15 | "twenty-eight percent come back within ninety days" | **holds** | 112 of 395 no-winner notices, against 17 of 362 (4.7%) after a normal award. Recomputed from the family's result file. Median 21.5 days; 33 of the 112 come within 6 days. |
| n17 | "2,577 pairs" | **holds as a row count, weak as "pairs"** | 2,577 rows. Rows with a checked tender, a signal URL, two full dates and the signal strictly first: 1,897 (74%). 400 of those are a prior notice and its own tender (same procedure). Without them: 1,497. |
| n17 | "A second, independent run confirmed nine in ten" | **holds for the tender end only; do not let it stand for the pairs** | 2,347 of 2,577 = 91% have tender_verified = y. That run checked that the tender exists; it did not re-open the signal. Our own re-fetch of 80 random rows, both ends: 29% hold exactly, 68% in substance, 31% fail (section 1). Say: "a second run found nine in ten of the tenders; seven in ten pairs pass a strict two-ended test." |
| n18 | "545 of 8,600 ... 607 more. A median 111 days early. In every sector." | **holds arithmetically; one caveat a judge will find** | 8,615 / 545 / 607 / 111 all reproduce. But 376 of the 607 are flagged only by "the previous tender had no winner", a relaunch with a median 40 days' notice. Without the two buyer-history rules: 206 new (2.4%), median 468 days. |
| n19 | "over five thousand open predictions, six tender portals" | **holds** | README: 5,281 predictions, 195 of them in families labelled dead (5,086 without). Six checkers: TED, Greek KIMDIS, JETRO, Taiwan PCC, World Bank, UK Find a Tender. Ledger not queried live. |

## 1. Random sample of 80 pairs, both ends re-fetched

Drawn with seed 20261128 from the 2,577 rows of proof_table.csv: one row from every family (61), plus 19 more in proportion to family size. Three parallel runs opened both ends of every row live and compared them with the row as written. Row-by-row results: `/bulk2/runs/prompthack-viran/work/w3-audit/recheck_{a,b,c}.csv` (and `.md`), merged in `recheck_all.json`.

| Verdict | Rows | Share of 80 | Weighted to the table's family mix |
|---|---|---|---|
| **Holds exactly as written** | 23 | **29%** | 44% |
| Holds, but a detail in the row is wrong (date off, link label overstated, no URL in the row, tender end is an award) | 31 | 39% | 30% |
| **Fails** (no real join, signal not public before the tender, same document on both ends, or no signal at all) | 25 | **31%** | 23% |
| Could not be verified (official site blocked from every IP we have) | 1 | 1% | 3% |

The plain sample over-counts small, weak families, because every family gets one row. The weighted column corrects for that. Either way: **about 7 in 10 rows hold in substance, fewer than half hold exactly, and roughly 1 in 4 does not survive.** This matches the count from the table's own columns (1,897 of 2,577 = 74% pass the strict test, section 5). "2,577 pairs" should become "about 1,900 pairs that pass a strict test" or "1,500 from outside the tender portal".

**Where the 23 clean rows are:** us-japan-identifiers 3, recurrence-field 4, east-asia-prespec 2, erc-horizon-instruments 2, and one each in es-aei-equipment, anglo-pipelines, council-audio, infra-failures, kohesio-eu, market-court, plans-latam-asia, stock-releases, winners-curse, ted-mirror, angle-miner-ted and the bridge-extension row. Exact-identifier and same-procedure families hold; inferred "same buyer, same device" families do not.

### Every failure (25)

| Case | Family (rows in table) | Why it fails |
|---|---|---|
| C0001 | calendar-and-events (44) | Signal is 872 days after the notice, and the notice is a prior notice, not a call. |
| C0051 | care-queues (9) | No signal end at all: the quoted sentence is from the notice itself, which is a prior notice for a direct award. |
| C0098 | citation-waves (45) | Row says the tender names the signal; it does not. The signal is a worldwide vendor release that names no buyer. |
| C0143 | de-fkz (36) | "Exact shared identifier" is false: the code is only on the tender side; the link is inferred through the grant database. |
| C0176 | device-age-recalls (8) | Different buyers, only a product name shared; the "tender" is a direct award buying that same product new. |
| C1363 | dfg-instruments (160) | Signal has a funding year only; nothing shows it was public before the tender. |
| C1308 | dfg-instruments (160) | Same: year only; first archive copy is 307 days after the tender. |
| C0203 | doc-metadata (14) | The signal is an attachment of the tender, published the same day. The earlier date is the file's hidden creation date. |
| C2403 | donor-funded-equipment (26) | The agreement number and date come from the tender text. The donor list is dated 27 days before the tender, not 92. |
| C2470 | eos-contagion (11) | Hungarian award notice against a Polish hospital's tender; only a model name is shared. |
| C0431 | fr-heavy-equipment (20) | The authorisation first appears in the register snapshot after the tender; the tender is building works, not the scanner. |
| C2571 | germany-hospital-plans (17) | The only public source for the signal is dated after the tender; the row cites the award, and the object differs. |
| C0482 | incumbent-distress (9) | Same document on both ends: the bankruptcy is read from the tender notice, which is a direct award. |
| C0514 | inhouse-10pct (16) | The signal is a nationwide law that names neither the buyer nor the service. |
| C0544 | installed-base-press (20) | Same object not shown: opinion is for the children's heart centre, tender for the cardiology electrophysiology room. |
| C0590 | maintenance-end (6) | Both ends are one direct award (transparency notice, then award notice). No call was published. |
| C2229 | medtech-planners (62) | Same holding company only: 2018 planning services at one hospital against drywall works elsewhere, 3,061 days apart. |
| C2202 | medtech-planners (62) | Same hospital only: planners for a ward in 2021 against an MRI scanner five years later. |
| C2170 | portal-lag-exhaust (119) | Both ends are the same call, on the national portal and 4 days later on TED. |
| C0786 | purchase-invoices (18) | The row's URL is the wrong year's file, the date is a bookkeeping date, and the invoice does not state the object. |
| C2436 | radiation-regulator (6) | Signal is about replacing accelerators; the tender is toilet and waiting-area works. |
| C0817 | satellite-construction (19) | The signal URL is the scene of another site (southern Finland, 2021), not Hillerød 2020. The right scene exists. |
| C2516 | statutory-plans-europe (30) | The signal date is the date filter in a search URL. The real lead is 1 day, not 440. |
| C1161 | supplier-exit (13) | The maker's exit names no buyer; the tender gives its own reason and names no maker. |
| C1182 | uk-research-equipment (16) | The "tender" is the award of a direct call-off that closed on the signal date. |

### Holds with a wrong detail (31)

| Case | Family | What is off |
|---|---|---|
| C0007 | calendar-and-events | No signal URL in the row; the news item names the hospital, not the device. |
| C0971 | cee-fund-registers | Signal date is file metadata; first archive proof is 34 days later (lead 388 to 431, row says 422). |
| C0974 | cee-fund-registers | The grant covers 1 of 6 lots. |
| C2368 | citation-census | No signal URL in the row (found in the prefecture gazette); lead 343, not 344. |
| C0057 | citation-waves | Flagged medical; the object is IT support. Signal is vendor-wide. |
| C0133 | cyber-shocks | Lead 86, not 87; the tender end is a direct award published after the fact. |
| C0159 | de-fkz | Signal date is the funding-period start, not a publication date. |
| C2402 | devbank-plans | Buyer and country columns wrong or empty; pair holds. |
| C2122 | es-aei-equipment | No signal URL in the row; lead 314 to 315. |
| C1055 | facility-pipeline | No signal URL; the signal is itself a TED award notice for the building works. |
| C0403 | fi-device-investments | Signal date is the meeting date; file is 3 days later (lead 67 to 70). |
| C0414 | fr-anr-equipex | The grant code in the row is on neither end; the join is by project acronym. |
| C0456 | global-plans | Object wording differs between plan line and tender; amounts agree. |
| C1073 | grant-registers-europe | Link is inferred and cannot be confirmed from the two texts. |
| C1102 | grant-registers-world | Tender end is a concluded below-threshold contract, published after the fact. |
| C2473 | greece-kimdis | "Exact identifier" runs through a chain of register records; the number is not in the TED notice. |
| C0467 | hta-coverage | The day is from file dates; the document says only the month. |
| C0526 | inhouse-loss | Tender end is a direct award; it does not cite the decision. |
| C1226 | italy-cup | Signal date is creation + 8 days, an estimate; this is the fifth tender on the same code. |
| C1200 | italy-cup | Same estimate; the code funds a third of the tender. |
| C2429 | japan-upstream | Tender URL is the result sheet; "exact identifier" is really same item, same hospital. |
| C0558 | job-ads | "Same object" is inferred (CT fleet against one mobile CT). |
| C0625 | nordic-device-plans | "Exact identifier" is a title match; live URL gone, archive copy only (lead 289 to 298). |
| C0644 | nordic-device-plans | Same; plan wording differs from the tender title. |
| C0686 | nordic-research-infra | Tender end is a planned direct purchase from one supplier. |
| C1117 | permission-registers | Same device class, not shown to be the same unit; earliest archive copy is after the tender. |
| C0698 | poland-ids | The procedure was first published 12 days earlier (lead 88, not 100). |
| C0725 | portal-lag-exhaust | "Exact identifier" is a title match; the buyer's own prior notice came 2 days before the plan. |
| C0851 | spec-prediction | Buyer and object columns empty. |
| C2552 | us-forecasts | Dates hold to a day; flagged medical but the object is an evacuation service. |
| C2555 | us-forecasts | Lead 460, not 472; the tender end is a pre-solicitation for design work. |

Could not verify: C0223 (east-asia-prespec, Taiwan): the official site blocks the box and all three home IPs; a third-party mirror agrees with the row.

**Patterns to fix across the table, not just in these rows**
- The tender end is often not a call for tenders: of the 80, at least 12 are award notices, direct awards or prior notices.
- "Exact shared identifier" is used for title matches and chained links (nordic-device-plans, japan-upstream, greece-kimdis, portal-lag-exhaust, fr-anr-equipex, de-fkz).
- Signal dates that are not publication dates: funding-period starts, signing dates, file metadata, a search filter, creation + 8 days.
- Rows with empty buyer, object or country columns (devbank-plans, spec-prediction, japan-upstream, grant-registers-world).
- The medical flag is wrong on IT and service rows (citation-waves, us-forecasts).

## 1b. The 24 showcase pairs in the write-up (section 4), both ends re-fetched today

A judge clicks these first. Each signal URL and each tender was fetched; the identifier or named object was searched in both texts; the tender date was read from the notice. Captures: `w3-audit/captures/show_*`.

**Result: 21 of 24 hold exactly as written. 2 hold on the join but the signal's exact day could not be re-read. 1 is wrong.**

| Row | Verdict | What was seen |
|---|---|---|
| Spain, CNIO, EQC2025-009177-P, "list, 2026-04-17", 151 days | **wrong: the linked list is dated 2026-07-14, so 63 days** | The linked PDF has the code, but it is the definitive proposal created 2026-07-14. 2026-04-17 is the date of a ministry news item; the provisional list of that day was never fetched. Fix: write "63 days" with this link, or link a list dated April. The same applies to all eight 2025-call pairs in the proof file (each is 88 days shorter). The 2021 call has the same weakness (news 2021-10-25, list held 2021-12-15). |
| Finland, Oulu NMR grant, 2023-12-04 | holds on the join; day not re-read | "500 MHz" is on the grant page and in TED 283072-2024 (2024-05-14). The decision date is drawn by script on the page and was not readable by a plain fetch. |
| Czechia, EU-fund operation 0010411, 2025-06-04 | holds on the join; day not re-read | Code is in the June 2025 list file and in TED 341411-2026 (2026-05-19). The file gives the month; the day was not re-read. |
| Italy, Sassari, H84E24000080006, 2024-06-11, 849 days | holds; note the convention | OpenCUP shows creation on 2024-06-03. The row counts from creation + 8 days (when the code is public). The Leverano row counts from creation. Use one convention: Sassari 857 from creation, or Leverano 231 from the public date. |
| Greece, Arta, "exact request number" | holds through a chain | The request PDF (2025-12-18) carries 25REQ018203780. The national notice 26PROC018920146 cites the approved request 26REQ018688233, not the first one, and the TED notice cites neither. The join is register to register, then to TED by the national notice. |
| UK, NHS Supply Chain pipeline notice | holds; same portal | Same OCID on both pages, 22 May and 19 June 2025. The signal is the buyer's own pipeline notice on the tender portal. |
| The other 18 (Spain 2024, two Czech opinions, Pirkanmaa, Skåne, Poland FENX, Chiba, Indonesia, Lamia, CNR, Leverano, S12 road, Uppsala, Utrecht, Helmholtz, Market Court, Boeotia, Turku market hall) | **hold** | Identifier or named object found on both ends; signal date read from the document, its file date or the archive stamp; tender date read from the notice. World Bank: plan disclosed 2023-12-22 and carries the bid reference; notice dated 13 May 2024. |

## 2. Numbers that disagree between our own files

| Number | File A | File B | Correct figure and derivation |
|---|---|---|---|
| Cyber attacks | CSV: "11 of 16" | write-up and film: "12 of 16" | **They are two different counts.** 12 of 16 = bodies with a later TED notice that names the attack (12 of 12 confirmed live today). 11 of 16 = bodies with a competitive IT call within 12 months, as the proof file counted it. Rerun over all 16 (La Réunion's window had not been queried): **13 of 16 after, 14 of 16 in the 12 months before** (92 calls after, 125 before). Use "12 of 16 later named the attack"; put "14 of 16 before, 13 of 16 after" in the baseline cell. Only 3 to 4 calls name the attack. |
| Swedish plans | CSV: 22% | write-up: 54 to 63% | **22% to 63% by region.** Halland 12 of 55 = 22% (TED only; small buys go to Swedish portals). Skåne 14 of 26 = 54% (2025 plan) and 17 of 30 = 57% (2024 plan). Västra Götaland 22 of 35 = 63% (includes 2 inferred, and direct-award notices). The write-up range drops Halland; the CSV shows only Halland. All four together: 65 of 146 = 45%. |
| Specifications stated early | CSV: 96% (74 of 77) | write-up: 94% (77 of 82) | **94%.** The 29-row table's score column sums to 76 of 81 (one row has no score); the proof text says 77 of 82. "74 of 77" appears nowhere in the proof file. |
| Spanish grants hit rate | CSV cell: "all 205 dated tenders came after the list" (not a rate) | write-up: 68% | **2021 call: 148 of 217 granted codes appear on TED (68%); 129 of 217 in a competition or prior notice (59%).** 2024 call so far: 73 of 315 (23%), 66 in a competition or prior notice (21%). 2025 call: 8 of 266. The proof file contradicts itself (148 of 217 on one line, 137 of 217 on another), and a second CSV row says "EQC2024: 61 of 278 (22%)". |
| Dead traces | CSV: 3 | Tender Watch README: 5 | **3 families are dead by their own verdict line** (doc-metadata, angle-miner-ted, eos-contagion). The README's five (care-queues, incumbent-distress, angle-miner-ted, device-age-recalls, job-ads) is a different list: "no lift in the back-test". Four of those five are PARTIAL in the CSV and in their own proof file, and the write-up calls job adverts "Partial, rare". Counting any dead variant, 10 of 61 CSV rows record one (also Korea, Spain's nuclear regulator, Norwegian boards, portal lag, low-bid winners). Say "3 dead outright, 7 more with a dead variant". |

## 3. Headline figures recomputed from raw data

| Claim | Verdict | Evidence |
|---|---|---|
| 8,615 tenders in the dataset, 545 with an earlier prior notice | **holds** | Recomputed from targets.parquet. 132 of the 545 are the same procedure; 413 are a looser match (same buyer and CPV group within 540 days). |
| 607 of 8,615 more with an earlier signal | **holds** | 607 reproduced. 376 are flagged only by the no-winner rule, 401 only by the two buyer-history rules. Without no-winner: 231, median 460 days. Without both: 206 (2.4%), median 468 days, 55 older than 2 years, 8 older than 5 years. |
| median 111 days | **holds** | 111 reproduced; 454 at least 30 days. No-winner leads alone: median 40 days, 57 within 7 days. |
| medical and lab: 2,917 tenders, 136 with prior notice, 303 new, median 167 days | **holds; tagging is loose** | Reproduced. 103 are tagged medical by keyword alone, with false positives: "CT" matches 9 rows, among them a public-housing energy contract in Catania (lead 2,721 days). Without history rules: 124, median 494 days. |
| By country, medical and lab: "Finland 24 of 267 ... Sweden 20 of 166" (write-up, section 1) | **wrong for two countries: Finland 18 of 267, Sweden 19 of 166** | The sentence says "new warnings", but for these two it copied the column that includes tenders which already had a prior notice (coverage.csv, 24 and 20). The other six countries match, and the all-sector list matches exactly (Italy 68 of 305 ... Hungary 33 of 217). |
| Rule-class table: exact code 189, named plan 17, own failed tender or next date 406 | **holds** | Per-rule counts sum to 189 and 17; 189 + 17 = 206, the "outside register" figure used in section 4. The write-up table already shows the 406 at a median 44 days; the film line does not. |
| 2,577 pairs | **holds as rows** | 2,577 rows, 60 families plus one catch-all. |
| 2,347 confirmed by the second run | **holds (tender end only)** | tender_verified: y 2,347, not checked 221, n 9. |
| Italy 53% at 190 days | **wrong as worded: 53% is any purchase; competitive is 33%, large competitive 16% at 108.5 days** | Cohort: 3,804 supply codes created 2024-01-01 to 2025-04-30. Any lot on or after creation: 2,019 (53.1%). First lot is a direct award for 989, a negotiated procedure without publication for 516, an open procedure for 327. Non-direct: 1,251 (32.9%). Non-direct and at least EUR 216,000: 608 (16.0%), median 108.5 days. 559 of the 2,019 had their first lot within 8 days of creation, before the code is public. With a lot at least 8 days later: 1,635 (43%); at least 30 days: 1,271 (33%). All four code rules pooled: 12,853 of 33,729 = 38%. The 190 days is a different sample. |
| Leverano: OpenCUP C14D25002890007 to TED 698049-2026, 239 days | **holds** | OpenCUP page fetched (HTTP 200): the code, Leverano, 12/02/2026, furniture, EUR 322,000. TED 698049-2026 fetched: published 2026-10-09, contract notice, text "CUP: C14D25002890007". 239 days from creation; 231 from the day the code was public. |
| Spain 68% at 337 days | **wrong as worded: 68% and 371 days (2021 call), or 23% and 337 days (2024 call)** | See section 2. Tender or prior notice only: 59%. Within 12 months of the list: 63 of 217 (29%); within 24 months: 123 (57%). The 2021 signal date (2021-10-25) comes from a ministry news item; the list we hold is the final one of 2021-12-15. |
| Czech 47% against 26% | **holds** | cz_matched_strict.json, cohort uploaded 2023-01-01 to 2025-11-27, public buyers, device class known: 166 of 355 (46.8%), placebo 93 of 355 (26.2%), median 175 days, 154 at least 30 days ahead. 9 of the 166 hits are prior notices and 9 are result notices. The placebo is one random draw. Hand check in the proof file: 29 of 35 hits true. |
| Japan 62% against 10% | **holds; small and mixed units** | stats.py rerun: 14 of 21 lines matched automatically, 7 buyers, fiscal 2026 only. 13 after the hand check = 62%. Baseline 14 of 134 = 10% is "device classes not in the clause, same buyers"; the same unit for clause classes is 13 of 20 = 65%. The script's median lead is 116.5 days; the file's 144 uses a hand-picked candidate. |
| No winner: 28% against 4.7% | **holds** | mirror_h_90.parquet: 112 of 395 against 17 of 362. Medical and lab: 39 of 101 against 1 of 52. The medical baseline is one hit in 52: say "39% against 2%, small baseline". The match rule is title similarity; the family's own eye check found 11 of 17 title links true. |
| Council sentence, 95 days | **holds on the tender end; video date not re-read** | TED 87730-2026: contract notice for social services, published 2026-02-06, "Uudelleen avaus 2026" in the title. |
| Assi: cleared between 2021-07-26 and 2021-08-13, imaging tenders about 28 months later | **holds, n=1, weaker than it sounds** | Both scenes exist in the archive (the 2021-08-13 item: acquired 2021-08-13 10:03 UTC, archive copy created 2026-08-17). TED 725037-2023 (PET/CT, 2023-11-29) and 727330-2023 (MRI and CT, 2023-11-30) fetched; both name the new hospital. 838 and 839 days. A prior notice for the same imaging came 252 days after the clearing. The proof file itself says the published opening date predicts better. |

## 4. Hostile-judge attacks: which land

**Lands hard**

1. **"Your 607 is mostly relaunches."** 376 of 607 new early warnings exist only because the previous tender had no winner. That is a real signal, but it is the buyer's own failed tender, a median 40 days ahead. Answer honestly: 206 tenders (2.4%) have a warning from an outside register, a median 468 days ahead; show both numbers.
2. **"Italy's 53% counts direct awards."** True: about half of the hits start with a direct award, and 28% of the hits have a lot dated before the code was public. The defensible figure is 16% for a large competitive tender at a median 108.5 days, or 33% for any non-direct procedure.
3. **"The cyber denominator was built from the numerator."** 12 of the 16 incidents were found by searching tender text for attack words, so "12 of 16 named the attack" is close to circular. And the bodies tendered IT just as often before the attack (14 of 16) as after (13 of 16).
4. **"Spain's 68% at 337 days is two different years."** True. One cohort has the rate, the other has the lead.
5. **"A prior notice and its tender are one procedure."** 400 proof rows (253 Latvian) are exactly that, and 525 rows use a TED notice as the signal. The film's "2,577 pairs" invites this. Strict outside-signal pairs: 1,497; with exact links and a live signal URL: 1,304.
6. **"Nine in ten confirmed" covers one end.** The second run checked the tender, not the signal. 246 rows have no signal URL and 246 have no full signal date. Of the 2,331 rows with a signal URL, 1,566 answered 200 (7 of them too large to read), 525 are TED notices checked in the local copy, and 240 were not confirmed (139 blocked from the box, 45 redirects, 31 dead with an archive copy, 16 bot challenges, 9 failures).

**Lands partly**

7. **Selection bias in backward samples.** Pairs found by starting from the tender (codes read off TED notices, 12-facility opening dates, cyber) say nothing about how often a signal leads to a tender. Our forward cohorts (Italy, Spain 2021, Czech, Japan, UK pipeline) do, and the write-up keeps the two apart in most rows, not in the film.
8. **Weak baselines.** Czech: one random placebo draw, and both arms carry about 15% false matches. Japan: the 10% counts device classes a hospital may never buy. Recurrence field: 64% kept against 50 to 63% for the shifted placebo, a modest lift. No-winner medical: baseline of 1 in 52.
9. **Tender date leaking into the signal.** Italy: 559 codes had a lot within 8 days of creation, when the code is not yet public. Czech: 17 of 355 opinions were tendered before the opinion went online. Document metadata is dead for exactly this reason and is labelled so. Satellite: the archive copy we cite was created in 2026.
10. **Medical tagging by keyword.** 103 of the 303 medical-and-lab targets are tagged by keyword alone and include non-medical tenders.

**Does not land**

11. **"You invented the pairs."** The exact-code and same-procedure pairs survive a live re-fetch: 21 of the 24 showcase pairs and all sampled rows from the identifier families. But the claim does land on the inferred families: 25 of 80 random rows fail (section 1), so cut the pair count before a judge samples it.
12. **"The dataset numbers are made up."** 8,615, 545, 607, 111, 2,917, 136, 303 and 167 all reproduce from the parquet files.
13. **"Czech is noise."** The lift survives the hand correction (about 40% against 22%).

## 5. The proof table, row by row

| Filter | Rows left |
|---|---|
| All rows | 2,577 (909 not medical or lab) |
| Tender checked, signal URL present, two full dates, signal strictly before tender | 1,897 (718 not medical or lab) |
| ... and not a prior notice of the same procedure | 1,497 |
| ... and link not inferred, signal URL answered 200 (TED-notice signals excluded) | 1,304 (350 not medical or lab) |

Flags: no signal URL 246; no full signal date 246 (143 are German research grants dated by year only); signal not before tender 38 (us-forecasts 8, job-ads 7, calendar-and-events 5, 13 other families 1 or 2 each); link inferred 164; signal URL given but not confirmed 240; tender marked "n" by the second run 9 (5 dfg-instruments, 3 permission-registers, 1 council-audio). Per-row flags for all 2,577 rows: `/bulk2/runs/prompthack-viran/work/w3-audit/proof_table_flags.csv`.
Families with no strict row at all: facility-pipeline, fr-anr-equipex, doc-metadata, grant-registers-world, angle-miner-ted, supplier-exit, eos-contagion, and the catch-all. Nearly none: dfg-instruments (3 of 160), calendar-and-events (1 of 44); es-aei-equipment 18 of 71.
One confirmed bad row: the cyber row for TED 302701-2023 has no attack word in the notice text (the Helmholtz attack is named in 725419-2023 and 230701-2024 instead).
