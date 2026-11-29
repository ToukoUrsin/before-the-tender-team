# DEAD: TED next-notice field, buyers in BEL

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.78, interval 0.43 to 1.43, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 389 in the file, 230 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.4%: 17 of 230 (95% interval 4.7% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.5% (organisation level; after the signal: 7.4%; n=230) |
| Baseline 2: matched organisations without the signal | 2.4% (378 control organisations) |
| Same organisations, same length of time just before the signal | 14% |
| Lift over random days | 0.78 (95% interval 0.43 to 1.43) |
| Lift over matched organisations | 2.97 (95% interval 1.19 to 7.41) |
| Lead time (signal to tender) | median 1137.0 days; middle half 936.0 to 1446.0; 100% at least 30 days ahead (n=17) |
| Real tenders in scope | 8356; caught 51 (0.6%); missed 8305 |
| Of those in Viran's dataset | 76 in scope, 0 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 241 | 5.0% (12) | 0.3% (23 of 8356) | 0.72 |
| balanced | 90 | 230 | 7.4% (17) | 0.6% (51 of 8356) | 0.78 |
| wide | 270 | 175 | 14% (24) | 1.0% (84 of 8356) | 0.76 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 230 scoreable signals (need 30)
- FAIL **hit rate**: 7.4%, 95% interval 4.7% to 12% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.78 (95% interval 0.43 to 1.43) over a baseline of 9.5%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 2.97 (95% interval 1.19 to 7.41) over a baseline of 2.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1137.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-05-03: before 5.6% (9 of 161), after 12% (8 of 69)

## Leakage
- Signals with any linked tender: 34. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 389.

## Out of time
- cut 2022-05-03: before 5.6% (9 of 161), after 12% (8 of 69). Holds.

## Organisations
- 178 organisations in the signals, 178 found as buyers in the corpus (60 exact name, 0 by name inside name, 0 by key words, 118 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-09-24: SPF Emploi, Travail et Concertation sociale, ACCORD-CADRE DE FOURNITURES RELATIF À UN LOGICIEL DE GESTION EN LIGNE | Estimated timing for further notices: 4 ans | parsed window 2025-06-24..2025-12-24 (relative) (481652-2021). [source](https://ted.europa.eu/en/notice/-/detail/481652-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-12-22.  
  **Happened** 2025-10-14, 1481 days later: Ministère de la Défense, Meerjarig contract, voor de duur van 4 jaar, voor het aankopen van een gespecialiseerde software oplossing (en bijhorende support) ter optimalisatie van de softwaredistributie via Microsoft System Center Configuration Manager (SCCM).. [ted:672744-2025](https://ted.europa.eu/en/notice/-/detail/672744-2025)
- **Saw** 2021-11-19: Vlaamse Maatschappij voor Sociaal Wonen, SVK Pro 2021 | Estimated timing for further notices: 2022 | parsed window 2022-01-01..2022-12-31 (year) (588712-2021). [source](https://ted.europa.eu/en/notice/-/detail/588712-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-09-30.  
  **Happened** 2022-06-03, 196 days later: Vlaamse Maatschappij voor Sociaal Wonen, CBO2022-1. [ted:295105-2022](https://ted.europa.eu/en/notice/-/detail/295105-2022)
- **Saw** 2021-12-17: SCK CEN, Accord-cadre: Operateur décontamination nucléaire et entretien des masques | Estimated timing for further notices: Mai 2024 | parsed window 2024-05-01..2024-05-31 (month) (645789-2021). [source](https://ted.europa.eu/en/notice/-/detail/645789-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-08-14.  
  **Happened** 2024-07-10, 936 days later: SCK CEN, Raamovereenkomst: dienstverlening door operatoren. [ted:412207-2024](https://ted.europa.eu/en/notice/-/detail/412207-2024)
- **Saw** 2021-12-24: Agentschap Sport Vlaanderen, Raamovereenkomst voor de inhuring van vijf externe experts bouw en onderhoud sportinfrastructuur, specifiek voor de ondersteuning van de bouwprojecten | Estimated timing for further notices: eind 2025 | parsed window 2025-09-01..2025-12-31 (part) (662561-2021). [source](https://ted.europa.eu/en/notice/-/detail/662561-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-01-29.  
  **Happened** 2025-12-09, 1446 days later: Agentschap Sport Vlaanderen, inhuring van drie externe experts bouw en onderhoud van sportinfrastructuur, specifiek voor de ondersteuning van de bouwprojecten in de centra van Sport Vlaanderen. [ted:814760-2025](https://ted.europa.eu/en/notice/-/detail/814760-2025)
- **Saw** 2023-05-12: VZW Samenaankoop AZO, Raamovereenkomst voor levering van 100% electriciteit en aardgas voor de leden van VZW Samenaankoop AZO | Estimated timing for further notices: 05/2026 | parsed window 2026-05-01..2026-05-31 (month) (283741-2023). [source](https://ted.europa.eu/en/notice/-/detail/283741-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-08-14.  
  **Happened** 2026-06-22, 1137 days later: VZW Samenaankoop AZO, Een raamovereenkomst voor de levering van enerzijds 100% groene elektriciteit, injectie (perceel 1) en aardgas (perceel 2). [ted:427138-2026](https://ted.europa.eu/en/notice/-/detail/427138-2026)

Signals with no tender (false alarms): 2023-01-27 Opdrachtencentrale vzw (56548-2023); 2021-06-18 European Commission, Directorate-General for Internal Market, Industry, Entrepreneurship and SMEs (GROW), GROW.H.2 — Machinery and Equipment (303775-2021); 2022-01-07 Université Saint-Louis - Bruxelles (8056-2022).
Tenders with no signal (misses): [ted:825121-2026](https://ted.europa.eu/en/notice/-/detail/825121-2026) 2026-11-27; [ted:826207-2026](https://ted.europa.eu/en/notice/-/detail/826207-2026) 2026-11-27; [ted:820630-2026](https://ted.europa.eu/en/notice/-/detail/820630-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
