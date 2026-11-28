# Cancelled tenders in Finland and Norway: do they come back, and how much warning does the cancellation give?

**Verdict: WORKS as a short-notice signal, and the stated reason decides how well.** In Finland 28.7% of tenders cancelled before award came back within 90 days as a new call from the same buyer under the same title (32.8% within 365 days), against 0.2% (1.4%) for tenders that were awarded normally. In Norway 15.6% (18.3%) against 0.1% (0.5%). The warning is short: the new call comes a median of 14 days after the cancellation notice in Finland and 15 days in Norway, and in Finland 15.8% of cancellation notices appear when the new call is already public (no warning at all).

Viran's hypothesis was: the need is still there, budgets are the usual reason, so a cancellation predicts a relaunch. Measured on every cancellation the two national portals have published:

- The first half holds. A cancelled tender is far more likely to be followed by a same-title call than an awarded one (1,979 of 6,899 against 66 of 31,653 within 90 days in Finland).
- The second half does not. Budget is a rare stated reason: 131 of 2,968 Finnish eForms cancellations carry the code "insufficient funds" (4.4%), while 1,250 (42.1%) carry "technical or procedural error". Budget cancellations come back under the same title less often (26.3% within 365 days in Finland, 16.7% in Norway) than procedural ones (38.3% and 27.1%), but when they do the warning is the longest (median 50 days in Finland, 67 in Norway).
- False alarms are real: even in the best reason group about six in ten cancellations are not followed by a same-title call within a year.

## What was measured

- **Finland (Hilma, hankintailmoitukset.fi):** the full public index, 2018-09-07 to 2026-11-27. 7,250 procedures cancelled before award, found as three kinds of notice: an eForms result notice in which every lot is "closed, no winner"; an old-form award notice marked "not awarded"; an old-form call notice re-published as cancelled. Each kind was confirmed from the notice itself (public JSON), not from the title.
- **Norway (Doffin, doffin.no):** the full public search index, 2017-01-02 to 2026-11-28. 8,560 procedures with a notice of type "cancelled or no contract concluded"; 571 of them also awarded a contract (partial) and 31 have no buyer number or no usable title; these are left out and 7,958 are counted.
- **Signal day S** = the day the cancellation notice was published on the portal. **Tender day T** = the day the new call was published. Lead = T minus S.
- A window (30, 90, 180, 365 days) is counted only for cancellations old enough for the whole window to have passed by 2026-11-27.

## The rule (one sentence per country)

- **Finland:** a relaunch is a call notice (not a correction, not a cancelled version) from the same buyer (same business ID) in a different Hilma procedure whose first call is later than the cancellation day and whose title is identical to a title of the cancelled procedure after normalisation (lower case; years, punctuation and the words for "discontinued", "re-tender" and "notice" removed).
- **Norway:** a relaunch is a competition notice that shares a buyer organisation number with the cancelled notice, belongs to a different Doffin procedure whose first competition notice is later than the cancellation day, and has an identical title after normalisation (lower case; case numbers, years, punctuation and the words for "cancelled", "new announcement", "procurement" removed).
- This is a rule, not an identifier: neither portal links a cancelled procedure to its successor. The join is deliberately strict; looser joins are measured below.
- **Baseline:** tenders that were awarded normally (Finland: award notice naming a winner; Norway: contract award notice), same rule, clock started at the award notice.

## Numbers

### Finland

| Group | Cancelled procedures | New call already public on or before the cancellation day | New call within 30 d | 90 d | 180 d | 365 d | Lead: median (quartiles) | Lead at least 7 d | Lead at least 30 d |
|---|---|---|---|---|---|---|---|---|---|
| **Cancelled before award** | 7,250 | 15.8% (1,143/7,250) | 22.9% (1,632/7,123) | 28.7% (1,979/6,899) | 31.7% (2,104/6,639) | 32.8% (1,947/5,943) | 14 d (4 to 41) | 66.9% | 30.9% |
| BASELINE: awarded normally | 33,505 | 3.8% (1,288/33,505) | 0.1% (20/32,803) | 0.2% (66/31,653) | 0.5% (146/29,940) | 1.4% (381/26,874) | 221 d (148 to 266) | 98.4% | 95.3% |

### Norway

| Group | Cancelled procedures | New call already public on or before the cancellation day | New call within 30 d | 90 d | 180 d | 365 d | Lead: median (quartiles) | Lead at least 7 d | Lead at least 30 d |
|---|---|---|---|---|---|---|---|---|---|
| **Cancelled before award** | 7,958 | 7.1% (172/2,439) | 12.2% (959/7,860) | 15.6% (1,202/7,718) | 17.3% (1,304/7,533) | 18.3% (1,302/7,121) | 15 d (5 to 52) | 69.0% | 35.3% |
| BASELINE: awarded normally | 29,678 | not measurable | 0.0% (11/29,447) | 0.1% (26/29,016) | 0.2% (44/28,310) | 0.5% (128/26,756) | 232 d (120 to 292) | 99.2% | 92.2% |

In the Norwegian tables the "already public" column is over the notices that carry a procedure number (see below); the windows are over all counted cancellations.

Reading: within 90 days a cancelled Finnish tender is followed by a same-title call 138 times as often as an awarded one; a Norwegian one 174 times. When an awarded tender is followed by a same-title call it is the next contract round (median 221 days later in Finland, 232 in Norway), not a relaunch.

### Relaunches already published on or before the cancellation day (no lead: reported separately)

- Finland: 1,143 of 7,250 (15.8%). The buyer published the new call first and the cancellation notice afterwards (or on the same day). For these the cancellation notice is useless as a warning.
- Norway: 172 of 2,439 notices that carry a procedure number (7.1%). For old-form notices (2017 to 2023) Doffin gives no link from the cancellation to its own original call, so this cannot be measured there; 36 further old-form cases were caught through the new call's own version history.
- Leaving those out, the share with a new call after the cancellation is: Finland 26.0% (1,559/6,002) within 30 days, 32.2% (1,873/5,817) within 90, 35.4% (1,983/5,605) within 180, 36.4% (1,826/5,016) within 365; Norway 12.5% (956/7,661), 15.8% (1,193/7,530), 17.6% (1,296/7,351), 18.6% (1,295/6,972).

### Lead (relaunches within 365 days)

