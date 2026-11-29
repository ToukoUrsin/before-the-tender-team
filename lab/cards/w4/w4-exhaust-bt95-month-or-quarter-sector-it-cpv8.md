# PARTIAL: TED next-notice field (day, month or quarter stated), sector it (same 8-digit CPV)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.22 (95% interval 0.94 to 1.58) over a baseline of 20%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 665 in the file, 389 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 96 of 389 (95% interval 21% to 29%) |
| Baseline 1: same organisations, random days away from the signal's own window | 20% (organisation level; after the signal: 25%; n=389) |
| Baseline 2: matched organisations without the signal | 5.5% (1265 control organisations) |
| Same organisations, same length of time just before the signal | 24% |
| Lift over random days | 1.22 (95% interval 0.94 to 1.58) |
| Lift over matched organisations | 4.37 (95% interval 2.81 to 6.78) |
| Lead time (signal to tender) | median 1117.5 days; middle half 718.2 to 1424.5; 99% at least 30 days ahead (n=96) |
| Real tenders in scope | 64781; caught 215 (0.3%); missed 64566 |
| Of those in Viran's dataset | 213 in scope, 1 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 414 | 17% (71) | 0.2% (154 of 64781) | 1.06 |
| balanced | 90 | 389 | 25% (96) | 0.3% (215 of 64781) | 1.22 |
| wide | 270 | 290 | 31% (89) | 0.5% (338 of 64781) | 1.06 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 389 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 21% to 29% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.22 (95% interval 0.94 to 1.58) over a baseline of 20%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.37 (95% interval 2.81 to 6.78) over a baseline of 5.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1117.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-07-15: before 19% (53 of 273), after 37% (43 of 116)

## Leakage
- Signals with any linked tender: 143. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 665.

## Out of time
- cut 2022-07-15: before 19% (53 of 273), after 37% (43 of 116). Holds.

## Organisations
- 420 organisations in the signals, 420 found as buyers in the corpus (301 exact name, 0 by name inside name, 0 by key words, 119 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-04-27: RADIO FRANCE, Prestations intellectuelles techniques sur les environnements et produits numériques de Radio France | Estimated timing for further notices: Juin 2026 | parsed window 2026-06-01..2026-06-30 (month) (221270-2022). [source](https://ted.europa.eu/en/notice/-/detail/221270-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date. Window closes 2026-09-13.  
  **Happened** 2026-03-19, 1422 days later: RADIO FRANCE, PI techniques environnement et produits numériques. [ted:191934-2026](https://ted.europa.eu/en/notice/-/detail/191934-2026)
- **Saw** 2022-08-03: informatique CDC, prestations intellectuelles D'Assistance a maitrise D'Oeuvre - ingenierie reseaux et securite | Estimated timing for further notices: juin 2026 | parsed window 2026-06-01..2026-06-30 (month) (423834-2022). [source](https://ted.europa.eu/en/notice/-/detail/423834-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date. Window closes 2026-09-13.  
  **Happened** 2026-09-02, 1491 days later: CDC Informatique, PRESTATIONS ACCOMPAGNEMENT RUN/EXPERTISE GIGA/SAILPOINT. [ted:605434-2026](https://ted.europa.eu/en/notice/-/detail/605434-2026)
- **Saw** 2022-08-09: ДЪРЖАВНО ПРЕДПРИЯТИЕ "РЪКОВОДСТВО НА ВЪЗДУШНОТО ДВИЖЕНИЕ" ТПП, „Осигуряване на гарантиран интернет достъп с високо качество от основен и втори доставчик“ по две обособени позиции | Estimated timing for further notices: 01.06.2024 г. | parsed window 2024-06-01..2024-06-01 (date) (434792-2022). [source](https://ted.europa.eu/en/notice/-/detail/434792-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date. Window closes 2024-08-30.  
  **Happened** 2024-07-25, 716 days later: ДЪРЖАВНО ПРЕДПРИЯТИЕ "РЪКОВОДСТВО НА ВЪЗДУШНОТО ДВИЖЕНИЕ" ТПП, „Осигуряване на гарантиран интернет достъп с високо качество и защита от DDoS атаки от основен и втори доставчик“ по две обособени позиции. [ted:446040-2024](https://ted.europa.eu/en/notice/-/detail/446040-2024)
- **Saw** 2022-09-02: Agencja Mienia Wojskowego Oddział Regionalny w Szczecinie, Świadczenie usług dostępu do szerokopasmowego Internetu i programów telewizyjnych w budynkach internatowych należących do Oddziału Regionalnego Agencj | Estimated timing for further notices: IV kwartał 2025 | parsed window 2025-10-01..2025-12-31 (quarter) (478382-2022). [source](https://ted.europa.eu/en/notice/-/detail/478382-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date. Window closes 2026-02-13.  
  **Happened** 2025-09-22, 1116 days later: Agencja Mienia Wojskowego, Świadczenie usługi dostępu do sygnału RTV oraz szerokopasmowego Internetu w budynku Internatu Agencji Mienia Wojskowego w Szczecinie położonego w Szczecinie przy ul. Łukasińskiego 37. [ted:617127-2025](https://ted.europa.eu/en/notice/-/detail/617127-2025)
- **Saw** 2023-09-01: Zarząd Dróg Miejskich, Utrzymanie ITS | Estimated timing for further notices: wrzesień 2024 | parsed window 2024-09-01..2024-09-30 (month) (527043-2023). [source](https://ted.europa.eu/en/notice/-/detail/527043-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date. Window closes 2024-12-14.  
  **Happened** 2024-08-02, 336 days later: Zarząd Dróg Miejskich w Poznaniu, Wykonywanie prac konserwacyjnych i serwisowych sygnalizacji świetlnych na terenie miasta Poznania. [ted:467908-2024](https://ted.europa.eu/en/notice/-/detail/467908-2024)

Signals with no tender (false alarms): 2023-01-09 crpnpac (13010-2023); 2021-05-17 Grand Paris Aménagement (247640-2021); 2022-02-14 metropole europeenne de lille (79690-2022).
Tenders with no signal (misses): [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27; [ted:824634-2026](https://ted.europa.eu/en/notice/-/detail/824634-2026) 2026-11-27; [ted:824687-2026](https://ted.europa.eu/en/notice/-/detail/824687-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
