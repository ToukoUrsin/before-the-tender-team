# Cancelled tenders as an early signal (lane w3-cancellations)

Status: **measured, 28 Nov 2026.** Every number below is a count from a script in `/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/w3-cancellations/` (work files in `/bulk2/runs/prompthack-viran/work/w3-cancellations/`). Two figures are scaled up from hand-read samples and are marked as such. Nothing else is estimated.

**Verdict: WORKS, with a short lead and many false alarms.** A cancelled tender comes back as a new call about five times as often as an awarded one within a year, and thirteen times as often within 90 days. The new call arrives a median of 28 days after the cancellation notice when the whole procedure failed.

## The answer in one sentence

Of 100 cancellation notices on TED, 73 are false alarms (no new call for the same object from the same buyer within a year); keeping only procedures where **no lot at all was awarded** brings that to 68, and keeping only those whose stated reason is a procedural error, a single admissible bid or insufficient funds (or where the buyer ticked "will be relaunched") brings it to about 60 (62 on 2024 notices, 59 on 2025); reading samples by hand shows the machine rule undercounts, and the real figure for whole-procedure failures is about 58 in 100 (scaled from samples, see "Hand check").

Two common assumptions do not hold on TED:

- "Budget is the usual reason": no. Insufficient funds is the stated reason in 5,502 of 82,033 no-winner notices (6.7%). The most common are no bids received (26.6%), "other" (19.2%) and all bids rejected (18.1%).
- "Need changed means the need is gone": no. Even then 24.5% come back within a year, four times the baseline. None of the stated reasons means the need is gone. What does mean "probably not a relaunch" is a notice where most lots were awarded and only some failed.

## The table to act on

Procedures in which no lot was awarded, TED, cancellation notices 1 Jan 2024 to 27 Nov 2025 (each one has a full year behind it), by the reason the buyer stated in the notice.

| Stated reason | Predictions | New call within 90 days | within 365 days | Median lead | Hand check: matches that really are the same purchase | Direct award instead within a year (no call) | Notices that name the bidders | What to do |
|---|---|---|---|---|---|---|---|---|
| Procedural or technical error | 2,924 | 35.2% | **43.2%** | 21 days | 19 of 21 | 1.2% | 2% | Alert |
| Only one admissible bid | 1,505 | 33.5% | **41.5%** | 23 days | 9 of 9 | 1.1% | 15% | Alert |
| Insufficient funds (bids over budget) | 3,192 | 27.8% | **36.6%** | 27 days | 12 of 12 | 3.3% | 21% | Alert |
| Buyer reviewed its own decision | 252 | 30.2% | **35.7%** | 32 days | 1 of 1 | 0.9% | 4% | Alert |
| Several reasons (different lots) | 1,353 | 22.6% | **34.7%** | 46 days | 3 of 7 | 2% | 10% | Watch |
| All bids rejected | 7,239 | 26.9% | **34.4%** | 26 days | 24 of 27 | 3.8% | 8% | Watch |
| No reason stated | 1,474 | 26.3% | **34%** | 27 days | not sampled | 1.3% | 1% | Watch |
| Winner did not sign | 346 | 25.4% | **31.8%** | 26 days | not sampled | 3.2% | 17% | Watch |
| "Other" (free text) | 9,330 | 23.4% | **29.4%** | 22 days | 25 of 26 | 2.1% | 4% | Watch |
| Review body or court decision | 493 | 20.9% | **29%** | 42 days | 0 of 1 | 0.6% | 8% | Watch |
| No bids received | 10,004 | 19.9% | **28.6%** | 39 days | 25 of 33 | 4.5% | 0% | Watch |
| Need changed | 4,306 | 18.9% | **24.5%** | 28 days | 14 of 16 | 0.8% | 3% | Low priority |
| *Baseline: tender was awarded normally* | 393,145 | 1.4% | **5.8%** | 213 days | 7 of 50 | 1.56% | | |

- "Alert" = at least 35% come back within a year; "Watch" = 27% to 35%; "Low priority" = below 27%. The direct-award and bidders-named columns are over all no-winner notices with that reason (whole and partial failures).
- **Drop notices where only some lots failed.** There the new call follows in 19% of cases (25,172 predictions), with a median lead of 122 days, and by hand only 11 of 46 such matches were the same purchase; the rest were the next routine round. By reason: no bids received 19.3% (8,196 predictions); all bids rejected 19.9% (5,111 predictions); several reasons (different lots) 24.4% (3,971 predictions); "other" (free text) 9.1% (3,800 predictions).
- The buyer's own tick "this will be relaunched" (eForms field BT-634, filled in 11,352 of 82,033 notices): ticked yes 35% come back within a year (26.5% within 90 days), ticked no 21.2%, not filled 27%. A "no" still comes back more than three times as often as the baseline.

