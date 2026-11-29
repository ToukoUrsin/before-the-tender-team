# DEAD: Finland: the incumbent supplier goes bankrupt (tender side: TED plus every Hilma call from 2021)

**Idea.** When the supplier holding a contract goes bankrupt, the buyer must replace it with an emergency award or a new tender.
**Rule.** If a winner of a Finnish buyer's contract gets a bankruptcy entry in the trade register, expect a competition or direct-award notice from the same buyer in the same CPV group (3 digits) within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Finnish Trade Register / YTJ open data (PRH), bankruptcy entries, joined by business ID to winners of Finnish award notices: all of Hilma 2021 to 2026 (EU and national awards) plus the old file's TED eForms awards

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.04, interval 0.81 to 1.34, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 327 in the file, 109 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 53%: 58 of 109 (95% interval 44% to 62%) |
| Baseline 1: same organisations, random days away from the signal's own window | 51% (organisation level; after the signal: 53%; n=109) |
| Baseline 2: matched organisations without the signal | 18% (258 control organisations) |
| Same organisations, same length of time just before the signal | 44% |
| Lift over random days | 1.04 (95% interval 0.81 to 1.34) |
| Lift over matched organisations | 2.88 (95% interval 1.87 to 4.43) |
| Lead time (signal to tender) | median 28.0 days; middle half 10.0 to 76.2; 50% at least 30 days ahead (n=58) |
| Real tenders in scope | 33401; caught 342 (1.0%); missed 33059 |
| Of those in Viran's dataset | 891 in scope, 13 caught |

## What to tune: how exposed the buyer is (number of winners on the contract)
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["sole winner"] | 71 | 55% (39) | 0.8% (251 of 33401) | 1.04 |
| balanced | ["sole winner", "2-3 winners"] | 109 | 53% (58) | 1.0% (342 of 33401) | 1.04 |
| wide | ["sole winner", "2-3 winners", "4+ winners"] | 254 | 49% (124) | 2.9% (955 of 33401) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 109 scoreable signals (need 30)
- PASS **hit rate**: 53%, 95% interval 44% to 62% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.04 (95% interval 0.81 to 1.34) over a baseline of 51%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.88 (95% interval 1.87 to 4.43) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 28.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-07: before 49% (38 of 77), after 62% (20 of 32)

