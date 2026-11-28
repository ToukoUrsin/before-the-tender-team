# United States: does a cancelled federal tender come back? (SAM.gov, Oct 2019 to Sep 2026)

**Verdict: MEASURED. A real signal, but weaker than the hypothesis.** Of 3,613 federal solicitations whose notice says they were cancelled before award, 968 (26.8%) were followed within a year by a NEW solicitation from the same office with nearly the same title and a new number; 19.5% within 90 days. The same matching rule run on the year BEFORE each cancelled tender existed gives 12.7% (90 days: 7.5%), so a cancellation roughly doubles the chance (2.1 times at a year, 2.6 times at 90 days). Median warning time 35 days. When the cancellation notice itself says the tender will be re-solicited, 37.3% come back (background 9.6%). The stated reason is the knob. Budget is NOT the best reason: the 111 cancellations that give money as the reason come back in 16.2% of cases within a year and no more in the second year, against 30.1% for a rewritten requirement (282 cases), 26.7% for no acceptable bids (45) and 34.6% for a protest (26). It works for the VA and for construction and adds nothing for IT and for the Defense Logistics Agency.

All 1,160 pairs found (all dates) were re-fetched live on both ends on 2026-11-28 17:42 UTC: 1,148 hold the strict two-ended test and are in pairs.csv; 12 failed and were dropped.

## The rule

- **Signal.** A SAM.gov notice version (solicitation, combined synopsis/solicitation, or a special notice under the same number) whose title or text says the solicitation is cancelled, withdrawn or "hereby cancelled" (keyword rules in scripts/rules.py; sentences about a possible cancellation, a cancelled site visit, a cancelled line item or an earlier solicitation are removed first). It must come after an earlier version of the same solicitation that did not say so, and the solicitation must have no award notice. Signal date S = posted date of that notice. URL https://sam.gov/opp/<NoticeId>/view.
- **Tender.** The first notice of type Solicitation or Combined Synopsis/Solicitation of a DIFFERENT solicitation number, posted on a later date T > S (not an amendment of the old one, not an award, not a pre-notice).
- **Join (one sentence).** Same contracting office code, and the two titles share at least 60% of their words (words of 3+ letters or digits after the product-code prefix; shared words divided by all distinct words of both titles; at least 2 shared).
- **Exact join, where it exists.** The new notice's title or text quotes the cancelled solicitation number (and shares at least one title word).
- **Counting.** Cancellations dated 1 Oct 2019 to 30 Sep 2025, so every one has 365 observed days. The archive is complete to 30 Sep 2026; October and November 2026 hold only notices that are still active, so they are not used for rates.

## Numbers

Source: 947,395 solicitations (office code + number) in the SAM.gov public extracts, 1 Oct 2019 to 30 Sep 2026. 6,784 notice versions state a cancellation; they belong to 4,813 solicitations (4,345 cancelled after the call was out, 468 at the pre-notice stage). 57 with an award notice were excluded. Main cohort: 3,613.

| Measure | Cancelled solicitations | Placebo: same rule, the year before the tender existed | Normally awarded solicitations (same rule after the award notice) |
|---|---|---|---|
| Cases | 3,613 | 2,947 (those first posted from Oct 2020) | 37,321 (1 in 5 sample of 225,867) |
| New similar solicitation within 30 / 90 / 180 / 365 days | **12.8% / 19.5% / 23.1% / 26.8%** | 4.5% / 7.5% / 9.7% / 12.7% | 37.2% / 49.7% / 55.7% / 62.3% raw; 8.5% / 14.3% / 17.2% / 21.4% re-weighted to the buyer and sector mix of the cancellations |
| Same, titles with identical word sets only | 8.1% / 12.0% / 13.8% / 15.6% | 2.3% / 3.9% / 4.7% / 5.5% | 34.7% / 45.8% / 51.5% / 57.4% raw |
| Lead in days: median (quartiles) | 35 (8 to 102) | | 18 (5 to 69) |
| Share of relaunches with at least 7 / 30 days of warning | 79.3% / 52.7% (768 / 510 of 968) | | 68.4% / 40.7% |
| A similar new solicitation was ALREADY out on or before the cancellation date (no lead) | 368 (10.2%); 225 of them had none after | | 37.9% |
| Relaunched within 90 / 365 days AND nothing similar was already out by the cancellation date | 604 (16.7%) / 825 (22.8%) | | |
| Same number re-opened after the cancellation (a later call notice without the cancel wording) within 30 / 90 / 180 / 365 days | 26 / 32 / 33 / 35 (1.0%) | | |
| New number OR same number within 365 days | 994 (27.5%) | | |
| Exact link: a new solicitation quotes the cancelled number, within 30 / 90 / 180 / 365 days | 44 / 60 / 65 / 69 (1.9%), median lead 17 days (5 to 41); 50 with 7+ days, 26 with 30+ | cannot exist | |
| Exact link, but the new one was already out on or before the cancellation date | 63 | | |
| Title rule OR exact link within 365 days | 990 (27.4%) | | |

