# DEAD: EU: architect call for a named building, then the works call

**Idea.** A buyer tenders the design of a building it names; the works call for that building follows.
**Rule.** If a buyer publishes a call for architectural design services naming a building, expect a works call from the same buyer naming the same building within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (design contest notices; architectural service notices, CPV 712)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.87, interval 0.79 to 0.95, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 19757 in the file, 12649 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 1391 of 12649 (95% interval 10% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 11%; n=7001) |
| Baseline 2: matched organisations without the signal | 0.7% (4871 control organisations) |
| Same organisations, same length of time just before the signal | 12% |
| Lift over random days | 0.87 (95% interval 0.79 to 0.95) |
| Lift over matched organisations | 14.91 (95% interval 12.11 to 18.37) |
| Lead time (signal to tender) | median 434.0 days; middle half 203.0 to 598.0; 91% at least 30 days ahead (n=1391) |
| Real tenders in scope | 193337; caught 7309 (3.8%); missed 186028 |
| Of those in Viran's dataset | 567 in scope, 35 caught |

## What to tune: how long we wait for the works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 16154 | 6.1% (990) | 2.0% (3807 of 193337) | 0.71 |
| balanced | 730 | 12649 | 11% (1391) | 3.8% (7309 of 193337) | 0.87 |
| wide | 1095 | 9109 | 15% (1362) | 5.5% (10614 of 193337) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 12649 scoreable signals (need 30)
- PASS **hit rate**: 11%, 95% interval 10% to 12% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.87 (95% interval 0.79 to 0.95) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 14.91 (95% interval 12.11 to 18.37) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 434.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-10-31: before 7.4% (654 of 8867), after 19% (737 of 3782)

## Leakage
- Signals with any linked tender: 4095. Tender on or before the signal (and none after): 0. Same procedure as the signal: 18. Share not ahead: 0.3%.
- Hits inside 7 days: 35 (2.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 19745.

## Out of time
- cut 2023-10-31: before 7.4% (654 of 8867), after 19% (737 of 3782). Holds.

## Organisations
- 8562 organisations in the signals, 8562 found as buyers in the corpus (8562 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-06: Max-Planck-Gesellschaft , GV-Bauabteilung, MPI für molekulare Pflanzenphysiologie-Erweiterung Gewächshausanlage-Objektplanung LPH 3-9. [source](https://ted.europa.eu/en/notice/-/detail/74895-2023)  
  **Predicted** If a buyer publishes a call for architectural design services naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2025-02-05.  
  **Happened** 2024-04-15, 434 days later: Max-Planck-Gesellschaft , GV-Bauabteilung, Neubau Klimakammerzentrum am MPI für Molekulare Pflanzenphysiologie in Potsdam - Gerüstarbeiten. [ted:221938-2024](https://ted.europa.eu/en/notice/-/detail/221938-2024)
- **Saw** 2023-05-30: Nitriansky samosprávny kraj, „Most ev. č. 1474-002 cez hlavný kanál Stará Gúta - Lándor“ – projektová dokumentácia. [source](https://ted.europa.eu/en/notice/-/detail/320079-2023)  
  **Predicted** If a buyer publishes a call for architectural design services naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2025-05-29.  
  **Happened** 2025-01-17, 598 days later: Nitriansky samosprávny kraj, „Prestavba budovy internátu Obchodnej akadémie Zlaté Moravce na nájomné byty“. [ted:33305-2025](https://ted.europa.eu/en/notice/-/detail/33305-2025)
- **Saw** 2023-07-07: Helsingin kaupunki, kaupunkiympäristön toimiala, Hankesuunnittelu ja optio kokonaissuunnittelusta, uudisrakennus, Helsinki Lassila, Heka Lassila Hopeatie 14-16 ER ja LPA-tontille tehtävät rakennukset. [source](https://ted.europa.eu/en/notice/-/detail/411292-2023)  
  **Predicted** If a buyer publishes a call for architectural design services naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2025-07-06.  
  **Happened** 2024-01-26, 203 days later: Helsingin kaupunki, kaupunkiympäristön toimiala, Pohjois-Pasilan koulu ja päiväkoti, vuokrahanke. [ted:54750-2024](https://ted.europa.eu/en/notice/-/detail/54750-2024)
- **Saw** 2023-11-27: Talsu novada pašvaldība, Būvuzraudzība Vilkmuižas ezera apkārtnes labiekārtošanas 1. kārtas būvdarbiem. [source](https://ted.europa.eu/en/notice/-/detail/719777-2023)  
  **Predicted** If a buyer publishes a call for architectural design services naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2025-11-26.  
  **Happened** 2024-01-10, 44 days later: Talsu novada pašvaldība, Vilkmuižas ezera apkārtnes labiekārtošanas 1. kārta. [ted:15917-2024](https://ted.europa.eu/en/notice/-/detail/15917-2024)
- **Saw** 2024-05-13: Klaipėdos rajono savivaldybės administracija, P-2024/10343, Mokslo paskirties pastato lopšelio-darželio Karaliaus Mindaugo g. 36, Gargždų m., Klaipėdos r. sav., statybos techninis projektas (žemės sklypo kadastrinis Nr. 5520/0011:318). [source](https://ted.europa.eu/en/notice/-/detail/281631-2024)  
  **Predicted** If a buyer publishes a call for architectural design services naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2026-05-13.  
  **Happened** 2026-03-23, 679 days later: Klaipėdos rajono savivaldybės administracija, Mokslo paskirties, lopšelio–darželio pastato, visuomeninių negyvenamųjų pastatų grupės, Karaliaus Mindaugo g. 36, Gargždų m., Klaipėdos r. sav., statybos darbai.. [ted:198052-2026](https://ted.europa.eu/en/notice/-/detail/198052-2026)

Signals with no tender (false alarms): 2021-01-04 Zagorski vodovod d.o.o.; 2022-04-15 Transpordiamet; 2023-08-01 Stadtverwaltung Wittenberge.
Tenders with no signal (misses): [ted:824578-2026](https://ted.europa.eu/en/notice/-/detail/824578-2026) 2026-11-27; [ted:824597-2026](https://ted.europa.eu/en/notice/-/detail/824597-2026) 2026-11-27; [ted:824615-2026](https://ted.europa.eu/en/notice/-/detail/824615-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
