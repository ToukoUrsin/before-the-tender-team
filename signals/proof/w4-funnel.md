# w4-funnel: every tender in Viran's sample, and what was public before it

Lane w4-funnel, wave 4. Built 2026-11-28 22:37 UTC. Numbers are counts of procedures, not notices.

## The result in short

- Viran's sample has 8,615 procedures with a call notice. We checked every one against every signal we have.
- **678 (7.9%)** had the buyer's own prior notice or market consultation, tied to the call by an identifier or the same procedure.
- **652 more (7.6%)** had no such notice, but one of our other signals was public before the call with an exact identifier. Median warning 182 days; 572 of all 717 procedures with such a signal had 30 days or more.
- Of these 652, 478 rest on a date the source shows as a publication date (median warning 109 days, 337 with 30+ days). The other 174 rest on a register date (approval, signing or code-generation day), marked "estimated" in the data.
- 2,445 (28.4%) had only soft signals (same buyer and same object, or a named building). These are leads, not proof, and are kept out of the headline.
- 4,840 (56.2%) had nothing we can show.
- Medical and lab: 2,574 procedures, 214 with the buyer's own notice, **270 more (10.5%)** with a strong signal of ours, median warning 297 days.
- Forward, on all of TED since July 2024 (bench, every signal counted): 40% of prior notices (11,047 of 27,924) and 16% of market consultations (117 of 753) get an exactly linked call within a year: both PROVEN. Failed tenders: 4.1%, median warning 18 days: PARTIAL.
- New in this lane: the buyer's own reference number (TED field BT-22) links an earlier notice to the call when no form field does. It lifts the consultation link from 2.9% to 16% and the prior-notice link from 32% to 40%.

## What "strong" and "soft" mean here

