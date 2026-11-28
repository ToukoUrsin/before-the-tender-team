# Angle miner on the full TED copy: which earlier purchase predicts a medical or lab equipment tender

Researcher run 28 Nov 2026, about 15 minutes of compute on the local TED copy (3,291,290 notices, 2 Jan 2023 to 27 Nov 2026). Everything below was measured today. TED URLs are built from publication numbers in TED's own bulk packages (`https://ted.europa.eu/en/notice/-/detail/<pub_number>`); the pages were not opened one by one today.

## Verdict

**DEAD as a timing signal for medtech and lab instruments; the miner itself works.** Of 42,526 tested pairs (earlier purchase A, later equipment tender B at the same buyer), none outside prior information notices (PINs, already known to Viran) shows more buyers forward than backward in time and holds out-of-time. The same code does recover real angles where they exist: school building then furniture (374 vs 242 buyers, p about 1e-7), construction then furniture, and architect design then works. Hospitals and universities buy equipment all the time, so every earlier purchase is followed by an equipment tender about as often as it is preceded by one. The teammate's "building works 452 then medical equipment 331" (17 vs 3) dies at full scale: 477 vs 445 buyers.

What survives is weaker. A works or design notice whose text names a modality ("Herzkatheter", "Hybrid-OP", "angiograf", "blocco operatorio", "bunker/linac") tells you **who** will buy that device and **what** it is (25+ real pairs, some with the same project label in both notices). It does not tell you **when** better than that buyer's own base rate.

## Rule (as tested; use only as a "who and what" filter, not a timing alert)

1. Category level, rejected: "If a buyer publishes A (any CPV group, any notice kind), expect a CPV 33/38 competition within 15 to 365 days." No A beats the time-reversed placebo except A = PIN for the same CPV family.
2. Text level, partly kept: "If a hospital publishes a works or design notice (CPV 45 or 71) whose text names a cath lab, hybrid OR, operating theatre, radiotherapy bunker, MRI, PET/cyclotron or lab building/cleanroom, put that buyer on the watchlist for that modality." Measured P(modality tender within 24 months) = 30% angio, 27% lab, 18% OR, 12% radiotherapy. Against the same buyers' base rate (24%, 25%, 18%, 12%) that is no lift in timing. Against all medical/lab buyers with plain works (7%, 45%, 7%, 6%) it is a 2 to 4 times lift for angio, OR and radiotherapy: it picks the right buyer, not the right month.
3. Whom to contact: the buyer's procurement unit named in the works notice (buyer_email / buyer_url fields in the TED copy). Earlier still, the architect or medical planner who won the design contract (winner_names on the result notice): they write the room specifications. Not checked case by case.

## Sources

- Local TED copy `/bulk2/runs/prompthack-viran/ted/notices/*/*/*.parquet` (built from `https://ted.europa.eu/packages/monthly/YYYY-MM` and daily packages). Fields used: `pub_number`, `pub_date` (the OJ S publication date, so the "public on" date is the TED publication date itself), `kind`, `procedure_id`, `buyer_id`, `buyer_name`, `buyer_country`, `cpvs`, `cpv_main`, `title`, `description`, `lot_titles`, `lot_descriptions`.
- Buyer key: country + `buyer_id` stripped to letters and digits when it has 5 or more characters (90.9% of rows; checked that HUS keeps one id across both schemas), else country + normalised name. 180,563 buyer keys.
- Corrigenda: eForms change notices reuse the original notice type, so only the first notice of each kind per procedure is kept (`procedure_id`); old-schema 2023 notices have no procedure id and are kept as is.
- Central purchasing bodies: every result is reported with and without the 200 buyers with most notices. They do not change the conclusion (discovery survivors 45 with, 70 without; same pattern).

## Measured numbers

