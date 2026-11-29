# PARTIAL: Finland: the grid company starts an impact assessment for a power line

**Idea.** The assessment names the line years before the grid company signs the design and construction contracts; there is no open call, only an award notice.
**Rule.** If the Finnish grid company opens an environmental impact assessment for a power line, expect a design or construction notice (call or award; CPV 45, 71, 65) naming an end point of the line within 1825 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** ymparisto.fi register of environmental impact assessments (YVA)

**Verdict: PARTIAL.** fails: enough signals (4 scoreable signals (need 30)); fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: beats matched organisations without the signal (lift 7.00 (95% interval 0.47 to 103.28) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2022-05-05: before 67% (2 of 3), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 23 in the file, 4 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 75%: 3 of 4 (95% interval 30% to 95%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 7.00 (95% interval 0.47 to 103.28) |
| Lead time (signal to tender) | median 372.0 days; middle half 244.5 to 375.0; 100% at least 30 days ahead (n=3) |
| Real tenders in scope | 215; caught 27 (13%); missed 188 |
| Of those in Viran's dataset | 4 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 9 | 78% (7) | 8.4% (18 of 215) | 1.25 |
| balanced | 1460 | 4 | 75% (3) | 13% (27 of 215) | n/a |
| wide | 1825 | 1 | 100% (1) | 13% (29 of 215) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 4 scoreable signals (need 30)
- PASS **hit rate**: 75%, 95% interval 30% to 95% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- FAIL **beats matched organisations without the signal**: lift 7.00 (95% interval 0.47 to 103.28) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 372.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-05-05: before 67% (2 of 3), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 15. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-05-05: before 67% (2 of 3), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-08: Fingrid Oyj, Jylkkä (Kalajoki) - Alajärvi 2x400+110 kilovoltin voimajohtohanke (JYLKKA-KALAJOKI-ALAJARVI-2X400110-KILOVOLTIN-VOIMAJOHTOHANKE). [source](https://www.ymparisto.fi/fi/osallistu-ja-vaikuta/ymparistovaikutusten-arviointi/jylkka-kalajoki-alajarvi-2x400110-kilovoltin-voimajohtohanke)  
  **Predicted** If the Finnish grid company opens an environmental impact assessment for a power line, expect a design or construction notice (call or award; CPV 45, 71, 65) naming an end point of the line within 1825 days. Window closes 2025-12-07.  
  **Happened** 2022-04-04, 117 days later: Fingrid Oyj, Synchronous condenser station to Jylkkä 400/110 kV substation. [ted:175539-2022](https://ted.europa.eu/en/notice/-/detail/175539-2022)
- **Saw** 2022-05-05: Fingrid Oyj, Fingrid Oyj, Alajärvi-Hikiä 400+110 kilovoltin voimajohtohanke YVA (FINGRID-OYJ-ALAJARVI-HIKIA-400110-KILOVOLTIN-VOIMAJOHTOHANKE). [source](https://www.ymparisto.fi/fi/osallistu-ja-vaikuta/ymparistovaikutusten-arviointi/fingrid-oyj-alajarvi-hikia-400110-kilovoltin-voimajohtohanke-yva)  
  **Predicted** If the Finnish grid company opens an environmental impact assessment for a power line, expect a design or construction notice (call or award; CPV 45, 71, 65) naming an end point of the line within 1825 days. Window closes 2026-05-04.  
  **Happened** 2023-05-12, 372 days later: Fingrid Oyj, FG115 20 KV KONDENSAATTORIN LISÄÄMINEN HI AJ TO. [ted:283601-2023](https://ted.europa.eu/en/notice/-/detail/283601-2023)
- **Saw** 2022-11-04: Fingrid Oyj, Kristiinankaupunki-Nokia 400 + 110 kilovoltin voimajohtohanke (KRISTIINANKAUPUNKI-NOKIA-400-110-KILOVOLTIN-VOIMAJOHTOHANKE). [source](https://www.ymparisto.fi/fi/osallistu-ja-vaikuta/ymparistovaikutusten-arviointi/kristiinankaupunki-nokia-400-110-kilovoltin-voimajohtohanke)  
  **Predicted** If the Finnish grid company opens an environmental impact assessment for a power line, expect a design or construction notice (call or award; CPV 45, 71, 65) naming an end point of the line within 1825 days. Window closes 2026-11-03.  
  **Happened** 2023-11-17, 378 days later: Fingrid Oyj, Kristinestad STATCOM. [ted:700656-2023](https://ted.europa.eu/en/notice/-/detail/700656-2023)

Signals with no tender (false alarms): 2021-01-25 Fingrid Oyj (400-110-KVN-VOIMAJOHTOHANKE-VALILLA-PETAJASKOSKI-NUOJUANKANG).
Tenders with no signal (misses): [ted:823662-2026](https://ted.europa.eu/en/notice/-/detail/823662-2026) 2026-11-26; [ted:800004-2026](https://ted.europa.eu/en/notice/-/detail/800004-2026) 2026-11-17; [ted:790030-2026](https://ted.europa.eu/en/notice/-/detail/790030-2026) 2026-11-13.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