How to read the baselines. The placebo is the fair one: it asks how often this office had already issued a near-identical title in the year before the cancelled tender was first posted, which is its ordinary repeat buying. For awarded solicitations before and after are the same (65.4% before, 63.1% after), for cancelled ones the rate doubles (12.7% before, 26.7% after). The awarded baseline is dominated by the Defense Logistics Agency, which buys the same spare parts again and again (81.0% repeat within a year); it is shown per buyer below, where it is useful.

The title rule misses relaunches whose title changed: of 72 same-office relaunches proven by a quoted number, the title rule finds 46. So the rates above are floors. In the other direction, a hand reading of 40 random rule pairs (seed 4242, out/eyeball_40.csv) judged 32 the same requirement, 4 unsure and 4 a different purchase with a similar title (all 19 of 19 from health buyers were the same requirement). The relaunch chain already had a pre-notice out on or before the cancellation date in 40 of the 968 relaunches.

### By stated reason (the tuning knob)

The reason is read from the 250 characters before and 600 after the cancellation sentence. One reason per cancellation, first match in this order.

| Stated reason | Cancellations | Relaunched within 30 / 90 / 180 / 365 days | Placebo 365 d | Median lead (quartiles) | Already out by the cancellation date |
|---|---|---|---|---|---|
| Protest, corrective action or court | 26 | 7.7% / 34.6% / 34.6% / 34.6% | 8.3% | 44 (32 to 44) | 3.8% |
| No bids, or none acceptable | 45 | 22.2% / 24.4% / 24.4% / 26.7% | 15.4% | 16.5 (11.5 to 22.8) | 17.8% |
| Prices too high, over budget, or no funds | 111 | 1.8% / 4.5% / 11.7% / 16.2% | 3.0% | 124.5 (74.5 to 204) | 0.0% |
| Error in the tender documents | 96 | 14.6% / 20.8% / 22.9% / 25.0% | 15.2% | 23 (5.8 to 52.8) | 21.9% |
| Requirement or specification being rewritten | 282 | 14.9% / 25.5% / 28.0% / 30.1% | 8.9% | 32 (7 to 65) | 8.2% |
| Need gone, or bought another way | 55 | 7.3% / 12.7% / 14.5% / 16.4% | 16.3% | 38 (3 to 54) | 5.5% |
| No reason, but says it will be re-solicited | 644 | 21.3% / 31.4% / 35.1% / 38.8% | 9.6% | 22.5 (6.2 to 67.8) | 11.3% |
| Nothing stated | 2,354 | 10.7% / 16.1% / 19.8% / 23.8% | 14.2% | 41 (11 to 126) | 10.2% |
| ANY reason + says it will be re-solicited | 909 | 19.5% / 29.5% / 33.0% / 36.7% | 9.6% | 25.5 (7 to 68.8) | 11.2% |
| Does not say it will be re-solicited | 2,704 | 10.5% / 16.1% / 19.7% / 23.4% | 13.7% | 40.5 (11 to 122) | 9.8% |
| Says it will NOT be re-solicited | 13 | 0.0% / 0.0% / 0.0% / 0.0% | 10.0% | n/a | 0.0% |

Does a budget cancellation come back later? Same rule with a two-year window, cancellations up to 30 Sep 2024 (script 15_two_years.py):

