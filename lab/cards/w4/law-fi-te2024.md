# PARTIAL: Finland: employment services move to 45 municipal employment areas on 1 Jan 2025 (Act 380/2023)

**Idea.** The ministry's list names the municipality that leads each of the 45 employment areas; each must buy coaching, labour-market training, assessments and client systems around the transfer date, so call them before the tender.
**Rule.** If a municipality is named as lead of an employment area, expect its call for employment services (coaching, labour-market or integration training, work-ability assessments, client systems for the employment area) within 771 days, i.e. by 12 months after the 1 Jan 2025 transfer.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Ministry of Economic Affairs and Employment (TEM): summary of the forming employment areas, 22 Nov 2023; Government press release 22 Feb 2024

**Verdict: PARTIAL.** fails: beats matched organisations without the signal (lift 0.92 (95% interval 0.73 to 1.16) over a baseline of 80%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-11-22: before 77% (33 of 43), after 0% (0 of 2); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 45 in the file, 45 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 73%: 33 of 45 (95% interval 59% to 84%) |
| Baseline 1: same organisations, random days away from the signal's own window | 26% (organisation level; after the signal: 73%; n=45) |
| Baseline 2: matched organisations without the signal | 80% (25 control organisations) |
| Same organisations, same length of time just before the signal | 27% |
| Lift over random days | 2.75 (95% interval 1.65 to 4.60) |
| Lift over matched organisations | 0.92 (95% interval 0.73 to 1.16) |
| Lead time (signal to tender) | median 357.0 days; middle half 229.0 to 432.0; 94% at least 30 days ahead (n=33) |
| Real tenders in scope | 213; caught 139 (65%); missed 74 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the list we wait: to the deadline (1 Jan 2025), deadline + 12 months, or to today
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 406 | 45 | 53% (24) | 30% (63 of 213) | 1.80 |
| balanced | 771 | 45 | 73% (33) | 65% (139 of 213) | 2.75 |
| wide | 1100 | 43 | 79% (34) | 100% (213 of 213) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 45 scoreable signals (need 30)
- PASS **hit rate**: 73%, 95% interval 59% to 84% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.75 (95% interval 1.65 to 4.60) over a baseline of 26%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.92 (95% interval 0.73 to 1.16) over a baseline of 80%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 357.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-11-22: before 77% (33 of 43), after 0% (0 of 2); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 34. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-11-22: before 77% (33 of 43), after 0% (0 of 2); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 45 organisations in the signals, 45 found as buyers in the corpus (35 exact name, 0 by name inside name, 0 by key words, 10 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-11-22: Seinäjoen kaupunki, Lead body of employment area 'Seinäjoki-Isokyrö-Ilmajoki': must organise public employment services (coaching, labour-market training, expert assessments, client systems) from 1 Jan 2025 (Act 380/2023). [source](https://tem.fi/documents/1410877/187397111/Yhteenveto_+Ty%C3%B6llisyysalueiden+muodostaminen_22.11.2023_.pdf/540b6803-d539-26cd-e0ee-92eafbd62269/Yhteenveto_+Ty%C3%B6llisyysalueiden+muodostaminen_22.11.2023_.pdf?t=1700638868740)  
  **Predicted** If a municipality is named as lead of an employment area, expect its call for employment services (coaching, labour-market or integration training, work-ability assessments, client systems for the employment area) within 771 days, i.e. by 12 months after the 1 Jan 2025 transfer. Window closes 2026-01-01.  
  **Happened** 2024-11-13, 357 days later: Seinäjoen kaupunki, Aikuisten maahanmuuttajien kotoutumiskoulutus TyöLakeuden työllisyysalueella vuosina 2025-2026. [ted:691649-2024](https://ted.europa.eu/en/notice/-/detail/691649-2024)
- **Saw** 2023-11-22: Hollolan kunta, Lead body of employment area 'Päijät-Häme': must organise public employment services (coaching, labour-market training, expert assessments, client systems) from 1 Jan 2025 (Act 380/2023). [source](https://tem.fi/documents/1410877/187397111/Yhteenveto_+Ty%C3%B6llisyysalueiden+muodostaminen_22.11.2023_.pdf/540b6803-d539-26cd-e0ee-92eafbd62269/Yhteenveto_+Ty%C3%B6llisyysalueiden+muodostaminen_22.11.2023_.pdf?t=1700638868740)  
  **Predicted** If a municipality is named as lead of an employment area, expect its call for employment services (coaching, labour-market or integration training, work-ability assessments, client systems for the employment area) within 771 days, i.e. by 12 months after the 1 Jan 2025 transfer. Window closes 2026-01-01.  
  **Happened** 2024-07-08, 229 days later: Lahden kaupunki, Maahanmuuttajien kotoutumiskoulutus (nonstop) puitejärjestely. [ted:405708-2024](https://ted.europa.eu/en/notice/-/detail/405708-2024)
- **Saw** 2023-11-22: Tampereen kaupunki, Lead body of employment area 'Tampereen seutu': must organise public employment services (coaching, labour-market training, expert assessments, client systems) from 1 Jan 2025 (Act 380/2023). [source](https://tem.fi/documents/1410877/187397111/Yhteenveto_+Ty%C3%B6llisyysalueiden+muodostaminen_22.11.2023_.pdf/540b6803-d539-26cd-e0ee-92eafbd62269/Yhteenveto_+Ty%C3%B6llisyysalueiden+muodostaminen_22.11.2023_.pdf?t=1700638868740)  
  **Predicted** If a municipality is named as lead of an employment area, expect its call for employment services (coaching, labour-market or integration training, work-ability assessments, client systems for the employment area) within 771 days, i.e. by 12 months after the 1 Jan 2025 transfer. Window closes 2026-01-01.  
  **Happened** 2025-01-27, 432 days later: Tampereen kaupunki, Ajanvarausjärjestelmä ja siihen liittyvät palvelut. [ted:55584-2025](https://ted.europa.eu/en/notice/-/detail/55584-2025)
- **Saw** 2023-11-22: Järvenpään kaupunki, Lead body of employment area 'Keski-Uusimaa': must organise public employment services (coaching, labour-market training, expert assessments, client systems) from 1 Jan 2025 (Act 380/2023). [source](https://tem.fi/documents/1410877/187397111/Yhteenveto_+Ty%C3%B6llisyysalueiden+muodostaminen_22.11.2023_.pdf/540b6803-d539-26cd-e0ee-92eafbd62269/Yhteenveto_+Ty%C3%B6llisyysalueiden+muodostaminen_22.11.2023_.pdf?t=1700638868740)  
  **Predicted** If a municipality is named as lead of an employment area, expect its call for employment services (coaching, labour-market or integration training, work-ability assessments, client systems for the employment area) within 771 days, i.e. by 12 months after the 1 Jan 2025 transfer. Window closes 2026-01-01.  
  **Happened** 2024-06-14, 205 days later: Järvenpään kaupunki, Keski-Uudenmaan Työllisyyspalvelut: Aikuisten maahanmuuttajien kotoutumiskoulutukset. [hilma-first:p8246-11055](https://www.hankintailmoitukset.fi/fi/public/procedure/8246/enotice/11055/)
- **Saw** 2023-11-22: Kuntayhtymä Kymppi, Lead body of employment area 'Kymppi': must organise public employment services (coaching, labour-market training, expert assessments, client systems) from 1 Jan 2025 (Act 380/2023). [source](https://tem.fi/documents/1410877/187397111/Yhteenveto_+Ty%C3%B6llisyysalueiden+muodostaminen_22.11.2023_.pdf/540b6803-d539-26cd-e0ee-92eafbd62269/Yhteenveto_+Ty%C3%B6llisyysalueiden+muodostaminen_22.11.2023_.pdf?t=1700638868740)  
  **Predicted** If a municipality is named as lead of an employment area, expect its call for employment services (coaching, labour-market or integration training, work-ability assessments, client systems for the employment area) within 771 days, i.e. by 12 months after the 1 Jan 2025 transfer. Window closes 2026-01-01.  
  **Happened** 2025-06-20, 576 days later: Kuntayhtymä Kymppi, Kone- ja tuotantotekniikan- ja kuljetusalan työvoimakoulutukset. [ted:401370-2025](https://ted.europa.eu/en/notice/-/detail/401370-2025)

Signals with no tender (false alarms): 2023-11-22 Jämsän kaupunki; 2023-11-22 Sastamalan kaupunki; 2023-11-22 Salon kaupunki.
Tenders with no signal (misses): [hilma:2026-062246](https://www.hankintailmoitukset.fi/fi/public/procedure/40344/enotice/62246/) 2026-11-17; [ted:757648-2026](https://ted.europa.eu/en/notice/-/detail/757648-2026) 2026-11-02; [ted:753150-2026](https://ted.europa.eu/en/notice/-/detail/753150-2026) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/w4-law-deadlines-fi-hilma-calls-2021-firstpub.jsonl (69898 tenders). Thresholds: lab/bench.py, top of file.
