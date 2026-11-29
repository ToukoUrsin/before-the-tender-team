# DEAD: Finland: the incumbent supplier goes bankrupt

**Idea.** When the supplier holding a contract goes bankrupt, the buyer must replace it with an emergency award or a new tender.
**Rule.** If a winner of a Finnish buyer's contract gets a bankruptcy entry in the trade register, expect a competition or direct-award notice from the same buyer in the same CPV group (3 digits) within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Finnish Trade Register / YTJ open data (PRH), bankruptcy entries, joined by business ID to winners of Finnish award notices: all of Hilma 2021 to 2026 (EU and national awards) plus the old file's TED eForms awards

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.05, interval 0.79 to 1.40, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 327 in the file, 108 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 47%: 51 of 108 (95% interval 38% to 57%) |
| Baseline 1: same organisations, random days away from the signal's own window | 45% (organisation level; after the signal: 47%; n=108) |
| Baseline 2: matched organisations without the signal | 15% (249 control organisations) |
| Same organisations, same length of time just before the signal | 39% |
| Lift over random days | 1.05 (95% interval 0.79 to 1.40) |
| Lift over matched organisations | 3.05 (95% interval 1.88 to 4.93) |
| Lead time (signal to tender) | median 42.0 days; middle half 11.5 to 94.5; 59% at least 30 days ahead (n=51) |
| Real tenders in scope | 21568; caught 260 (1.2%); missed 21308 |
| Of those in Viran's dataset | 891 in scope, 13 caught |

## What to tune: how exposed the buyer is (number of winners on the contract)
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["sole winner"] | 70 | 51% (36) | 0.9% (194 of 21568) | 1.15 |
| balanced | ["sole winner", "2-3 winners"] | 108 | 47% (51) | 1.2% (260 of 21568) | 1.05 |
| wide | ["sole winner", "2-3 winners", "4+ winners"] | 253 | 43% (110) | 3.7% (798 of 21568) | 0.98 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 108 scoreable signals (need 30)
- PASS **hit rate**: 47%, 95% interval 38% to 57% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.05 (95% interval 0.79 to 1.40) over a baseline of 45%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.05 (95% interval 1.88 to 4.93) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 42.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-07: before 43% (33 of 76), after 56% (18 of 32)