- Finland: n = 1,947; median 14 days; quartiles 4 to 41 days; at least 7 days: 66.9% (1,302/1,947); at least 30 days: 30.9% (602/1,947).
- Norway: n = 1,302; median 15 days; quartiles 5 to 52 days; at least 7 days: 69.0% (899/1,302); at least 30 days: 35.3% (459/1,302).
- The new call then stays open: in Finland a median of 31 days (quartiles 22 to 35; n = 2,335), so from the cancellation notice to the new bid deadline a supplier has a median of 48 days (quartiles 34 to 84).

## By stated reason (the tuning knob)

How the reason was read. Finland: the structured code in the eForms result notice where there is one (no-rece = no bids; ins-fund = too expensive or over budget; all-rej, one-admis = bids rejected or only one valid bid; tch-pr-error, rev-buyer, rev-body = procedural error, review or court; chan-need = need changed); otherwise keyword rules on the buyer's free text, applied only to the sentences that mention the discontinuation and tried in this order: no bids ("ei saatu tarjouksia", "inga anbud"), too expensive or over budget ("ylittää", "määräraha", "hintataso", "kustannusarvio", "budjetti"), bids rejected or one valid bid ("hylätty", "vain yksi tarjous"), procedural error or court ("virhe", "markkinaoikeus", "epäselvä", "hankintaoikaisu", "muutoksia"), need changed ("tarve on muuttunut", "ei toteuteta", "luovutaan"); otherwise the old-form tick-box; otherwise "other or not stated". The full patterns are in scripts/06_stats_hilma.py. Norway: the notice field "reason why a winner was not chosen"; otherwise Norwegian keyword rules (scripts/10_doffin_match.py).

Finland: reason from a structured code for 2,742 procedures, from keywords for 1,393, none for 3,115.

### Finland, all cancellations

| Group | Cancelled procedures | New call already public on or before the cancellation day | New call within 30 d | 90 d | 180 d | 365 d | Lead: median (quartiles) | Lead at least 7 d | Lead at least 30 d |
|---|---|---|---|---|---|---|---|---|---|
| other or not stated | 2,967 | 16.8% (498/2,967) | 23.3% (685/2,943) | 29.4% (856/2,914) | 31.7% (913/2,884) | 33.9% (933/2,751) | 13 d (4 to 41) | 65.1% | 29.9% |
| procedural error, review or court | 2,427 | 17.5% (425/2,427) | 30.3% (719/2,370) | 36.1% (820/2,270) | 39.3% (844/2,145) | 38.3% (671/1,750) | 12 d (4 to 30) | 65.1% | 25.5% |
| no bids or all bids rejected (old form tick-box) | 443 | 9.0% (40/443) | 8.1% (36/443) | 12.9% (57/443) | 15.8% (70/443) | 17.4% (77/443) | 36 d (10 to 92) | 80.5% | 53.2% |
| bids rejected or only one valid bid | 423 | 15.8% (67/423) | 19.3% (78/405) | 26.3% (99/377) | 30.7% (103/335) | 35.7% (99/277) | 15 d (5 to 54) | 69.7% | 36.4% |
| no bids | 318 | 11.0% (35/318) | 11.6% (35/303) | 15.6% (43/276) | 17.7% (44/249) | 18.0% (38/211) | 28 d (6 to 54) | 73.7% | 44.7% |
| too expensive or over budget | 281 | 8.5% (24/281) | 9.7% (27/279) | 16.0% (41/257) | 23.0% (54/235) | 26.3% (56/213) | 50 d (18 to 154) | 87.5% | 53.6% |
| need changed | 243 | 12.8% (31/243) | 12.1% (28/232) | 15.0% (32/214) | 18.9% (38/201) | 21.7% (33/152) | 18 d (5 to 81) | 69.7% | 36.4% |
| other reason stated | 148 | 15.5% (23/148) | 16.2% (24/148) | 20.9% (31/148) | 25.9% (38/147) | 27.4% (40/146) | 14 d (4 to 72) | 67.5% | 40.0% |

### Finland, eForms cancellations by the code exactly as published (Sep 2023 to Nov 2026)

| Group | Cancelled procedures | New call already public on or before the cancellation day | New call within 30 d | 90 d | 180 d | 365 d | Lead: median (quartiles) | Lead at least 7 d | Lead at least 30 d |
|---|---|---|---|---|---|---|---|---|---|
| tch-pr-error: technical or procedural error | 1,250 | 19.8% (248/1,250) | 34.0% (407/1,198) | 40.1% (444/1,108) | 44.0% (439/998) | 41.1% (266/647) | 12 d (4 to 26) | 65.0% | 22.6% |
| other | 584 | 21.2% (124/584) | 22.3% (125/560) | 29.7% (156/526) | 32.0% (157/490) | 37.6% (127/338) | 11 d (4 to 39) | 63.0% | 29.1% |
| no-rece: no bids received | 269 | 11.9% (32/269) | 13.0% (33/254) | 15.0% (34/227) | 17.0% (34/200) | 16.7% (27/162) | 18 d (4 to 36) | 63.0% | 29.6% |
| chan-need: need changed | 216 | 13.9% (30/216) | 13.7% (28/205) | 17.1% (32/187) | 22.0% (38/173) | 25.4% (31/122) | 17 d (5 to 62) | 67.7% | 32.3% |
| all-rej: all bids rejected | 191 | 17.8% (34/191) | 14.8% (27/182) | 18.8% (31/165) | 24.1% (33/137) | 29.4% (30/102) | 14 d (5 to 68) | 63.3% | 36.7% |
| one-admis: only one admissible bid | 156 | 17.3% (27/156) | 19.7% (29/147) | 28.9% (39/135) | 30.8% (37/120) | 33.0% (32/97) | 16 d (4 to 34) | 65.6% | 34.4% |
| ins-fund: insufficient funds | 131 | 11.5% (15/131) | 4.7% (6/129) | 12.0% (13/108) | 20.9% (18/86) | 16.9% (11/65) | 54 d (14 to 91) | 100.0% | 54.5% |
| no code | 95 | 28.4% (27/95) | 22.1% (21/95) | 26.3% (25/95) | 30.5% (29/95) | 32.6% (31/95) | 11 d (2 to 76) | 54.8% | 32.3% |
| rev-buyer: buyer decision after a review request | 88 | 19.3% (17/88) | 19.3% (16/83) | 28.6% (22/77) | 35.7% (25/70) | 35.3% (18/51) | 36 d (21 to 77) | 88.9% | 55.6% |
| rev-body: decision of a review body or court | 20 | 25.0% (5/20) | 10.0% (2/20) | 16.7% (3/18) | 18.8% (3/16) | 30.0% (3/10) | 58 d (32 to 202) | 66.7% | 66.7% |
| no-signed: winner did not sign | 8 | 0.0% (0/8) | 14.3% (1/7) | 28.6% (2/7) | 28.6% (2/7) | 25.0% (1/4) | 1 d (1 to 1) | 0.0% | 0.0% |

