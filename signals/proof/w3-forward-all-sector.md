# Forward test, out-of-time test and all sectors (lane w3)

Written 28 Nov 2026, kept current through the evening. Every number below comes from a script in `/bulk2/runs/prompthack-viran/work/w3-forward-all-sector/` (named in each section). Nothing is estimated. Pairs are in `w3-forward-all-sector-pairs.csv` next to this file.

## The short version

- **Forward test.** The agent registered 5,281 forecast predictions on Saturday 28 Nov 2026 at 13:58 UTC (69 of them at 14:35 UTC), next to 10,551 older Italian project-code rows. We checked them against 20 live portals the same evening. Forward hits so far: 0, because the portals that hold most predictions publish nothing at weekends (table below). The sweep found 40 new signal-then-tender pairs from just before registration, two fixes for the agent (Spanish grant windows open too late; Spanish grant codes are not in TED's text), and a warning: of the 12 hits the agent itself lists, 7 are false on reading.
- **Out-of-time test.** 25 rules were frozen on old signals and scored only on later tenders. 16 hold, 5 are weaker, 2 fail, 2 cannot be tested because their signal has no date (tables below).
- **All sectors, Viran's 8,615 tenders.** Before: 607 tenders flagged early beyond those with a prior notice (7.0%). After adding seven history rules that name the exact object and work in every sector: 749 at the cautious setting (8.7%), 832 balanced (9.7%), 1,168 wide (13.6%). After also adding an eighth rule, BUYER HABIT, which names only the buyer and the product class: 1,996 (23.2%), 2,393 (27.8%), 4,489 (52.1%). In medical and lab tenders: 303 before, 497 with the seven rules, 1,939 of 2,917 with the eighth (wide).
- **On all of TED** (239,336 calls for competition, Jan to Sep 2026) the seven object-level rules see 6.3% of all calls coming at the cautious setting, 9.7% balanced, 20.4% wide. With BUYER HABIT: 26.2%, 32.5%, 65.7%. For medical and lab calls (CPV 33 and 38, 28,455 calls): 9.5%, 16.7%, 36.7% with seven rules and 54.7%, 61.0%, 88.8% with eight.
- **Tuning.** Each rule has one knob with three settings. Cautious gives fewer false alarms, wide gives fewer misses. Viran said a miss is somewhat worse than a false alarm: start from the wide column for the re-tender rules and switch BUYER HABIT on, which alone moves the share of tenders seen coming from a fifth to two thirds at the price of flags that name a product class instead of an object.

## Forward hits

**Forward hits so far: 0.** State on Saturday 28 Nov 2026 at 17:17 UTC, three hours and twenty minutes after the predictions were registered. A forward hit is a tender whose own portal timestamp is later than the registration time (13:58 UTC) and that quotes the identifier of a registered prediction, or meets its registered one-sentence rule. The portals that hold most of the predictions publish nothing at weekends, so zero is what an honest check gives tonight. The sweep was run twice, at 16:12 to 16:58 UTC and again at 17:12 to 17:17 UTC, with the same result. Run it again on Monday morning (commands under Files).

What was checked: the agent's ledger of 15,902 predictions (asked read-only at 16:25 UTC): 5,281 forecast rows registered on 28 Nov at 13:58 UTC (69 of them at 14:35), 10,551 Italian project-code and court rows from the first build, and 70 back-fill rows. Plus our own 133,742 history-rule predictions for Finland's portal, which publishes on Saturdays.

| Portal | Last sweep (UTC) | Notices read | Of them published after registration | Open predictions checked (with a started window) | Forward hits | Confirmations from before registration |
|---|---|---|---|---|---|---|
| Italy, legal-notice platform of the anti-corruption authority (PVL) | 16:58 | 5,473 since 27 Nov; 514,227 more back to 1 June | 0. The platform published 0 notices on each of seven weekend days checked, against 3,606 to 6,252 on weekdays | 12,530 project codes (10,548 CUP, 2,110 programme lines) | 0 | 8 notices of 27 Nov quoting 7 codes; since June 192 notices quoting 94 codes |
| Poland, e-Zamowienia bulletin | 16:58 | 644 call notices since 27 Nov | 7 dated 28 Nov | 39 project numbers, plus 307 rows without an identifier | 0 | 0 |
| Spain, national platform (two feeds) | 16:54 | 7,641 entries since 26 Nov; 466,447 more in the monthly archives back to July | 2 | 258 research-equipment grant codes (none with a started window: all open on 13 Dec) | 0 | 11 codes with a tender since the grant list |
| Catalonia, regional platform | 16:12 | 3,360 since 26 Nov | 8 | the same 258 codes | 0 | 0 |
| Greece, KIMDIS | 16:47 | 1,334 of 27 Nov | 0 (nothing dated 28 Nov in the feed) | 81 (93 request numbers, each also looked up one by one) | 0 | 0 |
| UK, Find a Tender | 16:47 | 456 releases since 27 Nov, 60 of them tender notices | 0 (latest release 12:24 UTC) | 14 (1), and the rule's whole pool of 8,526 pipeline notices | 0 | 5 from the pool, all 27 Nov |
| Finland, Hilma | 16:39 | 125 since 27 Nov, 73 of them calls | 5 after 13:58 UTC | 202 (76); and 2,084 Finnish history-rule predictions (1,394 with an open window) | 0 | 8 (history rules, 27 Nov) |
| Norway, Doffin | 16:47 | 101 dated 27 or 28 Nov | 21 dated 28 Nov (the portal gives no time of day) | 85 (33) | 0 | 0 |
| Denmark, udbud.dk | 16:47 | 41 of 27 Nov | 0 | 82 (17) | 0 | 0 |
| Czechia, NEN and the official bulletin | 16:47 | 52 procedures and 275 forms since 27 Nov | 1 | 130 (114) | 0 | 0 |
| Slovakia, official bulletin | 16:47 | 92 notices of the 27 Nov issue | 0 | 26 (14) | 0 | 0 |
| Brazil, PNCP | 16:47 | 3,332 since 26 Nov | 3 | 86 (82) | 0 | 0 |
| Japan, JETRO register | 16:47 | 31,714 in the register file, newest 27 Nov | 0 | 68 (47) | 0 | 1 |
| Taiwan, PCC | 16:47 | 7 case numbers looked up | 0 | 7 (6) | 0 | 2 (tender seen only as a search-result row) |
| World Bank | 16:47 | 1,500 newest notices plus one query per bid reference | 0 | 27 (23) | 0 | 0 |
| Zhejiang, US SAM.gov, Colombia SECOP | 16:47 | 6 notices; 44 queries; 16 plan lines | 0 | 56 (14); 22 (11); 16 (14) | 0 | 0 |

Second sweep, 17:12 to 17:17 UTC, every portal in the table: still 0 forward hits. Published after registration by then: Hilma 6 notices (latest 17:05 UTC; 0 matches, 1 candidate, the same as below), the Polish bulletin 3 call notices (none quotes a project number), Brazil 4, the Czech NEN 1, Doffin 21 dated 28 Nov without a time of day. Italy, the two Spanish feeds, Catalonia (newest 11:56 UTC), Greece, the UK (newest 12:24 UTC), Denmark, the Czech and Slovak bulletins, the World Bank, Japan, Colombia, Zhejiang and SAM.gov: nothing after registration. Logs: `fwd-rest/raw/rerun_20261128T1712Z/`, `sweep_hilma_final.log`, and `fwd-it-es-pl/data/*_summary_fin*.json`.

Not swept, and why: Hungary (the portal is a script application with no public search interface found), Vietnam (search needs a browser session and a captcha token; 65 rows), Canada CFI (10), UKRI (2), Japanese municipal budgets (10; no central feed). Sweden is checked through TED only.

Scripts and raw pages: `fwd-it-es-pl/` and `fwd-rest/` in the lane folder (each with a RESULT.md and one-line re-run commands), and `hilma_mine.py` for the history rules.

### What the sweep found on the way

None of these is a forward hit. All are new signal-then-tender pairs, fetched live at both ends, and none was in the proof table. 40 pairs in all.

- **Spain, 10 pairs.** A research-equipment grant code from the funding agency's list of 14 Jul 2026, then the university's tender on the national platform 66 to 134 days later, median 105.5 (for example an X-ray fluorescence system at Universidad de Castilla-La Mancha, 106 days; an argon-isotope mass spectrometer at the Canary Islands technology institute, 85 days). Two things the agent should change: (1) its window for these codes opens on 13 Dec 2026, but the tenders came from September on, so the window should open about 60 days after the grant list; (2) six of the eleven Spanish tenders found are also on TED under the same title, and TED's text carries the grant code in none of them, so the code must be read from the Spanish platform's feed (field FundingProgram), not from TED.
- **Italy, 12 pairs.** A project code (CUP) registered in the national investment register, then a call on the legal-notice platform quoting the code, 12 to 134 days later, median 65. All are below the EU threshold and not on TED.
- **Italy, what happens to the other codes.** Of 10,548 open project codes, 87 (0.82%) have been quoted in a legal notice since their signal date, and only 9 of those in a call for competition. 176 more notices quoting an open code are direct awards or results (kept apart in `fwd-it-es-pl/pairs_awards.csv`): the money was spent without an open call. The platform shows a project code only when the buyer types it into the text, so these counts are a floor.
- **UK, 5 pairs.** A pipeline notice, then the tender notice in the same procurement record, published 27 Nov: leads 14, 87, 200, 248 and 457 days (among them breathing apparatus for Greater Manchester's fire service, 200 days).
- **Japan 1, TED 2, Taiwan 2.** A request for comments on a specification, then the tender with the identical title 53 days later (medical staff uniforms, a telecom company's hospital). A Spanish hospital's stated next tender for single-shot ablation equipment, 20 days. A Swedish region's information request for a surgical microscope, then the tender 189 days later. Two Taiwanese document reviews followed by tenders with the same case number (tender end seen only as a search-result row, marked "partial").
- **Finland, 8 pairs from the history rules.** Calls published on Hilma on 27 Nov that meet an open prediction of our list: information requests turned into calls after 50, 93 and 140 days (formalin and fixatives for a hospital laboratory supplier; kitchenware for the Helsinki hospital district; a competence-management system), a stopped procurement re-launched after 43 days (rescue-service uniforms), two street-maintenance area contracts 277 days after the market dialogue, and two re-tenders at the stated contract end. These calls were already in the TED issue of 27 Nov. Our list still showed them as open because the strict title rule (92% alike) did not link "request for information: X" to "X". So the shares in the tables below are floors.

### The agent's own hit list needs reading before anyone quotes it

At 16:25 UTC the agent listed 12 hits among its forecast rows. All 12 tenders were published before registration, so none is a forward hit. We read all 12 at both ends:

- 3 hold: the Japanese, Spanish and Swedish pairs above.
- 1 holds on buyer and object (a super-resolution microscope at a German university), but the grant record only says "in 2026", so the signal has no date.
- 1 is a notice announcing a direct award, not a tender.
- 7 fail: same buyer but a different device (a gas isotope mass spectrometer grant matched to a MALDI-TOF tender; a confocal microscope grant matched to the other microscope's tender), or a building project matched to unrelated equipment of the same hospital (3 rows of the "imaging equipment for a building project" rule), or a project code that the tender does not quote (2 rows).

So the agent's two loosest match rules ("same buyer and device class" and "equipment for a building project") gave 7 false hits out of 12. Do not quote "12 hits". Any forward hit the agent reports needs the same reading at both ends.

Candidates to read on Sunday (not counted): Tampere University Foundation published a tender for laboratory balances "for new laboratory facility" at 16:18 UTC on 28 Nov; the registered prediction is the re-tender of incubators for the same laboratory after a no-award. Region Midtjylland re-tendered procedure packs on 27 Nov although the registered window starts in 2028.

When forward hits can first appear: Italy's platform and TED publish next on Monday 30 Nov at about 07:00 UTC. Hilma, Doffin, the Polish bulletin, Brazil and the Spanish regional feed publish a little at weekends.

## Out-of-time test

How it works: a rule is fixed first. "Train" is the older period, where the rule and its thresholds were chosen. "Test" is a later period the rule never saw. If the share that came true and the lead time stay about the same, the rule holds.

### Rules measured on the full TED copy (all sectors)

The TED copy has 3,296,399 notices from 2 Jan 2023 to 27 Nov 2026. "Same object" always means: same buyer (national ID, else name), same 4-digit CPV, title at least 92% alike after digits are removed. A different procedure is required. Scripts: `cyc2.py`, `exp2.py`, `series_fix.py`, `tune2.py`, `bt95.py`, `tune.py`, `habit.py`.

| # | Rule (one sentence) | Predicts | Train: signals, share true | Test: signals, share true | Chance level (train / test) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | ANNUAL: a buyer that published the same call twice, a year apart, publishes it again 320 to 410 days after the last one. | re-tender | 5,290, 46.7% (2,473) | 8,638, 47.3% (4,082) | 22.4% / 28.4% (same rule, window moved to 140 to 230 days) | 357 days | **HOLDS** |
| 2 | CYCLE: a call that states a contract length of 12, 24 or 36 months is followed by the next call for the same object at call date + length, within 75 days either way. | re-tender | 12 months: 61,216, 10.1%. 24 months: 30,393, 5.8% | 12 months: 5,162, 15.2%. 24 months: 13,850, 12.0%. 36 months: 13,418, 3.9% | 3.9% and 2.3% / 5.5%, 5.0% and 1.3% (window moved by 180 days) | 415 days | **HOLDS** |
| 3 | CONTRACT END: an award notice that states the contract end date is followed by a new call for the same object from 120 days before to 30 days after that date (services and supplies). | re-tender | 4,611, 14.8% (ends Jan to Oct 2025) | 11,264, 10.3% (ends Jan to Oct 2026) | 7.1% / 5.3% (window moved 180 days earlier) | 364 days from the award notice | **WEAKER** (still about twice chance) |
| 4 | PROJECT SERIES: when the same project name has appeared in a buyer's call titles on two or more dates, another call under that name follows within 365 days. | new demand | 8,523, 37.7% | 7,057, 43.2% | first appearance of a name: 7.8% / 7.6% | 62 days | **HOLDS** |
| 5 | SIBLING CODE: when the same EU-funds project code has been quoted by calls on two or more dates, another call quoting it follows within 365 days. | new demand | 3,362, 42.7% | 2,599, 60.3% | first appearance of a code: 13.7% / 22.1% | 46 days | **HOLDS** |
| 6 | PRIOR NOTICE: a planning notice on TED is followed by a call from the same buyer for the same object within 365 days. | both | 27,686, 32.9% | 18,585, 36.9% | 6.0% / 6.8% (a call in the 365 days BEFORE the planning notice) | 41 days | **HOLDS** |
| 7 | NO WINNER: a result notice with no winner is followed by a new call for the same object within 180 days. | re-tender | 57,744, 20.2% | 27,938, 27.4% | 4.4% / 4.7% (results that did have a winner) | 23 days | **HOLDS** |
| 8 | STATED NEXT DATE: a call whose recurrence text names when the next tender comes is followed by that tender within 90 days of the stated window. | re-tender | 1,023, 54.9% (windows closing to June 2025) | 2,092, 44.6% (windows closing July 2025 to Aug 2026) | shifted-window placebo in recurrence-field.md | 364 days | **WEAKER** |
| 9 | BUYER HABIT: a buyer that published a call in the same 4-digit CPV class in each of the two previous calendar years publishes one in that class again in the coming year. | both (names the buyer and the class, not the object) | history 2023 and 2024, target Jan to Sep 2025: 30,491 buyer-class pairs, 42.6% (12,975); over the full year 2025: 50.1% | history 2024 and 2025, target Jan to Sep 2026: 49,869, 45.0% (22,464) | class bought two years ago but not last year: 4.5% / 9.6%. Class bought last year for the first time: 17.2% / 14.4% | known on 1 January; the first call came a median 89 days later | **HOLDS** |

Train and test periods: rules 1 to 3 by the predicted date (train to 31 Dec 2025, test in 2026; rule 1 by the date of the last call, 2024 vs 2025). Rules 4 to 7 by the signal date (train July 2023 to Dec 2024, test Jan to Nov 2025, so the full 365 days can be seen).

What the test showed that the back-test hid:
- CONTRACT END does nothing for works: 3.5% and 4.0% true against 5.6% by chance. It is dead for works and weaker than the stated-length rule everywhere. The picture `expiry_offsets.png` shows why: there is no sharp peak at the stated end date. The picture `cycle_peak.png` shows the sharp peak of rule 2 at the predicted date.
- CYCLE works in central and eastern Europe and not in the west: share true Slovenia 28.4%, Croatia 27.4%, Estonia 25.6%, Latvia 25.4%, Bulgaria 22.2%, Romania 21.2%, Poland 19.1%; France 1.0%, Spain 1.3%, Italy 0.6%. Buyers there repeat titles word for word; western buyers rename.
- BUYER HABIT says who and what, not when. We tested whether the next call in the class comes a year after last year's call, within 45 days either way: 47.0% true, against 47.7% for a window placed half a year off. No timing information at class level. The train period has fewer pairs (30,491 against 49,869) because buyer IDs only became standard on TED in late 2023, so many 2023 buyers could not be joined to their 2024 selves.
- ANNUAL has no lift in CPV 33 (medical): 62.7% true against 58.0% by chance, because hospitals re-tender consumables all year. It has a large lift for fuel (50.5% vs 5.2%), insurance (46.3% vs 5.2%), chemicals (53.2% vs 8.3%), food (52.0% vs 11.4%), IT services (28.7% vs 4.6%).

### Rules that read an outside register

Sub-agent work, folder `oot-registers` (RESULT.md has every row, the frozen rule text, diagnostics and 16 worked examples with both links fetched live; `oot_table.csv` has 27 primary rows). The rule was frozen on signals and tenders up to the cut date and scored on signals after it. "h" is the number of days the tender is given to appear. Verdict: HOLDS when the test share is inside the 95% interval of the train share and the lead is inside the train range; WEAKER when the share is below that but at least half; FAILS when under half.

| # | Rule (one sentence) | Predicts | Cut, h | Train: signals, share true, median lead | Test: signals, share true, median lead | Verdict |
|---|---|---|---|---|---|---|
| 10 | Italy project codes: when the national project register (OpenCUP) issues a code for supplies of EUR 216k or more, a tender lot quoting the code follows. | new demand | 31 Dec 2024, 365 d | 12,941, 46.4%, 98 d | 3,713, 45.6%, 30 d | **HOLDS** (works EUR 5.4m+: 33.6% then 33.6%; services 22.2% then 27.0%; design band 29.2% then 24.5%, weaker) |
| 11 | Italy purchase programmes: a line of EUR 140k or more in a buyer's programme is followed by a tender quoting its line code (CUI). | both | 31 Dec 2024, 365 d | 13,896, 23.8%, 118 d | 7,101, 12.0%, 129 d | **WEAKER** (the fall is between the 2023 and 2024 cohorts, flat since; timing unchanged) |
| 12 | Spain equipment grants: a body on the research agency's equipment grant list publishes a tender quoting the grant code. | new demand | 2021 call vs 2024 call, 730 d | 217, 56.7%, 352 d | 315, 21.0%, 336.5 d | **FAILS** on the share, timing holds (TED only; smaller buys on the national platform are not counted) |
| 13 | Czech device commission: a ministry opinion on a named device for a named hospital is followed by that hospital's tender for that device class. | both | 31 Dec 2024, 365 d | 160, 45.0%, 196 d | 99, 45.5%, 140 d | **HOLDS** (chance level rose from 21.9% to 34.3%) |
| 14 | Czech EU-funds list: an operation first named on the monthly list is followed by a tender quoting its registration number. | new demand | 31 Dec 2024, 180 d | hospitals 232, 12.5%; research 223, 20.6%; all 12,900, 1.8% | hospitals 295, 2.7%; research 324, 6.5%; all 18,234, 0.5% | **FAILS** |
| 15 | Poland selection lists: a project number on a funding body's list of selected projects is followed by a tender quoting it. | new demand | 31 Dec 2024, 365 d | 28, 32.1%, 154 d | 286, 22.0%, 161 d | **HOLDS**, thin (train is one list) |
| 16 | Slovakia EU-funds register: an approved application of EUR 1m or more is followed by a tender quoting the project code. | new demand | 31 Dec 2024, 180 d | 184, 1.6% | 800, 1.8%, 153 d | **WEAKER**, thin (3 train hits; at 365 days the test side shows 36 of 524) |
| 17 | UK pipeline: a pipeline notice on Find a Tender is followed by a tender notice with the same procurement ID. | both | 31 Dec 2025, 180 d | 4,773, 8.0%, 84 d | 2,412, 10.0%, 79 d | **HOLDS** (CPV 33/38: 7.9% then 16.5% with later leads, 18 test hits) |
| 18 | Japan call for comments: when a national body asks for comments on a draft specification for medical or scientific equipment, its tender notice for the same item follows. | both | 31 May 2026, 90 d | 39, 84.6%, 52 d | 101, 89.1%, 56.5 d | **HOLDS** (every item class: 206, 71.4% then 340, 67.6%). The earlier request-for-information notice is NOT TESTABLE: the register holds 326 days and the rule needs 180 on each side |
| 19 | Taiwan public review: when a hospital, university or institute posts its tender documents for public review, the tender with the same case number follows. | both | 31 Dec 2024, 90 d | 33, 90.9%, 21.5 d | 45, 80.0%, 16.5 d | **HOLDS** |
| 20 | Zhejiang procurement intention: an intention notice for imaging or lab equipment of CNY 1m or more is followed by the buyer's tender for an item of the same name. | both | 31 Jan 2026, 90 d | 95, 24.2%, 33 d | 189, 15.9%, 54 d | **WEAKER** (joined by name, not by a number, so the share is a floor) |
| 21 | Greece approved request: an approved purchase request for medical or lab equipment of EUR 30k or more in the national register (KIMDIS) is followed by a tender notice that lists the request number. | both | 30 June 2026, 30 d | 341, 33.4%, 5 d | 183, 31.1%, 4 d | **HOLDS** (from the first, "primary" request: 132, 42.4% then 178, 27.0%, weaker) |
| 22 | World Bank plan line: a pending medical goods line under "Request for Bids" in a project's procurement plan is followed by an invitation for bids with the same activity number. | new demand | 31 Mar 2025, 90 d | 40, 10.0%, 28.5 d | 39, 20.5%, 28 d | **HOLDS**, thin (4 train hits; national-only tenders are not on the bank's site) |
| 23 | Sweden regional plans: a device row in the yearly procurement plan of Region Skåne or Region Halland is followed by that region's TED notice for the device. | both | 31 Dec 2024, 180 d | 85, 5.9%, 74 d | 151, 7.3%, 93 d | **HOLDS**, thin (180 days is the longest window both sides can complete; at 365 days, which is not a strict split, 22.4% then 20.5%) |
| 24 | Colombia yearly purchase plan: an equipment line of COP 100m or more is followed by a tender linked to that line. | both | none possible | | | **NOT TESTABLE**: the open data keeps only the latest version of each plan, so the day a line first appeared is lost for 1,477 of 2,066 linked lines |
| 25 | Germany research-instrument grants: a new large-instrument grant in the funder's database is followed by the university's TED tender for that instrument. | both | none possible | | | **NOT TESTABLE**: the database gives only a funding year, no publication day. Year level: 56 of 278 grants of 2025 have a matched tender, 5 of them dated before the funding year |

Rows 18 to 25 are from the second sub-agent, folder `oot-registers-2` (same method; RESULT.md, `oot_table.csv`, scripts).

What this changes in the earlier claims: the Italian programme-line rate to quote is 12%, not 24%. The Spanish grant rule keeps its timing but only about one grant in five reaches TED within two years. The Czech EU-funds list should not be sold as a predictor without the beneficiary filter, and even then the share is falling.

## Tuning table: what to turn to get fewer false alarms or fewer misses

For each rule: the knob, and at three settings the number of predictions, the share that came true, and the share of all real tenders caught. All numbers are out-of-time (test period). "Real tenders caught" is counted on all 239,336 TED calls for competition published Jan to Sep 2026: a call counts as caught when the rule, at that setting, had predicted it. Scripts `tune.py`, `tune2.py`, `bt95.py`, `union.py`, `habit.py`, `habit2.py`; table as a file: `tuning_mirror.csv`, `tuning_mirror2.csv`, `tuning_bt95.csv` in the lane folder.

The same table as a picture (up = fewer false alarms, right = fewer misses): `tuning_tradeoff.png` in the lane folder.

![Tuning trade-off: share of predictions that came true against share of real tenders caught, three settings per rule](/bulk2/runs/prompthack-viran/work/w3-forward-all-sector/tuning_tradeoff.png)

| Rule | Predicts | Knob | Cautious: predictions, true, caught | Balanced: predictions, true, caught | Wide: predictions, true, caught |
|---|---|---|---|---|---|
| ANNUAL | re-tender | how many earlier calls are needed, how alike the titles, how wide the window | two earlier calls, 97% alike, 335 to 395 days: 5,267, 40.4%, 2,053 (0.86%) | two earlier calls, 92% alike, 320 to 410 days: 8,021, 47.1%, 3,986 (1.67%) | one earlier call, 92% alike, 300 to 430 days: 240,090, 5.7%, 13,317 (5.56%) |
| CYCLE (stated length) | re-tender | which stated lengths, title likeness, window width | 12 months only, 97%, 45 days either way: 21,199, 8.7%, 1,836 (0.77%) | 12, 24 or 36 months, 92%, 75 days: 50,195, 10.5%, 5,572 (2.33%) | any length from 6 to 40 months, 85%, 120 days: 72,022, 18.7%, 15,389 (6.43%) |
| CONTRACT END | re-tender | source of the end date, contract type, window width | end date stated, services and supplies, 97%, 120 days before to 30 after: 10,701, 7.8%, 1,256 (0.52%) | end date stated, all types, 92%: 15,064, 8.5%, 1,875 (0.78%) | end date stated or award date + stated length, 85%, 180 days before to 60 after: 49,482, 23.6%, 14,586 (6.09%) |
| PROJECT SERIES | new demand | earlier dates on which the project name was seen | 3 or more: 3,243, 64.1%, 2,149 (0.90%) | 2 or more: 7,057, 43.2%, 3,011 (1.26%) | 1 or more: 45,015, 13.2%, 5,605 (2.34%) |
| SIBLING CODE | new demand | earlier dates on which the code was quoted | 3 or more: 1,492, 72.2%, 862 (0.36%) | 2 or more: 2,599, 60.3%, 1,217 (0.51%) | 1 or more: 7,516, 35.4%, 1,928 (0.81%) |
| PRIOR NOTICE | both | title likeness and CPV depth | 4-digit CPV, 97%: 18,585, 34.4%, 4,551 (1.90%) | 4-digit CPV, 92%: 18,585, 36.9%, 4,976 (2.08%) | 2-digit CPV, 85%: 18,585, 45.0%, 6,894 (2.88%) |
| NO WINNER | re-tender | how long to wait, title likeness, CPV depth | 90 days, 4-digit CPV, 97%: 27,938, 18.9%, 4,382 (1.83%) | 180 days, 4-digit CPV, 92%: 27,938, 27.4%, 6,985 (2.92%) | 365 days, 2-digit CPV, 85%: 27,938, 46.3%, 18,818 (7.86%) |
| STATED NEXT DATE | re-tender | how exact the stated date must be, tolerance | month, quarter or exact date, tender inside the window: 1,024, 28.4%, 67 (0.03%) | any stated window, 90 days: 2,092, 44.6%, 209 (0.09%) | any stated window, 180 days: 2,092, 51.0%, 239 (0.10%) |
| **All seven together** (rows 1 to 7) | | | caught 15,161 (6.3%) | caught 23,189 (9.7%) | caught 48,914 (20.4%) |
| BUYER HABIT | both; names the buyer and the product class, not the object | how fine the class, how much history | 4-digit class, both years, two or more calls last year: 21,777, 61.7%, 53,348 (22.3%) | 4-digit class, a call in each of the two years: 49,869, 45.0%, 66,830 (27.9%) | 2-digit division, a call last year: 145,477, 33.2%, 150,966 (63.1%) |
| **All eight together** | | | caught 62,651 (26.2%) | caught 77,684 (32.5%) | caught 157,145 (65.7%) |

How to read it:
- Moving right always catches more real tenders. For ANNUAL the price is high: at "wide" 94 of 100 predictions are false alarms. For PROJECT SERIES and SIBLING CODE the price is lower: one earlier sighting already gives 13% and 35% true.
- For CYCLE and CONTRACT END the wide setting is right more often than the balanced one, because the window is 240 days wide instead of 150. A wider window is also easier to hit by chance. No chance level was measured for the wide windows, so read the wide share as "a call came in the wider window", not as better timing.
- NO WINNER at "wide" (46.3%) should be read against results that did have a winner at the same setting: 24.5%. At "cautious" the gap is far larger: 18.9% against 1.6%.
- BUYER HABIT is the knob for misses. It alone sees 27.9% (balanced) to 63.1% (wide) of all calls coming, and with the other seven 65.7%. For medical and lab calls (CPV 33 and 38) the eight rules together see 54.7%, 61.0% and 88.8% of 28,455 calls. What it gives is weaker: buyer and product class for the coming year, no object and no date. "True" for this row means at least one call in the class within the nine months observed. The full grid (4, 3 and 2 digits; one or two years of history) is in `habit_grid.csv`: the widest cell, 2-digit division bought in either of the two years, gives 235,646 predictions, 25.7% true, 70.5% of calls caught.
- BUYER HABIT by country (share of calls caught, balanced / wide): Germany 33.8% / 70.2%, France 13.7% / 56.8%, Poland 42.8% / 71.6%, Spain 22.8% / 56.2%, Italy 20.7% / 54.2%, Sweden 25.7% / 68.1%, Czechia 41.6% / 71.7%, Finland 33.9% / 64.6%, Norway 23.2% / 62.8%, Netherlands 11.1% / 50.2%. Switzerland 0%: its notices carry no buyer key we could join on.
- A sensible way to use the two kinds together: BUYER HABIT tells sales which accounts and product classes to watch this year; the object-level rules (rows 1 to 7 and the register traces) tell them which exact tender and roughly when.
- A cheap gain found by the forward check: count two titles as the same also when one contains the other ("request for information: X" and "X"). PRIOR NOTICE balanced rises from 36.9% to 40.4% true (chance 6.8% to 7.5%) and from 4,976 to 5,514 calls caught; NO WINNER from 27.4% to 29.4% (with-winner control 4.7% to 5.2%) and from 6,985 to 7,614 calls. Script `contain.py`, file `contain.csv`. The tables above use the plain 92% rule.
- Without the prior-notice rule, which Viran already has, the other six catch 4.6%, 7.9% and 18.4% of all calls.
- Where the misses are: by country the wide setting catches Poland 40.5%, Bulgaria 41.0%, Romania 36.5%, Germany 20.6%, Finland 11.5%, Sweden 7.3%, France 5.7%. By sector: medical (33) 41.3%, education (80) 34.9%, food (15) 32.0%, fuel (09) 31.3%, works (45) 21.5%, engineering services (71) 13.8%, software (48) 13.5%.
- The TED copy starts in 2023, so contracts longer than about 3.5 years cannot be seen yet. Recall for the re-tender rules grows as the copy gets older.

### Tuning table for the register rules (test period; sub-agent, `oot-registers/tuning_table.csv`)

"Caught" is the share of real tenders in the stated scope that the rule had predicted.

| Rule | Predicts | Knob | Cautious: predictions, true, caught | Balanced | Wide | Scope of "real tenders" |
|---|---|---|---|---|---|---|
| Italy project codes | new demand | minimum project cost | EUR 5.404m+: 2,428, 18.9%, 4.4% | EUR 1m+: 19,291, 11.2%, 12.6% | EUR 216k+: 56,364, 10.3%, 25.8% | 76,310 competitive Italian lots of EUR 216k+ published in 2025 |
| Italy purchase programmes | both | which lines count | first-year line added mid-year: 736, 27.2%, 1.3% | first-year line EUR 140k+: 4,729, 15.1%, 7.1% | every line: 11,114, 8.8%, 11.9% | 67,369 lots of EUR 140k+ by the 240 buyers whose programmes are held |
| Spain equipment grants | new demand | minimum grant | EUR 500k+: 182, 27.5%, 5.0% | EUR 221k+: 264, 25.0%, 6.5% | every code: 315, 21.0%, 6.5% | 1,059 Spanish TED notices with CPV 38 since the 2024 list |
| Czech device commission | both | device classes | 5 classes that converted at 50%+: 54, 51.9%, 14.3% | 6 classes: 69, 52.2%, 17.9% | all classes: 99, 45.5%, 27.7% | 693 TED device procedures of hospitals in the register |
| Czech EU-funds list | new demand | beneficiary type | universities and research: 324, 6.5%, 46.5% | plus hospitals: 619, 4.7%, 57.2% | everyone: 18,234, 0.5%, 91.5% | 1,478 Czech TED notices that quote a registration number |
| Poland selection lists | new demand | kind of list | health-call lists only: 189, 29.6%, 8.7% | every "selected" list: 286, 22.0%, 10.2% | plus ranking lists: 950, 9.5%, 15.8% | 10,003 Polish TED notices that quote a project number (low share is a crawl limit) |
| Slovakia EU-funds register | new demand | minimum approved amount | EUR 20m+: 28, 0.0%, 10.0% | EUR 5m+: 172, 3.5%, 26.3% | EUR 1m+: 800, 1.8%, 62.0% | 502 Slovak TED notices that quote a project code |
| UK pipeline | both | an earlier planning notice on the same ID | already has a planned-procurement notice: 14, 57.1%, 0.1% | has a market-engagement or planned-procurement notice: 188, 35.6%, 1.1% | every pipeline line: 2,412, 10.0%, 5.6% | 14,358 UK tender notices |
| Japan call for comments | both | item class of the notice | medical equipment only: 55, 90.9%, 2.0% | medical and scientific equipment: 101, 89.1%, 3.5% | every item class: 340, 67.6%, 11.2% | 4,944 tender notices in the Japanese register, June to Nov 2026 |
| Taiwan public review | both | type of buyer | hospitals and medical schools: 27, 70.4%, 4.8% | plus health agencies, universities, institutes: 45, 80.0%, 9.1% | every review found: 68, 75.0%, 10.3% | 165 imaging and lab goods tenders, Jan 2025 to Sep 2026 |
| Zhejiang procurement intention | both | minimum budget | CNY 10m+: 28, 10.7%, 0.6% | CNY 3m+: 87, 19.5%, 2.3% | CNY 1m+: 189, 15.9%, 4.8% | 1,089 open tenders for such equipment in the held harvest, Feb to Nov 2026 |
| Greece approved request | both | minimum net value | EUR 140k+: 65, 43.1%, 29.4% | EUR 30k+: 183, 31.1%, 52.9% | any value: 1,508, 5.4%, 67.3% | 361 Greek equipment tender notices, 30 Sep to 27 Nov 2026 |
| World Bank plan line | new demand | procurement method of the line | international open bids with a planned date: 12, 8.3%, 0.8% | Request for Bids with a planned date: 39, 20.5%, 6.6% | every pending medical goods line: 194, 5.7%, 9.0% | 122 medical and lab goods invitations for bids, Apr to Sep 2025 |
| Sweden regional plans | both | which plan sections count | Skåne rows only: 44, 13.6%, 13.4% | plus Halland medical equipment: 151, 7.3%, 22.0% | plus Halland medical supplies: 187, 7.0%, 25.0% | 164 TED device and lab procedures of the two regions |
| Colombia purchase plan (not out-of-time: "true" means the line has a linked tender) | both | minimum line value | COP 1,000m+: 1,111, 77.6%, 2.6% | COP 100m+: 3,951, 63.1%, 8.7% | any value: 51,310, 11.5%, 21.3% | 3,327 medical and lab tenders in the national system in 2026 |
| Germany instrument grants (year level, not out-of-time) | both | instrument class in the grant title | imaging and treatment devices: 71, 15.5% | plus named lab instruments: 158, 17.1% | every grant: 278, 18.3% | share caught not measurable: tender texts do not carry the grant number |

Rows from Japan down are from the second sub-agent (`oot-registers-2/tuning_table.csv`).

Greece shows the trade most clearly: every request catches two thirds of the tenders but 95 of 100 flags are false; a EUR 30k floor still catches half with one flag in three true. In Japan and Taiwan the pre-tender notice is right 80 to 90% of the time, but few tenders have one.

Reading: the register rules catch new demand that no history rule can see, at 10 to 50% true. Their knob is a value floor or a source filter. In Slovakia the floor buys nothing (0 of 28 at EUR 20m+), so use it wide there.

## All sectors on Viran's own data

Viran's sample has 8,615 tenders. 560 have a prior notice in the data (by our count of the field). The earlier rules flagged 607 more. The question here: in which sectors do we flag little, and can rules that need nothing sector-specific fill the gap?

A tender counts as "flagged" when a rule, using only notices published at least 14 days before the tender, would have predicted it. Tenders that already have a prior notice in the data are left out of the "after" columns. Scripts `ds_final.py` and `habit2.py`, tables as files `sector_table.csv` and `sector_table_habit.csv`. The last three columns add the eighth rule, BUYER HABIT, which names the buyer and the product class but not the exact object (see below); read them as a weaker kind of flag.

Picture of the 18 largest divisions: `sector_before_after.png` in the lane folder.

![Share of Viran's tenders flagged per product division: before, seven rules wide, with BUYER HABIT wide](/bulk2/runs/prompthack-viran/work/w3-forward-all-sector/sector_before_after.png)

| CPV division | Tenders | With a prior notice in the data | Flagged before | Seven rules: cautious | balanced | wide | With BUYER HABIT: cautious | balanced | wide |
|---|---|---|---|---|---|---|---|---|---|
| 33 medical equipment and supplies | 1347 | 104 | 149 (11.1%) | 167 (12.4%) | 190 (14.1%) | 278 (20.6%) | 563 (41.8%) | 629 (46.7%) | 984 (73.1%) |
| 38 lab, optical and precision instruments | 880 | 25 | 83 (9.4%) | 94 (10.7%) | 94 (10.7%) | 114 (13.0%) | 235 (26.7%) | 284 (32.3%) | 515 (58.5%) |
| 45 construction works | 870 | 96 | 27 (3.1%) | 28 (3.2%) | 34 (3.9%) | 53 (6.1%) | 162 (18.6%) | 190 (21.8%) | 334 (38.4%) |
| 48 software packages | 657 | 19 | 35 (5.3%) | 47 (7.2%) | 53 (8.1%) | 71 (10.8%) | 124 (18.9%) | 162 (24.7%) | 378 (57.5%) |
| 72 IT services | 647 | 52 | 29 (4.5%) | 40 (6.2%) | 48 (7.4%) | 67 (10.4%) | 146 (22.6%) | 175 (27.0%) | 345 (53.3%) |
| 42 industrial machinery | 590 | 9 | 34 (5.8%) | 40 (6.8%) | 42 (7.1%) | 53 (9.0%) | 74 (12.5%) | 84 (14.2%) | 250 (42.4%) |
| -- no CPV in the data | 329 | 4 | 20 (6.1%) | 21 (6.4%) | 21 (6.4%) | 23 (7.0%) | 62 (18.8%) | 75 (22.8%) | 123 (37.4%) |
| 39 furniture and furnishings | 279 | 11 | 11 (3.9%) | 20 (7.2%) | 22 (7.9%) | 34 (12.2%) | 32 (11.5%) | 42 (15.1%) | 112 (40.1%) |
| 34 transport equipment | 241 | 16 | 31 (12.9%) | 35 (14.5%) | 37 (15.4%) | 48 (19.9%) | 75 (31.1%) | 94 (39.0%) | 164 (68.0%) |
| 43 mining and construction machinery | 210 | 6 | 16 (7.6%) | 18 (8.6%) | 20 (9.5%) | 24 (11.4%) | 27 (12.9%) | 36 (17.1%) | 74 (35.2%) |
| 30 office and computing machinery | 205 | 14 | 23 (11.2%) | 32 (15.6%) | 33 (16.1%) | 40 (19.5%) | 57 (27.8%) | 71 (34.6%) | 121 (59.0%) |
| 50 repair and maintenance | 197 | 13 | 11 (5.6%) | 18 (9.1%) | 19 (9.6%) | 27 (13.7%) | 58 (29.4%) | 64 (32.5%) | 113 (57.4%) |
| 71 architecture and engineering | 194 | 19 | 3 (1.5%) | 4 (2.1%) | 4 (2.1%) | 12 (6.2%) | 29 (14.9%) | 32 (16.5%) | 82 (42.3%) |
| 90 sewage, refuse, cleaning | 172 | 16 | 13 (7.6%) | 20 (11.6%) | 23 (13.4%) | 37 (21.5%) | 38 (22.1%) | 45 (26.2%) | 84 (48.8%) |
| 31 electrical machinery | 160 | 6 | 17 (10.6%) | 21 (13.1%) | 24 (15.0%) | 31 (19.4%) | 47 (29.4%) | 55 (34.4%) | 94 (58.8%) |
| 16 agricultural machinery | 152 | 1 | 9 (5.9%) | 9 (5.9%) | 9 (5.9%) | 16 (10.5%) | 16 (10.5%) | 23 (15.1%) | 50 (32.9%) |
| 79 business services | 141 | 25 | 6 (4.3%) | 11 (7.8%) | 12 (8.5%) | 19 (13.5%) | 23 (16.3%) | 29 (20.6%) | 67 (47.5%) |
| 32 radio, TV, telecom equipment | 133 | 5 | 9 (6.8%) | 13 (9.8%) | 13 (9.8%) | 16 (12.0%) | 24 (18.0%) | 29 (21.8%) | 67 (50.4%) |
| 60 transport services | 124 | 15 | 6 (4.8%) | 9 (7.3%) | 12 (9.7%) | 20 (16.1%) | 16 (12.9%) | 24 (19.4%) | 48 (38.7%) |
| 66 financial and insurance services | 101 | 8 | 4 (4.0%) | 8 (7.9%) | 11 (10.9%) | 21 (20.8%) | 11 (10.9%) | 18 (17.8%) | 29 (28.7%) |
| 85 health and social services | 93 | 23 | 8 (8.6%) | 11 (11.8%) | 13 (14.0%) | 19 (20.4%) | 30 (32.3%) | 38 (40.9%) | 53 (57.0%) |
| 09 fuel and energy | 92 | 8 | 7 (7.6%) | 10 (10.9%) | 14 (15.2%) | 22 (23.9%) | 12 (13.0%) | 20 (21.7%) | 43 (46.7%) |
| 44 construction materials | 80 | 4 | 6 (7.5%) | 9 (11.3%) | 11 (13.8%) | 13 (16.3%) | 13 (16.3%) | 18 (22.5%) | 37 (46.3%) |
| 35 security and defence equipment | 69 | 2 | 6 (8.7%) | 6 (8.7%) | 7 (10.1%) | 9 (13.0%) | 12 (17.4%) | 19 (27.5%) | 38 (55.1%) |
| 15 food and drink | 59 | 6 | 9 (15.3%) | 16 (27.1%) | 16 (27.1%) | 22 (37.3%) | 19 (32.2%) | 21 (35.6%) | 32 (54.2%) |
| 55 hotel and catering | 55 | 8 | 4 (7.3%) | 6 (10.9%) | 6 (10.9%) | 9 (16.4%) | 8 (14.5%) | 10 (18.2%) | 16 (29.1%) |
| 77 agriculture and forestry services | 54 | 4 | 5 (9.3%) | 9 (16.7%) | 9 (16.7%) | 14 (25.9%) | 11 (20.4%) | 13 (24.1%) | 27 (50.0%) |
| 37 musical and sports goods | 52 | 1 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1 (1.9%) | 9 (17.3%) |
| 18 clothing | 49 | 2 | 7 (14.3%) | 8 (16.3%) | 8 (16.3%) | 10 (20.4%) | 13 (26.5%) | 17 (34.7%) | 31 (63.3%) |
| 24 chemicals | 47 | 2 | 3 (6.4%) | 3 (6.4%) | 5 (10.6%) | 8 (17.0%) | 11 (23.4%) | 17 (36.2%) | 32 (68.1%) |
| 14 mining products | 41 | 9 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1 (2.4%) | 1 (2.4%) | 4 (9.8%) |
| 80 education and training | 31 | 3 | 4 (12.9%) | 4 (12.9%) | 5 (16.1%) | 5 (16.1%) | 11 (35.5%) | 14 (45.2%) | 21 (67.7%) |
| 51 installation services | 29 | 2 | 1 (3.4%) | 1 (3.4%) | 2 (6.9%) | 4 (13.8%) | 3 (10.3%) | 4 (13.8%) | 13 (44.8%) |
| 63 transport support services | 28 | 1 | 2 (7.1%) | 2 (7.1%) | 2 (7.1%) | 3 (10.7%) | 3 (10.7%) | 3 (10.7%) | 7 (25.0%) |
| 73 research and development | 28 | 8 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1 (3.6%) | 2 (7.1%) | 6 (21.4%) |
| 03 farm products | 27 | 2 | 2 (7.4%) | 2 (7.4%) | 2 (7.4%) | 4 (14.8%) | 4 (14.8%) | 4 (14.8%) | 11 (40.7%) |
| 98 other services | 23 | 1 | 2 (8.7%) | 2 (8.7%) | 2 (8.7%) | 6 (26.1%) | 6 (26.1%) | 6 (26.1%) | 16 (69.6%) |
| 64 post and telecom services | 23 | 2 | 1 (4.3%) | 1 (4.3%) | 3 (13.0%) | 4 (17.4%) | 3 (13.0%) | 4 (17.4%) | 13 (56.5%) |
| 19 leather and textiles | 22 | 1 | 1 (4.5%) | 1 (4.5%) | 1 (4.5%) | 4 (18.2%) | 6 (27.3%) | 6 (27.3%) | 13 (59.1%) |
| 92 recreation and culture | 21 | 1 | 2 (9.5%) | 2 (9.5%) | 3 (14.3%) | 5 (23.8%) | 2 (9.5%) | 5 (23.8%) | 10 (47.6%) |
| 22 printed matter | 18 | 1 | 1 (5.6%) | 1 (5.6%) | 1 (5.6%) | 1 (5.6%) | 2 (11.1%) | 2 (11.1%) | 9 (50.0%) |
| 75 public administration services | 18 | 3 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1 (5.6%) | 4 (22.2%) | 4 (22.2%) | 10 (55.6%) |
| 65 public utilities | 16 | 2 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1 (6.3%) | 1 (6.3%) |
| 70 real estate services | 9 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1 (11.1%) | 1 (11.1%) | 2 (22.2%) |
| 76 oil and gas services | 2 | 0 | 0 (0.0%) | 0 (0.0%) | 1 (50.0%) | 1 (50.0%) | 1 (50.0%) | 1 (50.0%) | 1 (50.0%) |
| **All** | **8,615** | **560** | **607 (7.0%)** | **749 (8.7%)** | **832 (9.7%)** | **1,168 (13.6%)** | **1,996 (23.2%)** | **2,393 (27.8%)** | **4,489 (52.1%)** |

What was added, by rule (tenders without a prior notice in the data; cautious / balanced / wide; of the wide ones, how many the earlier rules had not flagged; median lead):

| Rule | Predicts | Cautious | Balanced | Wide | New at wide | Median lead |
|---|---|---|---|---|---|---|
| NO WINNER | re-tender | 122 | 165 | 357 | 52 | 87 days |
| CYCLE (stated length) | re-tender | 34 | 99 | 308 | 238 | 634 days |
| ANNUAL | re-tender | 36 | 61 | 230 | 168 | 364 days |
| CONTRACT END | re-tender | 13 | 15 | 215 | 160 | 421 days |
| PRIOR NOTICE on TED that the data does not hold | both | 104 | 118 | 166 | 127 | 98 days |
| PROJECT SERIES | new demand | 15 | 28 | 60 | 35 | 80 days |
| SIBLING CODE | new demand | 13 | 18 | 28 | 11 | 87 days |
| BUYER HABIT (buyer and class only) | both | 1,476 | 1,911 | 4,283 | 3,321 not flagged by anything else | 95 days from the buyer's latest earlier call in the class |

- 563 tenders are newly flagged at the wide setting (144 cautious, 227 balanced). 427 of them by a re-tender rule, 172 by a new-demand or prior-notice rule (some by both). Median lead 363 days; 540 of the 563 had at least 30 days of warning.
- The gain is largest where buying is routine: fuel 7.6% to 23.9%, food 15.3% to 37.3%, insurance and finance 4.0% to 20.8%, cleaning and waste 7.6% to 21.5%, forestry and green services 9.3% to 25.9%, health services 8.6% to 20.4%. Medical equipment goes from 11.1% to 20.6%.
- Still thin after all rules: construction works 6.1%, engineering services 6.2%, tenders with no CPV 7.0%, industrial machinery 9.0%. One-off works and designs have no earlier contract to expire. For those the register signals (Italy's project codes, EU-fund lists) are the route, not history.
- Still zero with the seven object-level rules: sports goods (37), mining products (14), research services (73), utilities (65), real estate (70), 146 tenders in all. BUYER HABIT at the wide setting flags 9, 4, 6, 1 and 2 of them.
- BUYER HABIT changes the picture: with it, 23.2% (cautious), 27.8% (balanced) and 52.1% (wide) of all 8,615 tenders are flagged, against 13.6% without. In medical and lab tenders: 1,000, 1,157 and 1,939 of 2,917 (34.3%, 39.7%, 66.5%). Medical equipment (33) reaches 73.1% at wide, lab instruments (38) 58.5%, software 57.5%, IT services 53.3%. The price: a habit flag says "this buyer will tender in this product class within a year", not which device. On all of TED 45% of such flags come true within nine months at the balanced setting and 33% at the wide one (tuning table). In Viran's sample the class match uses every CPV code of the tender, on TED only the main one.
- **What is still missed, and why** (script `left.py`). Of the 8,615 tenders, 560 have a prior notice, 4,489 are flagged at the wide setting and 3,566 are left. Of those 3,566: 549 come from a buyer with no earlier call at all in our TED copy; 2,180 from a known buyer that never tendered in that 2-digit division on TED; 770 from a buyer whose last call in the division is more than a year old. 2,923 of the 3,566 were published on a national portal, not on TED. Split by where the tender was published: of the tenders on TED without a prior notice the eight rules flag 1,131 of 1,431 (79.0%); of those on national portals 3,085 of 6,008 (51.3%). So the remaining gap is mostly small national tenders whose buyer history is on the national portal, not on TED. Most left by country: Finland 570, Norway 417, Portugal 361, France 305.
- Only 7,060 of the 8,615 tenders come from a buyer with any earlier call in our TED copy. Much of the sample is below the EU threshold and lives on national portals, where our history is thinner. The same rules run on a national portal's own history would flag more; that was not measured here.
- These counts say how many real tenders a rule would have caught. How often a rule's prediction is wrong cannot be read from Viran's sample (it holds only tenders that happened); that is in the tuning table above, measured on all of TED.

## The new rules in plain words

All eight use only the notice fields Viran already ingests: buyer ID and name, CPV, title, contract length, contract end date, winner, EU-funds field, notice type, publication date. The signal is always an earlier notice on TED, public at `https://ted.europa.eu/en/notice/-/detail/<number>`. The join is always: same buyer, then one sentence.

1. **ANNUAL.** What it is: the buyer's own habit. If the same call appeared a year apart twice, expect it again a year after the last. Predicts a re-tender.
2. **CYCLE (stated length).** What it is: the contract length the buyer wrote in the last call (eForms field BT-36). Call date + length = next call date. Predicts a re-tender. Viran said it already tracks end dates and renewals; this is the same idea taken from the call instead of the award, and it times better (picture `cycle_peak.png`).
3. **CONTRACT END.** What it is: the end date in the award notice. Viran already tracks this. Our measurement says: it is real but weak (about twice chance), it does not work for works, and the stated-length version (rule 2) gives a sharper date.
4. **PROJECT SERIES.** What it is: the part of the title before the last colon or dash ("New school Schönwalde: roofing"). German, Austrian and Polish buyers publish a building or programme lot by lot under one name. Two sightings of a name mean more lots are coming. Predicts new demand: a lot that has never been tendered. Names used by three or more buyers, or covering 30% or more of a buyer's calls, are dropped as generic.
5. **SIBLING CODE.** What it is: the project code in the EU-funds field of a call. Every call paid from the same grant quotes the same code. Two sightings mean more purchases from that grant are coming. Predicts new demand.
6. **PRIOR NOTICE on TED.** What it is: the ordinary planning notice. Listed because 118 (balanced) to 166 (wide) of Viran's tenders have one on TED that the sample does not link.
7. **NO WINNER.** What it is: a result notice that says no offer won. The buyer still needs the thing and comes back, usually within a month. Predicts a re-tender.
8. **BUYER HABIT.** What it is: the buyer's shopping list by product class. A hospital that tendered imaging equipment (CPV 3311) in 2024 and in 2025 will most likely tender imaging equipment in 2026. Predicts both re-tenders and new demand, but only at the level of buyer and class: it does not say which device or which month. This is the rule to turn up when a miss costs more than a false alarm. On Viran's sample it uses TED calls published at least 30 days before the tender.

## Worked examples (both ends fetched live from the TED API on 28 Nov 2026, 16:09 UTC)

Each tender below is a row of Viran's sample that had no prior notice in the data and that the earlier rules had not flagged.

**1. CYCLE (stated length), re-tender, medical implants, Poland.**
- What we saw: on 5 Sep 2025 Górnośląskie Centrum Medyczne (Katowice) published a call "Dostawa wszczepialnych urządzeń medycznych" (supply of implantable medical devices). The notice states a contract length of 12 months. [TED 582235-2025](https://ted.europa.eu/en/notice/-/detail/582235-2025)
- What the rule predicted: the next call for the same object about 5 Sep 2026, give or take 45 days.
- What happened: the same buyer published the same call on 27 Jul 2026, 325 days after the signal and 40 days before the predicted date. [TED 516158-2026](https://ted.europa.eu/en/notice/-/detail/516158-2026)

**2. ANNUAL, re-tender, medical equipment servicing, Poland.**
- What we saw: Specjalistyczny Zespół Opieki Zdrowotnej nad Matką i Dzieckiem w Poznaniu published "Usługi serwisowe (przeglądy i naprawy) sprzętu i aparatury medycznej" (inspection and repair of medical equipment) on 4 Jun 2024 and again on 25 Jun 2025, each with a 12-month length. [TED 327250-2024](https://ted.europa.eu/en/notice/-/detail/327250-2024), [TED 410490-2025](https://ted.europa.eu/en/notice/-/detail/410490-2025)
- What the rule predicted: the same call again between 11 May and 9 Aug 2026.
- What happened: published on 24 Jun 2026, 364 days after the last one. [TED 430565-2026](https://ted.europa.eu/en/notice/-/detail/430565-2026)

**3. NO WINNER, re-tender of a new instrument, Netherlands.**
- What we saw: on 21 May 2026 the Dutch research organisation TNO published the result of its tender "Metrology SEM+FIB system" (an electron microscope with ion beam). Our TED copy shows no winner in that notice. [TED 347983-2026](https://ted.europa.eu/en/notice/-/detail/347983-2026)
- What the rule predicted: a new call for the same instrument within 365 days (the wide setting: the CPV code changed from electron microscopes to micro-electronic machinery, so the 4-digit match of the stricter settings fails).
- What happened: a new call with the same title on 28 Jul 2026, 68 days later. [TED 519634-2026](https://ted.europa.eu/en/notice/-/detail/519634-2026)

**4. SIBLING CODE, new demand, geodata services, Poland.**
- What we saw: calls of Główny Urząd Geodezji i Kartografii (the national mapping office) quoting the EU-funds agreement number FERC.02.01-IP.01-0007/23 had appeared on 13 different dates, the last on 15 May 2026. [TED 333975-2026](https://ted.europa.eu/en/notice/-/detail/333975-2026)
- What the rule predicted: another call quoting the same number within 365 days.
- What happened: a new call, for a different service under the same grant, on 10 Aug 2026, 87 days later; its EU-funds field quotes the same number. [TED 552952-2026](https://ted.europa.eu/en/notice/-/detail/552952-2026)

**5. BUYER HABIT, buyer and class only, cardiac imaging, Poland** (fetched live from the TED API on 28 Nov 2026, 16:43 UTC).
- What we saw: Narodowy Instytut Kardiologii (Warsaw) published a call for an angiography unit on 9 Sep 2024 and a call for an echocardiograph on 9 Feb 2026, both in CPV class 3311 (imaging equipment), plus one more call in that class in the twelve months before July 2026. [TED 537656-2024](https://ted.europa.eu/en/notice/-/detail/537656-2024), [TED 89779-2026](https://ted.europa.eu/en/notice/-/detail/89779-2026)
- What the rule predicted: this buyer tenders imaging equipment again within a year (cautious setting: a call in the class in each of the two previous years, two or more in the last one).
- What happened: on 1 Jul 2026 it published "Zakup aparatów echokardiograficznych z wyposażeniem" (purchase of echocardiographs with accessories), 142 days after the latest earlier call. [TED 450494-2026](https://ted.europa.eu/en/notice/-/detail/450494-2026)
- What the rule did not know: that it would be echocardiographs, or that it would be July.

## Open predictions from the history rules (written before the tenders exist)

The seven rules at the balanced setting give 133,742 open predictions as of the TED issue of 27 Nov 2026: 68,417 CYCLE, 23,321 CONTRACT END, 13,022 PRIOR NOTICE, 12,184 NO WINNER, 8,963 ANNUAL, 5,988 PROJECT SERIES, 1,847 SIBLING CODE. 20,501 of them are medical or lab (CPV 33 and 38). Each row has the buyer, the object, the signal notice with its link, the window, and the share that came true out-of-time for that rule.

File: `/bulk2/runs/prompthack-viran/work/w3-forward-all-sector/open_predictions_history_rules.csv`, written 28 Nov 2026 16:13 UTC, sha256 `1e8bb090bfe2d3bac563d02cd16d11b34f213d05f8ba0ef6bd8c1111938add47`. They are not in the live agent (this lane may not change it). The first TED issue that can confirm any of them is Monday 30 Nov 2026. Script `open_pred.py`.

BUYER HABIT gives 53,512 more open predictions for the twelve months from 28 Nov 2026 (buyer and 4-digit product class; 22,878 at the cautious setting; 6,622 in CPV 33 and 38). File: `open_predictions_buyer_habit.csv` in the lane folder, written 28 Nov 2026 16:45 UTC, sha256 `892199ec42158961a44c3383876034a01d0cfe56dad87d8eef2506d27876b7f0`. Script `habit_open.py`.

## What failed

- **Forward hits on TED and on Italy's legal-notice platform before the deadline: not possible.** Both publish no issue on Saturday or Sunday. The first issue after registration is Monday 30 Nov.
- **DESIGN THEN WORKS: DEAD as a timing signal.** Idea: a design or engineering call (CPV 71) predicts the works call (CPV 45) of the same buyer that shares the project words. On TED the works call follows the design call no more often than it precedes it: 2.94% forward against 2.68% backward (train), 3.45% against 3.63% (test); with a tighter word match 1.08% against 1.22% and 1.23% against 1.57%. In Viran's sample 45 tenders matched forward and 19 backward (loose match). Script `thr2.py`.
- **WORKS THEN FIT-OUT: not separable.** A works call followed by a supply call sharing the project words flagged 41 tenders forward against 20 backward in Viran's sample, almost all German lot series that PROJECT SERIES already covers. Dropped as its own rule.
- **CONTRACT END for works: DEAD.** 3.5% (2025) and 4.0% (2026) true against 5.6% by chance.
- **ANNUAL for medical supplies (CPV 33): no lift.** 62.7% true against 58.0% by chance.
- **CYCLE in France, Spain, Italy: about 1% true.** Titles change between cycles, so the title match fails. A match on lot structure or incumbent would be needed.
- **Timing from BUYER HABIT: DEAD.** A call in the same class one year after last year's call, within 45 days either way: 47.0% true against 47.7% for a window half a year off (4-digit class; 60.8% against 61.6% at 2 digits). The habit rule gives the year, not the month. Script `habit.py`, file `habit_window.csv`.
- **Generic project names** ("framework agreement", a buyer's own name) made PROJECT SERIES look better than it is (53% true at the third sighting before the filter that drops them, 45 to 47% after). Some generic names still pass the filter.
- **Precision on Viran's sample cannot be measured**: the sample holds only tenders that happened.

## Files

- Pairs: `w3-forward-all-sector-pairs.csv` (same columns as the proof table). Rows W3-0001 onward: one row per tender of Viran's sample and rule, with the earlier TED notice as the signal. Rows W3B-: BUYER HABIT flags (cautious and balanced) on tenders nothing else flagged, 1,371 rows; the signal is the buyer's latest earlier call in the class. Rows W3F-A (Italy, Spain) and W3F-B (UK and others): confirmations found by the forward sweep. Rows W3H-: Finnish confirmations on Hilma. Rows W3T- and W3O-: out-of-time examples from the register traces.
- Lane folder `/bulk2/runs/prompthack-viran/work/w3-forward-all-sector/`: all scripts, `w3.duckdb`, `sector_table.csv`, `tuning_mirror.csv`, `tuning_mirror2.csv`, `tuning_bt95.csv`, `habit_grid.csv`, `habit_window.csv`, `habit_union.csv`, `sector_table_habit.csv`, pictures `tuning_tradeoff.png`, `sector_before_after.png`, `cycle_peak.png` and `expiry_offsets.png`, and the four sub-folders `fwd-it-es-pl`, `fwd-rest`, `oot-registers`, `oot-registers-2` with their own RESULT.md and scripts.
- Re-run the forward sweep with the one-line commands at the end of `fwd-it-es-pl/RESULT.md` and `fwd-rest/RESULT.md` (each takes `--since "2026-11-28 13:58 UTC"`).
- Live checks of the pairs file (28 Nov 2026, 17:01 to 17:09 UTC): all 4,522 TED notice numbers used as a signal or a tender were fetched from the TED API; all exist and every publication date matches (0 mismatches; script `live_ted.py`). Of the 1,508 tender links that point to a national portal, 1,448 answered HTTP 200; their content was not parsed, the tender facts are Viran's own row, so they are marked "partial" (script `live_urls.py`).
