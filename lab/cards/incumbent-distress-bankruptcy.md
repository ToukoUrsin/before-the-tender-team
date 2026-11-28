# PARTIAL: Finland: the incumbent supplier goes bankrupt

**Idea.** When the supplier holding a contract goes bankrupt, the buyer must replace it with an emergency award or a new tender.
**Rule.** If a winner of a Finnish buyer's contract gets a bankruptcy entry in the trade register, expect a competition or direct-award notice from the same buyer in the same CPV group (3 digits) within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Finnish Trade Register / YTJ open data (PRH), company situations and register entries, joined to winners of Finnish TED award notices by business ID

**Verdict: PARTIAL.** fails: enough signals (18 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.38 (95% interval 0.78 to 2.43) over a baseline of 48%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.81 (95% interval 0.92 to 3.57) over a baseline of 36%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2025-11-12: before 69% (9 of 13), after 60% (3 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 119 in the file, 18 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 67%: 12 of 18 (95% interval 44% to 84%) |
| Baseline 1: same organisations, random days away from the signal's own window | 48% (organisation level; after the signal: 67%; n=18) |
| Baseline 2: matched organisations without the signal | 36% (123 control organisations) |
| Same organisations, same length of time just before the signal | 56% |
| Lift over random days | 1.38 (95% interval 0.78 to 2.43) |
| Lift over matched organisations | 1.81 (95% interval 0.92 to 3.57) |
| Lead time (signal to tender) | median 80.0 days; middle half 13.5 to 127.0; 58% at least 30 days ahead (n=12) |
| Real tenders in scope | 8141; caught 65 (0.8%); missed 8076 |
| Of those in Viran's dataset | 559 in scope, 4 caught |

## What to tune: how exposed the buyer is (number of winners on the contract)
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["sole winner"] | 13 | 77% (10) | 0.7% (59 of 8141) | 1.58 |
| balanced | ["sole winner", "2-3 winners"] | 18 | 67% (12) | 0.8% (65 of 8141) | 1.38 |
| wide | ["sole winner", "2-3 winners", "4+ winners"] | 74 | 51% (38) | 4.9% (401 of 8141) | 1.10 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 18 scoreable signals (need 30)
- PASS **hit rate**: 67%, 95% interval 44% to 84% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.38 (95% interval 0.78 to 2.43) over a baseline of 48%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.81 (95% interval 0.92 to 3.57) over a baseline of 36%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 80.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-11-12: before 69% (9 of 13), after 60% (3 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 56. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (17%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 119.

## Out of time
- cut 2025-11-12: before 69% (9 of 13), after 60% (3 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 60 organisations in the signals, 60 found as buyers in the corpus (40 exact name, 0 by name inside name, 0 by key words, 20 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-08-07: Pohjois-Karjalan hyvinvointialue, Register entry KONK for a winner (business ID 1773236-3) of the contract awarded in TED 32771-2024 (2024-01-17, 1 winners): Lastensuojelun sijaishuollon asiakaskohtainen suorahankinta (32771-2024). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=1773236-3)  
  **Predicted** If a winner of a Finnish buyer's contract gets a bankruptcy entry in the trade register, expect a competition or direct-award notice from the same buyer in the same CPV group (3 digits) within 180 days. Window closes 2026-02-03.  
  **Happened** 2025-08-19, 12 days later: Pohjois-Karjalan hyvinvointialue, Vaativan ympärivuorokautisen palveluasumisen asiakaskohtainen  suorahankinta 1.7.2025 alkaen, EE/250085. [ted:540223-2025](https://ted.europa.eu/en/notice/-/detail/540223-2025)
- **Saw** 2025-11-12: Keski-Suomen hyvinvointialue, Register entry KONK for a winner (business ID 3258158-3) of the contract awarded in TED 572928-2024 (2024-09-24, 1 winners): Jälki-ilmoitus: Sote-alan henkilöstövuokraus 2021-2025 - DPS, sisäinen kilpailutus, Lähihoitajat Kauramäen kylän ikääntyneiden asumispalveluihin / Kilpailutusnumero 1808 (572928-2024). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=3258158-3)  
  **Predicted** If a winner of a Finnish buyer's contract gets a bankruptcy entry in the trade register, expect a competition or direct-award notice from the same buyer in the same CPV group (3 digits) within 180 days. Window closes 2026-05-11.  
  **Happened** 2026-03-19, 127 days later: Keski-Suomen hyvinvointialue, Lääkärien ja erikoislääkärien rekrytointi- ja suorahakupalvelut. [ted:191688-2026](https://ted.europa.eu/en/notice/-/detail/191688-2026)
- **Saw** 2025-11-12: Keski-Suomen hyvinvointialue, Register entry KONK for a winner (business ID 3258158-3) of the contract awarded in TED 573484-2024 (2024-09-24, 1 winners): Jälki-ilmoitus: Sote-alan henkilöstövuokraus 2021-2025 – DPS, sisäinen kilpailutus, Lähihoitajia Äänekosken asumispalveluyksiköihin (Tukipuu, Hoivala, Wisiitti) / Kilpailutusn (573484-2024). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=3258158-3)  
  **Predicted** If a winner of a Finnish buyer's contract gets a bankruptcy entry in the trade register, expect a competition or direct-award notice from the same buyer in the same CPV group (3 digits) within 180 days. Window closes 2026-05-11.  
  **Happened** 2026-03-19, 127 days later: Keski-Suomen hyvinvointialue, Lääkärien ja erikoislääkärien rekrytointi- ja suorahakupalvelut. [ted:191688-2026](https://ted.europa.eu/en/notice/-/detail/191688-2026)
- **Saw** 2026-01-08: Pohjois-Karjalan hankintatoimi, Register entry KONK for a winner (business ID 3430930-5) of the contract awarded in TED 456904-2024 (2024-07-30, 1 winners): Ilomantsin kunnan koulukuljetukset (456904-2024). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=3430930-5)  
  **Predicted** If a winner of a Finnish buyer's contract gets a bankruptcy entry in the trade register, expect a competition or direct-award notice from the same buyer in the same CPV group (3 digits) within 180 days. Window closes 2026-07-07.  
  **Happened** 2026-02-25, 48 days later: Pohjois-Karjalan hankintatoimi, Lieksan kaupungin koulu- ja kimppakyytikuljetukset. [ted:131574-2026](https://ted.europa.eu/en/notice/-/detail/131574-2026)
- **Saw** 2026-02-17: Pohjois-Karjalan hyvinvointialue, Register entry KONK for a winner (business ID 2230407-2) of the contract awarded in TED 611010-2025 (2025-09-18, 1 winners): Lastensuojelun sijaishuollon asiakaskohtainen suorahankinta - 4.7.2025 alkaen - MJ/250074 ja MJ/250013 (611010-2025). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=2230407-2)  
  **Predicted** If a winner of a Finnish buyer's contract gets a bankruptcy entry in the trade register, expect a competition or direct-award notice from the same buyer in the same CPV group (3 digits) within 180 days. Window closes 2026-08-16.  
  **Happened** 2026-02-20, 3 days later: Pohjois-Karjalan hyvinvointialue, Lastensuojelun sijaishuollon asiakaskohtainen suorahankinta 29.10.2025  alkaen, PS/250008, ASO/250094 ja RJ/250127. [ted:120794-2026](https://ted.europa.eu/en/notice/-/detail/120794-2026)

Signals with no tender (false alarms): 2025-01-08 Sarastia Oy (746139-2023); 2025-08-08 Elinkeino-, liikenne- ja ympäristökeskus (77891-2024); 2026-01-26 Tampereen Infra Oy (385474-2024).
Tenders with no signal (misses): [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:825186-2026](https://ted.europa.eu/en/notice/-/detail/825186-2026) 2026-11-27; [ted:825401-2026](https://ted.europa.eu/en/notice/-/detail/825401-2026) 2026-11-27.

## Earlier claim
- {"where": "signals_summary.csv row incumbent-distress; incumbent-distress.md backtest", "n_signals": 60, "hit_rate": 0.45, "median_lead_days": 56, "baseline": 0.62, "verdict": "PARTIAL", "text": "bankruptcy, all: 45% followed in [-30,+180] days vs 62% placebo one year earlier (n=60 with a full window); sole winner 57% vs 86% (n=7); with title match 13% vs 36%. No lift."}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
