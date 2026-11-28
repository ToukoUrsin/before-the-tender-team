# Where the bench differs from what we said before

Updated 28 Nov 2026 18:05 UTC. Left: the figure in signals_summary.csv or the write-up (as recorded in each signal file under "claimed"). Right: the figure the bench prints under its single definition. The audit (submission/AUDIT.md) is the reference for the first table.

## The figures the audit re-measured

| Trace | Write-up or CSV said | Audit (AUDIT.md) | Bench | Bench verdict | Why the bench differs from the audit |
|---|---|---|---|---|---|
| Cyber attacks, then IT tenders | 12 of 16 attacked bodies went to tender | 13 of 16 after, 14 of 16 before: no lift | 86% (12 of 14) after; 92% of the same bodies in the same length of time before; random days 73% | **DEAD** | Same finding. The bench scores 14 bodies, the ones it finds as TED buyers with a closed window. |
| Italy, project code (CUP), supplies | about half lead to a tender, six months out (53% counts direct awards) | 33% to a non-direct procedure (1,251 of 3,804); 16% to a large competitive tender, median 108.5 days | 21% (785 of 3,804) to a tender lot of EUR 40,000 or more quoting the code within 540 days; 12% (442 of 3,804) at the EU threshold; median 58 d | **PARTIAL** | The audit counts any non-direct lot on the code at any date. The bench counts only lots published after the day the code was public (creation plus 8 days): 461 of the 1,272 codes seen in a tender call have one on or before that day. It also stops at 540 days. |
| Spain, equipment grants 2021 (EQC code) | 68%, eleven months out | 59% to a tender or prior notice (129 of 217), median 371 days; 68% counts award-only notices | 58% (125 of 217) to a tender call, median 340 d | **PARTIAL** | The bench counts tender calls only, not prior notices, and stops at 540 days after the list. |
| Spain, equipment grants 2024 | (mixed into the 68%) | 23% to any notice (73 of 315), 21% to a tender or prior notice, median 337 days | 19% (60 of 315) to a tender call, median 329 d | **PARTIAL** | Tender calls only; the list is scored 14 days later than its PDF date, the margin stated for its estimated date. |
| Czechia, device commission opinions | 47% against 26% | 166 of 355 against 93 of 355 (placebo: the same hospital and device a year earlier) | 50% (226 of 456) against 39% on random days (lift 1.27 (1.10 to 1.48)); matched hospitals 5% | **PARTIAL** | The hit rate holds. The baseline differs: the bench draws 20 random days for the same hospital and device words, which is a harder comparison than one placebo year. |
| TED, tender with no winner | 28% come back within 90 days, against 4.7% after a normal award; median 21.5 days | 112 of 395 against 17 of 362: holds | 30% (119 of 395) against 8% on random days; after normal awards 4% (14 of 353); median 29 d | **PARTIAL** | Same data. The bench's title match is slightly looser, and it leaves out relaunches inside the same procedure. Half the relaunches come within a month, which is the one threshold it misses. |

## Every trace with a stated figure