### Norway

Reason from the notice field for 1,805 procedures, from keywords for 98, none for 6,055 (the old forms offer only "other" or "no tenders or all rejected").

| Group | Cancelled procedures | New call already public on or before the cancellation day | New call within 30 d | 90 d | 180 d | 365 d | Lead: median (quartiles) | Lead at least 7 d | Lead at least 30 d |
|---|---|---|---|---|---|---|---|---|---|
| not stated | 3,051 | 2.7% (11/414) | 6.8% (208/3,051) | 8.8% (267/3,050) | 9.9% (300/3,045) | 11.2% (339/3,038) | 14 d (4 to 63) | 65.2% | 39.2% |
| other (ticked "other") | 3,004 | 9.2% (75/812) | 17.8% (525/2,953) | 22.3% (643/2,886) | 24.6% (689/2,801) | 25.8% (674/2,613) | 14 d (5 to 43) | 69.3% | 31.5% |
| no bids or all bids rejected (old form tick-box) | 620 | not measurable | 10.3% (64/620) | 13.9% (86/620) | 15.8% (98/620) | 16.9% (105/620) | 15 d (6 to 63) | 73.3% | 39.0% |
| procedural error, review or court | 344 | 10.1% (33/327) | 18.7% (61/326) | 24.8% (74/298) | 26.8% (73/272) | 27.1% (54/199) | 18 d (6 to 60) | 72.2% | 37.0% |
| bids rejected or only one valid bid | 320 | 5.5% (17/309) | 13.1% (41/314) | 16.5% (49/297) | 19.2% (51/265) | 20.5% (45/220) | 18 d (4 to 36) | 68.9% | 28.9% |
| need changed | 252 | 9.9% (23/233) | 16.5% (40/242) | 22.5% (51/227) | 24.5% (53/216) | 26.5% (45/170) | 14 d (5 to 61) | 71.1% | 40.0% |
| no bids | 191 | 5.9% (11/188) | 7.5% (14/187) | 9.4% (17/181) | 12.0% (20/166) | 13.6% (18/132) | 14 d (6 to 74) | 72.2% | 33.3% |
| too expensive or over budget | 173 | 1.3% (2/153) | 3.7% (6/164) | 9.0% (14/156) | 13.1% (19/145) | 16.7% (21/126) | 67 d (21 to 112) | 85.7% | 71.4% |
| contract not signed | 3 | 0.0% (0/3) | 0.0% (0/3) | 33.3% (1/3) | 33.3% (1/3) | 33.3% (1/3) | 69 d (69 to 69) | 100.0% | 100.0% |

### What to tune

- **Alert first on procedural cancellations** (error in the documents, review request, court) and on "bids rejected or only one valid bid": in Finland 38.3% and 35.7% come back under the same title within a year, most of them fast (median 12 and 15 days). The buyer still wants the same thing and only repairs the tender.
- **Budget cancellations are the slow, uncertain ones**: 26.3% come back under the same title within a year in Finland (16.9% for the eForms code alone), but with a median lead of 50 days and 53.6% of them with at least 30 days. Worth a watch-list entry with a long horizon, not an immediate alert.
- **No bids and need changed are the weakest**: 18.0% and 21.7% within a year in Finland.
- **Loosening the title rule finds more relaunches but the baseline rises faster** (Finland):

| Join rule | Window | Cancelled procedures with a new call | Baseline (normal award) with a new call | Ratio |
|---|---|---|---|---|
| Same buyer, identical normalised title (the headline rule) | 90 d | 1979/6899 = 28.7% | 66/31653 = 0.2% | 137.6x |
| Same buyer, identical normalised title (the headline rule) | 365 d | 1947/5943 = 32.8% | 381/26874 = 1.4% | 23.1x |
| Same buyer, at least half of the title words shared | 90 d | 2486/6899 = 36.0% | 813/31653 = 2.6% | 14.0x |
| Same buyer, at least half of the title words shared | 365 d | 2544/5943 = 42.8% | 2080/26874 = 7.7% | 5.5x |
| Same buyer, same 4-digit CPV class, any title | 90 d | 3641/6899 = 52.8% | 8119/31653 = 25.7% | 2.1x |
| Same buyer, same 4-digit CPV class, any title | 365 d | 3985/5943 = 67.1% | 11649/26874 = 43.3% | 1.5x |

- The same loosening by reason (Finland, 365-day cohort, share with a new call from the same buyer):

| Stated reason | Cancelled (365-day cohort) | Identical title | At least half the title words | Same 4-digit CPV class |
|---|---|---|---|---|
| other or not stated | 2751 | 933 = 33.9% | 1218 = 44.3% | 1898 = 69.0% |
| procedural error, review or court | 1750 | 671 = 38.3% | 848 = 48.5% | 1207 = 69.0% |
| no bids or all bids rejected (old form tick-box) | 443 | 77 = 17.4% | 123 = 27.8% | 270 = 60.9% |
| bids rejected or only one valid bid | 277 | 99 = 35.7% | 128 = 46.2% | 185 = 66.8% |
| too expensive or over budget | 213 | 56 = 26.3% | 73 = 34.3% | 129 = 60.6% |
| no bids | 211 | 38 = 18.0% | 56 = 26.5% | 112 = 53.1% |
| need changed | 152 | 33 = 21.7% | 47 = 30.9% | 100 = 65.8% |
| other reason stated | 146 | 40 = 27.4% | 51 = 34.9% | 84 = 57.5% |

Reading: with "half the title words" a budget cancellation reaches about one in three, with "same CPV class" six in ten, but at that level four in ten awarded tenders also "match", so most of it is routine buying, not relaunch. The identical-title rule is the one with almost no false matches; the half-title rule is a reasonable second tier.

## By sector

Sector from the first CPV code: medical = 33 or 851, construction = 45, IT = 48, 72 or 302, rest = everything else.

