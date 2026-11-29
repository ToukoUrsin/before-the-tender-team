# PROVEN: TED next-notice field, sector services

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 25343 in the file, 17204 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 43%: 7468 of 17204 (95% interval 43% to 44%) |
| Baseline 1: same organisations, random days away from the signal's own window | 26% (organisation level; after the signal: 43%; n=17075) |
| Baseline 2: matched organisations without the signal | 8.4% (7655 control organisations) |
| Same organisations, same length of time just before the signal | 28% |
| Lift over random days | 1.67 (95% interval 1.62 to 1.73) |
| Lift over matched organisations | 5.15 (95% interval 4.89 to 5.43) |
| Lead time (signal to tender) | median 509.0 days; middle half 349.0 to 1110.2; 99% at least 30 days ahead (n=7468) |
| Real tenders in scope | 476513; caught 11264 (2.4%); missed 465249 |
| Of those in Viran's dataset | 2194 in scope, 34 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 17808 | 34% (5978) | 1.7% (8103 of 476513) | 1.72 |
| balanced | 90 | 17204 | 43% (7468) | 2.4% (11264 of 476513) | 1.67 |
| wide | 270 | 13852 | 57% (7872) | 3.3% (15604 of 476513) | 1.30 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 17204 scoreable signals (need 30)
- PASS **hit rate**: 43%, 95% interval 43% to 44% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.67 (95% interval 1.62 to 1.73) over a baseline of 26%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.15 (95% interval 4.89 to 5.43) over a baseline of 8.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 509.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-10-21: before 40% (4819 of 12110), after 52% (2649 of 5094)

## Leakage
- Signals with any linked tender: 9820. Tender on or before the signal (and none after): 6. Same procedure as the signal: 6. Share not ahead: 0%.
- Hits inside 7 days: 26 (0.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 25343.

## Out of time
- cut 2022-10-21: before 40% (4819 of 12110), after 52% (2649 of 5094). Holds.

## Organisations
- 9752 organisations in the signals, 9752 found as buyers in the corpus (5750 exact name, 12 by name inside name, 1 by key words, 3989 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-09: Communauté d'agglomération de Béthune-Bruay Artois-Lys Romane, Services d'assurances pour la Communauté d'agglomération de Béthune-Bruay, Artois-Lys, Romane | Estimated timing for further notices: Juillet 2025. | parsed window 2025-07-01..2025-07-31 (month) (347425-2021). [source](https://ted.europa.eu/en/notice/-/detail/347425-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-10-14.  
  **Happened** 2025-07-11, 1463 days later: Communauté d'Agglomération de Béthune-Bruay, Artois-Lys Romane, Services d'assurances pour la Communauté d'agglomération de Béthune-Bruay, Artois Lys Romane (4 lots). [ted:453225-2025](https://ted.europa.eu/en/notice/-/detail/453225-2025)
- **Saw** 2022-01-31: Skarb Państwa - Państwowe Gospodarstwo Leśne Lasy Państwowe Nadleśnictwo Świeradów, „Wykonywanie usług z zakresu gospodarki leśnej na terenie Nadleśnictwa Świeradów w roku 2022” | Estimated timing for further notices: październik 2022r. | parsed window 2022-10-01..2022-10-31 (month) (52437-2022). [source](https://ted.europa.eu/en/notice/-/detail/52437-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-01-14.  
  **Happened** 2022-10-28, 270 days later: Skarb Państwa - Państwowe Gospodarstwo Leśne Lasy Państwowe Nadleśnictwo Świeradów, „Wykonywanie usług z zakresu gospodarki leśnej na terenie Nadleśnictwa Świeradów w roku 2023”. [ted:596390-2022](https://ted.europa.eu/en/notice/-/detail/596390-2022)
- **Saw** 2022-08-05: SISTEMA AMBIENTE PROVINCIA DI NAPOLI SPA, ACCORDO QUADRO PER IL SERVIZIO DI PRELIEVO, TRASPORTO, CONFERIMENTO E SMALTIMENTO DEI RIFIUTI INDICATI CON CODICI EER 19.07.03; 16.10.02; 20.03.04, 19 | Estimated timing for further notices: luglio 2025 | parsed window 2025-07-01..2025-07-31 (month) (428239-2022). [source](https://ted.europa.eu/en/notice/-/detail/428239-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-10-14.  
  **Happened** 2025-08-19, 1110 days later: SISTEMA AMBIENTE PROVINCIA DI NAPOLI SPA, PROCEDURA APERTA 12/SAPNA/2025
ai sensi dell’art. 71 del D. Lgs. 31 marzo 2023, n. 36.. [ted:539083-2025](https://ted.europa.eu/en/notice/-/detail/539083-2025)
- **Saw** 2022-12-09: Województwo Łódzkie - Zarząd Dróg Wojewódzkich w Łodzi, Zimowe utrzymanie pasów drogowych wraz ze sprzątaniem pozimowym w ciągach dróg wojewódzkich administrowanych przez Zarząd Dróg Wojewódzkich w Łodzi w  | Estimated timing for further notices: przed sezonem zimowym 2023-2024 | parsed window 2023-12-01..2024-02-29 (season) (687776-2022). [source](https://ted.europa.eu/en/notice/-/detail/687776-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-04-14.  
  **Happened** 2023-11-23, 349 days later: Województwo Łódzkie - Zarząd Dróg Wojewódzkich w Łodzi, Zimowe utrzymanie pasów drogowych wraz ze sprzątaniem pozimowym w ciągach dróg wojewódzkich administrowanych przez Zarząd Dróg Wojewódzkich w Łodzi w sezonie zimowym 2023-2024 r. z podziałem na zadania i prawem opcji. [ted:712130-2023](https://ted.europa.eu/en/notice/-/detail/712130-2023)
- **Saw** 2023-03-03: UAB „Toksika“, Darbuotojų sveikatos draudimas | Estimated timing for further notices: 2024 m. | parsed window 2024-01-01..2024-12-31 (year) (130413-2023). [source](https://ted.europa.eu/en/notice/-/detail/130413-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-09-29.  
  **Happened** 2024-07-24, 509 days later: UAB „Toksika“, Transporto priemonių valdytojų civilinės atsakomybės privalomasis ir KASKO draudimas. [ted:443877-2024](https://ted.europa.eu/en/notice/-/detail/443877-2024)

Signals with no tender (false alarms): 2023-01-30 Stichting Xtra (59392-2023); 2021-04-02 Freistaat Bayern, vertreten durch die Bayerische Landesanstalt für Landwirtschaft (165813-2021); 2022-02-04 cnfpt (62309-2022).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824567-2026](https://ted.europa.eu/en/notice/-/detail/824567-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