| Stated reason | Cancellations | Relaunched within 365 days | Within 730 days | Placebo, 730 days before (first posted from Oct 2021) |
|---|---|---|---|---|
| All | 2,967 | 781 (26.3%) | 852 (28.7%) | 15.6% of 1,690 |
| Protest, corrective action or court | 20 | 9 (45.0%) | 10 (50.0%) | 8.3% of 12 |
| No bids, or none acceptable | 43 | 12 (27.9%) | 14 (32.6%) | 8.3% of 24 |
| Prices too high, over budget, or no funds | 83 | 13 (15.7%) | 13 (15.7%) | 5.0% of 60 |
| Error in the tender documents | 81 | 20 (24.7%) | 21 (25.9%) | 20.0% of 50 |
| Requirement or specification being rewritten | 226 | 67 (29.6%) | 69 (30.5%) | 13.0% of 131 |
| Need gone, or bought another way | 38 | 5 (13.2%) | 6 (15.8%) | 25.0% of 24 |
| No reason, but says it will be re-solicited | 551 | 214 (38.8%) | 222 (40.3%) | 11.7% of 299 |
| Nothing stated | 1,925 | 441 (22.9%) | 497 (25.8%) | 17.3% of 1,090 |
| ANY reason + says it will be re-solicited | 757 | 281 (37.1%) | 292 (38.6%) | 11.3% of 416 |

### By sector and buyer

| Group | Cancellations | Relaunched within 30 / 90 / 180 / 365 days | Placebo 365 d | Awarded baseline 365 d (n) | Median lead (quartiles) | 7+ / 30+ days |
|---|---|---|---|---|---|---|
| Medical and laboratory (product codes 65xx, 66xx) | 440 | 14.8% / 20.9% / 22.7% / 24.8% | 10.6% | 42.8% (2,330) | 21 (6 to 49) | 72.5% / 40.4% |
| Construction and design (codes Y, Z, C or NAICS 23) | 798 | 8.9% / 15.3% / 20.4% / 25.9% | 8.5% | 3.2% (1,887) | 65 (20 to 156) | 91.8% / 66.2% |
| IT (codes 70, 7A-7K, D or NAICS 5415, 5112, 5132, 518) | 305 | 7.5% / 13.8% / 17.0% / 21.0% | 17.1% | 18.9% (870) | 49 (14.8 to 140.2) | 84.4% / 64.1% |
| Everything else | 2,070 | 14.6% / 21.6% / 25.0% / 28.4% | 14.2% | 68.3% (32,234) | 28 (7 to 85.5) | 75.7% / 49.0% |
| Department of Veterans Affairs | 1,318 | 15.9% / 22.5% / 25.4% / 27.6% | 9.7% | 7.5% (2,165) | 20.5 (5.8 to 65.2) | 69.0% / 42.6% |
| Other health buyers (HHS incl. Indian Health Service, NIH, FDA, CDC; Defense Health Agency) | 55 | 7.3% / 18.2% / 18.2% / 29.1% | 15.6% | 10.7% (233) | 76 (26.5 to 233.8) | 93.8% / 75.0% |
| Defense Logistics Agency | 213 | 8.0% / 16.4% / 25.4% / 33.8% | 29.3% | 81.0% (25,018) | 95.5 (35 to 168.5) | 94.4% / 77.8% |
| Other defence | 1,189 | 12.4% / 19.0% / 23.0% / 27.8% | 13.9% | 32.6% (3,986) | 40.5 (13 to 138.8) | 85.5% / 55.8% |
| Other civilian | 838 | 10.0% / 16.2% / 19.1% / 22.2% | 11.3% | 25.2% (5,919) | 40 (11.2 to 103.5) | 81.7% / 55.4% |
| **VA, medical and laboratory codes only** | 324 | 17.6% / 22.5% / 24.4% / 26.5% | 9.2% | 13.6% (684) | 14.5 (5 to 41.5) | 66.3% / 33.7% |
| **All health buyers, any product** | 1,373 | 15.5% / 22.4% / 25.1% / 27.7% | 10.0% | | 21 (6 to 68.5) | 70.0% / 43.9% |

