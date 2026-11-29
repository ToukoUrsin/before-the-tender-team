# Dated public lists of funded medical devices as a tender signal (lane w4-device-lists)

Final, 22:40 UTC, 28 Nov 2026. Every number is measured in this wave. Verdicts are the Signal Lab bench cards (hackathon/lab/cards/w4/w4-device-lists-*.md), except where a caveat file lowers one after a hand check (hackathon/wave4/caveats/). Bundles: /bulk3/runs/prompthack-viran/evidence/w4-device-lists-*/ (23 sets, 677 bundles, all pass validate.py). Pairs: w4-device-lists-pairs.csv next to this file (strict pairs only). Work files: /bulk2/runs/prompthack-viran/work/w4-device-lists/ (rrf = Romania, pl, cz, cpb, dk, es, no). Ideas: IDEAS.md there.

Starting point (lane w4-asset-age): device AGE does not date a tender; a DATED PUBLIC LIST of funded device purchases does where hospitals tender for themselves. This lane tested the same shape on eight new list families.

## The answer

1. **The shape holds again in three new countries, each time where the funded body tenders for itself and its TED notice names the project, the funding source or the project number.**
2. **Romania, Ministry of Health recovery-plan lists (new source): PROVEN.** 185 rows of two lists; 126 of 184 (68%) followed within 365 days by the beneficiary's own medical call on TED naming the listed investment; row-level strict count 111 of 185 (60%). Same organisations on random days 24% (lift 2.9; hardest fair comparison 32%, lift 2.0); the year before 8.7%; matched organisations 3.7%; unfunded reserve list of the same day 11 of 95. Median lead 152 days (strict 149). Within two years 164 of 185. The national portal's open data adds 3 beneficiaries, so TED shows nearly all of it. The first, narrower rule (the call must also name PNRR) is PROVEN too but sees half: 61 of 184 (33%), fair lift about 2.5. 72 hit and 25 miss bundles over the two rules.
3. **Poland, recovery-plan (KPO) hospital lists: PROVEN.** 185 of 494 (37%) followed by the hospital's own CPV 33 call naming KPO; matched hospitals 12% (lift 3.1); fair lift over random days 3.1 to 3.8 (the card's 39 must not be quoted); median lead 98 days. Field variant 143 of 494 (29%), PROVEN. The programme is ending: 3 KPO-named calls in 2026 Q3, 1 in Q4.
4. **Czech Republic, REACT-EU hospital projects, registration-number join: PROVEN for calls 99 and 100.** 48 of 55 projects were followed by the hospital's TED call quoting the number, median 269.5 days later; 0 of 50 numbers were in a call before the list. All four health calls together: 159 of 212 (75%), PARTIAL (17 numbers of call 98 were tendered before any list printed them).
5. **Poland, National Cardiology Programme (NPChUK) lists of applicants: PROVEN on the card, shown as PARTIAL after the hand check.** 73 of 168 (43%), but the same hospitals tender such devices as often in later random windows (fair lift 0.98), and applicants that did not win still tender in 21 of 85 cases.
6. **Poland, emergency-department list of the Medical Fund: PARTIAL, one list.** 65 of 140 (46%) against 11% on random days (lift 4.2) and 3 of 54 unfunded applicants on the same list; median lead 199 days. It fails only because one list date cannot be split at a cut date.
7. **Central purchasing bodies: PARTIAL.** 52 rows (country, programme, device type) from the 27 recovery-plan annexes: the central body's call came within 365 days in 17 of 52 (33%), within three years in 32 of 38 (84%). Inside a year it is a Spain (9 of 9) and Italy (6 of 10) fact, not a European one.
8. **Denmark, regional council equipment lists: no lift.** Only Region Midtjylland publishes a device-level list (2021, 2023; closed attachment from 2024). 7 of 41 approved lines (17%) against 24% on random days. The region buys the big device classes from frameworks without a new notice.
9. **Spain, Plan INVEAT maintenance clock: dead.** 11 of 120 (9.2%) against 11% on random days; no bump when a warranty would end.
10. **Norway, equipment schedule of the new Oslo hospitals: one list, 66 packages, 1 forward pair and 13 open predictions.** Not benched.

## Hand checks of the PROVEN cards (asked by the wave lead at 22:15 UTC)

- Romania, main card (call names the investment): 40 of 127 hits read. 33 are the listed project; 6 are the same county's call for another hospital on the same list (16 such in all; not in the strict count, the bundles or the pairs); 1 is a different outpatient project of the same county (kept out of the bundles and pairs). Check (a): no early rows. Check (b): weak here, such calls exist before the lists; hardest fair baseline 32% against 66%, lift 2.0. Holds.
- Romania, the two narrower cards (call must name PNRR; they share the events): the 20 of 60 read above, 18 and 2. Check (b) applies; fair baseline 12.5% against 31%, lift about 2.5. Holds, but the rule misses half of the calls.
- Poland KPO (two PROVEN cards): 20 hits read per card. kpo-org: 19 same purchase, 1 different purchase, 0 wrong organisation. kpo-org-field: 20 of 20. Check (b) applies (no KPO-named call existed before April 2024); fair lift 3.1 to 3.8 and 4.5. Holds.
- Poland NPChUK (two PROVEN cards): 20 hits read per card; 17 of 20 and 20 of 20 are the granted device. Fair baselines split (see section). Both shown as PARTIAL by caveat file.
- Czech calls 99 and 100: 20 of 48 hits read, all 20 the beneficiary's own call for the project's equipment; the number is in the notice text in all 32 hit bundles. The card rests on the number, not on a baseline. Holds as that.
- 8 loose bundle cases were removed in Poland after the hand reads. Romania's applicant-only matches were never bundled. 12 Romanian miss bundles of the first rule were removed because a call naming the investment without the word PNRR exists (11 within a year): misses of the wording, not of the purchase. 11 misses that hold under both rules were written instead.

## What contradicts earlier claims

- Spain is dead at hospital level (w4-asset-age) and dead for the maintenance clock (here), but 9 of 9 at the central level: INGESA's framework calls followed the plan annex within a year.
- "Central call within a year of the funding list" (Italy, w4-asset-age: 55 to 265 days) does not carry to other countries: 0 of 12 rows for Croatia, Romania, Slovakia, Estonia and Greece, 1 of 16 for Portugal, 1 of 5 for Bulgaria.
- Romania is 0 of 4 at the central level and PROVEN at the beneficiary level: there the hospital, county or town tenders, not a central body.
- Denmark: the brief expected a yearly council item with a device attachment in each region. One region of five publishes it, and it gives no lift. Lane w4-decisions-text said the Region Midtjylland list could not be fetched; it is open on www.rm.dk.
- Our own first Polish KPO card said 61% (313 of 510); the bench had joined hospitals by a generic name inside the name. The corrected card says 37%.
- Random-day lifts of 39 and 287 (Poland) and 4.2 (Romania, first rule) are too high: a call naming the programme cannot exist before the programme. The fair figures are in point 2 and 3.
- Our own first Romanian rule said 33% and our draft read the rest as "not on TED". Wrong: 62 of the 111 strict hit calls do not name PNRR. Rules that ask for the programme name under-count; this may hold for the Polish KPO card too (not tested).
- The Czech brief described the REACT-EU calls differently from the lists (see the Czech section); a fourth health call (102) exists and is too small for TED (13 of 45).

## Not done

- Regional agencies (task item 2, second half): the Plan INVEAT region-by-device level was already scored by w4-asset-age (PARTIAL, lift 1.16) and was not redone. Over-age lists of the Catalan, Balearic and Emilia-Romagna agencies were not searched.
- Finnish wellbeing-county investment plans and NHS allocations by trust: not started (one idea line on the NHS list of 2019).
- National portals below the EU threshold: Romania was checked on the open-data notice dumps (title only, 2023 Q1 to 2024 Q2; the portal's own search blocks automated traffic and was left alone). Poland (BZP) and the Czech bulletin were not searched; their hit rates are what TED shows.

## All bench cards of this lane

Numbers are from the card files as they stand; the card files are never edited. "Show as" differs from the card where a caveat file exists (hackathon/wave4/caveats/). Caveats:
- pl-npchuk-applicants: card PROVEN, show as PARTIAL. On a hand read of 20 hits (fixed seed) 17 are a tender for the granted device and 3 are another purchase (catheters or unspecified imaging supplies); none is a wrong organisation. Against the same hospitals' own 365 days before the list the rate is 81 of 158 (51%) against 48 of 158 (30%), lift 1.69 and about 1.4 once the wrong hits are removed, and in random windows after the signal year the same hospitals reach 57% (lift 0.90).
- pl-npchuk-applicants-narrow: card PROVEN, show as PARTIAL. On a hand read of 20 hits all 20 are a tender for the granted device by the same hospital, but the fair baseline splits: 73 of 158 (46%) against 18% in the same hospitals' year before the list (lift 2.6) and 10% for matched hospitals on the same days (lift 4.6), yet 47% in random windows after the signal year (lift 0.98; 32% and lift 1.44 with KPO-named notices removed). Applicants that did not win still tender in 21 of 85 cases (25%) against 52 of 117 winners (44%), and winners are known only from the result list, which leaves a median lead of 14.5 days.

Random-day lifts of the Romanian and Polish recovery-plan cards are too high by construction (see their hand checks); use the matched-organisation column and the fair baselines in the sections. For identifier joins (cz ...-regno, pl-kpo-id) the organisation-level baselines are for reference only; the check that counts is whether the number was already in a call before the signal.

| Signal (w4-device-lists-...) | Card | Show as (after hand check) | Join | Scoreable | Hits | Hit rate | Random days | Lift over random days | Matched orgs | Lift over matched | Median lead | Bundles hit+miss |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ro-pnrr-health-list-org-anycpv | PROVEN | PROVEN | org | 184 | 64 of 184 | 35% | 7.0% | 4.80 (2.76 to 8.32) | 0.8% | 33.95 (8.14 to 141.61) | 193.0 d | - |
| ro-pnrr-health-list-org-object | PROVEN | PROVEN | org | 184 | 126 of 184 | 68% | 24% | 2.88 (2.19 to 3.80) | 3.7% | 17.33 (8.45 to 35.52) | 152.0 d | 36+12 |
| ro-pnrr-health-list-org | PROVEN | PROVEN | org | 184 | 61 of 184 | 33% | 7.6% | 4.22 (2.47 to 7.19) | 0.0% | 123.00 (7.66 to 1974.00) | 188.0 d | 36+13 |
| ro-pnrr-i24-org | PARTIAL | PARTIAL | org | 116 | 43 of 116 | 37% | 9.5% | 3.78 (2.08 to 6.87) | 0.0% | 87.00 (5.42 to 1396.67) | 159.0 d | - |
| pl-fm-org-works | DEAD | DEAD | org | 369 | 8 of 369 | 2.2% | 0.3% | 5.40 (0.99 to 29.40) | 0.0% | 17.00 (0.98 to 293.47) | 203.5 d | - |
| pl-fm-org | PARTIAL | PARTIAL | org | 369 | 17 of 369 | 4.6% | 0.7% | 5.78 (1.72 to 19.39) | 0.7% | 6.03 (1.76 to 20.73) | 188.0 d | - |
| pl-fm-robot | PARTIAL | PARTIAL | org | 143 | 18 of 143 | 13% | 0.6% | 13.33 (2.41 to 73.62) | 0.6% | 14.23 (2.44 to 82.99) | 8.0 d | 18+10 |
| pl-fm-sor | PARTIAL | PARTIAL | org | 140 | 65 of 140 | 46% | 11% | 4.20 (2.55 to 6.93) | 5.7% | 7.71 (3.92 to 15.14) | 199.0 d | 34+12 |
| pl-kpo-id-anycpv | PARTIAL | PARTIAL | identifier | 199 | 14 of 199 | 7.0% | 91% | 1.03 (0.97 to 1.10) | 87% | 1.07 (1.00 to 1.15) | 77.5 d | - |
| pl-kpo-id | PARTIAL | PARTIAL | identifier | 199 | 14 of 199 | 7.0% | 82% | 1.11 (1.02 to 1.21) | 81% | 1.13 (1.04 to 1.23) | 77.5 d | 10+10 |
| pl-kpo-org-field | PROVEN | PROVEN | org | 494 | 143 of 494 | 29% | 0.0% | 287.00 (17.91 to 4597.97) | 5.9% | 4.80 (3.30 to 6.97) | 107.0 d | - |
| pl-kpo-org-works | PARTIAL | PARTIAL | org | 494 | 39 of 494 | 7.9% | 0.5% | 13.06 (4.08 to 41.79) | 1.8% | 4.16 (2.07 to 8.35) | 74.0 d | 13+10 |
| pl-kpo-org | PROVEN | PROVEN | org | 494 | 185 of 494 | 37% | 0.9% | 39.23 (15.88 to 96.90) | 12% | 3.14 (2.41 to 4.09) | 98.0 d | 31+12 |
| pl-npchuk-applicants-narrow | PROVEN | PARTIAL | org | 168 | 73 of 168 | 43% | 14% | 3.04 (2.02 to 4.57) | 14% | 3.00 (2.00 to 4.50) | 64.0 d | 36+12 |
| pl-npchuk-applicants | PROVEN | PARTIAL | org | 168 | 81 of 168 | 48% | 28% | 1.73 (1.29 to 2.30) | 20% | 2.36 (1.69 to 3.31) | 64.0 d | 29+10 |
| pl-npchuk-results | PARTIAL | PARTIAL | org | 108 | 50 of 108 | 46% | 26% | 1.79 (1.23 to 2.61) | 18% | 2.56 (1.64 to 4.01) | 14.5 d | 32+10 |
| cz-irop21-so43-health-regno | PARTIAL | PARTIAL | identifier | 83 | 12 of 83 | 14% | 67% | 1.33 (1.10 to 1.62) | 77% | 1.16 (0.99 to 1.37) | 184.0 d | - |
| cz-react-eu-all-regno | PARTIAL | PARTIAL | identifier | 638 | 223 of 638 | 35% | 80% | 1.07 (1.01 to 1.14) | 61% | 1.40 (1.29 to 1.52) | 144.0 d | - |
| cz-react-eu-health-c99-c100-regno | PROVEN | PROVEN | identifier | 55 | 48 of 55 | 87% | 100% | 1.00 (0.97 to 1.05) | 100% | 1.00 (0.97 to 1.04) | 269.5 d | 32+7 |
| cz-react-eu-health-device | PARTIAL | PARTIAL | org | 104 | 84 of 104 | 81% | 62% | 1.29 (1.08 to 1.54) | 36% | 2.25 (1.71 to 2.96) | 113.5 d | 13+6 |
| cz-react-eu-health-heavy-device | PARTIAL | PARTIAL | org | 20 | 17 of 20 | 85% | 47% | 1.75 (1.07 to 2.85) | 25% | 3.18 (1.51 to 6.69) | 203.0 d | 15+3 |
| cz-react-eu-health-reglist-regno | PARTIAL | PARTIAL | identifier | 100 | 61 of 100 | 61% | 94% | 1.00 (0.94 to 1.08) | 91% | 1.04 (0.96 to 1.13) | 271.0 d | - |
| cz-react-eu-health-regno | PARTIAL | PARTIAL | identifier | 212 | 159 of 212 | 75% | 96% | 1.01 (0.98 to 1.05) | 58% | 1.68 (1.49 to 1.89) | 177.0 d | 32+12 |
| cpb-funding-list-central-call-3y | PARTIAL | PARTIAL | org | 38 | 32 of 38 | 84% | - | - | 12% | 6.37 (2.80 to 14.49) | 409.0 d | 32+6 |
| cpb-funding-list-central-call | PARTIAL | PARTIAL | org | 52 | 17 of 52 | 33% | 21% | 1.56 (0.82 to 2.98) | 2.7% | 9.21 (2.17 to 39.18) | 167.0 d | 17+35 |
| dk-region-medico-list-730d | PARTIAL | PARTIAL | org | 41 | 15 of 41 | 37% | 33% | 1.36 (0.66 to 2.81) | 28% | 1.30 (0.70 to 2.43) | 385.0 d | 3+0 |
| dk-region-medico-list-anynotice | PARTIAL | PARTIAL | org | 41 | 20 of 41 | 49% | 45% | 1.09 (0.69 to 1.72) | 38% | 1.29 (0.79 to 2.12) | 320.0 d | 1+0 |
| dk-region-medico-list | PARTIAL | PARTIAL | org | 41 | 7 of 41 | 17% | 24% | 0.72 (0.31 to 1.66) | 16% | 1.09 (0.42 to 2.79) | 55.0 d | 6+35 |
| dk-regionh-council-device-items | PARTIAL | PARTIAL | org | 6 | 2 of 6 | 33% | 26% | 1.21 (0.27 to 5.49) | 0.0% | 5.00 (0.29 to 86.43) | 36.0 d | 2+5 |
| es-inveat-award-maintenance | PARTIAL | PARTIAL | org | 120 | 11 of 120 | 9.2% | 11% | 0.83 (0.40 to 1.74) | 0.2% | 16.43 (1.49 to 181.04) | 794.0 d | 1+12 |

Bundle sets without a bench card: es-inveat-list-maintenance: 2 hit, 0 miss, 0 open; no-new-hospital-equipment-schedule: 1 hit, 0 miss, 13 open.

## Romania: Ministry of Health recovery-plan (PNRR) lists against the beneficiary's own medical tender

Verdict: **PROVEN** (bench card w4-device-lists-ro-pnrr-health-list-org-object: the call names the investment; 126 of 184 = 68%). The first, narrower rule (the call must also name PNRR; card w4-device-lists-ro-pnrr-health-list-org) is PROVEN too at 61 of 184 = 33%; it under-counts, because most of these calls do not write the funding source. Variant with any CPV: PROVEN. Infection-control list alone: PARTIAL (one list date, so the cut-date check cannot pass).

**Where it is public.** The Romanian Ministry of Health publishes PDF lists of "investment objectives approved for financing through PNRR", component 12 Health. Each row has the project name, the applicant's tax number (CUI) and the applicant. No login. No licence stated; we quote rows and link the file.
- I1.3, ambulatory care units: final list, 69 rows, dated 2 Feb 2023. https://www.ms.ro/media/documents/PNRR-_-Investi%C8%9Bia-specific%C4%83-I1.3.-Unit%C4%83%C8%9Bi-de-asisten%C8%9B%C4%83-medical%C4%83-ambulatorie-_-_UV6L8Wj.pdf
- I2.4, equipment against hospital-acquired infections: approved list, 116 rows, dated 25 May 2023. https://ms.ro/media/documents/Echipamente_%C8%99i_materiale_destinate_reducerii_riscului_de_infec%C8%9Bii_nosocomiale_aprobate.pdf
- Dates. I2.4: the printed date equals the server's Last-Modified (25 May 2023); first Wayback capture 1 Aug 2023. I1.3: the server copy was re-uploaded in 2025 and the Wayback index has no capture, so we use 6 Mar 2023, the day national news reported the 69 funded units. That is later than the printed date, so leads for I1.3 are understated, not overstated.
- Tender side: TED notices in the lab corpus. Romanian calls that name PNRR: 35 in 2022, 536 in 2023, 1,922 in 2024, 1,231 in 2025, 354 in 2026. Romanian medical calls (CPV 33, 38) whose text names an outpatient unit or hospital-acquired infections: 76 in 2021, 82 in 2022, 220 in 2023, 375 in 2024, 281 in 2025, 85 in 2026.
- Second tender side, used as a check: the national portal's quarterly open-data dumps of initiation notices on data.gov.ro (datasets achizitii-publice-2023 and -2024, CC BY 4.0), 2023 Q1 to 2024 Q2, 47,774 notices, title only. The portal's own search (e-licitatie.ro) answered 403, "access from your IP restricted for automated traffic"; we left it alone.

**Rule.** If a hospital, county or town is on one of these lists, expect a call for tenders on TED from it or from the hospital named in the project, with a medical or laboratory CPV (33, 38), whose text names the investment (the outpatient unit for I1.3; hospital-acquired infections for I2.4), within 365 days. The narrower first rule also asked for the word PNRR in the text.

**Numbers, main rule (bench card ...-object).**
- Signals issued: 185 (every row of both lists). Scoreable: 184.
- A matching tender followed: 126 of 184 = 68% (95% interval 61% to 75%).
- Same organisations on random days: 24%. Lift 2.88 (2.19 to 3.80).
- Matched organisations without the signal: 3.7% (250 controls). Lift 17.3 (8.45 to 35.5).
- Same organisations in the same length of time just before the list: 8.7% (16 of 184).
- Median lead 152 days (middle half 92 to 238). 98% of hits are at least 30 days ahead; 1 hit inside 7 days.
- Before and after the cut (6 Mar 2023): 63% (43 of 68) for the first list, 72% (83 of 116) for the second.
- Share of tenders caught: 4.5% of all 5,975 Romanian medical calls in the period. That base is every medical call in the country, so this figure says little.

| Knob: how long we wait | Came true | Lift over random days | Median lead |
|---|---|---|---|
| cautious, 180 days | 39% (71 of 184) | 1.92 | 99 days |
| balanced, 365 days | 68% (126 of 184) | 2.88 | 152 days |
| wide, 540 days | 86% (158 of 184) | 3.91 | 202 days |

**Own count for the main rule, stricter (rrf/scripts/ro_build2.py).**
- 127 of 185 within 365 days (the bench scores 184). 13 applicants have more than one row on a list, and one call can then count for two rows. Counting a hit only when the applicant has one row or the call names that row's hospital: 111 of 185 = 60%, 110 different tenders, median lead 149 days (middle half 95 to 228), 108 of 111 at least 30 days ahead.
- By list (strict): I1.3 41 of 69 (59%), I2.4 70 of 116 (60%).
- Only 49 of the 111 strict hit calls name PNRR. That is why the first rule saw half of them.
- Longer wait (organisation level): 160 of 185 within 540 days, 164 within 730 days. 21 of 185 have no such call on TED in two years.
- Control 1, the I2.4 reserve list of the same day (95 projects that got no money), tax-number join: 11 of 95 in the year after, 0 of 95 in the year before. Funded I2.4 list, same join: 81 of 116.
- Control 2, the year before the list, tax-number join: 16 of 185. Two years before: 13 of 185. Year after: 122 of 185.
- National portal check (rrf/scripts/ro_seap2.py; title only, so a lower bound): 120 of 185 have a national initiation notice from the applicant or the named hospital, CPV 33 or 38, whose title names the investment, within 365 days; 31 of these titles name PNRR. TED or national: 130 of 185 (70%). Only 3 beneficiaries have a national notice and no TED call; none of the three notices was sent to the EU journal. So TED shows nearly all of this buying. Median lead on the national portal 146.5 days. Reserve list on the national portal: 10 of 95.

**Numbers, first rule (the call must also name PNRR; bench card without -object).**

- Signals issued: 185 (every row of both lists). Scoreable: 184.
- A matching tender followed: 61 of 184 = 33% (95% interval 27% to 40%).
- Same organisations on random days: 7.6%. Lift 4.22 (2.47 to 7.19).
- Matched organisations without the signal: 0% (75 controls). Lift 123 (7.66 to 1,974); with a zero baseline read this as "far above", not as a number.
- Same organisations in the same length of time just before the list: 1.1%.
- Median lead 188 days (middle half 99 to 251). 97% of hits are at least 30 days ahead.
- Tenders in scope: 385. Caught: 115 (30%).
- Before and after the cut (6 Mar 2023): 26% (18 of 68) for the first list, 37% (43 of 116) for the second.

| Knob: how long we wait | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|
| cautious, 180 days | 16% (30 of 184) | 10% | 2.14 |
| balanced, 365 days | 33% (61 of 184) | 30% | 4.22 |
| wide, 540 days | 41% (75 of 184) | 52% | 8.30 |

Other cards: any CPV 64 of 184 = 35%, random days 7.0%, lift 4.80, median lead 193 days (PROVEN). I2.4 alone 43 of 116 = 37%, lift 3.78, median lead 159 days (PARTIAL).

**Own count for the first rule, stricter (rrf/scripts/ro_build.py and ro_strict.py).**
- The bench joins on the organisation. 13 applicants (counties, towns) have more than one row on a list, 38 rows in all, and one call can then count for two rows. Counting a hit only when the applicant has one row or the call names that row's hospital: 53 of 185 = 29%, 52 different tenders, median lead 159 days (middle half 97 to 249), 51 of 53 at least 30 days ahead.
- By list: I1.3 17 of 69 (25%), I2.4 36 of 116 (31%).
- By applicant (strict): national institutes 12 of 18, hospitals 17 of 56, counties 9 of 44, towns 8 of 42, universities 0 of 2, other state units 7 of 23.
- Control 1: the I2.4 reserve list of the same day (95 projects that got no money): 2 of 95 had such a call within 365 days, and still 2 within 730 days.
- Control 2: the same rule in the 365 days before the list: 2 of 185.
- Longer wait (organisation level): 74 of 185 within 540 days, 76 within 730 days. After 18 months almost nothing more comes.
- Correction to our own earlier draft: it read the 125 beneficiaries without a PNRR-named call as "not on TED, perhaps below the threshold". The national dumps show otherwise: most of them did publish a call sent to the EU journal; it just does not say PNRR. Of the 125, 67 are hits under the main rule.
- Who publishes the call (540 days): the applicant itself 69, the hospital named in the project 5.

**Hand check of the main PROVEN card (...-object), by the lane lead.**
- Hits read by hand: 40 of 127. The 60 hits of the first rule are all hits of the main rule too; 20 of them were read (next block: 18 the listed project, 2 applicant only). Of the 67 new ones, 20 were read (random, seed fixed): 15 are the listed project (the call quotes the project name of the row, or the hospital and the investment); 4 are the same county's or hospital administration's call for a different hospital on the same list (Județul Galați twice, Județul Vâlcea, the Bucharest hospital administration); 1 is a different project of the same applicant (Județul Mehedinți: the row is a new outpatient unit in Vânju Mare, the call is for the outpatient unit of the county hospital in Drobeta-Turnu Severin).
- The 4 are "applicant only" matches: 16 of 127 in all, left out of the strict count (111), the bundles and the pairs. The Mehedinți row is inside the strict count; it is left out of the bundles and the pairs. So of 16 strict hits read among the new ones, 15 hold.
- Check (a), a few early rows: no. Calls naming these objects exist in every year (76, 82, 220, 375, 281, 85 from 2021 to 2026).
- Check (b), baseline empty by construction: weak here. The rule does not ask for a programme name, and such calls exist before the lists. The card's random-day baseline is 24%; our own draw (tax-number join, 365-day windows 2021 to 2026 away from the signal's own window) gives 20.7%. The hardest comparison is windows that start a year or more after the list: 32.4%, because the same applicants keep tendering (102 of 185 have a matching call in days 365 to 730; we did not separate later lots of the same project from other projects). Against that, 66% (tax-number join) is a lift of 2.0; against the year before (8.6%) it is 7.6. Both clear the bench bar (1.5).
- Verdict kept: PROVEN holds. Quote the hit rate as 60% (strict) to 68% (card), the lift as 2 to 3.

