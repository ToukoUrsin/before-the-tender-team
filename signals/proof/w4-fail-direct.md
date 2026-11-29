# Failed tenders that are then bought without a call (lane w4-fail-direct)

Status: 28 Nov 2026 22:12 UTC. Numbers are measured on our full copy of TED. Bench cards in: 12 of 12. Evidence bundles written: 440 hits, 144 misses.

Words used. **Failed tender** = a result notice on TED in which no lot got a winner ("whole failure"; if only some lots failed we say "partial"). **Award without a call** = a contract award notice of a negotiated procedure without prior publication, an award without prior publication, or a voluntary ex-ante transparency notice (the buyer says in advance it will award directly). **Legal ground** = the reason the buyer must give for skipping the call; two of the coded reasons are "no tenders or no suitable tenders in an earlier procedure" and "only irregular or unacceptable tenders in an earlier procedure". **Baseline** = the same thing counted after ordinary awarded tenders of the same buyers.

Data: every result notice 1 Jan 2024 to 27 Nov 2025, so each has a full year behind it: 50,754 whole failures, 31,279 partial failures, 341,883 awarded tenders of the same buyers. Award side: all 108,680 procedures without a call on TED 2023 to 27 Nov 2026. The legal ground and the "previous procedure" field come from the TED search API (69,998 notices, June 2023 to Nov 2026).

One thing to keep in mind: what "happened" here is an award notice, not a call. Nobody can bid on it. The value of the rule is the weeks between the failed notice and that award, when the buyer is negotiating directly.

## The short answer

- **The guess was mostly wrong.** Lane w4-cancel-deep guessed that failed tenders which never come back as a call are bought by direct award. On TED that explains only a few per cent. Any award without a call from the same buyer in the same product class (4-digit CPV) within a year follows 12.5% of whole failures, but it also follows 11.9% of awarded tenders. No lift: buyers who award directly do it anyway.
- **The strict version works but is small.** Same buyer, same product class, near-identical title, and the award's own legal ground says the earlier tender failed: 1,212 of 50,754 whole failures (2.4%) within a year, against 588 of 341,883 (0.17%) after an awarded tender. That is 13.9 times the baseline. Half of them come within 80 days. The title test moves the number: titles roughly alike (our first run) 3.3% against 0.57%; near-identical (what we report) 2.4% against 0.17%; letter for letter the same 1.5% against 0.07%. The tighter the test, the higher the lift and the fewer the cases.
- **The stated reason is the lever.** Nobody bid (11,864 tenders): 4.8% strict, 11.2% if we drop the title test (any award in the product class that cites a failed tender), 6.7% on the title alone. All bids rejected (8,731): 4.1% strict. Bids over the budget (3,961): 1.5%. Change of needs (4,902): 0.3%. A direct award after "too expensive" is rare: the law allows it only when the terms stay the same, and the price was the problem.
- **Where the 50,754 whole failures went** (each counted once, first match wins): new call already out on the day of the result notice 8,250 (16.3%); new call within a year 13,541 (26.7%); no new call but an award without a call that names the failure (strict rule or exact identifier) 932 (1.8%); no new call and a weaker match (near-identical title without the ground, or the failure ground without the title) 1,553 (3.1%); nothing on TED 26,478 (52.2%). So a direct award explains 1.8% to 4.9% of all whole failures, not the bulk of the ones that never return. 403 of the 1,335 strict direct awards came together with a new call (part re-tendered, part negotiated).
- **The other way round it is strong.** Take the 5,256 awards without a call published in 2025 and 2026 whose legal ground is "the earlier procedure failed". For 3,381 (64.3%) a failed result notice of the same buyer in the same product class was on TED before the award; for 2,033 (38.7%) with a near-identical title or the exact identifier. The failed notice was public a median 54 days before the award notice. A supplier who reads failed result notices sees two thirds of these direct awards coming.
- **Does the direct award name the failed procedure? In one case in five, and in Bulgaria always.** Of 6,948 such awards since 2024, 1,356 (19.5%) fill the field "identifier of the previous procedure that justifies direct award". 811 of those identifiers are the procedure identifier of a failed result notice in our copy: an exact join, no guessing. Share of awards with the field filled: Bulgaria 100% of 752, Czechia 28% of 148, Estonia 24% of 103, Finland 19% of 173, Poland 16% of 2,094, Germany 5% of 1,706, Slovenia 0% of 234, Latvia 0% of 175. It is rising: 2024 14%, 2025 20%, 2026 22%.
- **How much time the supplier has.** Where the award notice gives the contract date (310 of 1,034 strict hits), the contract was signed a median 54 days after the failed notice, and the award notice followed 29 days after the signature. In 40 of 310 (12.9%) the contract was already signed when the failed notice came out. So the rule is "call this week", not "watch for a notice".
- **Single failed lots are almost never visible as direct awards.** 130,108 lots without a winner inside tenders where other lots were awarded: a later award without a call matching the lot's own title follows 0.7% (0.4% strict), against 0.3% (0.1%) for the awarded lots of the same tenders.
- **Framework call-offs cannot be measured on TED.** Orders under an existing framework are not published as notices. That route stays untested here.

**The supplier's rule, with the numbers:**

- "A tender failed because nobody bid: the buyer awards the same thing without a call within 90 days in 2.7% of cases, within 180 days in 4.1%, within a year in 4.8% (strict match; 5.8% / 8.8% / 11.2% if any award in the product class that cites a failed tender counts). After an ordinary award: 0.09% / 0.13% / 0.17%. Call the buyer now."
- Nobody bid, strict, within a year, by country: Latvia 11.4% of 263 (median 93 days); Poland 8.5% of 2,250 (median 47 days); Bulgaria 6.7% of 1,032 (median 96 days); Germany 5.8% of 2,524 (median 100 days); Netherlands 5.6% of 286 (median 116 days); Czechia 3.5% of 947 (median 97 days); France 2.2% of 185 (median 79 days); Spain 1.6% of 1,045 (median 140 days); Lithuania 1.0% of 307 (median 102 days); Sweden 0.6% of 170 (median 227 days); Italy 0.1% of 839 (median 80 days); Romania 0.0% of 492. Use it in the top countries only.

**Bench verdicts** (the bench matches on buyer, product class and the first 100 characters of the title within 180 days, without the legal ground; second run, see section 10):

- PARTIAL: nobody bid in Poland, Bulgaria or Latvia (7.5% of 4,627, 10.37 times random days, median lead 42 days); nobody bid in seven countries (7.1% of 6,000, 14.13 times random days, median lead 56 days); nobody bid, all countries (4.8% of 6,000, 17.39 times random days, median lead 62 days); nobody bid, construction works (5.6% of 1,634, 36.56 times random days, median lead 90 days); nobody bid, medical or laboratory (4.5% of 2,656, 8.52 times random days, median lead 36 days); exact identifier, all countries (0.4% of 6,000, median lead 58 days); exact identifier, Bulgaria (5.9% of 5,378, median lead 67 days).
- DEAD: any whole failure (2.8% of 6,000, 13.75 times random days, median lead 69 days); failed construction works (2.8% of 6,000, 45.57 times random days, median lead 87 days); failed medical or laboratory (2.8% of 6,000, 10.04 times random days, median lead 47 days); failed IT (2.9% of 6,000, 25.46 times random days, median lead 54 days); some lots failed (1.0% of 6,000, 7.15 times random days, median lead 37 days).
- DEAD here means the hit rate is surely under 5%. Each of those rules is still 7 to 46 times more likely than on a random day; it is rare, not wrong.

## 1. How it was measured

- Signal: the first result notice of a procedure with at least one lot closed without a winner (eForms notices, 1 Jan 2024 on). Whole and partial failures are kept apart. The stated reason is the coded reason in the notice (no tenders received, all tenders rejected, insufficient funds, change of needs, procedural error, only one admissible tender, other).
- What we look for: a notice of a different procedure, from the same buyer (same registration number), published after the failed notice, that is an award without a call. A voluntary ex-ante notice and the later award notice of one procedure count once, at the earlier date.
- Five match levels, from loose to exact:
  1. **Product class**: same 4-digit CPV class.
  2. **Same title**: product class and a near-identical title. Digits and case are ignored; at most one character in ten may differ, or one title contains the other whole.
  3. **Failure ground**: product class and the award's coded legal ground is one of the two "earlier procedure failed" codes.
  4. **Strict**: same title and failure ground together. This is the level we report as the rule.
  5. **Exact**: the award quotes the failed procedure's identifier in the field "previous procedure" (any CPV, any title).
- Baseline: awarded tenders of the same buyers, same period, same five tests.
- A correction we made on the way. Our first run called two titles the same when they were 0.85 alike on a measure that rewards a shared beginning. Reading our own evidence bundles showed that this lets through different purchases of one buyer that open with the same words (one bank's loans for two different regions, one hospital's drug lots). All counts here use the tighter test. For whole failures the strict level then falls from 3.3% to 2.4%, and the baseline falls more, from 0.57% to 0.17%. With letter-for-letter the same titles: 1.5% against 0.07%. The true figure lies between the near-identical and the roughly-alike count: buyers do reword a title when they go direct.
- Not counted as a hit: an award without a call published on or before the day of the failed notice, up to 180 days back (1,044 of 50,754 whole failures at the failure-ground level, 178 at the strict level, 13 by exact identifier). There the buyer had already bought when the failed notice came out.
- Limits: the legal ground is coded for 56,762 of the 69,264 eForms notices without a call since 2024, so the strict level undercounts a little. Purchases below the EU threshold and framework call-offs are not on TED at all.

## 2. All failures against the baseline

Share followed by an award without a call from the same buyer:

| | Tenders | Same title, 90 / 180 / 365 days | Failure ground, 180 / 365 days | Strict, 30 / 90 / 180 / 365 days | Median days (strict) | Exact identifier, 365 days |
|---|---|---|---|---|---|---|
| Whole failure (no lot awarded) | 50,754 | 2.11% / 3.11% / 3.69% | 4.57% / 6.22% | 0.41% / 1.30% / 1.99% / 2.39% | 80 | 0.59% |
| Partial failure (some lots failed) | 31,279 | 0.74% / 0.96% / 1.24% | 3.52% / 4.95% | 0.21% / 0.45% / 0.63% / 0.83% | 80 | 0.16% |
| Baseline: awarded tender, same buyers | 341,883 | 0.72% / 0.91% / 1.30% | 2.05% / 3.12% | 0.04% / 0.09% / 0.13% / 0.17% | 86 | 0.04% |

Loose level for comparison (any award without a call in the product class within 365 days): whole failures 12.5%, partial 9.6%, awarded 11.9%. It does not separate failed from awarded tenders, so we drop it.

Holds over time (strict, 180 days): whole failures of 2024 1.6% of 25,286, of 2025 2.4% of 28,041, of Jan to May 2026 2.3% of 11,414; awarded tenders 0.12%, 0.14%, 0.16%. The rate rises as more buyers code the legal ground.

## 3. By stated reason (whole failures)

| | Tenders | Same title, 90 / 180 / 365 days | Failure ground, 180 / 365 days | Strict, 30 / 90 / 180 / 365 days | Median days (strict) | Exact identifier, 365 days |
|---|---|---|---|---|---|---|
| Other or not stated | 14,351 | 1.1% / 1.7% / 2.1% | 2.4% / 3.5% | 0.3% / 0.5% / 0.8% / 1.1% | 94 | 0.1% |
| Nobody bid | 11,864 | 3.9% / 5.8% / 6.7% | 8.8% / 11.2% | 0.8% / 2.7% / 4.1% / 4.8% | 76 | 1.1% |
| All bids rejected | 8,731 | 3.3% / 4.8% / 5.6% | 6.3% / 8.4% | 0.7% / 2.4% / 3.6% / 4.1% | 75 | 1.5% |
| Change of needs | 4,902 | 0.3% / 0.5% / 0.7% | 1.9% / 2.9% | 0.0% / 0.1% / 0.1% / 0.3% | 224 | 0.0% |
| Bids over the budget (insufficient funds) | 3,961 | 2.3% / 3.1% / 3.6% | 3.1% / 4.2% | 0.2% / 0.7% / 1.2% / 1.5% | 95 | 0.1% |
| Procedural or technical error | 3,526 | 0.8% / 1.1% / 1.3% | 1.2% / 2.3% | 0.0% / 0.1% / 0.3% / 0.5% | 146 | 0.1% |
| Only one admissible bid | 1,738 | 0.5% / 0.6% / 1.0% | 1.0% / 2.0% | 0.0% / 0.2% / 0.3% / 0.7% | 226 | 0.0% |
| Several reasons | 1,681 | 1.1% / 2.2% / 2.9% | 7.1% / 10.1% | 0.2% / 0.8% / 1.7% / 2.1% | 118 | 1.5% |

