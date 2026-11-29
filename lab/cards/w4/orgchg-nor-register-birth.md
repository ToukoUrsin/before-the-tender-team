# PARTIAL: Norway: newly registered public bodies (Enhetsregisteret) -> first call for tenders

**Idea.** When a new public body or publicly owned company appears in the Norwegian business register, its first call for tenders follows within two years.
**Rule.** If a public body or publicly owned company is newly registered in Enhetsregisteret, expect a call for tenders with that organisation as buyer within 730 days of the registration date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Enhetsregisteret open API (Brønnøysund Register Centre), licence NLOD

**Verdict: PARTIAL.** fails: enough signals (21 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.53 (95% interval 0.86 to 2.73) over a baseline of 50%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.97 (95% interval 0.76 to 1.24) over a baseline of 89%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-04-27: before 87% (13 of 15), after 83% (5 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 982 in the file, 21 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 86%: 18 of 21 (95% interval 65% to 95%) |
| Baseline 1: same organisations, random days away from the signal's own window | 50% (organisation level; after the signal: 79%; n=14) |
| Baseline 2: matched organisations without the signal | 89% (231 control organisations) |
| Same organisations, same length of time just before the signal | 42% |
| Lift over random days | 1.53 (95% interval 0.86 to 2.73) |
| Lift over matched organisations | 0.97 (95% interval 0.76 to 1.24) |
| Lead time (signal to tender) | median 109.0 days; middle half 24.8 to 385.0; 67% at least 30 days ahead (n=18) |
| Real tenders in scope | 3555; caught 446 (13%); missed 3109 |
| Of those in Viran's dataset | 136 in scope, 7 caught |

## What to tune: which legal forms we alert on (only municipalities, counties and ministries; plus inter-municipal companies, municipal enterprises and health trusts; or every public-sector unit incl. publicly owned companies)
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["KOMM", "FYLK", "STAT"] | 10 | 100% (10) | 9.2% (328 of 3555) | 1.40 |
| balanced | ["KOMM", "FYLK", "STAT", "IKS", "KF", "FKF", "S\u00c6R", "SF"] | 21 | 86% (18) | 13% (446 of 3555) | 1.53 |
| wide | ["AS/1120", "AS/1520", "AS/6100", "AS/6500", "FKF", "FYLK", "IKS", "KF", "KOMM", "ORGL", "STAT", "S\u00c6R", "other/1520", "other/6100", "other/6500"] | 112 | 75% (84) | 38% (1354 of 3555) | 1.17 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 21 scoreable signals (need 30)
- PASS **hit rate**: 86%, 95% interval 65% to 95% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.53 (95% interval 0.86 to 2.73) over a baseline of 50%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.97 (95% interval 0.76 to 1.24) over a baseline of 89%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 109.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-04-27: before 87% (13 of 15), after 83% (5 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 93. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (11%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-04-27: before 87% (13 of 15), after 83% (5 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 982 organisations in the signals, 130 found as buyers in the corpus (30 exact name, 62 by name inside name, 5 by key words, 33 by national id); 852 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-22: TROMS FYLKESKOMMUNE, New unit registered in Enhetsregisteret: legal form FYLK, institutional sector 6500, industry Generell offentlig administrasjon (930068128). [source](https://data.brreg.no/enhetsregisteret/api/enheter/930068128)  
  **Predicted** If a public body or publicly owned company is newly registered in Enhetsregisteret, expect a call for tenders with that organisation as buyer within 730 days of the registration date. Window closes 2024-10-21.  
  **Happened** 2023-11-22, 396 days later: Nye Troms fylkeskommune, Framework agreement for the procurement of real time columns and monitors.. [ted:710677-2023](https://ted.europa.eu/en/notice/-/detail/710677-2023)
- **Saw** 2022-10-25: FINNMARK FYLKESKOMMUNE, New unit registered in Enhetsregisteret: legal form FYLK, institutional sector 6500, industry Generell offentlig administrasjon (830090282). [source](https://data.brreg.no/enhetsregisteret/api/enheter/830090282)  
  **Predicted** If a public body or publicly owned company is newly registered in Enhetsregisteret, expect a call for tenders with that organisation as buyer within 730 days of the registration date. Window closes 2024-10-24.  
  **Happened** 2022-10-28, 3 days later: TROMS OG FINNMARK FYLKESKOMMUNE, Contest for safety courses for sixth form colleges - Troms og Finnmark County - Department Troms. [ted:599550-2022](https://ted.europa.eu/en/notice/-/detail/599550-2022)
- **Saw** 2023-01-04: AKERSHUS FYLKESKOMMUNE, New unit registered in Enhetsregisteret: legal form FYLK, institutional sector 6500, industry Generell offentlig administrasjon (930580783). [source](https://data.brreg.no/enhetsregisteret/api/enheter/930580783)  
  **Predicted** If a public body or publicly owned company is newly registered in Enhetsregisteret, expect a call for tenders with that organisation as buyer within 730 days of the registration date. Window closes 2025-01-03.  
  **Happened** 2024-01-24, 385 days later: Akershus fylkeskommune, Kontrakt 32-2024-02 Akershus: Forsterkning og asfaltering. [v:doffin:NO:2024-101076](https://doffin.no/en/Notice/Details/2024-101076) (in Viran's dataset)
- **Saw** 2023-10-03: OFA IKS, New unit registered in Enhetsregisteret: legal form IKS, institutional sector 6500, industry Aktiviteter utført av utflukts- og eventarrangører (931832336). [source](https://data.brreg.no/enhetsregisteret/api/enheter/931832336)  
  **Predicted** If a public body or publicly owned company is newly registered in Enhetsregisteret, expect a call for tenders with that organisation as buyer within 730 days of the registration date. Window closes 2025-10-02.  
  **Happened** 2023-10-27, 24 days later: OFA IKS, Framework agreement legal services. [ted:655098-2023](https://ted.europa.eu/en/notice/-/detail/655098-2023)
- **Saw** 2023-11-01: DIGITALISERINGS- OG FORVALTNINGSDEPARTEMENTET (DFD), New unit registered in Enhetsregisteret: legal form STAT, institutional sector 6100, industry Generell offentlig administrasjon (932384469). [source](https://data.brreg.no/enhetsregisteret/api/enheter/932384469)  
  **Predicted** If a public body or publicly owned company is newly registered in Enhetsregisteret, expect a call for tenders with that organisation as buyer within 730 days of the registration date. Window closes 2025-10-31.  
  **Happened** 2024-02-13, 104 days later: Digitaliserings- og forvaltningsdepartementet (DFD), Procurement of process and project management for the implementation of a national public panel.. [ted:90359-2024](https://ted.europa.eu/en/notice/-/detail/90359-2024)

Signals with no tender (false alarms): 2021-06-12 VÅLER KOMMUNESKOGER KF (927150700); 2021-11-23 HEMIT HF (928033821); 2023-08-22 DRAMMEN HAVN FARVANNSFORVALTNING IKS (831713062).
Tenders with no signal (misses): [ted:825965-2026](https://ted.europa.eu/en/notice/-/detail/825965-2026) 2026-11-27; [ted:826440-2026](https://ted.europa.eu/en/notice/-/detail/826440-2026) 2026-11-27; [ted:826837-2026](https://ted.europa.eu/en/notice/-/detail/826837-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
