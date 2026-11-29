# PARTIAL: Germany: municipal budget plans (Haushaltsplan) that name a fire or rescue vehicle

**Idea.** A German town or county budget plan lists each planned vehicle by type (HLF 20, Drehleiter, Rettungswagen ...) with money per year; the EU-wide call for that vehicle follows months later.
**Rule.** If a German municipal or county budget plan names a fire or rescue vehicle type with money, expect a TED call for that vehicle type from the same body within 540 days of the day the plan was public.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Haushaltsplan / Investitionsprogramm PDFs on municipal websites and council information systems

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.08 (95% interval 0.74 to 1.56) over a baseline of 18%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-07-25: before 18% (31 of 171), after 21% (15 of 70))

| | |
|---|---|
| Signals | 246 in the file, 241 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 46 of 241 (95% interval 15% to 25%) |
| Baseline 1: same organisations, random days away from the signal's own window | 18% (organisation level; after the signal: 19%; n=241) |
| Baseline 2: matched organisations without the signal | 7.5% (145 control organisations) |
| Same organisations, same length of time just before the signal | 19% |
| Lift over random days | 1.08 (95% interval 0.74 to 1.56) |
| Lift over matched organisations | 2.49 (95% interval 1.50 to 4.13) |
| Lead time (signal to tender) | median 182.0 days; middle half 128.8 to 294.0; 91% at least 30 days ahead (n=46) |
| Real tenders in scope | 452; caught 54 (12%); missed 398 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the vehicle call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 243 | 15% (36) | 10.0% (45 of 452) | 1.21 |
| balanced | 540 | 241 | 19% (46) | 12% (54 of 452) | 1.08 |
| wide | 730 | 181 | 24% (44) | 15% (70 of 452) | 1.29 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 241 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 15% to 25% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.08 (95% interval 0.74 to 1.56) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.49 (95% interval 1.50 to 4.13) over a baseline of 7.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 182.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-07-25: before 18% (31 of 171), after 21% (15 of 70)

## Leakage
- Signals with any linked tender: 61. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 2. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-07-25: before 18% (31 of 171), after 21% (15 of 70). Does not hold.

## Organisations
- 67 organisations in the signals, 65 found as buyers in the corpus (63 exact name, 2 by name inside name, 0 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-17: Stadt Medebach, Haushaltsplan 2022 names Tanklöschfahrzeug (TLF): "- Neubeschaffung TLF Medebach: insgesamt 330.000,00 €, davon 50% in 2023: 165.000,00 €" (p. 436). [source](https://www.medebach.de/fileadmin/user_upload/Stadt/Verwaltung/Haushalt_Jahresabschluss/Haushalt-2022-Medebach.pdf#page=436)  
  **Predicted** If a German municipal or county budget plan names a fire or rescue vehicle type with money, expect a TED call for that vehicle type from the same body within 540 days of the day the plan was public. Window closes 2023-06-10.  
  **Happened** 2022-10-07, 294 days later: Stadtverwaltung Medebach, 2022-09-30/1-FW-Medebach-TLF-3000. [ted:547113-2022](https://ted.europa.eu/en/notice/-/detail/547113-2022)
- **Saw** 2022-01-26: Stadt Willich, Haushaltsplan 2022 names Rettungswagen (RTW): "7.030070  RTW  140.000,00  460.000,00  0  0  600.000,00" (p. 45). [source](https://www.stadt-willich.de/system/files/2023-03/Haushaltsplan_2022_digital.pdf#page=45)  
  **Predicted** If a German municipal or county budget plan names a fire or rescue vehicle type with money, expect a TED call for that vehicle type from the same body within 540 days of the day the plan was public. Window closes 2023-07-20.  
  **Happened** 2022-06-03, 128 days later: Stadt Willich, Der Bürgermeister, RTW Willich. [ted:296337-2022](https://ted.europa.eu/en/notice/-/detail/296337-2022)
- **Saw** 2024-12-16: Verbandsgemeinde Vallendar, Haushaltsplan 2025 names Tanklöschfahrzeug (TLF): "12600 Feuerwehr: Tanklöschfahrzeug TLF 3.000 LZ Vallendar -Teilbetrag-  200.000 €  350.000 €  350.000 €" (p. 15). [source](https://www.vg-vallendar.de/rathaus-und-buergerservice/haushaltsplaene/hh-vg.vallendar.2025.genehmigt-1.pdf?cid=bx1#page=15)  
  **Predicted** If a German municipal or county budget plan names a fire or rescue vehicle type with money, expect a TED call for that vehicle type from the same body within 540 days of the day the plan was public. Window closes 2026-06-09.  
  **Happened** 2025-06-16, 182 days later: Verbandsgemeinde Vallendar, Beschaffung eines Tanklöschfahrzeuges 3000 (TLF 3000) für die Freiwillige Feuerwehr der Verbandsgemeinde Vallendar. [ted:388249-2025](https://ted.europa.eu/en/notice/-/detail/388249-2025)
- **Saw** 2025-03-06: Rhein-Sieg-Kreis, Haushaltsplan 2025 names Rettungswagen (RTW): "Rettungstransportwagen (RTW)  2.115.000  772.500  1.625.000  2.184.000  1.967.000  1.737.000  148" (p. 68). [source](https://www.rhein-sieg-kreis.de/vv/ressourcen/medien/downloads/Dezernat_1/Amt_20_-_Amt_fuer_Finanzwesen/Haushaltsplan-Entwurf-2025-2026-digital.pdf#page=68)  
  **Predicted** If a German municipal or county budget plan names a fire or rescue vehicle type with money, expect a TED call for that vehicle type from the same body within 540 days of the day the plan was public. Window closes 2026-08-28.  
  **Happened** 2025-04-14, 39 days later: Rhein-Sieg-Kreis, Lieferung von 9 Krankenkraftwagen gem. DIN EN 1789 - Typ C (RTW). [ted:241032-2025](https://ted.europa.eu/en/notice/-/detail/241032-2025)
- **Saw** 2025-03-21: Stadt Oldenburg, Haushaltsplan 2025 names Hilfeleistungslöschgruppenfahrzeug (HLF): "I10.121006.510 HLF 20 Ausbildung  450.000  450.000" (p. 24). [source](https://www.oldenburg.de/fileadmin/oldenburg/Benutzer/Dateien/20_Controlling_und_Finanzen/200_Finanzen/Haushalt_2025/Investitionsprogramm.pdf#page=24)  
  **Predicted** If a German municipal or county budget plan names a fire or rescue vehicle type with money, expect a TED call for that vehicle type from the same body within 540 days of the day the plan was public. Window closes 2026-09-12.  
  **Happened** 2026-05-20, 425 days later: Stadt Oldenburg (Oldb), Beladungssatz für drei Hilfeleistungslöschgruppenfahrzeuge. [ted:346141-2026](https://ted.europa.eu/en/notice/-/detail/346141-2026)

Signals with no tender (false alarms): 2022-12-15 Gemeinde Wachtendonk; 2021-12-14 Kreis Höxter; 2025-02-20 Samtgemeinde Horneburg.
Tenders with no signal (misses): [ted:812840-2026](https://ted.europa.eu/en/notice/-/detail/812840-2026) 2026-11-23; [ted:813682-2026](https://ted.europa.eu/en/notice/-/detail/813682-2026) 2026-11-23; [ted:810671-2026](https://ted.europa.eu/en/notice/-/detail/810671-2026) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