Reading: "nobody bid" and "all bids rejected" are the two cases where the directive lets the buyer negotiate without a new call, and they carry the signal. After "over budget", "change of needs" or an error the buyer almost never goes direct.

Partial failures by reason (the tender had awarded lots too):

| | Tenders | Same title, 90 / 180 / 365 days | Failure ground, 180 / 365 days | Strict, 30 / 90 / 180 / 365 days | Median days (strict) | Exact identifier, 365 days |
|---|---|---|---|---|---|---|
| Nobody bid | 9,980 | 1.1% / 1.3% / 1.7% | 5.4% / 7.3% | 0.3% / 0.6% / 0.9% / 1.1% | 55 | 0.3% |
| Other or not stated | 7,070 | 0.5% / 0.7% / 0.8% | 1.6% / 2.4% | 0.1% / 0.3% / 0.4% / 0.5% | 70 | 0.0% |
| All bids rejected | 6,109 | 0.5% / 0.8% / 1.0% | 2.6% / 3.6% | 0.2% / 0.4% / 0.6% / 0.7% | 75 | 0.2% |
| Several reasons | 5,188 | 1.0% / 1.3% / 1.7% | 4.6% / 6.7% | 0.3% / 0.6% / 0.8% / 1.3% | 102 | 0.2% |
| Bids over the budget (insufficient funds) | 1,541 | 0.5% / 0.5% / 0.8% | 2.5% / 4.2% | 0.1% / 0.2% / 0.3% / 0.4% | 102 | 0.0% |
| Change of needs | 723 | 0.0% / 0.1% / 0.3% | 1.0% / 1.9% | 0.0% / 0.0% / 0.1% / 0.1% | 141 | 0.0% |

## 4. By sector (whole failures)

All reasons:

| | Tenders | Same title, 90 / 180 / 365 days | Failure ground, 180 / 365 days | Strict, 30 / 90 / 180 / 365 days | Median days (strict) | Exact identifier, 365 days |
|---|---|---|---|---|---|---|
| Construction works (45) | 7,080 | 2.1% / 3.7% / 4.4% | 5.6% / 7.9% | 0.2% / 1.3% / 2.3% / 2.7% | 96 | 0.6% |
| Construction materials and machinery (44, 43) | 1,060 | 1.3% / 1.8% / 2.1% | 2.1% / 2.7% | 0.3% / 1.1% / 1.6% / 1.9% | 78 | 0.8% |
| Design and engineering (71) | 4,904 | 1.8% / 3.0% / 3.7% | 6.6% / 8.9% | 0.2% / 1.0% / 1.9% / 2.2% | 97 | 0.6% |
| Medical (33) | 5,437 | 2.3% / 3.3% / 3.9% | 8.4% / 11.8% | 0.8% / 1.8% / 2.5% / 3.1% | 64 | 0.8% |
| Laboratory and measuring (38) | 1,362 | 2.6% / 3.9% / 4.3% | 5.4% / 6.6% | 0.7% / 2.0% / 3.0% / 3.3% | 62 | 0.6% |
| IT (48, 72, 302) | 4,597 | 2.1% / 2.8% / 3.3% | 3.9% / 6.0% | 0.4% / 1.2% / 1.7% / 2.1% | 74 | 0.4% |
| Transport (34, 60, 63) | 4,762 | 1.9% / 2.6% / 3.1% | 3.2% / 4.1% | 0.3% / 1.1% / 1.6% / 2.0% | 78 | 0.7% |
| Energy (09, 65, 31) | 1,919 | 3.4% / 4.4% / 5.3% | 3.3% / 4.3% | 0.4% / 1.5% / 2.1% / 2.7% | 78 | 0.6% |
| Everything else | 19,633 | 2.1% / 2.9% / 3.5% | 3.4% / 4.3% | 0.4% / 1.2% / 1.8% / 2.2% | 76 | 0.5% |

Baseline, awarded tenders of the same buyers:

| | Tenders | Same title, 90 / 180 / 365 days | Failure ground, 180 / 365 days | Strict, 30 / 90 / 180 / 365 days | Median days (strict) | Exact identifier, 365 days |
|---|---|---|---|---|---|---|
| Construction works (45) | 52,903 | 0.16% / 0.21% / 0.32% | 2.39% / 3.90% | 0.02% / 0.03% / 0.04% / 0.06% | 88 | 0.03% |
| Construction materials and machinery (44, 43) | 6,308 | 0.33% / 0.36% / 0.41% | 0.36% / 0.51% | 0.02% / 0.02% / 0.02% / 0.02% | 3 | 0.03% |
| Design and engineering (71) | 35,850 | 0.43% / 0.52% / 0.68% | 3.63% / 5.27% | 0.04% / 0.06% / 0.08% / 0.10% | 40 | 0.09% |
| Medical (33) | 36,259 | 3.02% / 3.61% / 4.32% | 5.76% / 8.03% | 0.14% / 0.30% / 0.50% / 0.67% | 104 | 0.10% |
| Laboratory and measuring (38) | 8,694 | 0.14% / 0.23% / 0.37% | 1.81% / 2.99% | 0.03% / 0.05% / 0.09% / 0.13% | 136 | 0.05% |
| IT (48, 72, 302) | 31,928 | 0.20% / 0.34% / 0.74% | 1.09% / 2.10% | 0.01% / 0.02% / 0.02% / 0.03% | 71 | 0.02% |
| Transport (34, 60, 63) | 24,263 | 0.35% / 0.47% / 0.80% | 1.06% / 2.02% | 0.02% / 0.05% / 0.08% / 0.12% | 102 | 0.05% |
| Energy (09, 65, 31) | 13,497 | 1.07% / 1.41% / 2.79% | 0.45% / 0.64% | 0.01% / 0.05% / 0.07% / 0.10% | 92 | 0.04% |
| Everything else | 132,181 | 0.60% / 0.80% / 1.21% | 1.13% / 1.72% | 0.05% / 0.10% / 0.13% / 0.16% | 76 | 0.03% |

Nobody bid, by sector:

| | Tenders | Same title, 90 / 180 / 365 days | Failure ground, 180 / 365 days | Strict, 30 / 90 / 180 / 365 days | Median days (strict) | Exact identifier, 365 days |
|---|---|---|---|---|---|---|
| Construction works (45) | 1,352 | 4.0% / 7.5% / 8.8% | 11.5% / 15.8% | 0.4% / 2.5% / 4.4% / 5.1% | 91 | 0.8% |
| Construction materials and machinery (44, 43) | 199 | 4.5% / 5.0% / 6.0% | 5.0% / 7.5% | 0.0% / 3.5% / 4.0% / 5.0% | 66 | 1.5% |
| Design and engineering (71) | 1,133 | 3.6% / 6.5% / 8.1% | 12.1% / 16.8% | 0.4% / 2.4% / 4.5% / 5.7% | 105 | 1.1% |
| Medical (33) | 1,761 | 4.5% / 6.4% / 7.3% | 14.3% / 17.8% | 1.6% / 3.6% / 5.0% / 5.8% | 62 | 1.2% |
| Laboratory and measuring (38) | 321 | 5.0% / 7.8% / 8.1% | 9.0% / 9.7% | 0.9% / 4.4% / 6.5% / 6.9% | 56 | 1.6% |
| IT (48, 72, 302) | 780 | 4.7% / 6.7% / 7.9% | 10.1% / 12.7% | 1.0% / 2.8% / 4.2% / 5.4% | 79 | 1.2% |
| Transport (34, 60, 63) | 1,325 | 2.6% / 3.7% / 4.5% | 4.7% / 6.0% | 0.4% / 1.8% / 2.6% / 3.2% | 78 | 1.1% |
| Energy (09, 65, 31) | 446 | 7.4% / 9.4% / 11.0% | 8.5% / 11.0% | 1.3% / 4.5% / 6.3% / 7.2% | 72 | 1.6% |
| Everything else | 4,547 | 3.4% / 4.8% / 5.4% | 6.1% / 7.3% | 0.8% / 2.5% / 3.5% / 4.0% | 68 | 0.9% |

- **Construction works on its own.** 7,080 failed works tenders: strict 2.7% within a year against 0.06% after awarded works tenders (48.3 times). Nobody bid: 5.1% strict, 15.8% on the failure ground, median 91 days, the slowest of the sectors. The wave-4 finding that failed works lots almost never return as a call is not explained by direct awards on TED: 2.7% of whole works failures and 0.3% of single failed works lots (3,882 lots).
- **Medical.** 5,437 failed tenders: strict 3.1% against 0.67%. Hospitals award without a call all the time (same title within a year after an AWARDED tender: 4.3%, more than after a failed one: 3.9%), so in medical the title test alone is worthless and the failure ground is needed. Nobody bid: 5.8% strict, 17.8% on the failure ground alone, median 62 days.
- **Laboratory.** 1,362 failed tenders: strict 3.3% against 0.13%. Nobody bid: 6.9% of 321, half within 56 days.
- **IT.** 4,597 failed tenders: strict 2.1% against 0.03%. Nobody bid: 5.4% of 780.

By type of contract (strict, 365 days, failed against awarded): works 2.7% of 7,080 against 0.06%; supplies 2.5% of 21,681 against 0.25%; services 2.1% of 21,993 against 0.14%.

## 5. By country (whole failures)

Countries with 600 or more whole failures:

| | Tenders | Same title, 90 / 180 / 365 days | Failure ground, 180 / 365 days | Strict, 30 / 90 / 180 / 365 days | Median days (strict) | Exact identifier, 365 days |
|---|---|---|---|---|---|---|
| Germany | 7,675 | 3.6% / 6.1% / 7.2% | 9.4% / 12.9% | 0.2% / 1.9% / 3.4% / 4.1% | 97 | 0.2% |
| Poland | 7,422 | 4.2% / 5.3% / 6.0% | 9.3% / 11.5% | 1.5% / 3.1% / 3.7% / 4.2% | 48 | 0.4% |
| Bulgaria | 3,927 | 4.0% / 6.0% / 7.2% | 9.4% / 12.6% | 0.4% / 2.7% / 4.5% / 5.4% | 92 | 5.7% |
| Czechia | 3,299 | 0.7% / 1.2% / 1.5% | 1.6% / 2.2% | 0.1% / 0.6% / 1.1% / 1.3% | 100 | 0.4% |
| Spain | 2,980 | 0.5% / 1.2% / 1.8% | 1.4% / 2.3% | 0.0% / 0.3% / 0.7% / 1.0% | 139 | 0.0% |
| France | 2,439 | 0.2% / 0.4% / 0.7% | 0.9% / 1.2% | 0.0% / 0.2% / 0.3% / 0.5% | 157 | 0.0% |
| Romania | 2,343 | 0.0% / 0.0% / 0.0% | 0.0% / 0.1% | 0.0% / 0.0% / 0.0% / 0.0% | - | 0.0% |
| Sweden | 1,983 | 0.4% / 0.7% / 0.9% | 0.7% / 0.8% | 0.1% / 0.1% / 0.2% / 0.3% | 124 | 0.0% |
| Lithuania | 1,862 | 0.6% / 1.0% / 1.2% | 1.5% / 2.3% | 0.1% / 0.2% / 0.5% / 0.5% | 102 | 0.0% |
| Italy | 1,623 | 0.1% / 0.1% / 0.2% | 0.2% / 0.7% | 0.0% / 0.1% / 0.1% / 0.1% | 80 | 0.0% |
| Latvia | 1,598 | 2.3% / 3.4% / 4.5% | 5.1% / 6.8% | 0.6% / 1.9% / 2.9% / 3.9% | 96 | 0.0% |
| Finland | 1,487 | 0.5% / 0.9% / 1.0% | 2.8% / 4.3% | 0.1% / 0.2% / 0.4% / 0.4% | 86 | 0.3% |
| Netherlands | 1,425 | 2.2% / 3.4% / 4.1% | 2.7% / 3.7% | 0.6% / 1.1% / 1.8% / 2.3% | 110 | 0.1% |
| Belgium | 1,361 | 0.5% / 1.2% / 1.9% | 1.2% / 4.8% | 0.0% / 0.3% / 0.6% / 1.1% | 179 | 0.0% |
| Denmark | 1,073 | 0.6% / 0.8% / 1.1% | 1.2% / 1.6% | 0.0% / 0.4% / 0.7% / 0.9% | 138 | 0.0% |
| Hungary | 1,059 | 0.3% / 0.5% / 0.8% | 0.3% / 0.5% | 0.0% / 0.1% / 0.3% / 0.5% | 157 | 0.0% |
| Norway | 917 | 0.2% / 0.2% / 0.2% | 0.7% / 2.4% | 0.0% / 0.0% / 0.0% / 0.0% | - | 0.0% |
| Slovakia | 832 | 1.6% / 2.4% / 3.1% | 3.1% / 4.1% | 0.5% / 1.4% / 2.2% / 2.9% | 96 | 0.0% |
| Slovenia | 768 | 10.0% / 12.5% / 13.0% | 7.4% / 9.9% | 1.7% / 3.4% / 4.8% / 5.2% | 50 | 0.0% |
| Austria | 767 | 3.4% / 4.7% / 6.0% | 4.2% / 5.9% | 0.5% / 1.8% / 2.3% / 3.5% | 89 | 0.0% |
| Ireland | 653 | 0.0% / 0.3% / 0.5% | 0.8% / 0.8% | 0.0% / 0.0% / 0.3% / 0.3% | 103 | 0.0% |
| Estonia | 611 | 5.2% / 6.5% / 6.9% | 8.5% / 11.5% | 2.1% / 4.9% / 6.1% / 6.4% | 53 | 1.3% |
| Portugal | 607 | 0.2% / 0.3% / 0.5% | 0.0% / 0.2% | 0.0% / 0.0% / 0.0% / 0.2% | 240 | 0.0% |

Nobody bid, by country:

| | Tenders | Same title, 90 / 180 / 365 days | Failure ground, 180 / 365 days | Strict, 30 / 90 / 180 / 365 days | Median days (strict) | Exact identifier, 365 days |
|---|---|---|---|---|---|---|
| Germany | 2,524 | 4.9% / 8.7% / 10.2% | 13.6% / 18.2% | 0.2% / 2.6% / 4.8% / 5.8% | 100 | 0.2% |
| Poland | 2,250 | 8.0% / 9.8% / 10.4% | 17.0% / 19.3% | 2.9% / 6.7% / 8.0% / 8.5% | 47 | 1.0% |
| Spain | 1,045 | 0.8% / 1.8% / 2.3% | 2.5% / 3.4% | 0.0% / 0.5% / 1.3% / 1.6% | 140 | 0.0% |
| Bulgaria | 1,032 | 4.5% / 7.1% / 8.8% | 12.1% / 15.6% | 0.4% / 3.1% / 5.3% / 6.7% | 96 | 7.8% |
| Czechia | 947 | 1.8% / 3.1% / 3.7% | 3.5% / 4.4% | 0.4% / 1.7% / 3.0% / 3.5% | 97 | 1.1% |
| Italy | 839 | 0.1% / 0.1% / 0.4% | 0.4% / 0.5% | 0.0% / 0.1% / 0.1% / 0.1% | 80 | 0.0% |
| Romania | 492 | 0.0% / 0.0% / 0.0% | 0.0% / 0.0% | 0.0% / 0.0% / 0.0% / 0.0% | - | 0.0% |
| Lithuania | 307 | 0.3% / 1.3% / 1.3% | 1.6% / 2.6% | 0.0% / 0.0% / 1.0% / 1.0% | 102 | 0.0% |
| Netherlands | 286 | 3.5% / 5.6% / 7.0% | 5.2% / 9.1% | 1.4% / 2.4% / 4.2% / 5.6% | 116 | 0.3% |
| Latvia | 263 | 6.1% / 8.7% / 11.8% | 12.5% / 17.5% | 1.5% / 5.7% / 8.4% / 11.4% | 93 | 0.0% |
| France | 185 | 1.6% / 1.6% / 2.2% | 2.2% / 2.7% | 0.0% / 1.6% / 1.6% / 2.2% | 79 | 0.0% |
| Sweden | 170 | 0.6% / 0.6% / 1.2% | 1.2% / 1.8% | 0.0% / 0.0% / 0.0% / 0.6% | 227 | 0.0% |

Reading: the rule lives in Poland, Bulgaria, Germany, Latvia, Estonia, Slovenia and Austria. In Romania, Italy, Spain, France and Sweden buyers almost never publish an award without a call after a failure on TED: they re-tender, or the purchase leaves TED.

Sector and country slices with 200 or more failures and 5% or more strict: Everything else in Estonia 8.3% of 276 (median 53 days); Laboratory and measuring in Poland 8.2% of 219 (median 38 days); Design and engineering in Bulgaria 8.1% of 284 (median 75 days); Construction works in Bulgaria 6.8% of 483 (median 85 days); Everything else in Bulgaria 6.0% of 1,306 (median 94 days); Everything else in Austria 6.0% of 217 (median 68 days); IT in Bulgaria 5.6% of 232 (median 69 days); Medical in Poland 5.5% of 1,645 (median 49 days); IT in Germany 5.3% of 551 (median 92 days). These were found by looking, not predicted; treat them as leads.

## 6. Per lot

Title test here: near-identical, as above. Every lot closed without a winner, matched on the lot's own title (or the notice title when the lot has none) and the lot's own CPV class, against the title and the lot titles of later awards without a call from the same buyer. Baseline: one in four of the lots that did get a winner in the same partially failed tenders.

| Lots | Count | Same title, 90 / 180 / 365 days | Strict, 90 / 180 / 365 days |
|---|---|---|---|
| Baseline: awarded lots of partially failed tenders: awarded lot | 85,178 | 0.1% / 0.2% / 0.3% | 0.0% / 0.1% / 0.1% |
| Whole tender failed: Other or not stated | 47,348 | 0.6% / 0.9% / 1.1% | 0.2% / 0.4% / 0.5% |
| Failed lot, other lots awarded: Nobody bid | 45,443 | 0.6% / 0.7% / 1.0% | 0.3% / 0.4% / 0.6% |
| Failed lot, other lots awarded: Other or not stated | 42,232 | 0.3% / 0.3% / 0.4% | 0.1% / 0.1% / 0.1% |
| Failed lot, other lots awarded: All bids rejected | 36,972 | 0.4% / 0.5% / 0.6% | 0.3% / 0.4% / 0.4% |
| Whole tender failed: Nobody bid | 30,164 | 2.2% / 3.2% / 3.6% | 1.7% / 2.4% / 2.8% |
| Whole tender failed: All bids rejected | 15,122 | 2.4% / 3.7% / 4.2% | 1.8% / 2.8% / 3.2% |
| Whole tender failed: Bids over the budget (insufficient funds) | 6,198 | 1.5% / 2.2% / 2.5% | 0.5% / 0.9% / 1.0% |
| Failed lot, other lots awarded: Bids over the budget (insufficient funds) | 5,461 | 0.2% / 0.3% / 0.5% | 0.0% / 0.1% / 0.2% |

All failed lots by sector (strict within 365 days, against awarded lots): Medical 0.5% of 96,823 against 0.1%; Everything else 1.1% of 74,966 against 0.1%; Transport 1.1% of 15,240 against 0.2%; Construction works 1.8% of 13,325 against 0.0%; Design and engineering 1.5% of 9,192 against 0.2%; IT 1.3% of 8,633 against 0.1%; Energy 1.4% of 4,111 against 0.0%; Laboratory and measuring 1.6% of 3,581 against 0.1%; Construction materials and machinery 0.7% of 3,069 against 0.0%.

Lots nobody bid on, by sector (strict within 365 days): Medical 0.8% of 39,293; Everything else 2.0% of 21,816; Transport 1.8% of 4,643; Design and engineering 3.0% of 2,591; Construction works 4.1% of 2,237; IT 2.5% of 1,904; Laboratory and measuring 2.4% of 1,210; Energy 2.4% of 1,205; Construction materials and machinery 1.7% of 708.

Failed lots by country (strict within 365 days): Romania 0.0% of 59,151; Poland 1.4% of 47,448; France 0.4% of 19,749; Germany 2.6% of 16,277; Bulgaria 3.6% of 12,547; Spain 0.6% of 7,952; Lithuania 0.8% of 7,871; Czechia 0.8% of 5,584; Italy 0.0% of 5,356; Finland 0.1% of 4,668; Hungary 0.1% of 4,380; Sweden 0.1% of 4,032.

Reading: at lot level the signal is a few times the baseline but tiny. A failed lot inside an otherwise awarded tender is not worth an alert on its own. Lots nobody bid on in construction works and design reach 3 to 4%, the highest of the lot slices.

## 7. Does the legal ground name the failed procedure?

The eForms award notice has a field for it: "Identifier of the previous procedure that justifies direct award" (BT-1252). It holds the procedure identifier (a UUID) printed on every notice of the failed procedure, so the join is exact.

- Awards without a call since 1 Jan 2024 whose legal ground is a failed earlier procedure: 6,948. Field filled: 1,356 (19.5%). The identifier is a procedure in our TED copy: 886. It is a failed result notice in our signal table: 811.
- Another way buyers do it: 1,120 quote a TED publication number in the free-text justification (pattern match, not checked one by one). Field or number: 1,729 (24.9%).
- By country (awards with a failure ground / field filled / exact join to a failed notice): Poland 2,094 / 325 / 161; Germany 1,706 / 89 / 23; Bulgaria 752 / 752 / 530; Netherlands 331 / 16 / 10; France 303 / 16 / 0; Slovenia 234 / 0 / 0; Spain 222 / 9 / 1; Latvia 175 / 0 / 0; Finland 173 / 33 / 13; Czechia 148 / 41 / 35; Estonia 103 / 25 / 22; Lithuania 100 / 1 / 0; Sweden 93 / 2 / 0; Slovakia 92 / 0 / 0.
- By year (awards / field filled / exact join): 2024: 1,692 / 242 / 114; 2025: 2,571 / 520 / 310; 2026: 2,685 / 594 / 387.
- By ground and notice type (awards / field filled): no suitable tenders, award notice: 4,528 / 880; no suitable tenders, voluntary ex-ante notice: 1,276 / 191; only irregular tenders, award notice: 1,047 / 268; only irregular tenders, voluntary ex-ante notice: 97 / 17.
- From the signal side (all dates): 526 whole failures and 130 partial failures are named in an award without a call (627 and 163 pairs). 576 and 123 of those awards were published after the failed notice, a median 77 and 52 days later. In 91 pairs the award came first or the same day: the failed result notice was published late.
- In the measured cohort the exact join covers 0.6% of whole failures (297); for nobody bid 1.1%; in Bulgaria 5.7% of 3,927.
- The field is also used after AWARDED tenders (315 awarded procedures are named, for repeat orders and additional deliveries). That is a different signal: a contract that gets extended directly.

## 8. The other way round: how many after-failure direct awards would a reader of failed notices have seen?

All 5,256 awards without a call of 2025 and 2026 with the failure ground. A failed result notice of the same buyer was on TED before the award: same product class 3,381 (64.3%); near-identical title or exact identifier 2,033 (38.7%); same 2-digit CPV division 3,850 (73.2%); exact identifier 608. In 76 more the identifier points to a failed notice that was published after the award. Median 54 days between the two notices (65 when the title matches).