### Finland

| Group | Cancelled procedures | New call already public on or before the cancellation day | New call within 30 d | 90 d | 180 d | 365 d | Lead: median (quartiles) | Lead at least 7 d | Lead at least 30 d |
|---|---|---|---|---|---|---|---|---|---|
| medical | 817 | 14.7% (120/817) | 23.8% (191/802) | 31.1% (242/779) | 34.1% (258/756) | 36.1% (249/690) | 17 d (4 to 47) | 69.5% | 34.9% |
| construction | 1,295 | 16.4% (212/1,295) | 17.1% (216/1,265) | 20.8% (255/1,224) | 23.5% (276/1,172) | 27.0% (284/1,052) | 13 d (3 to 61) | 59.2% | 32.7% |
| IT | 869 | 13.5% (117/869) | 19.6% (168/855) | 25.6% (212/829) | 29.0% (229/791) | 30.3% (217/717) | 17 d (6 to 44) | 74.7% | 34.6% |
| rest | 4,269 | 16.3% (694/4,269) | 25.2% (1,057/4,201) | 31.2% (1,270/4,067) | 34.2% (1,341/3,920) | 34.4% (1,197/3,484) | 13 d (4 to 37) | 66.8% | 29.0% |
| BASELINE (awarded) medical | 3,693 | 3.5% (128/3,693) | 0.1% (3/3,608) | 0.2% (8/3,490) | 0.4% (15/3,365) | 0.7% (21/3,026) | 169 d (98 to 220) | 100.0% | 95.2% |
| BASELINE (awarded) construction | 3,347 | 3.7% (125/3,347) | 0.0% (0/3,217) | 0.0% (0/2,995) | 0.1% (2/2,655) | 0.9% (21/2,323) | 252 d (236 to 259) | 100.0% | 100.0% |
| BASELINE (awarded) IT | 3,217 | 4.3% (139/3,217) | 0.0% (0/3,149) | 0.1% (3/3,034) | 0.1% (4/2,861) | 0.3% (8/2,538) | 218 d (153 to 249) | 100.0% | 100.0% |
| BASELINE (awarded) rest | 23,248 | 3.9% (896/23,248) | 0.1% (17/22,829) | 0.2% (55/22,134) | 0.6% (125/21,059) | 1.7% (331/18,987) | 221 d (146 to 268) | 98.2% | 94.9% |

### Norway (no sector baseline: the search index of award notices carries no CPV code)

| Group | Cancelled procedures | New call already public on or before the cancellation day | New call within 30 d | 90 d | 180 d | 365 d | Lead: median (quartiles) | Lead at least 7 d | Lead at least 30 d |
|---|---|---|---|---|---|---|---|---|---|
| medical | 404 | 9.2% (11/120) | 15.0% (60/399) | 19.6% (77/393) | 20.9% (81/387) | 20.4% (76/372) | 14 d (5 to 43) | 65.8% | 31.6% |
| construction | 1,791 | 6.7% (38/564) | 9.9% (174/1,766) | 13.1% (227/1,734) | 15.2% (256/1,684) | 17.3% (277/1,602) | 19 d (6 to 71) | 71.8% | 41.5% |
| IT | 754 | 7.2% (16/222) | 11.8% (88/747) | 15.2% (112/735) | 17.5% (126/721) | 18.1% (124/684) | 18 d (6 to 63) | 71.8% | 39.5% |
| rest | 5,009 | 7.0% (107/1,533) | 12.9% (637/4,948) | 16.2% (786/4,856) | 17.7% (841/4,741) | 18.5% (825/4,463) | 14 d (5 to 44) | 68.0% | 32.8% |

## National against EU-level (Finland), kind of notice, and year

| Group | Cancelled procedures | New call already public on or before the cancellation day | New call within 30 d | 90 d | 180 d | 365 d | Lead: median (quartiles) | Lead at least 7 d | Lead at least 30 d |
|---|---|---|---|---|---|---|---|---|---|
| EU-level | 5,353 | 15.7% (839/5,353) | 22.4% (1,179/5,265) | 28.1% (1,434/5,110) | 31.0% (1,524/4,915) | 31.3% (1,364/4,355) | 15 d (5 to 42) | 69.6% | 32.1% |
| national or small-value (below the EU threshold) | 1,897 | 16.0% (304/1,897) | 24.4% (453/1,858) | 30.5% (545/1,789) | 33.6% (580/1,724) | 36.7% (583/1,588) | 11 d (3 to 37) | 60.5% | 28.1% |
| BASELINE (awarded) EU-level | 32,076 | 3.9% (1,264/32,076) | 0.1% (20/31,586) | 0.2% (64/30,756) | 0.5% (144/29,514) | 1.4% (380/26,852) | 221 d (147 to 265) | 98.4% | 95.3% |
| BASELINE (awarded) national or small-value | 1,429 | 1.7% (24/1,429) | 0.0% (0/1,217) | 0.2% (2/897) | 0.5% (2/426) | 4.5% (1/22) | 294 d (294 to 294) | 100.0% | 100.0% |

Below the EU threshold Finnish buyers need not publish an award notice, so the national baseline is small and recent; the national cancellations themselves are mostly call notices re-published as cancelled.

| Group | Cancelled procedures | New call already public on or before the cancellation day | New call within 30 d | 90 d | 180 d | 365 d | Lead: median (quartiles) | Lead at least 7 d | Lead at least 30 d |
|---|---|---|---|---|---|---|---|---|---|
| eForms result notice, no winner (Sep 2023 to Nov 2026) | 2,968 | 18.6% (552/2,968) | 24.2% (687/2,841) | 30.3% (792/2,617) | 34.1% (804/2,359) | 34.1% (568/1,664) | 13 d (4 to 35) | 65.5% | 28.5% |
| old-form award notice, not awarded (2018 to Oct 2023) | 2,706 | 12.9% (348/2,706) | 19.4% (526/2,706) | 25.1% (679/2,706) | 27.7% (749/2,706) | 29.5% (798/2,706) | 16 d (6 to 47) | 72.4% | 34.6% |
| old-form call notice flagged cancelled (2018 to 2026, mostly national) | 1,576 | 15.4% (243/1,576) | 26.6% (419/1,576) | 32.2% (508/1,576) | 35.0% (551/1,574) | 36.9% (581/1,573) | 11 d (3 to 37) | 60.6% | 28.2% |

