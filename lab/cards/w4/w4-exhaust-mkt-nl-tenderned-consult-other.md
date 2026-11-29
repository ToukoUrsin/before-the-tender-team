# PARTIAL: Netherlands: market consultations on TenderNed (national notices, 2021 to 2026) (other only)

**Idea.** A Dutch buyer that publishes a market consultation (marktconsultatie) on TenderNed is writing a specification; the contract notice of the same buyer in the same CPV group follows. Before March 2025 these notices were national only and never reached TED.
**Rule.** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TenderNed open publication API, publication type MAC (marktconsultatie); no key

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.39 (95% interval 1.28 to 1.50) over a baseline of 34%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 2516 in the file, 1836 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 47%: 859 of 1836 (95% interval 45% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | 34% (organisation level; after the signal: 47%; n=1836) |
| Baseline 2: matched organisations without the signal | 20% (368 control organisations) |
| Same organisations, same length of time just before the signal | 34% |
| Lift over random days | 1.39 (95% interval 1.28 to 1.50) |
| Lift over matched organisations | 2.34 (95% interval 2.11 to 2.60) |
| Lead time (signal to tender) | median 119.0 days; middle half 60.5 to 186.5; 86% at least 30 days ahead (n=859) |
| Real tenders in scope | 34955; caught 2041 (5.8%); missed 32914 |
| Of those in Viran's dataset | 246 in scope, 17 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2160 | 36% (771) | 3.8% (1329 of 34955) | 1.53 |
| balanced | 365 | 1836 | 47% (859) | 5.8% (2041 of 34955) | 1.39 |
| wide | 540 | 1550 | 51% (791) | 6.6% (2304 of 34955) | 1.30 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1836 scoreable signals (need 30)
- PASS **hit rate**: 47%, 95% interval 45% to 49% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.39 (95% interval 1.28 to 1.50) over a baseline of 34%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.34 (95% interval 2.11 to 2.60) over a baseline of 20%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 119.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-13: before 40% (511 of 1285), after 63% (348 of 551)

## Leakage
- Signals with any linked tender: 1553. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 40 (4.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-12-13: before 40% (511 of 1285), after 63% (348 of 551). Holds.

## Organisations
- 522 organisations in the signals, 517 found as buyers in the corpus (516 exact name, 1 by name inside name, 0 by key words, 0 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-06-28: Stichting Carmelcollege, Inhuur Personeel | CPV 79620000 (TN-474533). [source](https://www.tenderned.nl/aankondigingen/overzicht/341492)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2025-06-28.  
  **Happened** 2024-10-25, 119 days later: Stichting Carmelcollege, Inhuur Personeel. [ted:650187-2024](https://ted.europa.eu/en/notice/-/detail/650187-2024)
- **Saw** 2025-02-26: Staatsbosbeheer, Houtoogstwerkzaamheden | CPV 77200000 77211300 77211400 (TN-513755). [source](https://www.tenderned.nl/aankondigingen/overzicht/369076)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2026-02-26.  
  **Happened** 2025-11-25, 272 days later: Staatsbosbeheer, Houtoogstwerkzaamheden. [ted:780941-2025](https://ted.europa.eu/en/notice/-/detail/780941-2025)
- **Saw** 2025-09-15: SRO Servicecentrum B.V., EOA Verf en verfbenodigdheden | CPV 44800000 39224210 (TN-546330). [source](https://www.tenderned.nl/aankondigingen/overzicht/392671)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2026-09-15.  
  **Happened** 2025-11-14, 60 days later: SRO Servicecentrum B.V., Verf en verfbenodigdheden. [ted:755071-2025](https://ted.europa.eu/en/notice/-/detail/755071-2025)
- **Saw** 2025-10-14: Rijkswaterstaat Corporate Dienst, Talentontwikkeling en Duurzame inzetbaarheid | CPV 79634000 (TN-551771). [source](https://www.tenderned.nl/aankondigingen/overzicht/396959)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2026-10-14.  
  **Happened** 2025-10-31, 17 days later: Rijkswaterstaat Corporate Dienst, Talent Sourcing. [ted:722082-2025](https://ted.europa.eu/en/notice/-/detail/722082-2025)
- **Saw** 2025-10-16: UWV, Productie Scanapparatuur | CPV 30000000 (TN-552181). [source](https://www.tenderned.nl/aankondigingen/overzicht/397350)  
  **Predicted** If a Dutch buyer publishes a market consultation on TenderNed, expect a contract notice from the same buyer with the same first three CPV digits (on TenderNed or TED) within 365 days. Window closes 2026-10-16.  
  **Happened** 2026-04-20, 186 days later: UWV, Scanapparatuur en aanverwante diensten. [ted:265783-2026](https://ted.europa.eu/en/notice/-/detail/265783-2026)

Signals with no tender (false alarms): 2021-01-07 Fontys Hogescholen (TN-295893); 2022-09-01 Ministerie van Economische Zaken en Klimaat, Rijksdienst voor Ondernemend Nederland (RVO) (TN-374965); 2024-04-15 Inkoop Uitvoeringscentrum Dienst Justitiële Inrichtingen (IUC DJI) (TN-462037).
Tenders with no signal (misses): [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27; [ted:824681-2026](https://ted.europa.eu/en/notice/-/detail/824681-2026) 2026-11-27; [ted:824699-2026](https://ted.europa.eu/en/notice/-/detail/824699-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-07 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-nl-tenderned.jsonl (3955 tenders). Thresholds: lab/bench.py, top of file.