By sector (seen in the product class): everything else 1,878 of 3,090 (61%); medical and laboratory 962 of 1,211 (79%); construction works 379 of 647 (59%); IT 162 of 308 (53%). By country: Poland 75% of 1,634; Germany 53% of 1,234; Bulgaria 85% of 615; Slovenia 62% of 234; Netherlands 30% of 217; France 41% of 209; Spain 45% of 140; Finland 60% of 123; Latvia 76% of 112; Czechia 72% of 107; Lithuania 86% of 94. With a near-identical title or the identifier: Poland 38%; Germany 31%; Bulgaria 77%; Slovenia 43%; Netherlands 19%; France 18%; Spain 24%; Finland 13%; Latvia 56%; Czechia 57%; Lithuania 38%.

Why a third is not seen (not measured, our reading): the failed tender was below the EU threshold, older than a year, published under another registration number, or never got a result notice.

## 9. Timing

- Days from the failed notice to the award notice without a call (strict, 1,212 hits within a year): 10% within 18 days, 25% within 43, half within 80, 75% within 146, 90% within 230. 83% have 30 days or more, 46% have 90 or more.
- Award notices: 1,034 strict hits, 310 give the contract date. Contract signed a median 54 days after the failed notice (middle half 20 to 117); notice published 29 days after the signature; contract on or before the day of the failed notice in 40.
- Voluntary ex-ante notices (published before the contract starts): 178 strict hits, 83 give the contract date. Contract signed a median 47 days after the failed notice (middle half 16 to 107); notice published 4 days after the signature; contract on or before the day of the failed notice in 10.
- 773 of 4,704 matches at the failure-ground level are voluntary ex-ante notices. Those are public at least 10 days before the contract can take effect, so a competitor can still object. An alert on these is a second, later signal.

## 9b. Size

- Value of the award without a call, where the notice gives one (383 of 1,212 strict hits): median EUR 97,000 (middle half EUR 26,000 to 396,000). Construction works: median EUR 766,000 (47 notices). Medical: median EUR 55,000 (64 notices).
- Against the failed call's own estimate, where both have a value (329): 207 within 5% of it, 94 lower (our reading, not measured: often only part of the lots is bought directly), 28 higher. The law lets the buyer skip the call only on unchanged terms, and the stated values rarely rise, so the offer to make is the original one.

## 10. Bench cards

Twelve rules, each a bench file in `lab/signals/w4/` with every signal issued 1 Jan 2024 to 31 May 2026 (hits and misses; a fixed hash sample of 6,000 when there are more). The tender side is not a call here but an award without a call, so the bench got its own tender list: every award notice without a call on TED from 2021 to 27 Nov 2026 (177,178 notices) as a separate notice kind. The bench's match is the one the w4-cancel-deep cards use: same buyer, same 4-digit CPV class, the award's title contains the first 100 characters of the failed tender's title, inside 180 days. It does not use the legal ground (that field exists only since mid-2023 and the bench draws its random days from 2021 on), so the bench rule is close to our "same title" level, without the ground. The two identifier rules use the exact join.

| Signal | Bench verdict | Signals scored | Came true inside 180 days | Same buyers on random days | Lift over random days (95% interval) | Median lead | After the cut date |
|---|---|---|---|---|---|---|---|
| Nobody bid, in Poland, Bulgaria or Latvia (`w4fd-ted-no-bids-pl-bg-lv`) | **PARTIAL** | 4,627 | 7.5% (346) | 0.71% | 10.37 (7.29 to 14.75) | 42.0 days | 8.3% of 1,387 (holds) |
| Nobody bid, in Poland, Bulgaria, Latvia, Estonia, Slovenia, Germany or Austria (`w4fd-ted-no-bids-seven-countries`) | **PARTIAL** | 6,000 | 7.1% (424) | 0.49% | 14.13 (9.78 to 20.43) | 56.0 days | 7.7% of 1,783 (holds) |
| Nobody bid, then bought without a call (`w4fd-ted-no-bids-then-nocall-award`) | **PARTIAL** | 6,000 | 4.8% (286) | 0.27% | 17.39 (10.6 to 28.53) | 62.0 days | 4.7% of 1,797 (holds) |
| Nobody bid on a construction works tender (`w4fd-ted-works-no-bids-then-nocall-award`) | **PARTIAL** | 1,634 | 5.6% (92) | 0.12% | 36.56 (10.51 to 127.25) | 90.0 days | 4.5% of 490 (holds) |
| Nobody bid on a medical or laboratory tender (`w4fd-ted-medical-lab-no-bids-then-nocall-award`) | **PARTIAL** | 2,656 | 4.5% (119) | 0.51% | 8.52 (4.91 to 14.77) | 36.0 days | 3.8% of 795 (holds) |
| Any whole failure, then bought without a call (`w4fd-ted-failed-then-nocall-award`) | **DEAD** | 6,000 | 2.8% (166) | 0.19% | 13.75 (7.68 to 24.61) | 69.0 days | 2.7% of 1,794 (holds) |
| Failed construction works tender, then awarded without a call (`w4fd-ted-works-failed-then-nocall-award`) | **DEAD** | 6,000 | 2.8% (167) | 0.05% | 45.57 (16.22 to 128.01) | 87.0 days | 2.4% of 1,796 (holds) |
| Failed medical or laboratory tender, then bought without a call (`w4fd-ted-medical-lab-failed-then-nocall-award`) | **DEAD** | 6,000 | 2.8% (167) | 0.27% | 10.04 (6.08 to 16.58) | 47.0 days | 2.7% of 1,797 (holds) |
| Failed IT tender, then bought without a call (`w4fd-ted-it-failed-then-nocall-award`) | **DEAD** | 6,000 | 2.9% (171) | 0.10% | 25.46 (11.8 to 54.92) | 54.0 days | 3.2% of 1,795 (holds) |
| Some lots failed, then bought without a call (`w4fd-ted-failed-lots-then-nocall-award`) | **DEAD** | 6,000 | 1.0% (62) | 0.14% | 7.15 (3.53 to 14.5) | 37.0 days | 1.1% of 1,796 (holds) |
| The direct award names the failed procedure (exact identifier, all countries) (`w4fd-ted-failed-procedure-named-in-direct-award`) | **PARTIAL** | 6,000 | 0.4% (22) | 80.60% | 1.15 (1.13 to 1.17) | 57.5 days | 0.6% of 1,794 (holds) |
| Bulgaria: the direct award names the failed procedure (exact identifier) (`w4fd-ted-bg-failed-procedure-named-in-direct-award`) | **PARTIAL** | 5,378 | 5.9% (316) | 91.39% | 1.06 (1.05 to 1.07) | 67.0 days | 8.5% of 1,609 (holds) |

How to read the verdicts: the bench calls a rule DEAD when the hit rate is surely under 5% (with 50 or more signals), whatever the lift. PROVEN needs a hit rate surely above 10%, a lift of 1.5 over both baselines, a median lead of 30 days and holding after the cut date. So a DEAD card here means: the event is real and several times more likely than by chance, but too rare to send as a prediction on its own. We report the bench verdict as it is.

**First run, superseded.** The first bench run matched on the first 30 characters of the title, the same test the w4-cancel-deep cards use. Reading our own bundles showed that 30 characters let through different purchases of one buyer that open with the same words. We lengthened the test to 100 characters and ran the ten buyer-and-title rules again. The table above is the second run and the one we report. First-run cards are kept in the work directory under `cards_first_run_30chars/`.

| Signal | First run, 30 characters | Second run, 100 characters |
|---|---|---|
| Nobody bid, in Poland, Bulgaria or Latvia | PROVEN: 11.5% (533 of 4,627), lift 5.11, median lead 45.0 days | PARTIAL: 7.5% (346 of 4,627), lift 10.37, median lead 42.0 days |
| Nobody bid, in Poland, Bulgaria, Latvia, Estonia, Slovenia, Germany or Austria | PARTIAL: 10.3% (618 of 6,000), lift 6.69, median lead 57.0 days | PARTIAL: 7.1% (424 of 6,000), lift 14.13, median lead 56.0 days |
| Nobody bid, then bought without a call | PARTIAL: 6.8% (406 of 6,000), lift 8.35, median lead 62.0 days | PARTIAL: 4.8% (286 of 6,000), lift 17.39, median lead 62.0 days |
| Nobody bid on a construction works tender | PARTIAL: 7.8% (127 of 1,634), lift 19.59, median lead 85.0 days | PARTIAL: 5.6% (92 of 1,634), lift 36.56, median lead 90.0 days |
| Nobody bid on a medical or laboratory tender | PARTIAL: 8.1% (215 of 2,656), lift 4.4, median lead 37.0 days | PARTIAL: 4.5% (119 of 2,656), lift 8.52, median lead 36.0 days |
| Any whole failure, then bought without a call | DEAD: 3.9% (236 of 6,000), lift 6.91, median lead 64.5 days | DEAD: 2.8% (166 of 6,000), lift 13.75, median lead 69.0 days |
| Failed construction works tender, then awarded without a call | DEAD: 3.9% (231 of 6,000), lift 13.26, median lead 86.0 days | DEAD: 2.8% (167 of 6,000), lift 45.57, median lead 87.0 days |
| Failed medical or laboratory tender, then bought without a call | PARTIAL: 4.8% (288 of 6,000), lift 4.63, median lead 54.5 days | DEAD: 2.8% (167 of 6,000), lift 10.04, median lead 47.0 days |
| Failed IT tender, then bought without a call | DEAD: 3.6% (216 of 6,000), lift 9.12, median lead 55.5 days | DEAD: 2.9% (171 of 6,000), lift 25.46, median lead 54.0 days |
| Some lots failed, then bought without a call | DEAD: 2.3% (137 of 6,000), lift 3.42, median lead 40.0 days | DEAD: 1.0% (62 of 6,000), lift 7.15, median lead 37.0 days |

**Checks asked by the lead at 22:15 UTC.** No card of ours is PROVEN in the final run, so no caveat file was needed; the one first-run PROVEN (Poland, Bulgaria, Latvia) was withdrawn by our own second run. What we checked all the same:

- (a) Rows far earlier than the rest in the tender list: none. Our list of awards without a call has 29,193 notices in 2021, 32,723 in 2022, 35,227 in 2023, 26,799 in 2024, 27,421 in 2025 and 25,815 in 2026.
- (b) Random days that are empty by construction: partly true here, and it makes the bench lift too kind. The rule asks for the failed tender's own title. On a random day years before that tender existed the same buyer will rarely have used that title. So read the bench lift (7 to 46) as an upper figure. Our own baseline does not have this fault: it takes awarded tenders of the same buyers, each with its own title, in the same months. On that baseline the strict rule is 14 times more likely after a whole failure than after an award, and the title-only match (what the bench scores) 3.4 times within 180 days (3.1% against 0.91%).
- (c) A different purchase behind a same-title join: this is the fault we found in our own first run and fixed (see above). After the fix we read 20 bundled hits of the top rule (nobody bid in Poland, Bulgaria or Latvia) title against title: 17 carry the same title, 2 add a suffix that marks the repeat ("II", the name of the direct procedure) and 1 is a single product bought out of the failed tender ("sterile medical devices" failed, sodium hyaluronate awarded directly). None is a different purchase by its title. Titles only; we did not compare lot lists or values.

### Nobody bid, in Poland, Bulgaria or Latvia

`w4fd-ted-no-bids-pl-bg-lv`. Bench verdict **PARTIAL**: fails: hit rate (7.5%, 95% interval 6.8% to 8.3% (lower end must reach 10%))