Finland by year of cancellation:

| Group | Cancelled procedures | New call already public on or before the cancellation day | New call within 30 d | 90 d | 180 d | 365 d | Lead: median (quartiles) | Lead at least 7 d | Lead at least 30 d |
|---|---|---|---|---|---|---|---|---|---|
| 2018 | 174 | 12.6% (22/174) | 18.4% (32/174) | 21.3% (37/174) | 25.9% (45/174) | 27.6% (48/174) | 18 d (4 to 53) | 64.6% | 33.3% |
| 2019 | 617 | 12.8% (79/617) | 17.3% (107/617) | 22.5% (139/617) | 25.8% (159/617) | 26.7% (165/617) | 17 d (5 to 55) | 67.3% | 35.2% |
| 2020 | 677 | 16.7% (113/677) | 19.1% (129/677) | 23.3% (158/677) | 25.7% (174/677) | 27.5% (186/677) | 14 d (3 to 45) | 65.1% | 31.7% |
| 2021 | 619 | 12.6% (78/619) | 18.9% (117/619) | 23.7% (147/619) | 26.5% (164/619) | 28.9% (179/619) | 15 d (6 to 46) | 72.1% | 34.6% |
| 2022 | 814 | 17.7% (144/814) | 23.1% (188/814) | 29.9% (243/814) | 32.3% (263/814) | 34.4% (280/814) | 13 d (4 to 44) | 66.8% | 33.6% |
| 2023 | 977 | 13.7% (134/977) | 25.1% (245/977) | 32.0% (313/977) | 34.2% (334/977) | 36.0% (352/977) | 15 d (4 to 37) | 69.0% | 30.4% |
| 2024 | 1,122 | 17.9% (201/1,122) | 26.9% (302/1,122) | 31.9% (358/1,122) | 34.7% (389/1,122) | 36.2% (406/1,122) | 13 d (4 to 34) | 66.7% | 25.9% |
| 2025 | 1,027 | 16.8% (173/1,027) | 24.1% (247/1,027) | 30.0% (308/1,027) | 32.8% (337/1,027) | 35.1% (331/943) | 11 d (4 to 37) | 63.1% | 30.5% |
| 2026 | 1,223 | 16.3% (199/1,223) | 24.2% (265/1,096) | 31.7% (276/872) | 39.1% (239/612) | n/a | n/a | n/a | n/a |

Norway by kind of notice and by year:

| Group | Cancelled procedures | New call already public on or before the cancellation day | New call within 30 d | 90 d | 180 d | 365 d | Lead: median (quartiles) | Lead at least 7 d | Lead at least 30 d |
|---|---|---|---|---|---|---|---|---|---|
| Notices with a Doffin procedure number (eForms: all from 2024, 64 in 2023, a few earlier) | 2,439 | 7.1% (172/2,439) | 14.7% (343/2,341) | 18.2% (400/2,199) | 20.3% (408/2,014) | 20.9% (335/1,602) | 14 d (4 to 48) | 67.5% | 31.9% |
| Old-form notices without one (2017 to 2023) | 5,519 | not measurable | 11.2% (616/5,519) | 14.5% (802/5,519) | 16.2% (896/5,519) | 17.5% (967/5,519) | 15 d (5 to 53) | 69.6% | 36.4% |

| Group | Cancelled procedures | New call already public on or before the cancellation day | New call within 30 d | 90 d | 180 d | 365 d | Lead: median (quartiles) | Lead at least 7 d | Lead at least 30 d |
|---|---|---|---|---|---|---|---|---|---|
| 2017 | 519 | 0.0% (0/19) | 8.5% (44/519) | 10.6% (55/519) | 11.6% (60/519) | 12.3% (64/519) | 15 d (6 to 36) | 70.3% | 31.2% |
| 2018 | 584 | 0.0% (0/18) | 7.9% (46/584) | 11.1% (65/584) | 13.0% (76/584) | 13.7% (80/584) | 20 d (6 to 62) | 73.8% | 42.5% |
| 2019 | 816 | 0.0% (0/11) | 8.3% (68/816) | 11.2% (91/816) | 12.5% (102/816) | 13.4% (109/816) | 17 d (6 to 51) | 68.8% | 37.6% |
| 2020 | 864 | 0.0% (0/11) | 10.8% (93/864) | 14.5% (125/864) | 15.9% (137/864) | 17.5% (151/864) | 17 d (5 to 54) | 71.5% | 39.1% |
| 2021 | 898 | 0.0% (0/9) | 13.7% (123/898) | 18.0% (162/898) | 20.6% (185/898) | 22.0% (198/898) | 15 d (5 to 59) | 72.2% | 37.9% |
| 2022 | 1,015 | 0.0% (0/14) | 12.1% (123/1,015) | 15.1% (153/1,015) | 16.7% (169/1,015) | 18.3% (186/1,015) | 14 d (5 to 62) | 66.1% | 33.9% |
| 2023 | 969 | 6.2% (4/64) | 13.2% (128/969) | 16.7% (162/969) | 18.6% (180/969) | 19.9% (193/969) | 13 d (5 to 46) | 66.8% | 33.7% |
| 2024 | 751 | 6.3% (47/751) | 15.7% (118/751) | 19.6% (147/751) | 21.8% (164/751) | 23.3% (175/751) | 17 d (3 to 50) | 67.4% | 33.1% |
| 2025 | 773 | 8.7% (67/773) | 14.4% (111/773) | 18.5% (143/773) | 19.9% (154/773) | 20.7% (146/705) | 14 d (4 to 47) | 67.8% | 30.1% |
| 2026 | 769 | 7.0% (54/769) | 15.6% (105/671) | 18.7% (99/529) | 22.4% (77/344) | n/a | n/a | n/a | n/a |

## What a supplier learns from the cancelled tender

- **The specification:** for 5,121 of the 7,250 Finnish cancelled procedures the original call is in the index (5,109 with a description, 4,923 with a link to the tender documents). The relaunch has by construction the same title.
- **The budget:** an estimated value is stated for 2,192 of 7,250 (30.2%). Where both the cancelled and the new call state one (686 pairs), it is the same in 585, higher in 61 and lower in 40.
- **How many bid:** the eForms cancellation states the number of bids in 1,991 of 2,968 cases: none in 1,157, one in 175, two or more in 659.
- **Who bid:** almost never. Bidders are named in 11 of 2,968 Finnish eForms cancellations.
- Norway: a bid count is stated in 2,418 of 7,958 cancellations (at least one bid in 1,706); an estimated value in 947.

