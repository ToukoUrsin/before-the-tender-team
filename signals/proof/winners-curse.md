# Signals inside Viran's own dataset: which awards are followed by trouble and an early re-tender

Researcher: winners-curse. Written 28 Nov 2026, everything measured that day unless marked "not checked".

## Verdict

**PARTIAL.** A non-award result notice HOLDS: the lot ended with no winner (BT-142), with a stated reason (BT-144). On full TED, 28% of such notices are followed by a same-buyer, same-object call within 90 days, against 4.7% after a normal award. For medical and lab lots it is 39% against 1.9%. The median lead is 3 weeks. Winner's curse (an award far below the estimate) is DEAD. Single-bid is WEAK.

## Rule

1. **Non-award rule.** A TED result notice with no winner for a lot (`winner-selection-status` = `clos-nw` / `open-nw`) means: expect a new call from the same buyer for the same object within 90 days. Measured confidence on full TED: 28% overall (112/395), 39% for medical and lab CPV (39/101), against 4.7% and 1.9% after normal awards. Median 21 days. 20% of non-awards give at least 7 days' warning. The reason sets the lead time:
   - "need changed" and "procedure error" relaunch fast, median 1 to 7 days, often the same day. There is almost no warning.
   - "no tenders" (27%, median 23 days), "all rejected" (25%, median 28 days) and "insufficient funds" (25%, median 37 days) give 3 to 5 weeks of warning. These are the useful ones.