Reading: the signal is clean where the buyer does not buy the same thing all the time. VA: 27.6% after a cancellation against 7.5% after an award and 9.7% placebo. Construction: 25.9% against 3.2% and 8.5%. It adds nothing in IT (21.0% against 18.9% after an award and 17.1% placebo; mostly telecom circuit leases with boilerplate titles) and nothing at the Defense Logistics Agency. Medical relaunches come fast: half within 21 days.

## Tuning table

| Setting | Which cancellations trigger a prediction | Predictions (Oct 2019 to Sep 2025) | Came true within 365 days | Within 90 days | Background (placebo, 365 d) | Median lead | New solicitations caught, of all 947,395 published Oct 2019 to Sep 2026 |
|---|---|---|---|---|---|---|---|
| Cautious | Only when the notice says it will be re-solicited, re-issued or re-posted (and does not say the opposite) | 896 | 334 (37.3%) | 268 (29.9%) | 9.6% | 25.5 days | 465 (0.049%) |
| Balanced | Cautious, plus: no bids or none acceptable, protest, error in the documents, requirement being rewritten; minus: need gone, "will not be re-solicited" | 1,142 | 393 (34.4%) | 319 (27.9%) | 9.8% | 26 days | 596 (0.063%) |
| Wide | Every stated cancellation | 3,613 | 968 (26.8%) | 704 (19.5%) | 12.7% | 35 days | 2,517 (0.266%) |

The same three settings for health buyers only (VA, HHS, Defense Health Agency), and for medical and laboratory product codes only:

| Setting | Health buyers: predictions | Came true within 365 days | Placebo 365 d | Median lead | Medical codes: predictions | Came true within 365 days | Placebo 365 d | Median lead |
|---|---|---|---|---|---|---|---|---|
| Cautious | 464 | 177 (38.1%) | 8.0% | 15 days | 116 | 49 (42.2%) | 11.6% | 13 days |
| Balanced | 554 | 197 (35.6%) | 8.2% | 17 days | 147 | 59 (40.1%) | 11.2% | 16 days |
| Wide | 1,373 | 380 (27.7%) | 10.0% | 21 days | 440 | 109 (24.8%) | 10.6% | 21 days |

Stable over time: came true within 365 days, cancellations of 2019 to 2022 against 2023 to Sep 2025: Cautious 35.0% of 468 against 39.7% of 428; Balanced 32.8% of 579 against 36.1% of 563; Wide 26.1% of 1,824 against 27.5% of 1,789.

Fewer false alarms: move to Cautious, or ask for identical title words and count only 90 days. Fewer misses: move to Wide and accept that about three in four alarms do not come back on SAM.gov under a similar title within a year. Whatever the setting, cancellations are rare (about 0.5% of solicitations carry a stated cancellation), so this signal can only ever announce a tiny share of all tenders; its value is that each alarm names the exact object, the office and a full specification. The three settings were written down before the by-reason numbers were computed; the keyword lists behind them were tightened twice afterwards (reason read only near the cancellation sentence; wider wording for "no acceptable bids"), so treat the reason rows as in-sample.

## What a supplier learns from the cancelled tender

- **The specification: yes.** Of the 1,158 cancelled solicitations in the pairs, 981 still list attached documents on the first notice version and 1,141 on the first or the cancellation version (SAM.gov attachment API, fetched live). In the text of the 3,613 cohort solicitations, 1,789 name a statement of work, specification, drawings or salient characteristics, 452 name a brand or sole source, 418 mention questions and answers. 2,416 had at least two call versions before the cancellation. Of 968 relaunches, 532 have exactly the same title words and 834 the same product code.
- **How long it was open.** Median 41 days from first posting to cancellation (quartiles 17 to 97).
- **The budget: rarely.** 416 of 3,613 notice texts carry a dollar figure or an estimated magnitude (384 use the word "magnitude", the price band federal construction tenders must give). The reason text sometimes tells more: 115 say prices were too high or funds were missing.
- **Who bid: almost never.** US notices do not name bidders before award. 33 of 3,613 mention a bid opening or bid abstract; 46 say that no bid or no acceptable bid came in, which tells a supplier the field was empty.

## Ten worked cases (both ends fetched live)

