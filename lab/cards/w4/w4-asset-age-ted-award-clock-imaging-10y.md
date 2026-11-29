# DEAD: Asset age from the buyer's own past award: CT, MRI and radiotherapy units, 10 years on

**Idea.** The buyer's own award notice is the birth certificate of the asset: 10 years later it is due for replacement.
**Rule.** If a buyer's TED award notice shows it bought CT, MRI and radiotherapy units, expect its call for the same class (same first five CPV digits) within one year either side of the 10th anniversary of that award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices 2006-2023 (Commission TED CSV open data) 

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.02, interval 0.84 to 1.24, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1012 in the file, 870 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 191 of 870 (95% interval 19% to 25%) |
| Baseline 1: same organisations, random days away from the signal's own window | 21% (organisation level; after the signal: 22%; n=747) |
| Baseline 2: matched organisations without the signal | 20% (481 control organisations) |
| Same organisations, same length of time just before the signal | 24% |
| Lift over random days | 1.02 (95% interval 0.84 to 1.24) |
| Lift over matched organisations | 1.14 (95% interval 0.95 to 1.37) |
| Lead time (signal to tender) | median 199.0 days; middle half 58.5 to 398.0; 85% at least 30 days ahead (n=191) |
| Real tenders in scope | 1384; caught 516 (37%); missed 868 |
| Of those in Viran's dataset | 20 in scope, 2 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 870 | 19% (162) | 29% (406 of 1384) | 0.97 |
| balanced | 365 | 870 | 22% (191) | 37% (516 of 1384) | 1.02 |
| wide | 730 | 602 | 27% (160) | 47% (656 of 1384) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 870 scoreable signals (need 30)
- PASS **hit rate**: 22%, 95% interval 19% to 25% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.02 (95% interval 0.84 to 1.24) over a baseline of 21%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.14 (95% interval 0.95 to 1.37) over a baseline of 20%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 199.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-12-10: before 20% (124 of 610), after 26% (67 of 260)

## Leakage
- Signals with any linked tender: 258. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 9 (4.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1012.

## Out of time
- cut 2023-12-10: before 20% (124 of 610), after 26% (67 of 260). Holds.

## Organisations
- 780 organisations in the signals, 659 found as buyers in the corpus (505 exact name, 100 by name inside name, 54 by key words, 0 by national id); 121 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-05-02: Health Service Executive, CT, MRI and radiotherapy units (award notice of 2012-05-02, CPV 33151000). [source](https://ted.europa.eu/en/notice/-/detail/140964-2012)  
  **Predicted** If a buyer's TED award notice shows it bought CT, MRI and radiotherapy units, expect its call for the same class (same first five CPV digits) within one year either side of the 10th anniversary of that award. Window closes 2023-05-02.  
  **Happened** 2021-11-17, 199 days later: Health Service Executive (HSE), DPS for Radiotherapy & Associated Equipment. [ted:586462-2021](https://ted.europa.eu/en/notice/-/detail/586462-2021)
- **Saw** 2021-08-30: Samodzielny Publiczny Zespół Zakładów Opieki Zdrowotnej, Dostawa i montaż wielorzędowego tomografu komputerowego wraz z przebudową pomieszczeń do Samodzielnego Publicznego Zespołu Zakładów Opieki Zdrowotnej w Przysusz (award notice of 2012-08-30, CPV 33115000). [source](https://ted.europa.eu/en/notice/-/detail/278180-2012)  
  **Predicted** If a buyer's TED award notice shows it bought CT, MRI and radiotherapy units, expect its call for the same class (same first five CPV digits) within one year either side of the 10th anniversary of that award. Window closes 2023-08-30.  
  **Happened** 2021-09-15, 16 days later: Samodzielny Publiczny Zespół Zakładów Opieki Zdrowotnej w Pionkach im. Lecha i Marii Kaczyńskich - Pary Prezydenckiej, Zakup tomografu komputerowego. [ted:465414-2021](https://ted.europa.eu/en/notice/-/detail/465414-2021)
- **Saw** 2021-09-18: Centrum Onkologii Instytut im. M. Skłodowskiej-Curie Oddział w Krakowie, Tomograf komputerowy - Dostawa; instalacja; uruchomienie wraz z przeszkoleniem. (award notice of 2012-09-18, CPV 33115000). [source](https://ted.europa.eu/en/notice/-/detail/296880-2012)  
  **Predicted** If a buyer's TED award notice shows it bought CT, MRI and radiotherapy units, expect its call for the same class (same first five CPV digits) within one year either side of the 10th anniversary of that award. Window closes 2023-09-18.  
  **Happened** 2021-11-15, 58 days later: Białostockie Centrum Onkologii im. M. Skłodowskiej-Curie w Białymstoku, Dostawa tomografu komputerowego. [ted:581873-2021](https://ted.europa.eu/en/notice/-/detail/581873-2021)
- **Saw** 2023-12-20: Region Midtjylland; Indkøb & Medicoteknik, CT, MRI and radiotherapy units (award notice of 2014-12-19, CPV 33115100). [source](https://ted.europa.eu/en/notice/-/detail/436029-2014)  
  **Predicted** If a buyer's TED award notice shows it bought CT, MRI and radiotherapy units, expect its call for the same class (same first five CPV digits) within one year either side of the 10th anniversary of that award. Window closes 2025-12-19.  
  **Happened** 2025-09-05, 625 days later: Region Midtjylland, CT scannere til Viborg og Horsens. [ted:580348-2025](https://ted.europa.eu/en/notice/-/detail/580348-2025)
- **Saw** 2024-02-12: Oblastní nemocnice Náchod a.s., CT, MRI and radiotherapy units (award notice of 2015-02-11, CPV 33115000). [source](https://ted.europa.eu/en/notice/-/detail/51959-2015)  
  **Predicted** If a buyer's TED award notice shows it bought CT, MRI and radiotherapy units, expect its call for the same class (same first five CPV digits) within one year either side of the 10th anniversary of that award. Window closes 2026-02-11.  
  **Happened** 2025-03-06, 388 days later: Oblastní nemocnice Náchod a.s., Dodávka CT – výpočetní tomograf, injektor kontrastní látky a pomocná hrazda pacienta pro Nemocnici Rychnov nad Kněžnou. [ted:147632-2025](https://ted.europa.eu/en/notice/-/detail/147632-2025)

Signals with no tender (false alarms): 2021-01-04 Salzburger Landeskliniken Betriebsgesellschaft mbH; 2022-07-04 Wojewódzki Szpital Specjalistyczny im. F. Chopina; 2023-10-09 Orasul Panciu.
Tenders with no signal (misses): [ted:821414-2026](https://ted.europa.eu/en/notice/-/detail/821414-2026) 2026-11-26; [ted:822025-2026](https://ted.europa.eu/en/notice/-/detail/822025-2026) 2026-11-26; [ted:818981-2026](https://ted.europa.eu/en/notice/-/detail/818981-2026) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