## What was measured

- **Data:** the full TED copy on the box (3,296,399 notices, 2 Jan 2023 to 27 Nov 2026). Result notices were re-read from the raw TED packages to get, per lot, the outcome (eForms field BT-142), the stated reason (BT-144), the number of bids (BT-759), the bidders named and the "will be relaunched" tick (BT-634).
- **Signal:** the first result notice of a procedure in which at least one lot closed with no winner. Also measured: change notices that withdraw a call before the deadline (reason "cancel" or "cancel intent"), and the old pre-2024 forms ("procurement unsuccessful" and "procurement discontinued").
- **Relaunch (the rule, one sentence):** the first call for competition of a *different* procedure by the same buyer (national ID, else exact name) with the same 4-digit CPV and a title at least 92% alike once digits are removed.
- **No lead:** if such a call was already published between the original call and the cancellation notice, the case is counted separately as "already out" and is not a prediction.
- **Baseline:** exactly the same rule after result notices in which every lot was awarded.
- **Cohort:** signals published 1 Jan 2024 to 27 Nov 2025, so each has a full 365 days behind it. Tuning was done on 2024 and tested on 2025.

## How early, how often right, against the baseline

| | Notices | New call already out on or before the notice (no lead) | Left to predict | New call within 30 days | 90 days | 180 days | 365 days | Lead: median (quartiles) | Hits with at least 7 days' lead | at least 30 days |
|---|---|---|---|---|---|---|---|---|---|---|
| **Result notice with a lot that had no winner** | 82,033 | 14,357 (17.5%) | 67,676 | 12% | 18.3% | 22.1% | **27.1%** (18,320) | 40 days (12 to 127) | 15,431 | 10,330 |
| of which: no lot awarded at all | 50,754 | 8,250 (16.3%) | 42,504 | 16.7% | 24.3% | 28.4% | **31.9%** (13,541) | 28 days (8 to 84) | 10,896 | 6,519 |
| of which: some lots awarded, some failed | 31,279 | 6,107 (19.5%) | 25,172 | 3.9% | 8.1% | 11.5% | **19%** (4,779) | 122 days (39 to 250) | 4,535 | 3,811 |
| Call withdrawn before the deadline (change notice, "cancel") | 831 | 94 (11.3%) | 737 | 17.6% | 22.7% | 25.8% | **27.5%** (203) | 16 days (5 to 64) | 143 | 73 |
| Call withdrawn, buyer announces the intent to cancel | 751 | 84 (11.2%) | 667 | 20.8% | 30.6% | 34.8% | **37.8%** (252) | 26 days (9 to 70) | 203 | 114 |
| BASELINE: every lot awarded | 435,668 | 42,523 (9.8%) | 393,145 | 0.6% | 1.4% | 2.5% | **5.8%** (22,992) | 213 days (95 to 282) | 22,529 | 20,748 |

- Lead of the 18,320 true predictions: 2,889 came 1 to 6 days after the notice, 5,215 after 7 to 30 days, 4,277 after 31 to 90, 2,586 after 91 to 180, 3,353 after 181 to 365.
- The 14,357 cases with no lead: in 1,760 the new call came out the same day as the cancellation notice, in 1,428 one to six days before it, in 3,117 7 to 30 days before, in 8,052 more than 30 days before. The cancellation notice is published late: a median of 86 days after the original call (quartiles 54 to 133).
- After the new call is published it stays open a median of 32 days (the original call: 32 days; 23,674 pairs with both deadlines), so the usual whole-failure case is about four weeks from the cancellation notice to the new call (median 28 days) and then about a month to bid.
- Stable over time: no-winner notices of 2024 gave 17.6% within 90 days and 26.4% within 365; those of 2025 gave 19% and 27.7%. Baseline: 1.4% and 5.8%, then 1.4% and 5.9%. The newest notices (28 Nov 2025 to 28 Aug 2026, 90-day window only): 5,125 of 29,507 (17.4%) against 2,397 of 178,580 (1.3%).
- The same pattern on the old forms of 2023: "procurement unsuccessful" 13.9% within 90 days and 21.8% within 365 (32,804 predictions, median lead 49 days); "procurement discontinued" 22.6% and 28.3% (12,997, median 25 days); awarded 1.7% and 5.5% (239,036).
- If nothing has come by day 30, 18.2% of whole-procedure failures still come back by day 365; by day 90, 9.9%; by day 180, 4.8%. An alert that is three months old without a relaunch can be closed.

## Tuning table

The knob is which cancellation notices raise an alert. Match rule fixed (same buyer, same 4-digit CPV, title 92% alike). "Share that came true" = a new call within 90 days / within 365 days.

