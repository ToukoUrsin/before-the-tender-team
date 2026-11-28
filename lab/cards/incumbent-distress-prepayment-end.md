# PARTIAL: Finland: the incumbent supplier is removed from the prepayment register

**Idea.** A supplier dropped from the tax prepayment register is in trouble; the buyer will soon need a replacement.
**Rule.** If a winner of a Finnish buyer's contract is removed from the prepayment register (and is not yet bankrupt), expect a competition or direct-award notice from the same buyer in the same CPV group (3 digits) within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Finnish Trade Register / YTJ open data (PRH), company situations and register entries, joined to winners of Finnish TED award notices by business ID

**Verdict: PARTIAL.** fails: enough signals (5 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.26 (95% interval 0.56 to 2.84) over a baseline of 61%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 2.65 (95% interval 0.68 to 10.25) over a baseline of 24%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2026-03-14: before 80% (4 of 5), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 73 in the file, 5 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 80%: 4 of 5 (95% interval 38% to 96%) |
| Baseline 1: same organisations, random days away from the signal's own window | 61% (organisation level; after the signal: 80%; n=5) |
| Baseline 2: matched organisations without the signal | 24% (102 control organisations) |
| Same organisations, same length of time just before the signal | 40% |
| Lift over random days | 1.26 (95% interval 0.56 to 2.84) |
| Lift over matched organisations | 2.65 (95% interval 0.68 to 10.25) |
| Lead time (signal to tender) | median 36.0 days; middle half 26.0 to 58.0; 50% at least 30 days ahead (n=4) |
| Real tenders in scope | 6220; caught 28 (0.4%); missed 6192 |
| Of those in Viran's dataset | 456 in scope, 2 caught |

## What to tune: how exposed the buyer is (number of winners on the contract)
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["sole winner"] | 1 | 100% (1) | 0.2% (10 of 6220) | 2.68 |
| balanced | ["sole winner", "2-3 winners"] | 5 | 80% (4) | 0.4% (28 of 6220) | 1.26 |
| wide | ["sole winner", "2-3 winners", "4+ winners"] | 37 | 62% (23) | 5.3% (329 of 6220) | 1.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 5 scoreable signals (need 30)
- PASS **hit rate**: 80%, 95% interval 38% to 96% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.26 (95% interval 0.56 to 2.84) over a baseline of 61%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 2.65 (95% interval 0.68 to 10.25) over a baseline of 24%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 73 of 73 dates are estimates; scored 3 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 36.0 days (need 30)
- FAIL **holds after the cut date**: cut 2026-03-14: before 80% (4 of 5), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 30. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 73. Signals that are themselves tender-portal notices: 73.

## Out of time
- cut 2026-03-14: before 80% (4 of 5), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 41 organisations in the signals, 41 found as buyers in the corpus (22 exact name, 0 by name inside name, 0 by key words, 19 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-10-03: Sansia Oy, Register entry PREPAY_END for a winner (business ID 1077059-4) of the contract awarded in TED 616538-2025 (2025-09-22, 3 winners): Koululaiskuljetukset ja kaupungin yleinen joukkoliikenne sekä palveluliikenne, Kiuruveden kaupunki (616538-2025). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=1077059-4)  
  **Predicted** If a winner of a Finnish buyer's contract is removed from the prepayment register (and is not yet bankrupt), expect a competition or direct-award notice from the same buyer in the same CPV group (3 digits) within 180 days. Window closes 2026-04-01.  
  **Happened** 2025-10-29, 26 days later: Sansia Oy, Karttulan Kissakuusen koulun, Pihkainmäen, Kurkimäen ja  Von Wrightin koulujen koulukuljetukset, Kuopion kaupunki. [ted:715367-2025](https://ted.europa.eu/en/notice/-/detail/715367-2025)
- **Saw** 2025-10-03: Sansia Oy, Register entry PREPAY_END for a winner (business ID 1077059-4) of the contract awarded in TED 124188-2025 (2025-02-25, 3 winners): Henkilöstön virkamatkat, Pohjois-Savon hyvinvointialue (124188-2025). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=1077059-4)  
  **Predicted** If a winner of a Finnish buyer's contract is removed from the prepayment register (and is not yet bankrupt), expect a competition or direct-award notice from the same buyer in the same CPV group (3 digits) within 180 days. Window closes 2026-04-01.  
  **Happened** 2025-10-29, 26 days later: Sansia Oy, Karttulan Kissakuusen koulun, Pihkainmäen, Kurkimäen ja  Von Wrightin koulujen koulukuljetukset, Kuopion kaupunki. [ted:715367-2025](https://ted.europa.eu/en/notice/-/detail/715367-2025)
- **Saw** 2026-03-14: Tuomi Logistiikka Oy, Register entry PREPAY_END for a winner (business ID 2502507-9) of the contract awarded in TED 760018-2024 (2024-12-12, 2 winners): Tuomi Logistiikan ohjaamat tavarakuljetukset Kanta-Hämeessä (760018-2024). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=2502507-9)  
  **Predicted** If a winner of a Finnish buyer's contract is removed from the prepayment register (and is not yet bankrupt), expect a competition or direct-award notice from the same buyer in the same CPV group (3 digits) within 180 days. Window closes 2026-09-10.  
  **Happened** 2026-04-29, 46 days later: Tuomi Logistiikka Oy, Tuomi Logistiikan ohjaamat tavarakuljetukset Kanta-Hämeessä. [ted:293990-2026](https://ted.europa.eu/en/notice/-/detail/293990-2026) (in Viran's dataset)
- **Saw** 2026-03-14: Kulttuurin ja vapaa-ajan toimiala, Register entry PREPAY_END for a winner (business ID 2502507-9) of the contract awarded in TED 747480-2024 (2024-12-06, 1 winners): Jälki-ilmoitus: Siivouspalveluiden hankinta Kontulan ja Myllypuron kirjastoon 1.1.2025 alkaen (747480-2024). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=2502507-9)  
  **Predicted** If a winner of a Finnish buyer's contract is removed from the prepayment register (and is not yet bankrupt), expect a competition or direct-award notice from the same buyer in the same CPV group (3 digits) within 180 days. Window closes 2026-09-10.  
  **Happened** 2026-06-16, 94 days later: Kulttuurin ja vapaa-ajan toimiala, Helsingin kaupunki, Keskustakirjasto Oodin siivouspalvelut vuosille 2027-2028 (optiokausi 2029-2030). [ted:412708-2026](https://ted.europa.eu/en/notice/-/detail/412708-2026)

Signals with no tender (false alarms): 2026-03-14 Kempeleen kunta (66315-2024).
Tenders with no signal (misses): [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:825617-2026](https://ted.europa.eu/en/notice/-/detail/825617-2026) 2026-11-27; [ted:825621-2026](https://ted.europa.eu/en/notice/-/detail/825621-2026) 2026-11-27.

## Earlier claim
- {"where": "incumbent-distress.md backtest", "n_signals": 41, "hit_rate": 0.63, "median_lead_days": null, "baseline": 0.74, "verdict": "PARTIAL", "text": "prepayment register end only: 63% vs 74% placebo (n=41); title match 27% vs 37%. No lift."}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