### 1. Full automatic search (category level)
- Targets B (competition notices, first per procedure): 331 excluding 3314; 3311, 33111, 33112, 33113, 33115, 3312, 3315, 3316, 3319; 3314 and 336 as separate controls; 38, 384, 3843, 385, 3851, 3854, 3895, 3891, 3893 (21 targets).
- Candidates A: every CPV prefix of 2, 3, 4 digits per notice kind (planning, competition, result, modification, change, direct award prenotice, consultation) plus every 2 to 5 digit prefix for any kind. 19.8 million buyer-date-key rows among the 21,521 buyers that ever had a CPV 33 or 38 notice.
- Test: distinct buyers with A then B within 15 to 365 days (forward) vs B then A (backward). Binomial test on buyers who are only forward vs only backward. Null proportion: (a) from monthly B volume (growth and window truncation), and (b) empirical, pooled over all A of the same notice kind for the same B (calibrates the structural backward bias: equipment tenders are followed by awards, modifications etc.). Benjamini-Hochberg on the discovery period.
- Out-of-time: discovery uses only notices before 1 Jan 2025, test uses only notices from 1 Jan 2025.
- **Pairs tested with at least 30 forward buyers: 42,526 (all buyers) and 34,434 (without the top 200).** Survivors at BH q < 0.05: 45 and 70. Holding out-of-time and with more raw forward than backward buyers: only the PIN pairs (planning 38 then 38: 284 vs 196 buyers, test 252 vs 186; planning 3314 then 3314; planning 384 then 384; planning 3319 then 3319). The other survivors have forward about equal to backward and pass only against the calibrated null (for example any notice in business services 79 then lab instruments 38: 2,151 vs 2,131 buyers); they mark research-active buyers, not timing. Old-schema corrigenda (kind change, 2023 only) of works 45 then 38 show 693 vs 509 buyers but cannot be tested out-of-time (that kind barely exists after 2023).

### 2. Named angles from the brief (12-month window, all buyers)

P(B|A) = share of buyers with B 15 to 365 days after their first A (A up to 12 Nov 2025). Base = the same buyers' chance of a B in the 12 months after any of their notice dates.