**Hand check of the first PROVEN card (PNRR named), asked by the wave lead, 22:15 UTC.**
- Hits read by hand: 20 of our 60 (random, seed fixed; list row against the TED notice text). 18 are the listed project itself: the call quotes the project name or the funding line (PNRR/2022/C12/MS/I2.4 or I1.3) and comes from the applicant or the hospital in the row. 2 are a call of the same county for a different hospital's project on the same list (Județul Cluj, call for the children's hospital counted for the infectious-disease and the lung hospital rows). These are the "applicant only" matches counted above: 7 of 60 in all. None of them is in the bundles or the pairs file; the strict count (53 of 185, 29%) leaves them out.
- No name-inside-name joins: 131 of 139 organisations are joined by tax number.
- Check (a), early rows in the tender file: none. The listed applicants' medical calls naming PNRR start on 30 Jan 2023; by year 69 (2023), 176 (2024), 75 (2025), 31 (2026).
- Check (b), baseline empty by construction: yes, the card's random-day baseline (7.6%) is too low, because a call naming PNRR and the investment cannot exist in 2021 or 2022, and those days are in the draw. Fair baselines (own script rrf/scripts/ro_checks.py, tax-number join only): first year after the list 57 of 185 (31%); the same applicants in random 365-day windows after the first year, when such calls do exist: 12.5%. So the fair lift over random days is about 2.5, not 4.2. It still clears the bench bar (1.5).
- Time-matched control, not touched by (b): the I2.4 reserve list of the same day, same rule: 2 of 95 against 41 of 116 for the funded list.
- What the fair baseline also shows: the buying runs over two years. Applicants with a matching call in days 365 to 730: 45 of 185 (24%); in days 730 to 1,095: 19 (10%). First calls are early: of the 128 applicants with no call in year 1, 14 got a first one in year 2 and 1 in year 3. Read the signal as "this buyer will tender this project, first call most likely 3 to 8 months out, more lots for up to two years", not as a sharp one-year clock.
- Does the list raise medical buying at all, PNRR named or not? Hospitals and institutes on the funded I2.4 list (52): 560 calls with CPV 33 on TED in the year before, 652 in the year after. Reserve list (45): 243 before, 220 after.
- Verdict kept: PROVEN holds on the fair baseline, as a narrower rule that misses about half of the calls. The any-CPV card shares the same baseline problem and the same answer; it was not re-computed separately.

**Worked cases.**
1. Saw: 25 May 2023, I2.4 list, row 1: Spitalul Clinic de Urgență pentru Copii "M.S. Curie", equipment for preventing, diagnosing and treating care-associated infections. Predicted: its own medical call naming PNRR by 24 May 2024. Happened: 2 Aug 2023, 69 days later, "Furnizare, instalare și punere în funcțiune echipamente și materiale destinate reducerii riscului de infecții nosocomiale - licitație 1 - PNRR". https://ted.europa.eu/en/notice/-/detail/470243-2023 (bundle W4DL-RO-0017)
2. Saw: 6 Mar 2023 (list dated 2 Feb 2023), I1.3 list, row 42: Unitatea Militară 02460, outpatient unit of the military emergency hospital in Sibiu. Predicted: its own medical call naming PNRR by 5 Mar 2024. Happened: 2 Jun 2023, 88 days later, "Furnizare aparatură medicală aferentă proiectului PNRR/2022/C12/MS/I1.3 Dezvoltarea infrastructurii Ambulatoriul Integrat al Spitalului Militar de Urgență ... Sibiu". https://ted.europa.eu/en/notice/-/detail/328264-2023 (bundle W4DL-RO-0028)
3. Saw: 25 May 2023, I2.4 list, row 29: Institutul de Psihiatrie "Socola" Iași. Happened: 31 Jan 2024, 251 days later, a call whose title quotes the project name and the funding line PNRR/2022/C12/MS/I2.4. https://ted.europa.eu/en/notice/-/detail/65486-2024 (bundle W4DL-RO-0006)
4. A hit only the main rule sees. Saw: 6 Mar 2023, I1.3 list, row 1: Orașul Strehaia, equipment for the town's outpatient clinic. Happened: 25 Sep 2023, 203 days later, "Dotare ambulatoriu - Policlinica oras Strehaia cu echipamente si materiale destinate imbunatatirii actului medical"; the title is the project name of the row and PNRR is not in the text. https://ted.europa.eu/en/notice/-/detail/576025-2023 (bundle W4DL-ROB-0033)
Miss, for balance: I1.3 row 52, Orașul Zimnicea: no such call on TED in two years. The national dump has its notice SCN1127393 of 30 Jun 2023, a simplified (below-threshold) procedure for the same project, estimated RON 647,163. (miss bundle W4DL-RO-0051)

**How a supplier uses it.** On the day the list appears a supplier gets 185 named buyers with tax numbers and a project each; the I1.3 list also prints the amount per project (first amount column sums to RON 674 million over 68 of 69 rows read; median RON 12.5 million). Six in ten publish a TED call for that project within a year, half of those 95 to 228 days after the list, and 164 of 185 within two years. Watch for the project name, not for the word PNRR. What the calls ask for (words in the 53 strict hit calls that name PNRR; the other 58 were not counted): of 36 I2.4 calls, 21 name sterilisers or autoclaves, 19 laboratory analysers or microbiology, 19 disinfection; of 17 I1.3 calls, 7 name ultrasound and 5 X-ray, CT or MRI.

**What to tune.** The window (table above). Whether the call must name PNRR: asking for it halves the hits (60 against 127) and makes the baseline near zero. In the first rule, dropping the CPV filter adds 3 hits.

**Who else sees it.** The lists are on the ministry's site and were in national news; any supplier already active in Romanian hospitals can read them. We did not measure how many do.

**Limits.** The object words are broad ("ambulator", "nosocomial"): a call for another outpatient project of the same applicant counts (1 of 34 strict hits read). The national check is title only and covers 2023 Q1 to 2024 Q2. A few parsed I2.4 rows carry a word of the neighbouring row in the project name; the join uses the tax number, so the counts do not depend on it. The I2.1 list (27 new-hospital projects, 16 Jan 2023) and the I1.4 list were downloaded but not scored: under 30 rows, and works, not devices.

Bundles: main rule: 36 hits and 12 misses in /bulk3/runs/prompthack-viran/evidence/w4-device-lists-ro-pnrr-health-list-org-object/ (the hits are strict ones that the first rule missed, so the two sets do not repeat each other; a miss is no such call on TED in 730 days). First rule: 36 hits and 13 misses in .../w4-device-lists-ro-pnrr-health-list-org/ (12 earlier miss bundles were removed because a call naming the investment without the word PNRR exists; the 13 misses hold under both rules). All pass validate.py. Each miss note says what the national dump shows for that row. Pairs: 72 strict rows (36 per rule).

## Poland: dated ministry lists of funded purchases -> the hospital's own tender (lane w4-device-lists, part pl)

