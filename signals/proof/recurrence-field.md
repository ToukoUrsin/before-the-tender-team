# eForms recurrence field (BT-94/BT-95) and future-notice date (BT-127)

Measured 28 Nov 2026 on every eForms notice on TED, Sep 2023 to 27 Nov 2026 (2,538,682 notices, parsed from TED's own monthly and daily bulk XML packages). Every number below was computed today. Case dates were re-checked today against the TED search API.

## Verdict

**PROVEN for timing, PARTIAL for value.** Buyers who write "next tender: month/quarter YYYY" in BT-95 mostly keep to it: 87% for medical and lab buyers using next-tender wording. A shifted-window placebo shows the stated date carries real information. But it covers very few tenders: 0.1% of 2026 medical and lab calls. The BT-127 date is precise (median 12 days off), but it sits on prior information notices, which Viran already has.

## Rule

1. **BT-95 rule.** A contract notice has `RecurringProcurementIndicator = true` and a `RecurringProcurementDescription` that names a month, quarter, season or date, plus next-tender wording ("kolejne postępowanie", "следваща поръчка", "nächste Ausschreibung", "seuraavat tarjouspyynnöt julkaistaan" and so on). Predict a new call from the same buyer for the same object inside that window, ±90 days. Confidence: 87% for CPV 33/38 (n=119), 64% for all CPVs (n=603). Without next-tender wording: 51%. If the text describes contract terms (e.g. French "s'exécute jusqu'au…"): 32%, so discard those.
2. **BT-127 rule.** A prior information notice carries `cbc:PlannedDate` (the future notice date). Expect the call on that date. Median error +8 days, 70% within ±30 days, 90% within ±90 days (n=8,544 exact links).

**Whom to contact.** The buyer's procurement office named in the signal notice (buyer name and contact are in the notice), about 6 to 12 months before the window. Median lead is 344 days. The incumbent winner is in the award notice of the signal procedure.

## Sources

- TED bulk XML: `https://ted.europa.eu/packages/monthly/YYYY-MM` and `/packages/daily/YYYYNNNNN`. The XML fields:
  - BT-94 `cac:TenderingTerms/cbc:RecurringProcurementIndicator`
  - BT-95 `cbc:RecurringProcurementDescription`
  - BT-127 the root `cbc:PlannedDate`
  - BT-125 `cac:TenderingProcess/cac:NoticeDocumentReference/cbc:ID` (a call that cites the earlier notice)
  - `efac:Publication/efbc:PublicationDate`
- TED search API fields: `recurrence-lot`, `recurrence-description-lot`, `future-notice`, `previous-planning-identifier-lot`. 62,706 notices since 1 Nov 2023 have `recurrence-lot=true`, and 38,749 have `future-notice>=20231101`.
- **How we know the date:** the signal is part of the TED notice itself, so the TED publication date is the public date. It is fixed in the Official Journal S issue number.
- Notice URL: `https://ted.europa.eu/en/notice/-/detail/<publication-number>`.

## Measured numbers

**Base.** 30,123 notices since Nov 2023 have a non-empty BT-95 text. 55% contain a parseable date or period. The parser is regex only, with month, quarter, half-year and season words in 20+ languages, plus relative phrases ("every 4 years", "in 24 months").

**How a stated window was judged.** We looked only at windows that closed at least 90 days ago and that start more than 30 days after the signal. That leaves 3,115 windows. A window counts as met when the same buyer publishes a new competition notice in a different procedure, within ±90 days of the window. "Same buyer" means the same national ID, or failing that the same name. "Same object" means a shared 4-digit CPV, plus either the same main CPV or title word overlap of at least 0.35.

**Placebo.** The same window moved one year later, scored on the same signals. It measures how often a busy buyer tenders the same object anyway.

| Group | n (closed windows) | Met within ±90 d | Placebo: real vs +1 yr window |
|---|---|---|---|
| All, strict match | 3,115 | 1,496 (48%) | 631/1,162 vs 506/1,162 |
| All, next-tender wording | 603 | 385 (64%) | 121/193 vs 97/193 |
| CPV 33/38 (medical, lab) | 423 | 311 (74%) | 100/125 vs 74/125 |
| **CPV 33/38, next-tender wording** | **119** | **103 (87%)** | **36/38 vs 26/38** |
| CPV 33/38, wording, buyer had at most 1 same-object call in the prior 2 years | 55 | 45 (82%) | 27/29 vs 18/29 |
| Contract-term wording (mostly France) | 930 | 299 (32%) | 212/449 vs 187/449 |
| Loose match (CPV 4-digit only), all | 3,115 | 1,722 (55%) | 705/1,162 vs 631/1,162 |

By kind of stated window (strict, met/n): month 442/897, quarter 306/465, exact date 291/486, year 186/332, relative 235/859, season 18/30. For hits the median error is 0 days, i.e. inside the window. The median lead from signal to call is 344 days.

**By country** (strict match; parse rate = share of BT-95 texts with a usable date):

| Country | Notices with text | Parse rate | Window closed (n) | Follow-up within window ±90 d | Any same-buyer same-CPV follow-up | Median error days (hits) | Placebo: real window vs window +1 yr |
|---|---|---|---|---|---|---|---|
| ALL | 30123 | 55% | 3115 | 1496 (48%) | 1838 (59%) | 0.0 | 631/1162 vs 506/1162 |
| FRA | 11457 | 71% | 1042 | 113 (11%) | 218 (21%) | 0 | 33/321 vs 25/321 |
| BGR | 5229 | 20% | 206 | 139 (67%) | 176 (85%) | 12 | 60/70 vs 40/70 |
| DEU | 5020 | 59% | 535 | 372 (70%) | 418 (78%) | 4.0 | 283/347 vs 215/347 |
| POL | 3354 | 75% | 963 | 692 (72%) | 791 (82%) | 0.0 | 196/306 vs 175/306 |
| DNK | 1122 | 29% | 20 | 6 (30%) | 8 (40%) | 0.0 | 4/12 vs 0/12 |
| HUN | 845 | 63% | 154 | 107 (69%) | 127 (82%) | 0 | 38/55 vs 34/55 |
| ITA | 843 | 39% | 116 | 25 (22%) | 48 (41%) | 0 | 5/20 vs 4/20 |
| LVA | 421 | 17% | 13 | 6 (46%) | 10 (77%) | 0.0 | 0/5 vs 3/5 |
| SVN | 355 | 5% | 3 | 1 (33%) | 1 (33%) | 12 | 0/2 vs 0/2 |
| FIN | 293 | 36% | 7 | 4 (57%) | 4 (57%) | 0.0 |  |
| NLD | 226 | 39% | 5 | 0 (0%) | 0 (0%) | None | 0/4 vs 0/4 |
| SVK | 213 | 12% | 15 | 15 (100%) | 15 (100%) | 0 | 8/8 vs 8/8 |
| ESP | 143 | 34% | 1 | 0 (0%) | 1 (100%) | None | 0/1 vs 0/1 |
| AUT | 109 | 16% | 3 | 2 (67%) | 2 (67%) | 0.0 | 1/2 vs 1/2 |
| SWE | 90 | 17% | 2 | 1 (50%) | 2 (100%) | 23 | 1/2 vs 0/2 |
| PRT | 85 | 24% | 2 | 2 (100%) | 2 (100%) | 0.0 |  |
| NOR | 84 | 48% | 12 | 6 (50%) | 9 (75%) | 0.0 | 1/4 vs 1/4 |
| BEL | 60 | 10% | 6 | 2 (33%) | 2 (33%) | 43.0 | 1/2 vs 0/2 |
| GRC | 57 | 12% | 1 | 0 (0%) | 0 (0%) | None | 0/1 vs 0/1 |
| EST | 31 | 52% | 0 | 0 (0%) | 0 (0%) | None |  |
| IRL | 25 | 36% | 1 | 0 (0%) | 0 (0%) | None |  |
| GBR | 23 | 100% | 0 | 0 (0%) | 0 (0%) | None |  |
| LTU | 20 | 50% | 7 | 3 (43%) | 4 (57%) | 0 |  |


**Coverage, the honest part.** In 2026, 55,992 TED competition notices carried a CPV 33 or 38 code. Only 52 of them had been forecast by a BT-95 window that was met. Any earlier linked BT-95 signal: 110. The forecasts are reliable, but they cover very little. Windows still open are not counted, so this understates coverage somewhat.

**BT-127 future-notice date** (prior information notices since Nov 2023):

- 34,908 prior information notices have a planned date after their own publication date.
- 30,624 of those dates have passed and can be scored.
- 19,434 (63%) were followed by a same-buyer, same-object call within ±90 days.
- Placebo, date + 1 year: 12,251 of 19,276 (64%) on the real date vs 6,784 (35%) on the shifted date.
- Exact link (the call cites the prior notice in BT-125): 8,544 pairs. 7,675 (90%) fell within ±90 days of the stated date and 5,955 (70%) within ±30. Median signed error +8 days, median absolute error 12 days.

## Cases

All 26 notices were re-checked today with the TED API, query `publication-number IN (...)`: dates, buyers, and the BT-95 text as quoted. Link type for all cases: **same buyer and same object**, and the signal text announces the next procedure. No shared identifier.

| Signal date | Signal (BT-95 text) | Tender date | Tender | Days off window | Lead days | Subject |
|---|---|---|---|---|---|---|
| 2023-11-03 | [671761-2023](https://ted.europa.eu/en/notice/-/detail/671761-2023) "IV kwartał 2024" | 2024-10-24 | [646918-2024](https://ted.europa.eu/en/notice/-/detail/646918-2024) | 0 | 356 | Szpital Czerniakowski (PL), orthopaedic implants |
| 2023-11-13 | [688264-2023](https://ted.europa.eu/en/notice/-/detail/688264-2023) "IV kwartał 2024 roku" | 2024-10-25 | [649037-2024](https://ted.europa.eu/en/notice/-/detail/649037-2024) | 0 | 347 | SPZZOZ (PL), haemodynamic devices |
| 2024-01-15 | [25563-2024](https://ted.europa.eu/en/notice/-/detail/25563-2024) "styczeń 2026" | 2025-12-04 | [805312-2025](https://ted.europa.eu/en/notice/-/detail/805312-2025) | 28 early | 689 | Szpitale Pomorskie (PL), RT-PCR genetic test reagents |
| 2024-02-07 | [78714-2024](https://ted.europa.eu/en/notice/-/detail/78714-2024) "Luty 2026 r." | 2026-03-04 | [152280-2026](https://ted.europa.eu/en/notice/-/detail/152280-2026) | 4 late | 756 | Jaworzno hospital (PL), laboratory reagents |
| 2024-02-13 | [91425-2024](https://ted.europa.eu/en/notice/-/detail/91425-2024) "styczeń 2025" | 2025-02-12 | [95566-2025](https://ted.europa.eu/en/notice/-/detail/95566-2025) | 12 late | 365 | Szpitale Pomorskie (PL), robotic surgery instruments |
| 2024-02-13 | [91434-2024](https://ted.europa.eu/en/notice/-/detail/91434-2024) "luty 2026" | 2026-02-10 | [94359-2026](https://ted.europa.eu/en/notice/-/detail/94359-2026) | 0 | 728 | University clinical hospital (PL), endoprostheses |
| 2024-04-29 | [252294-2024](https://ted.europa.eu/en/notice/-/detail/252294-2024) "II kwartał 2025 roku" | 2025-05-08 | [296655-2025](https://ted.europa.eu/en/notice/-/detail/296655-2025) | 0 | 374 | Polish environmental inspectorate (GIOŚ), monitoring-network instrument consumables |
| 2024-06-13 | [350943-2024](https://ted.europa.eu/en/notice/-/detail/350943-2024) "м. юни 2026" | 2026-07-30 | [529188-2026](https://ted.europa.eu/en/notice/-/detail/529188-2026) | 30 late | 777 | MBAL hospital (BG), lab consumables, reagents, sera |
| 2024-07-17 | [427194-2024](https://ted.europa.eu/en/notice/-/detail/427194-2024) "01.07.2026" | 2026-07-29 | [525996-2026](https://ted.europa.eu/en/notice/-/detail/525996-2026) | 28 late | 742 | MBAL Sveta Anna (BG), medical devices |
| 2024-08-02 | [466876-2024](https://ted.europa.eu/en/notice/-/detail/466876-2024) "lipiec 2025" | 2025-07-10 | [451422-2025](https://ted.europa.eu/en/notice/-/detail/451422-2025) | 0 | 342 | Regional blood centre (PL), serology test kits |
| 2024-08-07 | [474382-2024](https://ted.europa.eu/en/notice/-/detail/474382-2024) "м. юли 2026г." | 2026-08-25 | [585948-2026](https://ted.europa.eu/en/notice/-/detail/585948-2026) | 25 late | 748 | Obstetrics hospital (BG), robotic surgery instruments |
| 2024-12-24 | [793898-2024](https://ted.europa.eu/en/notice/-/detail/793898-2024) "месец януари 2026" | 2026-02-16 | [108118-2026](https://ted.europa.eu/en/notice/-/detail/108118-2026) | 16 late | 419 | University hospital (BG), lab reagents |
| 2025-04-16 | [249255-2025](https://ted.europa.eu/en/notice/-/detail/249255-2025) "syksyllä 2025" | 2025-12-15 | [829686-2025](https://ted.europa.eu/en/notice/-/detail/829686-2025) | 15 late | 243 | Mustankorkea (FI), waste transport (known case) |

Buyers often restate the next date in the new notice, so the chain repeats:

- 805312-2025 says "grudzień 2027".
- 529188-2026 says "м.юли 2028".
- 585948-2026 says "август 2028".
- 94359-2026 says "I. 2028".

**Misses.** 112 of the 423 medical windows were not met within ±90 days. In 23 of them the buyer stated a month or quarter and no follow-up was found at all. Examples:

- [53593-2024](https://ted.europa.eu/en/notice/-/detail/53593-2024), Vasútegészségügyi (HU), dressings, "2025 Q4 to 2026 Q1".
- [187880-2024](https://ted.europa.eu/en/notice/-/detail/187880-2024), University of Debrecen (HU), incontinence products, "2025 Q2".
- [354607-2024](https://ted.europa.eu/en/notice/-/detail/354607-2024) (PL), drugs, "wrzesień 2024".

Some of these may have gone to national-only portals; that is not checked.

## Open predictions

- **BT-95:** 584 distinct open windows from now to end-2028 for CPV 33/38/85/73, from 726 rows: 544 in CPV 33, 45 in 38, 135 in 85, 2 in 73. Already-followed ones are removed. **38 are short-lead**: a specific month or quarter starting by Feb 2027.
- **BT-127:** 1,738 prior information notices with a planned date from today onward, 220 of them in CPV 33/38 with a date by 31 Mar 2027.

Short-lead examples (window, signal, subject):

- 2026 Q4: Debreceni Egyetem [774047-2024](https://ted.europa.eu/en/notice/-/detail/774047-2024), Da Vinci robot consumables, "2026. IV. negyedév".
- 2026 Q4: Debreceni Egyetem [174564-2025](https://ted.europa.eu/en/notice/-/detail/174564-2025), assisted reproduction consumables.
- Dec 2026: UMBAL (BG) [583738-2026](https://ted.europa.eu/en/notice/-/detail/583738-2026), microbiology lab reagents and consumables.
- Jan 2027: 2nd obstetrics hospital Sofia [800661-2024](https://ted.europa.eu/en/notice/-/detail/800661-2024), lab reagents and consumables. UMBAL (BG) [119981-2025](https://ted.europa.eu/en/notice/-/detail/119981-2025), clinical lab tests and reagents.
- 1 Jan 2027: GHT Béarn et Soule (FR) [421716-2024](https://ted.europa.eu/en/notice/-/detail/421716-2024), sterile electrophysiology devices.
- Q1 2027: Szpital Lipno (PL) [186113-2024](https://ted.europa.eu/en/notice/-/detail/186113-2024), single-use medical equipment.
- Feb 2027:
  - UMBAL (BG) [154994-2026](https://ted.europa.eu/en/notice/-/detail/154994-2026), reagents for a Maccura haematology analyser.
  - Szpitale Pomorskie [84758-2025](https://ted.europa.eu/en/notice/-/detail/84758-2025), RT-PCR genetic test reagents.
- Mar 2027: Szpitale Pomorskie [131212-2024](https://ted.europa.eu/en/notice/-/detail/131212-2024), reagents and lab consumables; [280885-2025](https://ted.europa.eu/en/notice/-/detail/280885-2025), operating-theatre equipment.
- Autumn 2027: Mustankorkea (FI), next waste-transport calls (829686-2025). Not medical.

The BT-127 list includes these prior notices with planned dates around 30 Nov to 1 Dec 2026, so they may already have resolved:

- Lausitz university medicine (DE), dRAST instrument [432755-2026](https://ted.europa.eu/en/notice/-/detail/432755-2026).
- Bevolkingsonderzoek Nederland, mammographs [625768-2026](https://ted.europa.eu/en/notice/-/detail/625768-2026).
- Sykehusinnkjøp (NO), haematology analysis instruments [467718-2026](https://ted.europa.eu/en/notice/-/detail/467718-2026), and a steriliser [569561-2026](https://ted.europa.eu/en/notice/-/detail/569561-2026).
- HUS (FI), blood-culture analytics RFI [230302-2026](https://ted.europa.eu/en/notice/-/detail/230302-2026).

Full lists:

- [out/forward_33_38_85_73.csv](recurrence-field/out/forward_33_38_85_73.csv)
- [out/bt127_open.csv](recurrence-field/out/bt127_open.csv)

## Other countries

- **Inside TED (EU and EEA):** the same fields exist in every eForms country. Volume is highest in France, Bulgaria, Germany, Poland, Denmark, Hungary and Italy. It is thin in the Nordics (FIN 293 texts, SWE 90, NOR 84). Bulgaria and Poland hospitals are the medtech core.
- **Outside the EU, not checked:**
  - UK Procurement Act pipeline and planned-procurement notices (UK1, UK2) on Find a Tender.
  - US agency acquisition forecasts and SAM.gov pre-solicitations.
  - Japan's annual "調達予定" procurement-plan notices in the official gazette, under the WTO GPA.

  These are structurally similar: the buyer states its own future date.

## Limits

- Parser coverage is 55%. Texts that say only "after the contract expires" are not parsed, by design; that is the contract-expiry signal Viran already has.
- Matching uses same buyer plus same object, not a shared ID. Busy buyers tender the same CPV anyway: the placebo is 44% vs 54% for all CPVs. The lift is clear only with next-tender wording and for medical CPVs.
- Only TED is checked. Below-threshold follow-ups on national portals are not, so misses are overstated.
- French "date" hits are often contract end dates, not tender dates.
- BT-127 is on prior information notices, which Viran already ingests. Its value is the exact date, not a new source.
- Viran's own parquet dataset was not used, for lack of time.

## How to rerun

```
P=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/recurrence-field
W=/bulk2/runs/prompthack-viran/work/recurrence-field
# 1. extract eForms fields from TED bulk tarballs (about 4 min on 32 cores)
python3 -I $P/extract.py $W/ext /bulk2/runs/prompthack-viran/work/ted-mirror/dl/monthly/20{23-09,23-1*,24-*,25-*,26-*}.tar.gz /bulk2/runs/prompthack-viran/work/ted-mirror/dl/daily/*.tar.gz
# 2. measure (about 3 min); MATCH=loose|strict, RARE=1 for the rare-buyer filter
MATCH=strict python3 -I $P/analyze.py $W/ext $W/out_strict
# 3. wording split, forward list, coverage, misses
python3 -I $P/wording.py $W/out_strict/signals.csv
python3 -I $P/forward.py $W/out_strict
python3 -I $P/coverage.py $W/ext $W/out_strict/signals.csv
python3 -I $P/verify.py 25563-2024,805312-2025   # TED API spot check (rate-limited, cached)
```

Date parser: `$P/dateparse.py`; run it directly for its self-tests.
