# DEAD: Asset age from the buyer's own past award: buses, 15 years on

**Idea.** The buyer's own award notice is the birth certificate of the asset: 15 years later it is due for replacement.
**Rule.** If a buyer's TED award notice shows it bought buses, expect its call for the same class (same first five CPV digits) within one year either side of the 15th anniversary of that award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices 2006-2023 (Commission TED CSV open data) 

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.96, interval 0.84 to 1.11, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1283 in the file, 799 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 35%: 280 of 799 (95% interval 32% to 38%) |
| Baseline 1: same organisations, random days away from the signal's own window | 37% (organisation level; after the signal: 35%; n=690) |
| Baseline 2: matched organisations without the signal | 49% (443 control organisations) |
| Same organisations, same length of time just before the signal | 35% |
| Lift over random days | 0.96 (95% interval 0.84 to 1.11) |
| Lift over matched organisations | 0.74 (95% interval 0.66 to 0.84) |
| Lead time (signal to tender) | median 251.5 days; middle half 101.5 to 437.5; 90% at least 30 days ahead (n=280) |
| Real tenders in scope | 1416; caught 817 (58%); missed 599 |
| Of those in Viran's dataset | 6 in scope, 0 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 799 | 30% (241) | 46% (649 of 1416) | 0.98 |
| balanced | 365 | 799 | 35% (280) | 58% (817 of 1416) | 0.96 |
| wide | 730 | 567 | 42% (241) | 73% (1029 of 1416) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 799 scoreable signals (need 30)
- PASS **hit rate**: 35%, 95% interval 32% to 38% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.96 (95% interval 0.84 to 1.11) over a baseline of 37%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.74 (95% interval 0.66 to 0.84) over a baseline of 49%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 251.5 days (need 30)
- FAIL **holds after the cut date**: cut 2023-11-17: before 36% (202 of 560), after 33% (78 of 239)

## Leakage
- Signals with any linked tender: 349. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 7 (2.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1283.

## Out of time
- cut 2023-11-17: before 36% (202 of 560), after 33% (78 of 239). Does not hold.

## Organisations
- 964 organisations in the signals, 606 found as buyers in the corpus (388 exact name, 137 by name inside name, 81 by key words, 0 by national id); 358 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-04-02: Guaguas Municipales; S.A., buses (award notice of 2008-04-02, CPV 34121100). [source](https://ted.europa.eu/en/notice/-/detail/89775-2008)  
  **Predicted** If a buyer's TED award notice shows it bought buses, expect its call for the same class (same first five CPV digits) within one year either side of the 15th anniversary of that award. Window closes 2024-04-01.  
  **Happened** 2022-05-02, 30 days later: Guaguas Municipales S.A., Suministro de cuatro autobuses eléctricos de doce metros en el marco del Plan de Recuperación, Transformación y Resiliencia- “financiado por la Unión Europea - NextGenerationEU" (PRTR C01.|01.P01). [ted:231194-2022](https://ted.europa.eu/en/notice/-/detail/231194-2022)
- **Saw** 2022-06-06: Aachener Straßenbahn und Energieversorgungs AG; Neuköllner Str. 1; 52068 Aachen - vertreten durch die Energieversorgungs- und Verkehrsgesellschaft mbH Aachen; Neuköllner Str. 1; 52068 Aachen, buses (award notice of 2008-06-06, CPV 34121200). [source](https://ted.europa.eu/en/notice/-/detail/147096-2008)  
  **Predicted** If a buyer's TED award notice shows it bought buses, expect its call for the same class (same first five CPV digits) within one year either side of the 15th anniversary of that award. Window closes 2024-06-05.  
  **Happened** 2022-09-14, 100 days later: Aachener Straßenbahn- und Energieversorgungs AG (ASEAG) vertreten durch die Energieversorgungs- und Verkehrsgesellschaft (EVA) Aachen, Kleinbusse mit Elektroantrieb. [ted:502301-2022](https://ted.europa.eu/en/notice/-/detail/502301-2022)
- **Saw** 2023-03-31: "Miejskie Przedsiębiorstwo Komunikacyjne -Lublin- Spółka z ograniczoną odpowiedzialnością", buses (award notice of 2009-03-30, CPV 34121400). [source](https://ted.europa.eu/en/notice/-/detail/90403-2009)  
  **Predicted** If a buyer's TED award notice shows it bought buses, expect its call for the same class (same first five CPV digits) within one year either side of the 15th anniversary of that award. Window closes 2025-03-30.  
  **Happened** 2024-06-07, 434 days later: Miejskie Przedsiębiorstwo Komunikacyjne - Lublin - Spółka z ograniczoną odpowiedzialnością, Dostawa 20 miejskich autobusów wodorowych klasy maxi. [ted:337679-2024](https://ted.europa.eu/en/notice/-/detail/337679-2024)
- **Saw** 2023-08-10: Demmelmair Omnibusbetrieb GmbH & Co. KG, buses (award notice of 2009-08-09, CPV 34121100). [source](https://ted.europa.eu/en/notice/-/detail/223127-2009)  
  **Predicted** If a buyer's TED award notice shows it bought buses, expect its call for the same class (same first five CPV digits) within one year either side of the 15th anniversary of that award. Window closes 2025-08-09.  
  **Happened** 2025-03-18, 586 days later: Josef Demmelmair Omnibusbetrieb GmbH & Co. KG, Los 1 Lieferung von 11 Niederfluromnibussen + 5 Optionen mit Energierückgewinnungssystem - Hybrid
Los 2 Lieferung von 3 Niederflur-Linienbussen Low Entry + 5 Optionen mit Energierückgewinnungssystem - Hybrid. [ted:174324-2025](https://ted.europa.eu/en/notice/-/detail/174324-2025)
- **Saw** 2024-07-07: Stadtverkehr Schwabach GmbH, buses (award notice of 2010-07-07, CPV 34121100). [source](https://ted.europa.eu/en/notice/-/detail/202272-2010)  
  **Predicted** If a buyer's TED award notice shows it bought buses, expect its call for the same class (same first five CPV digits) within one year either side of the 15th anniversary of that award. Window closes 2026-07-07.  
  **Happened** 2025-03-14, 250 days later: Stadtverkehr Schwabach GmbH, Lieferung von 2 12 Meter-Niederflur-Elektro-Bussen. [ted:168547-2025](https://ted.europa.eu/en/notice/-/detail/168547-2025)

Signals with no tender (false alarms): 2021-01-04 Dopravní podnik města Brna; a.s.; 2022-08-06 Stadtwerke Verkehrsgesellschaft Frankfurt am Main mbH; 2023-10-03 Bottenschein Reisen Gmbh u. Co. Kg.
Tenders with no signal (misses): [ted:820318-2026](https://ted.europa.eu/en/notice/-/detail/820318-2026) 2026-11-25; [ted:816375-2026](https://ted.europa.eu/en/notice/-/detail/816375-2026) 2026-11-24; [ted:811021-2026](https://ted.europa.eu/en/notice/-/detail/811021-2026) 2026-11-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