| Setting | Which notices | Predictions, 2024 (tuned on) | Share that came true, 2024 | Predictions, 2025 (tested on) | Share that came true, 2025 | Median lead, 2025 | Real calls caught, Jan to Sep 2026 (of 240,363) | Medical and laboratory calls caught (of 28,635) |
|---|---|---|---|---|---|---|---|---|
| Cautious | No lot awarded AND (reason is procedural error, one admissible bid or insufficient funds, OR buyer ticked "will be relaunched") | 5,057 | 29.3% / **38%** | 4,854 | 32.3% / **40.6%** (1,972) | 23 days | 1,827 (0.76%) | 219 (0.76%) |
| Balanced | No lot awarded | 20,952 | 23.4% / **31%** | 21,552 | 25.2% / **32.7%** (7,055) | 27 days | 6,558 (2.73%) | 1,000 (3.49%) |
| Wide | Any lot without a winner, plus withdrawn calls | 33,861 | 17.6% / **26.4%** | 35,219 | 19.2% / **27.9%** (9,832) | 37 days | 9,424 (3.92%) | 2,570 (8.98%) |
| Baseline | Every lot awarded | 190,446 | 1.4% / 5.8% | 202,699 | 1.4% / 5.9% (11,987) | | | |

- Medical and laboratory only (CPV 33 and 38, both years): cautious 1,146 predictions, 33.3% true within 90 days and 46.3% within 365, median lead 29 days; balanced 5,415, 26.1% and 36.3%, 34 days; wide 15,280, 16.8% and 29.6%, 69 days; baseline 42,336, 2.8% and 8.0%.
- Loosening the match instead of the filter adds mostly routine re-buying: with "same 2-digit CPV, title 85% alike" the no-winner share within a year rises to 39.5% but the baseline rises to 13.9%; with "title 97% alike" it is 21.8% against 3.8%.
- Coverage is small by nature: cancellations announce relaunches, and the widest setting reaches under 4% of all calls. This signal is an add-on to a pipeline, not a pipeline.

## Hand check: how many false alarms are real

A second reader (a separate AI agent, working blind) judged 370 cases from 2025 by reading titles, descriptions and lot names, without being told which group a case came from (files in `/bulk2/runs/prompthack-viran/work/w3-cancellations/handcheck/`).

| Sample (random, cancellation notices of 2025) | Read | Same purchase coming back | Next routine round (new period or batch) | Different object | Could not tell |
|---|---|---|---|---|---|
| Matches after a whole-procedure failure | 154 | **133 (86%)** | 9 | 4 | 8 |
| Matches after a partial failure (some lots awarded) | 46 | **11 (24%)** | 22 | 8 | 5 |
| Matches after an awarded tender (baseline) | 50 | **7 (14%)** | 28 | 10 | 5 |
| Whole-procedure failures with NO match: the buyer's 10 most similar other calls were read | 80 | 16 had a relaunch after the notice that the rule missed; 4 more had one already out | | 56 none (8 of these buyers published no other call at all) | 4 |

- By lead, whole-procedure failures: matches within 30 days were the same purchase in 74 of 75 cases; 31 to 90 days 29 of 34; 91 to 180 days 20 of 24; 181 to 365 days 10 of 21. Late matches are often next year's routine purchase.
- With the cautious filter: 47 of 49 matches were the same purchase.
- The rule also misses real relaunches: the title was rewritten, shortened or the lots were regrouped (16 of the 80 unmatched cases, published 1 to 364 days after the notice).
- **Scaled picture for 2025, whole-procedure failures (the only two scaled figures in this file):** 25,468 notices; 3,916 had the new call already out; 21,552 left to predict, of which the rule matched 7,055 (32.7%). Applying the sample shares (133 of 154 matches real; 16 of 80 non-matches really relaunched) gives about 8,992 real relaunches, or about 42% of predictions. So about 58 in 100 whole-procedure cancellations do not come back on TED within a year. "Could not tell" cases were counted as not coming back.
- The baseline shrinks much more under the same reading (7 of 50 real), so the true gap between cancelled and awarded tenders is wider than the tables show.
- Where the others go, by the machine rule (2024 and 2025, whole-procedure failures, 50,754 notices): 8,250 new call already out; 13,541 new call within a year; 1,330 no call but a contract awarded without competition under the same title (negotiated procedure without a call); 27,633 nothing found on TED. "Nothing found" includes purchases that dropped below the EU threshold and were re-run on a national portal only, which TED cannot show.

## By sector

Cancellation notices 2024 and 2025. The left block is the one to use (no lot awarded).