## The cancellations in Viran's dataset

- **Hilma, 53 notices:** 26 RELAUNCHED after the cancellation; 22 no relaunch found so far (window still open: cancelled less than 365 days ago); 4 relaunch was already public on or before the cancellation day (no lead); 1 no relaunch found so far in 365 days. One line per notice with the relaunch URL and day: data/dataset_hilma53.csv.
- **Doffin, 54 notices:** 24 RELAUNCHED after the cancellation; 22 no relaunch found so far (window still open: cancelled less than 365 days ago); 6 no relaunch found so far in 365 days; 2 relaunch was already public on or before the cancellation day (no lead). One line per notice: data/dataset_doffin54.csv.
- These samples are small and mostly recent, so their shares are not rates; the rates are the full-index numbers above.

## Worked cases (both ends re-opened live for this report)

**1. Finland: Pohjois-Pohjanmaan hyvinvointialue, "Kirurginen navigointilaitteisto"** (surgical navigation system (CPV 33100000))
- What we saw: on 2026-04-02 the buyer published an eForms result notice with every lot "closed, no winner". Stated reason: too expensive or over budget (code ins-fund); 2 bids received. The same buyer had cancelled an earlier call for the same object on 2025-11-12. https://www.hankintailmoitukset.fi/fi/public/procedure/27702/enotice/45498/ (page HTTP 200, public JSON HTTP 200, publication day served 2026-04-02, checked 2026-11-28 17:25 UTC)
- What we predicted: a new call with the same title. In this reason group 26.3% (56/213) came back within 365 days, median lead 50 days.
- What happened: new call published 2026-05-07, 35 days later, bids due 2026-06-05. https://www.hankintailmoitukset.fi/fi/public/procedure/32182/enotice/48290/ (page HTTP 200, public JSON HTTP 200, publication day served 2026-05-07, checked 2026-11-28 17:25 UTC)

**2. Finland: Pohjois-Pohjanmaan hyvinvointialue, "Tietokonetomografialaitteet"** (CT scanners (CPV 33115000))
- What we saw: on 2026-04-26 the buyer published an eForms result notice with every lot "closed, no winner". Stated reason: procedural error, review or court (code tch-pr-error); 0 bids received. https://www.hankintailmoitukset.fi/fi/public/procedure/30207/enotice/47429/ (page HTTP 200, public JSON HTTP 200, publication day served 2026-04-26, checked 2026-11-28 17:25 UTC)
- What we predicted: a new call with the same title. In this reason group 38.3% (671/1,750) came back within 365 days, median lead 12 days.
- What happened: new call published 2026-05-30, 34 days later, bids due 2026-07-01. https://www.hankintailmoitukset.fi/fi/public/procedure/33413/enotice/50252/ (page HTTP 200, public JSON HTTP 200, publication day served 2026-05-30, checked 2026-11-28 17:25 UTC)

**3. Finland: Aalto University Foundation sr, "Bioreactors with Control Systems"** (bioreactors with control systems, laboratory equipment (CPV 38000000))
- What we saw: on 2025-12-11 the buyer published an eForms result notice with every lot "closed, no winner". Stated reason: too expensive or over budget (code ins-fund). https://www.hankintailmoitukset.fi/fi/public/procedure/21815/enotice/36083/ (page HTTP 200, public JSON HTTP 200, publication day served 2025-12-11, checked 2026-11-28 17:25 UTC)
- What we predicted: a new call with the same title. In this reason group 26.3% (56/213) came back within 365 days, median lead 50 days.
- What happened: new call published 2026-05-27, 167 days later, bids due 2026-06-29. https://www.hankintailmoitukset.fi/fi/public/procedure/33187/enotice/49869/ (page HTTP 200, public JSON HTTP 200, publication day served 2026-05-27, checked 2026-11-28 17:25 UTC)

**4. Finland: Kanta-Hämeen hyvinvointialue, "C-kaaren hankinta leikkaus- ja toimenpideyksikköön Kanta-Hämeen hyvinvointialueelle"** (C-arm X-ray unit for the operating department (CPV 33111000))
- What we saw: on 2024-10-09 the buyer published the call notice re-published as cancelled. Stated reason: other or not stated. https://www.hankintailmoitukset.fi/fi/public/procurement/102427/notice/149903/overview (page HTTP 200, public JSON HTTP 200, publication day served 2024-10-09, checked 2026-11-28 17:25 UTC)
- What we predicted: a new call with the same title. In this reason group 33.9% (933/2,751) came back within 365 days, median lead 13 days.
- What happened: new call published 2025-04-27, 200 days later, bids due 2025-05-28. https://www.hankintailmoitukset.fi/fi/public/procedure/16184/enotice/23871/ (page HTTP 200, public JSON HTTP 200, publication day served 2025-04-27, checked 2026-11-28 17:25 UTC)

**5. Finland: Seinäjoen koulutuskuntayhtymä, "Rakennusurakka: Pääurakka  ja purku-urakka - Sedu, Ähtärin kampus"** (main building contract and demolition for a vocational college campus (CPV 45000000))
- What we saw: on 2022-07-10 the buyer published an old-form award notice marked "not awarded". Stated reason: too expensive or over budget. The notice text says the bids exceeded the appropriation. https://www.hankintailmoitukset.fi/fi/public/procurement/70136/notice/105211/overview (page HTTP 200, public JSON HTTP 200, publication day served 2022-07-10, checked 2026-11-28 17:25 UTC)
- What we predicted: a new call with the same title. In this reason group 26.3% (56/213) came back within 365 days, median lead 50 days.
- What happened: new call published 2023-04-13, 277 days later, bids due 2023-05-31. https://www.hankintailmoitukset.fi/fi/public/procurement/86169/notice/125584/overview (page HTTP 200, public JSON HTTP 200, publication day served 2023-04-13, checked 2026-11-28 17:25 UTC)

