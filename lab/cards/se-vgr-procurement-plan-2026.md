# PARTIAL: Sweden: Västra Götaland procurement plan 2026-2027, medical, lab and drug rows

**Idea.** A Swedish region lists each device procurement it will start and when; the tender for that device follows.
**Rule.** If the plan lists a medical, lab or drug procurement, expect a TED notice (contract notice or direct-award notice) from the region naming that item within 285 days of the plan.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Västra Götalandsregionen Upphandlingsplan 2026-2027 (PDF in the region's public records archive)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.27 (95% interval 0.93 to 1.73) over a baseline of 48%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.71 (95% interval 1.18 to 2.46) over a baseline of 35%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2026-02-11: before 61% (42 of 69), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 69 in the file, 69 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 61%: 42 of 69 (95% interval 49% to 72%) |
| Baseline 1: same organisations, random days away from the signal's own window | 48% (organisation level; after the signal: 61%; n=69) |
| Baseline 2: matched organisations without the signal | 35% (5 control organisations) |
| Same organisations, same length of time just before the signal | 43% |
| Lift over random days | 1.27 (95% interval 0.93 to 1.73) |
| Lift over matched organisations | 1.71 (95% interval 1.18 to 2.46) |
| Lead time (signal to tender) | median 110.0 days; middle half 27.5 to 182.5; 69% at least 30 days ahead (n=42) |
| Real tenders in scope | 122; caught 72 (59%); missed 50 |
| Of those in Viran's dataset | 13 in scope, 9 caught |

## What to tune: which plan rows count: only rows with a fixed spring start date, or also the later half-year rows
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["spring 2026"] | 35 | 74% (26) | 39% (47 of 122) | 1.46 |
| balanced | ["spring 2026", "autumn 2026 to spring 2027"] | 69 | 61% (42) | 59% (72 of 122) | 1.27 |
| wide | ["spring 2026", "autumn 2026 to spring 2027"] | 69 | 61% (42) | 59% (72 of 122) | 1.27 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 69 scoreable signals (need 30)
- PASS **hit rate**: 61%, 95% interval 49% to 72% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.27 (95% interval 0.93 to 1.73) over a baseline of 48%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.71 (95% interval 1.18 to 2.46) over a baseline of 35%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 110.0 days (need 30)
- FAIL **holds after the cut date**: cut 2026-02-11: before 61% (42 of 69), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 42. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-02-11: before 61% (42 of 69), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-02-11: Västra Götalandsregionen, Pumpar för TPN och Gammaglobulin samt APO morfin | Läkemedel- och läkemedelsnära produkter | planned start 2026-01-05. [source](https://mellanarkiv-offentlig.vgregion.se/alfresco/s/archive/stream/public/v1/source/available/sofia/rs6082-777419440-1224/native/Upphandlingsplan%202026-2027.pdf)  
  **Predicted** If the plan lists a medical, lab or drug procurement, expect a TED notice (contract notice or direct-award notice) from the region naming that item within 285 days of the plan. Window closes 2026-11-23.  
  **Happened** 2026-06-01, 110 days later: Västra Götalandsregionen, Pumpar för TPN och Gammaglobulin samt APO morfin. [ted:373279-2026](https://ted.europa.eu/en/notice/-/detail/373279-2026)
- **Saw** 2026-02-11: Västra Götalandsregionen, Regional anestesi och centrala infarter | Opererande specialiteter | planned start 2026-01-12. [source](https://mellanarkiv-offentlig.vgregion.se/alfresco/s/archive/stream/public/v1/source/available/sofia/rs6082-777419440-1224/native/Upphandlingsplan%202026-2027.pdf)  
  **Predicted** If the plan lists a medical, lab or drug procurement, expect a TED notice (contract notice or direct-award notice) from the region naming that item within 285 days of the plan. Window closes 2026-11-23.  
  **Happened** 2026-03-10, 27 days later: Västra Götalandsregionen, Patientmonitoreringssystem. [ted:164336-2026](https://ted.europa.eu/en/notice/-/detail/164336-2026)
- **Saw** 2026-02-11: Västra Götalandsregionen, Ultraljud för kardiologi | Bild- och funktionsmedicin | planned start 1:a halvåret 2027. [source](https://mellanarkiv-offentlig.vgregion.se/alfresco/s/archive/stream/public/v1/source/available/sofia/rs6082-777419440-1224/native/Upphandlingsplan%202026-2027.pdf)  
  **Predicted** If the plan lists a medical, lab or drug procurement, expect a TED notice (contract notice or direct-award notice) from the region naming that item within 285 days of the plan. Window closes 2026-11-23.  
  **Happened** 2026-07-06, 145 days later: Västra Götalandsregionen, Ultraljud för ob, gyn och uro. [ted:461388-2026](https://ted.europa.eu/en/notice/-/detail/461388-2026)
- **Saw** 2026-02-11: Västra Götalandsregionen, System för immunhematologiska analyser | Laboratoriemedicin | planned start 1:a halvåret 2027. [source](https://mellanarkiv-offentlig.vgregion.se/alfresco/s/archive/stream/public/v1/source/available/sofia/rs6082-777419440-1224/native/Upphandlingsplan%202026-2027.pdf)  
  **Predicted** If the plan lists a medical, lab or drug procurement, expect a TED notice (contract notice or direct-award notice) from the region naming that item within 285 days of the plan. Window closes 2026-11-23.  
  **Happened** 2026-03-06, 23 days later: Västra Götalandsregionen, Behandlingsprediktiv genanalys vid bröstcancer. [ted:157265-2026](https://ted.europa.eu/en/notice/-/detail/157265-2026)
- **Saw** 2026-02-11: Västra Götalandsregionen, Implantatsystem för skelettförankradprotes | Opererande specialiteter | planned start 2026-03-01. [source](https://mellanarkiv-offentlig.vgregion.se/alfresco/s/archive/stream/public/v1/source/available/sofia/rs6082-777419440-1224/native/Upphandlingsplan%202026-2027.pdf)  
  **Predicted** If the plan lists a medical, lab or drug procurement, expect a TED notice (contract notice or direct-award notice) from the region naming that item within 285 days of the plan. Window closes 2026-11-23.  
  **Happened** 2026-10-15, 246 days later: Västra Götalandsregionen, Osseointegration. [v:mercell:SE:781288310](https://app.mercell.com/tender/781288310) (in Viran's dataset)

Signals with no tender (false alarms): 2026-02-11 Västra Götalandsregionen; 2026-02-11 Västra Götalandsregionen; 2026-02-11 Västra Götalandsregionen.
Tenders with no signal (misses): [ted:823523-2026](https://ted.europa.eu/en/notice/-/detail/823523-2026) 2026-11-26; [ted:814555-2026](https://ted.europa.eu/en/notice/-/detail/814555-2026) 2026-11-24; [ted:802759-2026](https://ted.europa.eu/en/notice/-/detail/802759-2026) 2026-11-18.

## Earlier claim
- {"where": "signals/proof/portal-lag-exhaust.md Part 2b; WRITEUP.md section 3 (Swedish region plans 54 to 63%); AUDIT.md section 2", "n_signals": 35, "hit_rate": 0.63, "median_lead_days": 203, "baseline": null, "verdict": "PROVEN", "text": "spring-2026 medical rows: 22 of 35 (63%) got a TED contract notice or direct-award notice after 2026-02-11 within 9.5 months (2 inferred; 71% counting RFIs); medtech median 203 days; hits matched by hand"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