| Trace | Verdict said | Verdict now | Hit rate said | Hit rate now | Baseline said | Random days now | Lead said | Lead now | What changed |
|---|---|---|---|---|---|---|---|---|---|
| bridge-extension-modification-notices | PARTIAL | PARTIAL | 38% (n=467) | 69% (275 of 397) | n/a | 63% | n/a | 32 d | hit rate +31 points |
| ca-cfi-quebec-infrastructure-grants | PARTIAL | PARTIAL | n/a (n=350) | 89% (41 of 46) | n/a | n/a | 55 d | 101 d | lead +46 days |
| calendar-opening-dates | PARTIAL | PARTIAL | n/a (n=12) | 100% (2 of 2) | n/a | n/a | 611 d | 8 d | lead -604 days |
| care-queues-fi-supervisor-orders | PARTIAL | DEAD | n/a (n=26) | 96% (25 of 26) | n/a | 70% | n/a | 48 d | verdict |
| citation-waves-sap-installed-base | PARTIAL | PARTIAL | 6% (n=275) | 40% (60 of 151) | n/a | n/a | 1707 d | 625 d | hit rate +34 points; lead -1082 days |
| cn-zhejiang-procurement-intentions | PARTIAL | PARTIAL | 28% | 68% (1,270 of 1,859) | n/a | 52% | 60 d | 57 d | hit rate +40 points |
| co-annual-purchase-plan-equipment-2026 | PROVEN (Colombia) | DEAD | 63% (n=3951) | 30% (20 of 66) | n/a | 74% | 104 d | 44 d | verdict; hit rate -33 points; lead -60 days |
| contract-end-date-award-notices | PARTIAL | PARTIAL | 56% (n=200) | 70% (139 of 200) | n/a | 57% | 199 d | 64 d | hit rate +14 points; lead -135 days |
| cyber-shocks-attacked-bodies | PARTIAL | DEAD | 69% (n=16) | 86% (12 of 14) | n/a | 73% | 106 d | 112 d | verdict; hit rate +17 points |
| cz-device-commission | PROVEN | PARTIAL | 47% (n=355) | 50% (226 of 456) | 26% | 39% | 175 d | 132 d | verdict; lead -42 days; baseline +13 points |
| cz-eu-fund-operations-all | PROVEN | PARTIAL | 2.8% (n=24133) | 2.0% (491 of 24,133) | n/a | 54% | 90 d | 123 d | verdict; lead +33 days |
| cz-eu-fund-operations-health-research | PROVEN | PARTIAL | 22% (n=877) | 17% (153 of 877) | n/a | 89% | 90 d | 93 d | verdict; hit rate -4 points |
| de-dfg-large-instrument-grants | PARTIAL | PARTIAL | 17% (n=927) | 33% (76 of 230) | n/a | 28% | 351 d | 182 d | hit rate +16 points; lead -168 days |
| de-saxony-anhalt-device-grant-releases | PARTIAL | PARTIAL | 60% (n=15) | 80% (4 of 5) | 11% | 20% | 503 d | 518 d | hit rate +20 points; baseline +9 points |
| donor-funded-equipment-pairs | PARTIAL | DEAD | n/a | 93% (13 of 14) | n/a | 100% | n/a | 66 d | verdict |
| eos-contagion-owners | DEAD | PARTIAL | 12% (n=50) | 26% (13 of 50) | 24% | 31% | n/a | 93 d | verdict; hit rate +14 points; baseline +7 points |
| es-eqc-grants-2021 | PROVEN | PARTIAL | 68% (n=217) | 58% (125 of 217) | n/a | 98% | 371 d | 340 d | verdict; hit rate -10 points |
| es-eqc-grants-2024 | PROVEN | PARTIAL | 24% (n=315) | 19% (60 of 315) | n/a | 96% | 337 d | 329 d | verdict; hit rate -5 points |
| es-eqc-grants-2025 | PROVEN | PARTIAL | 3% (n=266) | n/a (0 of 0) | n/a | n/a | 194 d | n/a | verdict; no hit rate can be computed (no scoreable signals) |
| eu-horizon-europe-grant-numbers | PARTIAL | PARTIAL | 1.0% | 1.2% (61 of 4,930) | n/a | n/a | 196 d | 287 d | lead +91 days |
| fi-construction-chain-fit-out | none | PARTIAL | 12% (n=862) | 12% (57 of 458) | 2.3% | n/a | 422 d | 340 d | lead -82 days |
| fi-county-investment-plans | PROVEN (3 counties) | PARTIAL | n/a (n=16) | 100% (13 of 13) | n/a | 71% | 400 d | 69 d | verdict; lead -331 days |
| fi-research-infra-grants | PROVEN | DEAD | 61% (n=23) | 70% (30 of 43) | 35% | 68% | 171 d | 230 d | verdict; hit rate +9 points; lead +60 days; baseline +33 points |
| fr-anr-france2030-project-codes | PARTIAL | PARTIAL | n/a | 0.5% (2 of 392) | n/a | n/a | 1020 d | 773 d | lead -247 days |
| fr-heavy-imaging-authorisations | PARTIAL | DEAD | 13% (n=366) | 19% (39 of 205) | n/a | 21% | 220 d | 216 d | verdict; hit rate +6 points |
| gr-kimdis-approved-requests-equipment | PROVEN | DEAD | 63% (n=341) | 40% (156 of 390) | n/a | 99% | 1 d | 5 d | verdict; hit rate -23 points |
| hu-supported-projects-call-code | PARTIAL | DEAD | n/a (n=21152) | 1.1% (18 of 1,680) | n/a | 0.3% | 308 d | 538 d | verdict; lead +230 days |
| incumbent-distress-bankruptcy | PARTIAL | PARTIAL | 45% (n=60) | 67% (12 of 18) | 62% | 48% | 56 d | 80 d | hit rate +22 points; lead +24 days; baseline -14 points |
| incumbent-distress-prepayment-end | PARTIAL | PARTIAL | 63% (n=41) | 80% (4 of 5) | 74% | 61% | n/a | 36 d | hit rate +17 points; baseline -13 points |
| inhouse-10pct-register-planned-tenders | PARTIAL | PARTIAL | 22% (n=291) | n/a (0 of 0) | 16% | n/a | 130 d | n/a | no hit rate can be computed (no scoreable signals) |
| installed-base-press-pairs | PARTIAL | PARTIAL | n/a | 100% (6 of 6) | n/a | 100% | 294 d | 27 d | lead -267 days |
| it-consip-tender-plan-health | PROVEN | PARTIAL | 94% (n=16) | 100% (9 of 9) | n/a | 25% | 197 d | 240 d | verdict; hit rate +6 points; lead +43 days |
| it-cui-programme-lines | PROVEN | PROVEN | 15% (n=1984) | 15% (295 of 1,984) | n/a | 99% | 221 d | 152 d | lead -69 days |
| it-cup-services | PROVEN | PARTIAL | 8% (n=21262) | 8% (1,777 of 21,262) | n/a | 37% | 81 d | 112 d | verdict; lead +31 days |
| it-cup-supplies | PROVEN | PARTIAL | 16% (n=3804) | 21% (785 of 3,804) | n/a | 33% | 108 d | 58 d | verdict; hit rate +5 points; lead -50 days |
| it-cup-works-design | PROVEN | PROVEN | 18% (n=5762) | 14% (809 of 5,762) | n/a | 33% | 323 d | 231 d | hit rate -4 points; lead -92 days |
| it-cup-works-large | PROVEN | PROVEN | 22% (n=2901) | 19% (562 of 2,901) | n/a | 41% | 252 d | 202 d | lead -50 days |
| it-intercent-er-tender-plan-2026 | PROVEN | DEAD | 52% (n=58) | 39% (29 of 74) | n/a | 39% | 97 d | 91 d | verdict; hit rate -13 points |
| job-ads-se-equipment | PARTIAL | PARTIAL | 60% (n=5) | 80% (4 of 5) | n/a | 80% | 338 d | 36 d | hit rate +20 points; lead -302 days |
| jp-hospital-budget-device-clauses | PARTIAL to PROVEN | PARTIAL | 67% (n=21) | 58% (14 of 24) | 10% | n/a | 144 d | 118 d | hit rate -9 points; lead -26 days |
| jp-national-pre-tender-notices | PROVEN (Japan) | PARTIAL | 76% (n=383) | 90% (91 of 101) | n/a | n/a | 131 d | 76 d | verdict; hit rate +14 points; lead -55 days |
| maintenance-end-device-service-notices | DEAD | DEAD | 33% (n=2777) | 46% (248 of 535) | n/a | 42% | n/a | 160 d | hit rate +13 points |
| market-court-annulments | PARTIAL | PARTIAL | 17% (n=70) | 56% (35 of 62) | n/a | 47% | 102 d | 62 d | hit rate +39 points; lead -40 days |
| medtech-planners-pairs | PARTIAL | DEAD | n/a | 100% (25 of 25) | n/a | 84% | 120 d | 49 d | verdict; lead -71 days |
| medtech-planners-planning-notices | PARTIAL | DEAD | 53% (n=105) | 24% (65 of 273) | 49% | 23% | 120 d | 174 d | verdict; hit rate -29 points; lead +54 days; baseline -25 points |
| meetings-fi-spoken-tender-plans | PARTIAL | DEAD | 33% (n=39) | 87% (13 of 15) | 0% | 79% | 95 d | 33 d | verdict; hit rate +54 points; lead -62 days; baseline +79 points |
| nl-utrecht-university-tender-calendar | PROVEN | PARTIAL | 69% (n=49) | 81% (21 of 26) | n/a | 30% | 122 d | 103 d | verdict; hit rate +12 points; lead -19 days |
| pl-eu-fund-selection-lists | PROVEN (backward), PARTIAL as watchlist | PARTIAL | 9% (n=2084) | 5% (48 of 931) | n/a | 84% | 212 d | 186 d | verdict; hit rate -3 points |
| portal-lag-exhaust-pairs | PARTIAL | PARTIAL | n/a | 100% (7 of 7) | n/a | 86% | 122 d | 3 d | lead -119 days |
| pt-charge-authorisations-devices | PARTIAL | DEAD | 37% (n=82) | 47% (65 of 139) | 24% | 44% | 98 d | 114 d | verdict; hit rate +10 points; lead +16 days; baseline +20 points |
| purchase-invoices-consultant-start | PARTIAL | PARTIAL | 8% (n=79) | 0% (0 of 67) | 6% | 0% | 56 d | n/a | hit rate -8 points; baseline -6 points |
| radiation-regulator-asn-plan-letters | PARTIAL | PARTIAL | 33% (n=15) | 0% (0 of 43) | n/a | 2.7% | 174 d | n/a | hit rate -33 points |
| radiation-regulator-pairs | PARTIAL | PARTIAL | n/a | 25% (1 of 4) | n/a | 24% | 174 d | 11 d | lead -163 days |
| recurrence-bt95-next-tender-wording | PROVEN | PROVEN | 64% (n=603) | 66% (549 of 835) | 50% | 41% | 344 d | 357 d | baseline -9 points |
| se-halland-procurement-plan | PROVEN | PARTIAL | 22% (n=55) | 48% (64 of 134) | n/a | 33% | 292 d | 246 d | verdict; hit rate +26 points; lead -46 days |
| se-skane-procurement-plan | PROVEN | PARTIAL | 55% (n=56) | 64% (36 of 56) | n/a | 43% | 273 d | 200 d | verdict; hit rate +9 points; lead -72 days |
| se-vgr-procurement-plan-2026 | PROVEN | PARTIAL | 63% (n=35) | 61% (42 of 69) | n/a | 48% | 203 d | 110 d | verdict; lead -93 days |
| supplier-exit-owners | PARTIAL | PARTIAL | 14% (n=70) | 29% (4 of 14) | 12% | 40% | 580 d | 395 d | hit rate +15 points; lead -184 days; baseline +28 points |
| ted-mirror-bt95-stated-year | PARTIAL | PARTIAL | 43% (n=1072) | 71% (757 of 1,072) | n/a | 63% | 408 d | 330 d | hit rate +28 points; lead -78 days |
| tw-public-review-of-tender-documents | PROVEN | PARTIAL | 91% (n=98) | 82% (102 of 125) | n/a | n/a | 18 d | 18 d | verdict; hit rate -9 points |
| uk-pipeline-notices-medlab | PROVEN | PROVEN | 22% (n=484) | 18% (57 of 324) | n/a | n/a | 185 d | 181 d | hit rate -4 points |
| uk-research-equipment-grants | PARTIAL | PARTIAL | n/a (n=176) | 26% (32 of 123) | n/a | n/a | 76 d | 106 d | lead +30 days |
| vn-contractor-selection-plans-medical-equipment | PROVEN (Vietnam), PARTIAL (Brazil) | PARTIAL | 93% (n=89) | 78% (69 of 89) | n/a | n/a | 3 d | 5 d | verdict; hit rate -15 points |
| wb-procurement-plan-lines-medical | PROVEN (backward), forward modest | PARTIAL | 27% | 6% (21 of 360) | n/a | 32% | 44 d | 70 d | verdict; hit rate -21 points; lead +26 days |

Why figures move, in general: (1) the bench counts only tender calls, never awards or direct awards; (2) the tender must come strictly after the signal and must not be the signal's own procedure; (3) only signals whose window has closed inside the tender corpus are scored; (4) the baseline is the same organisations on random days, which is harder to beat than a baseline of all organisations; (5) estimated dates are scored at their latest possible day.

## Traces where the bench agrees with the stated figures (22)

care-queues-pairs, citation-census-pairs, citation-waves-pairs, contract-expiry-fi-48-months, council-audio-pairs, de-federal-grant-numbers-equipment, device-age-recalls-pairs, facility-pipeline-new-build-notices, fi-board-council-decisions-pairs, hta-coverage-pairs, infra-failures-fi-buildings, inhouse-10pct-pairs, inhouse-loss-pairs, recurrence-bt95-any-dated-text, satellite-groundworks-hospitals, se-uppsala-university-procurement-plan, sk-eu-fund-grant-approvals, stock-releases-pairs, uk-pipeline-notices-all, us-dhs-acquisition-forecast, winners-curse-control-normal-awards, winners-curse-no-winner