| A | B | buyers fwd | buyers bwd | P(B in 12 m given A) | same-buyer base | P(24 m) | base 24 m | median lead (days) |
|---|---|---|---|---|---|---|---|---|
| health building works 45215 | 331 medical equipment | 821 | 888 | 55.1% | 54.1% | 62.9% | 61.3% | 63 |
| health building works 45215 | 3311 imaging | 417 | 470 | 24.8% | 23.6% | 31.3% | 30.1% | 98 |
| building works 4521 | 331 | 1,546 | 1,638 | 31.0% | 29.3% | 38.2% | 36.0% | 88 |
| architect design 7122 | 331 | 717 | 717 | 28.3% | 27.4% | 35.2% | 32.7% | 74 |
| project management 7154 | 331 | 265 | 285 | 26.6% | 26.4% | 35.0% | 34.3% | 104 |
| engineering design 7132 | 38 lab instruments | 1,451 | 1,498 | 37.7% | 35.3% | 51.7% | 48.3% | 127 |
| special trade works 45262 (the brief's shielding code) | 3311 | 298 | 306 | 8.7% | 8.2% | 11.4% | 10.9% | 133 |
| HVAC 4533 | 331 | 960 | 1,040 | 27.7% | 26.2% | 34.5% | 32.1% | 94 |
| lab furniture 3918 | 38 | 493 | 553 | 58.1% | 54.6% | 64.7% | 62.6% | 77 |
| medical software 4818 | 3311 | 376 | 404 | 35.9% | 32.9% | 40.9% | 38.4% | 102 |
| maintenance of medical equipment 5042 | 331 | 1,039 | 1,131 | 70.3% | 67.7% | 75.5% | 73.8% | 62 |
| management consultancy 7941 | 38 | 942 | 994 | 38.4% | 36.2% | 50.0% | 48.4% | 113 |
| leasing 66114 | 331 | 154 | 164 | 27.3% | 27.9% | 39.4% | 38.6% | 89 |
| training 805 | 331 | 731 | 821 | 26.9% | 26.3% | 33.3% | 32.7% | 100 |
| PIN 3311 (known) | 3311 | 127 | 84 | 70.3% | 51.7% | 72.5% | 67.6% | 84 |
| PIN 38 (known) | 38 | 459 | 318 | 59.2% | 48.8% | 65.3% | 59.6% | 67 |

Every non-PIN row: lift over the same buyers' base 0.98 to 1.10, forward about equal to backward. Out-of-time: nothing to hold.

### 3. First-ever purchase (case-control, `08_firstbuy.py`)
Cases: buyers whose first-ever competition in a target (3311, 33111, 3312, 3315, 3316, 384, 3843, 385, 3851, 3895) came in 2025 (discovery) or 2026 (test), with none since Jan 2023. Controls: medical/lab buyers who never had one, matched on activity in 8 strata. 5,141 pairs tested, 608 cross-category survivors, 408 hold in 2026. Top: medical equipment maintenance 5042 then first OR equipment 3316 (lift 5.7, test 5.0), medical software 4818 then first X-ray 33111 (7.0, 3.3), medical gases 24111 then first imaging (3.6, 3.7), health buildings 45215 then first radiotherapy 3315 (3.2, 2.7). **Time-reversed check kills them as timing signals:** around the first-ever imaging tender, 5042 appears in 51 buyers in the year before and 72 in the year after; 4818 32 vs 49; 45215 31 vs 57. They identify hospitals (who), nothing more. Only PINs come before (PIN 3311: 17 buyers only before vs 1 only after).

### 4. Text-named modality in works/design notices (`06_textA.sql`, `07_text.py`)
5,681 notices with CPV 45 or 71 as main code, no CPV 33/38, kind planning/competition/result/direct award/consultation, whose title, description or lot text matches a modality pattern (patterns in `mods.json`, 12 languages).

| modality | B | buyers A then B | B then A | first A, n | P(B in 24 m) | same-buyer base | plain works at medical/lab buyers | median lead (IQR) |
|---|---|---|---|---|---|---|---|---|
| cath lab / angio / hybrid OR | 33111 | 26 | 26 | 54 | 29.6% | 24.0% | 7.0% | 144 (39 to 210) |
| operating theatre | 3316 | 43 | 47 | 149 | 18.1% | 17.6% | 7.3% | 139 (56 to 342) |
| radiotherapy bunker / linac | 3315 | 43 | 36 | 178 | 11.8% | 12.5% | 6.2% | 230 (169 to 417) |
| lab building / cleanroom | 38 | 117 | 124 | 278 | 27.0% | 24.9% | 44.8% | 114 (45 to 221) |
| MRI | 33113 | 6 | 7 | 86 | 2.3% | 2.3% | 1.7% | n too small; MRI is mostly tendered under 33111/3311 |
| PET / cyclotron | 33115 | 5 | 4 | 18 | 11.1% | 16.2% | 3.1% | n too small |

### 5. Positive control (same code, `11_positive_control.sql`, 15 to 730 days, buyers only forward vs only backward)

| angle | only forward | only backward | verdict |
|---|---|---|---|
| school building 45214 then furniture 391 | 374 | 242 | real (z = 5.3) |
| construction 45 then furniture 391 (Viran's own example) | 1,140 | 925 | real (z = 4.7) |
| architect design 7122 then works 45 | 810 | 641 | real (z = 4.4) |
| building works 452 then medical equipment 331 | 477 | 445 | noise (z = 1.1) |
| health building 45215 then 331 | 141 | 147 | noise |
| health building 45215 then imaging 3311 | 95 | 125 | backward |

## Cases (same buyer, works/design notice names the device, then the device tender)

Both URLs from the TED copy. Link type: **text** = the tender names the same project or room label; **object** = same buyer and same device type, no shared label (inferred). These are real, but the statistics above say such pairs are no likelier than this buyer's normal rate.

| signal date | signal URL (what) | tender date | tender URL (what) | days | link |
|---|---|---|---|---|---|
| 2025-06-12 | https://ted.europa.eu/en/notice/-/detail/379965-2025 Kreisklinik Roth "Modulsystem BA2" | 2025-08-25 | https://ted.europa.eu/en/notice/-/detail/552677-2025 "Angiographieanlage BA2" | 74 | text (BA2) |
| 2023-04-07 | https://ted.europa.eu/en/notice/-/detail/211126-2023 AGAPLESION Hagen "Einrichtung Hybrid-OP, Gewerk: ELT" (award) | 2023-05-12 | https://ted.europa.eu/en/notice/-/detail/282891-2023 "Einrichtung Hybrid-OP, Gewerk: Lieferung und Montage einer Angiographie-Anlage" | 35 | text |
| 2025-02-14 | https://ted.europa.eu/en/notice/-/detail/100669-2025 Tarnów hospital, rebuild for the Central Operating Block | 2026-02-04 | https://ted.europa.eu/en/notice/-/detail/80951-2026 equipment for the Central Operating Block | 355 | text |
| 2023-01-16 | https://ted.europa.eu/en/notice/-/detail/27187-2023 Donau-Ries Kliniken, design for extension of Stiftungskrankenhaus | 2023-08-11 | https://ted.europa.eu/en/notice/-/detail/487453-2023 "Stiftungskrankenhaus Nördlingen, Erweiterung Kardiologie", cardio-angio system | 207 | text |
| 2023-02-17 | https://ted.europa.eu/en/notice/-/detail/103271-2023 Uniklinik Bonn "Restrukturierung Neuroradiologie - Trockenbau Angiographie" | 2023-07-19 | https://ted.europa.eu/en/notice/-/detail/439354-2023 ceiling-mounted angiography system | 152 | object |
| 2025-03-14 | https://ted.europa.eu/en/notice/-/detail/165827-2025 St. Vincenz Limburg "Umbau OP-Bereich und Schaffung eines Hybrid-OPs - Lüftung" | 2025-04-28 | https://ted.europa.eu/en/notice/-/detail/270292-2025 biplane interventional X-ray system | 45 | object |
| 2026-04-17 | https://ted.europa.eu/en/notice/-/detail/264689-2026 RKH Bietigheim, ZNA/HKL design services | 2026-06-08 | https://ted.europa.eu/en/notice/-/detail/388502-2026 fluoroscopy system with DSA, Krankenhaus Bietigheim | 52 | object |
| 2025-08-19 | https://ted.europa.eu/en/notice/-/detail/540096-2025 Uniklinik Magdeburg, new heart centre, operational planning | 2026-04-10 | https://ted.europa.eu/en/notice/-/detail/245943-2026 cath measuring station HKL II | 234 | object |
| 2025-02-20 | https://ted.europa.eu/en/notice/-/detail/115738-2025 CHR Citadelle Liège, fit-out of a cath room and an angio room | 2025-09-03 | https://ted.europa.eu/en/notice/-/detail/573058-2025 framework for supply and installation of fluoroscopy systems | 195 | object |
| 2024-07-18 | https://ted.europa.eu/en/notice/-/detail/432415-2024 Legnica hospital, design documents (operating block) | 2024-10-07 | https://ted.europa.eu/en/notice/-/detail/603063-2024 MRI, CT and X-ray delivery | 81 | object |
| 2024-11-15 | https://ted.europa.eu/en/notice/-/detail/697649-2024 Bulovka hospital, operating room building readiness (PIN) | 2024-12-09 | https://ted.europa.eu/en/notice/-/detail/749459-2024 operating microscope for microsurgery | 24 | object |
| 2025-08-08 | https://ted.europa.eu/en/notice/-/detail/520923-2025 A.O. dei Colli, design check for the new Monaldi operating pavilion | 2026-07-09 | https://ted.europa.eu/en/notice/-/detail/473009-2026 sterile laminar-flow system | 335 | object |
| 2024-08-20 | https://ted.europa.eu/en/notice/-/detail/499697-2024 Klinikum Amberg, electrical works phases 2 and 3 (text names OP-Saal) | 2025-05-22 | https://ted.europa.eu/en/notice/-/detail/330197-2025 surgical lights | 275 | object |

All pairs with gaps are in `/bulk2/runs/prompthack-viran/work/angle-miner-ted/tables/text_pairs.parquet` (the miner's `pairs` table: modality, buyer, A notice, B date, gap).

## Open predictions

148 hospital or university buyers published a works/design notice naming a modality in the last 12 months (since 28 Nov 2025) and have not published the matching device tender since: ANGIO 37, OR 52, LAB 22, MRI 17, RT 15, PET 5. File: `/bulk2/runs/prompthack-viran/work/angle-miner-ted/open_predictions.csv`. Calibrated chance of the device tender on TED within 24 months: about 30% angio, 18% OR, 12% radiotherapy, 27% lab (from the table above). Median lead 4 to 8 months. These are "who and what", not "when". Examples:

- Westpfalz-Klinikum Kaiserslautern, new radiology building, lot 06, text names Herzkatheter and MRT (https://ted.europa.eu/en/notice/-/detail/820398-2026, 2026-11-25).
- LMU Klinikum, replacement of cath lab 1, general planning (https://ted.europa.eu/en/notice/-/detail/764398-2026, 2026-11-04).
- TUM Klinikum, extension of the OR area at the German Heart Centre, Hybrid-OP (https://ted.europa.eu/en/notice/-/detail/805956-2026, 2026-11-19).
- Katholische Kliniken Emscher-Lippe, "Errichtung eines HKL" (https://ted.europa.eu/en/notice/-/detail/224064-2026, 2026-04-01).
- Brüderkrankenhaus Julia Lanz, cath lab area extension (https://ted.europa.eu/en/notice/-/detail/242297-2026, 2026-04-09).
- Úrazová nemocnice Brno, "Stavba magnetické rezonance" (MRI building) (https://ted.europa.eu/en/notice/-/detail/677883-2026, 2026-10-02).
- Klinikum Mutterhaus Trier, "Anbau MRT/CT" (https://ted.europa.eu/en/notice/-/detail/780649-2026, 2026-11-10).
- Tirol Kliniken Innsbruck, MRT-OP building services planning (https://ted.europa.eu/en/notice/-/detail/467551-2026, 2026-07-07).
- HSE Ireland, surgical hub at Merlin Park University Hospital Galway (https://ted.europa.eu/en/notice/-/detail/534590-2026, 2026-08-03).
- Leibniz ISAS, general planning for a new lab building (https://ted.europa.eu/en/notice/-/detail/703442-2026, 2026-10-12).

## Other countries

The miner reads only TED fields (buyer, date, CPV, kind, free text), so it runs unchanged on any notice feed with those fields: TED covers EU, EEA and Switzerland. It works the same on SAM.gov (US; NAICS/PSC instead of CPV), Japan's government procurement notices, and the national portals of Indonesia, Vietnam and the Philippines; none of those were run today. The conclusion should carry over: equipment-heavy buyers buy constantly, so category sequences carry no timing; only buyer-written plans (PINs, investment plans, the CUP code) do.

## Limits

- Window is 2023 to Nov 2026 only; equipment that follows a building by 2 to 4 years cannot be seen forward and backward symmetrically. The 730-day check (section 5) gives the same answer.
- Below-threshold and national-only tenders are missing, so some "no B" cases bought nationally.
- Old-schema 2023 notices have no procedure id, so 2023 corrigenda count as separate notices (kind change, excluded as targets).
- The text patterns are hand-written (12 languages); "bunker" can hit non-medical bunkers; MRI is rarely coded 33113, so its B is undercounted.
- P-values treat buyers as independent; central purchasing bodies are shown with and without the top 200 buyers, not modelled.

## How to rerun

Scripts in `/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/angle-miner-ted/`, tables in `/bulk2/runs/prompthack-viran/work/angle-miner-ted/tables/`. Python is `/bulk2/runs/prompthack-viran/venv/bin/python -I` (call it PY); each step runs in about 10 to 45 seconds with 6 duckdb threads.

```
cd /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/angle-miner-ted
PY=/bulk2/runs/prompthack-viran/venv/bin/python
$PY -I q.py 01_build.sql            # notice table n.parquet (buyer key, date, kind, CPVs)
$PY -I 02_mine.py                   # targets, buyer-date hit masks (ASOF joins), A keys
$PY -I 03_agg.py                    # forward/backward buyer counts for every A x B, 3 periods, with/without top 200
$PY -I 04_stats.py                  # binomial + BH, out-of-time -> tables/survivors.csv
$PY -I 05_named.py                  # named angles: placebo, P(B|A), same-buyer base, leads -> tables/named.parquet
$PY -I q.py 06_textA.sql            # works/design notices naming a modality -> tables/a_text.parquet
$PY -I 07_text.py                   # modality placebo, P(B|A), control, pairs
$PY -I 08_firstbuy.py && $PY -I 09_firstbuy_stats.py   # first-ever purchase case-control
$PY -I qm.py 10_firstbuy_reverse.sql                   # time-reversed check of the case-control survivors
$PY -I qm.py 11_positive_control.sql                   # furniture / design->works positive controls
$PY -I qm.py 12_cases.sql ; $PY -I 13b_pred_csv.py     # cases and open predictions
```
To run it on a new source: load that source's notices into the same columns (buyer key, date, kind, code list, text) and rerun from step 2. The placebo, the correction and the out-of-time split are part of the pipeline, so a new angle is only reported if it beats them.
