# PARTIAL: Slovakia: first notice of an EIA procedure (intent "zámer", or notice of a change "oznámenie o zmene navrhovanej činnosti") for a project of a public buyer, then its works tender for the same named scheme (TED plus national bulletin)

**Idea.** When a Slovak public body (motorway company, railways, road administration, region, city, water company, utility) has the first notice (zámer or oznámenie o zmene) of its project published in the national EIA register, the works tender for the same named scheme follows.
**Rule.** If a Slovak public buyer has the first notice (zámer or oznámenie o zmene) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED or in the national bulletin within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Enviroportál, central information system EIA/SEA (Slovak Environment Agency for the Ministry of the Environment)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))

| | |
|---|---|
| Signals | 539 in the file, 93 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 18 of 93 (95% interval 13% to 29%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 0% (141 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 37.00 (95% interval 2.26 to 605.10) |
| Lead time (signal to tender) | median 459.5 days; middle half 364.2 to 624.5; 94% at least 30 days ahead (n=18) |
| Real tenders in scope | 3775; caught 127 (3.4%); missed 3648 |
| Of those in Viran's dataset | 20 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 156 | 5.1% (8) | 1.3% (49 of 3775) | 0.29 |
| balanced | 730 | 93 | 19% (18) | 3.4% (127 of 3775) | n/a |
| wide | 1095 | 0 | n/a (0) | 4.6% (175 of 3775) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 93 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 13% to 29% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **beats matched organisations without the signal**: lift 37.00 (95% interval 2.26 to 605.10) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 459.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-08-15: before 17% (11 of 66), after 26% (7 of 27)

## Leakage
- Signals with any linked tender: 94. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-08-15: before 17% (11 of 66), after 26% (7 of 27). Holds.

## Organisations
- 180 organisations in the signals, 180 found as buyers in the corpus (27 exact name, 0 by name inside name, 0 by key words, 153 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-04: Slovenská správa ciest, I/77 - 019 Lacková most (168706). [source](https://www.enviroportal.sk/eia/detail/i-77-019-lackova-most)  
  **Predicted** If a Slovak public buyer has the first notice (zámer or oznámenie o zmene) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED or in the national bulletin within 730 days. Window closes 2026-01-03.  
  **Happened** 2025-09-12, 617 days later: Slovenská správa ciest, I/77–019 Lacková most M 7428. [uvo-1367547](https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1367547)
- **Saw** 2024-07-22: Banskobystrický samosprávny kraj, Most cez rieku Rimava v obci Jesenské, IDM M2219, evid. č. 571-032 (169423). [source](https://www.enviroportal.sk/eia/detail/most-cez-rieku-rimava-v-obci-jesenske-idm-m2219-evid-c-571-032)  
  **Predicted** If a Slovak public buyer has the first notice (zámer or oznámenie o zmene) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED or in the national bulletin within 730 days. Window closes 2026-07-22.  
  **Happened** 2026-05-15, 662 days later: Banskobystrický samosprávny kraj, Rekonštrukcia cesty a mostov II/571 hr. okresov LC/RS – Pavlovce (križovatka s cestou II/531); kumulatívne staničenie km 12,008 – 31,900; I. etapa – (I. úsek) a Most cez rieku Rimava v obci Jesenské, IDM M2219-571-032. [uvo-1400703](https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1400703)
- **Saw** 2024-07-26: Banskobystrický samosprávny kraj, Rekonštrukcia ciest a mostov II/526 Devičie - Senohrad a II/527 Dobrá Niva - Senohrad, I. etapa - úseky v rámci okresu Krupina (169409). [source](https://www.enviroportal.sk/eia/detail/rekonstrukcia-ciest-mostov-ii-526-devicie-senohrad-ii-527-dobra-niva-s-2)  
  **Predicted** If a Slovak public buyer has the first notice (zámer or oznámenie o zmene) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED or in the national bulletin within 730 days. Window closes 2026-07-26.  
  **Happened** 2024-12-04, 131 days later: Banskobystrický samosprávny kraj, Rekonštrukcia ciest a mostov II/526 Devičie – Senohrad a II/527 Dobrá Niva – Senohrad, I. etapa – úseky v rámci okresu Krupina – časť A: cesta II/527. [ted:740993-2024](https://ted.europa.eu/en/notice/-/detail/740993-2024)
- **Saw** 2024-09-11: Slovenská správa ciest, I/68 - 019 Plaveč most M4413 (169564). [source](https://www.enviroportal.sk/eia/detail/i-68-019-plavec-most-m4413)  
  **Predicted** If a Slovak public buyer has the first notice (zámer or oznámenie o zmene) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED or in the national bulletin within 730 days. Window closes 2026-09-11.  
  **Happened** 2025-09-04, 358 days later: Slovenská správa ciest, I/68 – 019 Plaveč most M4413. [uvo-1366216](https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1366216)
- **Saw** 2024-09-12: Slovenská správa ciest, I/66-075 Tatranská Kotlina most M2480 (169567). [source](https://www.enviroportal.sk/eia/detail/i-66-075-tatranska-kotlina-most-m2480)  
  **Predicted** If a Slovak public buyer has the first notice (zámer or oznámenie o zmene) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED or in the national bulletin within 730 days. Window closes 2026-09-12.  
  **Happened** 2025-11-07, 421 days later: Slovenská správa ciest, I/66-075 Tatranská Kotlina most M2480. [uvo-1374484](https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1374484)

Signals with no tender (false alarms): 2024-01-02 Východoslovenská distribučná, a. s. (168695); 2024-05-13 Lesy Slovenskej republiky, štátny podnik (169149); 2024-08-02 Banskobystrický samosprávny kraj (169458).
Tenders with no signal (misses): [ted:824625-2026](https://ted.europa.eu/en/notice/-/detail/824625-2026) 2026-11-27; [ted:826099-2026](https://ted.europa.eu/en/notice/-/detail/826099-2026) 2026-11-27; [ted:826323-2026](https://ted.europa.eu/en/notice/-/detail/826323-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pi-sk-uvo-works.jsonl (4220 tenders). Thresholds: lab/bench.py, top of file.
