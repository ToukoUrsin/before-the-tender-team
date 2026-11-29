# PARTIAL: Slovakia: first notice of an EIA procedure (intent "zámer", or notice of a change "oznámenie o zmene navrhovanej činnosti") for a project of a public buyer, then its works tender for the same named scheme

**Idea.** When a Slovak public body (motorway company, railways, road administration, region, city, water company, utility) has the first notice (zámer or oznámenie o zmene) of its project published in the national EIA register, the works tender for the same named scheme follows.
**Rule.** If a Slovak public buyer has the first notice (zámer or oznámenie o zmene) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Enviroportál, central information system EIA/SEA (Slovak Environment Agency for the Ministry of the Environment)

**Verdict: PARTIAL.** fails: hit rate (11%, 95% interval 8.1% to 14% (lower end must reach 10%)); fails: holds after the cut date (cut 2023-09-13: before 13% (38 of 292), after 5.6% (7 of 126))

| | |
|---|---|
| Signals | 539 in the file, 418 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 45 of 418 (95% interval 8.1% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.0% (organisation level; after the signal: 11%; n=356) |
| Baseline 2: matched organisations without the signal | 0% (96 control organisations) |
| Same organisations, same length of time just before the signal | 3.7% |
| Lift over random days | 2.17 (95% interval 1.27 to 3.70) |
| Lift over matched organisations | 91.00 (95% interval 5.62 to 1472.35) |
| Lead time (signal to tender) | median 375.0 days; middle half 233.0 to 487.0; 100% at least 30 days ahead (n=45) |
| Real tenders in scope | 2633; caught 108 (4.1%); missed 2525 |
| Of those in Viran's dataset | 20 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 481 | 5.2% (25) | 1.8% (47 of 2633) | 1.81 |
| balanced | 730 | 418 | 11% (45) | 4.1% (108 of 2633) | 2.17 |
| wide | 1095 | 319 | 13% (43) | 5.5% (146 of 2633) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 418 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 8.1% to 14% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.17 (95% interval 1.27 to 3.70) over a baseline of 5.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 91.00 (95% interval 5.62 to 1472.35) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 375.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-09-13: before 13% (38 of 292), after 5.6% (7 of 126)

## Leakage
- Signals with any linked tender: 69. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-09-13: before 13% (38 of 292), after 5.6% (7 of 126). Does not hold.

## Organisations
- 180 organisations in the signals, 180 found as buyers in the corpus (27 exact name, 0 by name inside name, 0 by key words, 153 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-22: Železnice Slovenskej republiky, „ŽSR, ŽST Dvory nad Žitavou rekonštrukcia výhybiek č. 14, 15, 16, 17, 18, 19, 20“ - Oznámenie o zmene navrhovanej činnosti (164671). [source](https://www.enviroportal.sk/eia/detail/-zsr-zst-dvory-nad-zitavou-rekonstrukcia-vyhybiek-c-14-15-16-17-18-19-)  
  **Predicted** If a Slovak public buyer has the first notice (zámer or oznámenie o zmene) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2023-02-22.  
  **Happened** 2021-10-13, 233 days later: Železnice Slovenskej republiky, ŽSR, ŽST Dvory nad Žitavou,  rekonštrukcia výhybiek č. 14, 15, 16, 17, 18, 19, 20. [ted:520330-2021](https://ted.europa.eu/en/notice/-/detail/520330-2021)
- **Saw** 2021-08-16: Dopravný podnik Bratislava, akciová spoločnosť, MODERNIZÁCIA ÚDRŽBOVEJ ZÁKLADNE - 3. ETAPA VOZOVŇA KRASŇANY (165702). [source](https://www.enviroportal.sk/eia/detail/modernizacia-udrzbovej-zakladne-3-etapa-vozovna-krasnany)  
  **Predicted** If a Slovak public buyer has the first notice (zámer or oznámenie o zmene) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2023-08-16.  
  **Happened** 2022-12-16, 487 days later: Dopravný podnik Bratislava, akciová spoločnosť, Modernizácia údržbovej základne - 3. etapa, vozovňa Krasňany - stavebné práce. [ted:697826-2022](https://ted.europa.eu/en/notice/-/detail/697826-2022)
- **Saw** 2023-03-20: Železnice Slovenskej republiky, Čierna nad Tisou, rekonštrukcia ČOV (167700). [source](https://www.enviroportal.sk/eia/detail/cierna-nad-tisou-rekonstrukcia-cov)  
  **Predicted** If a Slovak public buyer has the first notice (zámer or oznámenie o zmene) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2025-03-19.  
  **Happened** 2024-03-29, 375 days later: Železnice Slovenskej republiky, „Veľký Horeš - Streda nad Bodrogom, RK koľ. č. 1,2“. [ted:191508-2024](https://ted.europa.eu/en/notice/-/detail/191508-2024)
- **Saw** 2023-08-03: MH Teplárenský holding, a.s., Využitie geotermálnej energie v Košickej kotline (168204). [source](https://www.enviroportal.sk/eia/detail/vyuzitie-geotermalnej-energie-v-kosickej-kotline)  
  **Predicted** If a Slovak public buyer has the first notice (zámer or oznámenie o zmene) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2025-08-02.  
  **Happened** 2025-05-13, 649 days later: MH Teplárenský holding, a.s., Využitie geotermálnej energie v Košickej kotline. [ted:302901-2025](https://ted.europa.eu/en/notice/-/detail/302901-2025)
- **Saw** 2024-07-26: Banskobystrický samosprávny kraj, Rekonštrukcia ciest a mostov II/526 Devičie - Senohrad a II/527 Dobrá Niva - Senohrad, I. etapa - úseky v rámci okresu Krupina (169409). [source](https://www.enviroportal.sk/eia/detail/rekonstrukcia-ciest-mostov-ii-526-devicie-senohrad-ii-527-dobra-niva-s-2)  
  **Predicted** If a Slovak public buyer has the first notice (zámer or oznámenie o zmene) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2026-07-26.  
  **Happened** 2024-12-04, 131 days later: Banskobystrický samosprávny kraj, Rekonštrukcia ciest a mostov II/526 Devičie – Senohrad a II/527 Dobrá Niva – Senohrad, I. etapa – úseky v rámci okresu Krupina – časť A: cesta II/527. [ted:740993-2024](https://ted.europa.eu/en/notice/-/detail/740993-2024)

Signals with no tender (false alarms): 2021-01-07 Slovenská správa ciest (163692); 2022-03-24 Mesto Krásno nad Kysucou (166476); 2023-08-21 Správa a údržba ciest Prešovského samosprávneho kraja (168261).
Tenders with no signal (misses): [ted:824625-2026](https://ted.europa.eu/en/notice/-/detail/824625-2026) 2026-11-27; [ted:826099-2026](https://ted.europa.eu/en/notice/-/detail/826099-2026) 2026-11-27; [ted:826323-2026](https://ted.europa.eu/en/notice/-/detail/826323-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
