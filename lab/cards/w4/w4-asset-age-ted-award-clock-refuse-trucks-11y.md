# PARTIAL: Asset age from the buyer's own past award: refuse and road maintenance trucks, 11 years on

**Idea.** The buyer's own award notice is the birth certificate of the asset: 11 years later it is due for replacement.
**Rule.** If a buyer's TED award notice shows it bought refuse and road maintenance trucks, expect its call for the same class (same first five CPV digits) within one year either side of the 11th anniversary of that award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices 2006-2023 (Commission TED CSV open data) 

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.15 (95% interval 1.01 to 1.30) over a baseline of 28%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.81 (95% interval 0.73 to 0.90) over a baseline of 42%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 1612 in the file, 1214 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 401 of 1214 (95% interval 30% to 36%) |
| Baseline 1: same organisations, random days away from the signal's own window | 28% (organisation level; after the signal: 32%; n=1081) |
| Baseline 2: matched organisations without the signal | 42% (719 control organisations) |
| Same organisations, same length of time just before the signal | 31% |
| Lift over random days | 1.15 (95% interval 1.01 to 1.30) |
| Lift over matched organisations | 0.81 (95% interval 0.73 to 0.90) |
| Lead time (signal to tender) | median 214.0 days; middle half 80.0 to 424.0; 90% at least 30 days ahead (n=401) |
| Real tenders in scope | 2051; caught 953 (46%); missed 1098 |
| Of those in Viran's dataset | 7 in scope, 2 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1214 | 28% (345) | 37% (752 of 2051) | 1.11 |
| balanced | 365 | 1214 | 33% (401) | 46% (953 of 2051) | 1.15 |
| wide | 730 | 849 | 38% (324) | 58% (1196 of 2051) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1214 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 30% to 36% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.15 (95% interval 1.01 to 1.30) over a baseline of 28%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.81 (95% interval 0.73 to 0.90) over a baseline of 42%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 214.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-11-29: before 33% (281 of 850), after 33% (120 of 364)

## Leakage
- Signals with any linked tender: 475. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 10 (2.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1612.

## Out of time
- cut 2023-11-29: before 33% (281 of 850), after 33% (120 of 364). Holds.

## Organisations
- 1316 organisations in the signals, 963 found as buyers in the corpus (728 exact name, 162 by name inside name, 73 by key words, 0 by national id); 353 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-11: Mesto Tvrdošín; Mestský úrad Tvrdošín, refuse and road maintenance trucks (award notice of 2011-02-11, CPV 34144511). [source](https://ted.europa.eu/en/notice/-/detail/50577-2011)  
  **Predicted** If a buyer's TED award notice shows it bought refuse and road maintenance trucks, expect its call for the same class (same first five CPV digits) within one year either side of the 11th anniversary of that award. Window closes 2023-02-11.  
  **Happened** 2022-04-11, 424 days later: Mesto Tvrdošín, Technické vybavenie pre stredisko triedeného zberu a kompostáreň Tvrdošín. [ted:188734-2022](https://ted.europa.eu/en/notice/-/detail/188734-2022)
- **Saw** 2022-06-20: Kristianstads Renhållnings Aktiebolag, refuse and road maintenance trucks (award notice of 2012-06-20, CPV 34144511). [source](https://ted.europa.eu/en/notice/-/detail/194585-2012)  
  **Predicted** If a buyer's TED award notice shows it bought refuse and road maintenance trucks, expect its call for the same class (same first five CPV digits) within one year either side of the 11th anniversary of that award. Window closes 2024-06-19.  
  **Happened** 2023-01-20, 214 days later: Kristianstads Renhållnings Aktiebolag, Upphandling av 1-facks renhållningsfordon till Kristianstads Renhållnings AB (2023). [ted:37658-2023](https://ted.europa.eu/en/notice/-/detail/37658-2023)
- **Saw** 2023-02-26: Miejskie Przedsiębiorstwo Oczyszczania w m. st. Warszawie sp. z o.o., refuse and road maintenance trucks (award notice of 2013-02-26, CPV 34144511). [source](https://ted.europa.eu/en/notice/-/detail/67818-2013)  
  **Predicted** If a buyer's TED award notice shows it bought refuse and road maintenance trucks, expect its call for the same class (same first five CPV digits) within one year either side of the 11th anniversary of that award. Window closes 2025-02-25.  
  **Happened** 2023-05-17, 80 days later: Miejskie Przedsiębiorstwo Oczyszczania w m.st. Warszawie sp. z o.o., Dostawa i serwis fabrycznie nowych pojazdów bezpylnych oraz szkolenia w zakresie przewidzianym przez Zamawiającego. [ted:294994-2023](https://ted.europa.eu/en/notice/-/detail/294994-2023)
- **Saw** 2023-10-23: Technické služby Havlíčkův Brod, refuse and road maintenance trucks (award notice of 2013-10-22, CPV 34144511). [source](https://ted.europa.eu/en/notice/-/detail/358564-2013)  
  **Predicted** If a buyer's TED award notice shows it bought refuse and road maintenance trucks, expect its call for the same class (same first five CPV digits) within one year either side of the 11th anniversary of that award. Window closes 2025-10-22.  
  **Happened** 2025-06-10, 596 days later: Technické služby Havlíčkův Brod, Dodávka nízkoemisního svozového vozidla s lisovací nástavbou. [ted:369686-2025](https://ted.europa.eu/en/notice/-/detail/369686-2025)
- **Saw** 2024-06-27: Przedsiębiorstwo Gospodarki Komunalnej Sp. z o.o., refuse and road maintenance trucks (award notice of 2014-06-27, CPV 34144511). [source](https://ted.europa.eu/en/notice/-/detail/220822-2014)  
  **Predicted** If a buyer's TED award notice shows it bought refuse and road maintenance trucks, expect its call for the same class (same first five CPV digits) within one year either side of the 11th anniversary of that award. Window closes 2026-06-27.  
  **Happened** 2024-07-26, 29 days later: Miejskie Przedsiębiorstwo Gospodarki Komunalnej Sp. z o.o., Dostawa dwóch samochodów używanych do wywozu nieczystości, zasilanych CNG. [ted:449138-2024](https://ted.europa.eu/en/notice/-/detail/449138-2024)

Signals with no tender (false alarms): 2021-01-04 Stad Hamont-Achel; 2022-05-30 Consorcio para la Gestión de Residuos Sólidos en Asturias; 2023-10-31 Depónia Hulladékkezelő és Településtisztasági Korlátolt Felelősségű Társaság.
Tenders with no signal (misses): [ted:820747-2026](https://ted.europa.eu/en/notice/-/detail/820747-2026) 2026-11-26; [ted:821117-2026](https://ted.europa.eu/en/notice/-/detail/821117-2026) 2026-11-26; [ted:821726-2026](https://ted.europa.eu/en/notice/-/detail/821726-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