- Rule: If a result notice of a buyer in Poland, Bulgaria or Latvia reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days.
- Where public: TED result notices and TED award notices (ted.europa.eu, free, daily; reuse allowed with the source named). Legal ground and previous-procedure field: TED search API, no key.
- Signals issued: 4,627 in the bench file, scored 4,627; came true 346 (7.5%; 95% interval 6.8% to 8.3%).
- Baseline: same buyers on random days 0.71%; similar buyers on the same days 0.05%; lift 10.37 (7.29 to 14.75) and 128.33 (38.78 to 424.7).
- Lead: median 42.0 days; 62% of the hits have 30 days or more, 20% have 90 or more.
- Knob (how long to wait): cautious: came true 6.0% (278), lift 12.89 (8.34 to 19.93), median lead 34.5 days; balanced: came true 7.5% (346), lift 10.37 (7.29 to 14.75), median lead 42.0 days; wide: came true 8.0% (284), lift 6.3 (4.62 to 8.59), median lead 51.0 days.
- Caveat: in 19 of the hits the award without a call carries the same procedure identifier as the failed notice (the buyer went on under the same file). They are real direct awards, but the join there is the procedure itself.
- Caveat: the countries were picked by looking at the 2024-2025 notices. The check that this was not luck is the bench's split by date: the rule is scored again on the signals after the cut date (last column of the table above).
- Own count with the legal ground (signals to 27 Nov 2025, a full year of follow-up): strict 5.6% / 7.2% / 8.2% within 90 / 180 / 365 days of 3,545, against 0.35% / 0.49% / 0.66% after awarded tenders; median 58 days.
- Evidence bundles: 37 hits, 12 misses in `/bulk3/runs/prompthack-viran/evidence/w4fd-ted-no-bids-pl-bg-lv/`.
  - Hit. What we saw: 10 Jun 2025, Jednostka Wojskowa Nr 4026 (Poland) closes "Wykonanie usługi przeglądu serwisowego aparatów nurkowych wraz z przeprowadzeniem napraw" with no winner, notice [369341-2025](https://ted.europa.eu/en/notice/-/detail/369341-2025). What we predicted: an award without a call for the same thing within 180 days. What happened: award notice [788854-2025](https://ted.europa.eu/en/notice/-/detail/788854-2025) on 27 Nov 2025, 170 days later, with the legal ground that the earlier procedure brought only irregular or unacceptable tenders.
  - Hit. What we saw: 22 Apr 2024, Nodrošinājuma valsts aģentūra (Latvia) closes "Ieroču iegāde Iekšlietu ministrijas padotībā esošo iestāžu vajadzībām" with no winner, notice [235528-2024](https://ted.europa.eu/en/notice/-/detail/235528-2024). What we predicted: an award without a call for the same thing within 180 days. What happened: award notice [544413-2024](https://ted.europa.eu/en/notice/-/detail/544413-2024) on 11 Sep 2024, 142 days later, with the legal ground that the earlier procedure brought no suitable tenders.
  - Miss. What we saw: 13 Oct 2025, КОМПЛЕКСЕН ОНКОЛОГИЧЕН ЦЕНТЪР - ШУМЕН ЕООД (Bulgaria), "Доставка на медицински изделия, консумативи и реактиви ЧАСТ II за нуждите на "КОЦ-Шумен" ЕООД", notice [669973-2025](https://ted.europa.eu/en/notice/-/detail/669973-2025). What we predicted: the same. What happened: no matching award without a call on TED up to 27 Nov 2026.
- What a supplier does: Same as below, in the three countries where it happens most (see the own count under this rule).
- What to tune: Window 90 / 180 / 365 days. Fewer false alarms: only "nobody bid" or "all bids rejected", only the seven countries. Fewer misses: drop the title test and accept any award in the product class whose legal ground is a failed tender.
- Who else sees it: Anyone who reads TED result notices. In practice few do: a notice without a winner is not sent out as an opportunity, and the award without a call appears only after the contract is signed.

### Nobody bid, in Poland, Bulgaria, Latvia, Estonia, Slovenia, Germany or Austria

`w4fd-ted-no-bids-seven-countries`. Bench verdict **PARTIAL**: fails: hit rate (7.1%, 95% interval 6.5% to 7.7% (lower end must reach 10%))

- Rule: If a result notice of a buyer in Poland, Bulgaria, Latvia, Estonia, Slovenia, Germany or Austria reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days.
- Where public: TED result notices and TED award notices (ted.europa.eu, free, daily; reuse allowed with the source named). Legal ground and previous-procedure field: TED search API, no key.
- Signals issued: 6,000 in the bench file, scored 6,000; came true 424 (7.1%; 95% interval 6.5% to 7.7%).
- Baseline: same buyers on random days 0.49%; similar buyers on the same days 0.03%; lift 14.13 (9.78 to 20.43) and 184.57 (50.53 to 674.11).
- Lead: median 56.0 days; 72% of the hits have 30 days or more, 28% have 90 or more.
- Knob (how long to wait): cautious: came true 5.1% (307), lift 14.64 (9.42 to 22.75), median lead 39.0 days; balanced: came true 7.1% (424), lift 14.13 (9.78 to 20.43), median lead 56.0 days; wide: came true 7.8% (376), lift 10.07 (7.21 to 14.06), median lead 70.0 days.
- Caveat: in 17 of the hits the award without a call carries the same procedure identifier as the failed notice (the buyer went on under the same file). They are real direct awards, but the join there is the procedure itself.
- Caveat: the countries were picked by looking at the 2024-2025 notices. The check that this was not luck is the bench's split by date: the rule is scored again on the signals after the cut date (last column of the table above).
- Own count with the legal ground (signals to 27 Nov 2025, a full year of follow-up): strict 4.3% / 6.2% / 7.1% within 90 / 180 / 365 days of 6,457, against 0.18% / 0.25% / 0.34% after awarded tenders; median 70 days.
- Evidence bundles: 38 hits, 12 misses in `/bulk3/runs/prompthack-viran/evidence/w4fd-ted-no-bids-seven-countries/`.
  - Hit. What we saw: 23 Aug 2024, Land Schleswig-Holstein vertreten durch die Justizvollzugsanstalt Neumünster (Germany) closes "Waschdienstleistungen für Wäsche und Bekleidung der Gefangenen" with no winner, notice [506984-2024](https://ted.europa.eu/en/notice/-/detail/506984-2024). What we predicted: an award without a call for the same thing within 180 days. What happened: award notice [37567-2025](https://ted.europa.eu/en/notice/-/detail/37567-2025) on 20 Jan 2025, 150 days later, with the legal ground that the earlier procedure brought no suitable tenders.
  - Hit. What we saw: 8 Mar 2024, zam Steiermark GmbH (Austria) closes "„Ausbildungslehrgang zur Kinderbetreuerin und Tagesmutter“ durch  die zam Steiermark GmbH im Regionalstandort " with no winner, notice [143966-2024](https://ted.europa.eu/en/notice/-/detail/143966-2024). What we predicted: an award without a call for the same thing within 180 days. What happened: award notice [285542-2024](https://ted.europa.eu/en/notice/-/detail/285542-2024) on 15 May 2024, 68 days later, with the legal ground that the earlier procedure brought no suitable tenders.
  - Miss. What we saw: 8 Sep 2025, Agencja Mienia Wojskowego (Poland), "Wycena nieruchomości stanowiących zasób AMW OR w Olsztynie", notice [582388-2025](https://ted.europa.eu/en/notice/-/detail/582388-2025). What we predicted: the same. What happened: no matching award without a call on TED up to 27 Nov 2026.
- What a supplier does: Same, but only in the seven countries where it happens.
- What to tune: Window 90 / 180 / 365 days. Fewer false alarms: only "nobody bid" or "all bids rejected", only the seven countries. Fewer misses: drop the title test and accept any award in the product class whose legal ground is a failed tender.
- Who else sees it: Anyone who reads TED result notices. In practice few do: a notice without a winner is not sent out as an opportunity, and the award without a call appears only after the contract is signed.

### Nobody bid, then bought without a call

`w4fd-ted-no-bids-then-nocall-award`. Bench verdict **PARTIAL**: fails: hit rate (4.8%, 95% interval 4.3% to 5.3% (lower end must reach 10%))

- Rule: If a buyer's result notice reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days.
- Where public: TED result notices and TED award notices (ted.europa.eu, free, daily; reuse allowed with the source named). Legal ground and previous-procedure field: TED search API, no key.
- Signals issued: 6,000 in the bench file, scored 6,000; came true 286 (4.8%; 95% interval 4.3% to 5.3%).
- Baseline: same buyers on random days 0.27%; similar buyers on the same days 0.02%; lift 17.39 (10.6 to 28.53) and 150.79 (36.22 to 627.71).
- Lead: median 62.0 days; 74% of the hits have 30 days or more, 34% have 90 or more.
- Knob (how long to wait): cautious: came true 3.2% (190), lift 15.97 (8.91 to 28.64), median lead 39.5 days; balanced: came true 4.8% (286), lift 17.39 (10.6 to 28.53), median lead 62.0 days; wide: came true 5.5% (261), lift 13.52 (8.53 to 21.42), median lead 82.0 days.
- Caveat: in 10 of the hits the award without a call carries the same procedure identifier as the failed notice (the buyer went on under the same file). They are real direct awards, but the join there is the procedure itself.
- Own count with the legal ground (signals to 27 Nov 2025, a full year of follow-up): strict 2.7% / 4.1% / 4.8% within 90 / 180 / 365 days of 11,864, against 0.09% / 0.13% / 0.17% after awarded tenders; median 76 days.
- Evidence bundles: 36 hits, 12 misses in `/bulk3/runs/prompthack-viran/evidence/w4fd-ted-no-bids-then-nocall-award/`.
  - Hit. What we saw: 21 Jul 2025, Magistrat der Wissenschaftsstadt Darmstadt Vertreten durch: (Germany) closes "Gesamtsanierung und Erweiterung der Erasmus-Kittler-Schule - Freianlagen" with no winner, notice [474679-2025](https://ted.europa.eu/en/notice/-/detail/474679-2025). What we predicted: an award without a call for the same thing within 180 days. What happened: award notice [639353-2025](https://ted.europa.eu/en/notice/-/detail/639353-2025) on 30 Sep 2025, 71 days later, with the legal ground that the earlier procedure brought no suitable tenders.
  - Hit. What we saw: 8 Mar 2024, zam Steiermark GmbH (Austria) closes "„Ausbildungslehrgang zur Kinderbetreuerin und Tagesmutter“ durch die zam Steiermark GmbH im Regionalstandort L" with no winner, notice [144684-2024](https://ted.europa.eu/en/notice/-/detail/144684-2024). What we predicted: an award without a call for the same thing within 180 days. What happened: award notice [285542-2024](https://ted.europa.eu/en/notice/-/detail/285542-2024) on 15 May 2024, 68 days later, with the legal ground that the earlier procedure brought no suitable tenders.
  - Miss. What we saw: 10 Oct 2024, Associação de Beneficiários da Lezíria Grande de Vila Franca de Xira (Portugal), "Fornecimento de energia elétrica em Média Tensão, através do mercado liberalizado de eletricidade às Estações ", notice [612132-2024](https://ted.europa.eu/en/notice/-/detail/612132-2024). What we predicted: the same. What happened: no matching award without a call on TED up to 27 Nov 2026.
- What a supplier does: Phone the buyer the week the no-bid result notice appears and offer on the original terms: the law lets the buyer negotiate with whoever it likes as long as the terms stay substantially the same. Keep the tender documents.
- What to tune: Window 90 / 180 / 365 days. Fewer false alarms: only "nobody bid" or "all bids rejected", only the seven countries. Fewer misses: drop the title test and accept any award in the product class whose legal ground is a failed tender.
- Who else sees it: Anyone who reads TED result notices. In practice few do: a notice without a winner is not sent out as an opportunity, and the award without a call appears only after the contract is signed.

### Nobody bid on a construction works tender

`w4fd-ted-works-no-bids-then-nocall-award`. Bench verdict **PARTIAL**: fails: hit rate (5.6%, 95% interval 4.6% to 6.9% (lower end must reach 10%))

- Rule: If a buyer's result notice for construction works (CPV 45) reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days.
- Where public: TED result notices and TED award notices (ted.europa.eu, free, daily; reuse allowed with the source named). Legal ground and previous-procedure field: TED search API, no key.
- Signals issued: 1,634 in the bench file, scored 1,634; came true 92 (5.6%; 95% interval 4.6% to 6.9%).
- Baseline: same buyers on random days 0.12%; similar buyers on the same days 0.00%; lift 36.56 (10.51 to 127.25) and 185.0 (11.49 to 2977.53).
- Lead: median 90.0 days; 94% of the hits have 30 days or more, 50% have 90 or more.
- Knob (how long to wait): cautious: came true 2.8% (46), lift 18.41 (5.2 to 65.17), median lead 63.5 days; balanced: came true 5.6% (92), lift 36.56 (10.51 to 127.25), median lead 90.0 days; wide: came true 7.2% (97), lift 169.0 (12.72 to 2245.95), median lead 100.0 days.
- Caveat: in 1 of the hits the award without a call carries the same procedure identifier as the failed notice (the buyer went on under the same file). They are real direct awards, but the join there is the procedure itself.
- Own count with the legal ground (signals to 27 Nov 2025, a full year of follow-up): strict 2.5% / 4.4% / 5.1% within 90 / 180 / 365 days of 1,352, against 0.03% / 0.04% / 0.06% after awarded tenders; median 91 days.
- Evidence bundles: 36 hits, 12 misses in `/bulk3/runs/prompthack-viran/evidence/w4fd-ted-works-no-bids-then-nocall-award/`.
  - Hit. What we saw: 23 Jul 2024, Landeshauptstadt Düsseldorf, Der Oberbürgermeister, Amt für Recht, Vergabe (Germany) closes "Installation einer Kompaktstation Schule Redinghovenstraße" with no winner, notice [442610-2024](https://ted.europa.eu/en/notice/-/detail/442610-2024). What we predicted: an award without a call for the same thing within 180 days. What happened: award notice [17025-2025](https://ted.europa.eu/en/notice/-/detail/17025-2025) on 10 Jan 2025, 171 days later, with the legal ground that the earlier procedure brought only irregular or unacceptable tenders.
  - Hit. What we saw: 2 Feb 2024, Universiteit Utrecht (Netherlands) closes "Bouwteam verduurzamen gebouwinstallaties Buys Ballotgebouw" with no winner, notice [72393-2024](https://ted.europa.eu/en/notice/-/detail/72393-2024). What we predicted: an award without a call for the same thing within 180 days. What happened: award notice [337035-2024](https://ted.europa.eu/en/notice/-/detail/337035-2024) on 7 Jun 2024, 126 days later, with the legal ground that the earlier procedure brought no suitable tenders.
  - Miss. What we saw: 3 Apr 2025, Land Schleswig-Holstein endvertreten durch Gebäudemanagement Schleswig- (Germany), "KKE08 Holzfenster (21740106 / JVA HL / BS u. energet Sanierg Haus A-UF)", notice [215709-2025](https://ted.europa.eu/en/notice/-/detail/215709-2025). What we predicted: the same. What happened: no matching award without a call on TED up to 27 Nov 2026.
- What a supplier does: A contractor calls the buyer the week the notice appears. The buyer has a median of about three months before the award notice, and may only negotiate on the original terms.
- What to tune: Window 90 / 180 / 365 days. Fewer false alarms: only "nobody bid" or "all bids rejected", only the seven countries. Fewer misses: drop the title test and accept any award in the product class whose legal ground is a failed tender.
- Who else sees it: Anyone who reads TED result notices. In practice few do: a notice without a winner is not sent out as an opportunity, and the award without a call appears only after the contract is signed.

### Nobody bid on a medical or laboratory tender

`w4fd-ted-medical-lab-no-bids-then-nocall-award`. Bench verdict **PARTIAL**: fails: hit rate (4.5%, 95% interval 3.8% to 5.3% (lower end must reach 10%))

- Rule: If a buyer's result notice for medical or laboratory goods (CPV 33, 38) reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days.
- Where public: TED result notices and TED award notices (ted.europa.eu, free, daily; reuse allowed with the source named). Legal ground and previous-procedure field: TED search API, no key.
- Signals issued: 2,656 in the bench file, scored 2,656; came true 119 (4.5%; 95% interval 3.8% to 5.3%).
- Baseline: same buyers on random days 0.51%; similar buyers on the same days 0.00%; lift 8.52 (4.91 to 14.77) and 239.0 (14.87 to 3841.41).
- Lead: median 36.0 days; 57% of the hits have 30 days or more, 24% have 90 or more.
- Knob (how long to wait): cautious: came true 3.4% (91), lift 9.92 (5.05 to 19.49), median lead 25.0 days; balanced: came true 4.5% (119), lift 8.52 (4.91 to 14.77), median lead 36.0 days; wide: came true 4.9% (101), lift 6.28 (3.73 to 10.59), median lead 45.0 days.
- Caveat: in 10 of the hits the award without a call carries the same procedure identifier as the failed notice (the buyer went on under the same file). They are real direct awards, but the join there is the procedure itself.
- Own count with the legal ground (signals to 27 Nov 2025, a full year of follow-up): strict 3.7% / 5.2% / 6.0% within 90 / 180 / 365 days of 2,082, against 0.25% / 0.42% / 0.57% after awarded tenders; median 60 days.
- Evidence bundles: 38 hits, 12 misses in `/bulk3/runs/prompthack-viran/evidence/w4fd-ted-medical-lab-no-bids-then-nocall-award/`.
  - Hit. What we saw: 9 Sep 2025, Physikalisch-Technische Bundesanstalt (Germany) closes "Optisches Detektorsystem" with no winner, notice [588310-2025](https://ted.europa.eu/en/notice/-/detail/588310-2025). What we predicted: an award without a call for the same thing within 180 days. What happened: award notice [11973-2026](https://ted.europa.eu/en/notice/-/detail/11973-2026) on 9 Jan 2026, 122 days later, with the legal ground that the earlier procedure brought no suitable tenders.
  - Hit. What we saw: 23 May 2024, WIELKOPOLSKIE CENTRUM ONKOLOGII IM. MARII SKŁODOWSKIEJ-CURIE (Poland) closes "Zakup i dostawa sprzętu medycznego jednorazowego użytku, sterylnego" with no winner, notice [305547-2024](https://ted.europa.eu/en/notice/-/detail/305547-2024). What we predicted: an award without a call for the same thing within 180 days. What happened: award notice [662073-2024](https://ted.europa.eu/en/notice/-/detail/662073-2024) on 30 Oct 2024, 160 days later, with the legal ground that the earlier procedure brought no suitable tenders.
  - Miss. What we saw: 18 Apr 2025, "МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ - Д-Р АСЕН (Bulgaria), ""ДОСТАВКА НА ЛЕКАРСТВЕНИ ПРОДУКТИ ЗА НУЖДИТЕ НА „МБАЛ – Д-Р АСЕН ВЕЛЕВ” ЕООД - ЧАСТ ТРЕТА"", notice [256493-2025](https://ted.europa.eu/en/notice/-/detail/256493-2025). What we predicted: the same. What happened: no matching award without a call on TED up to 27 Nov 2026.
- What a supplier does: Sales rep calls the hospital or laboratory at once and offers on the failed tender's terms. Medical is the fastest sector: half the direct awards are published within about two months.
- What to tune: Window 90 / 180 / 365 days. Fewer false alarms: only "nobody bid" or "all bids rejected", only the seven countries. Fewer misses: drop the title test and accept any award in the product class whose legal ground is a failed tender.
- Who else sees it: Anyone who reads TED result notices. In practice few do: a notice without a winner is not sent out as an opportunity, and the award without a call appears only after the contract is signed.

### Any whole failure, then bought without a call

`w4fd-ted-failed-then-nocall-award`. Bench verdict **DEAD**: almost never followed by a tender: 2.8% of 6000, interval tops out at 3.2%

- Rule: If a buyer's result notice reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days.
- Where public: TED result notices and TED award notices (ted.europa.eu, free, daily; reuse allowed with the source named). Legal ground and previous-procedure field: TED search API, no key.
- Signals issued: 6,000 in the bench file, scored 6,000; came true 166 (2.8%; 95% interval 2.4% to 3.2%).
- Baseline: same buyers on random days 0.19%; similar buyers on the same days 0.00%; lift 13.75 (7.68 to 24.61) and 237.86 (22.75 to 2487.32).
- Lead: median 69.0 days; 81% of the hits have 30 days or more, 36% have 90 or more.
- Knob (how long to wait): cautious: came true 1.8% (106), lift 12.8 (6.33 to 25.9), median lead 49.5 days; balanced: came true 2.8% (166), lift 13.75 (7.68 to 24.61), median lead 69.0 days; wide: came true 3.2% (148), lift 10.9 (6.27 to 18.96), median lead 83.5 days.
- Caveat: in 3 of the hits the award without a call carries the same procedure identifier as the failed notice (the buyer went on under the same file). They are real direct awards, but the join there is the procedure itself.
- Own count with the legal ground (signals to 27 Nov 2025, a full year of follow-up): strict 1.3% / 2.0% / 2.4% within 90 / 180 / 365 days of 50,754, against 0.09% / 0.13% / 0.17% after awarded tenders; median 80 days.
- Evidence bundles: 37 hits, 12 misses in `/bulk3/runs/prompthack-viran/evidence/w4fd-ted-failed-then-nocall-award/`.
  - Hit. What we saw: 24 Apr 2025, Region Gotland (Sweden) closes "Livsmedel i konsumentförpackningar" with no winner, notice [264187-2025](https://ted.europa.eu/en/notice/-/detail/264187-2025). What we predicted: an award without a call for the same thing within 180 days. What happened: award notice [554991-2025](https://ted.europa.eu/en/notice/-/detail/554991-2025) on 26 Aug 2025, 124 days later, with the legal ground that the earlier procedure brought no suitable tenders.
  - Hit. What we saw: 19 May 2025, SchulCentrum Augustinum gGmbH (Germany) closes "EDV-Endgeräteerneuerung: Samuel-Heinicke-Realschule und Samuel-Heinicke-Fachoberschule, Lieferung und Installa" with no winner, notice [319642-2025](https://ted.europa.eu/en/notice/-/detail/319642-2025). What we predicted: an award without a call for the same thing within 180 days. What happened: award notice [485175-2025](https://ted.europa.eu/en/notice/-/detail/485175-2025) on 24 Jul 2025, 66 days later, with the legal ground that the earlier procedure brought only irregular or unacceptable tenders.
  - Miss. What we saw: 31 Dec 2025, Jõgeva Vallavalitsus (Estonia), "Jõgeva valla jäätmejaama ja kogumiskohtade haldamine 2026-2028", notice [869494-2025](https://ted.europa.eu/en/notice/-/detail/869494-2025). What we predicted: the same. What happened: no matching award without a call on TED up to 27 Nov 2026.
- What a supplier does: Use it as a tag on the cancellation alert, not as an alert of its own: "this buyer may now negotiate directly".
- What to tune: Window 90 / 180 / 365 days. Fewer false alarms: only "nobody bid" or "all bids rejected", only the seven countries. Fewer misses: drop the title test and accept any award in the product class whose legal ground is a failed tender.
- Who else sees it: Anyone who reads TED result notices. In practice few do: a notice without a winner is not sent out as an opportunity, and the award without a call appears only after the contract is signed.

### Failed construction works tender, then awarded without a call

`w4fd-ted-works-failed-then-nocall-award`. Bench verdict **DEAD**: almost never followed by a tender: 2.8% of 6000, interval tops out at 3.2%

- Rule: If a buyer's result notice for construction works (CPV 45) reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days.
- Where public: TED result notices and TED award notices (ted.europa.eu, free, daily; reuse allowed with the source named). Legal ground and previous-procedure field: TED search API, no key.
- Signals issued: 6,000 in the bench file, scored 6,000; came true 167 (2.8%; 95% interval 2.4% to 3.2%).
- Baseline: same buyers on random days 0.05%; similar buyers on the same days 0.00%; lift 45.57 (16.22 to 128.01) and 335.0 (20.87 to 5376.99).
- Lead: median 87.0 days; 90% of the hits have 30 days or more, 47% have 90 or more.
- Knob (how long to wait): cautious: came true 1.5% (89), lift 19.17 (7.57 to 48.58), median lead 56.0 days; balanced: came true 2.8% (167), lift 45.57 (16.22 to 128.01), median lead 87.0 days; wide: came true 3.5% (170), lift 98.95 (22.08 to 443.56), median lead 101.5 days.
- Caveat: in 2 of the hits the award without a call carries the same procedure identifier as the failed notice (the buyer went on under the same file). They are real direct awards, but the join there is the procedure itself.
- Own count with the legal ground (signals to 27 Nov 2025, a full year of follow-up): strict 1.3% / 2.3% / 2.7% within 90 / 180 / 365 days of 7,080, against 0.03% / 0.04% / 0.06% after awarded tenders; median 96 days.
- Evidence bundles: 36 hits, 12 misses in `/bulk3/runs/prompthack-viran/evidence/w4fd-ted-works-failed-then-nocall-award/`.
  - Hit. What we saw: 19 Jan 2024, Spital- und Spendfonds Überlingen, Stiftung des öffentlichen Rechts (Germany) closes "Mittelspannungsanlage" with no winner, notice [39483-2024](https://ted.europa.eu/en/notice/-/detail/39483-2024). What we predicted: an award without a call for the same thing within 180 days. What happened: award notice [375697-2024](https://ted.europa.eu/en/notice/-/detail/375697-2024) on 25 Jun 2024, 158 days later, with the legal ground that the earlier procedure brought no suitable tenders.
  - Hit. What we saw: 22 Apr 2026, Gemeinde Thüringen (Austria) closes "Aussenanlage Gärtner - Thüringen - Neubau Kinderhaus" with no winner, notice [273162-2026](https://ted.europa.eu/en/notice/-/detail/273162-2026). What we predicted: an award without a call for the same thing within 180 days. What happened: award notice [595050-2026](https://ted.europa.eu/en/notice/-/detail/595050-2026) on 28 Aug 2026, 128 days later, with the legal ground that the earlier procedure brought only irregular or unacceptable tenders.
  - Miss. What we saw: 6 Feb 2025, Der Magistrat der Wissenschaftsstadt Darmstadt,, vertreten durch das (Germany), "Ausbau Jägertorstr. VG II", notice [81535-2025](https://ted.europa.eu/en/notice/-/detail/81535-2025). What we predicted: the same. What happened: no matching award without a call on TED up to 27 Nov 2026.
- What a supplier does: A contractor who did not bid (or bid too high) calls the buyer: after a works tender with no bids the buyer has about three months of negotiation ahead.
- What to tune: Window 90 / 180 / 365 days. Fewer false alarms: only "nobody bid" or "all bids rejected", only the seven countries. Fewer misses: drop the title test and accept any award in the product class whose legal ground is a failed tender.
- Who else sees it: Anyone who reads TED result notices. In practice few do: a notice without a winner is not sent out as an opportunity, and the award without a call appears only after the contract is signed.

### Failed medical or laboratory tender, then bought without a call

`w4fd-ted-medical-lab-failed-then-nocall-award`. Bench verdict **DEAD**: almost never followed by a tender: 2.8% of 6000, interval tops out at 3.2%

- Rule: If a buyer's result notice for medical or laboratory goods (CPV 33, 38) reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days.
- Where public: TED result notices and TED award notices (ted.europa.eu, free, daily; reuse allowed with the source named). Legal ground and previous-procedure field: TED search API, no key.
- Signals issued: 6,000 in the bench file, scored 6,000; came true 167 (2.8%; 95% interval 2.4% to 3.2%).
- Baseline: same buyers on random days 0.27%; similar buyers on the same days 0.03%; lift 10.04 (6.08 to 16.58) and 72.83 (19.83 to 267.42).
- Lead: median 47.0 days; 64% of the hits have 30 days or more, 24% have 90 or more.
- Knob (how long to wait): cautious: came true 2.1% (128), lift 11.21 (6.13 to 20.49), median lead 33.0 days; balanced: came true 2.8% (167), lift 10.04 (6.08 to 16.58), median lead 47.0 days; wide: came true 3.0% (138), lift 6.34 (4.05 to 9.94), median lead 51.0 days.
- Caveat: in 14 of the hits the award without a call carries the same procedure identifier as the failed notice (the buyer went on under the same file). They are real direct awards, but the join there is the procedure itself.
- Own count with the legal ground (signals to 27 Nov 2025, a full year of follow-up): strict 1.8% / 2.6% / 3.1% within 90 / 180 / 365 days of 6,799, against 0.25% / 0.42% / 0.57% after awarded tenders; median 64 days.
- Evidence bundles: 36 hits, 12 misses in `/bulk3/runs/prompthack-viran/evidence/w4fd-ted-medical-lab-failed-then-nocall-award/`.
  - Hit. What we saw: 1 Sep 2025, Bremer Straßenbahn AG (Germany) closes "Lieferung und Montage von Überfahrmessgeräten" with no winner, notice [568868-2025](https://ted.europa.eu/en/notice/-/detail/568868-2025). What we predicted: an award without a call for the same thing within 180 days. What happened: award notice [783094-2025](https://ted.europa.eu/en/notice/-/detail/783094-2025) on 26 Nov 2025, 86 days later, with the legal ground that the earlier procedure brought no suitable tenders.
  - Hit. What we saw: 26 Jun 2024, Aalto University Foundation sr (Finland) closes "Two Macromolecular Separation Systems with multiple Detectors" with no winner, notice [380089-2024](https://ted.europa.eu/en/notice/-/detail/380089-2024). What we predicted: an award without a call for the same thing within 180 days. What happened: award notice [520055-2024](https://ted.europa.eu/en/notice/-/detail/520055-2024) on 29 Aug 2024, 64 days later, with the legal ground that the earlier procedure brought no suitable tenders.
  - Miss. What we saw: 17 Nov 2025, A.O. Sant'Andrea (Italy), "Fornitura di sistemi macchina-reagenti e del materiale di consumo per indagini di sequenziamento di acidi nucl", notice [759283-2025](https://ted.europa.eu/en/notice/-/detail/759283-2025). What we predicted: the same. What happened: no matching award without a call on TED up to 27 Nov 2026.
- What a supplier does: Sales rep calls the hospital or laboratory with an offer on the failed tender's terms; the buyer still needs the goods.
- What to tune: Window 90 / 180 / 365 days. Fewer false alarms: only "nobody bid" or "all bids rejected", only the seven countries. Fewer misses: drop the title test and accept any award in the product class whose legal ground is a failed tender.
- Who else sees it: Anyone who reads TED result notices. In practice few do: a notice without a winner is not sent out as an opportunity, and the award without a call appears only after the contract is signed.

### Failed IT tender, then bought without a call

`w4fd-ted-it-failed-then-nocall-award`. Bench verdict **DEAD**: almost never followed by a tender: 2.9% of 6000, interval tops out at 3.3%

- Rule: If a buyer's result notice for IT (CPV 48, 72, 302) reports no winner in any lot, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days.
- Where public: TED result notices and TED award notices (ted.europa.eu, free, daily; reuse allowed with the source named). Legal ground and previous-procedure field: TED search API, no key.
- Signals issued: 6,000 in the bench file, scored 6,000; came true 171 (2.9%; 95% interval 2.5% to 3.3%).
- Baseline: same buyers on random days 0.10%; similar buyers on the same days 0.00%; lift 25.46 (11.8 to 54.92) and 343.0 (21.37 to 5504.89).
- Lead: median 54.0 days; 66% of the hits have 30 days or more, 25% have 90 or more.
- Knob (how long to wait): cautious: came true 2.1% (129), lift 25.21 (10.44 to 60.83), median lead 34.0 days; balanced: came true 2.9% (171), lift 25.46 (11.8 to 54.92), median lead 54.0 days; wide: came true 3.1% (140), lift 14.78 (7.67 to 28.46), median lead 57.0 days.
- Caveat: in 3 of the hits the award without a call carries the same procedure identifier as the failed notice (the buyer went on under the same file). They are real direct awards, but the join there is the procedure itself.
- Own count with the legal ground (signals to 27 Nov 2025, a full year of follow-up): strict 1.2% / 1.7% / 2.1% within 90 / 180 / 365 days of 4,597, against 0.02% / 0.02% / 0.03% after awarded tenders; median 74 days.
- Evidence bundles: 36 hits, 12 misses in `/bulk3/runs/prompthack-viran/evidence/w4fd-ted-it-failed-then-nocall-award/`.
  - Hit. What we saw: 30 May 2024, Domstolsstyrelsen (Denmark) closes "Applikationsvedligeholdelse, videreudvikling  og support af DSI-Applikationerne" with no winner, notice [320699-2024](https://ted.europa.eu/en/notice/-/detail/320699-2024). What we predicted: an award without a call for the same thing within 180 days. What happened: award notice [602686-2024](https://ted.europa.eu/en/notice/-/detail/602686-2024) on 7 Oct 2024, 130 days later, with the legal ground that the earlier procedure brought only irregular or unacceptable tenders.
  - Hit. What we saw: 4 Sep 2025, Ministerie van Landbouw, Visserij, Voedselzekerheid en Natuur (Netherlands) closes "Het betrouwbaar vaststellen van het motorvermogen tijdens visactiviteiten via sensoren en blackboxsystemen" with no winner, notice [577116-2025](https://ted.europa.eu/en/notice/-/detail/577116-2025). What we predicted: an award without a call for the same thing within 180 days. What happened: award notice [858906-2025](https://ted.europa.eu/en/notice/-/detail/858906-2025) on 23 Dec 2025, 110 days later, with the legal ground that the earlier procedure brought no suitable tenders.
  - Miss. What we saw: 8 Oct 2025, Järvi-Saimaan Palvelut Oy (Finland), "Järvi-Saimaan Palvelut Oy:n ICT-kumppanin kilpailutus", notice [658193-2025](https://ted.europa.eu/en/notice/-/detail/658193-2025). What we predicted: the same. What happened: no matching award without a call on TED up to 27 Nov 2026.
- What a supplier does: Vendor calls the buyer; after rejected bids the buyer may negotiate with the first-round bidders only, so having bid matters.
- What to tune: Window 90 / 180 / 365 days. Fewer false alarms: only "nobody bid" or "all bids rejected", only the seven countries. Fewer misses: drop the title test and accept any award in the product class whose legal ground is a failed tender.
- Who else sees it: Anyone who reads TED result notices. In practice few do: a notice without a winner is not sent out as an opportunity, and the award without a call appears only after the contract is signed.

### Some lots failed, then bought without a call

`w4fd-ted-failed-lots-then-nocall-award`. Bench verdict **DEAD**: almost never followed by a tender: 1.0% of 6000, interval tops out at 1.3%

- Rule: If a buyer's result notice reports no winner for some of the lots, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days.
- Where public: TED result notices and TED award notices (ted.europa.eu, free, daily; reuse allowed with the source named). Legal ground and previous-procedure field: TED search API, no key.
- Signals issued: 6,000 in the bench file, scored 6,000; came true 62 (1.0%; 95% interval 0.8% to 1.3%).
- Baseline: same buyers on random days 0.14%; similar buyers on the same days 0.01%; lift 7.15 (3.53 to 14.5) and 56.82 (8.63 to 374.16).
- Lead: median 37.0 days; 55% of the hits have 30 days or more, 18% have 90 or more.
- Knob (how long to wait): cautious: came true 0.9% (51), lift 9.33 (3.88 to 22.43), median lead 24.0 days; balanced: came true 1.0% (62), lift 7.15 (3.53 to 14.5), median lead 37.0 days; wide: came true 1.2% (54), lift 4.2 (2.3 to 7.68), median lead 49.0 days.
- Caveat: in 3 of the hits the award without a call carries the same procedure identifier as the failed notice (the buyer went on under the same file). They are real direct awards, but the join there is the procedure itself.
- Own count with the legal ground (signals to 27 Nov 2025, a full year of follow-up): strict 0.4% / 0.6% / 0.8% within 90 / 180 / 365 days of 31,279, against 0.09% / 0.13% / 0.17% after awarded tenders; median 80 days.
- Evidence bundles: 37 hits, 12 misses in `/bulk3/runs/prompthack-viran/evidence/w4fd-ted-failed-lots-then-nocall-award/`.
  - Hit. What we saw: 29 Aug 2025, Jammerbugt kommune (Denmark) closes "Glatførebekæmpelse og snerydning 2025-2029" with no winner, notice [563925-2025](https://ted.europa.eu/en/notice/-/detail/563925-2025). What we predicted: an award without a call for the same thing within 180 days. What happened: award notice [818614-2025](https://ted.europa.eu/en/notice/-/detail/818614-2025) on 10 Dec 2025, 103 days later, with the legal ground that the earlier procedure brought no suitable tenders.
  - Hit. What we saw: 12 Aug 2024, Sansia Oy (Finland) closes "Hammashuollon instrumentit ja pienlaitteet" with no winner, notice [483594-2024](https://ted.europa.eu/en/notice/-/detail/483594-2024). What we predicted: an award without a call for the same thing within 180 days. What happened: award notice [713407-2024](https://ted.europa.eu/en/notice/-/detail/713407-2024) on 22 Nov 2024, 102 days later, with the legal ground that the earlier procedure brought no suitable tenders.
  - Miss. What we saw: 14 Mar 2024, Wojewódzki Szpital Podkarpacki im. Jana Pawła II w Krośnie (Poland), "Zakup wraz z dostawą systemu stabilizacji kręgosłupa, protez i asortymentu do zespoleń ortopedycznych na Blok ", notice [155990-2024](https://ted.europa.eu/en/notice/-/detail/155990-2024). What we predicted: the same. What happened: no matching award without a call on TED up to 27 Nov 2026.
- What a supplier does: Nothing on its own. Too rare.
- What to tune: Window 90 / 180 / 365 days. Fewer false alarms: only "nobody bid" or "all bids rejected", only the seven countries. Fewer misses: drop the title test and accept any award in the product class whose legal ground is a failed tender.
- Who else sees it: Anyone who reads TED result notices. In practice few do: a notice without a winner is not sent out as an opportunity, and the award without a call appears only after the contract is signed.

### The direct award names the failed procedure (exact identifier, all countries)

`w4fd-ted-failed-procedure-named-in-direct-award`. Bench verdict **PARTIAL**: fails: hit rate (0.4%, 95% interval 0.2% to 0.5% (lower end must reach 10%)); fails: the code is not in tenders before the signal (3 of 26 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.15 (95% interval 1.13 to 1.17) over a baseline of 81%; need 1.5 with the lower end above 1.2)

- Rule: If a buyer's result notice reports a lot without a winner, expect an award notice without a call that quotes the identifier of the failed procedure as its legal ground (field 'identifier of the previous procedure that justifies direct award') within 180 days.
- Where public: TED result notices and TED award notices (ted.europa.eu, free, daily; reuse allowed with the source named). Legal ground and previous-procedure field: TED search API, no key.
- Signals issued: 6,000 in the bench file, scored 6,000; came true 22 (0.4%; 95% interval 0.2% to 0.5%).
- Baseline: same buyers on random days 80.60%; similar buyers on the same days 76.98%; lift 1.15 (1.13 to 1.17) and 1.2 (1.18 to 1.22).
- Lead: median 57.5 days; 77% of the hits have 30 days or more, 23% have 90 or more.
- Knob (how long to wait): cautious: came true 0.3% (17), lift 1.15 (1.13 to 1.17), median lead 42.0 days; balanced: came true 0.4% (22), lift 1.15 (1.13 to 1.17), median lead 57.5 days; wide: came true 0.3% (14), lift 1.12 (1.11 to 1.14), median lead 59.5 days.
- Evidence bundles: 37 hits, 12 misses in `/bulk3/runs/prompthack-viran/evidence/w4fd-ted-failed-procedure-named-in-direct-award/`.
  - Hit. What we saw: 4 Aug 2025, Deutsches Zentrum für Luft- und Raumfahrt e.V. (DLR) - Lampoldshausen (Germany) closes "Hydrogenium: Lot 240 - Flare" with no winner, notice [508372-2025](https://ted.europa.eu/en/notice/-/detail/508372-2025). What we predicted: an award without a call for the same thing within 180 days. What happened: award notice [47832-2026](https://ted.europa.eu/en/notice/-/detail/47832-2026) on 22 Jan 2026, 171 days later, quoting the failed procedure's identifier 2d13339e-698b-4685-a8fe-babd041b96fb.
  - Hit. What we saw: 15 Sep 2025, Poliisihallitus (Finland) closes "Litterointipalvelut" with no winner, notice [599093-2025](https://ted.europa.eu/en/notice/-/detail/599093-2025). What we predicted: an award without a call for the same thing within 180 days. What happened: award notice [904-2026](https://ted.europa.eu/en/notice/-/detail/904-2026) on 2 Jan 2026, 109 days later, quoting the failed procedure's identifier 88e7ace4-9cb2-40ac-8043-2994996b3508.
  - Miss. What we saw: 27 Aug 2024, Miejski Zakład Komunikacji w Toruniu spółka z ograniczoną odpowiedzialnością (Poland), "Dostawa 2 pojazdów technicznych, w tym 1 sztuki pojazdu specjalnego (pomocy drogowej – holownika) oraz 1 sztuk", notice [513446-2024](https://ted.europa.eu/en/notice/-/detail/513446-2024). What we predicted: the same. What happened: no matching award without a call on TED up to 27 Nov 2026.
- What a supplier does: Not a prediction rule (too rare) but the cleanest proof set, and a data feature: Viran can link a direct award to the failed tender it replaces by one field, and show who got it.
- What to tune: Window 90 / 180 / 365 days. Fewer false alarms: only "nobody bid" or "all bids rejected", only the seven countries. Fewer misses: drop the title test and accept any award in the product class whose legal ground is a failed tender.
- Who else sees it: Anyone who reads TED result notices. In practice few do: a notice without a winner is not sent out as an opportunity, and the award without a call appears only after the contract is signed.

### Bulgaria: the direct award names the failed procedure (exact identifier)

`w4fd-ted-bg-failed-procedure-named-in-direct-award`. Bench verdict **PARTIAL**: fails: hit rate (5.9%, 95% interval 5.3% to 6.5% (lower end must reach 10%))

- Rule: If a Bulgarian buyer's result notice reports a lot without a winner, expect an award notice without a call that quotes the identifier of the failed procedure as its legal ground (field 'identifier of the previous procedure that justifies direct award') within 180 days.
- Where public: TED result notices and TED award notices (ted.europa.eu, free, daily; reuse allowed with the source named). Legal ground and previous-procedure field: TED search API, no key.
- Signals issued: 5,378 in the bench file, scored 5,378; came true 316 (5.9%; 95% interval 5.3% to 6.5%).
- Baseline: same buyers on random days 91.39%; similar buyers on the same days 68.55%; lift 1.06 (1.05 to 1.07) and 1.41 (1.39 to 1.44).
- Lead: median 67.0 days; 90% of the hits have 30 days or more, 34% have 90 or more.
- Knob (how long to wait): cautious: came true 3.9% (212), lift 1.07 (1.05 to 1.08), median lead 54.5 days; balanced: came true 5.9% (316), lift 1.06 (1.05 to 1.07), median lead 67.0 days; wide: came true 5.8% (243), lift 1.04 (1.03 to 1.05), median lead 80.0 days.
- Evidence bundles: 36 hits, 12 misses in `/bulk3/runs/prompthack-viran/evidence/w4fd-ted-bg-failed-procedure-named-in-direct-award/`.
  - Hit. What we saw: 16 Feb 2026, ОБЩИНА ПЕРНИК (Bulgaria) closes "Изготвяне на оценка на съответствието на инвестиционния проект и упражняване на строителен надзор по време на " with no winner, notice [108398-2026](https://ted.europa.eu/en/notice/-/detail/108398-2026). What we predicted: an award without a call for the same thing within 180 days. What happened: award notice [523379-2026](https://ted.europa.eu/en/notice/-/detail/523379-2026) on 29 Jul 2026, 163 days later, quoting the failed procedure's identifier 6e30662d-9233-4e74-b1e4-a2fc5f8eb4d1.
  - Miss. What we saw: 16 Oct 2025, ВТОРА СПЕЦИАЛИЗИРАНА АКУШЕРО-ГИНЕКОЛОГИЧНА БОЛНИЦА ЗА (Bulgaria), "Абонаментно извънгаранционно техническо обслужване на медицинска апаратура и оборудване", notice [682654-2025](https://ted.europa.eu/en/notice/-/detail/682654-2025). What we predicted: the same. What happened: no matching award without a call on TED up to 27 Nov 2026.
- What a supplier does: In Bulgaria every direct award after a failure carries the identifier: Viran can show suppliers which failed tenders were closed by negotiation and with whom.
- What to tune: Window 90 / 180 / 365 days. Fewer false alarms: only "nobody bid" or "all bids rejected", only the seven countries. Fewer misses: drop the title test and accept any award in the product class whose legal ground is a failed tender.
- Who else sees it: Anyone who reads TED result notices. In practice few do: a notice without a winner is not sent out as an opportunity, and the award without a call appears only after the contract is signed.

## 11. What contradicts an earlier claim

- w4-cancel-deep's IDEAS.md guessed that failed lots which never come back as a call (works: 94%) are probably bought by direct award, negotiated procedure or under a framework. Measured: an award without a call that names the failure follows 2.7% of failed works tenders and 0.3% of single failed works lots. The missing purchases are not on TED as awards without a call. Frameworks stay untested (call-offs are not published).
- Wave 3 (w3-cancellations) wrote: after "no bids" 4.5% are followed within a year by a direct award under the same title, against 1.56% after awarded tenders. Our same-title figure for whole failures with no bids is 6.7% against 1.3% (near-identical title; with the looser test 9.2% against 3.4%; different cohort). The direction holds. The title test alone is contaminated in medical, where awarded tenders show 4.3%.
- "Bids too expensive" does not lead to a direct award: 1.5% strict. The idea that a buyer who found the bids too high then negotiates directly is not what TED shows.
- **A title match on the first 30 characters is too loose for joins inside one buyer.** It is what the w4-cancel-deep cards use and what our first run used. With it our rule "nobody bid in Poland, Bulgaria or Latvia" scored PROVEN (11.5%, 533 of 4,627). With 100 characters it scores PARTIAL (7.5%, 346 of 4,627). Of the first 332 buyer-and-title hits we had bundled, 61 had titles that were not near-identical and were taken out. Another 78 that pass our near-identical test but not the bench's literal one (a quotation mark, a suffix, a batch number) were taken out too, so every bundled buyer-and-title hit is a hit on the card and carries the failure ground. The folders are kept in the work directory under removed_loose_title/ and removed_not_bench_hit/. Other cards that join one buyer's notices by the title start may be too high in the same way; we did not re-run them.
- New, not claimed before: the failure ground coded in the award notice turns a fuzzy title match into a stated one, and the previous-procedure field gives an exact join in one case in five (always in Bulgaria).

## 12. Files

- Bench files: `hackathon/lab/signals/w4/w4fd-*.json`; cards `hackathon/lab/cards/w4/w4fd-*`; tender lists `hackathon/lab/corpus_extra/w4fd-nocall-awards.jsonl` and `w4fd-prev-procedure-ids.jsonl` (links into the work directory).
- Evidence bundles: `/bulk3/runs/prompthack-viran/evidence/w4fd-*/`. Every buyer-and-title hit there passes three tests: the bench rule, our near-identical title test, and the failure ground quoted from the award notice. 15 candidates were rejected by the script because buyer name and registration number differ between the two notices.
- Pairs: `hackathon/signals/proof/w4-fail-direct-pairs.csv` (419 pairs, every one with both PDFs opened and saved in a bundle). Another 565 exact-identifier pairs from the data, not opened one by one, are in `idjoin_pairs_not_opened.csv` in the work directory.
- Work files: `/bulk2/runs/prompthack-viran/work/w4-fail-direct/` (fd.duckdb; stats7.json, stats2b.json, stats3.json, older runs stats1.json to stats5.json; api/ with the legal grounds per month; scripts/; IDEAS.md).