## Leakage
- Signals with any linked tender: 134. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 9 (18%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 311.

## Out of time
- cut 2025-08-07: before 43% (33 of 76), after 56% (18 of 32). Holds.

## Organisations
- 157 organisations in the signals, 156 found as buyers in the corpus (81 exact name, 0 by name inside name, 0 by key words, 75 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-13: Sammakkokangas Oy, Register entry KONK for a winner (business ID 1524220-5) of the contract awarded in TED 197943-2021 (2021-04-18, 1 winners): Kiinteisteistöittäinen jätteenkeräys ja kuljetus (197943-2021). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=1524220-5)  
  **Predicted** If a winner of a Finnish buyer's contract gets a bankruptcy entry in the trade register, expect a competition or direct-award notice from the same buyer in the same CPV group (3 digits) within 180 days. Window closes 2023-08-12.  
  **Happened** 2023-02-24, 11 days later: Savonlinnan Seudun Jätehuolto Oy, Aluekeräyspisteiden jäteastioiden tyhjennysurakka vuosille 2024-2026. [ted:115023-2023](https://ted.europa.eu/en/notice/-/detail/115023-2023)
- **Saw** 2024-07-26: Ålands landskapsregering, Register entry KONK for a winner (business ID 2030673-6) of the contract awarded in TED 118943-2023 (2023-02-22, 1 winners): Färjetrafik Åva-Osnäs 2023-2025+option 2026 och 2027 (118943-2023). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=2030673-6)  
  **Predicted** If a winner of a Finnish buyer's contract gets a bankruptcy entry in the trade register, expect a competition or direct-award notice from the same buyer in the same CPV group (3 digits) within 180 days. Window closes 2025-01-22.  
  **Happened** 2024-10-23, 89 days later: Ålands landskapsregering, Ängösunds linfärja 2025-2028 (2029-2030). [ted:644461-2024](https://ted.europa.eu/en/notice/-/detail/644461-2024)
- **Saw** 2024-07-26: Kulttuurin ja vapaa-ajan toimiala, Helsingin kaupunki, Register entry KONK for a winner (business ID 2030673-6) of the contract awarded in TED 228406-2022 (2022-04-27, 3 winners): Helsingin kaupungin itäisen saariston vesireittiliikennöinti (228406-2022). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=2030673-6)  
  **Predicted** If a winner of a Finnish buyer's contract gets a bankruptcy entry in the trade register, expect a competition or direct-award notice from the same buyer in the same CPV group (3 digits) within 180 days. Window closes 2025-01-22.  
  **Happened** 2024-12-11, 138 days later: Kulttuurin ja vapaa-ajan toimiala, Helsingin kaupunki, Harakan, Kaunissaaren ja Uunisaaren vesireittiliikenne 2025 - 2026, Helsingin kaupunki. [ted:756344-2024](https://ted.europa.eu/en/notice/-/detail/756344-2024)
- **Saw** 2025-02-26: Väylävirasto, Register entry KONK for a winner (business ID 2218169-0) of the contract awarded in TED 309227-2022 (2022-06-05, 1 winners): KoKoHa, Rummut 2022 (309227-2022). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=2218169-0)  
  **Predicted** If a winner of a Finnish buyer's contract gets a bankruptcy entry in the trade register, expect a competition or direct-award notice from the same buyer in the same CPV group (3 digits) within 180 days. Window closes 2025-08-25.  
  **Happened** 2025-02-28, 2 days later: Väylävirasto, E18 Raision keskustan kohdan parantaminen, Allianssiurakka (RALLI). [ted:134553-2025](https://ted.europa.eu/en/notice/-/detail/134553-2025)
- **Saw** 2026-02-17: Pohjois-Savon hyvinvointialue, Register entry KONK for a winner (business ID 2230407-2) of the contract awarded in Hilma notice OLD-151892 (2024-12-18, 1 winners): Lastensuojelun laitospalvelu, Perhekoti Pääskylä Oy (HILMA:OLD-151892). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=2230407-2)  
  **Predicted** If a winner of a Finnish buyer's contract gets a bankruptcy entry in the trade register, expect a competition or direct-award notice from the same buyer in the same CPV group (3 digits) within 180 days. Window closes 2026-08-16.  
  **Happened** 2026-03-31, 42 days later: Keski-Suomen hyvinvointialue, OSALLISTUMISPYYNTÖ Keski-Suomen lastensuojelun sijaishuollon ostopalvelujen hankinta, sopimuskausi  1.3.2026 (tavoite) - 28.2.2028. [ted:219826-2026](https://ted.europa.eu/en/notice/-/detail/219826-2026)

Signals with no tender (false alarms): 2022-09-21 Lahden kaupunki (428532-2021); 2024-09-05 Tampereen Sähkölaitos Oy (247444-2023); 2025-05-14 Pohjois-Pohjanmaan sairaanhoitopiirin kuntayhtymä (314972-2021).
Tenders with no signal (misses): [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:825186-2026](https://ted.europa.eu/en/notice/-/detail/825186-2026) 2026-11-27; [ted:825401-2026](https://ted.europa.eu/en/notice/-/detail/825401-2026) 2026-11-27.

## Earlier claim
- {"where": "signals_summary.csv row incumbent-distress; incumbent-distress.md backtest", "n_signals": 60, "hit_rate": 0.45, "median_lead_days": 56, "baseline": 0.62, "verdict": "PARTIAL", "text": "bankruptcy, all: 45% followed in [-30,+180] days vs 62% placebo one year earlier (n=60 with a full window); sole winner 57% vs 86% (n=7); with title match 13% vs 36%. No lift."}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
