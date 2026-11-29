# DEAD: Asset age from the buyer's own past award: ambulances, 9 years on

**Idea.** The buyer's own award notice is the birth certificate of the asset: 9 years later it is due for replacement.
**Rule.** If a buyer's TED award notice shows it bought ambulances, expect its call for the same class (same first five CPV digits) within one year either side of the 9th anniversary of that award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices 2006-2023 (Commission TED CSV open data) 

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.00, interval 0.83 to 1.20, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 493 in the file, 445 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 37%: 163 of 445 (95% interval 32% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 36% (organisation level; after the signal: 36%; n=387) |
| Baseline 2: matched organisations without the signal | 50% (345 control organisations) |
| Same organisations, same length of time just before the signal | 40% |
| Lift over random days | 1.00 (95% interval 0.83 to 1.20) |
| Lift over matched organisations | 0.74 (95% interval 0.63 to 0.86) |
| Lead time (signal to tender) | median 204.0 days; middle half 76.5 to 371.0; 88% at least 30 days ahead (n=163) |
| Real tenders in scope | 850; caught 443 (52%); missed 407 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 445 | 32% (142) | 43% (363 of 850) | 0.99 |
| balanced | 365 | 445 | 37% (163) | 52% (443 of 850) | 1.00 |
| wide | 730 | 330 | 40% (131) | 70% (597 of 850) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 445 scoreable signals (need 30)
- PASS **hit rate**: 37%, 95% interval 32% to 41% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.83 to 1.20) over a baseline of 36%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.74 (95% interval 0.63 to 0.86) over a baseline of 50%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 204.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-10-08: before 37% (115 of 311), after 36% (48 of 134)

## Leakage
- Signals with any linked tender: 191. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (3.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 493.

## Out of time
- cut 2023-10-08: before 37% (115 of 311), after 36% (48 of 134). Does not hold.

## Organisations
- 381 organisations in the signals, 341 found as buyers in the corpus (263 exact name, 66 by name inside name, 12 by key words, 0 by national id); 40 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-27: Rettungszweckverband „Südwestsachsen“ als Rechtsnachfolger des Rettungszweckverband Westsachsen; Breithauptstr. 3/5; 08056 Zwickau, Lieferung von 12 Grundfahrzeugen; geeignet zum Ausbau als Krankentransportwagen gemäß DIN EN 1789 / Typ A2; davon 9 Fahrzeuge in Mittelhochdachausführung mit la (award notice of 2013-02-27, CPV 34114121). [source](https://ted.europa.eu/en/notice/-/detail/80803-2013)  
  **Predicted** If a buyer's TED award notice shows it bought ambulances, expect its call for the same class (same first five CPV digits) within one year either side of the 9th anniversary of that award. Window closes 2023-02-27.  
  **Happened** 2022-02-23, 361 days later: Rettungszweckverband Südwestsachsen, KFZ_2022. [ted:97724-2022](https://ted.europa.eu/en/notice/-/detail/97724-2022)
- **Saw** 2022-06-23: Zdravotnická záchranná služba Pardubického kraje, ambulances (award notice of 2014-06-23, CPV 34114122). [source](https://ted.europa.eu/en/notice/-/detail/213622-2014)  
  **Predicted** If a buyer's TED award notice shows it bought ambulances, expect its call for the same class (same first five CPV digits) within one year either side of the 9th anniversary of that award. Window closes 2024-06-22.  
  **Happened** 2023-01-13, 204 days later: Zdravotnická záchranná služba Pardubického kraje, ZZS Pardubického kraje - vozidla RV 2023. [ted:21856-2023](https://ted.europa.eu/en/notice/-/detail/21856-2023)
- **Saw** 2022-08-12: Stadt Münster – Zentrales Justiziariat, Fahrgestell für 4 Notarzteinsatzfahrzeuge (award notice of 2014-08-12, CPV 34114100). [source](https://ted.europa.eu/en/notice/-/detail/278473-2014)  
  **Predicted** If a buyer's TED award notice shows it bought ambulances, expect its call for the same class (same first five CPV digits) within one year either side of the 9th anniversary of that award. Window closes 2024-08-11.  
  **Happened** 2024-02-28, 565 days later: Stadt Münster, Beschaffung von Krankentransportwagen Typ C (RTW). [ted:121176-2024](https://ted.europa.eu/en/notice/-/detail/121176-2024)
- **Saw** 2024-05-19: Wojewódzka Stacja Pogotowia Ratunkowego w Szczecinie, Dostawa ambulansów szt. 15 (award notice of 2016-05-19, CPV 34114100). [source](https://ted.europa.eu/en/notice/-/detail/174154-2016)  
  **Predicted** If a buyer's TED award notice shows it bought ambulances, expect its call for the same class (same first five CPV digits) within one year either side of the 9th anniversary of that award. Window closes 2026-05-19.  
  **Happened** 2024-06-05, 17 days later: Stacja Pogotowia Ratunkowego, Dostawa ambulansów drogowych typu C wraz ze sprzętem medycznym.. [ted:331318-2024](https://ted.europa.eu/en/notice/-/detail/331318-2024)
- **Saw** 2024-08-08: Zdravotnická záchranná služba hl. m. Prahy, ambulances (award notice of 2016-08-08, CPV 34114121). [source](https://ted.europa.eu/en/notice/-/detail/279294-2016)  
  **Predicted** If a buyer's TED award notice shows it bought ambulances, expect its call for the same class (same first five CPV digits) within one year either side of the 9th anniversary of that award. Window closes 2026-08-08.  
  **Happened** 2024-10-23, 76 days later: Zdravotnická záchranná služba hl. m. Prahy, Evakuační a zotavovací vozidlo pro MU – 1 ks. [ted:642807-2024](https://ted.europa.eu/en/notice/-/detail/642807-2024)

Signals with no tender (false alarms): 2021-01-09 Nyköpings kommun; 2022-05-08 Serviço de Saúde da Região Autónoma da Madeira EPE; 2023-09-10 Stadt Köln 37/Berufsfeuerwehr.
Tenders with no signal (misses): [ted:821895-2026](https://ted.europa.eu/en/notice/-/detail/821895-2026) 2026-11-26; [ted:822521-2026](https://ted.europa.eu/en/notice/-/detail/822521-2026) 2026-11-26; [ted:823007-2026](https://ted.europa.eu/en/notice/-/detail/823007-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
