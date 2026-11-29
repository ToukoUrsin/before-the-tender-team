# PARTIAL: TED next-notice field (day, month or quarter stated), buyers in BEL

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: hit rate (11%, 95% interval 4.6% to 23% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.34 (95% interval 0.40 to 4.50) over a baseline of 7.7%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 2.20 (95% interval 0.52 to 9.29) over a baseline of 4.3%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 77 in the file, 47 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 5 of 47 (95% interval 4.6% to 23%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.7% (organisation level; after the signal: 11%; n=47) |
| Baseline 2: matched organisations without the signal | 4.3% (177 control organisations) |
| Same organisations, same length of time just before the signal | 13% |
| Lift over random days | 1.34 (95% interval 0.40 to 4.50) |
| Lift over matched organisations | 2.20 (95% interval 0.52 to 9.29) |
| Lead time (signal to tender) | median 1137.0 days; middle half 936.0 to 1445.0; 100% at least 30 days ahead (n=5) |
| Real tenders in scope | 2227; caught 18 (0.8%); missed 2209 |
| Of those in Viran's dataset | 38 in scope, 0 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 48 | 2.1% (1) | 0.1% (3 of 2227) | 0.50 |
| balanced | 90 | 47 | 11% (5) | 0.8% (18 of 2227) | 1.34 |
| wide | 270 | 37 | 16% (6) | 1.4% (30 of 2227) | 1.21 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 47 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 4.6% to 23% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.34 (95% interval 0.40 to 4.50) over a baseline of 7.7%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 2.20 (95% interval 0.52 to 9.29) over a baseline of 4.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1137.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-05-30: before 6.1% (2 of 33), after 21% (3 of 14)

## Leakage
- Signals with any linked tender: 12. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 77.

## Out of time
- cut 2022-05-30: before 6.1% (2 of 33), after 21% (3 of 14). Holds.

## Organisations
- 46 organisations in the signals, 46 found as buyers in the corpus (13 exact name, 0 by name inside name, 0 by key words, 33 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-17: SCK CEN, Accord-cadre: Operateur décontamination nucléaire et entretien des masques | Estimated timing for further notices: Mai 2024 | parsed window 2024-05-01..2024-05-31 (month) (645789-2021). [source](https://ted.europa.eu/en/notice/-/detail/645789-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-08-14.  
  **Happened** 2024-07-10, 936 days later: SCK CEN, Raamovereenkomst: dienstverlening door operatoren. [ted:412207-2024](https://ted.europa.eu/en/notice/-/detail/412207-2024)
- **Saw** 2022-05-18: SCK CEN, Accord cadre avec plusieurs parties: Fourniture des tableaux de distribution et de commande électriques | Estimated timing for further notices: avril 2026 | parsed window 2026-04-01..2026-04-30 (month) (264659-2022). [source](https://ted.europa.eu/en/notice/-/detail/264659-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-07-14.  
  **Happened** 2026-05-20, 1463 days later: SCK•CEN, DC Power Converters Bi-polar for MYRRHA Phase I (MINERVA) 100 MeV proton LINAC. [ted:344077-2026](https://ted.europa.eu/en/notice/-/detail/344077-2026)
- **Saw** 2022-06-03: Collège Saint-Guibert, Marché public de service : Nettoyage de bâtiments scolaires | Estimated timing for further notices: Avril 2026 | parsed window 2026-04-01..2026-04-30 (month) (299938-2022). [source](https://ted.europa.eu/en/notice/-/detail/299938-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-07-14.  
  **Happened** 2026-05-18, 1445 days later: Collège Saint-Guibert, Marché public de service : Nettoyage de bâtiments scolaires. [ted:334733-2026](https://ted.europa.eu/en/notice/-/detail/334733-2026)
- **Saw** 2023-02-27: Université Libre de Bruxelles, Entretien maintenance téléphonie et interphonie | Estimated timing for further notices: Délai en mois : 12 mois 3 reconductions annuelles possibles Date de début prévue : 1 mai 2023 Date de fin prévue : 30 avril 2024 Il y a trois reconductions annuelles possibles. | parsed window 2023-05-01..2023-05 (119870-2023). [source](https://ted.europa.eu/en/notice/-/detail/119870-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-08-14.  
  **Happened** 2023-04-07, 39 days later: Université Libre de Bruxelles, Maintenance des systèmes de téléphonie et d'interphonie. [ted:206490-2023](https://ted.europa.eu/en/notice/-/detail/206490-2023)
- **Saw** 2023-05-12: VZW Samenaankoop AZO, Raamovereenkomst voor levering van 100% electriciteit en aardgas voor de leden van VZW Samenaankoop AZO | Estimated timing for further notices: 05/2026 | parsed window 2026-05-01..2026-05-31 (month) (283741-2023). [source](https://ted.europa.eu/en/notice/-/detail/283741-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-08-14.  
  **Happened** 2026-06-22, 1137 days later: VZW Samenaankoop AZO, Een raamovereenkomst voor de levering van enerzijds 100% groene elektriciteit, injectie (perceel 1) en aardgas (perceel 2). [ted:427138-2026](https://ted.europa.eu/en/notice/-/detail/427138-2026)

Signals with no tender (false alarms): 2023-01-27 Opdrachtencentrale vzw (56548-2023); 2021-05-04 IVAGO (222910-2021); 2022-02-14 SCK CEN (78898-2022).
Tenders with no signal (misses): [ted:820630-2026](https://ted.europa.eu/en/notice/-/detail/820630-2026) 2026-11-26; [ted:818843-2026](https://ted.europa.eu/en/notice/-/detail/818843-2026) 2026-11-25; [ted:819481-2026](https://ted.europa.eu/en/notice/-/detail/819481-2026) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
