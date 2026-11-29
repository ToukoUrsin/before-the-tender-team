# PROVEN: Finland: a prior notice or market consultation on Hilma, then the buyer's call

**Idea.** A Finnish buyer that posts a prior notice, a request for information or a market dialogue invitation on Hilma is preparing a purchase, so its call follows.
**Rule.** If a Finnish buyer publishes a prior information notice, a request for information or a market consultation notice on Hilma, expect a call from the same buyer in the same CPV class (first 4 digits) within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Hilma (hankintailmoitukset.fi), the Finnish national procurement portal: prior information notices, requests for information and market consultation notices, EU-level and national

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 12148 in the file, 9246 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 82%: 7610 of 9246 (95% interval 82% to 83%) |
| Baseline 1: same organisations, random days away from the signal's own window | 54% (organisation level; after the signal: 82%; n=9225) |
| Baseline 2: matched organisations without the signal | 12% (317 control organisations) |
| Same organisations, same length of time just before the signal | 61% |
| Lift over random days | 1.52 (95% interval 1.49 to 1.55) |
| Lift over matched organisations | 6.95 (95% interval 6.57 to 7.35) |
| Lead time (signal to tender) | median 49.0 days; middle half 17.0 to 104.0; 65% at least 30 days ahead (n=7610) |
| Real tenders in scope | 96780; caught 33939 (35%); missed 62841 |
| Of those in Viran's dataset | 1488 in scope, 691 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 10687 | 74% (7923) | 29% (27872 of 96780) | 1.62 |
| balanced | 365 | 9246 | 82% (7610) | 35% (33939 of 96780) | 1.52 |
| wide | 540 | 8201 | 85% (6973) | 38% (36470 of 96780) | 1.45 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 9246 scoreable signals (need 30)
- PASS **hit rate**: 82%, 95% interval 82% to 83% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.52 (95% interval 1.49 to 1.55) over a baseline of 54%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 6.95 (95% interval 6.57 to 7.35) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 49.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-26: before 82% (5309 of 6477), after 83% (2301 of 2769)

## Leakage
- Signals with any linked tender: 9856. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1036 (14%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-26: before 82% (5309 of 6477), after 83% (2301 of 2769). Holds.

## Organisations
- 1060 organisations in the signals, 1044 found as buyers in the corpus (412 exact name, 0 by name inside name, 0 by key words, 632 by national id); 16 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-30: Jyväskylän kaupunki, Hilma prior notice (national, form 9901): Tietopyyntö/markkinakartoitus: Valvotut tapaamiset Keski-Suomen alueella yhteishankintana. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/55857/notice/78034/overview)  
  **Predicted** If a Finnish buyer publishes a prior information notice, a request for information or a market consultation notice on Hilma, expect a call from the same buyer in the same CPV class (first 4 digits) within 365 days. Window closes 2022-06-30.  
  **Happened** 2021-10-12, 104 days later: Jyväskylän kaupunki, Kotihoidon tukipalvelut. [ted:517502-2021](https://ted.europa.eu/en/notice/-/detail/517502-2021)
- **Saw** 2022-01-30: HSY Helsingin seudun ympäristöpalvelut -kuntayhtymä, Hilma prior notice (EU, form 100): Treatment and recovery of plastic waste/Request for information. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/64375/notice/91575/overview)  
  **Predicted** If a Finnish buyer publishes a prior information notice, a request for information or a market consultation notice on Hilma, expect a call from the same buyer in the same CPV class (first 4 digits) within 365 days. Window closes 2023-01-30.  
  **Happened** 2022-03-20, 49 days later: HSY Helsingin seudun ympäristöpalvelut -kuntayhtymä, Jätteiden keräys- ja kuljetustyöt (vaihtolavat, nosturikuormat säiliöt, takakuormaustyö), TP 32/22. [hilma:O67533](https://www.hankintailmoitukset.fi/fi/public/procurement/67533/notice/96264/overview)
- **Saw** 2023-04-14: Tuomi Logistiikka Oy, Hilma prior notice (EU, form 101): Markkinavuoropuhelukutsu ja ennakkoilmoitus Leipomo- ja konditoriatuotteet. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/86250/notice/125697/overview)  
  **Predicted** If a Finnish buyer publishes a prior information notice, a request for information or a market consultation notice on Hilma, expect a call from the same buyer in the same CPV class (first 4 digits) within 365 days. Window closes 2024-04-13.  
  **Happened** 2023-10-12, 181 days later: Tuomi Logistiikka Oy, Leipomo- ja konditoriatuotteet sekä täytetyt palaleivät. [ted:615872-2023](https://ted.europa.eu/en/notice/-/detail/615872-2023)
- **Saw** 2023-10-09: Kansaneläkelaitos, Hilma prior notice (national, form 9901): Tietopyyntö - Suurtehoskannereiden huoltopalvelu. [source](https://www.hankintailmoitukset.fi/fi/public/procurement/93614/notice/138069/overview)  
  **Predicted** If a Finnish buyer publishes a prior information notice, a request for information or a market consultation notice on Hilma, expect a call from the same buyer in the same CPV class (first 4 digits) within 365 days. Window closes 2024-10-08.  
  **Happened** 2023-10-26, 17 days later: Kansaneläkelaitos, Sosiaalisen median hallintatyökalu. [hilma:O94080](https://www.hankintailmoitukset.fi/fi/public/procurement/94080/notice/138963/overview)
- **Saw** 2024-12-18: Istekki Oy, Hilma prior notice (EU, form 4): TIETOPYYNTÖ: Puhealustojen ylläpitopalvelu. [source](https://www.hankintailmoitukset.fi/fi/public/procedure/12652/enotice/18184/)  
  **Predicted** If a Finnish buyer publishes a prior information notice, a request for information or a market consultation notice on Hilma, expect a call from the same buyer in the same CPV class (first 4 digits) within 365 days. Window closes 2025-12-18.  
  **Happened** 2024-12-22, 4 days later: Istekki Oy, Moderni tietotyö, Microsoft Power Platform, Microsoft Dynamics 365 ja Microsoft Windows laitehallinta: asiantuntijapalvelu, konsultointi ja valmisratkaisut 2025 -2029 (DPS). [v:hilma:FI:18508_20241222](https://www.hankintailmoitukset.fi/fi/public/procedure/12859/enotice/18508/) (in Viran's dataset)

Signals with no tender (false alarms): 2021-01-11 Naantalin kaupunki; 2022-10-30 Senaatti-kiinteistöt; 2024-06-14 Pohjois-Karjalan hankintatoimi.
Tenders with no signal (misses): [hilma:P40928](https://www.hankintailmoitukset.fi/fi/public/procedure/40928/enotice/63272/) 2026-11-28; [ted:824748-2026](https://ted.europa.eu/en/notice/-/detail/824748-2026) 2026-11-27; [ted:824972-2026](https://ted.europa.eu/en/notice/-/detail/824972-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/fi-hilma-calls-first-2021.jsonl (70288 tenders). Thresholds: lab/bench.py, top of file.
