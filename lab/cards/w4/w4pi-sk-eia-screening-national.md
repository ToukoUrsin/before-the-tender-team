# PARTIAL: Slovakia: decision from the EIA screening procedure (rozhodnutie zo zisťovacieho konania) for a project of a public buyer, then its works tender for the same named scheme (TED plus national bulletin)

**Idea.** When a Slovak public body (motorway company, railways, road administration, region, city, water company, utility) has the screening decision (rozhodnutie zo zisťovacieho konania) of its project published in the national EIA register, the works tender for the same named scheme follows.
**Rule.** If a Slovak public buyer has the screening decision (rozhodnutie zo zisťovacieho konania) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED or in the national bulletin within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Enviroportál, central information system EIA/SEA (Slovak Environment Agency for the Ministry of the Environment)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))

| | |
|---|---|
| Signals | 489 in the file, 94 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 18%: 17 of 94 (95% interval 12% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 0% (141 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 35.00 (95% interval 2.14 to 573.70) |
| Lead time (signal to tender) | median 492.0 days; middle half 328.0 to 632.0; 94% at least 30 days ahead (n=17) |
| Real tenders in scope | 3700; caught 141 (3.8%); missed 3559 |
| Of those in Viran's dataset | 20 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 161 | 8.1% (13) | 1.8% (67 of 3700) | 0.56 |
| balanced | 730 | 94 | 18% (17) | 3.8% (141 of 3700) | n/a |
| wide | 1095 | 0 | n/a (0) | 5.1% (190 of 3700) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 94 scoreable signals (need 30)
- PASS **hit rate**: 18%, 95% interval 12% to 27% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **beats matched organisations without the signal**: lift 35.00 (95% interval 2.14 to 573.70) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 492.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-24: before 15% (10 of 66), after 25% (7 of 28)

## Leakage
- Signals with any linked tender: 95. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-24: before 15% (10 of 66), after 25% (7 of 28). Holds.

## Organisations
- 175 organisations in the signals, 175 found as buyers in the corpus (25 exact name, 0 by name inside name, 0 by key words, 150 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-04-15: Slovenská správa ciest, I/75 Čebovce rekonštrukcia mosta ev. č. 75-048 (168889). [source](https://www.enviroportal.sk/eia/detail/i-75-cebovce-rekonstrukcia-mosta-ev-c-75-048)  
  **Predicted** If a Slovak public buyer has the screening decision (rozhodnutie zo zisťovacieho konania) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED or in the national bulletin within 730 days. Window closes 2026-04-15.  
  **Happened** 2025-08-20, 492 days later: Slovenská správa ciest, I/75 Čebovce - rekonštrukcia mosta ev.č. 75 - 048. [uvo-1364746](https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1364746)
- **Saw** 2024-06-13: Nitriansky samosprávny kraj, Výstavba budovy Strednej zdravotníckej školy v Nitre (169037). [source](https://www.enviroportal.sk/eia/detail/vystavba-budovy-strednej-zdravotnickej-skoly-v-nitre)  
  **Predicted** If a Slovak public buyer has the screening decision (rozhodnutie zo zisťovacieho konania) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED or in the national bulletin within 730 days. Window closes 2026-06-13.  
  **Happened** 2026-03-20, 645 days later: Nitriansky samosprávny kraj, „Odstránenie havarijného stavu kotolne“ – Stredná zdravotnícka škola, Nové Zámky. [uvo-1393757](https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1393757)
- **Saw** 2024-06-24: Slovenská správa ciest, I/74 Ubľa - most 74-042 (M5960) (169091). [source](https://www.enviroportal.sk/eia/detail/i-74-ubla-most-74-042-m5960-)  
  **Predicted** If a Slovak public buyer has the screening decision (rozhodnutie zo zisťovacieho konania) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED or in the national bulletin within 730 days. Window closes 2026-06-24.  
  **Happened** 2026-03-18, 632 days later: Slovenská správa ciest, Rekonštrukcia mostov na ceste I/74 I/74-042 Ubľa most M5960 a I/74-043 Ubľa most M 7607. [uvo-1393694](https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1393694)
- **Saw** 2024-08-28: MH Invest, s.r.o., „Šurany Industrial Park“ (169238). [source](https://www.enviroportal.sk/eia/detail/-surany-industrial-park-)  
  **Predicted** If a Slovak public buyer has the screening decision (rozhodnutie zo zisťovacieho konania) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED or in the national bulletin within 730 days. Window closes 2026-08-28.  
  **Happened** 2025-07-22, 328 days later: MH Invest, s.r.o., Prenájom a prevádzka zariadenia staveniska v mieste výstavby projektu „Šurany Industrial park - Verejná infraštruktúra“ I.. [ted:479667-2025](https://ted.europa.eu/en/notice/-/detail/479667-2025)
- **Saw** 2024-10-16: Banskobystrický samosprávny kraj, Rekonštrukcia ciest a mostov II/526 Devičie - Senohrad a II/527 Dobrá Niva - Senohrad, I. etapa - úseky v rámci okresu Krupina (169409). [source](https://www.enviroportal.sk/eia/detail/rekonstrukcia-ciest-mostov-ii-526-devicie-senohrad-ii-527-dobra-niva-s-2)  
  **Predicted** If a Slovak public buyer has the screening decision (rozhodnutie zo zisťovacieho konania) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED or in the national bulletin within 730 days. Window closes 2026-10-16.  
  **Happened** 2024-12-04, 49 days later: Banskobystrický samosprávny kraj, Rekonštrukcia ciest a mostov II/526 Devičie – Senohrad a II/527 Dobrá Niva – Senohrad, I. etapa – úseky v rámci okresu Krupina – časť A: cesta II/527. [ted:740993-2024](https://ted.europa.eu/en/notice/-/detail/740993-2024)

Signals with no tender (false alarms): 2024-01-10 Železnice Slovenskej republiky (168509); 2024-04-29 Slovenský vodohospodársky podnik, štátny podnik (168978); 2024-09-11 Slovenská správa ciest (169461).
Tenders with no signal (misses): [ted:824625-2026](https://ted.europa.eu/en/notice/-/detail/824625-2026) 2026-11-27; [ted:826099-2026](https://ted.europa.eu/en/notice/-/detail/826099-2026) 2026-11-27; [ted:826323-2026](https://ted.europa.eu/en/notice/-/detail/826323-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pi-sk-uvo-works.jsonl (4220 tenders). Thresholds: lab/bench.py, top of file.
