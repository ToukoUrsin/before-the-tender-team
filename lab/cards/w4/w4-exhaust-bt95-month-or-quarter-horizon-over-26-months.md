# PROVEN: TED next-notice field: the buyer names a day, month or quarter (stated date more than 26 months ahead)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states that the next call comes more than 26 months later, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 11489 in the file, 6065 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 1997 of 6065 (95% interval 32% to 34%) |
| Baseline 1: same organisations, random days away from the signal's own window | 21% (organisation level; after the signal: 33%; n=6065) |
| Baseline 2: matched organisations without the signal | 9.2% (5175 control organisations) |
| Same organisations, same length of time just before the signal | 27% |
| Lift over random days | 1.60 (95% interval 1.51 to 1.71) |
| Lift over matched organisations | 3.56 (95% interval 3.26 to 3.88) |
| Lead time (signal to tender) | median 1321.0 days; middle half 1071.0 to 1452.0; 100% at least 30 days ahead (n=1997) |
| Real tenders in scope | 291287; caught 4818 (1.7%); missed 286469 |
| Of those in Viran's dataset | 1281 in scope, 19 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 6692 | 25% (1641) | 1.2% (3488 of 291287) | 1.53 |
| balanced | 90 | 6065 | 33% (1997) | 1.7% (4818 of 291287) | 1.60 |
| wide | 270 | 4559 | 43% (1972) | 2.4% (7061 of 291287) | 1.37 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6065 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 32% to 34% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.60 (95% interval 1.51 to 1.71) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.56 (95% interval 3.26 to 3.88) over a baseline of 9.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1321.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-05-18: before 31% (1339 of 4265), after 37% (658 of 1800)

## Leakage
- Signals with any linked tender: 2980. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 11489.

## Out of time
- cut 2022-05-18: before 31% (1339 of 4265), after 37% (658 of 1800). Holds.

## Organisations
- 4285 organisations in the signals, 4285 found as buyers in the corpus (2761 exact name, 1 by name inside name, 0 by key words, 1523 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-01-20: Stadt Saalfeld/Saale, Grünflächenpflege in der Stadt Saalfeld/Saale und deren Ortsteilen | Estimated timing for further notices: 12/2023 bis 01/2024 | parsed window 2023-12-01..2023-12-31 (month) (28064-2021). [source](https://ted.europa.eu/en/notice/-/detail/28064-2021)  
  **Predicted** If a buyer's notice states that the next call comes more than 26 months later, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-03-15.  
  **Happened** 2023-10-11, 994 days later: Stadt Saalfeld/Saale, Grünflächenpflege in der Stadt Saalfeld/Saale und deren Ortsteilen. [ted:613890-2023](https://ted.europa.eu/en/notice/-/detail/613890-2023)
- **Saw** 2021-05-12: SMED, Services d'assurance pour les besoins du SMED (huit lots) | Estimated timing for further notices: Mai 2025. | parsed window 2025-05-01..2025-05-31 (month) (238742-2021). [source](https://ted.europa.eu/en/notice/-/detail/238742-2021)  
  **Predicted** If a buyer's notice states that the next call comes more than 26 months later, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-08-14.  
  **Happened** 2025-06-26, 1506 days later: Syndicat Mixte d'Elimination des Déchets du Moyen Pays (06), Services d'assurances pour le SMED (8 lots). [ted:412614-2025](https://ted.europa.eu/en/notice/-/detail/412614-2025)
- **Saw** 2021-11-12: mairie de Talence, acquisition de materiaux, fournitures et outillages portatifs professionnels - aNNEES 2022 A 2025 | Estimated timing for further notices: août 2025 | parsed window 2025-08-01..2025-08-31 (month) (576710-2021). [source](https://ted.europa.eu/en/notice/-/detail/576710-2021)  
  **Predicted** If a buyer's notice states that the next call comes more than 26 months later, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-11-14.  
  **Happened** 2025-06-25, 1321 days later: Mairie de Talence, Acquisition de matériaux, fournitures et outillages portatifs professionnels - Années 2026 à 2028. [ted:410678-2025](https://ted.europa.eu/en/notice/-/detail/410678-2025)
- **Saw** 2021-11-29: communauté d'agglomération du Niortais, collecte, transport et valorisation des déchets de bois issus des déchèteries de la CAN | Estimated timing for further notices: décembre 2025 | parsed window 2025-12-01..2025-12-31 (month) (608924-2021). [source](https://ted.europa.eu/en/notice/-/detail/608924-2021)  
  **Predicted** If a buyer's notice states that the next call comes more than 26 months later, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-03-16.  
  **Happened** 2025-11-20, 1452 days later: Communauté d'Agglomération du Niortais, Collecte, transport et valorisation des déchets de bois issus des déchèteries de la CAN. [ted:769453-2025](https://ted.europa.eu/en/notice/-/detail/769453-2025)
- **Saw** 2022-10-10: Centralny Zarząd Służby Więziennej, zakup paliw w systemie sprzedaży bezgotówkowej | Estimated timing for further notices: wrzesień 2025 | parsed window 2025-09-01..2025-09-30 (month) (552090-2022). [source](https://ted.europa.eu/en/notice/-/detail/552090-2022)  
  **Predicted** If a buyer's notice states that the next call comes more than 26 months later, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-12-14.  
  **Happened** 2025-09-15, 1071 days later: Centralny Zarząd Służby Więziennej, Zakup w systemie sprzedaży bezgotówkowej oleju napędowego ON i benzyny bezołowiowej Pb95 w latach 2026-2028 do pojazdów, urządzeń i zbiorników będących na wyposażeniu jednostek organizacyjnych Służby Więziennej. [ted:599401-2025](https://ted.europa.eu/en/notice/-/detail/599401-2025)

Signals with no tender (false alarms): 2023-01-30 Polskie Koleje Państwowe S.A. (59450-2023); 2021-06-04 Grand Paris Seine Ouest (281013-2021); 2022-02-10 commune de blanc mesnil (72978-2022).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824567-2026](https://ted.europa.eu/en/notice/-/detail/824567-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
