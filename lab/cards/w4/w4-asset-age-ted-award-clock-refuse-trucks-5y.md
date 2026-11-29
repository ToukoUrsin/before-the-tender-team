# DEAD: Asset age from the buyer's own past award: refuse and road maintenance trucks, 5 years on

**Idea.** The buyer's own award notice is the birth certificate of the asset: 5 years later it is due for replacement.
**Rule.** If a buyer's TED award notice shows it bought refuse and road maintenance trucks, expect its call for the same class (same first five CPV digits) within one year either side of the 5th anniversary of that award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices 2006-2023 (Commission TED CSV open data) 

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.95, interval 0.88 to 1.03, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1969 in the file, 1875 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 40%: 759 of 1875 (95% interval 38% to 43%) |
| Baseline 1: same organisations, random days away from the signal's own window | 42% (organisation level; after the signal: 40%; n=1732) |
| Baseline 2: matched organisations without the signal | 45% (806 control organisations) |
| Same organisations, same length of time just before the signal | 43% |
| Lift over random days | 0.95 (95% interval 0.88 to 1.03) |
| Lift over matched organisations | 0.91 (95% interval 0.84 to 0.97) |
| Lead time (signal to tender) | median 236.0 days; middle half 89.5 to 415.0; 90% at least 30 days ahead (n=759) |
| Real tenders in scope | 3418; caught 1640 (48%); missed 1778 |
| Of those in Viran's dataset | 5 in scope, 2 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1875 | 35% (649) | 38% (1294 of 3418) | 0.94 |
| balanced | 365 | 1875 | 40% (759) | 48% (1640 of 3418) | 0.95 |
| wide | 730 | 1359 | 48% (650) | 62% (2117 of 3418) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1875 scoreable signals (need 30)
- PASS **hit rate**: 40%, 95% interval 38% to 43% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.95 (95% interval 0.88 to 1.03) over a baseline of 42%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.91 (95% interval 0.84 to 0.97) over a baseline of 45%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 236.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-07-02: before 41% (563 of 1359), after 38% (196 of 516)

## Leakage
- Signals with any linked tender: 905. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 20 (2.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1969.

## Out of time
- cut 2023-07-02: before 41% (563 of 1359), after 38% (196 of 516). Does not hold.

## Organisations
- 1594 organisations in the signals, 1504 found as buyers in the corpus (1297 exact name, 162 by name inside name, 45 by key words, 0 by national id); 90 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-07-01: Δήμος Νέας Φιλαδέλφειας - Νέας Χαλκηδόνας, refuse and road maintenance trucks (award notice of 2018-07-01, CPV 34144512). [source](https://ted.europa.eu/en/notice/-/detail/47219-2018)  
  **Predicted** If a buyer's TED award notice shows it bought refuse and road maintenance trucks, expect its call for the same class (same first five CPV digits) within one year either side of the 5th anniversary of that award. Window closes 2024-06-30.  
  **Happened** 2023-02-22, 236 days later: ΔΗΜΟΣ ΝΕΑΣ ΦΙΛΑΔΕΛΦΕΙΑΣ - ΝΕΑΣ ΧΑΛΚΗΔΟΝΑΣ, «ΠΡΟΜΗΘΕΙΑ ΟΧΗΜΑΤΩΝ ΚΑΙ ΜΗΧΑΝΗΜΑΤΩΝ ΓΙΑ ΤΙΣ ΑΝΑΓΚΕΣ ΤΟΥ ΔΗΜΟΥ». [ted:110754-2023](https://ted.europa.eu/en/notice/-/detail/110754-2023)
- **Saw** 2022-07-01: Gminny Zakład Usług Komunalnych Kolbudy Sp. z o.o., Dostawa dwóch fabrycznie nowych pojazdów specjalistycznych typu śmieciarka z zabudową dwukomorową, z finansowaniem w formie leasingu operacyjnego (award notice of 2018-07-01, CPV 34144511). [source](https://ted.europa.eu/en/notice/-/detail/142300-2018)  
  **Predicted** If a buyer's TED award notice shows it bought refuse and road maintenance trucks, expect its call for the same class (same first five CPV digits) within one year either side of the 5th anniversary of that award. Window closes 2024-06-30.  
  **Happened** 2024-02-19, 598 days later: Gminny Zakład Usług Komunalnych Kolbudy Sp. z o.o., Dostawpojazdu specjalistycznego typu śmieciarka z zabudową dwukomorową, z finansowaniem w formie leasingu operacyjnego. [ted:102072-2024](https://ted.europa.eu/en/notice/-/detail/102072-2024)
- **Saw** 2023-07-02: Gelsendienste, KKM (award notice of 2019-07-01, CPV 34144430). [source](https://ted.europa.eu/en/notice/-/detail/559415-2019)  
  **Predicted** If a buyer's TED award notice shows it bought refuse and road maintenance trucks, expect its call for the same class (same first five CPV digits) within one year either side of the 5th anniversary of that award. Window closes 2025-07-01.  
  **Happened** 2023-09-29, 89 days later: GELSENDIENSTE, Beschaffung von drei knickgelenkten Geräteträgern mit Kehrsaugfunktion der "3,5 t-Klasse". [ted:586213-2023](https://ted.europa.eu/en/notice/-/detail/586213-2023)
- **Saw** 2023-07-02: Serveis Mediambientals de la Selva Nora; S. A., Vehículo recolector de residuos bicompartimentado de entre 18 y 21 mSUP 3 (award notice of 2019-07-01, CPV 34144512). [source](https://ted.europa.eu/en/notice/-/detail/126565-2019)  
  **Predicted** If a buyer's TED award notice shows it bought refuse and road maintenance trucks, expect its call for the same class (same first five CPV digits) within one year either side of the 5th anniversary of that award. Window closes 2025-07-01.  
  **Happened** 2024-08-20, 415 days later: Serveis Mediambientals de la Selva, NORA S.A., Alquiler temporal de vehiculos para la recogida y tratamiento de residuos y limpieza viaria. [ted:498309-2024](https://ted.europa.eu/en/notice/-/detail/498309-2024)
- **Saw** 2024-07-01: Tega S.A., Contract tripartit de vânzare-cumpărare (award notice of 2020-07-01, CPV 34144512). [source](https://ted.europa.eu/en/notice/-/detail/79726-2020)  
  **Predicted** If a buyer's TED award notice shows it bought refuse and road maintenance trucks, expect its call for the same class (same first five CPV digits) within one year either side of the 5th anniversary of that award. Window closes 2026-07-01.  
  **Happened** 2024-07-31, 30 days later: TEGA S.A., Achiziționare de 1 (una) vehicul de curatat strazi si trotuare pentru dotarea parcului de utilaje al SC TEGA SA
	Capacitate  min.5 mc – max 6  mc. [ted:460227-2024](https://ted.europa.eu/en/notice/-/detail/460227-2024)

Signals with no tender (false alarms): 2021-07-01 Morlaix Communauté; 2022-07-01 Lincolnshire County Council; 2023-07-02 Primăria Municipiului Făgăraș.
Tenders with no signal (misses): [ted:826158-2026](https://ted.europa.eu/en/notice/-/detail/826158-2026) 2026-11-27; [ted:820747-2026](https://ted.europa.eu/en/notice/-/detail/820747-2026) 2026-11-26; [ted:821117-2026](https://ted.europa.eu/en/notice/-/detail/821117-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
