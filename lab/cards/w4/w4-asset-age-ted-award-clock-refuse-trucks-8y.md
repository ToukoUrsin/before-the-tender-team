# DEAD: Asset age from the buyer's own past award: refuse and road maintenance trucks, 8 years on

**Idea.** The buyer's own award notice is the birth certificate of the asset: 8 years later it is due for replacement.
**Rule.** If a buyer's TED award notice shows it bought refuse and road maintenance trucks, expect its call for the same class (same first five CPV digits) within one year either side of the 8th anniversary of that award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices 2006-2023 (Commission TED CSV open data) 

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.94, interval 0.85 to 1.04, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1632 in the file, 1365 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 37%: 499 of 1365 (95% interval 34% to 39%) |
| Baseline 1: same organisations, random days away from the signal's own window | 39% (organisation level; after the signal: 36%; n=1185) |
| Baseline 2: matched organisations without the signal | 42% (818 control organisations) |
| Same organisations, same length of time just before the signal | 39% |
| Lift over random days | 0.94 (95% interval 0.85 to 1.04) |
| Lift over matched organisations | 0.87 (95% interval 0.79 to 0.96) |
| Lead time (signal to tender) | median 216.0 days; middle half 86.0 to 371.0; 92% at least 30 days ahead (n=499) |
| Real tenders in scope | 2609; caught 1139 (44%); missed 1470 |
| Of those in Viran's dataset | 4 in scope, 0 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1365 | 32% (438) | 34% (889 of 2609) | 0.97 |
| balanced | 365 | 1365 | 37% (499) | 44% (1139 of 2609) | 0.94 |
| wide | 730 | 969 | 42% (409) | 58% (1520 of 2609) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1365 scoreable signals (need 30)
- PASS **hit rate**: 37%, 95% interval 34% to 39% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.94 (95% interval 0.85 to 1.04) over a baseline of 39%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.87 (95% interval 0.79 to 0.96) over a baseline of 42%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 216.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-11-18: before 36% (340 of 957), after 39% (159 of 408)

## Leakage
- Signals with any linked tender: 606. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 12 (2.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1632.

## Out of time
- cut 2023-11-18: before 36% (340 of 957), after 39% (159 of 408). Does not hold.

## Organisations
- 1306 organisations in the signals, 1071 found as buyers in the corpus (862 exact name, 146 by name inside name, 63 by key words, 0 by national id); 235 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-09-18: Uždaroji akcinė bendrovė „Kauno švara“, refuse and road maintenance trucks (award notice of 2014-09-18, CPV 34144430). [source](https://ted.europa.eu/en/notice/-/detail/321073-2014)  
  **Predicted** If a buyer's TED award notice shows it bought refuse and road maintenance trucks, expect its call for the same class (same first five CPV digits) within one year either side of the 8th anniversary of that award. Window closes 2023-09-18.  
  **Happened** 2022-09-23, 370 days later: Uždaroji akcinė bendrovė "Kauno švara", Vakuuminis šlavimo automobilis su elektrine pavara. [ted:517901-2022](https://ted.europa.eu/en/notice/-/detail/517901-2022)
- **Saw** 2022-03-12: Ville de Namur, refuse and road maintenance trucks (award notice of 2015-03-12, CPV 34144430). [source](https://ted.europa.eu/en/notice/-/detail/92508-2015)  
  **Predicted** If a buyer's TED award notice shows it bought refuse and road maintenance trucks, expect its call for the same class (same first five CPV digits) within one year either side of the 8th anniversary of that award. Window closes 2024-03-11.  
  **Happened** 2022-10-14, 216 days later: Ville de Namur, Fourniture et livraison d'une balayeuse de voirie compacte. [ted:562526-2022](https://ted.europa.eu/en/notice/-/detail/562526-2022)
- **Saw** 2022-11-24: Ayuntamiento de San Bartolomé, refuse and road maintenance trucks (award notice of 2015-11-24, CPV 34144511). [source](https://ted.europa.eu/en/notice/-/detail/419710-2015)  
  **Predicted** If a buyer's TED award notice shows it bought refuse and road maintenance trucks, expect its call for the same class (same first five CPV digits) within one year either side of the 8th anniversary of that award. Window closes 2024-11-23.  
  **Happened** 2024-06-20, 574 days later: Alcaldía del Ayuntamiento de San Bartolomé de Lanzarote, Suministro de dos camiones recolectores compactadores de carga trasera de 23 metros cúbicos para la prestación del Servicio Municipal de Recogida de Residuos.. [ted:366401-2024](https://ted.europa.eu/en/notice/-/detail/366401-2024)
- **Saw** 2024-07-01: Stadtverwaltung Frankenthal (Pfalz), Lieferung eines Hochdruck-Spülfahrzeugs. (award notice of 2017-07-01, CPV 34144410). [source](https://ted.europa.eu/en/notice/-/detail/122186-2017)  
  **Predicted** If a buyer's TED award notice shows it bought refuse and road maintenance trucks, expect its call for the same class (same first five CPV digits) within one year either side of the 8th anniversary of that award. Window closes 2026-07-01.  
  **Happened** 2024-09-25, 86 days later: Stadtverwaltung Frankenthal (Pfalz), Abfallsammelfahrzeug für Rest- und Bioabfall. [ted:577060-2024](https://ted.europa.eu/en/notice/-/detail/577060-2024)
- **Saw** 2024-07-01: EDG Entsorgung Dortmund GmbH, Niederflurfahrgestelle für Abfallsammelfahrzeuge inkl. Servicevertrag (award notice of 2017-07-01, CPV 34144511). [source](https://ted.europa.eu/en/notice/-/detail/287394-2017)  
  **Predicted** If a buyer's TED award notice shows it bought refuse and road maintenance trucks, expect its call for the same class (same first five CPV digits) within one year either side of the 8th anniversary of that award. Window closes 2026-07-01.  
  **Happened** 2024-08-05, 35 days later: EDG Entsorgung Dortmund GmbH, Lieferung  von zwei vollelektrisch angetriebenen Kompaktkehrmaschinen. [ted:468229-2024](https://ted.europa.eu/en/notice/-/detail/468229-2024)

Signals with no tender (false alarms): 2021-01-07 Gullspångs kommun; 2022-05-25 Община Тервел; 2023-08-31 Communauté d'agglomération du Val de Fensch.
Tenders with no signal (misses): [ted:826158-2026](https://ted.europa.eu/en/notice/-/detail/826158-2026) 2026-11-27; [ted:820747-2026](https://ted.europa.eu/en/notice/-/detail/820747-2026) 2026-11-26; [ted:821117-2026](https://ted.europa.eu/en/notice/-/detail/821117-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