**6. Finland: Meidän IT ja talous Oy, "Palvelimien turvasäilö"** (secure server vault for backup data, IT service (CPV 72000000))
- What we saw: on 2026-06-19 the buyer published an eForms result notice with every lot "closed, no winner". Stated reason: too expensive or over budget (code ins-fund); 3 bids received, estimated value EUR 450,000. https://www.hankintailmoitukset.fi/fi/public/procedure/32124/enotice/51979/ (page HTTP 200, public JSON HTTP 200, publication day served 2026-06-19, checked 2026-11-28 17:25 UTC)
- What we predicted: a new call with the same title. In this reason group 26.3% (56/213) came back within 365 days, median lead 50 days.
- What happened: new call published 2026-10-23, 126 days later, bids due 2026-11-23, estimated value EUR 450,000. https://www.hankintailmoitukset.fi/fi/public/procedure/39001/enotice/60010/ (page HTTP 200, public JSON HTTP 200, publication day served 2026-10-23, checked 2026-11-28 17:25 UTC)

**7. Finland: Päijät-Hämeen hyvinvointialue, "Työterveyshuollon palvelut"** (occupational health services (CPV 85147000))
- What we saw: on 2023-04-05 the buyer published an old-form award notice marked "not awarded". Stated reason: no bids. https://www.hankintailmoitukset.fi/fi/public/procurement/74045/notice/125002/overview (page HTTP 200, public JSON HTTP 200, publication day served 2023-04-05, checked 2026-11-28 17:25 UTC)
- What we predicted: a new call with the same title. In this reason group 18.0% (38/211) came back within 365 days, median lead 28 days.
- What happened: new call published 2023-10-03, 181 days later, bids due 2023-10-27. https://www.hankintailmoitukset.fi/fi/public/procedure/467/enotice/486/ (page HTTP 200, public JSON HTTP 200, publication day served 2023-10-03, checked 2026-11-28 17:25 UTC)

**8. Norway: SYKEHUSINNKJØP HF, "Molekylærinstrument STI hepatitt SNR/HMR HF (ny utlysning)"** (molecular diagnostics instrument and reagents for a hospital trust (CPV 38000000, 33696500))
- What we saw: on 2024-07-02 Doffin published a notice of type "cancelled or no contract concluded" for the call first published 2024-06-28. Stated reason: other (ticked "other"); 2 bids or requests received. https://doffin.no/en/Notice/Details/2024-110171 (page HTTP 200, public JSON HTTP 200, publication day served 2024-07-02, checked 2026-11-28 17:26 UTC)
- What we predicted: a new call with the same title. In this reason group 25.8% (674/2,613) came back within 365 days, median lead 14 days.
- What happened: new competition notice published 2024-07-24, 22 days later, deadline 2024-09-20, estimated value NOK 21,000,000. https://doffin.no/en/Notice/Details/2024-111141 (page HTTP 200, public JSON HTTP 200, publication day served 2024-07-24, checked 2026-11-28 17:26 UTC)

**9. Norway: Oslo Universitetssykehus HF (hovedenhet), "76870 3239 RA KIT/KRE Operasjonsrobot"** (surgical robot with accessories and consumables (CPV 33162000))
- What we saw: on 2024-02-08 Doffin published a notice of type "cancelled or no contract concluded" for the call first published 2023-11-27. Stated reason: bids rejected or only one valid bid. https://doffin.no/en/Notice/Details/2024-101801 (page HTTP 200, public JSON HTTP 200, publication day served 2024-02-08, checked 2026-11-28 17:26 UTC)
- What we predicted: a new call with the same title. In this reason group 20.5% (45/220) came back within 365 days, median lead 18 days.
- What happened: new competition notice published 2024-03-15, 36 days later, deadline 2024-04-22. https://doffin.no/en/Notice/Details/2024-103915 (page HTTP 200, public JSON HTTP 200, publication day served 2024-03-15, checked 2026-11-28 17:26 UTC)

**10. Norway: Bærum kommune, "Medisinsk forbruksmateriell, inkontinensutstyr og beredskapslager for personlig verneutstyr"** (framework for medical consumables, incontinence products and an emergency stock of protective equipment (CPV 33140000))
- What we saw: on 2026-03-04 Doffin published a notice of type "cancelled or no contract concluded" for the call first published 2026-02-04. Stated reason: procedural error, review or court; 14 bids or requests received. https://doffin.no/en/Notice/Details/2026-104327 (page HTTP 200, public JSON HTTP 200, publication day served 2026-03-04, checked 2026-11-28 17:26 UTC)
- What we predicted: a new call with the same title. In this reason group 27.1% (54/199) came back within 365 days, median lead 18 days.
- What happened: new competition notice published 2026-04-27, 54 days later, deadline 2026-05-29, estimated value NOK 263,000,000. https://doffin.no/en/Notice/Details/2026-107517 (page HTTP 200, public JSON HTTP 200, publication day served 2026-04-27, checked 2026-11-28 17:26 UTC)

**11. Norway: Bane NOR SF, "Ny kulvert Almås, Rørosbanen"** (new railway culvert (CPV 45234100))
- What we saw: on 2025-06-17 Doffin published a notice of type "cancelled or no contract concluded" for the call first published 2025-05-20. Stated reason: too expensive or over budget; 2 bids or requests received. https://doffin.no/en/Notice/Details/2025-109335 (page HTTP 200, public JSON HTTP 200, publication day served 2025-06-17, checked 2026-11-28 17:26 UTC)
- What we predicted: a new call with the same title. In this reason group 16.7% (21/126) came back within 365 days, median lead 67 days.
- What happened: new competition notice published 2025-09-06, 81 days later, deadline 2025-10-01. https://doffin.no/en/Notice/Details/2025-112803 (page HTTP 200, public JSON HTTP 200, publication day served 2025-09-06, checked 2026-11-28 17:26 UTC)

**Three cases that show the limits**

- A false alarm: Helsingin Velvoitepysäköinti Oy, project-management contract for a car park, estimated value EUR 13,000,000, cancelled 2024-06-13 with the code "insufficient funds". No same-title call from this buyer by 2026-11-27. https://www.hankintailmoitukset.fi/fi/public/procedure/4976/enotice/10481/ (page HTTP 200, public JSON HTTP 200, publication day served 2024-06-13, checked 2026-11-28 17:25 UTC)
- No lead: Hansel Oy, leasing of ICT equipment for the state. Call published 2026-11-07, new call under the same title 2026-11-10, cancellation notice of the first call 2026-11-11: the new call was public one day before the cancellation notice. https://www.hankintailmoitukset.fi/fi/public/procedure/39782/enotice/61605/ (page HTTP 200, public JSON HTTP 200, publication day served 2026-11-11, checked 2026-11-28 17:26 UTC) ; the new call: https://www.hankintailmoitukset.fi/fi/public/procedure/39872/enotice/61484/
- An open prediction: Keski-Suomen hyvinvointialue/Tilapalvelut, design-and-build contract for a health and social services centre, estimated value EUR 30,000,000, 9 bids, cancellation notice 2026-11-20 (code tch-pr-error); the notice says the decision to discontinue was taken on 30.10.2026, three weeks before the notice. No new call yet by 2026-11-27. https://www.hankintailmoitukset.fi/fi/public/procedure/32792/enotice/62520/ (page HTTP 200, public JSON HTTP 200, publication day served 2026-11-20, checked 2026-11-28 17:25 UTC)