| Sector | Predictions (no lot awarded) | New call within 90 days | within 365 days | Lead: median (quartiles) | Hand check: real of matches read | Predictions (some lots awarded) | New call within 365 days | Hand check | Baseline (awarded): 90 / 365 days |
|---|---|---|---|---|---|---|---|---|---|
| Medical equipment and supplies (CPV 33) | 4,272 | 24.8% | **35.7%** | 36 days (12 to 117) | 14 of 22 | 9,031 | 26.2% | 4 of 21 | 3.4% / 9.6% |
| Laboratory and measuring instruments (CPV 38) | 1,143 | 31.1% | **38.2%** | 28 days (7 to 74) | 6 of 7 | 627 | 16.3% | none sampled | 0.9% / 2.6% |
| Construction works (CPV 45) | 5,948 | 22.2% | **28.6%** | 25 days (8 to 81) | 19 of 20 | 1,302 | 6.2% | 2 of 2 | 2.2% / 5.5% |
| Design and engineering services (CPV 71) | 4,213 | 22.4% | **26.8%** | 23 days (8 to 59) | 9 of 9 | 858 | 7.3% | 1 of 1 | 0.8% / 2.3% |
| IT (CPV 48, 72, 302) | 4,017 | 22.9% | **28.4%** | 27 days (9 to 68) | 9 of 11 | 1,085 | 16.2% | 0 of 3 | 0.6% / 2.8% |
| Health and social services (CPV 85) | 913 | 21.9% | **29.9%** | 35 days (10 to 101) | 2 of 2 | 284 | 16.9% | none sampled | 1% / 3.3% |
| Everything else | 21,998 | 25.2% | **33.3%** | 28 days (8 to 87) | 74 of 83 | 11,985 | 16.2% | 4 of 19 | 1.2% / 7% |

- Medical is where the filter matters most: 11,947 of 17,384 medical no-winner notices are partial failures (multi-lot supply tenders for medicines and consumables where a few lots get no bid). Those matches are mostly the next supply round. Whole-procedure failures in medical and laboratory equipment behave like every other sector, with a slightly better hit rate.
- By type of contract (all no-winner notices): supplies 28.1% within a year (median lead 48 days), services 26.4% (34 days), works 24.6% (25 days).

## By country

Procedures with no lot awarded, cancellation notices 2024 and 2025, countries with at least 300 such notices. The last two columns are over all no-winner notices and the awarded baseline.

| Country | Predictions | New call within 90 days | within 365 days | Median lead | All no-winner notices, 365 days | Baseline (awarded), 365 days |
|---|---|---|---|---|---|---|
| Romania | 1,933 | 42.2% | **54.8%** | 31 days | 37.4% | 10.7% |
| Latvia | 1,409 | 39.0% | **47.3%** | 22 days | 44% | 12.2% |
| Czechia | 2,795 | 36.6% | **46.8%** | 27 days | 43.5% | 7% |
| Poland | 5,597 | 31.0% | **41.6%** | 26 days | 34.6% | 17.5% |
| Hungary | 988 | 26.5% | **39.3%** | 39 days | 31.1% | 8.6% |
| Estonia | 525 | 29.5% | **39.0%** | 32 days | 30.9% | 8.3% |
| Bulgaria | 3,228 | 24.0% | **35.7%** | 42 days | 35.2% | 8.2% |
| Slovakia | 749 | 28.2% | **34.8%** | 24 days | 32.2% | 8.1% |
| Lithuania | 1,547 | 29.2% | **34.2%** | 23 days | 28% | 4.3% |
| Austria | 604 | 27.3% | **33.3%** | 23 days | 31.3% | 3.7% |
| Slovenia | 592 | 25.8% | **32.4%** | 35 days | 23.9% | 6.9% |
| Norway | 785 | 24.8% | **30.8%** | 18 days | 28.9% | 2.2% |
| Spain | 2,775 | 19.7% | **30.2%** | 51 days | 25.3% | 3.1% |
| Denmark | 863 | 25.4% | **29.3%** | 13 days | 26% | 1.3% |
| Finland | 1,265 | 25.2% | **28.4%** | 13 days | 24.9% | 1.6% |
| Sweden | 1,740 | 22.4% | **27.4%** | 22 days | 23.9% | 1.3% |
| Germany | 6,710 | 20.0% | **25.3%** | 25 days | 22.1% | 5.5% |
| Malta | 403 | 18.4% | **23.8%** | 40 days | 21.9% | too few |
| Greece | 275 | 18.2% | **21.8%** | 14 days | 14.4% | 5.6% |
| France | 1,980 | 17.3% | **21.2%** | 20 days | 10.5% | 1.4% |
| Belgium | 1,176 | 15.0% | **19.6%** | 25 days | 14.7% | 1.5% |
| Netherlands | 1,330 | 10.5% | **15.1%** | 37 days | 13.8% | 0.6% |
| Portugal | 401 | 6.5% | **12.0%** | 67 days | 12.7% | 5.7% |
| Ireland | 576 | 8.9% | **11.3%** | 20 days | 10.1% | 0.4% |
| Italy | 1,107 | 6.3% | **8.8%** | 33 days | 6.6% | 1.6% |
| Switzerland | 571 | 3.3% | **3.9%** | 39 days | 3.7% | 0.6% |