1. **VETERANS AFFAIRS, DEPARTMENT OF / NETWORK CONTRACT OFFICE 19 (36C259): 6515--Supply CRT-M47KL-4444448 47" Metal Procedure Cart (7 Soft Closing Drawers) w/ Key Lock 59,625.00 (6) 4" (10cm) Drawers (1) 8" (20cm) Drawers** (USC0310). Saw: on 29 Sep 2021 solicitation 36C25921Q0266 was cancelled; the notice says "A new solicitation will be posted FY22" ([cancellation notice](https://sam.gov/opp/f0385de542c443189bd66e34d47bdf74/view)). Predicted: the procedure carts are posted again by the same office in the new fiscal year (from 1 Oct 2021). Happened: new solicitation 36C25922Q0082, "6515--(C) Various equipment: CRT-M47KL-4444448 47" Metal Procedure Cart (7 Soft Closing Drawers). Pegasus Medical Concepts, Inc.", posted 30 Dec 2021, 92 days later ([new solicitation](https://sam.gov/opp/e8381cfc256b4d5f9bb65b88350add93/view)). Link: the new notice quotes the old number.
2. **VETERANS AFFAIRS, DEPARTMENT OF / 262-NETWORK CONTRACT OFFICE 22 (36C262): 6515--HEMATOLOGY STAINER** (USC0521). Saw: on 29 Mar 2023 solicitation 36C26223Q0683 was cancelled; the notice says "this solicitation is canceled and will be resolicited" ([cancellation notice](https://sam.gov/opp/194f30f57cad427c9147b0b7e141264d/view)). Predicted: a new request for quotes for the hematology stainer from the same office. Happened: new solicitation 36C26223Q0948, "6515--HEMATOLOGY STAINER", posted 3 May 2023, 35 days later ([new solicitation](https://sam.gov/opp/5939b519e57d40c19afe3b806391679e/view)). Link: the new notice quotes the old number, and the title rule finds it too.
3. **VETERANS AFFAIRS, DEPARTMENT OF / STRATEGIC ACQUISITION CENTER FREDERICKSBURG (36C10G): 6515--NX EQ Endoscope Drying and Storage Cabinets** (USC0775). Saw: on 17 Sep 2024 solicitation 36C10G24R0035 was cancelled; the notice says "A new solicitation will be re-solicited for FY 2025" ([cancellation notice](https://sam.gov/opp/30782f5280dd4fc69a5fa419ebaa65c0/view)). Predicted: a new national solicitation for endoscope drying and storage cabinets in the next fiscal year (after 1 Oct 2024). Happened: new solicitation 36C10G25R0015, "6515--NX EQ Endoscope Drying and Storage Cabinets - Horizontal (VA-25-00012656)", posted 1 Apr 2025, 196 days later ([new solicitation](https://sam.gov/opp/33d6189a2cfe4e4c9f5a31ccdbd9aba8/view)). Link: title rule.
4. **INDIAN HEALTH SERVICE / BILLINGS AREA INDIAN HEALTH SVC: NCSU Dental X-Ray Machine** (USC0833). Saw: on 7 Feb 2025 solicitation 75H709-NC25Q-001 was cancelled; the notice says "the RFQ is being cancelled due to the Government's change in requirements of the specifications within the dental software" ([cancellation notice](https://sam.gov/opp/4bccfbbb42ee42a3bcee9e1179cc1210/view)). Predicted: the dental X-ray machine is re-advertised with a changed specification. Happened: new solicitation 75H709-NC25Q-002, "NCSU Dental X-Ray Machine", posted 21 Mar 2025, 42 days later ([new solicitation](https://sam.gov/opp/ef2aa09034064c1d825f2d3f44209c3d/view)). Link: title rule.
5. **DEPT OF THE AIR FORCE / FA2263 AFLCMC ROMK AFMETCAL: Laminar Flow Computer Replacement** (USC0884). Saw: on 6 May 2025 solicitation FA226325Q0005 was cancelled; the notice says "Government is re-evaluating its requirement and in accordance with Section L of the solicitation, the Government has decided to cancel this solicitation" ([cancellation notice](https://sam.gov/opp/3e66b88b14af4a46928c9e5b2498689c/view)). Predicted: the laminar flow computers (calibration laboratory instruments) are advertised again once the requirement is settled. Happened: new solicitation FA226325Q0012, "Laminar Flow Computer Replacement", posted 25 Jun 2025, 50 days later ([new solicitation](https://sam.gov/opp/d92e1b3f8c1a4997887c498b68e8de96/view)). Link: title rule.
6. **VETERANS AFFAIRS, DEPARTMENT OF / 242-NETWORK CONTRACT OFFICE 02 (36C242): Z1DA--528A8-21-802 RENOVATE FOR RESPIRATORY THERAPY** (USC0669). Saw: on 22 Feb 2024 solicitation 36C24224B0017 was cancelled; the notice says "funds are no longer available at this time" ([cancellation notice](https://sam.gov/opp/b7205616beee410586378854b5ce8bcb/view)). Predicted: the renovation is bid again when money returns (the notice promises bidders a chance at any re-solicitation). Happened: new solicitation 36C24224B0036, "Z1DA--528A8-21-802 RENOVATE FOR RESPIRATORY THERAPY", posted 10 Jul 2024, 139 days later ([new solicitation](https://sam.gov/opp/4a82f58e86e54c6785db7f8c03b7f85d/view)). Link: title rule.
7. **DEPT OF THE ARMY / W07V ENDIST ST LOUIS: ST. LOUIS MISSOURI COMBINED SEWER OVERFLOW REHABILITATION PROJECT** (USC0616). Saw: on 4 Oct 2023 solicitation W912P923B0010 was cancelled; the notice says "due to lack of competition and reasonable pricing received in response" ([cancellation notice](https://sam.gov/opp/9a6f490100a346009d3d69d837bc7c08/view)). Predicted: the sewer rehabilitation project is put out to bid again soon. Happened: new solicitation W912P924B0002, "ST. Louis Missouri Combined Sewer Overflow Rehabilitation Project", posted 1 Nov 2023, 28 days later ([new solicitation](https://sam.gov/opp/8963a6717b544705b72373b647ec4a4b/view)). Link: title rule.
8. **US GEOLOGICAL SURVEY / OFC OF ACQUISITION GRANTS-DENVER: 7E--DATA MGMT / LIMS** (USC0460). Saw: on 6 Oct 2022 solicitation 140G0222R0021 was cancelled; the notice says "is hereby cancelled due to a revision of specifications for the government requirement" ... "The new solicitation is anticipated to be posted within 30 days" ([cancellation notice](https://sam.gov/opp/c547702d2a3b4c3397b58bc3d7822fd4/view)). Predicted: a new solicitation for the laboratory data system within about a month. Happened: new solicitation 140G0223Q0009, "DATA MGMT /COTS LIMS", posted 12 Dec 2022, 67 days later ([new solicitation](https://sam.gov/opp/b9f7854ee3ed4edcbe2656f6e044a603/view)). Link: title rule.
9. **VETERANS AFFAIRS, DEPARTMENT OF / 257-NETWORK CONTRACT OFFICE 17 (36C257): U006-- CLINICAL CONSULTANT SERVICE** (USC0052). Saw: on 3 Apr 2020 solicitation 36C25720Q0403 was cancelled; the notice says "The Government is cancelling this solicitation as part of corrective action in response to a protest" ([cancellation notice](https://sam.gov/opp/7355ce14824a4adb9048cb29b442cf7d/view)). Predicted: the clinical consultant service is re-solicited shortly. Happened: new solicitation 36C25720Q0533, "U006--CLINICAL CONSULTANT SERVICE", posted 22 Apr 2020, 19 days later ([new solicitation](https://sam.gov/opp/7482e6e19c9e4b0a804995e6f9b2fea8/view)). Link: title rule.
10. **LIBRARY OF CONGRESS / CONTRACTS SERVICES: Object Mount Maker** (USC0607). Saw: on 15 Sep 2023 solicitation 030ADV23Q0161 was cancelled; the notice says "This solicitation has been cancelled as the Library did not receive any acceptable proposals" ([cancellation notice](https://sam.gov/opp/99028f4fed6c48b0afc29510849119c4/view)). Predicted: the same requirement is posted again. Happened: new solicitation 030ADV24Q0006, "Object Mount Maker", posted 5 Oct 2023, 20 days later ([new solicitation](https://sam.gov/opp/e416fe9efcbb4760a638338efa575bca/view)). Link: title rule.

Two alarms that did not come true (Cautious setting, VA medical, most recent in the cohort; no similar title, no quoted number and no re-opening within 365 days):

- 256-NETWORK CONTRACT OFFICE 16 (36C256): "6515--BD Pyxis Cubie Drawers and MedStation Integration", solicitation 36C25625Q1254, cancelled 31 Jul 2025 with a promise to re-solicit ([notice](https://sam.gov/opp/5ac22127de6e411db79bcd3767471339/view)).
- 252-NETWORK CONTRACT OFFICE 12 (36C252): "COULMED SteriRack Storage System (VA-24-00072145)", solicitation 36C25224Q0508, cancelled 13 Nov 2024 with a promise to re-solicit ([notice](https://sam.gov/opp/38fd3b90134e46429c631afb0604a394/view)).

## Limits

- Only cancellations that the buyer wrote into the notice title or text are seen. A cancellation stated only in an attached amendment form, or a tender left to expire, is missed. SAM.gov's own "cancelled" flag was false on all 1,160 cancellation notices fetched, so it cannot be used.
- Is the signal itself right? A hand reading of 40 random cancelled solicitations of the cohort (script 14_sigcheck.py): 39 clearly cancel the whole solicitation, 1 unclear, 0 wrong.
- Some of the 6,784 flagged notice versions are the first version we hold of their solicitation, or carry no number or office code; those are not used (script 04 prints the count).
- The relaunch rates are floors: the title rule finds 46 of 72 relaunches proven by a quoted number, and purchases moved to GSA eBuy, to an order under an existing contract, to another office, or below the posting threshold never appear as a new SAM.gov solicitation.
- The title rule also links ordinary repeat purchases (hand check: 4 of 40 clearly different, 4 unsure). That is what the placebo column measures; subtract it before quoting a rate.
- The awarded baseline only covers solicitations with an award notice on SAM.gov, which over-represents automated spare-part buying. Use the placebo or the per-buyer rows.
- Reasons come from keyword rules on a short passage; about two thirds of the notices give no reason. Small reason groups (protest, no bids) have wide error bars.
- Extract dates are local posting dates; the live API gives UTC. A pair is kept only if both live dates are within one day of the extract dates and the live order is strictly signal first.
- Pre-notice (presolicitation) cancellations are reported separately: 410 cases, 6.3% / 13.2% / 15.9% / 18.5% relaunched within 30 / 90 / 180 / 365 days, placebo 365 d 7.8%.
- One country, one portal. The same test should run anywhere a portal keeps the cancellation notice and the buyer code (TED "procedure discontinued" notices in the EU are the obvious next place).

## Files and how to rerun

- pairs.csv: 1,148 pairs (all cancellation dates to Sep 2026, relaunch within 365 days, signal strictly first), 76 with an exact quoted-number link, 126 medical or laboratory, median lead 31 days, 907 with 7+ days, 582 with 30+ days. Every row was fetched live on both ends. 173 rows carry a NOTE: a similar solicitation was already out on or before the cancellation date, so the row is a later re-issue.
- out/numbers.json, cite_numbers.json, verify_numbers.json, learn_numbers.json, eyeball_numbers.json, pairs_numbers.json: every number above. out/cancelled_chains.csv: one row per cancelled solicitation with reason flags and outcome. out/verify.csv: the live check per pair. out/live/: raw API captures (contain contact details; do not publish).
- Inputs (read-only, another lane's download): /bulk2/runs/prompthack-viran/work/us-forecasts/opp.parquet (Oct 2023 to Nov 2026) and /bulk2/runs/prompthack-viran/work/w3-us-patient-zero/sam_old/opp_old.parquet (Oct 2019 to Sep 2023).
- Run in order with /bulk2/runs/prompthack-viran/venv/bin/python -I scripts/NAME (4 threads, about 10 minutes): 02_build.py, 03_flag.py, 04_chains.py, 06_cite.py, 05_measure.py, 15_two_years.py, 09_learn.py, 07_pairs.py, 08_verify.py 5000 (network, 4 parallel), 11b_eyeball_judgement.py, 14b_sigcheck_judgement.py, 12_pairs_csv.py, 13_result.py (10a, 11 and 14 print the material for the hand checks). Keyword rules: scripts/rules.py.