Written 28 Nov 2026. All verdicts and headline numbers are from the Signal Lab cards (hackathon/lab/cards/w4/w4-device-lists-pl-*.md). Numbers marked "own count" come from my own join (data/*_events.csv) and are only used for breakdowns the card does not give.

### Short answer

Three new Polish list families were collected in full and scored against TED (Poland, calls for tenders, 46,892 notices in my one-time scan). None of them repeats the National Oncology Strategy lists.

| Signal id (w4-device-lists-pl-...) | Card verdict | Scoreable | Hits | Same hospitals, random days (card) | Matched hospitals (card) | Median lead |
|---|---|---|---|---|---|---|
| kpo-org (KPO list -> medical tender naming KPO) | PROVEN; holds after the hand check, fair lift 3.1 to 3.8 | 494 | 185 (37.5%) | 0.9%, lift 39.2 (too high by construction) | 11.9%, lift 3.1 | 98 d |
| kpo-org-field (same, tender must also name the field) | PROVEN; holds after the hand check, fair lift about 4.5 | 494 | 143 (28.9%) | 0%, lift 287 (too high by construction) | 6.0%, lift 4.8 | 107 d |
| npchuk-applicants-narrow (list of offerors -> tender naming the device noun) | PROVEN on the card; **show as PARTIAL** (caveat file) | 168 | 73 (43.5%) | 14.1%, lift 3.0 | 14.3%, lift 3.0 | 64 d |
| npchuk-applicants (same, wider device words) | PROVEN on the card; **show as PARTIAL** (caveat file) | 168 | 81 (48.2%) | 27.8%, lift 1.7 | 20.2%, lift 2.4 | 64 d |
| fm-sor (Fundusz Medyczny emergency-department list -> SOR equipment tender) | PARTIAL (one list, one date) | 140 | 65 (46.4%) | 10.8%, lift 4.2 | 5.7%, lift 7.7 | 199 d |
| npchuk-results (result list -> device tender) | PARTIAL (lead 14.5 d) | 108 | 50 (46.3%) | 25.7%, lift 1.8 | 17.8%, lift 2.6 | 14.5 d |
| fm-robot (rehabilitation-robot list -> robot tender) | PARTIAL | 143 | 18 (12.6%) | 0.6%, lift 13.3 | 0.6%, lift 14.2 | 8 d |
| kpo-org-works (KPO list -> works tender naming KPO) | PARTIAL | 494 | 39 (7.9%) | 0.5%, lift 13.1 | 1.8%, lift 4.2 | 74 d |
| kpo-id / kpo-id-anycpv (project number quoted in a tender) | PARTIAL | 199 | 14 (7.0%) | placebo 0 of 18 | - | 77.5 d |
| fm-org (any Fundusz Medyczny list -> tender naming Fundusz Medyczny) | PARTIAL | 369 | 17 (4.6%) | 0.7%, lift 5.8 | 0.7%, lift 6.0 | 188 d |
| fm-org-works (same, works) | DEAD | 369 | 8 (2.2%) | 0.3% | 0% | 203.5 d |

What a supplier should take away: (1) a hospital on a KPO ranking list publishes a medical-equipment tender that names KPO within a year in 37 of 100 cases, usually 2 to 5 months after the list; (2) the ministry publishes who APPLIED for an angiograph or echocardiograph grant two months before it publishes who won, and 43 of 100 applicants tender for exactly that device within a year (median 64 days later); this is 2.6 times their own rate in the year before, but the same hospitals keep the same rate in the year after, under the next programme, so I show it as PARTIAL; (3) the Fundusz Medyczny emergency-department list gives the longest warning (median 199 days), but it is one list, so it cannot pass the before/after check yet.

### Hand check of the PROVEN cards

Asked by the wave lead at 22:12 UTC. Four of my cards say PROVEN. For each I read 20 hit signals by hand (random sample, seed 20261128, scripts/handcheck.py; the lines and my verdicts are in data/handcheck_<card>.csv). I compared the list line with the title, lot text and description of the TED notices that made the hit. Then I recomputed the baselines with my own script (scripts/faircheck.py; output in data/faircheck.log and data/faircheck_np_extra.log). The bench and the cards were not touched.

**Result.** Both KPO cards hold: the hits are the funded purchase and the fair lift is 3.1 to 4.5. Their random-day lifts on the card (39 and 287) are too high by construction and must not be quoted. Both NPChUK applicant cards fail one of the fair baselines. I wrote caveat files that show them as PARTIAL (hackathon/wave4/caveats/w4-device-lists-pl-npchuk-applicants-narrow.json and ...-npchuk-applicants.json).

**Check (a): a few early rows in the tender file?** No. The tender file is continuous from 4 Jan 2021 to 27 Nov 2026 (44,947 Polish medical calls for tenders). There are no stray early rows. But the yearly volume grows four times. Medical calls of the KPO list hospitals by year: 2021 2,035; 2022 2,618; 2023 3,533; 2024 6,142; 2025 7,760; 2026 8,001. NPChUK list hospitals: 1,316; 1,720; 2,337; 4,003; 4,754; 4,795. Random days drawn over the whole file fall partly in thin early years. That lowers the card's random-day baseline on every Polish card.

**Check (b): calls that cannot exist before the programme.** True for KPO. Medical calls naming KPO, all Polish buyers: none before 2 Apr 2024; 2024 14; 2025 619; 2026 858. By quarter: 2025 Q1 19, Q2 115, Q3 220, Q4 265; 2026 Q1 587, Q2 267, Q3 3, Q4 1. Of the list hospitals: 2025 533, 2026 718, none earlier. So random days before 2025 are empty by construction. The card's 0.86% and 0% baselines are not fair.

**kpo-org: holds.**
- Hand read of 20 hits: 19 same purchase as the funded project; 1 same hospital but a different purchase (a cardiology-list line of the hospital in Zgorzelec; its KPO-named notices belong to its long-term-care KPO project, for example TED 775086-2025); 0 wrong organisation.
- Hit rate: card 185 of 494 (37.5%). With 1 of 20 removed: about 176 of 494 (35.6%). Even at the low end of the hand sample (15 of 20 right) it would be 28%, far above 10%.
- Own join: 184 of the 468 list projects whose hospital has a TED name (39.3%).
- Fair baseline 1, matched hospitals on the same days (hospital-like TED buyers not on the lists, same activity band): 12.6%. Lift 3.1. The card's own matched baseline says the same (11.9%, lift 3.1).
- Fair baseline 2, same hospitals, random 365-day windows that start after the programme's calls exist (6 Nov 2024, the day of the 10th KPO-named call) and end before the list: 10.4% (278 projects have room for such a window). Lift 3.8.
- Fair baseline 3, same hospitals, the 365 days before the list: 32 of 468 (6.8%). Lift 5.8.
- Fair baseline 4, applicants on the same lists that were never marked as supported: 4 of the 36 with a TED name (11.1%). Lift 3.5.
- Windows after the signal window cannot be drawn: the lists are from 2025 and the programme's calls stop in mid 2026.

**kpo-org-field: holds.**
- Hand read of 20 hits: 20 same purchase; 0 different purchase; 0 wrong organisation.
- Hit rate: card 143 of 494 (28.9%). Own join 143 of 468 (30.6%).
- Matched hospitals on the same days: 6.8%. Lift 4.5 (card's matched: 6.0%, lift 4.8). The year before: 4 of 468 (0.9%). Applicants never marked as supported: 0 of 36.
- No room for random windows before the list: field-named calls only start in 2025 (10th call on 3 Apr 2025).
- Own count: the field test confirms 143 of the 185 kpo-org hits (cardiology 97 of 117, oncology 29 of 42, long-term care 17 of 26).

**npchuk-applicants-narrow: show as PARTIAL.**
- Hand read of 20 hits: 20 are a tender for the device by the same hospital; 0 different purchase; 0 wrong organisation. 4 of the 20 notices name the competition itself. 2 came within 7 days of the list, so they were prepared before it.
- Hit rate: card 73 of 168 (43.5%). Own join 73 of 158 (46.2%).
- Same hospitals, the 365 days before the list: 28 of 158 (17.7%). Lift 2.6.
- Same hospitals, random windows before the list (2021 to Aug 2023): 12.3%. Lift 3.8.
- Matched hospitals on the same days: 10.0%. Lift 4.6 (card: 14.3%, lift 3.0).
- Same hospitals, random windows AFTER the signal window closed (starts Aug to Nov 2025): 47.3%. Lift 0.98. With KPO-named notices taken out of the tender side: 32.1%, lift 1.44.
- Why: device tenders of all Polish buyers by year are 39, 36, 75, 243, 183, 385 (2021 to 2026). 2024 Q4 has 131 (the competition itself). 2026 Q1 has 233 (KPO cardiology purchases, largely by the same hospitals). These hospitals buy angiographs and echocardiographs under one grant after another, so the year after the list is as busy as the year of the list.
- Control inside the same list: later winners 52 of 117 (44.4%), offerors that did not win 21 of 85 (24.7%). Angiograph: 27 of 40 winners against 17 of 60. Echocardiograph: 25 of 77 against 4 of 25. The winners carry the signal, and they are known only from the result list, which is 14.5 days before the tender (median).
- Verdict: one fair lift is under 1.5, so the card does not hold as PROVEN. What stays true: a hospital on the list of offerors is 2.6 times more likely to tender for the device in the next year than in its own year before, and 3 to 4.6 times more likely than other hospitals on the same days.

**npchuk-applicants (wide words): show as PARTIAL.**
- Hand read of 20 hits: 17 are a tender for the device; 3 are a different purchase (Siedlce TED 551465-2024 and Opole TED 598085-2024 are angiography catheters; Stalowa Wola TED 67236-2025 is imaging supplies with no device named); 0 wrong organisation.
- Hit rate: card 81 of 168 (48.2%). With 3 of 20 removed: about 69 of 168 (41%).
- Same hospitals, the 365 days before the list: 48 of 158 (30.4%). Lift 1.69, and about 1.4 once the wrong hits are removed. Random windows before the list: 27.3% (lift 1.9). Matched hospitals on the same days: 13.8% (lift 3.7). Random windows after the signal window: 57.3% (lift 0.90; 44.0% and lift 1.17 without KPO-named notices).
- Verdict: does not hold. Use the narrow rule, and read that one as PARTIAL too.

**Cases removed after the hand read.** From the kpo-org bundles: W4DL-PL-0010, 0011, 0016, 0018, 0032 (the notice belongs to another KPO project of the same hospital, or the project could not be confirmed from the notice text). From the npchuk-applicants bundles: W4DL-PL-0513, 0525, 0527 (the notice does not name the device noun). All eight were "loose" pairs and were never in pairs.csv. The removed rows are kept in data/removed_by_hand.csv.

### A correction to an earlier number

My first card for kpo-org said PROVEN with 61% (313 of 510). That number was wrong. The bench links an organisation to every TED buyer whose name is contained in it. Many Polish hospitals publish on TED under a bare generic name ("Samodzielny Publiczny Zakład Opieki Zdrowotnej", "Zespół Opieki Zdrowotnej", "Wojewódzki Szpital Zespolony"), so one list hospital was linked to dozens of others. I rewrote the organisation names so that the bench can only reach the buyers my own matcher accepted (scripts/benchnames.py). The corrected card says 37.5% (185 of 494), which equals my own count. Every number in this file is from the corrected run. A second, smaller fix: one list hospital (the adult university hospital in Białystok) had been linked to the children's university hospital of the same town; this was removed and all affected files were benched again. Hit counts did not change.

### Where the lists are public

All lists are PDF attachments on the Ministry of Health pages of gov.pl. There is no API and no feed. Each attachment has a stable URL (https://www.gov.pl/attachment/<uuid>). The signal date is the HTTP Last-Modified of the attachment; it matches the date printed in the ministry's announcement wherever one is printed. Licence: none is stated on the PDFs; they are public-sector information under the Polish open-data act of 11 August 2021. The gov.pl footer licence was not checked today.

- KPO oncology (D1.1.1, call KPOD.07.02-IP.10-001/24): https://www.gov.pl/web/zdrowie/d111-rozwoj-i-modernizacja-infrastruktury-centrow-opieki-wysokospecjalistycznej-i-innych-podmiotow-leczniczych
- KPO cardiology (D1.1.1, calls -001/25 and -002/25): https://www.gov.pl/web/zdrowie/d111-rozwoj-i-modernizacja-infrastruktury-centrow-opieki-wysokospecjalistycznej-i-innych-podmiotow-leczniczych-w-obszarze-kardiologii-osrodkow-zakwalifikowanych-do-ok-ii-i-ok-iii
- KPO county long-term care (D4.1.1, call KPOD.07.08-IP.10-001/24): https://www.gov.pl/web/zdrowie/wsparcie-w-zakresie-rozwoju-opieki-dlugoterminowej-lub-geriatrycznej-poprzez-modernizacje-infrastruktury-podmiot-w-leczniczych-na-poziomie-powiatowym---inwestycjad411
- Fundusz Medyczny emergency departments (FM-SMPL.01.MDSOR.2023): https://www.gov.pl/web/zdrowie/konkurs-smpl-na-dofinansowanie-szpitalnych-oddzialow-ratunkowych-sor
- Fundusz Medyczny rehabilitation robots (FM-STI.01.REHABILITACJA.ROBOTY.2023): https://www.gov.pl/web/zdrowie/195-mln-zl-na-urzadzenia-robotyczne-do-rehabilitacji
- Fundusz Medyczny oncology and psychiatry infrastructure, helipads: https://www.gov.pl/web/zdrowie/konkurs-sis---na-dofinansowanie-szpitali-onkologicznych , https://www.gov.pl/web/zdrowie/rozstrzygniecie-konkursu-fmsis03psych2024 , https://www.gov.pl/web/zdrowie/komunikat-w-sprawie-rozstrzygniecia-konkursu-fm-smpl05lsor2025
- NPChUK angiographs 2024 (2/NPCHUK/DL/2024): https://www.gov.pl/web/zdrowie/poprawa-dostepu-do-szpitalnej-diagnostyki-i-leczenia-chorob-sercowo-naczyniowych-poprzez-dofinansowanie-zakupu-angiografu-w-2024-r
- NPChUK echocardiographs 2024 (1/NPCHUK/DL/2024): https://www.gov.pl/web/zdrowie/poprawa-dostepu-do-szpitalnej-diagnostyki-i-leczenia-chorob-sercowo-naczyniowych-poprzez-dofinansowanie-zakupu-echokardiografu-w-2024-r
- POLKARD echocardiographs 2021: https://www.gov.pl/web/zdrowie/doposazenie-podmiotow-leczniczych-w-aparaty-do-diagnostyki-ultrasonograficznej-z-funkcja-echokardiografii-na-potrzeby-kardiologii-w-roku-2021

Tender side: TED notices for Poland from the lab corpus, scanned once into data/pl_ted_notices.csv (46,892 calls for tenders). Purchases below the EU threshold are published on the national portal (BZP) and are not in the corpus. This is a structural miss for small devices.

### A. KPO (National Recovery Plan) ranking lists

**Rule (kpo-org).** If a hospital's project is marked as supported on a Ministry of Health KPO ranking list, expect its own call for tenders on TED with a medical CPV (33) whose text names KPO (Krajowy Plan Odbudowy or a KPOD number) within 365 days.

**Signals issued.** 570 projects on the lists of three calls: cardiology network 369, oncology network 102, county long-term care 99. Every project marked "tak" (supported) is in the file, each once, dated by the first list that marks it. 494 can be scored (window closed and the hospital found as a TED buyer). List dates: 28 Feb 2025, 10 Mar 2025, 18 Apr 2025, 31 Oct 2025, 7 Nov 2025, 12 Nov 2025, and later updates up to 12 Feb 2026.

**Card: PROVEN. Holds after the hand check, with a fair lift of 3.1 to 3.8 (not 39).**
- Hits: 185 of 494 (37.5%, 95% interval 33.3% to 41.8%).
- Baseline 1, same hospitals on random days: 0.86%. Lift 39.2 (interval 15.9 to 96.9). This baseline is too low by construction: no KPO-named call existed before April 2024. Use baseline 2.
- Baseline 2, matched hospitals without the signal (343 controls): 11.9%. Lift 3.1 (interval 2.4 to 4.1).
- Same hospitals, the 365 days before the list: 6.7% (33 hospitals already had a KPO-named medical tender).
- Median lead 98 days (middle half 49 to 140). 81% of hits come 30 days or more after the list. 3 hits within 7 days.
- Holds after the cut date (1 Jul 2025): before 68 of 175 (38.9%), after 117 of 319 (36.7%).
- The rule caught 1,260 of 20,551 medical tenders of these hospitals in the period (6.1%).
- Knob (how long we wait): 180 days 151 of 501 (30.1%, lift 12.6); 365 days 185 of 494 (37.5%, lift 39.2); 540 days 73 of 175 (41.7%, lift 117.6). At 90 days: 85 of 501 (17.0%).
- Organisations: 432 on the lists, 375 found as TED buyers, 57 not found (private providers and small county units that never publish on TED).

**Narrow variant (kpo-org-field): PROVEN.** The tender must name KPO and the field of the call (kardiolog..., onkolog... / nowotwor..., długoterminow... / geriatr...). This removes hits that belong to another KPO project of the same hospital. 143 of 494 (28.9%, interval 25.1% to 33.1%). Random days 0% (lift 287, interval 17.9 to 4,598; too high by construction, see the hand check). Matched hospitals 6.0% (lift 4.8, interval 3.3 to 7.0). Only 0.8% had such a tender in the year before. Median lead 107 days (80 to 140); 91% at 30 days or more. Before the cut 46 of 175, after 97 of 319. Knob: 180 days 122 of 501 (24.3%); 365 days 143 of 494; 540 days 50 of 175 (28.6%).

**Breakdown (own count, 563 projects with a closed window, 185 hits).**
- By programme: oncology 42 of 102 (41%, median lead 123 d); cardiology 117 of 364 (32%, median lead 85 d); county long-term care 26 of 97 (27%, median lead 278.5 d).
- By level: cardiology KSK I 70 of 242, KSK II 38 of 100, KSK III 9 of 22; oncology SOLO I 26 of 66, SOLO II 11 of 25, SOLO III 5 of 11.
- By list month: Feb 2025 20 of 83; Mar 2025 42 of 102; Apr 2025 6 of 14; Oct 2025 9 of 22; Nov 2025 108 of 342.
- No certain TED buyer name: 95 of 563. These can never hit.
- Device words in the titles of the 1,260 hit notices (a notice can count twice): X-ray 73 notices at 24 hospitals; ultrasound or echo 56 at 23; angiograph 52 at 18; CT 44 at 21; beds 39 at 18; MR 30 at 11; defibrillator, ECG or holter 30 at 8; surgical robot 29 at 11; endoscopy 26 at 12; anaesthesia, ventilators or monitors 21 at 9; mammograph 9 at 4; PET, SPECT or gamma camera 7 at 2; linear accelerator 0. 716 notices at 144 hospitals only say "medical equipment". A hit hospital publishes a median of 5 KPO-named medical notices in the year. The KPO lists name a project, not a device, so the device is only known when the tender appears.

**Works (CPV 45).** By project title, 188 of 563 projects (33%) name construction works: 109 name works only, 79 name works and equipment, 193 name equipment only, 182 name neither. On the tender side works are rare: of 2,437 KPO-named notices these hospitals published within 365 days, 1,576 are medical (CPV 33), 749 IT, 57 other, 47 works (1.9%), 8 design. Works tenders scored separately (kpo-org-works): PARTIAL, 39 of 494 (7.9%, interval 5.8% to 10.6%), random days 0.5% (lift 13.1), matched 1.8% (lift 4.2), median lead 74 days; it fails the hit-rate floor and the cut-date check (before 27 of 175, after 12 of 319). Own count by programme: oncology 22, cardiology 12, long-term care 5. Most works for these projects are below the EU works threshold and are not on TED.

**Number join (kpo-id, kpo-id-anycpv): PARTIAL.** The oncology and long-term-care lists print the application number (for example KPOD.07.08-IP.10-0115/24); the cardiology lists print none. 201 numbered projects, 199 scoreable. A later call for tenders quotes the number in 14 of 199 (7.0%, interval 4.2% to 11.5%); median lead 77.5 days. Placebo: 0 of 18 numbers appear in any notice on or before the list date. 16 numbers were seen in a call, 2 only in awards. The same 14 hits with any CPV. Knob: 180 days 10 of 201, 365 days 14 of 199, 540 days 16 of 199. It fails because most hospitals do not quote the number, and after the cut (1 Apr 2025) there are only 14 signals (0 hits). Where the number is quoted the link is certain. Own count: the first hit notice of the org rule quotes some KPOD number in 37 of 185 hits. Cardiology tenders quote agreement numbers of the form KPOD.07.02-IP.10-0094/25, which are not on any published list I found.

**Worked cases.**
1. Saw: 12 Nov 2025, cardiology list KSK I, Regionalny Szpital w Kołobrzegu, project "Zwiększenie dostępności do nowoczesnego leczenia kardiologicznego ... poprzez zakup aparatury medycznej" (https://www.gov.pl/attachment/0633b0e1-7c92-4925-9184-43b1e9b9cf0f). Predicted: a medical tender naming KPO by 12 Nov 2026. Happened: 2 Jan 2026, 51 days later, "Zakup aparatury medycznej dla Regionalnego Szpitala w Kołobrzegu niezbędnej do sprawowania opieki kardiologicznej" (https://ted.europa.eu/en/notice/-/detail/1059-2026).
2. Saw: 10 Mar 2025, oncology list, Wojewódzki Szpital Zespolony w Elblągu, project "Modernizacja i rozwój opieki onkologicznej w Wojewódzkim Szpitalu Zespolonym w Elblągu" (https://www.gov.pl/attachment/0abc785b-6a9d-4453-abfd-fe45621bd4a3). Happened: 4 Aug 2025, 147 days later, a tender for robotic surgery equipment that quotes the project title (https://ted.europa.eu/en/notice/-/detail/509208-2025).
3. Number join. Saw: 28 Feb 2025, long-term-care list, SPZZOZ w Ostrowi Mazowieckiej, application KPOD.07.08-IP.10-0115/24, a new care home in Małkinia Górna (https://www.gov.pl/attachment/61862a35-f875-4e61-8918-a3b823976096). Happened: 14 Oct 2025, 228 days later, "Zakup sprzętu medycznego i wyposażenia dla potrzeb Zakładu Opiekuńczo Leczniczego w Małkini Górnej", quoting KPOD.07.08-IP.10-0115/24 (https://ted.europa.eu/en/notice/-/detail/672631-2025).

**What a supplier does with it.** On the day a list appears, take every supported hospital as an account. Cardiology hospitals tender fast (median 85 days), oncology in about 4 months, county long-term care in about 9 months. The project title says whether the money is for equipment. Expect several tenders per hospital. **What to tune.** The waiting window; the field words; CPV 33 only or IT as well (749 KPO-named IT notices). **Who else can see it.** Anyone: the PDFs are public. I did not check who republishes them. The edge is reading every row on day one and knowing the usual delay per programme.

### B. Fundusz Medyczny lists

**Lists collected.** 746 list lines on 8 lists; 534 selected for funding: emergency departments (19 Sep 2023, 152 selected of 207), rehabilitation robots (12 Oct 2023, 178), oncology infrastructure 2023 (19 selected of 39) and 2025 (20 of 57), psychiatry infrastructure 2025 (53 of 151), helipads 2026 (112 selected of 116, windows still open).

**B1. fm-org: PARTIAL.** Rule: a selected hospital publishes a medical tender whose text says "Fundusz Medyczny" within 365 days. 17 of 369 (4.6%, interval 2.9% to 7.2%). Random days 0.7% (lift 5.8); matched 0.7% (lift 6.0). Median lead 188 days. Knob: 180 days 9 of 474; 365 days 17 of 369; 540 days 14 of 301. It fails the hit-rate floor. Reason: hospitals rarely write "Fundusz Medyczny" in the notice. Only 135 calls for tenders on TED name it at all (88 medical, 53 works). Own count by list: robots 7 of 178, emergency departments 7 of 152, oncology 2025 2 of 20, psychiatry 1 of 53, oncology 2023 0 of 19. Works (fm-org-works): DEAD, 8 of 369 (2.2%).

**B2. fm-sor: PARTIAL, only because it is one list.** Rule: a hospital selected on the emergency-department list of 19 Sep 2023 publishes a medical tender (CPV 33) whose text names the emergency department (SOR, Szpitalny Oddział Ratunkowy) within 365 days.
- 152 selected, 140 scoreable. Hits 65 of 140 (46.4%, interval 38.4% to 54.7%).
- Random days 10.8% (lift 4.2, interval 2.6 to 6.9). Matched hospitals 5.7% (338 controls; lift 7.7, interval 3.9 to 15.1). The year before: 4.3%.
- Median lead 199 days (160 to 265); 97% at 30 days or more; no hit within 7 days.
- Knob: 180 days 27 of 140 (19.3%, lift 2.2); 365 days 65 of 140 (46.4%); 540 days 69 of 140 (49.3%, lift 6.2).
- Caught 202 of 9,101 medical tenders of these hospitals.
- The card's only failure: all signals have one date, so nothing is left after the cut date. "Score the next list when it is published."
- Control inside the same list (own count): hospitals that applied and were NOT selected: 3 of 54 (6%) published such a tender, against 64 of 152 selected (42%). This is the cleanest comparison in this file.
- Own count: only 14 of the 200 hit notices name Fundusz Medyczny. The device rule finds what the funding-name rule misses.
- Device words in hit-notice titles (own count): X-ray 33, CT 16, endoscopy 9, monitors and ventilators 6, ultrasound 5, beds 4, defibrillator or ECG 3; 113 only say "medical equipment".
- Worked case. Saw: 19 Sep 2023, SPZOZ w Puławach, "Zakup sprzętu medycznego dla SOR i pracowni diagnostycznych ..." (https://www.gov.pl/attachment/ad7f2fed-db84-4645-90b9-e1f53430fbc2). Predicted: an SOR equipment tender by 18 Sep 2024. Happened: 15 Apr 2024, 209 days later (https://ted.europa.eu/en/notice/-/detail/221160-2024).
- Worked case. Saw: same list, Centrum Opieki Medycznej (Jarosław), SOR modernisation and equipment. Happened: 30 Jan 2024, 133 days later (https://ted.europa.eu/en/notice/-/detail/60622-2024).

**B3. fm-robot: PARTIAL.** Rule: a provider on the rehabilitation-robot list of 12 Oct 2023 publishes a medical tender naming rehabilitation robots within 180 days. 178 on the list, 143 scoreable, 18 hits (12.6%, interval 8.1% to 19.0%). Random days 0.6% (lift 13.3); matched 0.6% (lift 14.2). Median lead 8 days; 7 hits within 7 days; 11 providers had already published a robot tender before the list. Knob: 60 days 17, 180 days 18, 365 days 18 of 143. Why it fails: the grant had to be spent by 19 Dec 2023, so hospitals tendered before or right at the result. The lift is real but there is no warning time. Most grants were below the EU threshold (not on TED); 53 of 178 providers have no TED name at all. Case: SPZOZ w Choszcznie, list 12 Oct 2023 (https://www.gov.pl/attachment/a91438d1-22cf-4bf6-a589-74b463db7f6e) -> tender for rehabilitation robots 31 Oct 2023, 19 days later (https://ted.europa.eu/en/notice/-/detail/664378-2023).

**What a supplier does with it.** For emergency-department grants: the list gives about half a year. Call the 152 selected hospitals for X-ray, CT, endoscopy and monitoring. For short-deadline grants such as the robots, the result list is too late: watch the call for applications instead. **What to tune.** Window (the SOR hits pile up between 6 and 9 months); the device words. **Who else can see it.** Anyone who reads the ministry's pages: the PDFs are public. I did not check who republishes them.

### C. NPChUK / POLKARD cardiology equipment competitions (one named device per grant)

These competitions pay for one device type. The ministry publishes two lists: first the list of offerors (who applied), about two months later the result.

**C1. npchuk-applicants-narrow: PROVEN on the card, shown as PARTIAL after the hand check (see "Hand check of the PROVEN cards").** Rule: a hospital on the list of offerors of the 2024 echocardiograph competition (1 Aug 2024) or angiograph competition (14 and 21 Aug 2024) publishes a medical tender whose text names the device itself (the noun angiograf / echokardiograf, not "angiografii" or "angiograficzny") within 365 days.
- 202 offerors (echocardiograph 102, angiograph 100), 168 scoreable. Hits 73 of 168 (43.5%, interval 36.2% to 51.0%).
- Random days 14.1% (lift 3.0, interval 2.0 to 4.6). Matched hospitals 14.3% (155 controls; lift 3.0, interval 2.0 to 4.5). The year before: 16.1%.
- Median lead 64 days (43 to 84); 80% at 30 days or more; 2 hits within 7 days.
- Holds after the cut (5 Aug 2024): echocardiograph list 29 of 85 (34%), angiograph lists 44 of 83 (53%).
- Knob: 120 days 68 of 168 (40.5%, lift 5.7); 365 days 73 of 168 (43.5%, lift 3.0); 540 days 90 of 168 (53.6%, lift 3.6).
- Caught 184 of 14,694 medical tenders of these hospitals (1.2%).

**C2. npchuk-applicants (wider words): PROVEN on the card, shown as PARTIAL after the hand check.** The device test also accepts "angiografii", "echokardiografii" and similar, which catches catheter and contrast supplies. 81 of 168 (48.2%); random days 27.8% (lift 1.7, interval 1.3 to 2.3); matched 20.2% (lift 2.4); the year before 28.6%; median lead 64 days. Knob: 120 days 71 of 168 (lift 3.1); 365 days 81; 540 days 95 of 168. Use the narrow rule.

**C3. npchuk-results: PARTIAL (too late).** Rule: a hospital on a result list (POLKARD echocardiographs 23 Jul 2021; echocardiographs 8 Oct 2024; angiographs 17 Oct 2024) publishes a tender naming that device within 365 days. 125 winners, 108 scoreable, 50 hits (46.3%, interval 37.2% to 55.7%). Random days 25.7% (lift 1.8); matched 17.8% (lift 2.6). Median lead 14.5 days; only 22% at 30 days or more; 12 hits within 7 days; 33% had such a tender in the same length of time before the list. Knob: 90 days 45 of 108 (41.7%, lift 3.8); 365 days 50; 540 days 67 of 108. It fails the lead-time rule: the money must be spent by year end, so the tender follows the result within two weeks, and some hospitals tender before the result.

**Breakdown (own count).**
- Result lists: angiographs 2024 24 of 32 (75%; 21 within 60 days; median lead 13.5 d); echocardiographs 2024 23 of 77 (30%; median 13 d); echocardiographs 2021 3 of 16 (median 49 d).
- Lists of offerors, later winners: 52 of 117 (44%; angiograph 27 of 40, echocardiograph 25 of 77; median lead 69 d). Offerors that did not win: 29 of 85 (34%; angiograph 25 of 60, echocardiograph 4 of 25). With the narrow device test: 21 of 85.
- So an applicant that loses still buys an angiograph in 2 of 5 cases. The application itself shows the need.
- Echocardiograph grants are PLN 600,000 to 800,000. Many such purchases are below the EU threshold and are not on TED. That explains the lower echocardiograph rate.

**Worked cases.**
1. Saw: 14 Aug 2024, list of offerors of the angiograph competition, Radomski Szpital Specjalistyczny (https://www.gov.pl/attachment/7eb6d331-336f-4ff3-aba3-2e3629db7ff3). Predicted: an angiograph tender by 14 Aug 2025. Then: 17 Oct 2024 the result list gave it PLN 4,498,000 (https://www.gov.pl/attachment/5d519896-7a05-42ad-80e0-888137145080). Happened: 12 Nov 2024, 90 days after the list of offerors and 26 days after the result, "Zakup angiografu w ramach zadania pn. Poprawa dostępu do szpitalnej diagnostyki i leczenia chorób sercowo-naczyniowych ..." (https://ted.europa.eu/en/notice/-/detail/688158-2024).
2. Saw: 14 Aug 2024, same list, Szpital Powiatowy w Radomsku (did not win). Happened: 7 Oct 2024, 54 days later, "Dostawa angiografu" (https://ted.europa.eu/en/notice/-/detail/602532-2024).
3. Saw: 1 Aug 2024, list of offerors of the echocardiograph competition, Instytut Centrum Zdrowia Matki Polki (https://www.gov.pl/attachment/0f00eed8-fefc-481f-aad6-3a5619d648ea). Happened: 21 Oct 2024, 81 days later, "Dostawa echokardiografu dla Instytutu CZMP" (https://ted.europa.eu/en/notice/-/detail/634914-2024). The result list of 8 Oct 2024 came only 13 days before the tender.

**What a supplier does with it.** Read the list of offerors, not the result. It names every hospital that wants the device, two months before the tenders start, and the device type is known. In 2026 the same pattern is live: heart-lung machines (2/NPCHUK/DOK/2026, results 25 Aug 2026) and children's cardiology outpatient devices (3/NPCHUK/DOK/2026, results Oct 2026). Their windows are still open, so they are not scored here. **What to tune.** Window (120 days already gives 68 of 73 hits); the device words. **Who else can see it.** Anyone: public PDFs on the competition page. The list of offerors is a short announcement between the call and the result; I did not check who tracks it.

### Honest limits

- The KPO org rule says "names KPO". A hospital with two KPO projects (for example digital and cardiology) can produce a hit from the other project. The field-narrow file removes most of this and still passes (28.9%).
- Name matching. Polish hospitals publish on TED under several spellings, some under a bare generic name. To stop the bench linking a list hospital to other hospitals, generic names were cut: 12 KPO events and 19 Fundusz Medyczny events lost a true TED name this way (they count as misses). 95 of 563 KPO projects, 20 of 152 SOR hospitals, 53 of 178 robot providers have no certain TED name.
- Purchases below the EU threshold are not in the corpus. Rates for small devices (echocardiographs, rehabilitation robots) are lower bounds.
- The device breakdowns come from my CSV, which keeps 2,500 characters of lot text and 2,000 of description per notice. Device counts by title are exact; my own text counts are lower bounds. The card is authoritative.
- fm-sor and fm-robot are one list each. They cannot pass the before/after check until another list of the same kind is published.
- The National Programme lead is short because grants must be spent within the calendar year.
- The KPO rule has an end date. KPO-named medical calls fall from 587 in 2026 Q1 and 267 in Q2 to 3 in Q3 and 1 in Q4: the EU recovery facility closes in 2026 and the purchases had to be finished by then. Lists published after late 2025 have little time left. The method (ranking list of a funding programme -> tender naming the programme) carries to the next programme; this list family does not.
- 20 of the 180 strict pairs have a lead of 7 days or less (npchuk-results 8, fm-robot 7, kpo-org-works 2, npchuk-applicants-narrow 2, npchuk-applicants 1). They pass the strict test (the list was public first), but the tender was clearly prepared before the list.

### What died and why

- fm-org-works: DEAD. Works tenders almost never name Fundusz Medyczny (8 of 369).
- fm-org: the funding name is rarely written in the notice (4.6%). The device rule on the same list works (46%).
- kpo-id: number join is certain where it fires, but only 7% of numbered projects quote the number, and cardiology lists print no number.
- kpo-org-works: works for these projects are mostly below the EU threshold; 7.9% and falling after the cut.
- npchuk-results and fm-robot: the result list comes days before the tender. No warning time.
- Not collected: KPO digital transformation (D1.1.2, IT), KPO teaching equipment (D2.1.1), other POLKARD competitions of 2021, the 2021 POLKARD list of offerors (plain text), the Fundusz Medyczny children's hospital list.

### Evidence bundles and pairs

Bundles are in /bulk3/runs/prompthack-viran/evidence/<signal id>/<case id>/. Each holds the hospital's own entry on the ministry list (heading, column names and this entry only) and the TED notice PDF as fetched. All pass validate.py.

Bundle counts after the hand check (hits + misses):
- kpo-org: 31 hits (26 strict, 5 loose) + 12 misses.
- kpo-org-works: 13 hits (11 strict, 2 loose) + 10 misses.
- kpo-id: 10 hits (all strict; the card has 14 hits) + 10 misses.
- fm-sor: 34 hits (27 strict, 7 loose) + 12 misses.
- fm-robot: 18 hits (all the card's hits, all strict) + 10 misses.
- npchuk-applicants-narrow: 36 hits (32 strict, 4 loose) + 12 misses.
- npchuk-applicants: 29 hits (26 strict, 3 loose) + 10 misses (3 hits removed by hand, so one short of 30).
- npchuk-results: 32 hits (30 strict, 2 loose) + 10 misses.
- No bundles of their own: kpo-org-field (its hits are a subset of the kpo-org hits), kpo-id-anycpv (same 14 hits as kpo-id), fm-org and fm-org-works (not working signals).
- Two applicants whose registered company name contains a person's name got no bundle.

pairs.csv has 180 rows (142 different TED notices; the three NPChUK signals and the KPO signals share some tenders): kpo-org 26, kpo-org-works 11, kpo-id 10, fm-sor 27, fm-robot 18, npchuk-applicants-narrow 32, npchuk-applicants 26, npchuk-results 30. Misses are in data/pairs_misses.csv (86 rows).

pairs.csv has only pairs that pass the strict test: list public before the tender, same hospital, both ends opened today, and the notice either quotes the project number or project title printed on the list, or (device competitions) names the competition's device in its title. Pairs linked only by "same hospital and names KPO / SOR" are in data/pairs_loose.csv.

## Czech Republic: REACT-EU hospital equipment lists (IROP 2014-2020, specific objective 6.1)

Lane w4-device-lists, sub-agent cz. Written 28 Nov 2026. All counts are measured on the full list unless a line says "one case".
Verdicts are the bench cards' verdicts (hackathon/lab/cards/w4/w4-device-lists-cz-*.md), bench runs of 21:40 and 21:47 UTC on 28 Nov 2026.

Short version: one PROVEN signal (calls 99 and 100: 48 of 55 hospitals' projects were followed by a TED call quoting the number, median 269.5 days later, 0 numbers tendered before the list). Six PARTIAL files around it. Nothing DEAD.

### What the source is

- REACT-EU money in the Czech regional programme (IROP) paid for hospital equipment in 2021 to 2023. Four health calls:
  - call 98 (system number 21_121): backbone hospitals and urgent admission. 112 projects, CZK 18.6 bn, median project CZK 147 m.
  - call 99 (21_122): care for especially vulnerable patients (oncology, cardiology, obesity). 29 projects, CZK 3.5 bn, median CZK 100 m.
  - call 100 (21_123): laboratories and infectious-disease units. 26 applications (25 funded), CZK 1.3 bn, median CZK 60 m.
  - call 102 (21_125): second round of call 100, small PCR laboratories and regional hygiene stations. 45 projects, CZK 0.19 bn, median CZK 2.9 m.
  - The task brief described the calls differently (98 highly specialised, 99 follow-up care, 100 other). The lists say the above. There is also a call 102 the brief did not name.
- Every project has a registration number such as CZ.06.6.127/0.0/0.0/21_122/0016668. Czech hospitals print this number in their TED notices.
- Two public places print the numbers:
  1. The programme site irop.gov.cz, per call: "list of registered applications" with number, project name, applicant and grant asked.
     Call 100: published 30 Jul 2021 (24 lines; the call page prints the date). Call 99: 2 Aug 2021 (25 lines). Call 102: 5 Apr 2022 (45 lines).
     Call 98: only a list of submitted applications of 11 May 2021 (file uploaded 13 May 2021) with names and applicants, NO numbers.
     URLs: https://irop.gov.cz/vyzvy/seznam/Vyzva-99-Poskytovatele-pece-zvl-ohrozeni-pacienti , .../Vyzva-100-Subjekty-zapojene-do-reseni-hrozeb , .../Vyzva-102-Subjekty-zapojene-do-reseni-hrozeb-2 , .../Vyzva-c-98-Rozvoj-modernizace-a-posileni-odolnosti
  2. The national monthly "list of operations 2014-2020" (Seznam operací), one Excel file per month, all programmes, about 25 MB.
     https://www.dotaceeu.cz/cs/statistiky-a-analyzy/seznamy-prijemcu . A project enters it after the grant decision (median 21 days after, range 1 to 64).
     We compared 33 monthly editions (Aug 2021 to Dec 2023) plus the Nov 2026 edition. All 34 files answer HTTP 200.
- No API. Plain file downloads, no login. No licence statement on either page (not checked further).
- Signal date = the day the number was first public = HTTP Last-Modified of the first document that prints it (upload day). Never the fetch day. No Wayback dates were needed.
- Complete list: 638 REACT-EU registration numbers (212 health, 349 social care, 77 emergency services). File: data/cz_react_list.csv.
  Health numbers by first public month: Jul 2021 24, Aug 2021 25, Sep 2021 43, Oct 6, Nov 10, Dec 3, Jan 2022 54, Feb 2, Mar 7, Apr 37, Jul 2022 1.

### Signal A: registration number on the list -> the hospital's call for tenders quoting that number

Join: exact identifier (the number is in the list and in the TED notice). Tender side: TED calls for competition, any CPV. Window 540 days.

| Bench file | Card verdict | Signals | Hit inside 540 d | Number already in a call before the signal | Median lead | Holds after cut date |
|---|---|---|---|---|---|---|
| w4-device-lists-cz-react-eu-health-c99-c100-regno (calls 99 and 100) | **PROVEN** | 55 | 48 (87%, interval 76% to 94%) | 0 of 50 | 269.5 d | yes: 79% (19 of 24) before, 94% (29 of 31) after |
| w4-device-lists-cz-react-eu-health-reglist-regno (calls 99, 100, 102) | PARTIAL | 100 | 61 (61%) | 0 of 64 | 271 d | no: 87% (46 of 53) before 1 Dec 2021, 32% (15 of 47) after (call 102) |
| w4-device-lists-cz-react-eu-health-regno (all four health calls) | PARTIAL | 212 | 159 (75%, interval 69% to 80%) | 17 of 165 (10.3%; limit 10%) | 177 d | yes: 88% (85 of 97), 64% (74 of 115) |
| w4-device-lists-cz-react-eu-all-regno (health + social + emergency) | PARTIAL | 638 | 223 (35%) | 23 of 233 (9.9%) | 144 d | no: 57% (124 of 219), 24% (99 of 419) |

Read this honestly:
- The full health list fails one check by one project: 17 of 165 numbers were already printed in a TED call on or before the day the number was public. All 17 are call 98.
  Reason: call 98 had no public list with numbers before the grant decision. The hospital knew its number from the day it applied (May 2021) and some tendered at once (first calls 15 and 22 Jun 2021).
  We looked for an earlier call 98 list with numbers (IROP call page, CRR agency page, Wayback index of crr.gov.cz uploads). None found. The 14 Jun 2021 CRR PDF and the 13 May 2021 Excel have names only.
- The PROVEN file is the health list restricted to calls 99 and 100. The split is by call, which is known on the signal date. It was made after seeing that call 102 projects are too small for TED (see below), so treat it as "the rule works where the project is large and the number is published at application time", not as an independent replication.
- Baselines on the cards are organisation level and only for reference, because the hit needs the exact number: these hospitals publish some call on almost any day (random-day baseline 96% to 100%, lift 1.00 to 1.01; matched organisations 58% for the full health file, lift 1.68; 100% for calls 99+100, lift 1.00). The check that replaces the baseline for identifier joins is the placebo above.
- Leads under 30 days: 9% of hits in the full health file, 2% in calls 99+100.

Knob (how long we wait), from the cards:

| Window | Calls 99+100 (55) | All four health calls (212) | All REACT-EU (638) |
|---|---|---|---|
| 180 d | 14 (25%) | 82 (39%) | 132 (21%) |
| 540 d | 48 (87%) | 159 (75%) | 223 (35%) |
| 730 d | 50 (91%) | 164 (77%) | 228 (36%) |

Breakdown by call (own join, data/cz_events_A.csv; same totals as the card):

| Call | Projects | Hit 180 d | Hit 365 d | Hit 540 d | Median lead | Number already in a call before signal | No TED call ever |
|---|---|---|---|---|---|---|---|
| 98 backbone hospitals | 112 | 63 (56%) | 95 (85%) | 98 (88%) | 124 d | 17 | 11 (10%) |
| 99 vulnerable patients | 29 | 10 (34%) | 24 (83%) | 27 (93%) | 221 d | 0 | 2 (7%) |
| 100 laboratories, infection units | 26 | 4 (15%) | 18 (69%) | 21 (81%) | 285 d | 0 | 3 (12%) |
| 102 small PCR laboratories | 45 | 5 (11%) | 8 (18%) | 13 (29%) | 281 d | 0 | 31 (69%) |
| social care (call 101) | 349 | 32 (9%) | 39 (11%) | 40 (11%) | 98.5 d | 5 | 306 (88%) |
| emergency services (police, fire, ambulance) | 77 | 18 | 21 | 24 (31%) | about 135 d | 1 | 52 (68%) |

By buyer type (health, 540 d): state hospitals 53 of 59 (90%); joint-stock hospital companies 68 of 93 (73%); regional hospitals 29 of 41 (71%); state offices (hygiene stations) 2 of 11 (18%).
By region (health, 540 d): Plzeň 14 of 15, Ústí 13 of 14, Hradec Králové 10 of 11, Prague 26 of 32, South Moravia 20 of 25, Moravia-Silesia 17 of 21, Olomouc 10 of 13, Vysočina 9 of 14, Central Bohemia 11 of 18, Pardubice 6 of 10, Liberec 6 of 10, Zlín 5 of 8, South Bohemia 8 of 14, Karlovy Vary 4 of 5.
By year of signal: 2021 (111 numbers) 97 hits (87%); 2022 (101 numbers) 62 hits (61%), pulled down by call 102.

What the tenders are (1,490 distinct TED calls quote a health number; median 8 calls per project, most 50):
- CPV: 331 medical equipment 1,170; 384 measuring 89; 380 laboratory 57; other 174.
- Device words in title or lots (a call can count twice): laboratory 177, patient monitors 142, X-ray 127, ultrasound 115, ventilators and anaesthesia 106, beds 101, operating room 98, endoscopy 97, CT 58, sterilisation 50, defibrillators 42, MRI 35, surgical robot 31, angiography 23, SPECT 12, PET 7, linear accelerator 1.

### Projects with no TED tender

- Health: 47 of 212 (22%) never have a TED call quoting the number. By call: 102: 31; 98: 11; 100: 3; 99: 2.
- 28 of the 47 are projects under CZK 6.5 m (almost all call 102). These are below the EU threshold for supplies, so they are in the national bulletin (Věstník veřejných zakázek) or, under CZK 2 m per contract, only on the buyer's own profile.
- 15 of the 47 are large projects (CZK 35 m to 500 m) at hospitals that do tender on TED. Example (one case): a Prague teaching hospital published 211 medical or laboratory calls from Jun 2021 to Dec 2023; 94 of them say REACT-EU in the text; only 3 carry a registration number. These hospitals name the fund but do not print the number. So "no number on TED" is not the same as "below threshold".
- 9 of the 47 buyers have no medical call on TED at all (regional hygiene stations).
- Hit rate by project size: CZK 6.5 m and more: 148 of 171 (87%). Under CZK 6.5 m: 11 of 40 (28%). Size is printed on the list, so a supplier can filter on it in advance.
- Social care: 306 of 349 (88%) never on TED. Emergency services: 52 of 77 (68%).
- Can the national bulletin be fetched for a sample? Partly. The open API https://api.vvz.nipez.cz/api/submissions/search answers without login and reaches back to 2012 (checked: oldest record 15 Nov 2012). It lists forms with title, buyer name, buyer company number and date. In a 10-minute probe (7 queries) it ignored every buyer and title filter we tried and returned the same newest records, so a 2022-2023 sample needs paging through the whole period (thousands of requests) or a known form number. The bulk open data (isvz.nipez.cz/opendata) starts Feb 2024, after these purchases. Not done: no national notice was fetched for a REACT-EU project.

### Signal B: project name or summary names a device -> the hospital's tender naming that device

Join: same hospital (company number) + device word in the tender (CPV 33 or 38). No identifier. Window 365 days.
104 project x device pairs from 91 of the 212 health projects; the other 121 have generic names ("modernisation of equipment").

| Bench file | Card verdict | Signals | Hit inside 365 d | Baseline random days | Lift | Baseline matched orgs | Lift | Median lead |
|---|---|---|---|---|---|---|---|---|
| w4-device-lists-cz-react-eu-health-device (12 device types) | PARTIAL | 104 | 84 (81%) | 62% | 1.29 (1.08 to 1.54) | 36% | 2.25 (1.71 to 2.96) | 113.5 d |
| w4-device-lists-cz-react-eu-health-heavy-device (8 large device types) | PARTIAL | 20 | 17 (85%) | 47% | 1.75 (1.07 to 2.85) | 25% | 3.18 (1.51 to 6.69) | 203 d |

- The 12-type file fails the random-day lift: hospitals tender "laboratory" and "operating room" items all year (46% had such a call in the year before the signal too).
- The large-device file beats both baselines on the point estimate, but it has 20 signals (need 30) and the lower end of the lift interval is 1.07 (need 1.2). Not enough signals; not dead.
- Knob: 12 types: 180 d 57 (55%), 365 d 84 (81%), 730 d 94 (90%). Large devices: 180 d 8 (40%), 365 d 17 (85%), 730 d 19 (95%).
- Our own join finds 79 hits where the card finds 84 (and 16 where the card finds 17 for large devices): the card reads the full notice, our scan file keeps the first 3,000 characters of the lots and 2,500 of the description. The splits below use our own join.
- By device (own count, 365 d): CT 2 of 2; MRI 4 of 4; PET 3 of 5; linear accelerator 1 of 1; angiography 1 of 1; X-ray 4 of 4; SPECT 0 of 1; surgical robot 1 of 2; endoscopy 1 of 1; operating room 16 of 19; laboratory 46 of 64.
- By call (own count, 365 d): 98: 31 of 38; 99: 11 of 14; 100: 13 of 18; 102: 24 of 34. Device in the project name: 51 of 65; only in the summary: 28 of 39.
- Call 98 projects named in the 13 May 2021 application list get that date here, months before the number is public. That is the one place this rule sees further ahead than signal A.

### Worked cases

1. Signal A, hit (bundle w4-device-lists-cz-react-eu-health-c99-c100-regno/W4DL-CZ-0337). One case.
   - What we saw: 2 Aug 2021, the IROP call 99 list of registered applications prints "CZ.06.6.127/0.0/0.0/21_122/0016668, Pořízení ozařovače pro radioterapii řízenou obrazem magnetické rezonance, Ústřední vojenská nemocnice - Vojenská fakultní nemocnice Praha, 70 000 000" (an MR-guided radiotherapy unit, grant asked CZK 70 m).
     https://irop.gov.cz/getmedia/4a982143-d353-411f-8c07-e567df0a4e90/99-vyzva_REACT-EU_30-07-2021_reg-zadosti.pdf.aspx
   - What we predicted: a TED call for tenders by that hospital quoting the number before 24 Jan 2023.
   - What happened: 27 Apr 2022, 268 days later, TED 220402-2022 "Radiotherapy devices and supplies", which prints "Identification of the project: CZ.06.6.127/0.0/0.0/21_122/0016668". It is the project's only call.
     https://ted.europa.eu/en/notice/-/detail/220402-2022
2. Signal A, hit (bundle .../health-c99-c100-regno/W4DL-CZ-0323). One case.
   - What we saw: 2 Aug 2021, same list: "CZ.06.6.127/0.0/0.0/21_122/0016655, Rozvoj a zvýšení odolnosti onkologické péče v Nemocnici AGEL Nový Jičín a.s., 105 000 000" (oncology care at a private-group hospital).
   - What we predicted: a TED call by that hospital quoting the number before 24 Jan 2023.
   - What happened: 29 Nov 2021, 119 days later, TED 607887-2021 "PET/CT vč. následného servisu" (PET/CT with service), printing the number. https://ted.europa.eu/en/notice/-/detail/607887-2021
3. Signal B, hit (bundle w4-device-lists-cz-react-eu-health-heavy-device/W4DL-CZ-0103). One case.
   - What we saw: 13 May 2021, the IROP call 98 list of submitted applications (names only): "Nemocnice Vyškov - Magnetická rezonance a stavební úpravy křídla D3, Nemocnice Vyškov, příspěvková organizace, EFRR 150000000".
     https://irop.gov.cz/getmedia/e9d87adb-b19d-44b6-a169-4bbeb09d9f69/11-5-2021-REACT_98vyzva_podane_s-casy.xlsx.aspx?ext=.xlsx
   - What we predicted: the hospital's own TED call naming an MRI scanner before 13 May 2022.
   - What happened: 25 Feb 2022, 288 days later, TED 100988-2022 "MAGNETICKÁ REZONANCE". The notice also prints the project number CZ.06.6.127/0.0/0.0/21_121/0016266, so it is the same purchase. https://ted.europa.eu/en/notice/-/detail/100988-2022
4. Signal A, miss (bundle .../health-c99-c100-regno/W4DL-CZ-0335). One case.
   - What we saw: 2 Aug 2021, same call 99 list: "CZ.06.6.127/0.0/0.0/21_122/0016658, ÚHKT - rozvoj vysoce specializované péče o hematoonkologické pacienty, Ústav hematologie a krevní transfuze Praha, 105 000 000".
   - What happened: no TED call ever quotes the number. The institute published 197 medical or laboratory calls on TED 2021-2026 and the project was completed, so it bought without printing the number.
5. Signal B, a wrong match the rule counts as a hit (bundle .../health-heavy-device/W4DL-CZ-0107). One case.
   - The 13 May 2021 list names "Pořízení přístroje MR 3T" at the military teaching hospital. The rule matched TED 220402-2022 of 27 Apr 2022, which is the MR-guided radiotherapy unit of case 1, another project. Same hospital, same words "magnetic resonance", different purchase. This is why device pairs enter pairs.csv only when the notice also prints the project number.

### What a supplier does with it

- On the day a registered-application list appears, load every line: hospital, project name, grant asked, number. For calls like 99 and 100 (projects of CZK 20 m and more) expect the hospital's TED calls quoting the number from month 4 to month 18; half come after 9 months.
- One project means about 8 separate TED calls, mostly CPV 331. Watch TED for the number; each new notice with it is the next lot of the same budget.
- The project name often says the device (PET/CT, MR-guided radiotherapy, PET/MR, laboratory analysers). Where it does, the sales team knows the device 4 to 10 months before the call.
- Skip projects under about CZK 6.5 m and state hygiene stations: they do not reach TED.
- The same lists exist for the 2021-2027 programme (IROP specific objective 4.3) and the recovery plan (component 6.2 oncology). Not scored here.

### What to tune

- Window: 180 d catches 25% (calls 99+100) to 39% (all health); 540 d catches 75% to 87%; 730 d adds 2 to 4 points.
- Project size from the list: at CZK 6.5 m and more the hit rate is 87%; under it 28%.
- Source: the per-call registered-application list gives 0 numbers already tendered. The monthly list alone gives 10% (health) and is 2 to 6 months later.

### Who else can already see it

- Both lists are public files on government sites. The applicant hospital knows its own number from the day it applies.
- Earlier lanes scored the monthly list for every Czech programme (cards cz-eu-fund-operations-all: hit 2.0%, 216 of 830 numbers already tendered; cz-eu-fund-operations-health-research: hit 17%, 50 of 225 already tendered). Both PARTIAL. What is new here: the per-call application list moves the signal ahead of the tenders, and health-only raises the hit rate to 75% to 87%.
- Viran's dataset: the cards count 57 (calls 99+100) to 92 (all) Czech tenders in scope inside Viran's dataset, 0 of them caught by this signal.

### What died or stayed partial, and why

- Device rule on common device words (laboratory, operating room): PARTIAL, lift 1.29. Hospitals buy these all the time.
- All REACT-EU projects together: PARTIAL, 35%. Social-care and emergency projects are small or bought through other buyers (the region, the ministry); 88% of social projects never reach TED.
- Call 102 (small PCR laboratories): 29% inside 540 d. Below the EU threshold.
- Call 98 by number: the number is public only after the grant decision; 17 of 101 call 98 numbers seen in a call were tendered before that.

### Something that contradicts an earlier claim

- The sister lane's card w4-asset-age-cz-react-eu-hospital-list says 19% (21 of 113) of call 98 applicants published a TED call "naming REACT-EU or the project number" within 365 days. Counted by the number itself, 95 of 112 call 98 projects (85%) have a TED call quoting it within 365 days of the monthly list. The number sits in the notice's EU-funds field, which a search of title and description misses.
- The brief's description of calls 98, 99 and 100 does not match the lists (see top).

### Evidence bundles and pairs

- 120 bundles under /bulk3/runs/prompthack-viran/evidence/, all pass validate.py (44 + 39 + 19 + 18 valid, 0 invalid).
  - w4-device-lists-cz-react-eu-health-c99-c100-regno (PROVEN): 32 hits + 7 misses (all 7 misses of the file). Cases W4DL-CZ-0301 to 0339.
  - w4-device-lists-cz-react-eu-health-regno (PARTIAL): 32 hits + 12 misses over calls 98, 99, 100, 102. Cases W4DL-CZ-0001 to 0044.
  - w4-device-lists-cz-react-eu-health-heavy-device (PARTIAL): 15 hits + all 3 misses. Cases W4DL-CZ-0101 to 0118. The card counts 17 hits, our own join 16; for 1 of the 16 the device word could not be read in the TED PDF.
  - w4-device-lists-cz-react-eu-health-device (PARTIAL): 13 hits + 6 misses from the pairs that are not large devices. Cases W4DL-CZ-0201 to 0219.
  - No own bundles for the all-REACT-EU file and the three-call file (their health cases are the ones above) or for the 2021-2027 slice (see below).
- Signal file in a bundle: the IROP list PDF or Excel exactly as fetched (calls 99, 100, 102 and the call 98 application list). For numbers first public in the monthly list, signal.html is a cut we made: the project's row with its header rows; the full 25 MB file is at the signal URL and its SHA-256 is in the bundle note.
- pairs.csv: 55 strict rows (signal public before the tender, the notice prints the project number, both ends fetched today). 32 from calls 99+100, 16 from the full health file (mostly calls 98 and 102), 7 device pairs whose notice also prints the number. By call: 99: 22, 100: 15, 98: 13, 102: 5. Median lead 249 days, shortest 10. 49 are medical or laboratory items, 6 are other CPV (software, audiovisual and nurse-call equipment, electrical and building work, design) of the same projects.
  Left out of pairs.csv: 28 misses; 15 rows that repeat a project and tender already listed; 7 where the number was already in an earlier TED call; 15 device pairs whose notice does not print the number.

### Extension: the 2021-2027 programme (IROP specific objective 4.3, health)

- Bench file w4-device-lists-cz-irop21-so43-health-regno. Card verdict: **PARTIAL**.
- Events: the 193 health numbers (CZ.06.04.03/...) of the code lane's complete cohort cz-eu-fund-operations-all, dated by that lane (first monthly list of operations 2021-2027). Nothing re-fetched.
- 83 can be scored. 12 hits inside 540 d (14%, interval 8.5% to 24%). 4 of 33 numbers were already in a call before the signal. Median lead 184 d. Before 2024: 8 of 41 (20%); after: 4 of 42 (9.5%). 19 numbers appear only in award notices.
- Knob: 180 d 12 of 153 (7.8%); 540 d 12 of 83 (14%); 730 d 11 of 66 (17%).
- Why weaker than REACT-EU: these calls fund follow-up and long-term care with smaller purchases, and only the monthly list was used. Whether the 2021-2027 call pages also publish registered-application lists was not checked.
- National Recovery Plan component 6.2 (oncology): not done. The list-of-operations cohort has no recovery-plan numbers.
- No bundles of our own for this file; the code lane's bundle set cz-eu-fund-operations-all holds such cases.

### Not finished

- No earlier public list with call 98 registration numbers was found; the full health file therefore stays PARTIAL on one check (17 of 165).
- No national-bulletin notice was fetched for the 47 health projects without a TED call.
- Licence terms of the two sites were not checked.


### Hand check of the PROVEN card (calls 99 and 100), by the lane lead, 22:20 UTC

- Hits read: 20 of 48 (random, seed fixed). All 20 are the beneficiary's own call for equipment of the listed project: 18 with a device or laboratory CPV (33, 38), 1 radiotherapy equipment under CPV 31, 1 software for the genetics laboratory. No name joins: in 48 of 48 hits the TED buyer's registration number equals the beneficiary's, and the project number is in the notice.
- Number checked in the notice text itself: all 32 hit bundles hold the full registration number in the TED PDF text and in the list (8 of them with a line break inside the number).
- Check (a), early rows lowering the random-day baseline: does not apply. The verdict of an identifier card does not use that baseline (it is 100% here, lift 1.00).
- Check (b), first sighting: applies in a weak form. The placebo (0 of 50 numbers in a call before the list) has little room to fail, because a number exists only from the day of the application, weeks before the list of 30 Jul and 2 Aug 2021. Call 98 shows the placebo can fail when the gap is longer (17 of 165).
- The card is a subset chosen after seeing that call 102 projects are too small for TED (said above). With all four health calls the card is PARTIAL.
- Verdict kept: PROVEN for calls 99 and 100 as "a registered application number is followed by the hospital's own TED call quoting it" (48 of 55, median 269.5 days). It is not evidence that the list beats a baseline; no baseline exists for a number that belongs to one project.

## Central purchasing bodies: a public funding document names a device type -> the central body buys it for everyone

Lane w4-device-lists, part cpb. Written 2026-11-28 21:54 UTC. Numbers under "card" come from the bench card. Numbers under "own join" come from our scan files and are measured the same way but by our script.

### The short answer
- We read the annex of all 27 recovery-plan decisions and two Portuguese equipment lists. 9 countries name a device type that a national body can buy. That gives 52 rows (country, programme, device type). 16 countries name no device type and are dropped. 2 more (Malta, Cyprus) name only a purchase for one site.
- Within 365 days the central body called for tenders in 17 of 52 (33%). Within 540 days: 22 of 52 (42%). Within 3 years (only rows old enough): 32 of 38 (84%).
- The 365-day rule is true for Spain (9 of 9) and half true for Italy (6 of 10; 10 of 10 by day 517). Everywhere else the central call came, but 2 to 4 years after the plan was public.
- So the rule "funding list -> central call within a year" is a Spain and Italy fact, not a European one. The wider fact is: "if the plan names the device and a central route, the central call comes; plan on 1 to 3 years".
- This is N cases, measured. Two countries carry almost all hits inside a year. Rows of one country share one plan date and are not independent.

### Signal 1: central call within 365 days

- Id: w4-device-lists-cpb-funding-list-central-call
- Rule: If a public national funding document names a device type to be bought, expect the central purchasing body's call for tenders on TED naming that device type within 365 days.
- **Verdict (card): PARTIAL.** fails: beats the same organisations on random days (lift 1.56 (95% interval 0.82 to 2.98) over a baseline of 21%; need 1.5 with the lower end above 1.2) fails: holds after the cut date (cut 2022-01-01: before 45% (15 of 33), after 11% (2 of 19))
- Signals issued: 52 in the file, 52 scoreable. Hits inside the window: 17 of 52 (33%, 95% interval 22% to 46%).
- Baseline 1, same organisations on random days: 20.6%. Lift 1.56 (95% interval 0.82 to 2.98).
- Baseline 2, matched organisations without the signal: 2.7% (45 control organisations). Lift 9.21 (95% interval 2.17 to 39.18).
- Same organisations, same length of time just before the signal: 0.0%.
- Median lead: 167.0 days (middle half 146.0 to 307.0; n=17).
- Real tenders in scope (these central bodies, CPV 33 and 34): 1028; caught 17 (1.7%).
- Out of time, cut 2022-01-01: before 15 of 33, after 2 of 19. Does not hold.
- Knob (how long we wait for the central call):

| Setting | Days | Came true | Lift over random days | Lift over matched organisations |
|---|---|---|---|---|
| cautious | 180 | 12 of 52 (23%) | 2.02 | 7.35 |
| balanced | 365 | 17 of 52 (33%) | 1.56 | 9.21 |
| wide | 540 | 22 of 52 (42%) | 1.57 | 9.0 |

- Checks failed on the card: beats the same organisations on random days (lift 1.56 (95% interval 0.82 to 2.98) over a baseline of 21%; need 1.5 with the lower end above 1.2); holds after the cut date (cut 2022-01-01: before 45% (15 of 33), after 11% (2 of 19))
- Own join for comparison (scan CSVs, same regexes): 17 of 52 (33%).
- By country (own join, hits/scoreable): Portugal 1/16; Italy 6/10; Spain 9/9; Bulgaria 1/5; Croatia 0/5; Romania 0/4; Estonia 0/1; Greece 0/1; Slovakia 0/1.
- By device group: imaging 12/25; medical vehicles 1/9; radiotherapy 3/8; equipment package for a care area 0/7; surgical robots 1/2; other 0/1.
- By year the list was public: 2021 15/33; 2025 1/8; 2024 0/6; 2022 1/5.

### Signal 2: the same rows, three-year window

- Id: w4-device-lists-cpb-funding-list-central-call-3y
- Rule: If a public national funding document names a device type to be bought, expect the central purchasing body's call for tenders on TED naming that device type within 1095 days.
- **Verdict (card): PARTIAL.** fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))
- Signals issued: 52 in the file, 38 scoreable. Hits inside the window: 32 of 38 (84%, 95% interval 70% to 93%).
- Baseline 1, same organisations on random days: -. Lift not computed.
- Baseline 2, matched organisations without the signal: 12.1% (45 control organisations). Lift 6.37 (95% interval 2.8 to 14.49).
- Same organisations, same length of time just before the signal: -.
- Median lead: 409.0 days (middle half 169.2 to 746.0; n=32).
- Real tenders in scope (these central bodies, CPV 33 and 34): 1028; caught 46 (4.5%).
- Out of time, cut 2021-07-08: before 27 of 28, after 5 of 10. Holds.
- Knob (how long we wait for the central call):

| Setting | Days | Came true | Lift over random days | Lift over matched organisations |
|---|---|---|---|---|
| cautious | 730 | 24 of 44 (55%) | 1.35 | 7.0 |
| balanced | 1095 | 32 of 38 (84%) | None | 6.37 |
| wide | 1460 | 33 of 38 (87%) | None | 5.49 |

- Checks failed on the card: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))
- Own join for comparison (scan CSVs, same regexes): 32 of 38 (84%).
- By country (own join, hits/scoreable): Italy 10/10; Spain 9/9; Bulgaria 4/5; Croatia 5/5; Romania 1/4; Portugal 2/2; Estonia 0/1; Greece 1/1; Slovakia 0/1.
- By device group: imaging 16/16; medical vehicles 6/9; equipment package for a care area 4/7; radiotherapy 6/6.
- By year the list was public: 2021 28/33; 2022 4/5.
- 14 Portuguese list rows of 2024 and 2025 are too young for a three-year window and are not scored here.

### Where the signal is public
- The annex of the Commission proposal for a Council implementing decision approving each recovery and resilience plan. One document per country, 2021 to 2022, in English. It lists every investment, what will be bought, how many and the target quarter.
- Page: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:52021PC0344 (Italy; other CELEX numbers in data/annex_index.csv).
- Machine route, no key: GET http://publications.europa.eu/resource/celex/<CELEX> with "Accept: text/html". The answer lists the files; the annex is DOC_3. EUR-Lex itself blocked our script after 8 pages; the Publications Office route gave all 27 annexes in 2 minutes.
- Date: HTTP Last-Modified of the annex file. It equals the date printed on the proposal. Italy 22 Jun 2021, Spain 16 Jun 2021, Croatia 8 Jul 2021, Romania 27 Sep 2021, Bulgaria 7 Apr 2022.
- The national plans were sent to the Commission before these dates and some were on national sites earlier. We did not date those versions. So the leads here are, if anything, on the short side.
- Licence: EU legal documents, free reuse with source named (Commission Decision 2011/833/EU).
- Portugal, second source: two invitation notices of the health ministry agency ACSS for recovery investment RE-C01-i10 (annex II lists device type, hospital entity, quantity, money). PDF on acss.min-saude.pt and recuperarportugal.gov.pt; no licence stated. List 1 is dated 12 Feb 2024; the first proof it was public is the Internet Archive capture of 15 Jul 2024, so that is the signal date. List 2: 19 May 2025 (Last-Modified).

### Timeline, one row per country, programme and device type

Lead = days from the funding document to the first call of the central body. Award = first result notice of the same procedure; with * = older notice without a procedure number, so the first result notice of the same body with the same device words after the call (check before quoting). "Plan." = a planning notice of the central body between the funding document and the call (prior information or market consultation).

| # | Country | Programme | Device type named | Central body | List public | Plan. notice | Call | Lead (days) | Award | In 365 d |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Italy | PNRR M6C2 1.1.2 | 340 CT scanners with 128 slices | Consip S.p.A. | 2021-06-22 | 2022-08-02 | 2022-09-30 [532287-2022](https://ted.europa.eu/en/notice/-/detail/532287-2022) | 465 | 2023-06-30 [392068-2023](https://ted.europa.eu/en/notice/-/detail/392068-2023)* | miss |
| 2 | Italy | PNRR M6C2 1.1.2 | 190 MRI scanners at 1.5 T | Consip S.p.A. | 2021-06-22 | 2022-08-02 | 2022-09-30 [532287-2022](https://ted.europa.eu/en/notice/-/detail/532287-2022) | 465 | 2023-06-30 [392068-2023](https://ted.europa.eu/en/notice/-/detail/392068-2023)* | miss |
| 3 | Italy | PNRR M6C2 1.1.2 | 81 linear accelerators | Consip S.p.A. | 2021-06-22 | 2022-05-03 | 2022-06-10 [310370-2022](https://ted.europa.eu/en/notice/-/detail/310370-2022) | 353 | 2023-01-17 [31875-2023](https://ted.europa.eu/en/notice/-/detail/31875-2023)* | hit |
| 4 | Italy | PNRR M6C2 1.1.2 | 937 fixed X-ray systems | Consip S.p.A. | 2021-06-22 | 2022-04-08 | 2022-05-04 [235324-2022](https://ted.europa.eu/en/notice/-/detail/235324-2022) | 316 | 2023-01-09 [12219-2023](https://ted.europa.eu/en/notice/-/detail/12219-2023)* | hit |
| 5 | Italy | PNRR M6C2 1.1.2 | 193 angiography systems | Consip S.p.A. | 2021-06-22 | 2022-10-21 | 2022-11-21 [645880-2022](https://ted.europa.eu/en/notice/-/detail/645880-2022) | 517 | 2023-07-14 [425733-2023](https://ted.europa.eu/en/notice/-/detail/425733-2023)* | miss |
| 6 | Italy | PNRR M6C2 1.1.2 | 82 gamma cameras | Consip S.p.A. | 2021-06-22 | 2022-05-04 | 2022-06-10 [310818-2022](https://ted.europa.eu/en/notice/-/detail/310818-2022) | 353 | 2022-11-25 [654767-2022](https://ted.europa.eu/en/notice/-/detail/654767-2022)* | hit |
| 7 | Italy | PNRR M6C2 1.1.2 | 53 gamma camera/CT systems | Consip S.p.A. | 2021-06-22 | 2022-05-04 | 2022-06-10 [310818-2022](https://ted.europa.eu/en/notice/-/detail/310818-2022) | 353 | 2022-11-25 [654767-2022](https://ted.europa.eu/en/notice/-/detail/654767-2022)* | hit |
| 8 | Italy | PNRR M6C2 1.1.2 | 34 PET/CT scanners | Consip S.p.A. | 2021-06-22 | 2022-04-01 | 2022-04-25 [214638-2022](https://ted.europa.eu/en/notice/-/detail/214638-2022) | 307 | 2022-11-11 [623006-2022](https://ted.europa.eu/en/notice/-/detail/623006-2022)* | hit |
| 9 | Italy | PNRR M6C2 1.1.2 | 295 mammography units | Consip S.p.A. | 2021-06-22 | 2022-09-02 | 2022-10-07 [546898-2022](https://ted.europa.eu/en/notice/-/detail/546898-2022) | 472 | 2023-05-12 [280840-2023](https://ted.europa.eu/en/notice/-/detail/280840-2023)* | miss |
| 10 | Italy | PNRR M6C2 1.1.2 | 928 ultrasound scanners | Consip S.p.A. | 2021-06-22 | - | 2021-12-06 [621161-2021](https://ted.europa.eu/en/notice/-/detail/621161-2021) | 167 | 2022-10-10 [552752-2022](https://ted.europa.eu/en/notice/-/detail/552752-2022)* | hit |
| 11 | Spain | PRTR C18.I1 (Plan INVEAT) | linear accelerators | Instituto Nacional de Gestión Sanitaria (INGESA) | 2021-06-16 | - | 2021-10-22 [535640-2021](https://ted.europa.eu/en/notice/-/detail/535640-2021) | 128 | 2022-02-08 [68436-2022](https://ted.europa.eu/en/notice/-/detail/68436-2022)* | hit |
| 12 | Spain | PRTR C18.I1 (Plan INVEAT) | computerised axial tomography (CAT), including planning | Instituto Nacional de Gestión Sanitaria (INGESA) | 2021-06-16 | - | 2021-11-16 [584454-2021](https://ted.europa.eu/en/notice/-/detail/584454-2021) | 153 | 2022-03-18 [141900-2022](https://ted.europa.eu/en/notice/-/detail/141900-2022)* | hit |
| 13 | Spain | PRTR C18.I1 (Plan INVEAT) | magnetic resonance | Instituto Nacional de Gestión Sanitaria (INGESA) | 2021-06-16 | - | 2021-12-03 [616067-2021](https://ted.europa.eu/en/notice/-/detail/616067-2021) | 170 | 2022-03-14 [132464-2022](https://ted.europa.eu/en/notice/-/detail/132464-2022)* | hit |
| 14 | Spain | PRTR C18.I1 (Plan INVEAT) | PET and PET-CAT | Instituto Nacional de Gestión Sanitaria (INGESA) | 2021-06-16 | - | 2021-12-06 [621090-2021](https://ted.europa.eu/en/notice/-/detail/621090-2021) | 173 | 2022-03-04 [115031-2022](https://ted.europa.eu/en/notice/-/detail/115031-2022)* | hit |
| 15 | Spain | PRTR C18.I1 (Plan INVEAT) | gamma chamber | Instituto Nacional de Gestión Sanitaria (INGESA) | 2021-06-16 | - | 2021-12-03 [616202-2021](https://ted.europa.eu/en/notice/-/detail/616202-2021) | 170 | 2022-03-02 [111165-2022](https://ted.europa.eu/en/notice/-/detail/111165-2022)* | hit |
| 16 | Spain | PRTR C18.I1 (Plan INVEAT) | digital brachytherapy equipment | Instituto Nacional de Gestión Sanitaria (INGESA) | 2021-06-16 | - | 2021-11-22 [594421-2021](https://ted.europa.eu/en/notice/-/detail/594421-2021) | 159 | 2022-03-09 [124229-2022](https://ted.europa.eu/en/notice/-/detail/124229-2022)* | hit |
| 17 | Spain | PRTR C18.I1 (Plan INVEAT) | vascular angiography | Instituto Nacional de Gestión Sanitaria (INGESA) | 2021-06-16 | - | 2021-11-08 [567774-2021](https://ted.europa.eu/en/notice/-/detail/567774-2021) | 145 | 2022-03-08 [122004-2022](https://ted.europa.eu/en/notice/-/detail/122004-2022)* | hit |
| 18 | Spain | PRTR C18.I1 (Plan INVEAT) | neuroradiological angiography | Instituto Nacional de Gestión Sanitaria (INGESA) | 2021-06-16 | - | 2021-11-08 [567774-2021](https://ted.europa.eu/en/notice/-/detail/567774-2021) | 145 | 2022-03-08 [122004-2022](https://ted.europa.eu/en/notice/-/detail/122004-2022)* | hit |
| 19 | Spain | PRTR C18.I1 (Plan INVEAT) | hemodynamic rooms | Instituto Nacional de Gestión Sanitaria (INGESA) | 2021-06-16 | - | 2021-11-09 [570517-2021](https://ted.europa.eu/en/notice/-/detail/570517-2021) | 146 | 2022-03-08 [121868-2022](https://ted.europa.eu/en/notice/-/detail/121868-2022)* | hit |
| 20 | Croatia | NPOO C5.1 R2-I1 | 23 VMAT and 3 SBRT linear accelerators | Ministarstvo zdravstva | 2021-07-08 | - | 2023-07-07 [411913-2023](https://ted.europa.eu/en/notice/-/detail/411913-2023) | 729 | 2024-02-02 [70108-2024](https://ted.europa.eu/en/notice/-/detail/70108-2024)* | miss |
| 21 | Croatia | NPOO C5.1 R2-I1 | 5 HDR brachytherapy units | Ministarstvo zdravstva | 2021-07-08 | - | 2023-08-11 [486589-2023](https://ted.europa.eu/en/notice/-/detail/486589-2023) | 764 | 2023-12-29 [794007-2023](https://ted.europa.eu/en/notice/-/detail/794007-2023)* | miss |
| 22 | Croatia | NPOO C5.1 R2-I1 | 6 CT simulators | Ministarstvo zdravstva | 2021-07-08 | - | 2023-07-07 [411913-2023](https://ted.europa.eu/en/notice/-/detail/411913-2023) | 729 | 2024-02-02 [70108-2024](https://ted.europa.eu/en/notice/-/detail/70108-2024)* | miss |
| 23 | Croatia | NPOO C5.1 R1-I1 | 4 mobile pharmacies (caravans) and 4 pharmacy boats | Ministarstvo zdravstva | 2021-07-08 | - | 2023-07-24 [449167-2023](https://ted.europa.eu/en/notice/-/detail/449167-2023) | 746 | 2024-02-26 [116315-2024](https://ted.europa.eu/en/notice/-/detail/116315-2024)* | miss |
| 24 | Croatia | NPOO C5.1 R1-I2 | mobile primary-care outpatient units | Ministarstvo zdravstva | 2021-07-08 | - | 2023-07-24 [447593-2023](https://ted.europa.eu/en/notice/-/detail/447593-2023) | 746 | 2024-03-21 [170256-2024](https://ted.europa.eu/en/notice/-/detail/170256-2024)* | miss |
| 25 | Bulgaria | NPVU C12.I4 | air ambulance helicopters | Министерство на здравеопазването | 2022-04-07 | - | 2022-07-19 [391406-2022](https://ted.europa.eu/en/notice/-/detail/391406-2022) | 103 | 2022-12-12 [690564-2022](https://ted.europa.eu/en/notice/-/detail/690564-2022)* | hit |
| 26 | Bulgaria | NPVU C12.I1 | equipment for oncological diagnosis and treatment | Министерство на здравеопазването | 2022-04-07 | - | 2024-09-04 [529885-2024](https://ted.europa.eu/en/notice/-/detail/529885-2024) | 881 | 2025-04-01 [207501-2025](https://ted.europa.eu/en/notice/-/detail/207501-2025) | miss |
| 27 | Bulgaria | NPVU C12.I1 | equipment for paediatric care | Министерство на здравеопазването | 2022-04-07 | - | 2024-12-09 [749247-2024](https://ted.europa.eu/en/notice/-/detail/749247-2024) | 977 | 2025-08-12 [528486-2025](https://ted.europa.eu/en/notice/-/detail/528486-2025) | miss |
| 28 | Bulgaria | NPVU C12.I2 | equipment for centres of interventional diagnosis and endovascular treatment | Министерство на здравеопазването | 2022-04-07 | - | 2024-08-09 [481389-2024](https://ted.europa.eu/en/notice/-/detail/481389-2024) | 855 | 2024-10-29 [658364-2024](https://ted.europa.eu/en/notice/-/detail/658364-2024) | miss |
| 29 | Bulgaria | NPVU C12.I3 | equipment for psychiatric care | Министерство на здравеопазването | 2022-04-07 | - | 2025-12-11 [821796-2025](https://ted.europa.eu/en/notice/-/detail/821796-2025) | 1344 | 2026-02-24 [128238-2026](https://ted.europa.eu/en/notice/-/detail/128238-2026) | miss |
| 30 | Romania | PNRR C12 I1.1 | medical equipment for at least 3,000 family-doctor practices | Oficiul Național pentru Achiziții Centralizate | 2021-09-27 | - | 2024-09-04 [530340-2024](https://ted.europa.eu/en/notice/-/detail/530340-2024) | 1073 | 2025-01-17 [35977-2025](https://ted.europa.eu/en/notice/-/detail/35977-2025) | miss |
| 31 | Romania | PNRR C12 I1.2 | 10 medical caravans (mobile screening units) | Oficiul Național pentru Achiziții Centralizate | 2021-09-27 | - | none | - | - | miss |
| 32 | Romania | PNRR C12 I1.5 | ultrasound scanners and point-of-care analysers for 119 family planning practices | Oficiul Național pentru Achiziții Centralizate | 2021-09-27 | - | 2026-03-16 [180355-2026](https://ted.europa.eu/en/notice/-/detail/180355-2026) | 1631 | 2026-07-28 [520532-2026](https://ted.europa.eu/en/notice/-/detail/520532-2026) | miss |
| 33 | Romania | PNRR C12 I2.2 | equipment and ambulances for new-born intensive care units | Oficiul Național pentru Achiziții Centralizate | 2021-09-27 | - | 2026-02-10 [93338-2026](https://ted.europa.eu/en/notice/-/detail/93338-2026) | 1597 | 2026-07-13 [479834-2026](https://ted.europa.eu/en/notice/-/detail/479834-2026) | miss |
| 34 | Portugal | PRR RE-C01-i01 | 770 electric vehicles for home care by health centres | SPMS | 2021-06-16 | 2022-10-31 | 2023-06-14 [352550-2023](https://ted.europa.eu/en/notice/-/detail/352550-2023) | 728 | 2023-12-19 [767974-2023](https://ted.europa.eu/en/notice/-/detail/767974-2023)* | miss |
| 35 | Portugal | PRR RE-C01-i01 | 34 mobile health units | SPMS | 2021-06-16 | 2022-10-31 | 2023-11-24 [714947-2023](https://ted.europa.eu/en/notice/-/detail/714947-2023) | 891 | 2025-09-25 [626065-2025](https://ted.europa.eu/en/notice/-/detail/626065-2025)* | miss |
| 36 | Slovakia | POO K11 I5 | 158 ambulances, 9 collective-transport and 30 rendez-vous vehicles | Ministerstvo zdravotníctva Slovenskej republiky | 2021-06-21 | 2023-01-20 | none | - | - | miss |
| 37 | Estonia | RRP 6.5 | 2 multifunctional medical helicopters | Politsei- ja Piirivalveamet | 2021-10-05 | - | none | - | - | miss |
| 38 | Greece | Greece 2.0 (civil protection) | 2 medium-size utility helicopters for medical use | Υπουργείο Κλιματικής Κρίσης και Πολιτικής Προστα | 2021-06-17 | - | 2023-09-29 [588431-2023](https://ted.europa.eu/en/notice/-/detail/588431-2023) | 834 | 2024-10-01 [587724-2024](https://ted.europa.eu/en/notice/-/detail/587724-2024)* | miss |
| 39 | Portugal | PRR RE-C01-i10 list 1 (notice of 12 Feb 2024) | 11 angiography systems for 9 hospital entities | SPMS | 2024-07-15 | - | none | - | - | miss |
| 40 | Portugal | PRR RE-C01-i10 list 1 (notice of 12 Feb 2024) | 21 CT scanners for 17 hospital entities | SPMS | 2024-07-15 | - | none | - | - | miss |
| 41 | Portugal | PRR RE-C01-i10 list 1 (notice of 12 Feb 2024) | 6 gamma cameras for 4 hospital entities | SPMS | 2024-07-15 | - | none | - | - | miss |
| 42 | Portugal | PRR RE-C01-i10 list 1 (notice of 12 Feb 2024) | 9 linear accelerators for 2 hospital entities | SPMS | 2024-07-15 | - | none | - | - | miss |
| 43 | Portugal | PRR RE-C01-i10 list 1 (notice of 12 Feb 2024) | 16 MRI scanners for 12 hospital entities | SPMS | 2024-07-15 | - | none | - | - | miss |
| 44 | Portugal | PRR RE-C01-i10 list 1 (notice of 12 Feb 2024) | 5 surgical robots for 5 hospital entities | SPMS | 2024-07-15 | - | 2025-10-13 [668999-2025](https://ted.europa.eu/en/notice/-/detail/668999-2025) | 455 | 2026-04-28 [291843-2026](https://ted.europa.eu/en/notice/-/detail/291843-2026) | miss |
| 45 | Portugal | PRR RE-C01-i10 list 2 (notice 3 of 16 May 2025) | 5 angiography systems for 5 hospital entities | SPMS | 2025-05-19 | - | none | - | - | miss |
| 46 | Portugal | PRR RE-C01-i10 list 2 (notice 3 of 16 May 2025) | 16 CT scanners for 11 hospital entities | SPMS | 2025-05-19 | - | none | - | - | miss |
| 47 | Portugal | PRR RE-C01-i10 list 2 (notice 3 of 16 May 2025) | 4 gamma cameras for 3 hospital entities | SPMS | 2025-05-19 | - | none | - | - | miss |
| 48 | Portugal | PRR RE-C01-i10 list 2 (notice 3 of 16 May 2025) | 1 hyperbaric chamber for 1 hospital entity | SPMS | 2025-05-19 | - | none | - | - | miss |
| 49 | Portugal | PRR RE-C01-i10 list 2 (notice 3 of 16 May 2025) | 5 linear accelerators for 4 hospital entities | SPMS | 2025-05-19 | - | none | - | - | miss |
| 50 | Portugal | PRR RE-C01-i10 list 2 (notice 3 of 16 May 2025) | 11 MRI scanners for 11 hospital entities | SPMS | 2025-05-19 | - | none | - | - | miss |
| 51 | Portugal | PRR RE-C01-i10 list 2 (notice 3 of 16 May 2025) | 6 PET scanners for 6 hospital entities | SPMS | 2025-05-19 | - | none | - | - | miss |
| 52 | Portugal | PRR RE-C01-i10 list 2 (notice 3 of 16 May 2025) | 25 surgical robots for 22 hospital entities | SPMS | 2025-05-19 | - | 2025-10-13 [668999-2025](https://ted.europa.eu/en/notice/-/detail/668999-2025) | 147 | 2026-04-28 [291843-2026](https://ted.europa.eu/en/notice/-/detail/291843-2026) | hit |

Median lead of all rows where a central call came (37 rows): 465 days. Spain 153, Italy 353, Croatia 746, Bulgaria 881.

### Who the winnable tender belongs to
- Italy, Consip S.p.A.: Consip framework agreement: the health bodies order from it; the winnable tender is the Consip call (lots by device type).
- Spain, Instituto Nacional de Gestión Sanitaria (INGESA): INGESA framework agreement for the regions that joined: they call off; regions outside it tender themselves (see asset-age lane, es_region_events.csv).
- Croatia, Ministarstvo zdravstva: joint purchase: the ministry is the buyer for all sites, so the winnable tender is the ministry call (hospital level not searched).
- Bulgaria, Министерство на здравеопазването: the ministry buys as central purchasing body for the hospitals, so the winnable tender is the ministry call (hospital level not searched).
- Romania, Oficiul Național pentru Achiziții Centralizate: ONAC framework agreement for the Ministry of Health; where no central call came, counties and hospitals tender themselves.
- Portugal, SPMS: SPMS buys centrally only for some types (vehicles, mobile units, surgical robots); for the other heavy devices each hospital entity tenders itself (asset-age lane: 80 of 112).
- Slovakia, Ministerstvo zdravotníctva Slovenskej republiky: no central call: the ministry ran a market consultation only; ambulance operators ran their own calls (for example TED 195819-2023).
- Estonia, Politsei- ja Piirivalveamet: the Police and Border Guard Board is named as buyer in the annex; no open call for the helicopters seen on TED.
- Greece, Υπουργείο Κλιματικής Κρίσης και Πολιτικής Προστασίας: the civil protection ministry is the only buyer.
- Where the central call came, the devices are ordered through the central contract. A supplier who waits for hospital tenders for these devices may see none. We did not search the hospital level here except Spain and Portugal (asset-age lane).

### Worked cases
- **Spain, linear accelerators.** Saw: 2021-06-16, annex of the plan decision names "linear accelerators" ([annex](http://publications.europa.eu/resource/cellar/4f067743-ceb8-11eb-ac72-01aa75ed71a1.0001.03/DOC_3)). Predicted: a call of Instituto Nacional de Gestión Sanitaria (INGESA) for this device type by 2022-06-16. Happened: call on 2021-10-22, 128 days later, [535640-2021](https://ted.europa.eu/en/notice/-/detail/535640-2021); first result notice 2022-02-08 [68436-2022](https://ted.europa.eu/en/notice/-/detail/68436-2022). Hit.
- **Italy, 34 PET/CT scanners.** Saw: 2021-06-22, annex of the plan decision names "34 PET/CT scanners" ([annex](http://publications.europa.eu/resource/cellar/a811c054-d372-11eb-895a-01aa75ed71a1.0001.03/DOC_3)). Predicted: a call of Consip S.p.A. for this device type by 2022-06-22. Happened: call on 2022-04-25, 307 days later, [214638-2022](https://ted.europa.eu/en/notice/-/detail/214638-2022); first result notice 2022-11-11 [623006-2022](https://ted.europa.eu/en/notice/-/detail/623006-2022). Hit. The same investment (1.1) has milestone M6C2-7, award of all public contracts by Q4 2022, described as "Publication of tendering procedures (Consip framework agreement)"; that sentence is worded for the hospital digitisation part, the device list sits in target M6C2-6 (3,100 devices working by Q4 2024).
- **Bulgaria, air ambulance helicopters.** Saw: 2022-04-07, annex of the plan decision names "air ambulance helicopters" ([annex](http://publications.europa.eu/resource/cellar/135367ac-b64e-11ec-b6f4-01aa75ed71a1.0001.03/DOC_3)). Predicted: a call of Министерство на здравеопазването for this device type by 2023-04-07. Happened: call on 2022-07-19, 103 days later, [391406-2022](https://ted.europa.eu/en/notice/-/detail/391406-2022); first result notice 2022-12-12 [690564-2022](https://ted.europa.eu/en/notice/-/detail/690564-2022). Hit. The notice names two money sources: an older project of the 2014 to 2020 operational programme (grant contract of 8 Oct 2020; 16.5 of the 135.6 million BGN estimate) and the national recovery plan. It says the recovery-plan money was not yet secured when the call opened, so that part of the purchase was conditional. So the helicopters were already a project before the annex, and the notice names the recovery plan as the source for the rest of the money. One case.
- **Croatia, 23 VMAT and 3 SBRT linear accelerators.** Saw: 2021-07-08, annex of the plan decision names "23 VMAT and 3 SBRT linear accelerators" ([annex](http://publications.europa.eu/resource/cellar/2158be29-dfe9-11eb-895a-01aa75ed71a1.0002.03/DOC_3)). Predicted: a call of Ministarstvo zdravstva for this device type by 2022-07-08. Happened: call on 2023-07-07, 729 days later, [411913-2023](https://ted.europa.eu/en/notice/-/detail/411913-2023); first result notice 2024-02-02 [70108-2024](https://ted.europa.eu/en/notice/-/detail/70108-2024). Miss at 365 days, hit at 3 years. The ministry bought linear accelerators and CT simulators in one call.
- **Slovakia, 158 ambulances, 9 collective-transport and 30 rendez-vous vehicles.** Saw: 2021-06-21, annex of the plan decision names "158 ambulances, 9 collective-transport and 30 rendez-vous vehicles" ([annex](http://publications.europa.eu/resource/cellar/44d9cc1e-d29b-11eb-ac72-01aa75ed71a1.0002.03/DOC_3)). Predicted: a call of Ministerstvo zdravotníctva Slovenskej republiky for this device type by 2022-06-21. Happened: no central call. Miss. The ministry only ran a market consultation (TED 39935-2023, 20 Jan 2023); ambulance operators ran their own calls (for example TED 195819-2023, 3 Apr 2023).

### What a supplier does with it
- Read the annex once per country. Each row is a named device type, often with a count and a target quarter. That is a demand forecast years ahead of the tender.
- Where the annex names a central route (Italy: "Consip framework agreement" in the same investment; Romania: "the central purchasing unit of the Ministry of Health or the National Office for Centralized Procurement"), put the bid team on the central body, not on the hospitals. Spain names no route in the annex; the national framework by INGESA came anyway.
- Use the central body planning notice as the last trigger. Consip published one 24 to 59 days before the call for 9 of its 10 rows; for ultrasound the planning notice (25 May 2021) came before the annex.
- Expect one big call per device type, with lots. A supplier that is not on the framework cannot be ordered from it.

### What to tune
- The window. 180 days catches Spain only. 365 adds half of Italy. 540 adds the rest of Italy. 1,095 adds Croatia, Bulgaria, Greece and Portugal.
- A country delay prior. Spain 128 to 173 days. Italy 167 to 517. Croatia 729 to 764. Bulgaria 103 to 1,344. Romania 1,073 and later.
- The object regex. We kept it as narrow as the annex wording. Package rows (Bulgaria oncology, Romania family practices) need a programme phrase, not a device word.

### Who else can already see it
- Everyone. The annexes are on EUR-Lex since 2021 and any supplier can read them. The edge is not secrecy; it is having all countries in one table with the central body and the measured delay.

### What died and why
- "Central call within 365 days" as a general European rule: true in 17 of 52 (33%) rows. Outside Spain and Italy only 2 rows made it inside a year (Bulgarian helicopters, 103 days; Portuguese surgical robots after list 2, 147 days).
- Portugal heavy equipment through the central body: 12 of 14 list rows got no central call. Hospitals tender themselves there (asset-age lane: 80 of 112 hospital rows). SPMS ran a central purchase only for surgical robots, and bought for one new hospital (Alentejo) on its behalf; those single-hospital calls are not counted.
- Slovakia ambulances (158 vehicles in the annex): market consultation only, no central call. Estonia medical helicopters: no open call on TED. Romania screening caravans: no central call found.
- Romania: the annex names the central route, but the first call of the central office came 1,073 days later (4 Sep 2024).

### Countries dropped, and why
- No device type named in the annex: Austria, Belgium, Czechia, Denmark, Finland, France, Germany, Hungary, Ireland, Latvia, Lithuania, Luxembourg, Netherlands, Poland, Slovenia, Sweden. Their plans fund "equipment" or buildings without naming a type, or pay hospitals that tender themselves (Poland, Czechia: see asset-age lane).
- United Kingdom: a dated list exists (gov.uk, "78 NHS trusts to receive new cancer screening machines", CT, MRI and breast screening, published 30 Oct 2019: https://www.gov.uk/government/news/78-nhs-trusts-to-receive-new-cancer-screening-machines). It is older than our tender corpus (starts 4 Jan 2021), so its 365-day window cannot be scored. Not tested.
- Norway and Ireland: one web search each found no dated national device list (Norway: the health trusts fund devices themselves and Sykehusinnkjøp buys for them; Ireland: the HSE equipment replacement programme publishes no list). Not tested, not disproved.
- Single-site purchases named in an annex are left out of the table: Malta MR-Linac (annex 16 Sep 2021; Department of Contracts call TED 209510-2022 on 20 Apr 2022, 216 days: one case), Greece radiotherapy centre at one Athens hospital, Cyprus angiography unit, named Croatian hospitals.
- Spain region level is not redone here (asset-age lane, data/es_region_events.csv).

### Contradicts or sharpens earlier claims
- The asset-age lane found the Spanish plan dead at hospital level. At central level it is 9 of 9 inside 173 days. Both are true: the plan was bought through one national framework, so the hospital level shows nothing.
- The lane question assumed 365 days. That fits Spain (median 153 days) and only just fits Italy (median 353; 4 of 10 rows came later than a year). Croatia 746 and Bulgaria 881 are far outside it.
- Our own first reading said the Italian annex names Consip for the device purchase. Wrong in detail: the Consip sentence is in milestone M6C2-7 of the same investment, the device list is in target M6C2-6.

### Files
- Evidence bundles: signal 1 (365 days) 17 hits and 35 misses (all 52 rows); signal 2 (1,095 days) 32 hits and 6 misses (all 38 scoreable rows). All 90 pass the validator. Linked pairs: 33 unique rows; 24 strict in pairs.csv (the tender notice itself names the recovery plan), 9 other in data/pairs_other.csv (Consip notices that name the device type but not the plan).
- Event table: data/cpb_events.csv (52 rows, all fields, hits and misses). Bench files: hackathon/lab/signals/w4/w4-device-lists-cpb-funding-list-central-call.json and w4-device-lists-cpb-funding-list-central-call-3y.json. Bundles: /bulk3/runs/prompthack-viran/evidence/<signal id>/W4DL-CP-NNNN. Strict pairs: pairs.csv.

## Denmark: the regions' yearly lists of approved medical equipment purchases against their tenders (lane w4-device-lists, part "dk")

Written 28 Nov 2026. Numbers are from the bench cards (hackathon/lab/cards/w4/w4-device-lists-dk-region-medico-list*.md, run 2; w4-device-lists-dk-regionh-council-device-items.md) unless a line says "own count" (scripts/dk_build.py, data/dk_events.csv).

### Short answer

- Only one of the five regions publishes a device-level list: Region Midtjylland. We got two lists (approved 27 Jan 2021 and 25 Jan 2023): 57 lines, 41 approved. Region Hovedstaden, Nordjylland and Sjælland have none; Region Syddanmark could not be opened today.
- The rule "device on the approved list, so a call for tenders naming it within 365 days" does not work. 7 of 41 lines were followed by such a call (17%). The same region on random days: 24%. Lift 0.72. Card verdict: PARTIAL, and it fails four checks.
- The reason is the buying route, not the list. The region tenders framework agreements for the big device classes (MR, CT, angiography, fluoroscopy), then buys from them without a new notice. Other devices go by direct award or leave no notice at all. 25 of 41 approved lines have no notice of any kind in the tender corpus (own count).
- What does come true: three one-off devices got their own call, and the list named the hospital and the device months ahead. 126, 385 and 392 days of lead. That is three cases, not a rate.
- Region Hovedstaden has no list, only rare one-off council items: 8 device lines in six years. 2 of 6 scoreable lines were followed by a call (card: PARTIAL, lift 1.21, too few to judge). One is a real early signal (heart CT, 36 days). Twice the tender was already out when the council saw the item.
- From 2024 Region Midtjylland keeps the device list as a closed attachment. The signal is gone for new years.

### Where the list is public

- Source: Region Midtjylland, regional council, yearly item on medical equipment ("medicoteknisk udstyr", "pulje 2" = devices over DKK 1 million). The attachment is a one-page table: hospital, department, device, amount applied for, amount approved, remark.
- Agenda site: https://dagsorden.rm.dk/ (FirstAgenda system, open JSON under /api/agenda/). Today it answered 429 with a retry time of about 19 hours for agenda details and files. We backed off.
- The region's own site still serves the old attachments: https://www.rm.dk/api/NewESDHBlock/DownloadFile?agendaPath=...&appendixId=N. No login. The attachment numbers come from the Wayback Machine index of that address (dl/rm/cdx_download.txt).
- List 2021: https://www.rm.dk/api/NewESDHBlock/DownloadFile?agendaPath=%5C%5CRMAPPS0221.onerm.dk%5CCMS01-EXT%5CESDH%20Data%5CRM_Internet%5Cdagsordener%5Cregionsraadet%202021%5C27-01-2021%5CAaben_dagsorden&appendixId=293687
- List 2023: https://www.rm.dk/api/NewESDHBlock/DownloadFile?agendaPath=%5C%5CRMAPPS0221.onerm.dk%5CCMS01-EXT%5CESDH%20Data%5CRM_Internet%5Cdagsordener%5Cregionsraadet%202023%5C25-01-2023%5CAaben_dagsorden&appendixId=366044
- Licence: none stated on the files or the site. They are public meeting papers; we quote lines and give the source.
- Tender side: TED notices in the lab corpus (reuse allowed by the EU, CC BY 4.0), Danish buyers, CPV 33 or 38.
- Date basis: the day of the regional council meeting whose open agenda carries the attachment (27 Jan 2021, 25 Jan 2023). This is late, not early: the PDFs were made on 15 Dec 2020 and 6 Jan 2023, and the hospital committee normally sees the item about two weeks before the council (in 2022: 10 Jan against 26 Jan). The Wayback Machine first captured the two file addresses on 29 Jul 2021 and 31 Mar 2023; another attachment of the 27 Jan 2021 agenda was captured on 28 Jan 2021. No Last-Modified header is served.

### Which regions publish no device-level attachment

- Region Midtjylland: yes for 2021 and 2023 (open). The 2022 list exists (regional council 26 Jan 2022, item 8) but we could not fetch it: the agenda system answered 429 and the file is not in the Wayback index. From the item of 24 Jan 2024 on, the text says the device overview is a closed attachment; the open part gives amounts by hospital only.
- Region Nordjylland: no yearly device list. Title scan of 4,668 agenda items (Jul 2022 to 2024, earlier lane's harvest). One one-off item names devices: regional council 24 Jun 2024, purchase of imaging equipment (PET/CT and equipment for vascular procedures). Its PET/CT tender came 14 days later (TED 404800-2024) and a prior information notice was already out since 23 Jan 2024, so it is no early signal. One case.
- Region Sjælland: no yearly device list. Title scan of 1,813 agenda items (to Oct 2023).
- Region Syddanmark: not checked. Same agenda system; it answered 429 on the first agenda request today (retry time 68,945 seconds). The Wayback Machine holds only redirects for this site (all archived agenda and attachment addresses we listed are 302), so there is no archive copy to read. We have the list of its meetings with their release dates (dl/rsd/ul.json) but no item texts. A spring item on the "medicotekniske ramme" exists (budget agreement 2023 says so); whether its attachment names devices is unknown.
- Region Hovedstaden: no yearly device list. We read the titles of all 6,948 items in the 649 agendas the region has published (2020 to Nov 2026, open directory https://edagsorden.regionh.dk/cms/). The yearly priorities are set by the administration: an item of 6 May 2025 says the executive board set up a "Medicoboard" in 2024, that the region owns about 160,000 devices and buys for about DKK 400 million a year. The council only sees one-off items: 6 items that name 8 devices in six years. They are scored as signal 4 below.

### Signal 1: w4-device-lists-dk-region-medico-list. Card verdict: PARTIAL

Rule: if Region Midtjylland's approved yearly equipment list names a device, expect a call for tenders on TED from the region naming the same device within 365 days.

- Signals issued: 41 (every approved line of the two lists; 3 of them are pools that name no device and can only be misses). All 41 scoreable.
- Hits inside the window: 7 of 41 = 17% (95% interval 8.5% to 31%).
- Baseline, same organisation on random days: 24%. Lift 0.72 (0.31 to 1.66).
- Baseline, matched organisations without the signal (5 controls): 16%. Lift 1.09 (0.42 to 2.79).
- Median lead 55 days (middle half 55 to 90.5; all 7 at least 30 days ahead).
- Before and after 1 Jan 2022: 28% (5 of 18) before, 8.7% (2 of 23) after. Does not hold.
- Checks failed: hit rate (lower end 8.5%, need 10%), both baselines, holds after the cut date.
- Tenders of the region in scope: 278. Caught: 4 (1.4%).

Knob: smallest approved amount we act on.

| Setting | Lines | Came true | Lift over random days |
|---|---|---|---|
| DKK 5 million and more (EUR 670,000) | 20 | 6 = 30% | 0.87 |
| DKK 1 million and more (EUR 134,000) | 41 | 7 = 17% | 0.72 |
| all | 41 | 7 = 17% | 0.72 |

- So lines of DKK 5 million and more do better than lines of DKK 1 to 5 million: 6 of 20 (30%) against 1 of 21 (5%). The one "hit" under DKK 5 million is a word match on another hospital's tender (see below). But even the big lines do not beat random days (lift 0.87).

What the 7 hits are (own reading of each notice):

- 5 lines of the 2021 list (two MR scanners, two CT scanners, two intervention rooms as one line) are all the same notice: TED 143298-2021, 23 Mar 2021, "Udbud af rammeaftaler om MR-scannere, CT-scannere, angioudstyr til intervention og gennemlysningslejer", 55 days after the list. A framework call for the device class. It names no hospital. The notice says the equipment is bought later by mini-competition inside the framework.
- 1 line of the 2023 list is the same purchase: 3T MR scanner for Aarhus Universitetshospital, TED 324273-2023, 126 days.
- 1 line of the 2023 list is a false word match: "Opgradering af MR skanner" in Horsens is matched to the Aarhus MR tender. We count it as a miss in the bundles.
- Built-in control (own count): the administration proposed to reject 16 lines. 4 of those 16 (25%) are "followed" by a tender within 365 days, all by the same framework notice. Rejected lines score as well as approved ones. The match is the device class, not the decision.

Breakdown (own count, 365 days, 41 approved lines):

| Cut | Lines | Call within 365 d | Call within 730 d |
|---|---|---|---|
| List 2021 | 18 | 5 (28%) | 7 |
| List 2023 | 23 | 2 (9%) | 5 |
| Imaging (MR, CT, PET/CT, angiography, X-ray, ultrasound) | 20 | 7 (35%) | 11 |
| Laboratory and pathology | 9 | 0 | 1 |
| Surgery (robots, microscopes, navigation, lithotripter) | 9 | 0 | 0 |
| Pools, no device named | 3 | 0 | 0 |
| MR scanners | 4 | 4 (1 is the false match) | 4 |
| CT scanners | 4 | 2 | 2 |
| Angiography and intervention rooms | 3 | 1 | 3 |
| All other device types | 27 | 0 | 3 |
| Region: Region Midtjylland | 41 | 7 (17%) | 12 (29%) |

- Own random-day baseline (same region, same device words, 365 days, 12,300 draws): 17.6%. Own count 17%. No lift here either.

Share of lines bought through an existing framework, with no tender:

- Framework call-offs are not published one by one, so this cannot be counted directly. What can be counted (own count):
- 2021 list: 5 of 18 approved lines went into the framework call that came 55 days later.
- 2023 list: 7 of 23 approved lines are in a class the 2021 framework covers (MR, CT, angiography, fluoroscopy). 6 of the 7 got no own call within 365 days (26% of the list). 1 did (3T MR, Aarhus). 1 more got one within 730 days (hybrid operating room, Aarhus).
- Direct award: 6 of 41 approved lines are followed by a direct-award notice of the region by word match; on reading, 2 are the same device at the same hospital (neuronavigation, Aarhus, TED 5138-2024, 344 days after the list; whole-body PET/CT, Aarhus, TED 34379-2023, published 7 days before the list date).
- No notice of any kind in the corpus (call, direct award, award notice, by word match): 25 of 41 = 61%. Among them the three surgical robots of 2021 (DKK 33 million approved).

### Signal 2: w4-device-lists-dk-region-medico-list-730d. Card verdict: PARTIAL

Rule: same list, same call for tenders, but wait 730 days.

- 41 signals, all scoreable. Hits: 15 of 41 = 37% (24% to 52%).
- Same organisation on random days: 33%. Lift 1.36 (0.66 to 2.81). Matched organisations: 28%. Lift 1.30 (0.70 to 2.43).
- Median lead 385 days (middle half 55 to 551.5).
- Before and after 1 Jan 2022: 50% (9 of 18), 26% (6 of 23). Does not hold.
- Knob, days we wait: 365: 17% (7), lift 0.75. 730: 37% (15), lift 1.36. 1,095: 46% (19), lift not computable.
- The bench counts 15; own count with the region as the named buyer is 12. The difference is joint tenders led by another region that list Region Midtjylland as a buyer (for example Region Hovedstaden's ultrasound framework, TED 199127-2022, counted for two echo machines in Horsens).
- Read one by one, 2 of the later hits are the same purchase (LC-MS, hybrid operating room), 1 is a framework for the class (compact C-arms, 660 days), 2 are another hospital or the neighbouring line (fluoroscopy 692 days, intervention room 392 days).

### Signal 3: w4-device-lists-dk-region-medico-list-anynotice. Card verdict: PARTIAL

Rule: same list, any notice of the region naming the device (call, direct-award notice or award notice) within 540 days.

- 41 signals, all scoreable. Hits: 20 of 41 = 49% (34% to 64%).
- Same organisation on random days: 45%. Lift 1.09 (0.69 to 1.72). Matched organisations: 38%. Lift 1.29 (0.79 to 2.12).
- Median lead 320 days (middle half 55 to 386.8). Before and after 1 Jan 2022: 44% (8 of 18), 52% (12 of 23). Holds.
- Knob, days we wait: 365: 34% (14), lift 0.98. 540: 49% (20), lift 1.09. 730: 56% (23), lift 1.36.
- Word matches are loose here: the operating microscope of 2021 is "hit" by a neuronavigation notice that mentions microscopes.

### Signal 4: w4-device-lists-dk-regionh-council-device-items. Card verdict: PARTIAL

Rule: if a Region Hovedstaden council item names a device to be bought, expect a call for tenders on TED from the region naming that device within 365 days.

- Where public: https://edagsorden.regionh.dk/cms/ (open directory of every published agenda; page address https://edagsorden.regionh.dk/cms/HtmlPublication-N/HtmlPublication-N.html). No login, no API, no licence stated. The server sends Last-Modified. We met no rate limit at one request a second.
- Date basis: day of the executive committee meeting that first had the item. The page's Last-Modified is the next day (when the decisions were added); the agenda itself is out before the meeting.
- Signals issued: 8 device lines from 6 items in six years (title scan of all 649 agendas, then read). 6 can be scored; the 2 lines of 2026 still have an open window.
- Hits inside the window: 2 of 6 = 33% (95% interval 9.7% to 70%).
- Baseline, same organisation on random days: 26%. Lift 1.21 (0.27 to 5.49).
- Baseline, matched organisations (5 controls): 0%. Lift 5.00 (0.29 to 86.43).
- Median lead 36 days (both hits are the same notice).
- Checks failed: enough signals (6, need 30), hit rate, both baselines, cut date. Tenders of the region in scope: 256. Caught: 3 (1.2%).
- Knob, days we wait: 180: 7 predictions, 29% (2), lift 1.42. 365: 6, 33% (2), lift 1.21. 730: 5, 60% (3), lift 1.00.

Read one by one (own reading), 1 of the 6 is a real early signal:

| Committee date | Device, hospital | What happened |
|---|---|---|
| 14 Jun 2022 | Heart CT scanner, Nordsjællands Hospital | Call 36 days later, TED 393940-2022. Same purchase. |
| 14 Jun 2022 | General CT scanner, Nordsjællands Hospital | The bench counts a hit (word match on the heart CT call). Really the call was out 76 days BEFORE the item (TED 165085-2022, 30 Mar 2022). |
| 14 Jun 2022 | Operating-room equipment, Nordsjællands Hospital | No device named. Nothing. |
| 14 Jun 2022 | Operating tables, Nordsjællands Hospital | Region-wide call 395 days later (TED 423926-2023). Not this purchase. |
| 6 Dec 2022 | Equipment for three intervention rooms, Herlev og Gentofte Hospital | The call was out 69 days BEFORE the item (TED 528689-2022, 28 Sep 2022); award notice 6 Jan 2023. |
| 28 Jan 2025 | Robot for antibiotics day doses, the region's pharmacy, DKK 14 million | No call found (CPV 33, 38, 42). The item speaks of "the possible supplier". |
| 26 May 2026 | Cyclotron, Rigshospitalet (donation) | Window open. No call yet. |
| 25 Aug 2026 | Photon-counting CT scanner, Rigshospitalet (donation). Item says: tender expected in the fourth quarter of 2026 | Framework call for photon-counting CT scanners 93 days later (TED 822025-2026, 26 Nov 2026). The notice does not name the hospital. Not scored yet. |

- So in Region Hovedstaden the council item is not reliably ahead: in 2 of 6 scoreable lines the tender was already published when the politicians saw the item. One case each; nothing here is a rate.
- A body search of all 649 pages for the apparatus pool next to a device word found two items and no list.

### Worked cases

1. Same purchase, 126 days (bundle W4DL-DK-0006).
   - Saw: list of 25 Jan 2023, line "AUH prio. 3, Røntgen og Skanning, 3T MR skanner", applied DKK 12,000,000, approved DKK 12,000,000. https://www.rm.dk/api/NewESDHBlock/DownloadFile?agendaPath=%5C%5CRMAPPS0221.onerm.dk%5CCMS01-EXT%5CESDH%20Data%5CRM_Internet%5Cdagsordener%5Cregionsraadet%202023%5C25-01-2023%5CAaben_dagsorden&appendixId=366044
   - Predicted: a call for tenders from Region Midtjylland naming an MR scanner before 25 Jan 2024.
   - Happened: 31 May 2023, TED 324273-2023, "Kontrakt om Indkøb af 3T MR skanner til Aarhus Universitetshospital". https://ted.europa.eu/en/notice/-/detail/324273-2023
2. Same purchase, but late: 385 days (bundle W4DL-DK-0007; a miss at 365 days).
   - Saw: list of 27 Jan 2021, Hospitalsenhed Midt, "LC-MS til analysering af vitamin A og E, MMA og projektprøver", approved DKK 3,100,000. https://www.rm.dk/api/NewESDHBlock/DownloadFile?agendaPath=%5C%5CRMAPPS0221.onerm.dk%5CCMS01-EXT%5CESDH%20Data%5CRM_Internet%5Cdagsordener%5Cregionsraadet%202021%5C27-01-2021%5CAaben_dagsorden&appendixId=293687
   - Predicted: a call naming LC-MS equipment before 27 Jan 2022.
   - Happened: 16 Feb 2022, TED 84053-2022, framework for LC/MS-MS equipment "til følgende analyser: Vitamin A, Vitamin E, Vitamin D, MMA ...", 4 units for the region, 8 more as an option for Region Hovedstaden. https://ted.europa.eu/en/notice/-/detail/84053-2022
3. Same purchase, late: 392 days (bundle W4DL-DK-0008).
   - Saw: list of 25 Jan 2023, "AUH prio. 1, Hjerte-, lunge- og karkirurgi, Hybridstue", approved DKK 12,500,000. https://www.rm.dk/api/NewESDHBlock/DownloadFile?agendaPath=%5C%5CRMAPPS0221.onerm.dk%5CCMS01-EXT%5CESDH%20Data%5CRM_Internet%5Cdagsordener%5Cregionsraadet%202023%5C25-01-2023%5CAaben_dagsorden&appendixId=366044
   - Happened: 21 Feb 2024, TED 107241-2024, "Udbud af hybridstue til Regionshospitalet Viborg og Aarhus Universitetshospital"; the text names "Hjerte-, Lunge- og Karkirurgi, AUH". https://ted.europa.eu/en/notice/-/detail/107241-2024
4. Region Hovedstaden, same purchase, 36 days (bundle W4DL-DK-0046).
   - Saw: executive committee 14 Jun 2022, item "Leasingramme til indkøb af udstyr til Nordsjællands Hospital": "en hjerte-CT-skanner, alm. CT-skanner, operationsudstyr samt operationslejer for samlet 42 mio. kr.". https://edagsorden.regionh.dk/cms/HtmlPublication-7523/HtmlPublication-7523.html
   - Predicted: a call from Region Hovedstaden naming a heart CT scanner before 14 Jun 2023.
   - Happened: 20 Jul 2022, TED 393940-2022, one CT scanner "til primært til kardiologisk anvendelse til Nordsjællands Hospital Hillerød". https://ted.europa.eu/en/notice/-/detail/393940-2022 (35 days from the page's Last-Modified date.)
5. Region Hovedstaden, live case, 93 days (bundle W4DL-DK-0047; not in pairs.csv because the notice does not name the hospital).
   - Saw: executive committee 25 Aug 2026, donation for a photon-counting CT scanner for Rigshospitalet: "Udbud forventes gennemført i 4. kvartal 2026". https://edagsorden.regionh.dk/cms/HtmlPublication-10410/HtmlPublication-10410.html
   - Happened: 26 Nov 2026, TED 822025-2026, framework for photon-counting CT scanners, two lots, EUR 16.1 million. https://ted.europa.eu/en/notice/-/detail/822025-2026
6. A miss that teaches: list of 25 Jan 2023, "Delfinansiering af helkrops PET-CT skanner", Aarhus, DKK 12,700,000 (bundle W4DL-DK-0045). The region had published a notice of an intended direct award for that scanner on 18 Jan 2023 (https://ted.europa.eu/en/notice/-/detail/34379-2023), 7 days before the list date. No competition.

### What a supplier does with it

- Do not wait for a tender per list line. For MR, CT, angiography and fluoroscopy the competition is the framework call. In 2021 it came 55 days after the list (one case). Being on the framework is what counts; the list then tells which hospital buys what, and for how much, in the mini-competitions.
- For one-off devices of DKK 5 million and more (3T MR, hybrid operating room, LC-MS) the list gives the hospital, the department and the budget 4 to 13 months before the call. Use it to start the dialogue with the department, not to time a bid.
- For devices with one obvious maker (neuronavigation, total-body PET/CT, robots) expect a direct award. The list is the moment to object or to offer an alternative, before the direct-award notice.
- The approved amount is a budget ceiling a bidder can use.
- Region Hovedstaden: read the executive committee agenda for donation and leasing items. They are rare (6 in six years) but name the device, the hospital and sometimes the tender quarter. Do not expect them to be early: twice the tender was already out.

### What to tune

- Amount: DKK 5 million and more gives 30% against 5% below, but no lift over random days.
- Window: 365 days is too short for one-off devices (LC-MS 385, hybrid room 392). 730 days gives 37% and lift 1.36, still inside the noise.
- Object test: the bench matches device words in the whole notice text and counts joint tenders. A stricter test (same hospital named) would leave 1 hit in 365 days and 3 in 730 days of 41.

### Who else can see it

- Anyone. The 2021 and 2023 lists are open files on the region's site. They are one-page PDFs inside agenda items, not indexed by tender alert services.
- From 2024 nobody outside the region: the attachment is closed.
- Region Hovedstaden's agenda pages are open to anyone and easy to crawl, but the device is in running text, not in a table, so it takes reading.

### What died and why

- The 365-day rule: dead as a predictor (lift 0.72, 4 checks failed). Frameworks and direct awards carry most purchases.
- The list as a continuing source: dead from 2024 (closed attachment).
- "All five regions publish a yearly device list": not found. Only Region Midtjylland did.
- Region Hovedstaden one-off items as a rule: too few to score (6), and 2 of the 6 came after the tender.
- The 2022 list: not fetched (429 from the agenda system, not in the Wayback index). One more list of about 25 lines would not change the verdict but would make the sample 3 years.

### Against earlier claims

- The earlier lane (w4-decisions-text) said the Region Midtjylland named-device list could not be fetched and counted the yearly item as a miss without an object. The lists for 2021 and 2023 are on www.rm.dk and are scored here line by line.
- Run 1 of the bench gave 8 of 41 (20%, lift 0.79). Two of those were false word matches (a surgical drape notice for "C-bue", urinary catheters for "intervention") and one real framework match was missing. Run 2, reported here, gives 7 of 41 (17%, lift 0.72).

### Files

- pairs.csv: 4 strict pairs (3 Region Midtjylland, 1 Region Hovedstaden). pairs_other.csv: 8 loose hits and 40 misses with their bundles.
- Bundles: /bulk3/runs/prompthack-viran/evidence/w4-device-lists-dk-region-medico-list/ (6 hits, 35 misses), ...-730d/ (3 hits), ...-anynotice/ (1 hit), /bulk3/runs/prompthack-viran/evidence/w4-device-lists-dk-regionh-council-device-items/ (2 hits, 5 misses). All 52 pass validate.py.

## Spain: Plan INVEAT installed base -> maintenance tender when the warranty ends

**Verdict: no usable signal (bench card PARTIAL, lift 0.83; treat as dead).** Card: hackathon/lab/cards/w4/w4-device-lists-es-inveat-award-maintenance.md.

**Where public.** TED contract award notices whose text names "INVEAT" (TED search, full text; free reuse). In 2022 the regional health services published 120 award notices for devices bought under the national renewal plan (CT, MRI, PET-CT, gamma cameras, angiography rooms, linear accelerators, brachytherapy). Each gives the health service, the device type, often the hospital, and a date: a dated installed base.

**Rule tested.** If a Spanish health service publishes an award notice for a Plan INVEAT device, expect a call for tenders for maintenance (CPV 504 or "mantenimiento" in the title) naming that device type from the same health service or one of its hospitals 24 to 36 months later.

**Numbers (bench).** Signals issued: 120 (every INVEAT-named award notice with a medical-equipment CPV, Nov 2021 to Dec 2023; 15 INVEAT notices left out: works, maintenance and regulator services). Followed by a matching maintenance call in the window: 11 of 120 = 9.2% (5.2% to 16%). Same organisations on random days: 11%. Lift 0.83 (0.40 to 1.74). Matched organisations without the signal: 0.2%. Median lead 794 days. After the cut date (1 Sep 2022) the rate falls from 17% (9 of 52) to 2.9% (2 of 68).

**Knob (window after the award notice).** 27 to 33 months: 1.7% (2), lift 0.26. 24 to 36 months: 9.2% (11), lift 0.83. 18 to 42 months: 23% (27 of 119), lift 1.00.

**No bump at the end of the warranty (own count, region and device type).** Share of the 120 award notices with a maintenance call for that device type in the same region: 18 to 6 months before the award 7.4% (8 of 108); the 6 months before 5.8% (7); year 1 after 21.7% (26); year 2 8.3% (10); year 3 8.3% (10); year 4 15.5% (17 of 110).

**By region (24 to 36 months, own count).** Canarias 4 of 13, Castilla y León 3 of 14, Illes Balears 3 of 12; Andalucía 0 of 34, Murcia 0 of 27, Cantabria 0 of 17, Aragón 0 of 2. By device: CT 7 of 29, gamma camera 2 of 12, MRI 1 of 15; angiography 0 of 35, linear accelerator 0 of 11, PET-CT 0 of 12, brachytherapy 0 of 5.

**Why it fails.** (1) Only 38 of 727 maintenance calls of these regions name a device type at all: most maintenance is bought as one multi-device contract per hospital or region, which cannot be tied to one device. (2) There is no bump when a two-year warranty would end: year 2 and year 3 after the award both show 8.3%. (3) The join is health service plus device type, so an automatic hit can be another device of that type in the region; one of the 11 was confirmed by reading both notices as the same device at the same hospital (Can Misses, below).

**What does exist: three maintenance calls that name Plan INVEAT (cases, not a rule).** Of all TED notices 2021 to Nov 2026, three calls for tenders (and two result notices) are maintenance contracts that say the device came from Plan INVEAT:
- Hospital Universitari Dr Peset (Valencia). Saw: the plan lists "Angio vascular" for this hospital (public by 1 Mar 2022, https://www.sanidad.gob.es/profesionales/prestacionesSanitarias/PlanINVEAT/pdf/Plan_INVEAT.pdf page 116). Predicted: a maintenance call when the warranty ends. Happened: 8 Aug 2024, 891 days later, maintenance of the Philips Azurion vascular room, https://ted.europa.eu/en/notice/-/detail/479357-2024 (bundle W4DL-ES-0002).
- Hospital Universitario Central de Asturias. Saw: "PET-TC" on page 131 of the plan. Happened: 27 Nov 2024, 1,002 days later, "mantenimiento integral ... PET/TC ... procedente del PLAN INVEAT", https://ted.europa.eu/en/notice/-/detail/723759-2024 (W4DL-ES-0003); a prior information notice came on 10 Oct 2024 (611080-2024).
- Hospital General Universitario de Valencia, 30 May 2024, https://ted.europa.eu/en/notice/-/detail/320072-2024: "mantenimiento de 2 aceleradores Varian adquiridos mediante el plan INVEAT ya que está próximo su vencimiento". The buyer states the mechanism in its own words; the plan list has no linear-accelerator row for this hospital, so there is no dated signal and no pair.
- One strict pair from the award notices: Illes Balears, award notice of 19 Aug 2022 for a CT "con destino al ... Hospital Can Misses (Ibiza)" under Plan INVEAT (https://ted.europa.eu/en/notice/-/detail/452959-2022) -> 9 Jul 2025, 1,055 days later, maintenance call for the Philips CT of Hospital Can Misses (https://ted.europa.eu/en/notice/-/detail/447586-2025) (W4DL-ES-0001).

**What a supplier does with it.** The award notices are a free installed-base map for third-party maintenance firms (who has which new device since when). They do not date the maintenance tender. The usable trigger is the buyer's own prior information notice (Asturias gave 48 days).

**What to tune.** Nothing rescued it: the window was tried at three widths and year by year. Untested: read the awarded warranty length from each award (INGESA framework documents) and anchor on that date per device.

**Who else sees it.** The device makers know their own warranty end dates exactly; independent maintenance firms do not, so the map has some value to them.

**Evidence.** Bundles: /bulk3/runs/prompthack-viran/evidence/w4-device-lists-es-inveat-award-maintenance/ (1 strict hit, 12 misses over 7 regions) and /bulk3/runs/prompthack-viran/evidence/w4-device-lists-es-inveat-list-maintenance/ (2 cases). Work files: /bulk2/runs/prompthack-viran/work/w4-device-lists/es/.

## Norway: equipment schedule of a new-hospital project -> call for tenders with the same package number

**Verdict: one list, a case with live predictions; not benched (1 forward pair, needs 30).** No card.

**Where public.** Helse Sør-Øst RHF's supplier dialogue deck "Utstyrsanskaffelser til Nye Aker og Nye Rikshospitalet" (https://www.helse-sorost.no/4a3d75/contentassets/a77f3b8258a54e4da59b26e5778e5897/leverandordialog-mtf-2026.pdf, 48 pages, free PDF). Pages 38 to 43 list 66 equipment packages with a number and a "planned start" quarter, Q1 2025 to Q1 2030: imaging (MR Q1 2027, angiography Q2 2027, CT Q4 2027, X-ray Q1 2028, PET/CT Q4 2028), laboratory (14 rows: chromatography and mass spectrometry Q2 2027, microscopes Q1 2028, analysers Q1 2028, pathology Q3 2028), operating theatre and intensive care, sterile supply, furniture. The deck is dated 28 May 2026; the file on the server was last changed on 18 Aug 2026, which is the latest day it went public. No earlier edition found (web search, Wayback).

**Rule.** If the schedule lists a package with a planned start quarter, expect Helse Sør-Øst RHF's call for tenders titled with that package number 2 to 15 months after the start of that quarter.

**What was measured (lab copy of TED and Doffin, read 28 Nov 2026).**
- All 8 packages with a planned start in 2025 got a call for tenders with the same number: 64 to 454 days after the start of the planned quarter, median 305 days. So "planned start" is the start of the buyer's own work; the notice comes about ten months later.
- That is a back-reading, not a forward test: 7 of the 8 calls were published before the list can be shown to be public. One strict pair: 9405 surgical and examination lamps, list public by 18 Aug 2026 -> call on 3 Sep 2026 (https://ted.europa.eu/en/notice/-/detail/606426-2026; Doffin 1 Sep), 16 days. Counted from the date on the deck it is 98 days; 9430 ceiling pendants (call 2 Jul 2026, 463921-2026) came 35 days after the deck date but before the provable public date.
- The 4 packages planned for 2026 (laboratory fridges and freezers Q2; incubators Q3; sleep registration Q3; slings Q4) have no call yet, 58 to 241 days after their quarter began: still inside the range.
- The list is not the whole pipeline: 14 package numbers got a call in 2025 to 2026, 8 are in the schedule, 6 are not (all sterile-supply packages: 9601, 9611, 9613, 9616, 9618, 9629).
- The buyer also announces each package on TED before the call (supplier conference or hearing of the specification): 9405 and 9430 on 8 Dec 2025 (812586-2025), 206 and 267 days before their calls; 9615 endoscope washers on 9 Jan 2026, 81 days before; 9210 analysis hall on 19 Oct 2026 (720812-2026), call still to come.

**Live predictions (13 bundles, outcome "open").** MR, peripheral and cardiac angiography, laboratory fridges, incubators, sample preparation, analysis hall, chromatography and mass spectrometry, image management, sleep registration, slings, physiotherapy equipment, cleaning robots: each with its window (start of the planned quarter plus 60 to 456 days). Example: 9100 MR, planned Q1 2027 -> call expected between 2 Mar 2027 and 1 Apr 2028.

**What a supplier does with it.** A dated five-year pipeline for one buyer, by device type, up to four years before the call. The deck also gives the contract terms in advance (two years' warranty, service agreement as an option, delivery to a building site). Viran can load the 66 rows as expected tenders and move each one when the package's own dialogue notice appears on TED.

**What to tune.** The lag (two to fifteen months) comes from 8 rows of one project. The same package numbering is used by the other Norwegian hospital projects whose calls are on the box (Stavanger "IO-9xxx" 2021 to 2023, Drammen and Radiumhospitalet "K9xxx" 2021 to 2023, about 90 calls); a dated schedule for one of them would make this a scoreable list. Not found in the time.

**Who else sees it.** Suppliers who attended the dialogue meeting; anyone else only by finding the PDF. The TED dialogue notices are visible to all tender services, the five-year schedule is not in any notice.

**Evidence.** /bulk3/runs/prompthack-viran/evidence/w4-device-lists-no-new-hospital-equipment-schedule/ (1 hit, 13 open). Row table: /bulk2/runs/prompthack-viran/work/w4-device-lists/no/data/no_schedule_rows.csv.