- The signal is strong in central and eastern Europe and the Nordics, weak in Italy, Portugal, Switzerland, Ireland and the Netherlands. A low share there does not prove the need is gone: those buyers may relaunch on the national portal only, or under a new title.

## What a supplier learns from the cancelled tender

Counts over the 82,033 no-winner notices of 2024 and 2025.

- **The specification.** The original call is on TED for 64,272 of them (78%), with its documents link. The relaunch usually keeps the same text: that is how the rule finds it.
- **How many bid.** 38,434 notices (47%) state the number of bids on the failed lots: 19,564 had none, 8,102 had one, 10,760 had two or more.
- **Who bid.** Only 4,512 notices (5.5%) name the bidders. It is most common when the reason is insufficient funds (1,139 of 5,502) or one admissible bid (321 of 2,081).
- **The budget.** A stated value is known for 36,635 (45%).
- **Whether the budget moves.** Where both the cancelled call and its relaunch state a value in the same currency (whole-procedure failures), the relaunch keeps the same budget in most cases. After "no bids": 660 of 1,320 unchanged, 391 raised (median raise 31%), 269 lowered. After "all bids rejected": 718 of 1,135 unchanged, 239 raised (median 30%), 178 lowered. After "insufficient funds": 50 of 153 unchanged, 62 raised (median 30%), 41 lowered. When a buyer does raise, it is by about 30%.
- **The number of bids does not change the odds much** (whole-procedure failures, new call within a year): no bids 30.4%, one bid 34.4%, two or three 34.2%, four or more 31.5%. Nor does the size of the contract (euro values only): under 250,000: 23.4%; 250,000 to 1 million: 26.3%; 1 to 5 million: 27.5%; over 5 million: 27.6%.
- **The second attempt fails more often.** Of 10,563 relaunches (signals to May 2025), 6,652 have an award notice and 3,160 (30%) failed again. For repeat calls after an awarded tender: 1,198 of 6,972 (17%) failed. A relaunch is a thin market: fewer rivals, and a buyer under time pressure.
- **Direct award instead of a new call.** After "no bids received" the buyer may negotiate without a call: 988 of 21,844 such notices (4.5%) were followed within a year by a contract awarded without competition under the same title, against 1.56% after awarded tenders. For a supplier that is the case to phone the buyer about at once.

## Cases (both ends fetched live from ted.europa.eu on 28 Nov 2026)