- **Strong** = the signal and the call share an exact identifier (a notice number, a project or grant code, a plan line number, the buyer's own reference number), or they are the same procedure in the source system. Both ends are dated and the signal is at least 1 day earlier.
- **Soft** = same organisation and same object by a rule (same buyer, same product class, similar title, or a named building). Useful for sales, but the audit found such joins can be wrong, so they never enter the headline.
- A signal that is the same document as the call, or dated on or after the call, is dropped. Signals whose date we could not show are listed as "undated" and not counted.
- The call date is the earliest call notice of the procedure in the dataset or on TED.

## Files

- `hackathon/explorer/data/funnel.json` (the site build moves it to `/bulk3/runs/prompthack-viran/w4-explorer/lane-inputs/`; a copy stays in `/bulk2/runs/prompthack-viran/work/w4-funnel/out/`): one row per procedure (id, country, sector, bucket, best signal, lead), bucket and signal titles, all counts. Shape fits the site wall.
- `hackathon/explorer/data/funnel_detail.json`: per procedure id, country, sector, buyer, title, date, url and signals[] with type, family, date, lead, url, join, strength, token, bundle.
- `hackathon/signals/proof/w4-funnel-pairs.csv`: every strong, typed pair with an address: 2,186 rows on 1,311 procedures. 1,008 have a bundle (both pages saved, quotes checked). For the rest the signal address was fetched once on 2026-11-28: 1,152 answered HTTP 200 (463 with the identifier in the page text; the others are PDFs or script-built pages, not quote-checked), 26 did not answer or gave an error. The status of each address is in the row.
- Work files and scripts: `/bulk2/runs/prompthack-viran/work/w4-funnel/` (scripts/, out/tables.md, out/counts.json, parts/, sections/).

### Headline (strong joins only)

| Scope | Procedures | Buyer's own prior notice (strong) | Our strong signal, no prior notice | Our strong signal (any) | Soft signals only | Nothing | Median lead of our strong signal, days | of which 30+ days |
|---|---|---|---|---|---|---|---|---|
| All procedures | 8615 | 678 | 652 | 717 | 2445 | 4840 | 182 | 572 |
| Procedures with tender documents in the sample | 5618 | 437 | 566 | 621 | 1505 | 3110 | 201 | 504 |
| Calls since Dec 2025 | 6736 | 606 | 619 | 682 | 2041 | 3470 | 188.5 | 550 |
| Medical and lab | 2574 | 214 | 270 | 296 | 890 | 1200 | 297.0 | 256 |

### By sector

| Scope | Procedures | Buyer's own prior notice (strong) | Our strong signal, no prior notice | Our strong signal (any) | Soft signals only | Nothing | Median lead of our strong signal, days | of which 30+ days |
|---|---|---|---|---|---|---|---|---|
| it | 1695 | 144 | 147 | 165 | 436 | 968 | 121 | 119 |
| medical | 1546 | 156 | 148 | 165 | 638 | 604 | 275 | 139 |
| construction | 1361 | 90 | 71 | 81 | 375 | 825 | 186 | 65 |
| other | 1148 | 69 | 68 | 72 | 154 | 857 | 155.5 | 62 |
| lab | 1028 | 58 | 122 | 131 | 252 | 596 | 327 | 117 |
| services | 936 | 100 | 17 | 18 | 318 | 501 | 32.0 | 10 |
| transport | 398 | 35 | 31 | 35 | 125 | 207 | 111 | 21 |
| energy | 270 | 17 | 36 | 37 | 66 | 151 | 100 | 29 |
| furniture | 233 | 9 | 12 | 13 | 81 | 131 | 68 | 10 |

### By country

| Scope | Procedures | Buyer's own prior notice (strong) | Our strong signal, no prior notice | Our strong signal (any) | Soft signals only | Nothing | Median lead of our strong signal, days | of which 30+ days |
|---|---|---|---|---|---|---|---|---|
| FI | 1239 | 147 | 30 | 46 | 488 | 574 | 77.5 | 34 |
| NO | 847 | 39 | 29 | 37 | 300 | 479 | 64 | 25 |
| PT | 644 | 2 | 8 | 9 | 141 | 493 | 185 | 7 |
| FR | 562 | 3 | 0 | 0 | 118 | 441 |  | 0 |
| SE | 446 | 9 | 4 | 4 | 187 | 246 | 273.5 | 4 |
| PL | 436 | 36 | 130 | 132 | 163 | 107 | 110.5 | 94 |
| ES | 380 | 36 | 4 | 4 | 74 | 266 | 684.0 | 4 |
| DE | 305 | 21 | 8 | 9 | 86 | 190 | 98 | 7 |
| IT | 305 | 5 | 67 | 67 | 23 | 210 | 475 | 62 |
| LT | 255 | 2 | 50 | 50 | 109 | 94 | 397.5 | 50 |
| DK | 248 | 51 | 15 | 24 | 87 | 95 | 34.0 | 14 |
| RO | 233 | 14 | 19 | 19 | 56 | 144 | 369 | 17 |
| CZ | 232 | 5 | 44 | 44 | 69 | 114 | 595.5 | 44 |
| EL | 230 | 1 | 155 | 155 | 8 | 66 | 77 | 93 |
| HU | 217 | 104 | 10 | 14 | 32 | 71 | 625.5 | 14 |
| NL | 214 | 11 | 6 | 6 | 86 | 111 | 641.0 | 6 |
| IE | 206 | 2 | 0 | 0 | 69 | 135 |  | 0 |
| HR | 204 | 3 | 5 | 5 | 35 | 161 | 181 | 5 |
| BE | 203 | 12 | 0 | 0 | 25 | 166 |  | 0 |
| EE | 198 | 3 | 0 | 0 | 57 | 138 |  | 0 |
| LV | 196 | 109 | 10 | 33 | 15 | 62 | 377 | 33 |
| SI | 195 | 0 | 0 | 0 | 49 | 146 |  | 0 |
| SK | 188 | 0 | 55 | 55 | 61 | 72 | 424 | 55 |
| GB | 140 | 46 | 0 | 0 | 0 | 94 |  | 0 |
| CY | 99 | 1 | 0 | 1 | 40 | 58 | 454 | 1 |
| LU | 61 | 2 | 0 | 0 | 7 | 52 |  | 0 |
| BG | 50 | 1 | 3 | 3 | 34 | 12 | 278 | 3 |
| AT | 25 | 6 | 0 | 0 | 7 | 12 |  | 0 |
| IS | 23 | 4 | 0 | 0 | 5 | 14 |  | 0 |
| CH | 20 | 0 | 0 | 0 | 8 | 12 |  | 0 |
| MT | 8 | 0 | 0 | 0 | 5 | 3 |  | 0 |
| INTL | 6 | 3 | 0 | 0 | 1 | 2 |  | 0 |

### By signal type

| Signal | Strength | Procedures | Median lead, days | Quartiles | 30+ days | Top countries | Sectors |
|---|---|---|---|---|---|---|---|
| Buyer's own prior notice | strong | 445 | 88 | 49 to 145 | 390 | FI 89, LV 71, DK 51, GB 46, PL 36, ES 36 | medical 97, it 86, services 86, construction 69, other 39, transport 25, lab 25, energy 13, furniture 5 |
| Market consultation | strong | 361 | 67 | 35 to 132 | 292 | HU 104, LV 87, FI 86, GB 41, NO 21, RO 11 | medical 91, it 89, lab 43, other 41, construction 37, services 32, transport 15, energy 7, furniture 6 |
| Project code in a public register | strong | 252 | 387.0 | 167 to 676 | 244 | IT 60, CZ 44, SK 43, EL 37, PL 27, HU 9 | lab 63, it 58, medical 53, other 30, construction 22, energy 10, transport 9, furniture 5, services 2 |
| Line in a procurement or investment plan | strong | 252 | 34.0 | 8 to 137 | 128 | EL 129, PL 104, FI 19 | it 70, medical 62, lab 33, construction 29, other 23, energy 16, transport 11, services 5, furniture 3 |
| Grant with a code | strong | 142 | 425.0 | 164 to 678 | 142 | LT 50, LV 33, RO 15, HU 14, SK 6, PL 5 | medical 38, lab 38, construction 19, it 18, other 12, energy 8, transport 6, furniture 2, services 1 |
| Budget commitment decision for the purchase | strong | 67 | 21 | 11 to 84 | 30 | EL 67 | it 20, medical 16, lab 8, energy 7, construction 6, other 6, transport 2, services 2 |
| Cancelled earlier tender for the same purchase | strong | 66 | 31.5 | 13 to 61 | 35 | DK 22, FI 16, NO 14, NL 4, DE 3, RO 3 | it 16, medical 15, transport 7, construction 6, services 5, lab 5, other 5, energy 4, furniture 3 |
| Line in a public works or purchase programme | strong | 65 | 245 | 125 to 480 | 61 | EL 51, IT 14 | lab 18, it 15, medical 14, energy 6, construction 5, other 4, transport 3 |
| Council or board decision | strong | 58 | 101.5 | 7 to 339 | 38 | EL 46, SK 7, PT 4, NL 1 | medical 20, it 18, lab 7, other 4, construction 4, transport 2, energy 2, services 1 |
| Other | strong | 23 | 133 | 35 to 220 | 18 | NO 20, ES 2, DE 1 | it 8, lab 3, services 3, other 3, transport 2, construction 2, medical 1, energy 1 |
| Earlier tender with a lot left without a winner | strong | 17 | 32 | 25 to 62 | 10 | DK 8, PL 3, DE 2, FI 1, RO 1, HR 1 | it 5, medical 3, energy 2, construction 2, lab 1, furniture 1, other 1, services 1, transport 1 |
| Earlier step of the same building | strong | 11 | 381 | 142 to 889 | 11 | FI 5, NO 3, NL 1, DE 1, PL 1 | construction 7, medical 2, other 1, furniture 1 |
| Earlier contract for the same thing (award, stated end) | strong | 2 | 207.5 | 186 to 229 | 2 | FI 2 | it 2 |
| Recurrence wording or buying rhythm | soft | 1626 | 115.0 | 55 to 270 | 1616 | FI 249, NO 169, PL 148, SE 140, PT 89, LT 84 | medical 468, it 305, lab 218, construction 208, services 192, other 94, transport 81, energy 42, furniture 18 |
| Buyer's own prior notice | soft | 935 | 237 | 125 to 328 | 886 | NO 239, FI 218, LV 95, DK 79, SE 57, ES 45 | medical 241, it 193, construction 172, services 119, lab 73, other 57, transport 47, furniture 19, energy 14 |
| Cancelled earlier tender for the same purchase | soft | 453 | 63 | 22 to 192 | 308 | FI 77, PL 50, NO 34, LT 32, SE 26, HU 26 | medical 128, services 73, it 68, construction 53, transport 43, lab 36, other 33, energy 15, furniture 4 |
| Earlier contract for the same thing (award, stated end) | soft | 390 | 465.5 | 320 to 820 | 389 | PL 89, PT 46, ES 30, LT 27, FI 24, FR 21 | medical 114, services 83, it 55, construction 36, other 28, energy 28, transport 23, lab 17, furniture 6 |
| Market consultation | soft | 258 | 155.0 | 78 to 247 | 248 | FI 177, NL 28, NO 23, CZ 13, IE 5, SE 3 | medical 103, it 41, construction 36, services 28, lab 23, other 14, transport 7, furniture 5, energy 1 |
| Earlier tender with a lot left without a winner | soft | 196 | 247.5 | 145 to 323 | 183 | PL 58, RO 25, LT 17, FI 11, SI 10, PT 10 | medical 125, services 24, it 11, lab 9, transport 8, construction 7, other 6, energy 5, furniture 1 |
| Earlier step of the same building | soft | 170 | 604.5 | 307 to 919 | 167 | FI 86, NO 22, FR 16, DE 15, DK 6, SE 5 | construction 72, furniture 45, medical 14, other 14, it 9, lab 7, energy 4, transport 3, services 2 |
| Line in a procurement or investment plan | soft | 68 | 333.0 | 145 to 679 | 63 | FI 43, NO 9, SE 7, DK 6, DE 2, NL 1 | medical 26, construction 12, lab 11, it 7, services 6, energy 3, other 2, furniture 1 |
| Other | soft | 57 | 236 | 77 to 612 | 52 | FI 23, NO 8, DK 6, NL 6, SI 6, SE 3 | medical 21, construction 10, it 8, lab 7, furniture 4, other 3, services 3, transport 1 |
| Council or board decision | soft | 30 | 514.0 | 187 to 683 | 28 | FI 14, DK 7, NO 3, SE 2, EE 2, NL 1 | construction 15, medical 5, it 3, furniture 2, other 2, transport 1, energy 1, services 1 |
| Grant with a code | soft | 21 | 582 | 384 to 870 | 20 | FI 17, LT 2, FR 1, IE 1 | construction 7, lab 6, other 3, it 2, transport 2, energy 1 |
| Permit for the same building | soft | 21 | 344 | 98 to 552 | 19 | FI 21 | furniture 8, construction 6, medical 3, services 2, other 1, it 1 |
| Line in a public works or purchase programme | soft | 6 | 2852.0 | 549 to 3902 | 6 | NO 3, DK 2, FI 1 | medical 3, construction 2, lab 1 |


## Signal by signal

### Buyer's own prior notice: KEEP

- Where public: TED planning notices, Hilma, Doffin, UK Find a Tender, national portals.
- Rule: If a buyer publishes a prior information notice, expect the call that names that notice, shares its procedure, or carries the same buyer reference number.
- Numbers in the sample: strong on 445 procedures (median lead 88 days, 390 with 30+ days); soft on 935 procedures (median 237 days).
- Three exact joins exist: the call's form field names the notice (TED fields "previous planning" and "previous notice"), the dataset or the portal keeps both under one procedure, or both carry the same buyer reference number (TED field BT-22). The reference-number join is new in this lane and gives 92 procedures.
- What a supplier does: read the notice, ask for the market dialogue, prepare references before the call.
- What to tune: the soft version (same buyer, same 4-digit product class, 365 days) fires on 935 procedures but cannot say which purchase it is. Keep it as a lead only.
- Who else sees it: every tender service that reads TED. This is the baseline, not our edge.
- Forward test on all of TED: 40% of prior notices get a linked call within a year (bench PROVEN, 11,047 of 27,924), median 50 days.

### Market consultation: KEEP

- Where public: TED consultation notices, Hilma, Doffin, Hungarian EKR, UK market engagement notices.
- Rule: If a buyer consults the market, expect the call under the same reference number or procedure.
- Numbers in the sample: strong on 361 procedures (median lead 67 days, 292 with 30+ days); soft on 258 procedures (median 155.0 days).
- What a supplier does: answer the consultation. It is the one moment the specification can still change.
- What to tune: nothing for the exact join. The soft join (same buyer, same product group) is a lead only.
- Who else sees it: services that read these notice types. Few link them to the later call.
- Forward test on all of TED: 16% of consultations get a linked call within a year (bench PROVEN, 117 of 753), median 113 days. Almost all of it comes from the reference number, not from the form field.

### Cancelled or failed earlier tender: PARTIAL

- Where public: TED result notices with no winner, withdrawal notices, Hilma and Doffin cancellation notices.
- Rule: If a tender fails as a whole, expect the same buyer to call again and name the failed procedure or reuse its reference number.
- Numbers in the sample: strong on 66 procedures (median lead 31.5 days, 35 with 30+ days); soft on 453 procedures (median 63 days).
- The signal date is the day the failure is published, not the day of the first call. With that date the warning is short.
- What a supplier does: call the buyer the day the failure is published. The need is still there and the specification is known.
- What to tune: the soft join (same buyer, same product group, similar title) fires on 453 procedures; an exact join exists for only 66. Earlier write-ups counted the soft join in the headline. This lane does not.
- Who else sees it: anyone reading result notices. The link to the new call is rarely made.
- Forward test on all of TED: 4.1% of failed tenders get a linked new call within a year (bench PARTIAL, 1,651 of 40,412), median 18 days.

### Earlier tender with a lot left without a winner: DEAD as a strong signal, soft lead only

- Where public: TED result notices.
- Rule: If some lots find no winner, expect a new call for those lots.
- Numbers in the sample: strong on 17 procedures (median lead 32 days, 10 with 30+ days); soft on 196 procedures (median 247.5 days).
- An exact link exists for 17 procedures only. The soft version fires on 196 and stays a lead.

### Earlier contract for the same thing: DEAD as a strong signal, soft lead only

- Where public: TED award notices with a stated end date.
- Rule: If an award notice states when the contract ends, expect the next call around that date.
- Numbers in the sample: strong on 2 procedures (median lead 207.5 days, 2 with 30+ days); soft on 390 procedures (median 465.5 days).
- Calls almost never name the contract they replace: 2 procedures. The soft version (same buyer, same product class, similar title, call near the stated end) fires on 390.
- What to tune: the window around the stated end date; see the contract-end cards of the other lanes.

### Recurrence wording or buying rhythm: SOFT only

- Where public: TED field BT-95 and the buyer's own history.
- Rule: If a notice says the purchase will recur, or the buyer bought the same class at the same time in two earlier years, expect the next call.
- Numbers in the sample: strong on 0 procedures (median lead n/a days, 0 with 30+ days); soft on 1626 procedures (median 115.0 days).
- No identifier can exist for this signal. It fires on 1626 procedures. It is a calendar reminder, not proof.

### Project code in a public register: KEEP

- Where public: OpenCUP (IT), EU-fund lists of operations (CZ, SK, PL, EL, PT), Diavgeia.
- Rule: If a project is registered with a code, expect the call that quotes the same code.
- Numbers in the sample: strong on 252 procedures (median lead 387.0 days, 244 with 30+ days); soft on 0 procedures (median n/a days).
- Largest sources (procedures): it-cup 60, cz-list-of-operations 44, sk-itms21 41, gr-mis-diavgeia 37, sibling-code 28, w3-codes-wide 28, pl-eu-selection-lists 18, pt-2030 5.
- Countries: IT 60, CZ 44, SK 43, EL 37, PL 27, HU 9.
- What a supplier does: watch the register for new codes or lines of the buyers and product classes it sells to; the code says who will buy and with what money.
- Who else sees it: the registers are open, but tender services do not join them to calls.
- Rules per register, what failed and worked cases are in the slice sections below.
- A code that is years old says who will buy and with what money, not when. Register dates for IT CUP and SK are generation or approval dates, marked "estimated".

### Grant with a code: KEEP

- Where public: Grant registers (LT, LV, RO, HU, EE, ES, DE, EU portals).
- Rule: If a grant is published with a number, expect the call that quotes the number.
- Numbers in the sample: strong on 142 procedures (median lead 425.0 days, 142 with 30+ days); soft on 21 procedures (median 582 days).
- Largest sources (procedures): lt-esinvesticijos 43, lv-cfla 33, eu-grant-number 31, ro-smis 11, hu-palyazat 9, interreg 8, bg-umis 3, es-eqc 2.
- Countries: LT 50, LV 33, RO 15, HU 14, SK 6, PL 5.
- What a supplier does: watch the register for new codes or lines of the buyers and product classes it sells to; the code says who will buy and with what money.
- Who else sees it: the registers are open, but tender services do not join them to calls.
- Rules per register, what failed and worked cases are in the slice sections below.
- Most register dates here are approval or signing dates, marked "estimated". The grant was public at the latest then; the true publication day can be later.

### Line in a procurement or investment plan: KEEP

- Where public: KIMDIS purchase requests (EL), plan postępowań (PL), UK pipeline notices, buyer plans.
- Rule: If a plan line is published with a number, expect the call that quotes the number or sits in the same procedure.
- Numbers in the sample: strong on 252 procedures (median lead 34.0 days, 128 with 30+ days); soft on 68 procedures (median 333.0 days).
- Largest sources (procedures): el-kimdis-request 128, pl-plan-postepowan 104, buyer-calendar 19, el-diavgeia-annual-procurement-programme 6.
- Countries: EL 129, PL 104, FI 19.
- What a supplier does: watch the register for new codes or lines of the buyers and product classes it sells to; the code says who will buy and with what money.
- Who else sees it: the registers are open, but tender services do not join them to calls.
- Rules per register, what failed and worked cases are in the slice sections below.
- Two very different sources sit here. Polish plan lines lead by a median of about 80 days. Greek purchase requests (KIMDIS) are registered a median of about 2 weeks before the call: exact, but short.

### Line in a public works or purchase programme: KEEP

- Where public: Greek public investment programme codes, Italian CUI programme lines.
- Rule: If a programme line has a code, expect the call that quotes it.
- Numbers in the sample: strong on 65 procedures (median lead 245 days, 61 with 30+ days); soft on 6 procedures (median 2852.0 days).
- Largest sources (procedures): gr-pde-diavgeia 47, it-cui 14, el-diavgeia-inclusion-decision 11, el-diavgeia-grant-approval 1.
- Countries: EL 51, IT 14.
- What a supplier does: watch the register for new codes or lines of the buyers and product classes it sells to; the code says who will buy and with what money.
- Who else sees it: the registers are open, but tender services do not join them to calls.
- Rules per register, what failed and worked cases are in the slice sections below.

### Budget commitment decision: PARTIAL

- Where public: Diavgeia (EL).
- Rule: If the buyer publishes the decision that commits the money, expect the call that cites the decision number.
- Numbers in the sample: strong on 67 procedures (median lead 21 days, 30 with 30+ days); soft on 0 procedures (median n/a days).
- Largest sources (procedures): el-diavgeia-budget-commitment 67.
- Countries: EL 67.
- What a supplier does: watch the register for new codes or lines of the buyers and product classes it sells to; the code says who will buy and with what money.
- Who else sees it: the registers are open, but tender services do not join them to calls.
- Rules per register, what failed and worked cases are in the slice sections below.
- Exact but short: the money is committed days or weeks before the call. Good as a last-minute alert, not as early warning. Hence PARTIAL.

### Council or board decision: KEEP

- Where public: Diavgeia approval decisions, Slovak government resolutions, Portuguese official journal, municipal case files.
- Rule: If a body approves a purchase in a numbered decision, expect the call that cites the number.
- Numbers in the sample: strong on 58 procedures (median lead 101.5 days, 38 with 30+ days); soft on 30 procedures (median 514.0 days).
- Largest sources (procedures): el-diavgeia-approval-decision 46, sk-government-resolution 7, pt-official-journal-spending-authorisation 4, nl-rws-inkoopplanning 1.
- Countries: EL 46, SK 7, PT 4, NL 1.
- What a supplier does: watch the register for new codes or lines of the buyers and product classes it sells to; the code says who will buy and with what money.
- Who else sees it: the registers are open, but tender services do not join them to calls.
- Rules per register, what failed and worked cases are in the slice sections below.
- Greek approval decisions carry most of this. No strong council or board decision was found in the Nordic countries: the calls do not cite the decision number.

### Earlier step of the same building: PARTIAL

- Where public: Earlier notices for the same building: design, works, demolition, fit-out.
- Rule: If a design or works notice names a building, expect the later works or fit-out call for it.
- Numbers in the sample: strong on 11 procedures (median lead 381 days, 11 with 30+ days); soft on 170 procedures (median 604.5 days).
- Largest sources (procedures): project-number-in-earlier-notice 9, earlier-call-quoted-by-call 1, doffin-earlier-notice-quoted 1.
- Countries: FI 5, NO 3, NL 1, DE 1, PL 1.
- What a supplier does: watch the register for new codes or lines of the buyers and product classes it sells to; the code says who will buy and with what money.
- Who else sees it: the registers are open, but tender services do not join them to calls.
- Rules per register, what failed and worked cases are in the slice sections below.
- Exact only when the later call quotes the earlier notice number or a project number. By building name alone, fewer than 4 in 10 machine matches were the same building, so those stay soft.

### Permit for the same building: SOFT only

- Where public: Finnish energy certificates and permits.
- Rule: If a permit names a public building, expect the fit-out or works call.
- Numbers in the sample: strong on 0 procedures (median lead n/a days, 0 with 30+ days); soft on 21 procedures (median 344 days).
- No strong row in the sample.
- No country with a strong row.
- What a supplier does: watch the register for new codes or lines of the buyers and product classes it sells to; the code says who will buy and with what money.
- Who else sees it: the registers are open, but tender services do not join them to calls.
- Rules per register, what failed and worked cases are in the slice sections below.
- No call in the sample quotes a permit number. Named-building matches only.

## Forward test on all of TED (bench)

The table above looks backward from Viran's calls. The bench looks forward: it takes every signal of a kind since 2024-07-01, hit or not, and asks how often an exactly linked call follows within 365 days. The tender side is every TED call notice from 2024-07-01 to 2026-11-27 that names an earlier notice in its form fields (48,198 calls) or carries the buyer reference number of an earlier notice of the same buyer (12,639 calls); both lists come from the TED search API.

| Rule | Signal file | Bench verdict | Came true | Median lead, days | 30+ days | Baseline |
|---|---|---|---|---|---|---|
| Prior notice, then a call that names it | w4-funnel-pin-named-by-call | **PROVEN** | 8,866 of 27,924 (31.8%) | 46.0 | 68% | same buyers, any call: 96% after the signal vs 89% on random days |
| Prior notice, then a call under the same buyer reference number | w4-funnel-pin-same-reference-call | **PROVEN** | 5,206 of 27,924 (18.6%) | 60.0 | 84% | same buyers, any call: 96% after the signal vs 89% on random days |
| Prior notice, then a call with either link | w4-funnel-pin-linked-call | **PROVEN** | 11,047 of 27,924 (39.6%) | 50.0 | 71% | same buyers, any call: 96% after the signal vs 89% on random days |
| Market consultation, then a call that names it | w4-funnel-consultation-named-by-call | **PARTIAL** | 22 of 753 (2.9%) | 102.5 | 100% | same buyers, any call: 92% after the signal vs 88% on random days |
| Market consultation, then a call under the same buyer reference number | w4-funnel-consultation-same-reference-call | **PROVEN** | 105 of 753 (13.9%) | 115.0 | 95% | same buyers, any call: 92% after the signal vs 88% on random days |
| Market consultation, then a call with either link | w4-funnel-consultation-linked-call | **PROVEN** | 117 of 753 (15.5%) | 113.0 | 96% | same buyers, any call: 92% after the signal vs 88% on random days |
| Failed tender (no winner at all, or withdrawn), then a call that names it | w4-funnel-failed-named-by-new-call | **PARTIAL** | 514 of 40,412 (1.3%) | 17.0 | 37% | same buyers, any call: 96% after the signal vs 88% on random days |
| Failed tender (no winner at all, or withdrawn), then a call under the same buyer reference number | w4-funnel-failed-same-reference-call | **PARTIAL** | 1,196 of 40,412 (3.0%) | 18.0 | 36% | same buyers, any call: 96% after the signal vs 88% on random days |
| Failed tender (no winner at all, or withdrawn), then a call with either link | w4-funnel-failed-linked-call | **PARTIAL** | 1,651 of 40,412 (4.1%) | 18.0 | 36% | same buyers, any call: 96% after the signal vs 88% on random days |
| Lots without a winner, then a call that names it | w4-funnel-no-winner-lots-named-by-new-call | **PARTIAL** | 103 of 24,059 (0.4%) | 28.0 | 48% | same buyers, any call: 96% after the signal vs 91% on random days |
| Lots without a winner, then a call under the same buyer reference number | w4-funnel-no-winner-lots-same-reference-call | **PARTIAL** | 289 of 24,059 (1.2%) | 35.0 | 56% | same buyers, any call: 96% after the signal vs 91% on random days |
| Lots without a winner, then a call with either link | w4-funnel-no-winner-lots-linked-call | **PARTIAL** | 385 of 24,059 (1.6%) | 34.0 | 54% | same buyers, any call: 96% after the signal vs 91% on random days |

What the forward test says (every signal since 2024-07-01 counted, hit or not; window 365 days):

- **Prior notice: PROVEN.** 27,924 TED prior notices could be scored. A call that names the notice followed for 8,866 (32%), median warning 46 days. A call under the same buyer reference number followed for 5,206 (19%), median 60 days. Either link: **11,047 (40%)**, median 50 days, 71% with 30 days or more. Before the cut date 39% (7,602 of 19,569), after it 41% (3,445 of 8,355).
- **Market consultation: PROVEN once the reference number is used.** Named by the call: 22 of 753 (2.9%). Same reference number: 105 (14%). Either: **117 of 753 (16%)**, median warning 113 days, 96% with 30 days or more. Buyers do not fill the form field for a consultation, but they keep their reference number.
- **Failed tender, then a new call: PARTIAL, and short.** Named: 514 of 40,412 (1.3%). Same reference: 1,196 (3.0%). Either: 1,651 (4.1%), median 18 days. Two bench checks fail (hit rate, lead). Real, exact, but rare and fast.
- **Lots without a winner, then a new call: PARTIAL, near dead.** Either link: 385 of 24,059 (1.6%), median 34 days.
- The placebo check holds everywhere: at most 5 of 16,907 linked numbers were already in a call on or before the signal date.
- The baseline column says little here. These buyers publish some call in 92% to 96% of the windows anyway. The proof is the identifier, not the timing.
- These rates are floors. A call that follows without naming the notice and under a new reference number is not counted. The cards with the same-buyer join (ted-prior-notices, market-consultation-notices, cancelled-tenders-same-object) give the ceiling.
- In Viran's sample the bench finds the same picture: of 5,063 in-scope calls, 334 were caught by a linked prior notice (214 by the named link alone); 34 of 1,331 by a linked consultation; 58 of 8,956 by a linked failed tender.

How the reference-number index was built: the TED search API gave the buyer reference number (field BT-22) for 1,976,478 planning, consultation, call and result notices from 2024-07-01 to 2026-11-27. 1,455,041 carry a usable number (at least 5 characters and 3 digits, at least 3 different digits, not a bare year or running number). 27,128 of 50,478 planning notices have none, so they can never hit by this link. A number used by more than 3 call procedures of one buyer is ignored. 12,535 calls are linked to an earlier notice of the same buyer under the same number (planning 10,115, consultation 443, failed as a whole 2,564, failed lots 598). The rule on different digits was added at 22:30 UTC after the hand read (see "Hand check of the PROVEN cards"); the 8 cards that use the reference number were scored again with it.

## Hand check of the PROVEN cards

The lead asked at 22:15 UTC that every PROVEN card be read by hand before the final. This lane has 5 PROVEN cards: prior notice named by the call, prior notice with the same reference number, prior notice linked either way, consultation with the same reference number, consultation linked either way. The two "linked" cards are the union of the other two kinds, so the read covers them.

- **Hits read by hand: 84** (random draws from the card's own hits): 20 prior-notice hits named by the call, 20 prior-notice hits linked only by the reference number, 22 consultation hits named by the call, 22 consultation hits linked by the reference number. For each, the title, product class and buyer of the earlier notice were compared with those of the call.
- **Same purchase: 80 of 84.** 3 of the 4 others are one signal counted through three call notices: a university's consultation on two compute clusters, named by its calls for the data-centre extension that houses them. A related purchase, not the same object. The fourth is a Madrid call published one day after the prior notice with a different title for the same citizen-service channels; it looks like the same purchase but the title does not prove it.
- **No name-inside-name joins.** The cards match buyers by national id (6,939 of 9,427) or exact name (2,488); none by key words or by a name inside another name.
- **Was the call already out before the signal?** This is the way an exact-link card could be wrong: a notice published in the middle of a running purchase. Measured on all hits: prior notice with the same reference number, 125 of 7,642 signals with a hit (1.6%) had a call under that number or in that procedure on or before the notice date; prior notice named by the call, 75 of 13,728 (0.5%); consultation, 3 of 275 (1.1%) and 0 of 80. Too few to move a verdict.
- **Tender file with early outliers (the lead's point a):** the added tender rows run evenly from 2024-07-01 to 2026-11-27 (1,400 to 2,100 a month), the same period as the signals. No stray early rows.
- **First-sighting rule (point b):** not used. Every notice is its own signal on its own publication date.
- **What the baseline says, plainly:** these buyers publish some call in 92 to 96% of windows anyway (88 to 91% on random days). The cards are PROVEN on the exact link and the lead, not on that lift. The link tells a supplier which call is coming, not that the buyer will buy something.
- **Failed tenders stay PARTIAL.** Under the same reference number the failed tender's own call is of course earlier (1,559 of 1,762); the card counts only a new call in another procedure after the failure notice.
- **The bundles were read too, and three wrong joins were found.** All 172 reference-number links in Viran's sample (129 procedures) were read by hand, title against title. Wrong: 2 Italian procedures where the "reference number" is a label of the purchasing platform ("101 - ..." and "11111 - ..."), shared by unrelated purchases (snow clearing against lab supplies; civil-protection vehicles against test strips), and 1 German procedure where a project number is shared by the trade packages of one building (cancelled doors and windows packages tied to the heating package). One Danish link (a 2024 notice on hazardous waste under the case number of a 2026 waste call) was doubtful. That is 3 of 129 procedures (2.3%), 11 of 172 links.
- **What was done about it.** A reference number with fewer than 3 different digits is no longer used, in the funnel and in the bench. The German and the Danish link were removed by hand. 7 bundles were withdrawn. The headline moved from 654 to 652 procedures. The 8 cards that use the reference number were scored again at 22:33 UTC: calls linked 12,639 to 12,535; prior notice linked 11,063 to 11,047 of 27,924 (still 40%); consultation unchanged (117 of 753); failed tender 1,665 to 1,651. All verdicts unchanged.
- **What may still be wrong.** On all of TED, the earlier notice and the linked call sit in a different product class (first two CPV digits) for 398 of 10,115 prior-notice links (3.9%), 48 of 443 consultation links (11%) and 189 of 3,162 failed-tender links (6%). A different class is not a different purchase (a consultation is often filed under a broader class, and 22 of 22 read by hand were the same purchase), but it bounds the doubtful share. If every one were wrong, the prior-notice card would fall from 40% to about 39% and the consultation card from 16% to about 14%, both still above the bench floor of 10%.
- **The soft bundles were read as well.** All 119 hit bundles with a soft join (same buyer and same object or named building) were read, title against title. 5 Norwegian ones were a different purchase of the same buyer (a planning notice on waste handling or wash sets tied to a call for surgical gloves; an alarm-service tender tied to a group life insurance call) and 1 Danish one was doubtful (a tank facility tied to a qualification system). All 6 were withdrawn and their signal rows were removed from the table. None of them was in the headline, which counts strong joins only.
- No caveat file was needed; no verdict changed. The same-reference and linked cards carry the 22:33 UTC score.

## Worked cases

Each case: what we saw, what we predicted, what happened. All have an evidence bundle with both pages saved and the quotes checked.

1. **Continuous kidney-therapy machines, University Clinical Hospital in Opole (PL, medical). Plan line, 273 days.**
   - Saw, 2026-01-12: the hospital's published procurement plan 2026/BZP 00021818 lists "Aparaty do terapii nerkozastępczej". [plan](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetNoticeQuery?noticeNumber=2026%2FBZP%2000021818%2F01%2FP)
   - Predicted: a call from this hospital that cites this plan number.
   - Happened, 2026-10-12: the call for the machines prints "Numer planu postępowań w BZP: 2026/BZP 00021818/09/P". [call](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/08df2834-9036-ba2f-5997-b200010645c9)
   - No prior notice existed. Bundle funnel-pl-plan-postepowan/W4FU-P-0508.
2. **X-ray diffractometer, ENEA (IT, lab). Project code, 1,716 days.**
   - Saw, 2022-02-01: project code CUP B82C22000020001 registered in OpenCUP. [register](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/B82C22000020001)
   - Predicted: purchases by ENEA quoting this code.
   - Happened, 2026-10-14: TED call 708179-2026 for the diffractometer quotes "CUP B82C22000020001". [call](https://ted.europa.eu/en/notice/-/detail/708179-2026)
   - A code this old says who will buy and with what money, not when. Bundle funnel-it-cup/W4FU-C-0048.
3. **Insulin pumps and glucose sensors, Servica Oy (FI, medical). One buyer reference number through the whole story, 318 days.**
   - Saw, 2025-06-12: request for information, TED 378219-2025, buyer reference 231_000665. A second one on 2025-09-22 (616818-2025). A failed tender result on 2025-11-20 (769539-2025). All three carry 231_000665. [first notice](https://ted.europa.eu/en/notice/-/detail/378219-2025)
   - Predicted: a call under reference 231_000665.
   - Happened, 2026-04-26: the call on the Finnish portal Hilma; on TED the next day as 285452-2026, "Internal identifier: 231_000665". [call](https://ted.europa.eu/en/notice/-/detail/285452-2026)
   - The call's form does not name the earlier notices. Only the reference number ties them. Bundle funnel-prior-notice-same-reference/W4FU-I-0092.
4. **Heart CT scanner for Gentofte Hospital, Region Hovedstaden (DK, medical). Prior notice named by the call, 97 days.**
   - Saw, 2026-03-03: planning notice 147331-2026. [notice](https://ted.europa.eu/en/notice/-/detail/147331-2026)
   - Happened, 2026-06-08: call 389549-2026 prints "Previous notice: 147331-2026". [call](https://ted.europa.eu/en/notice/-/detail/389549-2026)
   - This is the buyer's own warning; any TED reader has it. Bundle funnel-prior-notice-referenced/W4FU-T-0007.
5. **Heart-lung machines, Region Hovedstaden (DK, medical). Failed tender, new call 48 days later.**
   - Saw, 2026-08-03: result notice 536961-2026 for 8 heart-lung machines, no winner, buyer reference 26051395. [result](https://ted.europa.eu/en/notice/-/detail/536961-2026)
   - Predicted: a new call under the same reference.
   - Happened, 2026-09-20: the call on the buyer's tender portal; on TED on 2026-09-22 as 650309-2026, "Internal identifier: 26051395". [call](https://ted.europa.eu/en/notice/-/detail/650309-2026)
   - Bundle funnel-cancelled-predecessor-same-reference/W4FU-I-0022.
6. **Handheld Raman spectrometer, Croatian Customs (HR, medical and lab class). EU grant number, 1,479 days.**
   - Saw, 2022-09-28: EU grant 101079784 (customs control equipment fund) listed on the EU funding portal. [grant](https://ec.europa.eu/info/funding-tenders/opportunities/portal/screen/opportunities/projects-details/43251534/101079784/CCEI)
   - Happened, 2026-10-16: the national call quotes "Project 101079784". [call](https://eojn.hr/tender-eo/106096)
   - Bundle funnel-eu-grant-number/W4FU-C-0195.
7. **New Malmi hospital, City of Helsinki (FI, construction). Market consultation named by the call, 112 days.**
   - Saw, 2025-11-21: market consultation notice TED 772893-2025 for the hospital works. [notice](https://ted.europa.eu/en/notice/-/detail/772893-2025)
   - Predicted: the works call that names this notice.
   - Happened, 2026-03-13: call 177746-2026 names it. [call](https://ted.europa.eu/en/notice/-/detail/177746-2026)
   - Bundle market-consultation-notices/W4FU-B-0002.
8. **Mobile X-ray units (NO, medical). Market dialogue and call under one case number, 153 days.**
   - Saw, 2025-04-09: market dialogue notice on Doffin with "Intern identifikator 2024/35294". [notice](https://doffin.no/en/Notice/Details/2025-105669)
   - Predicted: a call under case 2024/35294.
   - Happened, 2025-09-09: the call carries the same identifier. [call](https://doffin.no/en/Notice/Details/2025-112998)
   - Bundle market-consultation-notices/W4FU-N-0164.

## What contradicts earlier claims

- **The first back-test said 607 of 8,615 procedures (7.0%) had an upstream signal and no prior notice, median 111 days.** 376 of those rested only on "an earlier no-winner result of the same buyer and object", which is a soft join. With strong joins only, and many more registers, the number is in the headline above. The no-winner and cancelled signals now give an exact link for a few dozen procedures, not hundreds.
- **A failed tender is not a long warning.** Earlier counts dated the signal at the first call of the failed procedure. The failure becomes public later. Dated correctly, the median warning from a failed tender with an exact link is 31.5 days (66 procedures).
- **"Contract end" has no exact join in this sample.** Calls name the contract they replace in 2 procedures. Every contract-end hit is a rule on buyer, product class and title.
- **An earlier call quoted in tender documents is not a signal.** Same-buyer TED numbers in documents often point to another purchase (a reference list, a framework, a dynamic purchasing system). One checked case: a call for city benches whose documents quote the buyer's park-maintenance call. Such rows are kept as untyped and not counted.
- **UK numbers look like TED numbers.** "2026/S 000-090708" is a UK Find a Tender number. The first pass matched such numbers to unrelated TED notices; they are now excluded.
- **The dataset's own prior notices are fewer than they look.** The dataset marks 199 TED notices on these procedures as prior information; 25 of them are direct-award pre-notices on TED, not prior notices.
- **Formal links are rare.** Of the 3,698 procedures with a TED call, the form fields name a prior notice, consultation or failed tender for 125. The buyer's own reference number ties an earlier notice to 126 calls; 117 of them have no form-field link and no dataset link.

## Date check: first publication, not correction or republication

The lead asked at 20:50 UTC to re-check every Finnish tender date against the recovered first publication, because the shared Hilma index shows the correction date of corrected notices. This was done, and the same check was run on every bundle of this lane.

- **Call dates in the funnel do not come from the Hilma index.** They are the earliest call notice of the procedure in Viran's dataset or on TED. Of 1,015 Finnish Hilma procedures that could be matched to the recovered first-call table, 1,004 carry the same date. All 83 procedures that have a recovered first publication carry exactly that date. 10 old-format Hilma projects have an earlier call of the same multi-call project; none of them has a strong signal. One differs by a day.
- **Funnel counts, the pairs file and the bench cards did not change from this check.** The bench runs on TED publication dates only.
- **Signal dates from the Hilma index are safe in direction.** The Nordic slice used the index for the date of the earlier notice. A corrected notice shows a later date there, so the lead can only come out shorter, never longer. Leads are computed against the first call.
- **The same error existed in this lane's own bundles, and it was fixed.** 87 bundles showed a later TED republication of the call as the tender, which made the lead 4 to 56 days or more too long. 64 were fetched again and now show the first TED call. 23 had no TED call within 3 days of the first call and were withdrawn.
- **Sub-slice bundles were checked the same way.** 9 of 843 showed a tender dated more than 3 days after the first call and were withdrawn. In two of them the "signal" was the first call of the same procedure, so it was no signal at all.
- **109 duplicate bundles were withdrawn** (same signal, same procedure, same signal address, same tender notice under two case ids).
- After the fix every remaining bundle of this lane shows a tender dated within 3 days of the first call (TED publishes a day or two after the national portal). Withdrawn bundles are kept apart in `/bulk3/runs/prompthack-viran/w4-funnel/withdrawn_bundles/`. Bundle counts quoted inside the slice sections below are from before the withdrawal; the table in "Evidence bundles" is current.

## Evidence bundles

1287 valid bundles from this lane under `/bulk3/runs/prompthack-viran/evidence/` (case ids W4FU-*). 944 procedures of the funnel point to a bundle, 816 of them through a strong signal.

72 of the bundles are misses (case ids W4FU-M-*): 12 each for the prior-notice, consultation and failed-tender rules, in both link kinds. Each is a TED notice from 2024 or 2025 whose 365-day window closed with no call that names it or carries its reference number. They are drawn at random from the bench's own list of signals without a linked call (16,678 prior notices, 625 consultations, 38,603 failed tenders), at most 2 per country. The register signals are found backward from Viran's calls, so they have hits only; their forward hit rate is not measured here.

| Signal id | Bundles |
|---|---|
| funnel-prior-notice-referenced | 185 |
| market-consultation-notices | 171 |
| funnel-prior-notice-same-reference | 134 |
| cancelled-tenders-same-object | 55 |
| funnel-cancelled-predecessor-same-reference | 42 |
| funnel-cancelled-predecessor-referenced | 35 |
| funnel-market-consultation-same-reference | 33 |
| ted-prior-notices | 31 |
| funnel-fi-hilma-same-procedure-prior | 31 |
| funnel-named-building-design-then-works | 31 |
| funnel-market-consultation-referenced | 27 |
| funnel-eu-grant-number | 25 |
| funnel-gr-pde-diavgeia | 24 |
| funnel-pl-plan-postepowan | 24 |
| funnel-gr-mis-diavgeia | 24 |
| funnel-lv-cfla | 22 |
| funnel-lt-esinvesticijos | 20 |
| sk-eu-fund-grant-approvals | 20 |
| it-cup-services | 17 |
| pl-eu-fund-selection-lists | 17 |
| cz-eu-fund-operations-all | 16 |
| it-cup-supplies | 16 |
| funnel-no-einnsyn-case-file | 16 |
| it-cui-programme-lines | 14 |
| funnel-el-diavgeia-budget-commitment | 14 |
| funnel-el-diavgeia-approval-decision | 14 |
| funnel-el-kimdis-request | 14 |
| ted-construction-chain-fit-out | 13 |
| it-cup-works-design | 13 |
| funnel-named-building-earlier-package | 12 |
| funnel-fi-hilma-prior-shared-reference | 12 |
| funnel-named-building-market-consultation | 11 |
| funnel-uk-fts-planned | 10 |
| uk-pipeline-notices-all | 10 |
| funnel-uk-fts-pipeline | 10 |
| funnel-named-building-design-then-fitout | 10 |
| funnel-project-number-in-earlier-notice | 10 |
| funnel-no-doffin-planning | 10 |
| funnel-hu-palyazat | 9 |
| funnel-uk-fts-planned-procurement | 9 |
| funnel-earlier-call-quoted-by-call | 8 |
| funnel-lv-iub-prior-notice | 8 |
| funnel-el-diavgeia-annual-procurement-programme | 6 |
| funnel-el-diavgeia-inclusion-decision | 6 |
| funnel-named-building-prior-notice | 6 |
| funnel-sedk-same-reference-earlier-call | 5 |
| fi-construction-chain-fit-out | 5 |
| eu-horizon-europe-grant-numbers | 5 |
| funnel-pt-official-journal-spending-authorisation | 4 |
| funnel-sk-government-resolution | 4 |
| funnel-interreg | 4 |
| funnel-earlier-contract-referenced | 3 |
| funnel-it-cup | 2 |
| funnel-named-building-cancelled-predecessor | 2 |
| funnel-doffin-earlier-notice-quoted | 2 |
| funnel-es-eqc | 2 |
| funnel-sk-recovery-plan-crz | 1 |
| funnel-fi-hilma-procurement-plan | 1 |
| funnel-ro-smis | 1 |
| funnel-de-thueringen-erdf | 1 |

## Slice: project and grant codes

# Codes slice (bundle letter C): funder, project, grant and investment codes quoted by the call

Lane w4-funnel, slice "codes". Written 28 Nov 2026 19:49 UTC. Part file: parts/codes.jsonl. Scripts and extracts: codes/.

## Result in one paragraph

We scanned all 8,615 target procedures (every notice: title, description, fields, raw record, lots; and all 55,393 tender documents, 1.5 GB of text, held for 5,877 procedures) for 36 code shapes. 890 procedures quote at least one code shape. For **417 procedures** the code joins exactly to an open register entry that was public at least 1 day before the call (532 rows, all strength strong); 371 of them join through a funder, project or programme code and 46 only through the UK procedure identifier (same procedure). 162 more procedures quote a code whose register date could not be shown (rows with date null, "ancestor found, date not shown"). 17 rows had a register date on or after the call and are left out of the part file. Median lead of the best signal per procedure: 384 days; 360 of 417 procedures had 90 days or more, 17 had under 30 days. 275 evidence bundles written and validated over 18 families (22 signal ids).

Strictness used: join = the same token in the call notice or a tender document and in the register (letters and digits compared; a punctuation difference is noted in the row); signal date = the day the register entry was public (published), a capture date (archive_capture) or a dated field of the register with the reason stated (estimated); never a date taken from the tender text. Soft rows: 2 (the code is quoted only in a later notice of the same procedure).

## Numbers per family

| Family | Procedures with the token | Dated earlier signal (strong) | Undated only | Register date not before call | Median lead (days) | 90+ days | Medical or lab | Bundles |
|---|---|---|---|---|---|---|---|---|
| it-cup | 71 | 60 | 0 | 11 | 553.0 | 50 | 29 | 48 |
| gr-pde-diavgeia | 51 | 49 | 2 | 0 | 245 | 40 | 29 | 24 |
| uk-fts-planned | 46 | 46 | 0 | 0 | 108.0 | 24 | 6 | 10 |
| cz-list-of-operations | 47 | 44 | 3 | 0 | 595.5 | 42 | 31 | 16 |
| lt-esinvesticijos | 43 | 43 | 0 | 0 | 125 | 32 | 33 | 20 |
| sk-itms21 | 42 | 41 | 0 | 1 | 333 | 39 | 20 | 20 |
| gr-mis-diavgeia | 38 | 37 | 1 | 0 | 285 | 34 | 24 | 24 |
| lv-cfla | 33 | 33 | 0 | 0 | 377 | 33 | 19 | 22 |
| eu-grant-number | 83 | 31 | 52 | 0 | 638 | 30 | 13 | 30 |
| pl-eu-selection-lists | 51 | 18 | 33 | 0 | 415.0 | 17 | 12 | 19 |
| uk-fts-pipeline | 16 | 15 | 0 | 1 | 274 | 13 | 1 | 10 |
| it-cui | 28 | 14 | 13 | 1 | 121.5 | 9 | 11 | 14 |
| ro-smis | 38 | 11 | 25 | 2 | 384 | 9 | 9 | 1 |
| hu-palyazat | 9 | 9 | 0 | 0 | 343 | 9 | 8 | 9 |
| interreg | 11 | 8 | 3 | 0 | 555.5 | 8 | 6 | 4 |
| pt-2030 | 6 | 5 | 1 | 0 | 297 | 5 | 3 | 0 |
| bg-umis | 3 | 3 | 0 | 0 | 271 | 3 | 0 | 0 |
| hr-npoo | 2 | 2 | 0 | 0 | 172.5 | 2 | 0 | 0 |
| es-eqc | 2 | 2 | 0 | 0 | 684.0 | 2 | 2 | 2 |
| sk-recovery-plan-crz | 1 | 1 | 0 | 0 | 478 | 1 | 1 | 1 |
| de-thueringen-erdf | 1 | 1 | 0 | 0 | 98 | 1 | 0 | 1 |
| ee-rtk | 7 | 0 | 7 | 0 | - | 0 | 0 | 0 |
| de-fkz | 9 | 0 | 9 | 0 | - | 0 | 0 | 0 |
| fi-eura2021 | 2 | 0 | 2 | 0 | - | 0 | 0 | 0 |
| pt-prr | 20 | 0 | 20 | 0 | - | 0 | 0 | 0 |

Procedures scanned: 8,615 for every family. A procedure can sit in several families.

## Families with a dated signal

### IT CUP (investment project code) (`it-cup`)

- Rule: If a body registers a CUP in OpenCUP, its procurement later quotes the same 15-character CUP.
- Where public: https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/<CUP> (page shows "Data di generazione"); signal date = generation date + 8 days, estimated
- Procedures with the token 71; with a dated earlier signal 60 (strong 60, soft 0); undated only 0; register date not before the call 11; median lead 553.0 days (shortest 2).
- By country: IT 60. By sector: other 23, lab 15, it 8, medical 8, energy 2, construction 2, furniture 1, transport 1.
- Case 1. Saw: 2023-10-28 (estimated), OpenCUP register (Italy, DIPE), https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/B57H23003730002, code B57H23003730002. Predicted: a procurement of ASST RHODENSE quoting B57H23003730002. Happened: 2026-02-26, "PIANO NAZIONALE DI RIPRESA E RESILIENZA PNRR – MISSIONE 6 M6-C2 - 2.2. B “SVILUPPO DELLE C", https://www.sintel.regione.lombardia.it/eprocdata/auctionDetail.xhtml?id=215683167 (lead 852 days). Bundle it-cup-services/W4FU-C-0066.
- Case 2. Saw: 2024-06-08 (estimated), OpenCUP register (Italy, DIPE), https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/C29I24000700009, code C29I24000700009. Predicted: a procurement of AZIENDA OSPEDALIERA G BROTZU quoting C29I24000700009. Happened: 2026-09-17, "BS PROG 2024 – 28. Codice Progetto 2024_11. PROGRAMMA REGIONALE SARDEGNA FESR 2021 – 2027.", https://sardegnacat.regione.sardegna.it/Application/CustomDoc/DettaglioProcedura.asp?ID=909946 (lead 831 days). Bundle it-cup-supplies/W4FU-C-0049.

### IT CUI (programme line) (`it-cui`)

- Rule: If a buyer publishes a purchase programme line with a CUI, the call later quotes the same CUI.
- Where public: MIT Servizio Contratti Pubblici, https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=<programme id>; date = first publication of the programme holding the CUI
- Procedures with the token 28; with a dated earlier signal 14 (strong 14, soft 0); undated only 13; register date not before the call 1; median lead 121.5 days (shortest 20).
- By country: IT 14. By sector: lab 10, it 3, medical 1.
- Case 1. Saw: 2024-11-04 (published), MIT Servizio Contratti Pubblici, purchase programmes, https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=104165, code F03108560925202500003. Predicted: a procurement of AZIENDA OSPEDALIERO-UNIVERSITARIA DI CAGLIARI quoting F03108560925202500003. Happened: 2026-01-28, "Gara europea a procedura aperta ai sensi dell'art. 71 del D.lgs. n. 36/2023 per l’aggiudic", https://sardegnacat.regione.sardegna.it/Application/CustomDoc/DettaglioProcedura.asp?ID=158442 (lead 450 days). Bundle it-cui-programme-lines/W4FU-C-0081.
- Case 2. Saw: 2024-03-25 (published), MIT Servizio Contratti Pubblici, purchase programmes, https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=95976, code F01948180649202400041. Predicted: a procurement of A.O. SAN GIUSEPPE MOSCATI quoting F01948180649202400041. Happened: 2025-05-06, "<strong>Bando Rettificato - </strong> PROCEDURA DI GARA APERTA PER L'ACQUISIZIONE MEDIANTE", https://siaps.soresa.it/application/CustomDoc/DettaglioProcedura.asp?ID=4234397 (lead 407 days). Bundle it-cui-programme-lines/W4FU-C-0087.

### CZ registration number (`cz-list-of-operations`)

- Rule: If an operation is in the monthly List of Operations, the beneficiary later quotes its registration number CZ.xx.xx.xx/xx/xx_xxx/xxxxxxx.
- Where public: https://dotaceeu.cz (monthly xlsx "Seznam operací"); date = publication of the first monthly list naming the number
- Procedures with the token 47; with a dated earlier signal 44 (strong 44, soft 0); undated only 3; register date not before the call 0; median lead 595.5 days (shortest 38).
- By country: CZ 44. By sector: lab 13, it 11, medical 10, other 7, furniture 2, energy 1.
- Case 1. Saw: 2024-04-10 (published), Czech List of Operations 2021-27 (dotaceeu.cz), first monthly list naming the registration number, https://dotaceeu.cz/getmedia/5b8f78af-d676-433b-8e46-43b56e322d86/2024_04_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx, code CZ.10.03.01/00/22_003/0000003. Predicted: a procurement of Fakultní nemocnice Ostrava quoting CZ.10.03.01/00/22_003/0000003. Happened: 2026-07-10, "Nákup IT vybavení v rámci projektu LERCO II.", https://tenderarena.cz/profil/FakultninemocniceOstrava (lead 821 days). Bundle cz-eu-fund-operations-all/W4FU-C-0235.
- Case 2. Saw: 2024-06-14 (published), Czech List of Operations 2021-27 (dotaceeu.cz), first monthly list naming the registration number, https://dotaceeu.cz/getmedia/0d5b07c9-9eb7-45e5-9cd0-e2c2565485dd/2024_06_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx, code CZ.01.01.01/03/23_024/0002677. Predicted: a procurement of Contipro a.s. quoting CZ.01.01.01/03/23_024/0002677. Happened: 2026-06-15, "Refraktometrický detektor – 2ks", https://nen.nipez.cz/en/verejne-zakazky/detail-zakazky/N006-26-V00018158 (lead 731 days). Bundle cz-eu-fund-operations-all/W4FU-C-0236.

### SK ITMS21+ project code (`sk-itms21`)

- Rule: If ITMS21+ shows an approved grant application, the beneficiary later quotes the project code.
- Where public: https://api.itms21.sk/public/v1/zonfp/NFP<code>; date = approval date in the record, estimated
- Procedures with the token 42; with a dated earlier signal 41 (strong 41, soft 0); undated only 0; register date not before the call 1; median lead 333 days (shortest 71).
- By country: SK 41. By sector: lab 14, other 9, it 6, construction 6, transport 3, medical 2, furniture 1.
- Case 1. Saw: 2025-01-10 (estimated), ITMS21+ open API (Slovakia), https://api.itms21.sk/public/v1/zonfp/NFP401402A927, code 401402A927. Predicted: a procurement of Banskobystrický samosprávny kraj quoting 401402A927. Happened: 2026-09-23, "Analyzátory pre Strednú zdravotnícku školu v Banskej Bystrici", https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1418636 (lead 621 days). Bundle sk-eu-fund-grant-approvals/W4FU-C-0106.
- Case 2. Saw: 2025-02-19 (estimated), ITMS21+ open API (Slovakia), https://api.itms21.sk/public/v1/zonfp/NFP401202FPG2, code 401202FPG2. Predicted: a procurement of Technické služby mesta Prešov, a.s. quoting 401202FPG2. Happened: 2026-09-23, "Modernizácia vybavenia zberného dvora v meste Prešov (2)", https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1418568 (lead 581 days). Bundle sk-eu-fund-grant-approvals/W4FU-C-0099.

### SK recovery-plan code (`sk-recovery-plan-crz`)

- Rule: If a recovery-plan funding contract is in the contracts register, the beneficiary later quotes the project code.
- Where public: https://www.crz.gov.sk/zmluva/<id>/ ; date = publication in the register
- Procedures with the token 1; with a dated earlier signal 1 (strong 1, soft 0); undated only 0; register date not before the call 0; median lead 478 days (shortest 478).
- By country: SK 1. By sector: services 1.
- Case 1. Saw: 2025-03-05 (published), Central Register of Contracts (crz.gov.sk): recovery-plan funding contract, https://www.crz.gov.sk/zmluva/10508779/, code 09I04-03-V02-00046. Predicted: a procurement of Slovenská technická univerzita v Bratislave quoting 09I04-03-V02-00046. Happened: 2026-06-26, "Servis a modernizácia laboratórnych zariadení", https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1406740 (lead 478 days). Bundle funnel-sk-recovery-plan-crz/W4FU-C-0006.

### GR MIS/OPS code (`gr-mis-diavgeia`)

- Rule: If a Diavgeia decision names a MIS/OPS code, the beneficiary later quotes it in the KIMDIS notice.
- Where public: https://diavgeia.gov.gr/doc/<ADA> (search API luminapi/opendata/search); date = Diavgeia publication day
- Procedures with the token 38; with a dated earlier signal 37 (strong 37, soft 0); undated only 1; register date not before the call 0; median lead 285 days (shortest 40).
- By country: EL 37. By sector: other 12, it 6, medical 5, lab 4, services 3, energy 3, furniture 2, construction 2.
- Case 1. Saw: 2024-05-31 (published), Diavgeia (Greek transparency portal): inclusion decision naming the MIS/OPS code, https://diavgeia.gov.gr/doc/Ψ7ΚΗ465ΦΥΟ-ΦΛΘ, code 5223367. Predicted: a procurement of ΠΕΡΙΦ. ΠΑΝΕΠΙΣΤ. ΓΕΝ. ΝΟΣΟΚ. ΠΑΤΡΩΝ quoting 5223367. Happened: 2026-03-12, "Προκήρυξη - 176246-2026 TED Προμήθεια «Ιατροτεχνολογικού Εξοπλισμού για το ΠΓΝ Πατρών»", https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/26PROC018638264 (lead 650 days). Bundle funnel-gr-mis-diavgeia/W4FU-C-0116.
- Case 2. Saw: 2025-06-27 (published), Diavgeia (Greek transparency portal): inclusion decision naming the MIS/OPS code, https://diavgeia.gov.gr/doc/ΡΛΖ37Λ9-ΕΙ8, code 6020798. Predicted: a procurement of ΥΠΟΥΡΓΕΙΟ ΠΟΛΙΤΙΣΜΟΥ quoting 6020798. Happened: 2026-09-22, "Προμήθεια υλικών αποκατάστασης θεάτρου Δωδώνης (τσιμέντο, αδρανών, ξυλείας, συντήρησης κ.ά", https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/26PROC019838556 (lead 452 days). Bundle funnel-gr-mis-diavgeia/W4FU-C-0009.

### GR PDE code (`gr-pde-diavgeia`)

- Rule: If a Diavgeia decision names a public-investment-programme code (e.g. 2024ΕΠ00870100), the procurement financed from it follows.
- Where public: https://diavgeia.gov.gr/doc/<ADA>; date = Diavgeia publication day of the first document naming the code
- Procedures with the token 51; with a dated earlier signal 49 (strong 49, soft 0); undated only 2; register date not before the call 0; median lead 245 days (shortest 9).
- By country: EL 49. By sector: other 18, medical 7, energy 6, lab 5, it 5, transport 3, services 2, construction 2, furniture 1.
- Case 1. Saw: 2025-01-15 (published), Diavgeia: first Diavgeia document naming the code (full-text search), https://diavgeia.gov.gr/doc/9ΙΥΖ7ΛΛ-Υ0Ψ, code 2025ΕΠ00870001. Predicted: a procurement of ΝΟΜ.ΓΕΝ. ΝΟΣΟΚΟΜΕΙΟ ΚΑΤΕΡΙΝΗΣ quoting 2025ΕΠ00870001. Happened: 2026-05-27, "Διακήρυξη προμήθειας Εξοπλισμός Μονάδας Τεχνητού Νεφρού - Υπ4", https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/26PROC019116337 (lead 497 days). Bundle funnel-gr-pde-diavgeia/W4FU-C-0139.
- Case 2. Saw: 2024-10-01 (published), Diavgeia: first Diavgeia document naming the code (full-text search), https://diavgeia.gov.gr/doc/63ΝΩ7ΛΛ-ΦΩ0, code 2024ΕΠ00870100. Predicted: a procurement of ΔΗΜΟΣ ΑΛΜΩΠΙΑΣ quoting 2024ΕΠ00870100. Happened: 2026-01-18, "ΔΙΑΚΗΡΥΞΗ:Προμήθεια εξοπλισμού για την αναβάθμιση των ικανοτήτων παρακολούθησης, πρόληψης.", https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/26PROC018359539 (lead 474 days). Bundle funnel-gr-pde-diavgeia/W4FU-C-0130.

### PL EU-project number (`pl-eu-selection-lists`)

- Rule: If a funding body lists a selected project number (FEXX.., KPOD..), the beneficiary later quotes it.
- Where public: selection lists on gov.pl / funduszeeuropejskie.gov.pl / regional sites / nfz.gov.pl; date = upload time of the list file (estimated) or the page date; for 3 procedures the dated page is the beneficiary own project page
- Procedures with the token 51; with a dated earlier signal 18 (strong 18, soft 0); undated only 33; register date not before the call 0; median lead 415.0 days (shortest 2).
- By country: PL 17, SK 1. By sector: it 6, medical 6, furniture 2, transport 2, other 2.
- Case 1. Saw: 2024-08-23 (published), National Health Fund (nfz.gov.pl) news item announcing the first grant call of the project, https://www.nfz.gov.pl/aktualnosci/aktualnosci-centrali/ogloszenie-o-pierwszym-naborze-grantowym-do-projektu-wsparcie-podstawowej-opieki-zdrowotnej-poz-w-ramach-programu-feniks,8657.html, code FENX.06.01-IP.03-0001/23. Predicted: a procurement of Samodzielny Publiczny Zakład Opieki Zdrowotnej quoting FENX.06.01-IP.03-0001/23. Happened: 2026-09-08, "„Wsparcie podstawowej opieki zdrowotnej (POZ)” dla Samodzielnego Publicznego Zakładu Opiek", https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/08df0dab-5cd9-c411-7d25-450001077bcd (lead 746 days). Bundle pl-eu-fund-selection-lists/W4FU-C-0260.
- Case 2. Saw: 2024-08-23 (published), National Health Fund (nfz.gov.pl) news item announcing the first grant call of the project, https://www.nfz.gov.pl/aktualnosci/aktualnosci-centrali/ogloszenie-o-pierwszym-naborze-grantowym-do-projektu-wsparcie-podstawowej-opieki-zdrowotnej-poz-w-ramach-programu-feniks,8657.html, code FENX.06.01-IP.03-0001/23. Predicted: a procurement of SAMODZIELNY PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ W LIPIANACH quoting FENX.06.01-IP.03-0001/23. Happened: 2026-08-27, "Dostawa aparatu USG wszechstronnego w tym doppler z funkcjami kardio i naczyniowymi oraz f", https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/08df042a-da37-0265-ab56-9400012f2316 (lead 734 days). Bundle pl-eu-fund-selection-lists/W4FU-C-0259.

### HU project number (`hu-palyazat`)

- Rule: If palyazat.gov.hu lists a supported project, the beneficiary later quotes its number.
- Where public: https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/<id>; date = decision date on the page, estimated
- Procedures with the token 9; with a dated earlier signal 9 (strong 9, soft 0); undated only 0; register date not before the call 0; median lead 343 days (shortest 280).
- By country: HU 9. By sector: medical 4, other 3, energy 1, furniture 1.
- Case 1. Saw: 2025-06-13 (estimated), Hungarian register of supported projects (palyazat.gov.hu), https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/4070530201, code EFOP_PLUSZ-5.3.2-25-2025-00001. Predicted: a procurement of Magyar Máltai Szeretetszolgálat Egyesület quoting EFOP_PLUSZ-5.3.2-25-2025-00001. Happened: 2026-08-24, "Óvodai neveléshez szükséges termékek beszerzése", https://ekr.gov.hu/portal/kozbeszerzes/eljarasok/EKR000133702026/reszletek (lead 437 days). Bundle funnel-hu-palyazat/W4FU-C-0148.
- Case 2. Saw: 2025-10-02 (estimated), Hungarian register of supported projects (palyazat.gov.hu), https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/4112940201, code RRF-1.2.4-25-2025-00025. Predicted: a procurement of Kelet-Pesti Tankerületi Központ quoting RRF-1.2.4-25-2025-00025. Happened: 2026-09-10, "Eszközbeszerzés SNI tanulók számára II.", https://ekr.gov.hu/portal/kozbeszerzes/eljarasok/EKR001556502026/reszletek (lead 343 days). Bundle funnel-hu-palyazat/W4FU-C-0018.

### LT project number (`lt-esinvesticijos`)

- Rule: If esinvesticijos.lt shows a funded project, the beneficiary later quotes the number.
- Where public: https://esinvesticijos.lt/sutartys/<slug>; date = contract effective date, estimated
- Procedures with the token 43; with a dated earlier signal 43 (strong 43, soft 0); undated only 0; register date not before the call 0; median lead 125 days (shortest 54).
- By country: LT 43. By sector: lab 20, medical 11, it 7, other 4, transport 1.
- Case 1. Saw: 2024-10-04 (estimated), esinvesticijos.lt project register (Lithuania), https://esinvesticijos.lt/sutartys/gyventoju-perspejimo-ir-informavimo-infrastrukturos-pletra-vidurio-ir-vakaru-lietuvos-regione, code 11-007-P-0001. Predicted: a procurement of Priešgaisrinės apsaugos ir gelbėjimo departamentas prie Vidaus reikalų ministeri quoting 11-007-P-0001. Happened: 2026-11-02, "Daugiakanalės perspėjimo platformos informacinė sistema su garantine priežiūra", https://www.viesiejipirkimai.lt/epps/cft/prepareViewCfTWS.do?resourceId=10287151 (lead 759 days). Bundle funnel-lt-esinvesticijos/W4FU-C-0175.
- Case 2. Saw: 2024-08-30 (estimated), esinvesticijos.lt project register (Lithuania), https://esinvesticijos.lt/sutartys/sveikatos-centro-sudetyje-teikiamu-sveikatos-prieziuros-paslaugu-infrastrukturos-modernizavimas-kauno-rajono-savivaldybeje, code 09-022-P-0026. Predicted: a procurement of Viešoji įstaiga CPO LT quoting 09-022-P-0026. Happened: 2026-06-15, "Kauno rajono sveikatos centro paslaugų infrastruktūros modernizavimo projekto medicinos įr", https://www.viesiejipirkimai.lt/epps/cft/prepareViewCfTWS.do?resourceId=8330505 (lead 654 days). Bundle funnel-lt-esinvesticijos/W4FU-C-0030.

### LV project number (`lv-cfla`)

- Rule: If the CFLA list shows a signed project, the beneficiary later quotes the number.
- Where public: https://data.gov.lv datastore (resources bfcae357.., 80aca232.., 9c2d6bf2..), filter ProjektaNumurs; date = signing date, estimated
- Procedures with the token 33; with a dated earlier signal 33 (strong 33, soft 0); undated only 0; register date not before the call 0; median lead 377 days (shortest 112).
- By country: LV 33. By sector: other 16, medical 4, furniture 3, it 3, lab 2, transport 2, energy 2, construction 1.
- Case 1. Saw: 2024-06-25 (estimated), CFLA project lists on data.gov.lv (Latvia), LV 2021-27 (KPVIS), https://data.gov.lv/dati/api/3/action/datastore_search?resource_id=80aca232-54ad-4a9e-b1e3-c06623c1020b&filters=%7B%22ProjektaNumurs%22%3A%20%224.1.1.1/1/24/I/011%22%7D, code 4.1.1.1/1/24/I/011. Predicted: a procurement of Sabiedrība ar ierobežotu atbildību "LIEPĀJAS REĢIONĀLĀ SLIMNĪCA" quoting 4.1.1.1/1/24/I/011. Happened: 2026-09-06, "Magnētiskās rezonanses iekārtas piegāde SIA “Liepājas reģionālās slimnīca” vajadzībām", https://eformsb.pvs.iub.gov.lv/show/8ec099a6-43d6-4302-9b4c-c6ea7105035a (lead 803 days). Bundle funnel-lv-cfla/W4FU-C-0183.
- Case 2. Saw: 2024-08-08 (estimated), CFLA project lists on data.gov.lv (Latvia), LV Recovery Fund (AF), https://data.gov.lv/dati/api/3/action/datastore_search?resource_id=bfcae357-328c-423f-9835-215e7fd3db4e&filters=%7B%22ProjektaNumurs%22%3A%20%223.1.1.5.i.0/1/24/I/CFLA/007%22%7D, code 3.1.1.5.i.0/1/24/I/CFLA/007. Predicted: a procurement of Smiltenes novada pašvaldība quoting 3.1.1.5.i.0/1/24/I/CFLA/007. Happened: 2026-06-30, "Mācību procesa nodrošināšanai nepieciešamā aprīkojuma piegāde Smiltenes novada izglītības ", https://eformsb.pvs.iub.gov.lv/show/29ac2852-845c-4f47-b2f4-741a9f587146 (lead 691 days). Bundle funnel-lv-cfla/W4FU-C-0184.

### EU grant agreement number (`eu-grant-number`)

- Rule: If an EU grant is signed and listed (9-digit 101xxxxxx), the beneficiary later quotes the number.
- Where public: EU Funding & Tenders Portal Projects & Results (public search service) and https://cordis.europa.eu/project/id/<n>; date = signature date, estimated
- Procedures with the token 83; with a dated earlier signal 31 (strong 31, soft 0); undated only 52; register date not before the call 0; median lead 638 days (shortest 71).
- By country: LT 5, PL 5, HU 4, SK 3, HR 2, RO 2, FI 2, ES 2, SE 2, DK 1, CY 1, DE 1, NL 1. By sector: construction 9, lab 8, it 4, other 4, energy 2, transport 2, services 1, medical 1.
- Case 1. Saw: 2023-12-06 (estimated), EU Funding & Tenders Portal, Projects & Results (HORIZON), https://ec.europa.eu/info/funding-tenders/opportunities/portal/screen/opportunities/projects-details/43108390/101098079/HORIZON, code 101098079. Predicted: a procurement of ASTRON (NWO-I) quoting 101098079. Happened: 2026-01-15, "Nederland – Computerservers – Motivering onderhandse procedure - EFC", https://ted.europa.eu/en/notice/-/detail/30348-2026 (lead 771 days). Bundle eu-horizon-europe-grant-numbers/W4FU-C-0215.
- Case 2. Saw: 2024-06-14 (estimated), EU Funding & Tenders Portal, Projects & Results (CEF2027), https://ec.europa.eu/info/funding-tenders/opportunities/portal/screen/opportunities/projects-details/43251567/101158247/CEF2027, code 101158247. Predicted: a procurement of A/S Øresund quoting 101158247. Happened: 2026-04-03, "Danmark – Byggearbejder i forbindelse med jernbaner – Tender for a Construction Agreement ", https://ted.europa.eu/en/notice/-/detail/231370-2026 (lead 658 days). Bundle funnel-eu-grant-number/W4FU-C-0198.

### RO SMIS code (`ro-smis`)

- Rule: If a programme list of contracted projects names a SMIS code, the beneficiary later quotes it.
- Where public: mfe.gov.ro list files and data.gov.ro copies; date = upload date of the first list version naming the code
- Procedures with the token 38; with a dated earlier signal 11 (strong 11, soft 0); undated only 25; register date not before the call 2; median lead 384 days (shortest 85).
- By country: RO 11. By sector: medical 6, other 3, it 1, energy 1.
- Case 1. Saw: 2023-05-26 (published), MIPE list of contracted projects POR (data.gov.ro snapshot), https://data.gov.ro/dataset/0bcc579f-f9ac-4ead-954d-e7950e29d97d/resource/3913ec8d-c302-4cf7-9fb9-61f4b79724f6/download/por-lista-proiectelor-contractate-la-31-martie-2023.xlsx, code 126922. Predicted: a procurement of ORASUL VISEU DE SUS quoting 126922. Happened: 2026-09-14, "Achiziționarea unui Sistem de tip E-tiketing în cadrul proiectului ”Coridor de mobilitate ", https://e-licitatie.ro/pub/notices/notice/CN1096278 (lead 1207 days). Bundle funnel-ro-smis/W4FU-C-0038.
- Case 2. Saw: 2024-10-08 (published), MIPE Health Programme list of contracted projects (mfe.gov.ro), https://mfe.gov.ro/wp-content/uploads/2024/10/d40f94470d47286de51cc7a595564e67-1.xlsx, code 323256. Predicted: a procurement of MUNICIPIUL PASCANI quoting 323256. Happened: 2026-09-23, "FURNIZARE ECHIPAMENTE MEDICALE ÎN CADRUL PROIECTULUI „EXTINDERE ȘI DOTARE AMBULATORIU INTE", https://e-licitatie.ro/pub/notices/notice/CN1096671 (lead 715 days).

### Interreg project code (`interreg`)

- Rule: If an Interreg programme list names a project code, a partner later quotes it.
- Where public: programme sites (interreg-rohu.eu, plsk.eu, skhu.eu, lietuva-polska.eu ...); date = file upload time or archive capture
- Procedures with the token 11; with a dated earlier signal 8 (strong 8, soft 0); undated only 3; register date not before the call 0; median lead 555.5 days (shortest 301).
- By country: HU 2, SK 2, LT 2, RO 2. By sector: medical 3, other 2, lab 2, furniture 1.
- Case 1. Saw: 2024-04-18 (estimated), Interreg HUSK programme site: approved list of projects (HUSK/2302 call), https://web.archive.org/web/20240418012100/https://www.skhu.eu/_download?id=660c015bbada639c4c0a9c54, code HUSK/2302/1.2/007. Predicted: a procurement of LESY Slovenskej republiky, štátny podnik quoting HUSK/2302/1.2/007. Happened: 2026-08-03, "Lesnícky príves s hydraulickou rukou v rámci projektu „Lesníci pre prírodu a regióny“ (HUS", https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1412240 (lead 837 days). Bundle funnel-interreg/W4FU-C-0237.
- Case 2. Saw: 2024-04-18 (estimated), Interreg HUSK programme site: approved list of projects (HUSK/2302 call), https://web.archive.org/web/20240418012100/https://www.skhu.eu/_download?id=660c015bbada639c4c0a9c54, code HUSK/2302/1.2/087. Predicted: a procurement of Magyar Agrár- és Élettudományi Egyetem quoting HUSK/2302/1.2/087. Happened: 2026-07-06, "MATE - Vegyszerek és fogyóanyagok DBR 3.", https://ekr.gov.hu/portal/kozbeszerzes/eljarasok/EKR000538712026/reszletek (lead 809 days). Bundle funnel-interreg/W4FU-C-0219.

### PT 2030 operation code (`pt-2030`)

- Rule: If the Portugal 2030 list of approved operations names a code, the beneficiary later quotes it.
- Where public: https://portugal2030.pt lists of approved operations; date = Last-Modified of the first list version naming the code, estimated
- Procedures with the token 6; with a dated earlier signal 5 (strong 5, soft 0); undated only 1; register date not before the call 0; median lead 297 days (shortest 185).
- By country: PT 5. By sector: medical 2, construction 1, lab 1, other 1.
- Case 1. Saw: 2025-09-19 (estimated), Portugal 2030 list of approved operations, first published version holding the code (lis_2025-08-31.xlsx), https://lisboa.portugal2030.pt/lista-de-operacoes-aprovadas/, code COMPETE2030-FEDER-01484800. Predicted: a procurement of Associação de Municípios para a Gestão Sustentável de Resíduos do Grande Porto - quoting COMPETE2030-FEDER-01484800. Happened: 2026-09-10, "Aquisição de um sistema de moagem de frações finas de escórias, incluindo o fornecimento e", https://files.diariodarepublica.pt/cp_hora/2026/09/176/419972262.pdf (lead 356 days).
- Case 2. Saw: 2025-09-19 (estimated), Portugal 2030 list of approved operations, first published version holding the code (lis_2025-08-31.xlsx), https://lisboa.portugal2030.pt/lista-de-operacoes-aprovadas/, code COMPETE2030-FEDER-00920900. Predicted: a procurement of Universidade Politécnica de Tomar quoting COMPETE2030-FEDER-00920900. Happened: 2026-07-28, "Aquisição de equipamento para a medição do teor humidade no âmbito do projeto FMC-Fire  C", https://files.diariodarepublica.pt/cp_hora/2026/07/144/419968722.pdf (lead 312 days).

### BG UMIS number (`bg-umis`)

- Rule: If UMIS lists an operation, the beneficiary later quotes its number.
- Where public: https://2020.eufunds.bg (operations export); date = start date + 7 days, estimated
- Procedures with the token 3; with a dated earlier signal 3 (strong 3, soft 0); undated only 0; register date not before the call 0; median lead 271 days (shortest 171).
- By country: BG 3. By sector: transport 1, construction 1, energy 1.
- Case 1. Saw: 2025-12-10 (estimated), Bulgaria UMIS (2020.eufunds.bg) list of operations, https://2020.eufunds.bg/bg/0/0/Operations/ExportToXml, code BG16FFPR003-2.006-0118. Predicted: a procurement of ТРОЛЕЙБУСЕН ТРАНСПОРТ ЕООД quoting BG16FFPR003-2.006-0118. Happened: 2026-09-23, "Bulgaria – Electric buses – „Закупуване на 3 бр. електробуси и доставка и монтаж на 3 бр. ", https://ted.europa.eu/en/notice/-/detail/654734-2026 (lead 287 days).
- Case 2. Saw: 2025-10-09 (estimated), Bulgaria UMIS (2020.eufunds.bg) list of operations, https://2020.eufunds.bg/bg/0/0/Operations/ExportToXml, code BG16FFPR003-2.006-0064. Predicted: a procurement of ОБЩИНА ШУМЕН quoting BG16FFPR003-2.006-0064. Happened: 2026-07-07, "Bulgaria – Road construction works – ,,ИНЖЕНЕРИНГ ЗА СОЦИАЛИЗИРАНЕ И РЕМОНТИРАНЕ НА ИНФРАС", https://ted.europa.eu/en/notice/-/detail/468192-2026 (lead 271 days).

### HR NPOO code (`hr-npoo`)

- Rule: If a funding decision names an NPOO code, the beneficiary later quotes it.
- Where public: fondovieu.gov.hr decision PDFs; date = publication of the decision
- Procedures with the token 2; with a dated earlier signal 2 (strong 2, soft 0); undated only 0; register date not before the call 0; median lead 172.5 days (shortest 164).
- By country: HR 2. By sector: construction 2.
- Case 1. Saw: 2025-11-06 (published), fondovieu.gov.hr (Croatia): Odluka o financiranju, https://api-fondovieu.gov.hr/api/v1/public/getDownloadUrl/26C79263-D1B5-4DFD-A927-61EA5B3C8D82?redirect=true, code NPOO.C3.1.R1-I3.02.0001. Predicted: a procurement of MEĐIMURSKA ŽUPANIJA quoting NPOO.C3.1.R1-I3.02.0001. Happened: 2026-05-06, "Hrvatska – Građevinski radovi na srednjim školama – Radovi na dogradnji Srednje škole Prel", https://ted.europa.eu/en/notice/-/detail/311557-2026 (lead 181 days).
- Case 2. Saw: 2026-06-15 (published), fondovieu.gov.hr (Croatia): Trideset i prva Odluka o financiranju, https://api-fondovieu.gov.hr/api/v1/public/getDownloadUrl/4085AA61-6DE0-4C81-85B9-E98934C5B185?redirect=true, code NPOO.C3.1.R1-I2.01-V1.0261. Predicted: a procurement of Dubrovačko-neretvanska županija quoting NPOO.C3.1.R1-I2.01-V1.0261. Happened: 2026-11-26, "Hrvatska – Radovi na rekonstrukciji – Radovi na projektu Rekonstrukcija i dogradnja Osnovn", https://ted.europa.eu/en/notice/-/detail/822690-2026 (lead 164 days).

### ES EQC grant reference (`es-eqc`)

- Rule: If the research agency resolution names an EQC reference, the equipment tender later quotes it.
- Where public: AEI resolution PDFs; date = publication of the resolution
- Procedures with the token 2; with a dated earlier signal 2 (strong 2, soft 0); undated only 0; register date not before the call 0; median lead 684.0 days (shortest 670).
- By country: ES 2. By sector: energy 1, lab 1.
- Case 1. Saw: 2024-11-07 (published), Spanish State Research Agency (AEI) equipment grant resolution, https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf, code EQC2024-008324. Predicted: a procurement of Secretaría General de la Agencia Estatal Consejo Superior de Investigaciones Cie quoting EQC2024-008324. Happened: 2026-10-06, "Adquisición de un equipo para el registro y análisis de la actividad eléctrica de tejidos ", https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=D12m93eByAUzjChw4z%2FXvw%3D%3D (lead 698 days). Bundle funnel-es-eqc/W4FU-C-0037.
- Case 2. Saw: 2024-11-07 (published), Spanish State Research Agency (AEI) equipment grant resolution, https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf, code EQC2024-008053. Predicted: a procurement of Universitat de Barcelona quoting EQC2024-008053. Happened: 2026-09-08, "2026/48 Subministrament i instal·lació de 3 cambres climàtiques per al Servei de Camps Exp", https://contractaciopublica.cat/ca/detall-publicacio/b0276242-dcfd-4f50-be41-682fa9e73715/300877928 (lead 670 days). Bundle funnel-es-eqc/W4FU-C-0220.

### DE Thüringen ERDF number (`de-thueringen-erdf`)

- Rule: If the Thüringen list of operations names a project number, the beneficiary later quotes it.
- Where public: https://www.efre-thueringen.de list of operations (archived versions); date = generation date of the first version naming it
- Procedures with the token 1; with a dated earlier signal 1 (strong 1, soft 0); undated only 0; register date not before the call 0; median lead 98 days (shortest 98).
- By country: DE 1. By sector: transport 1.
- Case 1. Saw: 2026-07-10 (published), Thüringen ERDF 2021-27 list of operations (Liste der Vorhaben), first version holding the project number, https://web.archive.org/web/20261010064735/https://www.efre-thueringen.de/fileadmin/user_upload/PDF/Liste_der_Vorhaben/Liste_der_Vorhaben_2026_07_10T03_01_09.325.xlsx, code 2025 BUE 0006. Predicted: a procurement of Stadtwirtschaft Weimar GmbH quoting 2025 BUE 0006. Happened: 2026-10-16, "Beschaffung Batteriebusse mit Brennstoffzellen-Range-Extender", https://oeffentlichevergabe.de/ui/en/search/details?noticeId=f9b049d0-d1d9-465e-a59a-c12d7842c01f (lead 98 days). Bundle funnel-de-thueringen-erdf/W4FU-C-0266.

### UK OCID, pipeline notice (`uk-fts-pipeline`)

- Rule: If a UK1 pipeline notice exists under an OCID, the tender notice of the same OCID follows (same procedure).
- Where public: https://www.find-tender.service.gov.uk/Notice/<id>; date = notice publication
- Procedures with the token 16; with a dated earlier signal 15 (strong 15, soft 0); undated only 0; register date not before the call 1; median lead 274 days (shortest 61).
- By country: GB 15. By sector: medical 5, services 3, construction 3, other 2, energy 1, it 1.
- Case 1. Saw: 2025-05-16 (published), UK Find a Tender: UK pipeline notice (UK1) under the same OCID, https://www.find-tender.service.gov.uk/Notice/022003-2025, code ocds-h6vhtk-051537. Predicted: a procurement of Procurement for Housing quoting ocds-h6vhtk-051537. Happened: 2026-11-10, "PfH Heating Solutions Framework", https://www.find-tender.service.gov.uk/Notice/106744-2026 (lead 543 days). Bundle funnel-uk-fts-pipeline/W4FU-C-0241.
- Case 2. Saw: 2025-05-22 (published), UK Find a Tender: UK pipeline notice (UK1) under the same OCID, https://www.find-tender.service.gov.uk/Notice/025318-2025, code ocds-h6vhtk-051f41. Predicted: a procurement of Carmarthenshire County Council quoting ocds-h6vhtk-051f41. Happened: 2026-10-15, "South West Wales Regional Civil Engineering Contractors Framework 2027", https://www.find-tender.service.gov.uk/Notice/097425-2026 (lead 511 days). Bundle funnel-uk-fts-pipeline/W4FU-C-0031.

### UK OCID, planned / market-engagement notice (`uk-fts-planned`)

- Rule: If a UK2/UK3 notice exists under an OCID, the tender notice of the same OCID follows (same procedure).
- Where public: https://www.find-tender.service.gov.uk/Notice/<id>; date = notice publication
- Procedures with the token 46; with a dated earlier signal 46 (strong 46, soft 0); undated only 0; register date not before the call 0; median lead 108.0 days (shortest 1).
- By country: GB 46. By sector: services 9, medical 9, it 9, construction 7, other 5, transport 5, energy 1, lab 1.
- Case 1. Saw: 2025-10-20 (published), UK Find a Tender: UK preliminary market engagement (UK2) under the same OCID, https://www.find-tender.service.gov.uk/Notice/066576-2025, code ocds-h6vhtk-05cf71. Predicted: a procurement of Transport for Wales (TfW) quoting ocds-h6vhtk-05cf71. Happened: 2026-11-09, "Qualifying Utilities Dynamic Market (QUDM) for Franchised Bus Services", https://www.find-tender.service.gov.uk/Notice/106224-2026 (lead 385 days). Bundle funnel-uk-fts-planned/W4FU-C-0250.
- Case 2. Saw: 2025-09-08 (published), UK Find a Tender: UK preliminary market engagement (UK2) under the same OCID, https://www.find-tender.service.gov.uk/Notice/054670-2025, code ocds-h6vhtk-0504a6. Predicted: a procurement of Government Commercial Agency quoting ocds-h6vhtk-0504a6. Happened: 2026-08-21, "Network Services 4", https://www.find-tender.service.gov.uk/Notice/079786-2026 (lead 347 days). Bundle funnel-uk-fts-planned/W4FU-C-0033.

## Families found but not dated (rows with date null)

- `ee-rtk`: 7 procedures, 7 rows. Estonian structural-fund number; the RTK list has no decision date and no older copy.
- `de-fkz`: 9 procedures, 17 rows. German Förderkennzeichen; no publication date of the Förderkatalog entry could be shown.
- `fi-eura2021`: 2 procedures, 2 rows. Finnish ERDF project code (EURA 2021) named with the fund in the notice; the entry in https://eura2021.fi/tiepa was not read (no address by code found).
- `pt-prr`: 20 procedures, 45 rows. Portuguese PRR investment line or call code, shared by many beneficiaries; no dated open list joined.
## Shape hunt on the documents text (keyword followed by a token with a digit)

Method: one pass over notices (title, description, lots) and the first 30,000 characters of each document, 3,538 keyword hits, 492 (country, shape) groups after removing tokens already covered by a rule. Shapes are written with 9 for a digit and A for a letter. Extract: codes/scan/hunt.jsonl, summary codes/hunt_shapes.json.

New repeating shapes that look like funder or project codes (none dated in this slice; listed for the next pass):

| Country | Keyword | Shape, example | Procedures | What it is |
|---|---|---|---|---|
| PT | PRR | RE-C01-i01, C01-i04/2025, C03-i01/2025 | 20 | recovery-plan investment line or call code, shared by many beneficiaries; rows written as pt-prr (programme_line), undated |
| FI | ERDF project code (EURA 2021) | A81128, A81573 | 2 | structural-fund project code named with the fund in the notice; rows written as fi-eura2021, undated. The bare shape A99999 / S99999 hit 17 procedures, 15 of them part numbers and reference numbers (dropped) |
| EL | κωδικός ΣΑ | ΕΠ0067, ΕΠ0317, ΕΡ5223 | 4 | collective-decision (SAE) code of the investment programme; joinable to the Diavgeia SAE decisions already used for the PDE codes |
| HR | referentni broj | DIGIT.2.1.02.001 | 3 | call reference of a national digital programme |
| HR | project id | P180755 | 3 | World Bank project id (public at projects.worldbank.org with approval date) |
| RO | cod proiect | PN-IV-P6-6.1-CoEx-2024-0029 | 3 | national research grant code (UEFISCDI result lists) |
| NO | prosjektnummer | 99999999, 9999999 | 11 | buyer's internal project number, no open register found |
| PL | projektu nr | FEMP.06.31-IP.01-1581/24-00 | 4 | known project number with an agreement suffix (-00); joined after cutting the suffix |

Repeating shapes that are the tender's or the buyer's own case numbers, not signals: FI diaarinumero (999999: 155 procedures; AAAA/9999/9999 and similar: about 80), SE diarienummer / dnr (AA-9999-999 and similar: about 110), DK sagsnummer / journalnummer (19), IT CIG (about 40; the tender's own id), HU EKR numbers and tax numbers (about 100), RO CUI and SK registration numbers (company ids). FI, SE, NO and DK calls in this sample quote no funder code family at all: an empty result for 2,780 procedures.

Check against lane w4-code-atlas (hackathon/explorer/data/codes.json, 63 code families, read 19:26 UTC): every European family with a pattern there is covered by a scan rule here. Its patterns for it-mur-pnrr, uk-ukri, fr-anr and si-eu-skladi match nothing in the scan extracts (0 procedures); the three BG recovery-plan lists share the UMIS pattern (3 procedures, all dated).

## What failed and why

- Poland: 33 of 51 procedures stay undated. The national list of signed projects (dane.gov.pl resource 2912686) has no signature date and only the latest monthly file. The health ministry's recovery-plan lists for 2025 name applicants and titles but not the project numbers (checked: gov.pl attachments 3bc6ed61, ed00d224, 0633b0e1), so there is no exact join. Regional selection lists have to be found one by one: 3 web searches gave 2 lists and 3 numbers (FELD.08.07-IZ.00-0052/25, -0095/25, FERC.02.01-IP.01-0001/25). 5 procedures quote FENX.06.01-IP.03-0001/23, the National Health Fund's umbrella grant project: dated by the fund's own announcement (page dated 6 Aug 2024, last update 23 Aug 2024), but the number is shared by every grant recipient, so it dates the programme and not the single buyer (said in each row). Web searches of 12 exact numbers found 3 buyers' own project pages naming the number: two carry a date (sum.edu.pl, 6 Feb 2026, KPOD.07.05-IP.10-0019/24, 2 procedures, leads 105 and 111 days; 1wszk.pl, 21 Apr 2026, KPOD.07.02-IP.10-0424/25, lead only 2 days) and are used as dated signals with the note "buyer's own project page, not a funder list"; the third (rzzo.com.pl, FENX.01.04-IW.01-0020/24) shows no date and has no archive capture after 2022, so it stays undated. A last round of web searches of 24 more exact numbers (19:40 UTC) found 5 list files holding the number (Łódzkie regional site two, funduszeeuropejskie.gov.pl for Lubelskie, the Digital Poland Projects Centre on gov.pl, the Interreg Poland-Slovakia site), each dated by the file's HTTP Last-Modified (estimated): 5 more rows and 3 more procedures dated (one procedure quotes two numbers, one already had another dated number). The same round found the number on pages that were not checked for a date tonight and are not used: FEMP.06.31-IP.01-1581/24 (zsg1.pl: page published 11 Jul 2025 but changed 19 Nov 2026, after the call, so it does not show the number was there before), FEDS.01.01-IZ.00-0003/24 (pwr.edu.pl pages), FERS.04.15-IP.07-0003/23 and FERS.03.07-IP.07-0001/23 (National Health Fund and clinic pages; umbrella projects), FERC.02.01-IP.01-0007/23 (a social-media post only). One more number, FESL.01.01-IZ.01-073C/23, is dated by the regional government's bulletin page (bip.slaskie.pl, made public 2 Jun 2025, version 1): the record of a control of an earlier procurement of the same project. Probe output: codes/pl_try3.log.
- Romania: 25 of 38 procedures undated (SMIS codes outside the list versions held). Bundles: only 1, because the mfe.gov.ro list files could not be reached tonight from the box or the home address (connection failure); the 11 dated rows keep the dates measured by wave 3.
- Croatia NPOO (2 procedures): the funding decisions are scanned PDFs; the code was read by OCR in wave 3 and is not in the PDF text layer, so no bundle (rows stay, dated).
- Bulgaria UMIS (3) and Portugal 2030 (5): dated rows, no bundle: the UMIS export is one very large file and the Portugal 2030 list has no stable file URL.
- Interreg: 3 of 11 procedures undated; 2 lists failed for bundles (a .docx list, and a code written with a space in the list). LTPL-00452 is written LTPL00452 on the programme page (same number, hyphen differs; dated by a Wayback capture, said in the row).
- Italy CUI: 13 of 28 procedures undated: the CUI is not in the programme files held (lab card events plus the MIT extract of lane statutory-plans-europe). 1 CUI was published after the call.
- Italy CUP: 11 of 71 procedures have a CUP generated less than 9 days before the call or after it; they are not signals and are left out.
- EU grant numbers: 207 procedures contain a 9-digit string starting 101, but only 83 have it in a grant context (words such as grant, project, Horizon, or the project acronym next to it); 247 bare numbers (article numbers, phone numbers) were dropped. 52 procedures have only a number that the portal search did not return or a six-digit Horizon 2020 number that was not looked up: undated.
- Slovakia: 40 code shapes are not in ITMS21+ (older ITMS2014+ codes and look-alikes); not counted.
- Latvia: the scan pattern needed the body segment (for example /CFLA/); the form 1.1.1.6/1/25/I/001 was missed. 1 such procedure came in through a wave-3 pair; the scan was not repeated (lane load rule), so a few more may exist.
- Germany FKZ (9 procedures), Estonia (7), Finland EURA (2), Portugal PRR (20): code quoted, no register date shown: rows with date null. Finland: the public project service https://eura2021.fi/tiepa holds the two projects, but no address by project code was found tonight, so the decision date was not read.
- Direct join of earlier pair files: of 33 wave-3 codes-wide pairs whose tender is in the dataset, 32 are covered by rows here. The one left out is W3CW3601 (see below).

## What contradicts an earlier claim

- First back-test (submission/dataset_backtest, signals.parquet): 71 IT-CUP procedures listed as dated. Here the same 71 procedures quote a CUP, but for 11 the register date (generation date + 8 days) is on or after the call date; 60 count.
- First back-test: Polish EU-project numbers were "ancestor found, date not checked" for 43 procedures. Here 51 procedures quote a project number (documents included); 18 are dated (3 through the lab card's selection lists, 6 through lists found tonight, 1 through a managing-authority bulletin page, 5 through the umbrella project announcement, 3 through the buyer's own dated project page) and 33 stay undated. The brief's "43 undated" is now 33.
- First back-test: 8 Hungarian procedures were joined by call code plus serial and not dated. Here 9 procedures quote the full project number and each is on palyazat.gov.hu with a decision date; the date basis is estimated (decision date, not the day the page went online).
- Slovakia, Lithuania, Latvia, Hungary, EU grants, Bulgaria and Italy CUP: the signal date is a dated field of the register (approval, signing, decision, start or generation date), not a publication date. All these rows carry date_basis "estimated" and say which field. Only CZ, GR, IT CUI, RO, HR, SK recovery plan, ES and UK rows are "published".
- Wave-3 pair W3CW3601 (Finland, CEF grant 101122524) is labelled "exact shared identifier", but the dataset notices hold the project name, not the grant number, and the CINEA list holds only the acronym. Under this slice's rule that is not an identifier join; no row written.
- Greece PDE: the first Diavgeia document naming a code can be the buyer's own decision shortly before the call. 49 procedures are dated; the shortest lead is 9 days and 9 procedures have under 90 days. Short leads here should be read as "decision published", not as a funding signal.

## Still open

- Date the 33 Polish (5 of them have a candidate page, listed above), 25 Romanian, 13 Italian CUI, 52 EU-number, 20 Portuguese PRR, 2 Finnish, 9 German and 7 Estonian procedures that quote a code without a shown register date.
- Bundles for RO (mfe.gov.ro unreachable tonight), HR, BG, PT 2030.
- Latvian numbers without the body segment (not scanned).
- The SAE collective-decision codes (EL) and World Bank project ids (HR) from the shape hunt.

## Files

- Rows: /bulk2/runs/prompthack-viran/work/w4-funnel/parts/codes.jsonl (one JSON per procedure and signal; rows with date null are "ancestor found, date not shown").
- Scan extract (never repeat the scan): codes/scan/hits.jsonl (2,947 code occurrences), codes/scan/hunt.jsonl; tender-side passages codes/tender_texts.jsonl; register dates not before the call codes/rows_late.json; bundle map codes/bundle_map.json; bundle failures codes/bundle_fails.json.
- Scripts: codes/d1_scan.py (scan), d3_join.py and d3b_patch.py (register joins), d4_extract.py (tender passages), d5_bundles.py and d7_fixquotes.py (bundles), d6_part.py (part file), d8_stats.py and d9_section.py (this section).
- Bundles: /bulk3/runs/prompthack-viran/evidence/<signal_id>/W4FU-C-<number>/ ; tender side of every bundle is the text held in Viran's dataset (tender.txt), signal side fetched live on 28 Nov 2026.


## Slice: plans, programmes and decisions

# Slice "plans": references to earlier public documents that the call itself quotes (all countries except FI, SE, NO, DK, IS; no EU-fund or investment-register codes)

Written 2026-11-28 by the w4-funnel sub-agent for slice P. Part file: /bulk2/runs/prompthack-viran/work/w4-funnel/parts/plans.jsonl. Scripts and extracts: /bulk2/runs/prompthack-viran/work/w4-funnel/plans/. Downloads: /bulk3/runs/prompthack-viran/w4-funnel/plans/. Bundles: /bulk3/runs/prompthack-viran/evidence/<signal_id>/W4FU-P-*.

## What was scanned

Of the 8,615 target procedures, 5,812 are in this slice (8,884 competition notices). Their notice text and 37,124 tender documents (4,081 procedures have at least one document) were mined once for about 30 reference shapes (plan numbers, decision numbers, consultation numbers, national prior notices). Every row below is a token that the call notice or a tender document quotes and that also stands in an earlier public document, or an earlier notice under the same procedure id. Dates are the day the earlier document was public, read from its source. Rows whose only date is in the tender text carry date null.

## Numbers per family

| family | signal | rows strong | soft | undated | procedures with dated strong signal | procedures soft only | procedures undated only | median lead (days, first signal per procedure) | p25-p75 | bundles |
|---|---|---|---|---|---|---|---|---|---|---|
| cz-ezak-market-consultation | market_consultation | 1 | 0 | 0 | 1 | 0 | 0 | 164 | 164-164 | 1 |
| el-diavgeia-annual-procurement-programme | plan_line | 10 | 0 | 0 | 6 | 0 | 0 | 159.0 | 49-167 | 6 |
| el-diavgeia-approval-decision | council_decision | 82 | 0 | 0 | 46 | 0 | 0 | 77.0 | 6-230 | 14 |
| el-diavgeia-budget-commitment | other | 109 | 0 | 0 | 67 | 0 | 0 | 21 | 11-74 | 14 |
| el-diavgeia-grant-approval | programme_line | 1 | 0 | 0 | 1 | 0 | 0 | 252 | 252-252 | 0 |
| el-diavgeia-inclusion-decision | programme_line | 29 | 0 | 0 | 18 | 0 | 0 | 900.5 | 237-1309 | 6 |
| el-kimdis-request | plan_line | 197 | 0 | 0 | 128 | 0 | 0 | 15.0 | 6-43 | 14 |
| hu-ekr-market-consultation | market_consultation | 104 | 0 | 0 | 104 | 0 | 0 | 49.0 | 32-93 | 22 |
| lv-iub-planning-notice | market_consultation,prior_notice | 164 | 0 | 0 | 106 | 0 | 0 | 43.5 | 24-114 | 16 |
| pl-plan-postepowan | plan_line | 104 | 0 | 0 | 104 | 0 | 0 | 81.5 | 10-185 | 24 |
| pt-official-journal-spending-authorisation | council_decision | 4 | 0 | 0 | 4 | 0 | 0 | 20.0 | 7-33 | 4 |
| ro-seap-market-consultation | market_consultation | 18 | 0 | 0 | 11 | 0 | 0 | 145 | 37-293 | 10 |
| sk-government-resolution | council_decision | 7 | 0 | 2 | 7 | 0 | 2 | 762 | 762-770 | 4 |
| uk-fts-market-engagement | market_consultation | 67 | 0 | 0 | 41 | 0 | 0 | 108 | 56-197 | 10 |
| uk-fts-pipeline-notice | plan_line | 28 | 0 | 0 | 15 | 0 | 0 | 274 | 168-419 | 10 |
| uk-fts-planned-procurement | prior_notice | 11 | 0 | 0 | 9 | 0 | 0 | 48 | 29-63 | 9 |

Total: 938 rows (936 strong dated, 0 soft, 2 undated), 530 procedures with at least one row, 528 with a dated strong signal, 164 bundles.

Procedures with a dated strong signal by country: EL 146, LV 106, HU 104, PL 104, GB 45, RO 11, SK 7, PT 4, CZ 1
By sector: it 128, medical 107, other 105, lab 47, construction 38, services 33, energy 25, furniture 23, transport 22
- cz-ezak-market-consultation by sector: it 1
- el-diavgeia-annual-procurement-programme by sector: medical 4, lab 1, transport 1
- el-diavgeia-approval-decision by sector: it 16, medical 10, other 8, lab 5, construction 3, transport 2, energy 2
- el-diavgeia-budget-commitment by sector: it 20, other 20, medical 9, energy 7, lab 4, construction 2, transport 2, services 2, furniture 1
- el-diavgeia-grant-approval by sector: medical 1
- el-diavgeia-inclusion-decision by sector: it 5, other 4, lab 3, medical 2, energy 2, services 1, construction 1
- el-kimdis-request by sector: it 41, other 32, medical 15, lab 11, energy 9, transport 7, services 6, construction 5, furniture 2
- hu-ekr-market-consultation by sector: medical 31, other 22, it 17, lab 15, services 6, transport 5, energy 3, furniture 3, construction 2
- lv-iub-planning-notice by sector: medical 29, it 24, other 19, lab 12, construction 7, furniture 7, energy 3, services 3, transport 2
- pl-plan-postepowan by sector: it 26, other 19, construction 15, medical 12, furniture 11, lab 7, energy 7, transport 4, services 3
- pt-official-journal-spending-authorisation by sector: it 2, construction 1, services 1
- ro-seap-market-consultation by sector: medical 4, other 4, construction 1, it 1, lab 1
- sk-government-resolution by sector: medical 6, other 1
- uk-fts-market-engagement by sector: services 14, it 9, construction 5, medical 4, transport 4, other 3, lab 1, energy 1
- uk-fts-pipeline-notice by sector: services 6, construction 3, other 2, medical 2, it 1, energy 1
- uk-fts-planned-procurement by sector: construction 5, other 2, it 1, services 1
Medical and lab procedures with a dated strong signal: 154.

164 bundles written, all pass validate.py. Countries with bundles: Greece, Hungary, Poland, United Kingdom, Latvia, Romania, Portugal, Slovakia, Czechia. Reference kinds with bundles: plan line, market consultation, government or board decision, programme inclusion decision, budget commitment, national prior notice.

## Families

### pl-plan-postepowan (Poland, plan line)

- Rule: A Polish buyer lists a purchase in its published annual plan (plan postępowań); the BZP call notice then quotes the plan number and the line (sections 2.9 and 2.10).
- Where public: ezamowienia.gov.pl open API, no key. Call: `https://ezamowienia.gov.pl/mo-board/api/v1/notice?NoticeType=ContractNotice&PublicationDateFrom=<day>&PublicationDateTo=<day>&NoticeNumber=<number>`. Plan version: `https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetNoticeQuery?noticeNumber=<plan number/version/P>`.
- Scanned and found: 150 BZP procedures (source ezamowienia) scanned; 124 call notices quote a plan number and line (26 do not); for 104 the line stands in a plan version published at least 1 day before the call (strong, median lead 81.5 days); for 20 the line was first added on the call day or later (not counted). The date is the publication day of the earliest plan version holding that line, found by stepping through the versions.
- Notes: The copy of the call in the dataset does not carry sections 2.9 and 2.10, so the tender quote is read from the BZP call notice itself. In the dataset the plan number shows only in the result notice, which is later than the call. The 252 Polish procedures that are in the sample through TED were not covered: TED notices do not carry the plan field. In 6 cases the earliest version had another object at that line number, so the version the call cites was used.

### hu-ekr-market-consultation (Hungary, market consultation)

- Rule: A Hungarian buyer that ran a public preliminary market consultation (EPK) in EKR names its EKR number in the contract notice.
- Where public: EKR public API, no key: `https://ekr.gov.hu/eljarastar/api/public/eljaras/<EKR id>?relevansReszek=false` (Accept: application/json); human page `https://ekr.gov.hu/eljarastar/eljaras/<EKR id>`. The record gives the launch day (meginditasDatum) and the procedure kind (EPK).
- Scanned and found: 193 EKR procedures scanned; 107 carry the consultation phrase; 104 quote a consultation EKR number different from their own; all 104 resolve to an EPK record launched at least 1 day before the call (strong, median lead 49.0 days).
- Notes: This is the densest family: more than half of the Hungarian national procedures in the sample. 46 of the 104 are medical or lab purchases. The consultation list in EKR is a complete forward feed.

### uk-fts-pipeline-notice, uk-fts-market-engagement, uk-fts-planned-procurement (United Kingdom, same procedure)

- Rule: Under the Procurement Act 2023 a UK buyer publishes pipeline (UK1), preliminary market engagement (UK2) and planned procurement (UK3) notices under the same procurement identifier (OCID) as the later tender notice (UK4).
- Where public: Find a Tender open API: `https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/<ocid>`; notice pages `https://www.find-tender.service.gov.uk/Notice/<id>`. The box IP gets 429 on the API and 403 on the pages; fetched through Fly.
- Scanned and found: 107 procedures quote an OCID in the call or its documents (sources uk_find_a_tender, etendersni, others); 107 checked against the record (tender release within 10 days of the call date); 45 have at least one planning notice published at least 1 day before the call: UK2 67 rows, UK1 28 rows, UK3 11 rows. Median leads: UK1 274 days, UK2 108 days, UK3 48 days.
- Notes: Join is "same procedure" (same OCID). Northern Ireland calls on etendersni quote the Find a Tender OCID in their documents, so they join too.

### el-diavgeia-* (Greece, decisions on Diavgeia)

- Rule: A Greek call quotes the Diavgeia number (ADA) of the decisions behind it: approval of the purchase, budget commitment, inclusion in a funding programme, annual procurement programme. Each ADA is a public, dated document.
- Where public: Diavgeia open API, no key: `https://diavgeia.gov.gr/luminapi/api/decisions/<ADA>` (type, subject, publishTimestamp); PDF `https://diavgeia.gov.gr/doc/<ADA>`.
- Scanned and found: 230 Greek procedures scanned; 122 quote at least one ADA (487 distinct); 617 (tender, ADA) pairs resolved for 120 procedures. Kept only decisions that are specific to the purchase: dropped 203 pairs of other decision types (own tender declaration, circulars, committee acts), 51 quoted by more than 2 procedures (generic), 99 failing the purchase keyword test, 33 not earlier than the call. Kept: budget commitment 67 procedures (median lead 21 days), approval decision 46 (77.0 days), inclusion decision 18 (900.5 days), annual procurement programme 6 (159.0 days).
- Notes: Budget commitments are filed under signal "other". The long inclusion-decision leads are real programme signals (a project is admitted to a funding programme years before its tenders); a programme decision can cover several tenders, so it says "this buyer will buy for this project", not which lot.

### el-kimdis-request (Greece, registered purchase request)

- Rule: A Greek buyer registers a primary or approved request in KIMDIS before the call; the call quotes its number (ADAM, ..REQ.........).
- Where public: KIMDIS open data: `POST https://cerpp.eprocurement.gov.gr/khmdhs-opendata/request?page=0` with body {"referenceNumber": "<ADAM>"}; document `https://cerpp.eprocurement.gov.gr/khmdhs-opendata/request/attachment/<ADAM>`.
- Scanned and found: 189 procedures quote a request number (277 pairs). 196 pairs have the submission day read from the KIMDIS record (published; median lead 18.0 days); 1 have a date bracketed by the register running number between two dated neighbours at most 7 days apart (date_basis estimated, later bound used); 0 have no date ("ancestor found, date not shown"); 80 were filed on the call day or later.
- Notes: The KIMDIS API answered 502 for most of the evening of 2026-11-28 and came back near the end; 275 of the 277 records were then fetched, the rest come from records cached by lane greece-kimdis. 61 of the 189 procedures have only requests filed on the call day or later, so for them the request gives no lead.

### pt-official-journal-spending-authorisation (Portugal, government act)

- Rule: A Portuguese buyer that needs multi-year spending gets a named authorisation in the official journal (portaria de extensão de encargos, Council of Ministers resolution) and quotes it in the tender programme.
- Where public: Diário da República `https://diariodarepublica.pt/dr/detalhe/...` (the page renders only for a crawler user agent; PDFs on files.diariodarepublica.pt) and the Madeira journal JORAM `https://joram.madeira.gov.pt/joram/1serie/...pdf`.
- Scanned and found: 644 Portuguese procedures scanned; 66 quote a 2023 or later act with a number (47 distinct acts); most are delegations of powers to the board, which name no purchase. 4 acts name the purchase and were found in the journal with their publication day (strong): Portaria 417/2026/2, Resolução do Conselho de Ministros 96/2026 and 9/2026, Portaria 133/2026 (JORAM). Leads 7, 33, 142 and 7 days.
- Notes: Small but exact: the act names the buyer, the purchase and the yearly amounts. Dropped as not a purchase signal: RCM 31/2026 (board appointment), Despacho 10049/2025 and 7278/2026 (delegations).

### sk-government-resolution (Slovakia, government decision)

- Rule: A Slovak tender quotes the government resolution that funds or designates its project.
- Where public: Slov-Lex `https://static.slov-lex.sk/static/SK/ZZ/2024/205/vyhlasene_znenie.html` (resolution 389 of 3 July 2024, published 24 July 2024 as 205/2024 Z. z.); government sessions on rokovania.gov.sk.
- Scanned and found: 180 UVO procedures scanned; 14 quote a government resolution; 7 procedures quote resolution 389 (hospital project named a strategic investment; equipment tenders about 2 years later, strong); 2 quote resolution 168 of 29 April 2026 whose page was not located (undated); the rest quote general policy resolutions (green procurement, central IT contracts, anti-corruption), which are no purchase signal.

### cz-ezak-market-consultation (Czechia, market consultation)

- Rule: A Czech buyer that ran a preliminary market consultation describes it in the tender documentation; some link the consultation entry on their E-ZAK profile.
- Where public: E-ZAK buyer profiles list consultations under "Předběžné tržní konzultace", for example `https://zakazky.zdarns.cz/vz00001278`.
- Scanned and found: 231 Czech procedures scanned; 6 mention a consultation; 1 links a public consultation entry (strong, lead 164 days); 3 name only the suppliers consulted (no public document); 1 describes a questionnaire with no public entry; 1 says no consultation took place. One council resolution specific to a tender (Pardubický kraj R/1216/26) is dated the day before the call and was not located as a public document.

### lv-iub-planning-notice (Latvia, national prior notice and consultation with suppliers)

- Rule: A Latvian call notice names its earlier planning notice (prior information notice, or "paziņojums par apspriedi", the consultation with suppliers); the call page on the IUB publication system links it under "Iepriekšējā plānošana".
- Where public: IUB publication system notice pages `https://eformsb.pvs.iub.gov.lv/show/<uuid>` (publication day on the page); IUB open data daily files `https://open.iub.gov.lv/data/notice/<yyyy>/<mm>/<dd-mm-yyyy>.json`.
- Scanned and found: 190 IUB procedures scanned; 106 carry a non-empty previousPlanningNoticeId in the dataset notice (164 numbers). The number is internal, but the call page links the same notices by uuid: all 106 procedures have at least one linked planning notice published at least 1 day before the call (strong; 90 consultation rows, 74 prior information rows; median lead 43.5 days).
- Notes: The token is the uuid of the planning notice, read from the link on the call page; the tender text in the bundles is that call page with link targets kept. A cross-check by buyer registration number plus same title in IUB open data found an earlier planning notice for 102 of the 106. IUB open data holds 22,418 planning notices since 2024 (12,161 supplier consultations, 10,257 prior or periodic information notices): a complete forward feed.

### ro-seap-market-consultation (Romania, market consultation)

- Rule: A Romanian notice states whether a market consultation was held and sometimes quotes its SEAP number (MC.......).
- Where public: SEAP public API, no key: `POST https://www.e-licitatie.ro/api-pub/MCNoticeCommon/GetMCNoticeList/` with body {"pageSize":5,"pageIndex":0,"sortProperties":[],"noticeNo":"<MC number>"} (also takes publicationDateStart and publicationDateEnd); record `https://www.e-licitatie.ro/api-pub/PublicMCNotice/GetView/<mcNoticeId>`; human page `https://www.e-licitatie.ro/pub/notices/mc-notice/view/<mcNoticeId>`.
- Scanned and found: 233 Romanian procedures scanned; 201 carry the field "S-a organizat o consultare de piata" (172 no, 26 yes); 11 procedures quote a consultation number (18 pairs); all 18 resolve to a published SEAP consultation at least 1 day before the call (strong, median lead 145 days).
- Notes: The 15 or so procedures that answer "yes" without a number cannot be joined by identifier. The SEAP consultation list is a complete forward feed and can be read by date window.

## Worked cases

- **NEFÜ Nemzeti Egészségügyi Fejlesztési Ügynökség Nonprofit Korlátolt Felelősségű Társaság** (HUN, Orvostech. eszközök beszerzése EBP2024 keretében). What we saw: 2025-12-08, EKR public preliminary market consultation (public API record), https://ekr.gov.hu/eljarastar/api/public/eljaras/EKR002392372025?relevansReszek=false. What we predicted: A tender from NEFÜ Nemzeti Egészségügyi Fejlesztési Ügynökség Nonprofit Korlátolt Felelősségű Társaság quoting consultation EKR002392372025. What happened: call on 2026-07-16, https://ekr.gov.hu/portal/kozbeszerzes/eljarasok/EKR001239982026/reszletek (220 days later). Join: identifier `EKR002392372025`. Bundle `market-consultation-notices/W4FU-P-0413`.
- **MIASTO I GMINA KIERNOZIA** (POL, Poprawa efektywności energetycznej budynku Szkoły Podstawowej w Kiernozi). What we saw: 2026-01-14, ezamowienia.gov.pl, plan postepowan (annual procurement plan) version 2026/BZP 00032213/01/P, https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetNoticeQuery?noticeNumber=2026%2FBZP%2000032213%2F01%2FP. What we predicted: A call from MIASTO I GMINA KIERNOZIA for "Poprawa efektywności energetycznej budynku Szkoły Podstawowej im. T. Kościuszki w Kiernozi" in II kwartał (plan line 1.1.3, estimated 68 500,00 PLN). What happened: call on 2026-08-13, https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/08def916-c232-c864-962b-1200013135a6 (211 days later). Join: identifier `2026/BZP 00032213`. Bundle `funnel-pl-plan-postepowan/W4FU-P-0514`.
- **Ústredná vojenská nemocnica SNP Ružomberok - FN** (SVK, Dvojrovinný systém pre RDG pracovisko). What we saw: 2024-07-24, Slov-Lex, Collection of Laws 205/2024 Z. z. (government resolution no. 389 naming a hospital project a strategic investment), https://static.slov-lex.sk/static/SK/ZZ/2024/205/vyhlasene_znenie.html. What we predicted: A tender from Ústredná vojenská nemocnica SNP Ružomberok - FN citing č. 389 z 3. júla 2024. What happened: call on 2026-08-25, https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1415053 (762 days later). Join: identifier `č. 389 z 3. júla 2024`. Bundle `funnel-sk-government-resolution/W4FU-P-0608`.
- **Carmarthenshire County Council** (GBR, South West Wales Regional Civil Engineering Contractors Framework 2027). What we saw: 2025-05-22, FTS pipeline notice (UK1), https://www.find-tender.service.gov.uk/Notice/025318-2025. What we predicted: A tender notice from Carmarthenshire County Council under ocds-h6vhtk-051f41. What happened: call on 2026-10-15, https://www.find-tender.service.gov.uk/Notice/097425-2026 (511 days later). Join: same procedure `ocds-h6vhtk-051f41`. Bundle `uk-pipeline-notices-all/W4FU-P-0312`.
- **Spitalul Universitar de Urgenta Militar Central "Dr. Carol Davila"** (ROU, MATERIALE CONSUMABILE PENTRU ECHIPAMENTE MEDICALE - CUI 50). What we saw: 2026-02-12, SEAP market consultation notice (public list API record), https://www.e-licitatie.ro/pub/notices/mc-notice/view/100166205. What we predicted: A tender from Spitalul Universitar de Urgenta Militar Central "Dr. Carol Davila" quoting consultation MC1036555. What happened: call on 2026-07-07, https://www.e-licitatie.ro/pub/notices/CN1094174 (145 days later). Join: identifier `MC1036555`. Bundle `market-consultation-notices/W4FU-P-0702`.

## What failed and why

- Croatia: 116 procedures carry "Evidencijski broj nabave", the line id of the buyer's procurement plan, and one names the plan version. EOJN answered 429; no plan line was resolved. Open.
- Romania: council decisions (HCL) are quoted by 10 procedures, few name the purchase, none resolved.
- Portugal: of 47 quoted acts only 4 name the purchase; delegations of powers were dropped.
- Spain (consulta preliminar 12 procedures, acuerdo 10), France (délibération 5), Netherlands (70), Lithuania (77), Italy (consultation 32), Estonia (14), Germany (1 Vorlage): the phrase is boilerplate or carries no number that leads to a public document. Zero strong rows; this is a result, not a gap in the scan.
- Italy: 152 procedures quote a delibera or determina with number and date; the acts sit on each body's own albo pretorio with no common address. Not pursued.
- National prior notices outside the UK and Latvia (in Latvia the dataset field previousPlanningNoticeId holds an internal number that is not in IUB open data; the link on the call page solved it): a second scan of the 6,628 competition notices from national portals (4,539 procedures) found no national prior notice number in Slovenia, Slovakia or Czechia that differs from the call itself; Hungary 1 case, Estonia 3 and Germany 4 sit in TED notices, and TED-to-TED links are the lead's.
- Greece: 80 of 277 quoted request numbers were registered in KIMDIS on the call day or later; they give no lead and are not in the part file.
- UK: Find a Tender blocks the box IP; all fetches went through Fly.

## What contradicts an earlier claim

- The lab card gr-kimdis-approved-requests-equipment is marked dead with a lead of about 5 days. Partly confirmed, partly not: of 189 procedures that quote a request, 61 have only requests filed on the call day or later; for the other 128 the lead read from the KIMDIS record is a median of 15.0 days. The decisions behind the same calls on Diavgeia are earlier: approval decisions a median of 77.0 days, annual procurement programmes 159.0 days, inclusion decisions 900.5 days. The request is the last step, not the first public trace.
- Market consultations are not rare everywhere: in Hungary 104 of 193 national procedures (54%) name a public consultation with a median lead of 49 days; in the UK 41 of 107 procedures with an OCID had a market engagement notice; in Latvia 106 of 190 national procedures link an earlier planning notice.
- Polish plan lines are not all early: of 124 calls that cite a plan line, 20 got the line on the call day or later, and a quarter of the rest have a lead of 10 days or less. Median 81.5 days.

## Forward feeds this slice found (complete lists that can be read every day, no key)

- Hungary: EKR public preliminary market consultations (procedure kind EPK). 54% of the national procedures in the sample were announced this way, median 49 days ahead.
- Latvia: IUB planning notices in the open data daily files (about 600 a month). 56% of the national procedures in the sample link one, median 43.5 days ahead.
- Poland: plan postępowań versions on ezamowienia.gov.pl. 69% of the BZP calls in the sample had their line in a plan at least 1 day ahead, median 81.5 days; the line gives object, estimated value and planned quarter.
- Romania: SEAP market consultation notices (MC numbers) by date window.
- United Kingdom: Find a Tender UK1, UK2 and UK3 notices; the OCID carries through to the tender.
- Greece: Diavgeia decisions by type (annual procurement programme, inclusion decision, approval of a purchase) per buyer.

## Still open

- Croatia: plan lines by "Evidencijski broj nabave" (116 procedures) once EOJN can be read.
- Slovakia: resolution 168 of 29 April 2026 (2 procedures, undated rows).
- Poland: the 252 procedures that are in the sample through TED and the 34 from platformazakupowa were not checked against plans.
- Hungary: the annual procurement plan in EKR is not quoted by the notices, so it gives no identifier join.
- Romania: about 15 procedures answer "yes" to the consultation field without a number; council decisions unresolved.
- Italy: delibera and determina numbers (152 procedures) not resolved.
- Every count here is for the 530 procedures of the slice that carry such a reference; the share of all 5,812 slice procedures with a dated strong signal is 9.1%.



## Slice: Nordic portals

# Nordic slice (FI, SE, NO, DK, IS): non-code signals public before the call

Lane w4-funnel, slice "nordic" (bundle letter N). State at 19:50 UTC, 28 Nov 2026.
Part file: /bulk2/runs/prompthack-viran/work/w4-funnel/parts/nordic.jsonl. Scripts and extracts: /bulk2/runs/prompthack-viran/work/w4-funnel/nordic/. Bundles: /bulk3/runs/prompthack-viran/evidence/<signal_id>/W4FU-N-<n>/.

## Headline

- Target procedures in the slice: 2,803 (FI 1,239; NO 847; SE 446; DK 248; IS 23).
- Rows written: 587 (strong 238, soft 349, undated 0). Procedures with at least one row: 448; with at least one STRONG row: 213 (FI 140, NO 55, DK 13, SE 5, IS 0). That is 7.6% of the slice with a strong, dated, non-code earlier signal.
- Median lead of strong rows: 78 days.
- Bundles written and validated (validate.py, all pass): 263 (FI 153, NO 72, DK 29, SE 9); 31 of them are soft and say so in the note. By signal type: {"prior_notice":71,"market_consultation":113,"cancelled_predecessor":47,"recurrence":2,"plan_line":1,"other":21,"no_winner_predecessor":8}.
- Rows by signal and strength: {"('cancelled_predecessor', 'soft')":90,"('cancelled_predecessor', 'strong')":39,"('contract_end', 'soft')":5,"('council_decision', 'soft')":16,"('market_consultation', 'soft')":111,"('market_consultation', 'strong')":104,"('no_winner_predecessor', 'strong')":8,"('other', 'soft')":7,"('other', 'strong')":20,"('plan_line', 'soft')":74,"('prior_notice', 'soft')":29,"('prior_notice', 'strong')":65,"('recurrence', 'soft')":17,"('recurrence', 'strong')":2}.
- Strong means: the call and the earlier public document share an exact token (buyer reference / case number), or the call's portal record names the earlier notice's publication number, or the earlier notice sits in the same portal procedure as the call. Three NO rows are strong on the brief's second ground only (the call's own title says "ny utlysning" and repeats the cancelled call's title; join "organisation+object"); drop them if the headline must be identifier-only.
- 25 SE/DK rows are TED-to-TED pairs found through the buyer's own reference number (field "ted_to_ted": true), listed so the lead can dedupe against the TED link work.
- Person data: contact fields are stripped from the saved signal/tender text; an e-mail check and a contact-cue-word check ran over all quotes, and the quotes taken from tender documents were read by eye. None found.

## Families

### 1. fi-hilma-same-procedure-prior (prior_notice / market_consultation, strong "same procedure")
Rule: if Hilma shows a prior information notice or a national market consultation (E1) in a procedure, expect the call in the same Hilma procedure.
Where public: https://www.hankintailmoitukset.fi/fi/public/procedure/{procedure}/enotice/{id}/ ; open JSON https://www.hankintailmoitukset.fi/web/api/public/procedure/{procedure}/enotice/{id} (old notices: /web/api/notices/{id}).
Scanned: 1,239 FI targets, 1,115 found in the Hilma index. rows 46 (strong 46, soft 0, undated 0); procedures 46 (strong 46); median lead 82 days (strong rows); bundles 46; by country {"FI":46}; top sectors {"other":12,"construction":10,"it":8,"services":8,"transport":4}. Signal ids: market-consultation-notices, funnel-fi-hilma-same-procedure-prior. Plus 2 strong rows reused from lane w3-finland-deep (same Hilma procedure, no bundle here).

### 2. fi-hilma-prior-other-procedure (prior_notice / market_consultation; strong only with a shared buyer reference)
Rule: if a Finnish buyer publishes a consultation or prior notice under its own diary number, expect a call carrying the same diary number, even when Hilma puts it in another procedure.
Where public: same Hilma API; the token is eForm.procurementProject.id.value (old notices: project.referenceNumber), e.g. "KELA/3171/2025", "HUS 507-2025".
Scanned: 166 candidate pairs (same business ID, matching title, different procedure); both JSONs fetched for 161: 59 share the reference (strong, join identifier); 8 more are named by the call in its linked-notice field (strong); the rest stay soft. rows 166 (strong 67, soft 99, undated 0); procedures 138 (strong 64); median lead 103 days (strong rows); bundles 71; by country {"FI":166}; top sectors {"it":40,"services":38,"medical":30,"construction":21,"other":19}.

### 2b. fi-hilma-linked-prior (prior_notice / market_consultation, strong identifier) and upgrades through the same field
Rule: if the call's own Hilma record names an earlier prior notice or consultation (field "linkedNotices" / previous-notice id, holding the earlier notice's publication number), that notice was the public early signal.
Where public: the call's Hilma JSON (same API); the number is the earlier notice's TED/Hilma publication number, so these pairs may also sit in the lead's TED link work.
Scanned: 1,115 FI calls in the Hilma index; 389 carry linked notices (mostly their own later award notices); 80 name a notice published before the call, in 75 procedures; 34 were already rows, 28 are earlier calls or awards and 1 a direct-award notice (not counted as signals here), 17 are new prior notices or consultations. rows 17 (strong 17, soft 0, undated 0); procedures 17 (strong 17); median lead 116 days (strong rows); bundles 17; by country {"FI":17}; top sectors {"it":7,"other":4,"transport":2,"construction":2,"lab":1}.
The same field upgraded 10 rows that were soft in families 2 and 11 (8 consultations or prior notices in another procedure, 2 earlier calls of the same folder).

### 3. fi-hilma-cancelled-same-title (cancelled_predecessor; strong only with a shared buyer reference)
Rule: if a Hilma procedure is stopped, expect a new call from the same buyer for the same object, usually within two months.
Scanned: 78 pairs from the w3 cancellation work; 11 share the buyer reference (strong), 67 soft. rows 78 (strong 11, soft 67, undated 0); procedures 75 (strong 11); median lead 27 days (strong rows); bundles 14; by country {"FI":78}; top sectors {"it":17,"services":16,"medical":12,"construction":9,"other":8}.

### 4. fi-helsinki-case-decision (council_decision / cancelled_predecessor)
Rule: if the City of Helsinki register shows a decision under case number HEL YYYY-NNNNNN that stops a tender or approves a purchase, expect a call quoting that number.
Where public: https://paatokset.hel.fi/fi/asia/hel-YYYY-NNNNNN (decision pages list body and decision date; the publication day is not shown, so date_basis is "estimated").
Scanned: 33 procedures whose documents quote 39 HEL numbers; 35 case pages opened (4 give 404); only 4 cases hold any decision dated before the call, the others hold the award decision made after the call. rows 5 (strong 2, soft 3, undated 0); procedures 3 (strong 2); median lead 33 days (strong rows); bundles 2; by country {"FI":5}; top sectors {"construction":3,"it":1,"medical":1}. The 2 strong rows are stop decisions that promise a new notice; the 3 soft ones concern Malmi hospital where the target notice is a commission after a design contest.

### 5. no-doffin-planning (market_consultation / prior_notice)
Rule: if a Norwegian buyer publishes a planning notice (RFI, market dialogue, "veiledende kunngjøring") on Doffin, expect a call with the same "Intern identifikator" or case number.
Where public: POST https://api.doffin.no/webclient/api/v2/search-api/search (type PLANNING), detail https://api.doffin.no/webclient/api/v2/notices-api/notices/{id}, page https://doffin.no/en/Notice/Details/{id}.
Scanned: 12,044 planning notices (2018-06 to 2026-11) against 847 NO targets; 84 candidate pairs in 65 procedures; 16 dropped as weak. rows 68 (strong 30, soft 38, undated 0); procedures 56 (strong 28); median lead 97 days (strong rows); bundles 40; by country {"NO":68}; top sectors {"construction":15,"it":14,"lab":13,"medical":8,"services":8}.

### 6. no-doffin-cancelled (cancelled_predecessor)
Rule: if a Doffin competition is cancelled, expect a new call under the same buyer reference or titled "ny utlysning".
Where public: Doffin search type CANCELLED_OR_MISSING_CONCLUSION_OF_CONTRACT, same detail API.
Scanned: 48 candidate pairs; 11 dropped weak, 3 from another year. rows 34 (strong 11, soft 23, undated 0); procedures 29 (strong 11); median lead 31 days (strong rows); bundles 16; by country {"NO":34}; top sectors {"construction":12,"services":6,"lab":5,"other":3,"medical":3}.

### 7. no-einnsyn-case-file (signal "other": journal entry in the buyer's public case file; closest to council_decision)
Rule: if a state body's journal on eInnsyn shows a purchase case file (needs survey, contract strategy, value estimate), expect a call quoting that case number.
Where public: https://api.einnsyn.no/search?saksnummer=YYYY/N&entity=Saksmappe , /saksmappe/{id}/journalpost (open, rate-limited).
Scanned: 192 NO procedures whose documents quote 212 case numbers; 238 token searches; 82 case files matched by buyer and title (79 procedures); 62 of them have no journal entry published before the call. rows 20 (strong 20, soft 0, undated 0); procedures 20 (strong 20); median lead 129 days (strong rows); bundles 16; by country {"NO":20}; top sectors {"it":8,"other":4,"services":3,"transport":2,"construction":2}. Signal date = day the first journal entry was published in eInnsyn.

### 8. sedk-same-reference-retender (cancelled_predecessor / no_winner_predecessor, strong identifier)
Rule: if a Danish or Swedish buyer cancels a call or closes it with no winner, expect a new call ("Genudbud", "Re-tender") under the same case number.
Where public: TED notice pages (https://ted.europa.eu/en/notice/-/detail/{n}) and the portal listings (eu.eu-supply.com, e-avrop.com); token = TED "Internal identifier", eu-supply "reference", e-avrop "DiaryNumber".
Scanned: 717 SE/DK/IS targets, 565 with a reference token; 140 candidate pairs with an earlier dataset notice of another tender id; 85 dropped (buyer differs: mostly short numeric references), 14 dropped (title differs), 2 same-week republications. rows 23 (strong 23, soft 0, undated 0); procedures 12 (strong 12); median lead 25 days (strong rows); bundles 23; by country {"DK":22,"SE":1}; top sectors {"services":7,"medical":6,"it":5,"construction":4,"transport":1}. All 8 no-winner rows show "No winner was chosen and the competition is closed" in the result notice.

### 9. sedk-same-reference-prior (prior_notice / market_consultation, strong identifier) and sedk-same-reference-earlier-call (soft)
rows 7 (strong 7, soft 0, undated 0); procedures 6 (strong 6); median lead 62 days (strong rows); bundles 7; by country {"SE":4,"DK":3}; top sectors {"transport":2,"lab":1,"other":1,"construction":1,"medical":1}.
Earlier call under the same reference where the new call does not say it re-tenders (kept soft although a number is shared): rows 5 (strong 0, soft 5, undated 0); procedures 5 (strong 0); median lead 39 days (soft rows); bundles 5; by country {"SE":1,"DK":4}; top sectors {"it":1,"furniture":1,"services":1,"medical":1,"construction":1}.

### 10. sedk-national-prior-same-buyer-title (soft)
Rule: prior notice or RFI of the same buyer on a national portal with the same object words.
Scanned: 75 national-portal prior notices in the dataset (mercell 57, udbud 5, clira 4, utbodsvefur 4, eu_supply 3, eavrop 2). rows 3 (strong 0, soft 3, undated 0); procedures 3 (strong 0); median lead 51 days (soft rows); bundles 3; by country {"SE":3}; top sectors {"services":2,"furniture":1}.

### 11. Soft rows: plans, decisions, contract ends, earlier rounds
- fi-hilma-same-folder-earlier-round (recurrence; soft, except 2 rows where the call's Hilma record links the earlier call, bundles funnel-fi-hilma-linked-earlier-call/W4FU-N-0238 and -0239): rows 19 (strong 2, soft 17, undated 0); procedures 10 (strong 2); median lead 362 days (strong rows); bundles 2; by country {"FI":19}; top sectors {"construction":13,"services":4,"transport":1,"it":1}.
- fi-hilma-procurement-plan (plan_line, soft): Hilma's procurement-plan module matched 1 call. rows 1 (strong 0, soft 1, undated 0); procedures 1 (strong 0); median lead 18 days (soft rows); bundles 1; by country {"FI":1}; top sectors {"other":1}.
- Reused from earlier lanes without re-opening the documents (all soft, no bundles here; field "reused_from" gives lane and case id):
  - reused-dataset-backtest-buyer-proc-plan (plan_line): 2 rows, 2 procedures, median lead 137 days, {"SE":2}
  - reused-dataset-backtest-fi-device-plan (plan_line): 4 rows, 4 procedures, median lead 383 days, {"FI":4}
  - reused-dataset-backtest-region-device-plan (plan_line): 6 rows, 5 procedures, median lead 285 days, {"SE":6}
  - reused-w3-finland-deep-buyer-calendar (plan_line): 52 rows, 51 procedures, median lead 162 days, {"FI":52}
  - reused-w3-finland-deep-contract-end-date (contract_end): 5 rows, 5 procedures, median lead 1434 days, {"FI":5}
  - reused-w3-finland-deep-court-annulment (other): 2 rows, 2 procedures, median lead 140 days, {"FI":2}
  - reused-w3-gates-wide-dk-defence-acquisition-plan (plan_line): 4 rows, 4 procedures, median lead 772 days, {"DK":4}
  - reused-w3-gates-wide-dk-energinet-lup (plan_line): 1 rows, 1 procedures, median lead 1357 days, {"DK":1}
  - reused-w3-gates-wide-fi-helsinki-project-plan (council_decision): 1 rows, 1 procedures, median lead 500 days, {"FI":1}
  - reused-w3-gates-wide-fi-hva-investplan (plan_line): 2 rows, 2 procedures, median lead 630 days, {"FI":2}
  - reused-w3-gates-wide-fi-municipal-procurement-start (council_decision): 2 rows, 2 procedures, median lead 24 days, {"FI":2}
  - reused-w3-gates-wide-fi-municipal-project-plan (council_decision): 2 rows, 2 procedures, median lead 442 days, {"FI":2}
  - reused-w3-gates-wide-fi-vn-finance-committee-lease (council_decision): 1 rows, 1 procedures, median lead 72 days, {"FI":1}
  - reused-w3-gates-wide-no-rhf-board-concept-approval (council_decision): 2 rows, 2 procedures, median lead 565 days, {"NO":2}
  - reused-w3-gates-wide-no-state-budget-hospital-loan (plan_line): 2 rows, 2 procedures, median lead 230 days, {"NO":2}
  - reused-w3-gates-wide-se-regsthlm-inriktning (council_decision): 2 rows, 2 procedures, median lead 559 days, {"SE":2}
  - reused-w3-meetings-wide-meetings-wide (council_decision): 3 rows, 3 procedures, median lead 292 days, {"DK":2,"FI":1}
  Skipped as code families (other slice): 14 w3-finland-deep pairs (grants, state/EU project money). 19 buyer-calendar pairs that lane calls "exact_identifier" are kept soft here because this lane did not re-read both documents.

## Two worked cases

1. Helsinki, finance control system (FI, cancelled_predecessor, bundle cancelled-tenders-same-object/W4FU-N-0047).
   Saw: 19 Dec 2025, procurement director's decision in case HEL 2025-014649, https://paatokset.hel.fi/fi/asia/hel-2025-014649/f0a6d1a6-8ca9-482f-b74b-b792dfa8445d : the tender "H005-25 talousohjauksen tietojärjestelmäratkaisut" is stopped and "a new, more precise contract notice will be published".
   Predicted: a new call from the City of Helsinki for the same system, quoting HEL 2025-014649.
   Happened: 18 Feb 2026, https://www.hankintailmoitukset.fi/fi/public/procedure/27616/enotice/41413/ ; the draft contract in the tender documents cites "hankintapäätöksessä HEL2025-014649". Lead 61 days (signal date estimated from the decision date).
2. Sykehusinnkjøp HF, mobile X-ray units (NO, market_consultation, bundle market-consultation-notices/W4FU-N-0164).
   Saw: 9 Apr 2025, Doffin planning notice "Invitasjon til markedsdialog - Mobile røntgenapparat", https://doffin.no/en/Notice/Details/2025-105669 , "Intern identifikator: 2024/35294".
   Predicted: a call from Sykehusinnkjøp for mobile X-ray units with the same internal identifier.
   Happened: 9 Sep 2025, https://doffin.no/en/Notice/Details/2025-112998 "Mobile røntgenapparat til Helseforetakene i HSØ", same identifier 2024/35294. Lead 153 days.
Also: Banedanmark sleepers (DK): cancellation notice 22 Dec 2025 https://ted.europa.eu/en/notice/-/detail/854053-2025 , "Re-tender" 22 May 2026 https://ted.europa.eu/en/notice/-/detail/352284-2026 , shared identifier 2024-23087, 151 days (W4FU-N-0232). DSS HR handbooks (NO): eInnsyn journal entry "Behovskartlegging - digitale HR-håndbøker" published 14 Oct 2025 in case 25/974, call 27 Mar 2026 https://doffin.no/en/Notice/Details/2026-106093 quoting "Saksnr. 25/974", 164 days (W4FU-N-0193).

## What failed and why

- Council / board decisions quoted by number in tender documents: case-number shapes are common (FI 147, SE 177, NO 231, DK 85 procedures), decision phrases are rare (FI 21, SE 11, NO 11, DK 5) and mostly generic policy text. Result: 0 strong council_decision rows; 16 soft ones (3 Helsinki, 13 reused).
- SE diarienummer (76 procedures) and DK sagsnummer (78 procedures) could not be resolved in a public diarium or postliste in the time given: there is no national open API like eInnsyn, each municipality or region has its own search. Empty reference type: SE/DK council_decision 0 strong rows from 154 procedures with a token.
- Helsinki: of 35 case pages opened, 31 hold only decisions after the call (the award). The case number is a join key, not an early signal, in 9 of 10 cases.
- eInnsyn: 62 of 82 matched case files have no public journal entry before the call; the journal is published after the fact for most purchases. One token form mismatch (tender "25/02611", eInnsyn "2025/2611") kept as a row without bundle. Only state bodies and a few municipalities are in eInnsyn.
- Doffin: a planning notice never shares the call's procedure id (0 of 825 call timelines list one); the only hard link is the buyer's "Intern identifikator" or a case number typed into the heading. 15 calls carry a "previous notice" field.
- Hilma procurement plans: 1 soft match. The plan module is used by few buyers.
- eu-supply pages need a session (HTTP 302); for those ends the bundle holds the portal record as stored in Viran's dataset and says so.
- IS: 23 targets, 4 national prior notices in the dataset, 0 rows.
- contract_end: only 5 soft rows reused from w3-finland-deep; no tender in the slice quotes the ending contract's number together with a public dated source.

## Contradictions and corrections to earlier claims

- "The dataset's first call is the first call": not so. On Doffin, 52 target procedures have an earlier competition notice in the same procedure; in Hilma 4 targets are later versions of an earlier call; in DK several targets are a second or third "Genudbud". Lead times measured from the dataset call are too long for these.
- "A case number in the tender leads to an earlier public decision": mostly false in this slice (Helsinki 4 of 35, eInnsyn 20 of 82).
- "National prior notices are linked to their call by the portal": in Finland 59 consultations sit in a different Hilma procedure than the call and are linked only by the buyer's diary number; in Norway all planning notices are in another procedure.
- A shared reference number alone is not enough in SE/DK: 85 of 140 same-token pairs were other buyers (short numeric references), and one Danish region's case number (1-23-4-72-20-25) also matched an unrelated call ("AI Billedplatform"); buyer and title must also agree.

## Open

- SE/DK public diaries (per-buyer) for the 154 procedures with a case number; DK udbud.dk and SE portal market dialogues outside the dataset.
- 99 + 67 soft FI pairs and 61 soft NO pairs have no shared number; reading the tender documents for a sentence naming the earlier notice could upgrade some.
- Reused plan and decision rows (soft) were not re-opened by this lane.


## Slice: construction chain

# Construction slice (bundle letter B): what was public before each building-related call

Scope: 1,623 building-related target procedures of Viran's sample (1,399 with a CPV 45/71 code or a works title, 224 by building wording only). By source: TED 341, Hilma 336, Doffin 251, BOAMP 180, others the rest. By country: FI 345, NO 252, FR 192, DE 110, PL 96, SE 77, ES 63, PT 62, others the rest. Call years: 2026: 983, 2025: 185, 2014-2024: the rest. Notice text of all 1,623 and 7,987 tender documents of 653 of them were scanned. CUP/CUI and EU-fund codes were left to the other sub-agent.

Totals in the part file (parts/construction.jsonl): 302 rows on 225 procedures; 49 strong rows on 45 procedures; 252 soft rows; 1 undated row; 191 rows carry a bundle id (141 bundles of this slice plus bundles that wave 3 already wrote for the re-listed pairs).
Strong rows by country: FI 23, DE 8, PL 6, NO 6, DK 2, RO 1, AT 1, EL 1, NL 1. Lead of strong rows: median 101, quartiles 55-362 (n=49).
Bundles written by this slice (case ids W4FU-B-...): 141 validated (49 strong, 92 soft); countries of rows with a bundle: FI 90, DE 20, FR 19, NO 15, PL 9, DK 6, RO 4, NL 4, CH 4, SE 4, HR 3, LT 3, AT 2, EE 2, ES 2, EL 1, CZ 1, IS 1, LV 1. Rows taken over from wave 3 point to the bundle that already existed for that pair.

Coverage: 45 of 1,623 building-related procedures (2.8%) have a strong earlier signal; 225 procedures have any row, strong or soft (about 14%; a few re-listed wave-3 pairs sit on sample targets outside the 1,623). Median lead of the strong rows is about three months; the name-matched chain steps (soft) lie one to two years ahead.

Strong means only this: the call notice or its tender document quotes a number that the earlier public document also carries. Everything joined by buyer plus building name is soft and is never in a headline count.

## Families: counts

| family | signal | rows | procedures | strong rows / procedures | soft rows | undated | bundles | median lead (days) | countries | call type (works/design/fit-out) |
|---|---|---|---|---|---|---|---|---|---|---|
| prior-notice-quoted-by-call | prior_notice | 19 | 19 | 19 / 19 | 0 | 0 | 19 | 74 | FI 11 DE 4 PL 2 RO 1 AT 1 | 13/1/5 |
| project-number-in-earlier-notice | construction_chain | 11 | 9 | 11 / 9 | 0 | 0 | 11 | 181 | NO 4 FI 4 PL 1 NL 1 DE 1 | 5/0/4 |
| earlier-call-quoted-by-call | construction_chain/no_winner_predecessor/other | 8 | 7 | 8 / 7 | 0 | 0 | 8 | 50 | PL 3 DE 3 EL 1 FI 1 | 1/1/5 |
| market-consultation-quoted-by-call | market_consultation | 7 | 7 | 7 / 7 | 0 | 0 | 7 | 142 | FI 7 | 5/2/0 |
| cancelled-predecessor-quoted-by-call | cancelled_predecessor | 2 | 2 | 2 / 2 | 0 | 0 | 2 | 66 | DK 2 | 0/1/1 |
| doffin-earlier-notice-quoted | construction_chain | 2 | 1 | 2 / 1 | 0 | 0 | 2 | 423 | NO 2 | 1/0/0 |
| w3-works-call-then-fitout | construction_chain | 44 | 43 | 0 / 0 | 44 | 0 | 15 | 478 | FI 37 DE 4 PT 3 | 0/0/43 |
| named-building-design-then-works | construction_chain | 31 | 31 | 0 / 0 | 31 | 0 | 31 | 540 | FI 9 FR 9 DE 3 NO 3 DK 2 ES 2 | 31/0/0 |
| design-notice-then-fitout | construction_chain | 21 | 20 | 0 / 0 | 21 | 0 | 17 | 639 | FI 21 | 0/0/20 |
| named-building-works-then-fitout | construction_chain | 19 | 19 | 0 / 0 | 19 | 0 | 19 | 606 | FI 5 FR 4 CH 2 DE 2 DK 2 RO 2 | 0/0/19 |
| fi-energy-certificate-permit-stage | permit | 16 | 16 | 0 / 0 | 16 | 0 | 0 | 287 | FI 16 | 5/0/11 |
| contractor-or-owner-release | other | 16 | 11 | 0 / 0 | 16 | 0 | 0 | 422 | FI 14 NO 1 DK 1 | 0/0/11 |
| design-notice-then-works | construction_chain | 15 | 9 | 0 / 0 | 15 | 0 | 5 | 980 | FI 15 | 6/0/3 |
| named-building-earlier-package | construction_chain | 12 | 12 | 0 / 0 | 12 | 0 | 12 | 401 | NO 3 CH 2 DE 2 FR 2 PL 2 FI 1 | 10/2/0 |
| named-building-market-consultation | market_consultation | 11 | 11 | 0 / 0 | 11 | 0 | 11 | 98 | HR 3 NO 3 FI 2 FR 1 IS 1 NL 1 | 10/1/0 |
| demolition-call-then-works | construction_chain | 11 | 11 | 0 / 0 | 11 | 0 | 7 | 226 | FI 6 NO 3 SE 2 | 9/0/2 |
| named-building-design-then-fitout | construction_chain | 10 | 10 | 0 / 0 | 10 | 0 | 10 | 784 | DE 4 FI 2 EE 1 FR 1 NL 1 RO 1 | 0/0/10 |
| named-building-prior-notice | prior_notice | 7 | 7 | 0 / 0 | 7 | 0 | 6 | 141 | FR 2 AT 1 DE 1 EE 1 FI 1 LV 1 | 5/1/1 |
| demolition-call-then-fitout | construction_chain | 6 | 5 | 0 / 0 | 6 | 0 | 4 | 754 | FI 4 NO 2 | 0/0/5 |
| no-nadag-borehole-record | other | 4 | 4 | 0 / 0 | 4 | 0 | 0 | 107 | NO 4 | 3/0/1 |
| fi-stm-hospital-investment-permit | permit | 4 | 4 | 0 / 0 | 4 | 0 | 0 | 1587 | FI 4 | 1/0/3 |
| named-building-cancelled-predecessor | cancelled_predecessor | 3 | 3 | 0 / 0 | 3 | 0 | 3 | 132 | LT 3 | 3/0/0 |
| design-contest-then-works | construction_chain | 3 | 3 | 0 / 0 | 3 | 0 | 2 | 709 | FI 3 | 3/0/0 |
| hel-street-area-permit | permit | 2 | 2 | 0 / 0 | 2 | 0 | 0 | 509 | FI 2 | 0/0/2 |
| hospital-works-then-equipment | construction_chain | 2 | 2 | 0 / 0 | 2 | 0 | 0 | 1776 | FI 2 | 0/0/2 |
| dk-quality-fund-commitment | programme_line | 2 | 2 | 0 / 0 | 2 | 0 | 0 | 4301 | DK 2 | 0/0/2 |
| no-state-budget-hospital-loan | programme_line | 2 | 2 | 0 / 0 | 2 | 0 | 0 | 1313 | NO 2 | 0/1/1 |
| fi-state-lease-decision | council_decision | 2 | 2 | 0 / 0 | 2 | 0 | 0 | 876 | FI 2 | 1/0/1 |
| school-fire-news | other | 2 | 2 | 0 / 0 | 2 | 0 | 0 | 401 | FI 2 | 2/0/0 |
| hospital-loan-tender | other | 1 | 1 | 0 / 0 | 1 | 0 | 0 | 2704 | FI 1 | 0/0/1 |
| no-rhf-board-gate | council_decision | 1 | 1 | 0 / 0 | 1 | 0 | 0 | 1355 | NO 1 | 0/0/1 |
| no-statsbygg-start-grant | programme_line | 1 | 1 | 0 / 0 | 1 | 0 | 0 | 3183 | NO 1 | 0/0/1 |
| se-locum-board-early-gate | council_decision | 1 | 1 | 0 / 0 | 1 | 0 | 0 | 528 | SE 1 | 1/0/0 |
| temporary-premises-tender | construction_chain | 1 | 1 | 0 / 0 | 1 | 0 | 0 | 359 | FI 1 | 1/0/0 |
| fi-government-transport-programme | programme_line | 1 | 1 | 0 / 0 | 1 | 0 | 0 | 549 | FI 1 | 0/1/0 |
| fi-zoned-public-plot | permit | 1 | 1 | 0 / 0 | 1 | 0 | 0 | 2140 | FI 1 | 0/0/1 |
| building-permit-number-in-tender | permit | 1 | 1 | 0 / 0 | 0 | 1 | 0 | - | PL 1 | 1/0/0 |

"strong rows / procedures" counts only rows with a quoted identifier and a dated earlier document. Families without the prefix "named-building", "…-quoted…", "project-number…", "doffin…" or "building-permit…" are wave-3 pairs that land on dataset targets, re-listed here as soft rows (159 rows, 104 procedures).

## Families: rule, where public, what the scan gave

### 1. Earlier notice number quoted by the call (strong; families prior-notice-, market-consultation-, earlier-call-, cancelled-predecessor-quoted-by-call)
- Rule: when a call or its documents quote the publication number of an earlier notice of another procedure (prior information notice, market consultation, earlier call), that earlier notice was the public warning for this call.
- Where public: TED notice page https://ted.europa.eu/en/notice/-/detail/<number> (PDF/XML), TED search API https://api.ted.europa.eu/v3/notices/search (fields previous-planning-identifier-lot, previous-notice-id-proc); Hilma JSON https://www.hankintailmoitukset.fi/web/api/public/procedure/<p>/enotice/<n> (linked_notices, "Edeltävän ilmoituksen tunniste", refOldNoticeTedPublicationId).
- Scan: 1,623 procedures scanned; 161 quote a notice number that is not their own; 127 (procedure, number) pairs resolve in the TED mirror 2023-2026 and 26 older numbers were looked up in the TED search API. After dropping the call's own twin, earlier publications of the same call, contract-modification targets, country/buyer mismatches and form headers, 35 procedures (36 rows) keep a dated earlier notice of another procedure: 19 quote a prior information notice (FI 11 DE 4 PL 2 RO 1 AT 1), 7 a market consultation (all Finland, Hilma), 7 an earlier call, award or design contest notice under another procedure id (8 rows; earlier attempt, earlier lot package, or the design contest before the designer contract), 2 a cancelled predecessor (Denmark, "genudbud"). Undated: none kept; 36 further quotes are the same Romanian form number 293520-2017 (template leftover) and 19 of the 26 older numbers were not notices of this buyer (spreadsheet cell values, other countries' notices with the same digits, award notices, one 3-day lead).
- Lead: prior notice to call median 74, quartiles 49-116 (n=19); market consultation to call median 142, quartiles 116-236 (n=7); earlier call to relaunch or next call median 62, quartiles 35-141 (n=9).
- What the quoted earlier calls are (checked in the TED search API by procedure identifier): of 9 procedures that quote an earlier call or award (7 in family earlier-call, 2 cancelled predecessors), 7 are relaunches after the earlier procedure closed without a winner (TED result notice with winner-selection-status "clos-nw"): Konin PL, Tarnowskie Góry PL, Ilioupoli EL, Greifswald DE (one lot), Berlin DE (two lots), Region Sjælland DK, Gentofte DK. In 6 of the 7 the no-winner result notice was public before the relaunch, by 5, 18, 28, 41, 42 and 82 days (median 35); in Konin the relaunch came 8 days before it. 1 is an earlier attempt with no published outcome (Biplane Angiographie DE), 1 is a design contest notice quoted by the later designer contract (Helsinki, 1,116 days). The part rows carry signal no_winner_predecessor for the first five and cancelled_predecessor for the two Danish ones; the signal date in the rows is the quoted notice, the result notice is named in the note.
- By sector: 24 of the 35 are works or design calls (CPV 45/71); the rest are supplies caught by building wording (materials, equipment, software): the join is real but they are not building projects.

### 2. Project number carried from an earlier notice (strong; family project-number-in-earlier-notice)
- Rule: some buyers print one internal project number in every notice of a building (design, demolition, packages); the earlier notice with that number announces the next call with the same number.
- Where public: notice titles on TED, Hilma (https://www.hankintailmoitukset.fi) and Doffin (search API https://api.doffin.no/webclient/api/v2/search-api/search, notice API https://api.doffin.no/webclient/api/v2/notices-api/notices/<id>).
- Scan: titles of all 1,623 targets compared with 202,133 earlier TED notices and 305,097 earlier Hilma notices of the same buyers; 13 procedures share a code-like token with an earlier same-buyer title; 9 survive by eye (postcodes 51379 and 26388, DIN 18386 and one same-call number dropped): Jorvi hospital 183700 (3 procedures, FI), Linnankatu 1-3 Oulu A200324 (FI), Westraven 15118 (NL), Universitätsklinikum Freiburg 41498 (DE), 91837 (PL), Rokilde 67583 (NO, 3 demolition notices before the works call), Holen skole U1950 (NO). In Norway 252 targets, 37 with a number-like token, 58 Doffin searches gave only the two cases above.
- Lead: median 362 days (quartiles 142-819, n=9).

### 3. Doffin reference number quoted (strong; family doffin-earlier-notice-quoted)
- Rule: a Doffin notice that quotes the reference number of an earlier Doffin notice of another procedure continues that purchase.
- Scan: all Doffin numbers quoted in the 252 Norwegian targets were checked through the Doffin notice API. Nearly all are the procedureId, which is the first publication of the same call, so not a signal. One real case: Sula kommune 2024-106431 (2024-04-30, remaining works on a new road) quotes the works call 2023-639351 (2023-02-02) and its award 2023-699649 (2023-04-03).

### 4. Same building name, same buyer (soft; families named-building-…)
- Rule: an earlier notice of the same buyer whose title carries the same distinctive building or project name (design tender, design contest, demolition, main works, earlier package, prior notice, market consultation) is an earlier step of the same building.
- Where public: TED and Hilma notice titles (same URLs as above).
- Scan: 1,623 targets against the same-buyer history; 1,367 candidate pairs for 302 procedures; best pair per procedure 247; 99 kept on the first reading, 5 removed on a second reading (two different schools sharing one word, a different project in the same water park, a different school building) and 1 moved to the strong project-number family: 93 soft rows remain. So the raw name match is right in fewer than 4 of 10 candidates and must be read by a person before use. None of these rows is strong.
- Three Lithuanian relaunches marked "KARTOJAMAS" are listed as cancelled predecessor with join organisation+object (soft).

### 5. Building permit number in the tender (family building-permit-number-in-tender)
- Rule tested: the tender quotes the number of a building permit that a public register shows with an earlier date.
- Scan: 621 passages in 118 procedures mention a building permit; one carries a permit number (Poland, "pozwolenia na budowę nr 474/26", in a questions-and-answers attachment). The permit was not found at a public source, and a date written in the tender is not a signal date: 1 undated row ("ancestor found, date not shown"), 0 dated.

### 6. Earlier notice of the same procedure on TED (empty result)
- 1,563 TED notices share a procedure id with one of the 341 TED targets and their twins. The earlier ones are all contract notices or changes of the same call; 0 are prior information notices. In eForms a prior information notice has its own procedure id; the link to the call is the quoted number of family 1, not the procedure id.

## Usual interval from one step to the next (measured on these targets; one value per procedure, the nearest earlier step of that kind; days)

- design to works: median 621, quartiles 358-798 (n=41)
- works to fit-out: median 520, quartiles 352-706 (n=60)
- design to fit-out: median 629, quartiles 280-995 (n=30)
- demolition to works: median 226, quartiles 174-304 (n=11)
- demolition to fit-out: median 953, quartiles 556-1056 (n=5)
- earlier package to later package (same step): median 401, quartiles 225-734 (n=12)
- prior notice to call (quoted number, strong): median 74, quartiles 49-116 (n=19)
- market consultation to call (quoted number, strong): median 142, quartiles 116-236 (n=7)
- prior notice or consultation to call (name match, soft): median 119, quartiles 73-262 (n=18)
- earlier call to relaunch (quoted number, strong): median 62, quartiles 35-141 (n=9)
- project number: earlier step to this call (strong): median 362, quartiles 142-819 (n=9)

Design to works and works to fit-out are soft pairs (name match), so the intervals describe the pairs found, not all buildings. Read them as: the works call follows the design tender after a median of 621 days (quartiles 358-798, n=41); fit-out and equipment calls follow the works call after a median of 520 days (quartiles 352-706, n=60); a works call follows the demolition call after a median of 226 days (quartiles 174-304, n=11).

Chains: 36 bundles carry a "chain" field in pair.json because more than two steps of one building are in the sample (for example Kantonsschule Sargans: main works, then four fit-out and finishing packages; SSK Kalnes: design tender, then three works packages; Jorvi hospital 183700: renovation works call, package KSL 1, then three further package and equipment calls; Rokilde: three demolition notices, then the rebuilding contract).

## Worked cases

1. Malmi new hospital, Helsinki (strong, market consultation). What we saw: 2025-11-21, TED 772893-2025, invitation to a market dialogue for the new Malmi hospital, family centre and health centre, https://ted.europa.eu/en/notice/-/detail/772893-2025. What we predicted: a call for the main contractor by the same buyer within months. What happened: 2026-03-13, call for the main contractor, TED 177746-2026 (Hilma https://www.hankintailmoitukset.fi/fi/public/procedure/28912/enotice/43390/), which prints "Identifier of the previous notice: 772893-2025". Lead 112 days. Bundle market-consultation-notices/W4FU-B-0002.
2. Rokilde care centre, Kristiansund (strong, project number 67583). What we saw: 2017-12-06 and 2017-12-15, Doffin notices for the demolition works "Rokilde Rivingsarbeider 67583", https://www.doffin.no/notices/2017-519907. What we predicted: the main contract for the rebuilding with the same project number. What happened: 2018-02-08, turnkey contract with collaboration phase "Rokilde, ombygging til omsorgssenter 67583", https://doffin.no/en/Notice/Details/2018-054887. Lead 64 days. Bundle funnel-project-number-in-earlier-notice/W4FU-B-0034.
3. Kiuruvesi comprehensive school (strong, prior notice, two calls). What we saw: 2026-05-18, TED 339484-2026, prior information notice for the school building, https://ted.europa.eu/en/notice/-/detail/339484-2026. What happened: 2026-07-07, the building works call (TED 468167-2026) and the electrical works call (TED 467192-2026), both carrying 339484-2026 as previous planning notice. Lead 50 days. Bundles ted-prior-notices/W4FU-B-0018 and ted-prior-notices/W4FU-B-0020.

## What failed and why

- Permit numbers: essentially empty (1 number in 1,623 procedures, no public dated source found).
- TED procedure id as the link to a prior notice: empty (see family 6).
- Doffin procedureId and "dataset call is a later publication": many dataset calls are a re-publication of an earlier notice of the same call; that earlier notice is not a signal and was dropped everywhere.
- Contract-modification notices (Sopimusmuutos/Muutossopimus) appear among the targets as calls; their quoted earlier notice is the contract itself, dropped.
- Helsinki case numbers (HEL 2025-…) quoted in tenders are the procurement case itself; the decisions under that number come after the call, so no earlier signal.
- ESPD/JEDZ/DEUC files quote the call's own TED number, and sometimes the number of an unrelated older procedure of the same buyer (template reuse): 2 such hits dropped, 1 kept only because the older call has the same title.
- UK Find a Tender numbers of the form 2026/S 000-0xxxxx collide with TED numbers; every quoted number was accepted only when country and buyer match.
- Polish notice print-outs carry "number Page 3/41" headers that look like quoted numbers; dropped.
- One old Hilma reference (refOldNoticeTedPublicationId, Koskenkorva school, 51 days earlier, same title) could not be told apart from a correction of the same call; dropped.
- Project numbers are reused: Sarpsborg uses 895074 for two different buildings; a number match alone is not enough, the building name must agree.
- Older quoted numbers: of 26 pre-2023 numbers looked up, 7 were real (6 Finnish prior information notices 2019-2022, 1 Helsinki design contest notice 2022); 9 do not exist on TED and 10 belong to other buyers or are award notices. Old Hilma notices keep the link in the field refOldNoticeTedPublicationId, which is also used for corrections of the same call, so each one was accepted only when TED shows a prior information notice type.
- Soft bundles of old TED notices: the TED search API returns no title for some 2023 notices; those were fetched as PDF instead. 1 soft named-building row(s) have no bundle (the Hilma notice of the earlier step returns 404).

## Against earlier claims

- Wave 3 (construction chain) called "exact project code as the join" dead. It is rare but not dead: 9 of 1,623 procedures (0.6%) carry a project number that an earlier public notice of the same buyer also carries, with a median lead of about a year.
- A prior information notice or market consultation is formally quoted by only 26 of 1,623 building-related calls (1.6%); 18 of these 26 are Finnish. Where earlier text said prior notices are a general early signal for construction, this sample says: reliable when present, but present for about one call in 62, and outside Finland mostly absent.
- The eForms "same procedure" link does not connect a prior notice to its call (0 cases); only the quoted number does.
- Name-only chains need reading: fewer than 4 of 10 machine candidates were the same building.

## Files

- Part file: /bulk2/runs/prompthack-viran/work/w4-funnel/parts/construction.jsonl
- Scripts and scan results: /bulk2/runs/prompthack-viran/work/w4-funnel/construction/ (cases2.json = all vetted cases, bundle_map.json and bundle_map_soft.json = bundle per case, tedref_resolved.json, named_cand.json, sharednum.json, no_proj_hits.json, tokens.jsonl)
- Bundles: /bulk3/runs/prompthack-viran/evidence/<signal_id>/W4FU-B-<n>/ (strong 0001-0099, soft 0101 and up)


## Family tables

### By family (strong)

| Signal | Family | Procedures | Median lead, days | Countries | Sectors |
|---|---|---|---|---|---|
| prior_notice | dataset-prior-info-same-tender | 137 | 57 | GB 33, ES 27, DE 12, DK 10, PL 9, FI 8, BE 8, NL 5 | services 57, construction 26, it 20, transport 13, medical 10, other 9, energy 1, lab 1 |
| plan_line | el-kimdis-request | 128 | 15.0 | EL 128 | it 42, medical 25, lab 16, other 14, construction 11, energy 9, transport 7, services 4 |
| market_consultation | hu-ekr-market-consultation | 104 | 49.0 | HU 104 | medical 32, other 19, it 17, lab 15, transport 5, construction 5, services 5, energy 4, furniture 2 |
| plan_line | pl-plan-postepowan | 104 | 81.5 | PL 104 | it 26, medical 20, construction 18, lab 16, other 9, energy 7, transport 4, furniture 3, services 1 |
| prior_notice | ted-same-buyer-reference-number | 92 | 124.0 | DK 29, NO 21, FI 20, SE 8, BE 3, AT 2, PT 2, IS 2 | medical 38, it 23, lab 10, construction 10, transport 4, services 3, other 2, energy 2 |
| market_consultation | lv-iub-planning-notice | 87 | 42 | LV 87 | medical 30, it 21, lab 12, other 9, construction 6, furniture 3, energy 2, transport 2, services 2 |
| prior_notice | lv-iub-planning-notice | 68 | 50.5 | LV 68 | medical 24, it 13, other 9, construction 8, lab 6, energy 3, furniture 3, services 2 |
| budget_commitment | el-diavgeia-budget-commitment | 67 | 21 | EL 67 | it 20, medical 16, lab 8, energy 7, construction 6, other 6, transport 2, services 2 |
| project_code | it-cup | 60 | 553.0 | IT 60 | lab 16, other 13, medical 11, it 9, construction 6, energy 2, services 1, transport 1, furniture 1 |
| prior_notice | ted-formal-reference:previous-planning-identifier-lot | 57 | 107 | PL 16, FI 16, DK 7, DE 5, EE 3, LV 3, NO 1, RO 1 | medical 13, services 10, it 8, construction 8, other 6, energy 4, lab 3, transport 3, furniture 2 |
| market_consultation | fi-hilma-prior-other-procedure | 51 | 99 | FI 51 | it 15, medical 10, construction 7, services 7, lab 5, other 5, transport 1, furniture 1 |
| programme_line | gr-pde-diavgeia | 47 | 242 | EL 47 | medical 11, it 10, lab 8, energy 6, construction 5, other 4, transport 3 |
| council_decision | el-diavgeia-approval-decision | 46 | 77.0 | EL 46 | it 16, medical 14, lab 7, construction 3, transport 2, other 2, energy 2 |
| project_code | cz-list-of-operations | 44 | 595.5 | CZ 44 | lab 16, it 11, medical 10, other 4, furniture 2, energy 1 |
| prior_notice | uk-fts-planned | 43 | 112 | GB 43 | services 12, it 9, construction 7, medical 6, transport 5, other 2, lab 1, energy 1 |
| grant_code | lt-esinvesticijos | 43 | 125 | LT 43 | lab 20, medical 11, it 7, other 4, transport 1 |
| market_consultation | uk-fts-market-engagement | 41 | 108 | GB 41 | services 12, it 9, construction 6, medical 6, transport 4, other 2, lab 1, energy 1 |
| project_code | sk-itms21 | 41 | 333 | SK 41 | lab 15, other 7, it 7, construction 6, medical 3, transport 3 |
| project_code | gr-mis-diavgeia | 37 | 285 | EL 37 | it 12, medical 9, lab 7, energy 3, construction 3, other 2, services 1 |
| grant_code | lv-cfla | 33 | 377 | LV 33 | medical 9, construction 7, it 5, other 4, lab 3, transport 2, energy 2, furniture 1 |
| prior_notice | ted-formal-reference:previous-notice-id-proc | 32 | 100.5 | PL 10, ES 8, DK 6, FI 4, DE 2, RO 1, CZ 1 | medical 7, services 7, it 6, construction 5, other 3, lab 2, transport 1, energy 1 |
| grant_code | eu-grant-number | 31 | 638 | LT 5, PL 5, HU 4, SK 3, HR 2, ES 2, RO 2, FI 2 | lab 10, construction 9, it 4, medical 2, energy 2, transport 2, other 1, services 1 |
| prior_notice | fi-hilma-same-procedure-prior | 31 | 73 | FI 31 | construction 9, other 7, services 5, transport 4, it 2, medical 2, energy 2 |
| project_code | sibling-code | 28 | 87.5 | SK 11, PL 10, HU 6, CZ 1 | it 9, medical 7, lab 7, energy 2, transport 1, other 1, construction 1 |
| project_code | w3-codes-wide | 28 | 235.5 | LT 9, RO 4, HU 3, BG 3, FI 2, HR 2, PT 1, DE 1 | medical 7, construction 6, lab 5, it 5, transport 2, energy 2, other 1 |
| cancelled_predecessor | ted-same-buyer-reference-number | 26 | 38.0 | DK 6, NO 6, FI 5, NL 3, RO 3, SE 2, PL 1 | it 8, medical 6, other 4, construction 2, transport 2, lab 1, energy 1, services 1, furniture 1 |
| market_consultation | no-doffin-planning | 21 | 118 | NO 21 | it 11, lab 2, other 2, construction 2, medical 2, services 1, transport 1 |
| other | no-einnsyn-case-file | 20 | 129.0 | NO 20 | it 8, services 3, other 3, transport 2, construction 2, lab 2 |
| plan_line | buyer-calendar | 19 | 123 | FI 19 | medical 16, it 2, lab 1 |
| cancelled_predecessor | ted-formal-reference:previous-notice-id-proc | 18 | 23.0 | DK 14, NO 2, DE 1, NL 1 | services 3, it 3, medical 3, transport 3, lab 2, energy 2, construction 1, furniture 1 |
| project_code | pl-eu-selection-lists | 18 | 415.0 | PL 17, SK 1 | it 7, medical 6, furniture 2, transport 2, other 1 |
| market_consultation | fi-hilma-same-procedure-prior | 15 | 85 | FI 15 | it 6, services 3, construction 2, lab 2, other 1, medical 1 |
| prior_notice | fi-hilma-prior-other-procedure | 15 | 156 | FI 15 | it 5, services 3, lab 3, construction 2, medical 1, transport 1 |
| programme_line | it-cui | 14 | 121.5 | IT 14 | lab 10, it 3, medical 1 |
| prior_notice | uk-fts-pipeline | 13 | 274 | GB 13 | services 6, construction 2, other 2, energy 1, it 1, medical 1 |
| market_consultation | ted-same-buyer-reference-number | 13 | 100 | FI 7, NL 4, HR 2 | it 7, medical 3, construction 2, lab 1 |
| market_consultation | ro-seap-market-consultation | 11 | 145 | RO 11 | medical 5, construction 2, lab 2, it 1, other 1 |
| grant_code | ro-smis | 11 | 384 | RO 11 | medical 6, it 2, other 1, energy 1, lab 1 |
| cancelled_predecessor | fi-hilma-cancelled-same-title | 11 | 27 | FI 11 | it 3, construction 2, lab 2, energy 1, medical 1, services 1, transport 1 |
| programme_line | el-diavgeia-inclusion-decision | 11 | 1309 | EL 11 | it 5, lab 3, medical 2, construction 1 |
| prior_notice | prior-notice-quoted-by-call | 10 | 73.0 | FI 9, PL 1 | construction 9, it 1 |
| grant_code | hu-palyazat | 9 | 343 | HU 9 | medical 7, energy 1, other 1 |
| construction_chain | project-number-in-earlier-notice | 9 | 362 | FI 4, NO 2, NL 1, DE 1, PL 1 | construction 5, medical 2, other 1, furniture 1 |
| market_consultation | fi-hilma-linked-prior | 9 | 142 | FI 9 | it 3, transport 2, construction 2, lab 1, services 1 |
| grant_code | interreg | 8 | 555.5 | HU 2, SK 2, LT 2, RO 2 | medical 4, lab 2, other 1, furniture 1 |
| cancelled_predecessor | sedk-same-reference-retender | 8 | 24.0 | DK 8 | it 3, medical 3, lab 1, construction 1 |
| cancelled_predecessor | no-doffin-cancelled | 8 | 26.0 | NO 8 | construction 2, it 2, lab 1, other 1, medical 1, furniture 1 |
| prior_notice | uk-fts-planned-procurement | 8 | 48.0 | GB 8 | construction 4, other 2, services 1, it 1 |
| prior_notice | fi-hilma-linked-prior | 8 | 103.0 | FI 8 | it 4, other 4 |
| prior_notice | no-doffin-planning | 8 | 60.5 | NO 8 | lab 3, it 2, medical 1, construction 1, transport 1 |
| no_winner_predecessor | sedk-same-reference-retender | 7 | 25 | DK 7 | it 3, medical 2, lab 1, construction 1 |
| council_decision | sk-government-resolution | 7 | 762 | SK 7 | medical 6, other 1 |
| market_consultation | ted-formal-reference:previous-notice-id-proc | 7 | 131 | FI 7 | lab 4, it 2, services 1 |
| market_consultation | market-consultation-quoted-by-call | 6 | 159.0 | FI 6 | construction 6 |
| plan_line | el-diavgeia-annual-procurement-programme | 6 | 159.0 | EL 6 | medical 4, lab 1, transport 1 |
| no_winner_predecessor | ted-same-buyer-reference-number | 5 | 39 | DK 1, FI 1, RO 1, PL 1, HR 1 | medical 1, it 1, energy 1, services 1, transport 1 |
| prior_notice | uk-fts-pipeline-notice | 5 | 252 | GB 5 | construction 2, energy 1, medical 1, services 1 |
| market_consultation | ted-formal-reference:previous-planning-identifier-lot | 5 | 92 | FI 5 | it 2, medical 1, other 1, construction 1 |
| project_code | pt-2030 | 5 | 297 | PT 5 | medical 2, lab 1, construction 1, other 1 |
| prior_notice | ted-number-quoted-in-document | 4 | 147.5 | LT 1, NL 1, FI 1, PL 1 | it 2, other 1, services 1 |
| cancelled_predecessor | ted-formal-reference:previous-planning-identifier-lot | 4 | 44.5 | DE 2, EL 1, DK 1 | medical 1, other 1, it 1, transport 1 |
| council_decision | pt-official-journal-spending-authorisation | 4 | 20.0 | PT 4 | it 2, services 1, construction 1 |
| market_consultation | sedk-same-reference-prior | 4 | 72.5 | SE 3, DK 1 | lab 1, other 1, medical 1, services 1 |
| no_winner_predecessor | earlier-call-quoted-by-call | 4 | 101.5 | PL 2, DE 1, EL 1 | other 1, energy 1, construction 1, it 1 |
| market_consultation | market-consultation | 3 | 44 | FI 3 | other 1, construction 1, medical 1 |
| grant_code | bg-umis | 3 | 271 | BG 3 | transport 1, construction 1, energy 1 |
| project_code | erc-horizon-instruments | 2 | 317.5 | NL 1, ES 1 | it 1, lab 1 |
| grant_code | es-eqc | 2 | 684.0 | ES 2 | lab 1, energy 1 |
| other | es-aei-equipment | 2 | 684.0 | ES 2 | lab 1, energy 1 |
| cancelled_predecessor | fi-helsinki-case-decision | 2 | 33.0 | FI 2 | it 1, medical 1 |
| contract_end | ted-formal-reference:previous-notice-id-proc | 2 | 207.5 | FI 2 | it 2 |
| market_consultation | reused-w3-finland-deep-market-consultation | 2 | 74.5 | FI 2 | construction 1, it 1 |
| market_consultation | dataset-prior-info-same-tender | 2 | 222.0 | FI 2 | services 1, it 1 |
| grant_code | hr-npoo | 2 | 172.5 | HR 2 | construction 2 |
| prior_notice | ted-formal-reference:previous-planning-identifier-part-lot | 2 | 95.0 | PL 1, DE 1 | medical 1, it 1 |
| cancelled_predecessor | cancelled-predecessor-quoted-by-call | 2 | 66.0 | DK 2 | construction 1, energy 1 |
| market_consultation | cz-ezak-market-consultation | 1 | 164 | CZ 1 | it 1 |
| grant_code | sk-recovery-plan-crz | 1 | 478 | SK 1 | lab 1 |
| project_code | sk-itms | 1 | 572 | SK 1 | it 1 |
| council_decision | nl-rws-inkoopplanning | 1 | 913 | NL 1 | other 1 |
| other | earlier-call-quoted-by-call | 1 | 35 | DE 1 | medical 1 |
| no_winner_predecessor | ted-formal-reference:previous-notice-id-proc | 1 | 18 | DE 1 | furniture 1 |
| project_code | de-fkz | 1 | 286 | DE 1 | lab 1 |
| project_code | de-thueringen-erdf | 1 | 98 | DE 1 | transport 1 |
| cancelled_predecessor | ted-number-quoted-in-notice | 1 | 11 | FI 1 | it 1 |
| construction_chain | earlier-call-quoted-by-call | 1 | 1116 | FI 1 | construction 1 |
| construction_chain | doffin-earlier-notice-quoted | 1 | 453 | NO 1 | construction 1 |
| programme_line | el-diavgeia-grant-approval | 1 | 252 | EL 1 | medical 1 |
| prior_notice | ted-number-quoted-in-notice | 1 | 57 | AT 1 | construction 1 |

### By family (soft)

| Signal | Family | Procedures | Median lead, days | Countries |
|---|---|---|---|---|
| recurrence | buyer-habit | 1314 | 91.0 | FI 193, NO 165, SE 132, PL 81, LT 76, DK 72, PT 67, FR 52 |
| prior_notice | ted-prior-notice-same-buyer-cpv4 | 923 | 237 | NO 237, FI 210, LV 95, DK 79, SE 57, ES 45, NL 40, PL 37 |
| cancelled_predecessor | ted-no-winner-same-buyer-title | 384 | 76.5 | PL 50, FI 41, LT 30, SE 26, HU 26, ES 24, LV 19, DK 17 |
| contract_end | cycle-stated-duration | 311 | 631 | PL 71, PT 44, ES 28, LT 27, FR 18, LV 14, HU 12, BG 11 |
| recurrence | annual-two-in-a-row | 239 | 363 | PL 55, FI 47, PT 22, FR 21, CZ 14, DE 10, ES 9, SK 7 |
| no_winner_predecessor | ted-no-winner-same-buyer-title | 196 | 247.5 | PL 58, RO 25, LT 17, FI 11, SI 10, PT 10, BE 9, HU 8 |
| market_consultation | ted-market-consultation-same-buyer-cpv3 | 175 | 159 | FI 124, NL 27, CZ 13, IE 5, DE 2, RO 1, IT 1, DK 1 |
| contract_end | ted-award-stated-end-same-buyer-title | 89 | 284 | PL 24, DE 12, FI 11, BG 6, HU 5, CZ 4, PT 4, SE 3 |
| market_consultation | fi-hilma-prior-other-procedure | 65 | 123 | FI 65 |
| cancelled_predecessor | fi-hilma-cancelled-same-title | 64 | 23.0 | FI 64 |
| recurrence | project-series | 52 | 90.5 | DE 7, SE 6, CZ 4, SK 4, HR 4, PL 4, BG 4, FR 3 |
| construction_chain | w3-works-call-then-fitout | 43 | 490 | FI 36, DE 4, PT 3 |
| plan_line | reused-w3-finland-deep-buyer-calendar | 32 | 182.0 | FI 32 |
| construction_chain | named-building-design-then-works | 31 | 540 | FI 9, FR 9, DE 3, NO 3, DK 2, ES 2, PL 1, CZ 1 |
| recurrence | ted-bt95-stated-next-call | 30 | 694.5 | PL 10, HU 6, FR 4, NO 4, BG 4, DK 2 |
| market_consultation | no-doffin-planning | 21 | 165 | NO 21 |
| construction_chain | design-notice-then-fitout | 20 | 629.5 | FI 20 |
| cancelled_predecessor | no-doffin-cancelled | 19 | 41 | NO 19 |
| construction_chain | named-building-works-then-fitout | 18 | 662.5 | FI 5, FR 4, SE 2, CH 2, DE 2, RO 2, DK 1 |
| permit | fi-energy-certificate-permit-stage | 16 | 287.0 | FI 16 |
| plan_line | calendar-and-events | 15 | 676 | NO 7, FI 6, DK 1, DE 1 |
| cancelled_predecessor | w3-cancellations | 13 | 35 | NO 13 |
| construction_chain | named-building-earlier-package | 12 | 401.0 | NO 3, CH 2, DE 2, PL 2, FR 2, FI 1 |
| prior_notice | fi-hilma-prior-other-procedure | 12 | 212.5 | FI 12 |
| construction_chain | demolition-call-then-works | 11 | 226 | FI 6, NO 3, SE 2 |
| other | contractor-or-owner-release | 11 | 599 | FI 9, DK 1, NO 1 |
| construction_chain | w3-satellite-wide | 10 | 2350.5 | NO 5, FI 3, DK 2 |
| construction_chain | named-building-design-then-fitout | 10 | 784.5 | DE 4, FI 2, EE 1, NL 1, RO 1, FR 1 |
| other | doc-metadata | 10 | 147.5 | SI 6, NL 4 |
| market_consultation | named-building-market-consultation | 9 | 99 | NO 3, FI 2, NL 1, IS 1, FR 1, HR 1 |
| grant_code | state-or-eu-project-money | 9 | 284 | FI 9 |
| construction_chain | design-notice-then-works | 9 | 980 | FI 9 |
| recurrence | fi-hilma-same-folder-earlier-round | 8 | 515.5 | FI 8 |
| construction_chain | satellite-construction | 7 | 1031 | FI 5, DK 2 |
| prior_notice | no-doffin-planning | 7 | 53 | NO 7 |
| other | incumbent-distress | 6 | 81.0 | NO 3, FI 3 |
| plan_line | reused-dataset-backtest-region-device-plan | 5 | 235 | SE 5 |
| other | sedk-same-reference-earlier-call | 5 | 39 | DK 4, SE 1 |
| construction_chain | demolition-call-then-fitout | 5 | 953 | FI 3, NO 2 |
| contract_end | reused-w3-finland-deep-contract-end-date | 5 | 1434 | FI 5 |
| plan_line | reused-w3-gates-wide-dk-defence-acquisition-plan | 4 | 772.0 | DK 4 |
| council_decision | dk-defence-acquisition-plan | 4 | 772.0 | DK 4 |
| construction_chain | orbit-phase | 4 | 510.0 | FI 3, DK 1 |
| other | portal-lag-exhaust | 4 | 106.0 | SE 2, NL 2 |
| prior_notice | named-building-prior-notice | 4 | 483.5 | LV 1, DE 1, FI 1, FR 1 |
| permit | fi-stm-hospital-investment-permit | 4 | 1587.0 | FI 4 |
| construction_chain | w3-construction-money-contractor-release | 4 | 519.0 | FI 4 |
| grant_code | fi-research-infra-grant | 4 | 1182.0 | FI 4 |
| plan_line | reused-dataset-backtest-fi-device-plan | 4 | 383.5 | FI 4 |
| other | fi-device-investments | 4 | 383.5 | FI 4 |
| grant_code | research-grant-or-donation | 4 | 530.0 | FI 4 |
| other | no-nadag-borehole-record | 4 | 107.0 | NO 4 |
| market_consultation | sedk-national-prior-same-buyer-title | 3 | 51 | SE 3 |
| construction_chain | topping-out-release | 3 | 88 | FI 2, DK 1 |
| construction_chain | w3-construction-money-nib | 3 | 50 | FI 3 |
| construction_chain | design-contest-then-works | 3 | 709 | FI 3 |
| council_decision | reused-w3-meetings-wide-meetings-wide | 3 | 292 | DK 2, FI 1 |
| construction_chain | borehole-register-nadag-ground-investigation-named-after-the-building | 3 | 184 | NO 3 |
| cancelled_predecessor | named-building-cancelled-predecessor | 3 | 132 | LT 3 |
| council_decision | reused-w3-gates-wide-se-regsthlm-inriktning | 2 | 559.5 | SE 2 |
| programme_line | dk-quality-fund-commitment | 2 | 4301.5 | DK 2 |
| construction_chain | w3-construction-money-dk-quality-fund-final-commitment | 2 | 4301.5 | DK 2 |
| grant_code | eu-grant-number | 2 | 951.0 | LT 2 |
| plan_line | reused-dataset-backtest-buyer-proc-plan | 2 | 137.5 | SE 2 |
| construction_chain | foundation-stone-release | 2 | 389.0 | FI 2 |
| construction_chain | w3-construction-money-topping-out | 2 | 46.5 | FI 2 |
| council_decision | fi-state-lease-decision | 2 | 876.0 | FI 2 |
| construction_chain | w3-construction-money-state-lease-decision | 2 | 876.0 | FI 2 |
| other | reused-w3-finland-deep-court-annulment | 2 | 140.5 | FI 2 |
| construction_chain | road-rut-depth-open-measurement | 2 | 320.5 | FI 2 |
| construction_chain | hospital-works-then-equipment | 2 | 1776.0 | FI 2 |
| construction_chain | helsinki-noise-notification | 2 | 1241.0 | FI 2 |
| permit | noise-decision | 2 | 1240.0 | FI 2 |
| permit | hel-street-area-permit | 2 | 509.5 | FI 2 |
| construction_chain | seismic-blasts | 2 | 947.0 | FI 2 |
| construction_chain | w3-construction-eyes | 2 | 259.5 | FI 2 |
| other | school-fire-news | 2 | 401.0 | FI 2 |
| construction_chain | fire | 2 | 401.0 | FI 2 |
| council_decision | reused-w3-gates-wide-fi-municipal-project-plan | 2 | 442.5 | FI 2 |
| council_decision | reused-w3-gates-wide-fi-municipal-procurement-start | 2 | 24.0 | FI 2 |
| construction_chain | w3-construction-money-eib | 2 | 1210.0 | FI 2 |
| construction_chain | w3-construction-money-munifin | 2 | 941.5 | FI 2 |
| plan_line | reused-w3-gates-wide-fi-hva-investplan | 2 | 630.0 | FI 2 |
| council_decision | fi-hva-investplan | 2 | 630.0 | FI 2 |
| council_decision | reused-w3-gates-wide-no-rhf-board-concept-approval | 2 | 565.0 | NO 2 |
| programme_line | no-state-budget-hospital-loan | 2 | 1313.5 | NO 2 |
| plan_line | reused-w3-gates-wide-no-state-budget-hospital-loan | 2 | 230.5 | NO 2 |
| construction_chain | w3-construction-money-no-hospital-loan | 2 | 1313.5 | NO 2 |
| council_decision | no-state-budget-hospital-loan | 2 | 230.5 | NO 2 |
| other | citation-waves | 2 | 2317.5 | RO 1, DE 1 |
| council_decision | se-locum-board-early-gate | 1 | 528 | SE 1 |
| construction_chain | w3-construction-money-se-locum-board-early-gate | 1 | 528 | SE 1 |
| construction_chain | osm-construction-tag-edit-volunteer-mapper | 1 | 110 | DK 1 |
| construction_chain | new-door-addresses-address-register-mirrored-in-openstreetmap | 1 | 1052 | DK 1 |
| other | supplier-exit | 1 | 600 | DK 1 |
| other | fr-anr-equipex | 1 | 2077 | FR 1 |
| grant_code | fr-anr | 1 | 2077 | FR 1 |
| council_decision | ee-rtk-hankeplaan | 1 | 64 | EE 1 |
| construction_chain | new-public-body-in-the-company-register-its-own-first-calls-same-registry-code | 1 | 3019 | EE 1 |
| council_decision | ee-rkik-hankeplaan | 1 | 134 | EE 1 |
| council_decision | nl-raad-krediet | 1 | 248 | NL 1 |
| plan_line | buyer-procurement-plan | 1 | 167 | NL 1 |
| other | hta-coverage | 1 | 155 | RO 1 |
| plan_line | medtech-planners | 1 | 793 | DE 1 |
| council_decision | de-bund-ebus-foerderliste | 1 | 227 | DE 1 |
| construction_chain | w3-construction-money-foundation-stone | 1 | 236 | FI 1 |
| plan_line | fi-hilma-procurement-plan | 1 | 18 | FI 1 |
| programme_line | fi-government-transport-programme | 1 | 549 | FI 1 |
| construction_chain | b4-government-programme-finland | 1 | 549 | FI 1 |
| construction_chain | d6-supplier-reference-news-frame-order | 1 | 472 | FI 1 |
| permit | fi-zoned-public-plot | 1 | 2140 | FI 1 |
| council_decision | fi-helsinki-case-decision | 1 | 184 | FI 1 |
| council_decision | reused-w3-gates-wide-fi-helsinki-project-plan | 1 | 500 | FI 1 |
| market_consultation | market-consultation | 1 | 271 | FI 1 |
| council_decision | measured-md-finnish-board-decision-cited-in-the-dataset-s-own-tender-document | 1 | 216 | FI 1 |
| other | device-age-recalls | 1 | 266 | FI 1 |
| construction_chain | w3-construction-money-project-domain | 1 | 1503 | FI 1 |
| other | fi-project-domain | 1 | 1503 | FI 1 |
| construction_chain | w3-construction-money-ceb | 1 | 718 | FI 1 |
| other | hospital-loan-tender | 1 | 2704 | FI 1 |
| council_decision | reused-w3-gates-wide-fi-vn-finance-committee-lease | 1 | 72 | FI 1 |
| construction_chain | temporary-premises-tender | 1 | 359 | FI 1 |
| construction_chain | openstreetmap-edit-history-volunteer-mapper-tags-the-site-as-under-construction | 1 | 715 | FI 1 |
| other | purchase-invoices | 1 | 1584 | FI 1 |
| other | nordic-research-infra | 1 | 930 | FI 1 |
| council_decision | council-audio | 1 | 274 | FI 1 |
| programme_line | no-statsbygg-start-grant | 1 | 3183 | NO 1 |
| construction_chain | w3-construction-money-no-statsbygg-start-grant | 1 | 3183 | NO 1 |
| council_decision | no-rhf-board-gate | 1 | 1355 | NO 1 |
| construction_chain | w3-construction-money-no-rhf-board-gate | 1 | 1355 | NO 1 |
| construction_chain | borehole-register-nadag-fit-out-call | 1 | 23 | NO 1 |
| plan_line | reused-w3-gates-wide-dk-energinet-lup | 1 | 1357 | DK 1 |
| council_decision | dk-energinet-lup | 1 | 1357 | DK 1 |
| grant_code | grant-registers-europe | 1 | 870 | IE 1 |
| other | citation-census | 1 | 330 | IT 1 |

### Overlaps

Strong signal types per procedure: 0 types: 7285, 1 types: 1010, 2 types: 241, 3 types: 59, 4 types: 8, 5 types: 12
Strong and soft: strong only 773, nothing 4840, soft only 2445, strong and soft 557

| Two strong signal types on the same procedure | Procedures |
|---|---|
| market_consultation + prior_notice | 128 |
| budget_commitment + plan_line | 58 |
| plan_line + programme_line | 40 |
| programme_line + project_code | 39 |
| council_decision + plan_line | 38 |
| plan_line + project_code | 37 |
| grant_code + project_code | 35 |
| budget_commitment + council_decision | 27 |
| grant_code + market_consultation | 21 |
| council_decision + programme_line | 21 |
| grant_code + prior_notice | 20 |
| council_decision + project_code | 19 |
| budget_commitment + programme_line | 18 |
| budget_commitment + project_code | 18 |
| cancelled_predecessor + prior_notice | 15 |
| cancelled_predecessor + no_winner_predecessor | 9 |
| market_consultation + plan_line | 9 |
| no_winner_predecessor + prior_notice | 8 |
| plan_line + prior_notice | 5 |
| prior_notice + project_code | 5 |
| cancelled_predecessor + market_consultation | 4 |
| market_consultation + project_code | 3 |
| grant_code + other | 2 |
| market_consultation + other | 2 |
| other + prior_notice | 2 |
| cancelled_predecessor + construction_chain | 1 |
| market_consultation + no_winner_predecessor | 1 |
| council_decision + prior_notice | 1 |

Undated ancestors (token found, date not shown; not counted): 237 rows on 194 procedures: eu-grant-number 55, pt-prr 45, pl-eu-selection-lists 35, ro-smis 29, de-fkz 17, it-cui 14, gr-pde-diavgeia 7, interreg 7, ee-rtk 7, cz-list-of-operations 6, calendar-and-events 4, fi-eura2021 2, sk-government-resolution 2, dfg-instruments 2, gr-mis-diavgeia 1, pt-2030 1, building-permit-number-in-tender 1, hta-coverage 1, cee-fund-registers 1
Rows dropped because the signal was not at least 1 day before the call: 83.
Bundles referenced by rows: market-consultation-notices 170, funnel-prior-notice-referenced 149, funnel-prior-notice-same-reference 116, cancelled-tenders-same-object 51, funnel-named-building-design-then-works 31, funnel-fi-hilma-same-procedure-prior 31, funnel-cancelled-predecessor-same-reference 29, funnel-eu-grant-number 25, funnel-gr-mis-diavgeia 24, funnel-gr-pde-diavgeia 24, funnel-pl-plan-postepowan 24, funnel-lv-cfla 22, ted-prior-notices 21, funnel-market-consultation-same-reference 21, sk-eu-fund-grant-approvals 20, funnel-lt-esinvesticijos 20, fi-construction-chain-fit-out 19, it-cup-services 17, pl-eu-fund-selection-lists 17, hilma-design-notice-fitout 17, funnel-cancelled-predecessor-referenced 16, it-cup-supplies 16, cz-eu-fund-operations-all 16, funnel-no-einnsyn-case-file 16, it-cui-programme-lines 14, funnel-el-diavgeia-approval-decision 14, funnel-el-diavgeia-budget-commitment 14, funnel-el-kimdis-request 14, it-cup-works-design 13, ted-construction-chain-fit-out 13, funnel-named-building-earlier-package 12, funnel-fi-hilma-prior-shared-reference 12, funnel-uk-fts-pipeline 10, funnel-uk-fts-planned 10, funnel-project-number-in-earlier-notice 10, funnel-named-building-design-then-fitout 10, funnel-no-doffin-planning 10, funnel-named-building-market-consultation 9, funnel-hu-palyazat 9, funnel-uk-fts-planned-procurement 8, funnel-lv-iub-prior-notice 8, funnel-market-consultation-referenced 7, funnel-earlier-call-quoted-by-call 7, hilma-demolition-call-works 7, funnel-el-diavgeia-inclusion-decision 6, funnel-el-diavgeia-annual-procurement-programme 6, eu-horizon-europe-grant-numbers 5, funnel-sedk-same-reference-earlier-call 5, funnel-interreg 4, hilma-demolition-call-fitout 4, hilma-design-notice-works 4, funnel-pt-official-journal-spending-authorisation 4, funnel-sk-government-resolution 4, funnel-named-building-prior-notice 3, funnel-earlier-contract-referenced 2, funnel-it-cup 2, funnel-es-eqc 2, uk-pipeline-notices-all 2, funnel-doffin-earlier-notice-quoted 2, funnel-named-building-cancelled-predecessor 2, ted-design-contest-to-works 2, funnel-sk-recovery-plan-crz 1, funnel-ro-smis 1, funnel-de-thueringen-erdf 1, hilma-design-contest-works 1, funnel-fi-hilma-procurement-plan 1

## Limits

- The sample is Viran's, not a census: shares hold for this sample only.
- Register joins need the code in the tender text. 5,618 of the 8,615 procedures have documents in the sample; for the rest only the notice text was searched.
- A strong join proves the two ends are the same purchase. It does not prove a supplier would have picked the signal out of the register in time; the forward cards measure that.
- Soft counts overlap heavily and are upper bounds.