There are 381 such open Finnish predictions (cancelled in the last 180 days, no new call yet; 36 medical): data/open_predictions_fi.csv.

## The live two-ended test and pairs.csv

- Every pair with a lead of 1 to 365 days was re-opened on 2026-11-28 at both ends through the portals' public JSON and tested from the two live documents: the signal is a cancellation with no winner; the tender is a call notice, not an award or a correction; both carry the same buyer number; the titles are identical after normalisation; the procedures differ; the dates served equal the indexed dates; T is later than S.
- Finland: 2,337 pairs tested, 2,335 hold; 2 fails: same_buyer_id (the buyer has no business ID in the notice).
- Norway: 1,477 pairs tested, 1,471 hold; 1 fails: same_title; 5 fails: dates_as_indexed. A pair that fails is not counted as a relaunch in the Norwegian tables.
- pairs.csv holds the 3,806 pairs that pass (Finland 2,335, Norway 1,471), in the columns of the submission's proof_table.csv, case_id NOC0001 onwards. Lead at least 7 days: 2,508; at least 30 days: 1,214. Medical device or instrument (first CPV division 33 or 38): 382, of which 141 with at least 30 days. link_type says "rule, not an identifier" on every row.

## Limits

- **S is the day of the portal notice, not of the decision.** The decision to discontinue can be older (in the open prediction above: three weeks) and may be public earlier in the buyer's own decision register. A feed of those decisions could lengthen the lead; this was not measured here.
- **The identical-title rule misses relaunches that were renamed or re-scoped**, so the shares are a floor for "the need came back" and close to a ceiling for precision. A read of 45 Finnish and 30 Norwegian sampled pairs found no false pair; the looser joins above show what the strict rule leaves out and what it costs.
- **Only fully cancelled procedures are counted.** Lots cancelled inside an otherwise awarded tender are left out (Norway: 571 partial notices; Finland: award notices that name any winner were not opened).
- Finland: 146 cancelled procedures got a new call under the same Hilma procedure number after the cancellation; they are not counted as relaunches because the rule asks for a different procedure.
- Norway: Doffin's search lists only the latest version of a call. For every matched call up to 500 days after the cancellation the notice was opened and the first competition notice of its procedure taken as the tender end: 211 tender ends moved earlier and 59 matches were dropped because the call was already public on the cancellation day. Old-form cancellations carry no link to their original call, so "already relaunched" is complete only for notices with a procedure number.
- Norway baseline: award notices cannot be tied to their own call on old forms; the same first-notice correction was applied to the baseline matches.
- Norway's "not stated" group (old-form notices without any reason field) relaunches at less than half the rate of the rest; whether all of them are true cancellations of a competition cannot be told from the notice.
- The largest reason group in both countries is "other or not stated"; the keyword rules read only Finnish and Swedish (Finland) or Norwegian free text and were checked by reading samples, not by a labelled test set.
- Hilma's public pages are rendered in the browser; the test read the public JSON behind them (both URLs are in the note column of pairs.csv). The public page URLs of the worked cases answered HTTP 200.
- Not measured: whether the eventual winner had bid in the cancelled round (bidders are almost never published), and whether the relaunch changed the specification (only title, estimated value and deadline were compared).
- Cohorts from 2026 are incomplete for the longer windows by construction; they enter only the windows they have fully lived through.

## How to rerun

All scripts are in scripts/ and write to data/. Python: `/bulk2/runs/prompthack-viran/venv/bin/python -I <script>`; duckdb is limited to 4 threads; fetches run 4 in parallel.

1. `01_mklists.py`: list of Hilma notices to open (needs the Hilma index parquet of the w3-finland-deep lane, read-only).
2. `02_fetch_details.py data/fetch.lst data/det 4`: fetch the Hilma notices (public JSON).
3. `03_doffin_pull.py <TYPE> <out.jsonl> 2017-01-01 2026-11-28 <days per slice>`: pull the Doffin search index for CANCELLED_OR_MISSING_CONCLUSION_OF_CONTRACT, RESULT and ANNOUNCEMENT_OF_COMPETITION; `07_doffin_lists.py` then `02_fetch_details.py data/doffin/cancelled.lst data/doffin/det 4`.
4. `04_parse_hilma.py`, `05_match_hilma.py`, `06_stats_hilma.py`: Finnish signals, matches, baseline and tables (data/hilma_stats.md, .json).
5. `08_hilma_live_pairs.py list`, `02_fetch_details.py data/live.lst data/live 4`, `08_hilma_live_pairs.py verify`: live two-ended test, Finland.
6. `09_dataset_hilma53.py`, `11_hilma_loose.py`, `12_hilma_extras.py`: the dataset's 53 notices, looser joins, supplier-learning measures.
7. `10_doffin_match.py`, `02_fetch_details.py data/doffin/tender.lst data/doffin/live 4`, `15_doffin_stats.py list`, `02_fetch_details.py data/doffin/first.lst data/doffin/live 4`, `15_doffin_stats.py`: Norwegian matches, first-notice correction, live test, tables (data/doffin/stats.md, .json) and the dataset's 54 notices.
8. `13_pairs_csv.py`: pairs.csv and data/open_predictions_fi.csv. `14_cases.py <ids>`, `16_cases_no.py <ids>`, `17_case_urls.py`: worked cases and their live URL check. `18_write_result.py`: this file.

Files: pairs.csv; data/dataset_hilma53.csv; data/dataset_doffin54.csv; data/open_predictions_fi.csv; data/hilma_stats.md; data/doffin/stats.md; data/hilma_pairs_verified.json; data/doffin/pairs_verified.json.