- **Nemocnice Jihlava, příspěvková organizace (Czechia): 3-tesla MRI scanner, third attempt.**
  - What we saw: on 2025-09-30 the buyer published a result notice with no winner ([638957-2025](https://ted.europa.eu/en/notice/-/detail/638957-2025)); reason stated: only one admissible bid; bids received: 1.
  - What we predicted: a new call for the same object from the same buyer within a year.
  - What happened: on 2025-10-10, 10 days later, the new call came out ([667184-2025](https://ted.europa.eu/en/notice/-/detail/667184-2025)); stated budget unchanged at 53,248,275 CZK. The title of the new call says "third announcement": the hospital had already failed before, and each failure was a public notice. (CAN0048 in the pairs file)
- **Kanta-Hämeen hyvinvointialue (Finland): laparoscopy towers for the central hospital.**
  - What we saw: on 2025-07-11 the buyer published a result notice with no winner ([452553-2025](https://ted.europa.eu/en/notice/-/detail/452553-2025)); reason stated: procedural or technical error.
  - What we predicted: a new call for the same object from the same buyer within a year.
  - What happened: on 2025-11-03, 115 days later, the new call came out ([725013-2025](https://ted.europa.eu/en/notice/-/detail/725013-2025)); stated budget raised from 320,000 to 480,000 EUR. (CAN0030 in the pairs file)
- **OSAKIDETZA - Servicio Vasco de Salud - Hospital Universitario Donostia (Spain): breast expanders and implants.**
  - What we saw: on 2025-10-31 the buyer published a result notice with no winner ([721141-2025](https://ted.europa.eu/en/notice/-/detail/721141-2025)); reason stated: all bids rejected.
  - What we predicted: a new call for the same object from the same buyer within a year.
  - What happened: on 2025-11-07, 7 days later, the new call came out ([740124-2025](https://ted.europa.eu/en/notice/-/detail/740124-2025)); stated budget raised from 477,840 to 561,440 EUR. (CAN0053 in the pairs file)
- **SPITALUL CLINIC DE PEDIATRIE SIBIU (Romania): rehabilitation equipment for a children's hospital.**
  - What we saw: on 2025-09-16 the buyer published a result notice with no winner ([605391-2025](https://ted.europa.eu/en/notice/-/detail/605391-2025)); reason stated: no bids received; bids received: 0.
  - What we predicted: a new call for the same object from the same buyer within a year.
  - What happened: on 2025-12-12, 87 days later, the new call came out ([825112-2025](https://ted.europa.eu/en/notice/-/detail/825112-2025)); stated budget raised from 33,613 to 96,714 RON. The new call's own text cites the original call number, so this pair is joined by an exact identifier. (CAN0043 in the pairs file)
- **Servica Oy (Finland): transcatheter heart valve kits.**
  - What we saw: on 2025-03-05 the buyer published a result notice with no winner ([144718-2025](https://ted.europa.eu/en/notice/-/detail/144718-2025)); reason stated: buyer reviewed its own decision.
  - What we predicted: a new call for the same object from the same buyer within a year.
  - What happened: on 2025-03-13, 8 days later, the new call came out ([162292-2025](https://ted.europa.eu/en/notice/-/detail/162292-2025)). (CAN0005 in the pairs file)
- **Statutární město Hradec Králové (Czechia): automatic bicycle parking house (design and build).**
  - What we saw: on 2025-04-04 the buyer published a result notice with no winner ([219280-2025](https://ted.europa.eu/en/notice/-/detail/219280-2025)); reason stated: only one admissible bid; bids received: 1.
  - What we predicted: a new call for the same object from the same buyer within a year.
  - What happened: on 2025-06-03, 60 days later, the new call came out ([357422-2025](https://ted.europa.eu/en/notice/-/detail/357422-2025)); stated budget raised from 18,000,000 to 26,000,000 CZK. (CAN0096 in the pairs file)
- **ΥΠΟΥΡΓΕΙΟ ΠΡΟΣΤΑΣΙΑΣ ΤΟΥ ΠΟΛΙΤΗ (Greece): upgrade of the automated fingerprint identification system.**
  - What we saw: on 2025-10-06 the buyer published a result notice with no winner ([652308-2025](https://ted.europa.eu/en/notice/-/detail/652308-2025)); reason stated: all bids rejected; bids received: 2.
  - What we predicted: a new call for the same object from the same buyer within a year.
  - What happened: on 2026-01-29, 115 days later, the new call came out ([64771-2026](https://ted.europa.eu/en/notice/-/detail/64771-2026)); stated budget unchanged at 8,467,742 EUR. (CAN0154 in the pairs file)
- **SIDELEC Réunion (France): sports lighting renovation.**
  - What we saw: on 2025-08-22 the buyer published a result notice with no winner ([550062-2025](https://ted.europa.eu/en/notice/-/detail/550062-2025)); reason stated: other reason.
  - What we predicted: a new call for the same object from the same buyer within a year.
  - What happened: on 2025-09-12, 21 days later, the new call came out ([595613-2025](https://ted.europa.eu/en/notice/-/detail/595613-2025)). The new call's own text cites the cancellation notice number and the original call number, so this pair is joined by an exact identifier. (CAN0142 in the pairs file)

Two false alarms from the hand-read sample (signal fetched live; nothing followed):

- **МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ - ТЪРГОВИЩЕ АД (Bulgaria): mobile C-arm X-ray unit for a general hospital.**
  - What we saw: a no-winner notice on 2025-05-12 ([300873-2025](https://ted.europa.eu/en/notice/-/detail/300873-2025)); reason stated: insufficient funds (bids over budget); budget 520,000 BGN.
  - What we predicted: a new call within a year.
  - What happened: nothing. The buyer published 1 other call on TED in the next 365 days and none is for this object.
- **Université de Caen Normandie (France): gamma spectrometer.**
  - What we saw: a no-winner notice on 2025-09-23 ([621563-2025](https://ted.europa.eu/en/notice/-/detail/621563-2025)); reason stated: all bids rejected.
  - What we predicted: a new call within a year.
  - What happened: nothing. The buyer published 60 other calls on TED in the next 365 days and none is for this object.

## The verified pairs

`w3-cancellations-pairs.csv`: **176 pairs**, columns as in `submission/proof_table.csv`.

- Every pair was read by hand as the same purchase and then checked from the two notices fetched live from ted.europa.eu on 28 Nov 2026: the signal is a result notice with at least one lot "closed, no winner"; the tender is a call for competition of another procedure, from the same buyer, published later. All 176 passed.
- 56 are medical or laboratory (CPV 33 or 38); 23 countries. Lead: median 24 days (quartiles 9 to 72); 143 with at least 7 days, 81 with at least 30.
- In 5 pairs the new call's own text cites the cancelled notice or the original call by number (an exact identifier). For the rest the join is the one-sentence rule plus the hand reading. We found no field in the notices that links a relaunch to the procedure it replaces.
- They come from the random samples above plus 40 extra medical and laboratory matches, so they are not hand-picked winners; the ones judged "next round", "different" or "unclear" were left out.
- Finland and Norway: a further 3,806 pairs from the national portals, both ends checked live, in `w3-cancellations-nordic-pairs.csv` (rule: same buyer ID and identical title).

## Open predictions

`w3-cancellations-open-predictions.csv`: 654 medical and laboratory procedures (CPV 33, 38) cancelled between 29 Aug and 27 Nov 2026 with no lot awarded and no relaunch or direct award seen yet; 102 of them pass the cautious filter. Across all sectors there are 5,290 such open cancellations from the last 90 days (1,117 cautious), and 17,800 from the last 365 days (3,708 cautious). Expected share that comes true: see the tuning table (about 4 in 10 for cautious, 1 in 3 for balanced).

## Viran's dataset

- **Its cancellation notices.** The dataset has 237 notices typed "cancellation" (TED 66, Doffin 54, Hilma 53, 12 other portals 64), dated from Nov 2016 to 25 Nov 2026.
  - TED (66, all from 2 Dec 2025 on, so none has a full year behind it yet): 35 are in our cancellation table (32 have a lot with no winner; 4 are withdrawn calls). Of those 35: new call already out for 5, relaunched after the notice for 9 (median lead 33 days), nothing yet for 21. The other 31 are ordinary award notices in which every lot has a winner (the dataset's own raw field "winner-selection-status" says "selec-w"), so the dataset's "cancellation" label is not reliable for TED. In the other direction, 792 TED notices that the dataset types as "award" contain a lot closed with no winner: those are real cancellation signals already sitting in Viran's data under another label. The safe test is the lot outcome field, not the notice type.
  - Hilma (53): 26 relaunched, 4 already relaunched, 22 still inside the window, 1 none in 365 days. Doffin (54): 24, 2, 22 and 6. (Details in the Nordic file.)
- **Its tenders.** Of the 8,615 tenders in the dataset (2,917 medical or laboratory):
  - TED-sourced (1,614): 112 are a call that the rule links to an earlier cancellation notice by the same buyer (wide setting; 35 medical or laboratory; median lead 38.5 days).
  - National-portal tenders (7,001): 219 follow a TED cancellation by a buyer of exactly the same name with a title 92% alike, 1 to 365 days earlier (110 medical or laboratory; median lead 35 days, quartiles 14 to 91; 185 with at least 7 days' lead, 118 with at least 30). Hilma leads with 49, then Hungary 21, Lithuania 20, Romania 19, Latvia 17.
  - Together 331 of 8,615 (3.8%), and 145 of 2,917 medical or laboratory tenders (5.0%). This is a floor: buyer names differ between portals. List: `/bulk2/runs/prompthack-viran/work/w3-cancellations/ds_viran.json`.

## Finland and Norway on the national portals

Full report: `w3-cancellations-nordic.md` (same folder). Same question, different data, strict rule (same buyer ID, identical title after normalisation).

| | Cancelled procedures | New call already out (no lead) | New call within 30 days | 90 days | 180 days | 365 days | Lead: median (quartiles) | Baseline (awarded), 90 / 365 days |
|---|---|---|---|---|---|---|---|---|
| Finland, Hilma, Sept 2018 to Nov 2026 | 7,250 | 15.8% | 22.9% | 28.7% | 31.7% | 32.8% (1,947 of 5,943) | 14 days (4 to 41) | 0.2% / 1.4% (33,505 awards) |
| Norway, Doffin, 2017 to Nov 2026 | 7,958 | 7.1% (of 2,439 with a procedure number) | 12.2% | 15.6% | 17.3% | 18.3% (1,302 of 7,121) | 15 days (5 to 52) | 0.1% / 0.5% (29,678 awards) |

- By reason, new call within 365 days: procedural error, review or court 38.3% in Finland (median lead 12 days) and 27.1% in Norway; too expensive or over budget 26.3% (50 days) and 16.7% (67 days); no bids 18.0% and 13.6%.
- Insufficient funds is rare there too: 131 of 2,968 Finnish eForms cancellations (4.4%); procedural error is 42.1%.
- Sector, 365 days: Finland medical 36.1%, construction 27.0%, IT 30.3%, rest 34.4%; Norway 20.4%, 17.3%, 18.1%, 18.5%.
- Small tenders below the EU threshold come back a little more often in Finland (36.7%) than EU-level ones (31.3%). TED never sees those.
- Bidders are named in only 11 of 2,968 Finnish eForms cancellations; a bid count in 1,991; a value in 30.2% of all.
- 381 open Finnish predictions (36 medical): `/bulk2/runs/prompthack-viran/work/w3-cancellations/nordic/data/open_predictions_fi.csv`.

## United States (SAM.gov)

Full report: `w3-cancellations-us.md` (same folder); 1,148 pairs with both ends fetched live in `w3-cancellations-us-pairs.csv` (76 joined by an exact link where the new notice quotes the old number; 126 medical).

- **Cohort:** 3,613 federal solicitations cancelled before award, 1 Oct 2019 to 30 Sep 2025, out of 947,395 solicitations.
- **Rule:** a new solicitation number from the same office sharing at least 60% of the title words.
- **How often:** 12.8% within 30 days, 19.5% within 90, 23.1% within 180, 26.8% within 365 (968 cases). **Baseline** (the same rule in the year before the tender existed): 4.5%, 7.5%, 9.7%, 12.7%. A cancellation roughly doubles the chance; the gap is narrower than in Europe because US offices re-buy the same items all the time.
- **Lead:** median 35 days (quartiles 8 to 102); 79.3% of relaunches give at least 7 days, 52.7% at least 30. In 368 cases (10.2%) a similar solicitation was already out on or before the cancellation date.
- **Reason, relaunched within 365 days:** notice says it will be re-solicited 36.7% (909 cases); protest 34.6% (26); requirement rewritten 30.1% (282); no acceptable bids 26.7% (45); price or budget 16.2% (111); notice says it will not be re-solicited 0% (13). Budget is the weakest stated reason there, not the strongest.
- **Tuning:** cautious 896 predictions, 37.3% true (placebo 9.6%); balanced 1,142, 34.4%; wide 3,613, 26.8%. They catch 0.049%, 0.063% and 0.266% of all new solicitations.
- **Medical:** Veterans Affairs 27.6% against a 9.7% placebo (1,318 cases); medical and instrument product codes 24.8% against 10.6% (440 cases, median lead 21 days); cautious on medical codes 42.2% of 116.
- **Where it adds nothing:** IT (21.0% against 17.1% placebo) and the Defense Logistics Agency (33.8% against 29.3%).
- **What a supplier learns:** the specification usually (attachments on 1,141 of 1,158 cancelled solicitations fetched), the budget rarely (416 of 3,613), who bid almost never (33).
- SAM's own "cancelled" flag was false on every cancellation notice fetched, so it cannot be used; the notices have to be read.

## Limits

- The rule needs the relaunch to keep nearly the same title and CPV on TED. The hand check puts numbers on both errors: 14% of matches after a whole-procedure failure are not the same purchase, and 20% of non-matches were in fact relaunched.
- A relaunch below the EU threshold, or on a national portal only, is invisible here. The Finnish portal count (32.8% under an identical-title rule) is higher than Finland's TED count for all no-winner notices (24.9%), in line with that.
- Partial failures were matched at notice level, not lot by lot. A failed lot that returns inside a bigger new tender is missed, and a routine next round is sometimes counted. That is why the advice is to drop them, not that they never return.
- The cancellation notice is the last and latest sign. For 18% of notices the new call is already out. Buyers often tell bidders weeks earlier by letter; that is not public.
- "Reason" is the buyer's own code. "Other" covers 19% of notices and hides real reasons in free text; it was not parsed.
- 2023 uses the old TED forms, which do not carry a reason code or a procedure number; they are shown only as a check that the pattern is not new.

## Files and how to rerun

- Scripts, in order: `extract.py` and `extract_all.sh` (re-read result notices from the raw TED packages), `build.py` (signals, baseline, calls, candidate pairs), `rates.py` (all rate tables), `extras.py` (tuning, supplier facts), `handcheck_build.py` (samples), `verify_pairs.py` (live fetch of both ends), `make_pairs.py` (the CSV), `final_stats.py`, `sector_whole.py`, `ds_viran.py`. Run with `/bulk2/runs/prompthack-viran/venv/bin/python -I <script>`.
- Numbers: `rates.json`, `extras.json`, `final_stats.json`, `sector_whole.json`, `ds_viran.json`, `pairs_stats.json` in `/bulk2/runs/prompthack-viran/work/w3-cancellations/`; tables in `w3c.duckdb` there.
- Hand check: `handcheck/P_pairs.jsonl`, `P_verdicts.csv`, `B_unmatched.jsonl`, `B_verdicts.csv`; live copies of the fetched notices in `live/`.
