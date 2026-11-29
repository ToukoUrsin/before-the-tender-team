# PARTIAL: A direct award bridges the time until the new tender

**Idea.** An interim contract awarded without a tender 'until the new procedure is completed' names the buyer, the object and the fact that a call is due.
**Rule.** If a direct-award notice says the award bridges the time until a new tender, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED (Tenders Electronic Daily), all contract modification notices and direct-award notices 2023-01-02..2026-11-27 from the bulk packages, full-text classified in 24 languages

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.41 (95% interval 1.11 to 1.79) over a baseline of 16%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 1924 in the file, 571 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 23%: 133 of 571 (95% interval 20% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | 16% (organisation level; after the signal: 23%; n=571) |
| Baseline 2: matched organisations without the signal | 3.8% (3646 control organisations) |
| Same organisations, same length of time just before the signal | 30% |
| Lift over random days | 1.41 (95% interval 1.11 to 1.79) |
| Lift over matched organisations | 6.10 (95% interval 3.94 to 9.43) |
| Lead time (signal to tender) | median 80.0 days; middle half 32.0 to 178.0; 75% at least 30 days ahead (n=133) |
| Real tenders in scope | 207818; caught 591 (0.3%); missed 207227 |
| Of those in Viran's dataset | 1833 in scope, 1 caught |

## What to tune: how explicit the notice is about the new tender
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["until-wording, call already out"] | 168 | 49% (82) | 0.2% (461 of 207818) | 1.07 |
| balanced | ["until-wording, call already out", "until-wording, no call yet"] | 571 | 23% (133) | 0.3% (591 of 207818) | 1.41 |
| wide | ["until-wording, call already out", "until-wording, no call yet", "new tender only mentioned"] | 1326 | 22% (297) | 0.6% (1288 of 207818) | 1.23 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 571 scoreable signals (need 30)
- PASS **hit rate**: 23%, 95% interval 20% to 27% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.41 (95% interval 1.11 to 1.79) over a baseline of 16%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 6.10 (95% interval 3.94 to 9.43) over a baseline of 3.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 80.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-12: before 24% (96 of 401), after 22% (37 of 170)

## Leakage
- Signals with any linked tender: 402. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (3.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1924.

## Out of time
- cut 2024-12-12: before 24% (96 of 401), after 22% (37 of 170). Holds.

## Organisations
- 1360 organisations in the signals, 1360 found as buyers in the corpus (485 exact name, 0 by name inside name, 0 by key words, 875 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-07: UNIWERSYTECKI SZPITAL KLINICZNY IM JANA MIKULICZA - RADECKIEGO WE WROCŁAWIU, Direct award to bridge until the new tender ("do momentu rozstrzygnięcia nowej procedury przetargowej"): Dostawa sprzętu specjalistycznego dla Kliniki Chirurgii Urazowej  i Chirurgii Ręki oraz dla Kliniki Ortopedii i Traumatologii Ruchu (Endoprotezy) (339126-2023). [source](https://ted.europa.eu/en/notice/-/detail/339126-2023)  
  **Predicted** If a direct-award notice says the award bridges the time until a new tender, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2024-06-06.  
  **Happened** 2024-03-28, 295 days later: UNIWERSYTECKI SZPITAL KLINICZNY IM JANA MIKULICZA - RADECKIEGO WE WROCŁAWIU, Dostawa specjalistycznego sprzętu medycznego dla Kliniki Ortopedii, Traumatologii Narządu Ruchu i Chirurgii Ręki. [ted:186444-2024](https://ted.europa.eu/en/notice/-/detail/186444-2024)
- **Saw** 2023-08-04: AOK PLUS - Die Gesundheitskasse für Sachsen und Thüringen, Direct award to bridge until the new tender ("interimsvereinbarung"): Interimsvereinbarung Druck- und Kuvertierdienstleistungen (473372-2023). [source](https://ted.europa.eu/en/notice/-/detail/473372-2023)  
  **Predicted** If a direct-award notice says the award bridges the time until a new tender, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2024-08-03.  
  **Happened** 2023-09-05, 32 days later: AOK PLUS - Die Gesundheitskasse für Sachsen und Thüringen, Interimsvergabe "Druck- und Kuvertierdienstleistungen". [ted:535417-2023](https://ted.europa.eu/en/notice/-/detail/535417-2023)
- **Saw** 2024-04-22: Landesamt für Umwelt, Direct award to bridge until the new tender ("bis zur zuschlagserteilung"): Erfassen des Status der Knoblauchkröte Pelobates fuscus, der Schlingnatter Coronella austriaca sowie der Kreuzkröte Epidalea calamita in Stichprobengebieten im  (238542-2024). [source](https://ted.europa.eu/en/notice/-/detail/238542-2024)  
  **Predicted** If a direct-award notice says the award bridges the time until a new tender, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2025-04-22.  
  **Happened** 2024-10-17, 178 days later: Landesamt für Umwelt, Erfassen des Status der Knoblauchkröte Pelobates fuscus in Stichprobengebieten im Land Brandenburg. [ted:630125-2024](https://ted.europa.eu/en/notice/-/detail/630125-2024)
- **Saw** 2024-04-22: Szpital Uniwersytecki im. K.Marcinkowskiego w Zielonej Górze sp. z o.o., Direct award to bridge until the new tender ("do czasu rozstrzygnięcia postępowania"): LA.261.17.2024 - Sukcesywne dostawy leków refundowanych (237286-2024). [source](https://ted.europa.eu/en/notice/-/detail/237286-2024)  
  **Predicted** If a direct-award notice says the award bridges the time until a new tender, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2025-04-22.  
  **Happened** 2024-05-02, 10 days later: Szpital Uniwersytecki im. K.Marcinkowskiego w Zielonej Górze sp. z o.o., Sukcesywne dostawy leków refundowanych. [ted:259677-2024](https://ted.europa.eu/en/notice/-/detail/259677-2024)
- **Saw** 2024-12-24: Land Berlin, vertreten durch das Landesamt für Flüchtlingsangelegenheiten, Direct award to bridge until the new tender ("interimsweise"): Betriebsleistungen für Flüchtlingsunterkünfte 85311000-2 (792968-2024). [source](https://ted.europa.eu/en/notice/-/detail/792968-2024)  
  **Predicted** If a direct-award notice says the award bridges the time until a new tender, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2025-12-24.  
  **Happened** 2025-03-14, 80 days later: Land Berlin, vertreten durch das Landesamt für Flüchtlingsangelegenheiten, Betriebsleistungen für Flüchtlingsunterkünfte 85311000-2. [ted:166313-2025](https://ted.europa.eu/en/notice/-/detail/166313-2025)

Signals with no tender (false alarms): 2023-01-02 SERVICIUL DE AMBULANTA JUDETEAN PRAHOVA (404-2023); 2023-10-13 Deutsche Rentenversicherung Bund Betriebswirtschaftlicher Service (618662-2023); 2024-11-14 ARD ZDF Deutschlandradio Beitragsservice (695066-2024).
Tenders with no signal (misses): [ted:824573-2026](https://ted.europa.eu/en/notice/-/detail/824573-2026) 2026-11-27; [ted:824577-2026](https://ted.europa.eu/en/notice/-/detail/824577-2026) 2026-11-27; [ted:824597-2026](https://ted.europa.eu/en/notice/-/detail/824597-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
