# PROVEN: World Bank procurement plans: new works lines, Request for Bids, Open - International

**Idea.** Works contracts planned for international open competition must be advertised on the World Bank site; the plan line comes first.
**Rule.** If a works line under Request for Bids marked Open - International first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports API v3, procurement plans (STEP exports)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 668 in the file, 476 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 47%: 224 of 476 (95% interval 43% to 52%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 82%; n=469) |
| Baseline 2: matched organisations without the signal | 32% (488 control organisations) |
| Same organisations, same length of time just before the signal | 50% |
| Lift over random days | 6.82 (95% interval 5.33 to 8.74) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.59 (95% interval 2.25 to 2.97) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 6 of 349 codes ever seen in a notice |
| Lead time (signal to tender) | median 90.0 days; middle half 35.0 to 145.0; 81% at least 30 days ahead (n=224) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the invitation for bids
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 554 | 40% (222) | n/a (0 of 0) | 6.58 |
| balanced | 365 | 476 | 47% (224) | n/a (0 of 0) | 6.82 |
| wide | 540 | 388 | 51% (196) | n/a (0 of 0) | 8.21 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 476 scoreable signals (need 30)
- PASS **hit rate**: 47%, 95% interval 43% to 52% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 6 of 349 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 6.82 (95% interval 5.33 to 8.74) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.7% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 90.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-16: before 47% (156 of 333), after 48% (68 of 143)

## Leakage
- Signals with any linked tender: 349. Tender on or before the signal (and none after): 6. Same procedure as the signal: 0. Share not ahead: 1.7%.
- Hits inside 7 days: 11 (4.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 349; already in a notice on or before the signal date: 6; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-12-16: before 47% (156 of 333), after 48% (68 of 143). Holds.

## Organisations
- 248 organisations in the signals, 243 found as buyers in the corpus (215 exact name, 0 by name inside name, 28 by key words, 0 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-08-18: World Bank project P150523 (Tanzania), CONSTRUCTION OF SOUTHERN CIRCUIT TOURISM MARKETING DESTINATION AND WILDLIFE RESEARCH CENTRE ATKIHESA KILOLO-IRINGALot 1 - Construction of Southern cir | RFB | Open - International | est USD 0.0 | planned notice 2023-08-26 | agency: Ministry of Natural Resources and Tourism (TZ-MNRT-375127-CW-RFB). [source](https://documents.worldbank.org/curated/en/099081823074015655)  
  **Predicted** If a works line under Request for Bids marked Open - International first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference within 365 days. Window closes 2024-08-17.  
  **Happened** 2023-09-05, 18 days later: World Bank project P150523 (Tanzania), CONSTRUCTION OF SOUTHERN CIRCUIT TOURISM MARKETING DESTINATION AND WILDLIFE RESEARCH CENTRE AT KIHESA KILOLO-IRINGA

Lot 1 - Construction of Southern circuit tourism marketing destination for TTB
lOT 2 -Construction of Wildlife Research Centre for TAWIRI. [OP00245955](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00245955)
- **Saw** 2023-10-05: World Bank project P179267 (Western and Central Africa), Request for Bids for Supply and installation of 33 kV and 11kV distribution lines to optimize the integration of the Newton and Lungi Solar Park in Si | RFB | Open - International | est USD 2500000.0 | planned notice 2023-11-11 | agency: Electricity Ditribution and Supply Authority (SL-EDSA-384652-CW-RFB). [source](https://documents.worldbank.org/curated/en/099100523052033948)  
  **Predicted** If a works line under Request for Bids marked Open - International first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference within 365 days. Window closes 2024-10-04.  
  **Happened** 2024-02-27, 145 days later: World Bank project P179267 (Western and Central Africa), Request for Bids for Supply and installation of 33 kV and 11 kV distribution lines to optimize the integration of the Newton and Lungi Solar Park in Sierra Leone. [OP00275908](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00275908)
- **Saw** 2023-12-09: World Bank project P161706 (Western and Central Africa), recrutement d'une entreprise pour les travaux de réhabilitation des tronçons de route : Marako-Oulouf ,Marako-Kala Kafra et Mara-Amfara | RFB | Open - International | est USD 4181818.0 | planned notice 2024-02-14 | agency: MINISTRY OF ECONOMY, PLANNING AND REGIONAL DEVELOPMENT (CM-MINEPAT-395839-CW-RFB). [source](https://documents.worldbank.org/curated/en/099120923121038660)  
  **Predicted** If a works line under Request for Bids marked Open - International first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference within 365 days. Window closes 2024-12-08.  
  **Happened** 2024-07-26, 230 days later: World Bank project P161706 (Western and Central Africa), recrutement d'une entreprise pour les travaux de réhabilitation des tronçons de route : Marako-Oulouf ,Marako-Kala Kafra et Mara-Amfara. [OP00302415](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00302415)
- **Saw** 2023-12-19: World Bank project P173088 (Somalia), Design, Supply, Installation,Testing and Commissioning of Hybrid/Off-Grid Solar Photovoltaic Plants with Battery Energy Storage Systems for Health Fac | RFB | Open - International | est USD 6000000.0 | planned notice 2024-02-06 | agency: Ministry of Energy and Water Resource (SO-MOEWR-398960-CW-RFB). [source](https://documents.worldbank.org/curated/en/099121923122542075)  
  **Predicted** If a works line under Request for Bids marked Open - International first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference within 365 days. Window closes 2024-12-18.  
  **Happened** 2024-03-18, 90 days later: World Bank project P173088 (Somalia), Design, Supply, Installation, Testing and Commissioning of Hybrid/Off-Grid Solar Photovoltaic Plants with Battery Energy Storage Systems for Health Facilities in Benadir Regional Administration (BRA) of Somalia with 5 years of O&M Services.. [OP00279853](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00279853)
- **Saw** 2024-02-13: World Bank project P163957 (Maldives), ​CONSTRUCTION OF MALE STORMWATER MANAGEMENT SYSTEM | RFB | Open - International | est USD 5000000.0 | planned notice 2024-06-05 | agency: Ministry of National Planning and Infrastructure (MV-MONPI-408612-CW-RFB). [source](https://documents.worldbank.org/curated/en/099021324111531535)  
  **Predicted** If a works line under Request for Bids marked Open - International first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference within 365 days. Window closes 2025-02-12.  
  **Happened** 2024-03-19, 35 days later: World Bank project P163957 (Maldives), ​CONSTRUCTION OF MALE STORMWATER MANAGEMENT SYSTEM. [OP00280265](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00280265)

Signals with no tender (false alarms): 2023-04-27 World Bank project P126579 (Eastern and Southern Africa) (KE-KETRACO-357550-CW-RFB); 2024-03-14 World Bank project P173506 (Congo, Democratic Republic of) (ZR-CEP-O-414374-CW-RFB); 2024-07-18 World Bank project P167798 (Western and Central Africa) (CM-CAMRAIL-438718-CW-RFB).

Corpus: 4,720,359 notices (2,120,847 calls), 2011-03-03 to 2026-11-27; plus lab/corpus_extra/w4df-wb-works-notices.jsonl (16562 tenders). Thresholds: lab/bench.py, top of file.