## Leakage
- Signals with any linked tender: 151. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 11 (19%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 311.

## Out of time
- cut 2025-08-07: before 49% (38 of 77), after 62% (20 of 32). Holds.

## Organisations
- 157 organisations in the signals, 157 found as buyers in the corpus (82 exact name, 0 by name inside name, 0 by key words, 75 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-07-10: Lapin hyvinvointialue, Register entry KONK for a winner (business ID 3247460-6) of the contract awarded in TED 509603-2023 (2023-08-20, 1 winners): Sote-alan henkilöstövuokraus 2021-2025 - DPS, sisäinen kilpailutus - Lapin hyvinvointialue (509603-2023). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=3247460-6)  
  **Predicted** If a winner of a Finnish buyer's contract gets a bankruptcy entry in the trade register, expect a competition or direct-award notice from the same buyer in the same CPV group (3 digits) within 180 days. Window closes 2025-01-06.  
  **Happened** 2024-07-11, 1 days later: Lapin hyvinvointialue, Hammaslaboratoriopalveluiden hankinta. [ted:416759-2024](https://ted.europa.eu/en/notice/-/detail/416759-2024)
- **Saw** 2025-08-08: Elinkeino-, liikenne- ja ympäristökeskus, Register entry KONK for a winner (business ID 3193605-5) of the contract awarded in TED 77891-2024 (2024-02-06, 1 winners): Mt 148 ja Brobölentien liittymän parantaminen, KU (77891-2024). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=3193605-5)  
  **Predicted** If a winner of a Finnish buyer's contract gets a bankruptcy entry in the trade register, expect a competition or direct-award notice from the same buyer in the same CPV group (3 digits) within 180 days. Window closes 2026-02-04.  
  **Happened** 2025-08-18, 10 days later: Elinkeino-, liikenne- ja ympäristökeskus, Reunapaalu-urakka POS ELY 2025. [hilma:2025-159394](https://www.hankintailmoitukset.fi/fi/public/procurement/110345/notice/159394/overview)
- **Saw** 2025-11-12: Keski-Suomen hyvinvointialue, Register entry KONK for a winner (business ID 3258158-3) of the contract awarded in TED 573484-2024 (2024-09-24, 1 winners): Jälki-ilmoitus: Sote-alan henkilöstövuokraus 2021-2025 – DPS, sisäinen kilpailutus, Lähihoitajia Äänekosken asumispalveluyksiköihin (Tukipuu, Hoivala, Wisiitti) / Kilpailutusn (573484-2024). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=3258158-3)  
  **Predicted** If a winner of a Finnish buyer's contract gets a bankruptcy entry in the trade register, expect a competition or direct-award notice from the same buyer in the same CPV group (3 digits) within 180 days. Window closes 2026-05-11.  
  **Happened** 2026-03-19, 127 days later: Keski-Suomen hyvinvointialue, Lääkärien ja erikoislääkärien rekrytointi- ja suorahakupalvelut. [ted:191688-2026](https://ted.europa.eu/en/notice/-/detail/191688-2026)
- **Saw** 2025-12-29: Kangasalan kaupunki, Register entry KONK for a winner (business ID 1040845-6) of the contract awarded in TED 601621-2023 (2023-10-05, 1 winners): Lemetyn alueen rakennusurakka (601621-2023). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=1040845-6)  
  **Predicted** If a winner of a Finnish buyer's contract gets a bankruptcy entry in the trade register, expect a competition or direct-award notice from the same buyer in the same CPV group (3 digits) within 180 days. Window closes 2026-06-27.  
  **Happened** 2026-01-22, 24 days later: Kangasalan kaupunki, Lamminrahkan pohjoisosan 3. vaiheen rakennusurakka. [hilma:2026-038806](https://www.hankintailmoitukset.fi/fi/public/procedure/25867/enotice/38806/)
- **Saw** 2026-02-25: Sansia Oy, Register entry KONK for a winner (business ID 2890042-2) of the contract awarded in TED 588494-2022 (2022-10-22, 3 winners): Rekrytointipalvelut (588494-2022). [source](https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=2890042-2)  
  **Predicted** If a winner of a Finnish buyer's contract gets a bankruptcy entry in the trade register, expect a competition or direct-award notice from the same buyer in the same CPV group (3 digits) within 180 days. Window closes 2026-08-24.  
  **Happened** 2026-05-07, 71 days later: Sansia Oy, Työterveyslääkärityövoiman vuokraus Siun työterveys Oy:lle. [ted:312061-2026](https://ted.europa.eu/en/notice/-/detail/312061-2026)

Signals with no tender (false alarms): 2022-09-21 Lahden kaupunki (428532-2021); 2024-09-05 Tampereen Sähkölaitos Oy (247444-2023); 2025-05-14 Pohjois-Pohjanmaan sairaanhoitopiirin kuntayhtymä (314972-2021).
Tenders with no signal (misses): [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:825186-2026](https://ted.europa.eu/en/notice/-/detail/825186-2026) 2026-11-27; [ted:825401-2026](https://ted.europa.eu/en/notice/-/detail/825401-2026) 2026-11-27.

## Earlier claim
- {"where": "signals_summary.csv row incumbent-distress; incumbent-distress.md backtest", "n_signals": 60, "hit_rate": 0.45, "median_lead_days": 56, "baseline": 0.62, "verdict": "PARTIAL", "text": "bankruptcy, all: 45% followed in [-30,+180] days vs 62% placebo one year earlier (n=60 with a full window); sole winner 57% vs 86% (n=7); with title match 13% vs 36%. No lift."}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4-near-miss-fi-hilma-calls-2021-firstpub.jsonl (63110 tenders). Thresholds: lab/bench.py, top of file.