2. **Not a rule.** An award far below the estimate (winning price under 60% of the estimate) gives 8.9% within 90 days (10/112) against 4.7%. The hits are framework call-offs (ratio 0.00, because the estimate is the framework's) and generic Italian titles, and no modification effect survives. Dead.
3. **Weak.** A single-bid award gives 7.4% against 4.7%, and 13.9% against 1.9% for medical. But most medical hits are hospitals that publish many calls with the same generic title ("dostawa wyposażenia medycznego"). Use it only as a booster.

**Whom to contact:** the buyer contact named in the original call and in the non-award notice (the procurement unit, e.g. HUS-yhtymä hankinnat, Region Midtjylland Indkøb). For "no tenders" or "all rejected" outcomes, contact also the end user named in the title (the lab, clinic or department), because the specification is often loosened before the relaunch.

## Sources

- **Signal:** TED result notices (eForms), as they appear in Viran's dataset `/bulk2/runs/prompthack-viran/hf/notices.parquet`, columns `notice_type` in (award, cancellation) and `raw` JSON fields `winner-selection-status` (BT-142), `non-award-justification` (BT-144), `received-submissions-type-code/val` (BT-759/760, bid counts), `estimated-value-proc/lot` (BT-27), `tender-value` (BT-720), `tender-value-lowest/highest` (BT-710/711), `procedure-identifier`, `notice-identifier`, `previous-notice-id-proc` (BT-125).
- **Date:** `published_at`, the TED publication date (OJ S issue). Public on that date at https://ted.europa.eu/en/notice/-/detail/<publication-number>.
- **Outcome (the new call):** competition notices in the same dataset (all 30 sources: TED, Hilma, Doffin, IUB, SEAP, BASE...), and the local TED mirror `/bulk2/runs/prompthack-viran/ted/notices` (complete TED, but only 2 to 27 Nov 2026 was built when this ran).
- **Linking** (the dataset's `tender_id` misses relaunches, because a relaunch is a new procedure):
  - *exact*: the later TED competition cites the signal's notice id in `previous-notice-id-proc`, or has the same `procedure-identifier` / `tender_id`. Only 7 links.
  - *title* (counted as a hit): same `buyer_id` (national registration number; it matches across TED and national portals, e.g. HUS 1567535-0 in both), same CPV group (first 3 digits), and Jaro-Winkler similarity of 0.85 or more on the title **after stripping TED's "Country – CPV label – " prefix**. Without stripping the prefix, false links tripled (393 against 171).
  - *cpv* (not counted, inferred only): same buyer and CPV group, titles differ.
  - Hand check: of 17 title links from the mirror, 11 are the same object and 6 are a different product from the same buyer (e.g. lenses against needles). So the title rule is about 65% precise on long, generic titles. Every case below was checked by eye.
- Bid counts and estimates are available only for eForms TED notices, from Dec 2025.

## Measured numbers

**Headline, full TED** (`mirror_rate2.py`). Signals are the TED award and non-award notices in Viran's dataset, published Dec 2025 to 28 Aug 2026. Follow-ups come from the local TED mirror, complete from Jul 2025 to Nov 2026 (633,637 notices). Strict = same buyer_id, same CPV group, title Jaro-Winkler 0.85 or more after the prefix. Loose = same buyer and CPV group only.

| Group | n | Strict hit within 90 days | Rate | At least 7 days ahead | Median days | Loose rate |
|---|---|---|---|---|---|---|
| nonaward | 395 | 112 | **28.4%** | 79 | 21.5 | 53.7% |
| single | 1,141 | 85 | 7.4% | 73 | 28 | 35.0% |
| normal (baseline) | 362 | 17 | **4.7%** | 13 | 20 | 30.4% |
| cheap (winner's curse) | 112 | 10 | 8.9% | 7 | 49 | 46.4% |
| over | 86 | 3 | 3.5% | 1 | 0 | 26.7% |

Medical and lab CPV (33*, 38*), 90 days: nonaward 39/101 = **38.6%** (loose 78%), normal 1/52 = 1.9% (loose 62%), single 23/166 = 13.9%, cheap 2/27.
30-day window, signals to 27 Oct 2026: nonaward 146/714 = 20.4%, normal 2.4%, single 4.3%, cheap 3.7%.
Lead of the 112 strict nonaward hits: same day 14, 1 to 6 days 19, 7 to 30 days 35, 31 to 90 days 44.
By reason (90 days, strict, median days): no-rece 27/99 = 27% (23 d); all-rej 23/92 = 25% (28 d); other 24/89 = 27% (35 d); chan-need 13/34 = 38% (7 d); tch-pr-error 10/31 = 32% (1 d); not stated 7/23 = 30% (6 d); ins-fund 4/16 = 25% (36.5 d); one-admis 4/11 = 36% (3 d).
How many tenders had no such signal: most do. Non-award relaunches are a small share of all calls. This rule covers relaunches, not new demand.

The tables below were made earlier the same day, inside the dataset only, before the mirror was complete. They are kept for transparency.

Signals: TED award or non-award notices in the dataset (4,322; Dec 2025 to Nov 2026). Groups: nonaward = no winner for some lot; single = some lot got 1 tender; cheap = winning price / estimate < 0.6; over = > 1.1; normal = 2 or more tenders and price 0.6 to 1.1 of the estimate.

**A. Inside Viran's dataset**, signals published by 28 Aug 2026, strict (exact or title) follow-up within 90 days (`link.py`):

Dataset only:

| Group | n | Hit within 90 days | Rate | Hit 7 days or more ahead | Median days |
|---|---|---|---|---|---|
| nonaward | 395 | 75 | 19.0% | 60 | 33 |
| single | 1,141 | 25 | 2.2% | 23 | 35 |
| normal (baseline) | 362 | 2 | 0.6% | 1 | 7 |
| cheap (winner's curse) | 112 | 0 | 0.0% | 0 | – |
| over | 86 | 1 | 1.2% | 1 | 88 |

150-day window, signals by 29 Jun 2026: nonaward 64/298 = 21.5% (median 38 days), single 2.7%, normal 0.8%, cheap 2/64 = 3.1%.
Medical and lab CPV (33*, 38*): nonaward 18/101 = 18% (median 27 days), normal 0/52.
Lead time of the 75 nonaward hits: same day 7, 1 to 6 days 8, 7 to 30 days 18, 31 to 90 days 42. So 80% give at least a week's notice. The Danish MR re-tenders below show the same-day pattern: the relaunch notice goes out with the cancellation.

**Caveat on A: the dataset is a sample.** Viran's dataset holds 182 of the 31,863 TED competition notices published 3 to 26 Nov 2026 (0.6%), and 539 of 26,100 result notices (2.1%) (`coverage.py`). Absolute rates are therefore lower bounds. The comparison between groups is fair, because every group goes through the same sampling. The earlier full-TED measure in measured.md (72% of failed awards re-tendered within a year, loose buyer+CPV match, against 43% after normal awards) is the better absolute number.

**B. Full TED, short window** (`mirror_rate.py`): dataset signals of October 2026, follow-up in the TED mirror 2 to 27 Nov 2026. This misses relaunches published in October.

| Group | n | Hit | Rate |
|---|---|---|---|
| nonaward | 136 | 8 | 5.9% |
| single | 261 | 12 | 4.6% |
| normal | 102 | 3 | 2.9% |
| cheap | 37 | 0 | 0% |
| over | 20 | 1 | 5% |

**C. Non-award by stated reason** (dataset, 90 days, strict, signals by 28 Aug 2026):

| Reason (BT-144) | n | Hit | Rate | Median days |
|---|---|---|---|---|
| no-rece (no tenders) | 121 | 12 | 10% | 28 |
| all-rej (all rejected) | 78 | 10 | 13% | 36 |
| other | 89 | 23 | 26% | 40 |
| tch-pr-error (procedure error) | 31 | 8 | 26% | 29 |
| chan-need (need changed) | 30 | 8 | 27% | 30 |
| ins-fund (no money) | 13 | 4 | 31% | 49 |
| one-admis (one admissible tender) | 10 | 4 | 40% | 39 |
| not stated | 20 | 1 | 5% | 6 |

Small groups. Do not over-read the ranking beyond "a reason is better than none".

**D. Winner's curse via modification notices** (hypothesis a). This joins a TED modification to the award by `procedure-identifier`, signals by 28 Jun 2026. Cheap 8/63 had a later modification, against normal 8/459. But 7 of the 8 cheap ones are call-offs under one Bulgarian framework (ratio 0.00, because the estimate is the framework's), so the effect is an artefact. A modification with a value increase: cheap 0, over 4/58, normal 4/459. One genuine anecdote: Czech Railways cleaning, award TED 219833-2026 (2026-03-31, price 0.57 of the estimate) was followed by modification TED 576810-2026 (2026-08-20, `mod-repl`). It records that supplier REEHAP s.r.o. gave notice and the contract ends on 31 Aug 2026. No new call was found in the dataset (TED not checked). So the winner's curse exists anecdotally, but its rate cannot be shown with 2026 data and a 5 to 11 month window.

**E. Sequence design then works** (hypothesis e): only 22 design notices with a 180-day window in the dataset, 3 followed by a works call. Too thin. It was measured on Italy's national register instead (measured.md: 41%, median 270 days).

**F. Bridge direct award to the same company** (hypothesis d): not redone. measured.md: only 5 to 15% come before the new call.

## Cases

Signal = TED non-award result notice. Tender = new call. Link type "same buyer and same object" = same buyer_id, same CPV group, same title after the prefix (checked by eye). URLs: TED https://ted.europa.eu/en/notice/-/detail/<no>.

| Signal date | Signal | Reason | Tender date | Tender | Days | Link |
|---|---|---|---|---|---|---|
| 2026-09-04 | [609729-2026](https://ted.europa.eu/en/notice/-/detail/609729-2026) Warsaw Medical University, general lab equipment in packages | no-rece | 2026-09-11 | [628844-2026](https://ted.europa.eu/en/notice/-/detail/628844-2026) same title (again on 2026-11-16, [794834-2026](https://ted.europa.eu/en/notice/-/detail/794834-2026)) | 7 | same buyer and same object |
| 2026-10-09 | [697133-2026](https://ted.europa.eu/en/notice/-/detail/697133-2026) Częstochowa city hospital, surgical robot with instruments and OR fit-out | all-rej, ins-fund, no-rece | 2026-10-12 | [703272-2026](https://ted.europa.eu/en/notice/-/detail/703272-2026) same title | 3 | same buyer and same object |
| 2026-08-31 | [599476-2026](https://ted.europa.eu/en/notice/-/detail/599476-2026) Central Military Hospital Prague, instruments and consumables for the robotic system, CZK 130m | all-rej | 2026-09-08 | [616744-2026](https://ted.europa.eu/en/notice/-/detail/616744-2026) same title | 8 | same buyer and same object |
| 2026-10-13 | [705463-2026](https://ted.europa.eu/en/notice/-/detail/705463-2026) 1st Military Clinical Hospital Lublin, medical equipment and apparatus | no-rece | 2026-10-28 | [745242-2026](https://ted.europa.eu/en/notice/-/detail/745242-2026) same title | 15 | same buyer and same object |
| 2026-10-05 | [683620-2026](https://ted.europa.eu/en/notice/-/detail/683620-2026) BVC Behörde für Justiz und Verbraucherschutz (DE), rescue-service consumables framework | other | 2026-10-19 | [720053-2026](https://ted.europa.eu/en/notice/-/detail/720053-2026) same title | 14 | same buyer and same object |
| 2025-12-22 | [850536-2025](https://ted.europa.eu/en/notice/-/detail/850536-2025) Swedish buyer, amplified femtosecond laser system. **Single bid**, price 0.11 of the estimate | award, 1 bid | 2026-01-12 | [16231-2026](https://ted.europa.eu/en/notice/-/detail/16231-2026) "Amplified laser system" | 21 | same buyer and same object (single-bid rule) |
| 2026-09-14 | [632272-2026](https://ted.europa.eu/en/notice/-/detail/632272-2026) Region Syddanmark, bedpan washers for New OUH | tch-pr-error | 2026-11-16 | [793482-2026](https://ted.europa.eu/en/notice/-/detail/793482-2026) "EU-udbud af bækkenvaskere" | 63 | same buyer and same object |
| 2026-09-03 | [607925-2026](https://ted.europa.eu/en/notice/-/detail/607925-2026) Upper Silesian Medical Centre Katowice, invasive cardiology devices | no-rece | 2026-11-12 | [786945-2026](https://ted.europa.eu/en/notice/-/detail/786945-2026) same title | 70 | same buyer and same object |
| 2026-09-04 | [610431-2026](https://ted.europa.eu/en/notice/-/detail/610431-2026) Tarnobrzeg provincial hospital, medical equipment | no-rece | 2026-09-30 | [672644-2026](https://ted.europa.eu/en/notice/-/detail/672644-2026) same title (again on 2026-11-03, [760664-2026](https://ted.europa.eu/en/notice/-/detail/760664-2026)) | 26 | same buyer and same object |
| 2026-11-09 | [778634-2026](https://ted.europa.eu/en/notice/-/detail/778634-2026) Region Hovedstaden, operating tables | other | 2026-11-12 | [786576-2026](https://ted.europa.eu/en/notice/-/detail/786576-2026) "Operationslejer" | 3 | same buyer and same object |
| 2026-01-26 | [56910-2026](https://ted.europa.eu/en/notice/-/detail/56910-2026) Finnish buyer, insulin hybrid pumps and glucose sensors | other | 2026-04-26 | [Hilma 47404](https://www.hankintailmoitukset.fi/fi/public/procedure/28959/enotice/47404/) same title | 90 | same buyer and same object |
| 2026-03-09 | [161934-2026](https://ted.europa.eu/en/notice/-/detail/161934-2026) Norwegian buyer, helicopter airborne time-domain electromagnetic system (instrument) | other | 2026-04-09 | [Doffin 2026-106570](https://doffin.no/en/Notice/Details/2026-106570) same title | 31 | same buyer and same object |
| 2025-12-18 | [842584-2025](https://ted.europa.eu/en/notice/-/detail/842584-2025) Latvian buyer, external fixation devices | all-rej | 2026-06-28 | [IUB a2344500…](https://eformsb.pvs.iub.gov.lv/show/a2344500-3c07-4d65-8a6b-fc230a5c2d02) same title | 192 | same buyer and same object |
| 2026-04-17 | [265485-2026](https://ted.europa.eu/en/notice/-/detail/265485-2026) Italian buyer, breast prostheses and tissue expanders | chan-need | 2026-05-22 | [352062-2026](https://ted.europa.eu/en/notice/-/detail/352062-2026) same title | 35 | same buyer and same object |
| 2026-08-26 | [587795-2026](https://ted.europa.eu/en/notice/-/detail/587795-2026) Danish region, infusion and transfusion products | chan-need | 2026-09-28 | [666934-2026](https://ted.europa.eu/en/notice/-/detail/666934-2026) "… (1)" | 33 | same buyer and same object |
| 2026-07-15 | [490085-2026](https://ted.europa.eu/en/notice/-/detail/490085-2026) Bulgarian clinic, medical devices and consumables | all-rej | 2026-07-22 | [506787-2026](https://ted.europa.eu/en/notice/-/detail/506787-2026) same title | 7 | same buyer and same object |
| 2026-04-15 | [254894-2026](https://ted.europa.eu/en/notice/-/detail/254894-2026) Swedish buyer, furniture and equipment for care clinics | other | 2026-04-24 | [283465-2026](https://ted.europa.eu/en/notice/-/detail/283465-2026) same title | 9 | same buyer and same object |
| 2026-06-22 | [427738-2026](https://ted.europa.eu/en/notice/-/detail/427738-2026) Danish buyer, tube-feeding supplies | other | 2026-08-05 | [541944-2026](https://ted.europa.eu/en/notice/-/detail/541944-2026) same title | 44 | same buyer and same object |
| 2026-03-04 | [149547-2026](https://ted.europa.eu/en/notice/-/detail/149547-2026) Norwegian buyer, medical consumables, incontinence | tch-pr-error | 2026-04-27 | [286362-2026](https://ted.europa.eu/en/notice/-/detail/286362-2026) same title | 54 | same buyer and same object |
| 2026-10-08 / 2026-10-12 | [695096-2026](https://ted.europa.eu/en/notice/-/detail/695096-2026), [702261-2026](https://ted.europa.eu/en/notice/-/detail/702261-2026) German buyer, eight ambulances (RTW) | no-rece | 2026-10-30 | [755602-2026](https://ted.europa.eu/en/notice/-/detail/755602-2026) same title | 22 / 18 | same buyer and same object |
| 2025-12-19 | [849111-2025](https://ted.europa.eu/en/notice/-/detail/849111-2025) Region Midtjylland, 1.5T MR scanner, Viborg | other | 2025-12-19 | [846289-2025](https://ted.europa.eu/en/notice/-/detail/846289-2025) "Genudbud …" | 0 | same object, title says re-tender. **No lead: published the same day** |
| 2026-01-13 | [22513-2026](https://ted.europa.eu/en/notice/-/detail/22513-2026) same MR re-tender cancelled | chan-need | 2026-01-13 | [19550-2026](https://ted.europa.eu/en/notice/-/detail/19550-2026) same title; awarded 2026-05-28 [366713-2026](https://ted.europa.eu/en/notice/-/detail/366713-2026) | 0 | same. **No lead** |
| 2026-04-17 | [264461-2026](https://ted.europa.eu/en/notice/-/detail/264461-2026) Norwegian buyer, media framework | tch-pr-error | 2026-04-20 | [267295-2026](https://ted.europa.eu/en/notice/-/detail/267295-2026) | 3 | exact shared identifier (procedure link) |
| 2026-04-09 | [242526-2026](https://ted.europa.eu/en/notice/-/detail/242526-2026) Greek buyer, music-school equipment | no-rece | 2026-05-06 | [309072-2026](https://ted.europa.eu/en/notice/-/detail/309072-2026) | 27 | exact shared identifier |

Winner's-curse anecdote (not a pair with a tender): Czech Railways cleaning, award [219833-2026](https://ted.europa.eu/en/notice/-/detail/219833-2026) (2026-03-31, 0.57 of the estimate), then supplier exit in modification [576810-2026](https://ted.europa.eu/en/notice/-/detail/576810-2026) (2026-08-20). Re-tender not checked.

Rejected links, shown to be honest about precision: [618237-2026](https://ted.europa.eu/en/notice/-/detail/618237-2026) intraocular lenses → 780868-2026 needles (different product); [619530-2026](https://ted.europa.eu/en/notice/-/detail/619530-2026) FISH reagents → 775527-2026 endoscopy (different); [849111-2025](https://ted.europa.eu/en/notice/-/detail/849111-2025) Viborg MR → 627846-2026 Gødstrup MR (different hospital, same region).

## Open predictions

`/bulk2/runs/prompthack-viran/work/winners-curse/open_predictions.csv`: 134 non-awarded medical, lab and medical-service lots (CPV 33*, 38*, 851*, 50421*…) published 1 Aug to 26 Nov 2026. In 105 of them, no same-object call (strict link) was found in the dataset or in the complete TED mirror up to 27 Nov 2026. A relaunch with a rewritten title would be missed, so check by hand before calling. Expected window: 7 to 90 days after the signal, median about 33. Best picks for instrument and medtech clients:

| Signal | Published | Reason | Expected call |
|---|---|---|---|
| [807664-2026](https://ted.europa.eu/en/notice/-/detail/807664-2026) HUS-yhtymä, blood-gas analyser for the perfusion machine, New Children's Hospital | 2026-11-20 | no-rece | Dec 2026 to Feb 2027 |
| [792089-2026](https://ted.europa.eu/en/notice/-/detail/792089-2026) Region Midtjylland, automated bacteriology for clinical microbiology, Aarhus University Hospital | 2026-11-13 | other | Dec 2026 to Feb 2027 |
| [803146-2026](https://ted.europa.eu/en/notice/-/detail/803146-2026) RESAH, intraoperative imaging equipment, EUR 21m | 2026-11-18 | rev-buyer | Dec 2026 to Feb 2027 |
| [804879-2026](https://ted.europa.eu/en/notice/-/detail/804879-2026) University of Szeged, ultrasound devices | 2026-11-19 | chan-need | Dec 2026 to Feb 2027 |
| [821755-2026](https://ted.europa.eu/en/notice/-/detail/821755-2026) CNRS Côte d'Azur, 23 oceanographic sensors, passive samplers, eDNA samplers | 2026-11-26 | all-rej, tch-pr-error | Dec 2026 to Feb 2027 |
| [806912-2026](https://ted.europa.eu/en/notice/-/detail/806912-2026) CNRS, scientific equipment, VINCI project | 2026-11-19 | all-rej | Dec 2026 to Feb 2027 |
| [788652-2026](https://ted.europa.eu/en/notice/-/detail/788652-2026) Szent Damján hospital, laparoscopy tower | 2026-11-12 | other | by Feb 2027 |
| [786994-2026](https://ted.europa.eu/en/notice/-/detail/786994-2026) St George University Hospital Plovdiv, lab consumables and reagents, BGN 2.58m | 2026-11-12 | no-rece | by Feb 2027 |
| [748289-2026](https://ted.europa.eu/en/notice/-/detail/748289-2026) Swedish Board of Agriculture, blood analysers, reagents and service, SEK 45m | 2026-10-28 | all-rej | by Jan 2027 |
| [695956-2026](https://ted.europa.eu/en/notice/-/detail/695956-2026) Region Midtjylland, whole-slide glass scanners for pathology, 95m (DKK) | 2026-10-08 | other | by Jan 2027 |
| [693532-2026](https://ted.europa.eu/en/notice/-/detail/693532-2026) Bydgoszcz University Hospital No 1, genetics analysers lease, PLN 6.9m. **Second failure**: also [618157-2026](https://ted.europa.eu/en/notice/-/detail/618157-2026) on 2026-09-08 | 2026-10-08 | ins-fund, no-rece | by Jan 2027 |
| [703576-2026](https://ted.europa.eu/en/notice/-/detail/703576-2026) RESAH, measuring and test equipment and CMMS, EUR 15m | 2026-10-12 | no-rece | by Jan 2027 |
| [669814-2026](https://ted.europa.eu/en/notice/-/detail/669814-2026) Tampere University, shaking and CO2 incubators for a new lab | 2026-09-29 | no-rece | by Dec 2026 |
| [665837-2026](https://ted.europa.eu/en/notice/-/detail/665837-2026) Vilnius Santaros klinikos, coagulation reagents with analysers on loan, EUR 3.2m | 2026-09-28 | tch-pr-error | by Dec 2026 |
| [628938-2026](https://ted.europa.eu/en/notice/-/detail/628938-2026) Varuförsörjningen, blood-group serology tests and instruments, SEK 36m | 2026-09-11 | all-rej | overdue on the median, by Dec 2026 |
| [608780-2026](https://ted.europa.eu/en/notice/-/detail/608780-2026) Ferdinand-Braun-Institut (Leibniz), scanning electron microscope with EDXS, EUR 1.0m | 2026-09-03 | no-rece | overdue on the median, by Dec 2026 |
| [558238-2026](https://ted.europa.eu/en/notice/-/detail/558238-2026) NordLab, blood-centre analysis automation | 2026-08-12 | other | window closing |

## Other countries

- **EU/EEA (TED, eForms):** BT-142 (winner chosen or not) and BT-144 (reason for no award) are mandatory fields in every result notice, so the same rule runs in all 30 TED countries, in the same code list. In the dataset, signals come from PL, FI, DK, RO, SE, DE, NO, ES, FR, IT, CZ, LT and others. Hit rates in the dataset-only run differ by country (SE 12/28, NO 7/19, DK 9/37, PL 3/55, DE 0/25), largely because of how many national notices the dataset holds.
- **National portals below the EU threshold:** Hilma (FI) and Doffin (NO) cancellations are in the dataset (53 and 54) with reason codes (`tender_result_codes`, `change_reason_codes`). Not analysed here.
- **US:** SAM.gov "Cancelled" notices and "Award notice" with no award. **Japan:** 不落 / 不調 (no successful bid) and 再度入札 / 再公告 (re-tender) notices on prefectural and hospital portals. **Indonesia:** LPSE "tender gagal" then "tender ulang". **Vietnam:** "hủy thầu" then re-announcement. All not checked today.

## Limits

- The dataset covers about 0.6% of TED competition notices and 2% of result notices in Nov 2026, so the dataset-only rates are lower bounds. The relative lift (non-award against normal award) is the robust number.
- The TED search API was saturated (HTTP 429 on almost every call), so the per-buyer API fetch was stopped. The headline numbers use the local TED mirror instead, which was complete for Jul 2025 to Nov 2026 by 12:54 that day.
- The title link is about 65% precise on generic titles, so cases were checked by eye. Rates use strict links only, which undercounts relaunches with rewritten titles.
- Estimates and bid counts exist only in eForms notices, from Dec 2025. The window is 3 to 11 months, so a winner's curse that shows up 1 to 3 years into a contract cannot be tested here.
- Viran already sees the original call. The value of this signal is the *timing and the reason* of the relaunch, plus reaching suppliers who skipped the first round. measured.md already reported the relaunch flag (72% within a year, loose match). New here: the baseline on Viran's own data, the reason ranking, the dead winner's-curse and single-bid hypotheses, medtech cases and the open list.

## How to rerun

```
PY=/bulk2/runs/prompthack-viran/venv/bin/python
D=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/winners-curse
$PY -I $D/features.py      # parse raw TED JSON in the dataset -> work/winners-curse/ted_feat.parquet
$PY -I $D/link.py          # link signals to later calls (exact / title / cpv); prints the group and window tables -> linked.parquet
$PY -I $D/open.py          # open predictions, medical and lab, checked against the TED mirror -> open_predictions.csv
$PY -I $D/mirror_rate2.py  # HEADLINE: full-TED 90-day and 30-day rates, by group, medical, by reason
$PY -I $D/mirror_examples.py  # hits for the cheap and single-bid groups (hand check)
$PY -I $D/mirror_rate.py   # early version: October signals, November follow-ups only
$PY -I $D/mirror_cases.py  # mirror hits with titles, for the hand check
$PY -I $D/coverage.py      # dataset coverage of TED
$PY -I $D/tedfollow.py     # optional: TED API per-buyer fetch (rate-limited; cached in work/winners-curse/tedcache)
```
