# PARTIAL: A tender ends with no winner, all sectors

**Idea.** A tender that ends without a winner (cancelled, no offers, all offers rejected, budget too small) leaves the need in place, so the buyer comes back with a new call.
**Rule.** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms) in which no lot got a winner

**Verdict: PARTIAL.** fails: lead time (median 21.0 days (need 30))

| | |
|---|---|
| Signals | 6000 in the file, 6000 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 58%: 3485 of 6000 (95% interval 57% to 59%) |
| Baseline 1: same organisations, random days away from the signal's own window | 34% (organisation level; after the signal: 58%; n=6000) |
| Baseline 2: matched organisations without the signal | 13% (8263 control organisations) |
| Same organisations, same length of time just before the signal | 53% |
| Lift over random days | 1.73 (95% interval 1.66 to 1.80) |
| Lift over matched organisations | 4.47 (95% interval 4.17 to 4.79) |
| Lead time (signal to tender) | median 21.0 days; middle half 7.0 to 57.0; 41% at least 30 days ahead (n=3485) |
| Real tenders in scope | 288192; caught 21905 (7.6%); missed 266287 |
| Of those in Viran's dataset | 4067 in scope, 253 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 6000 | 49% (2940) | 4.5% (13001 of 288192) | 1.90 |
| balanced | 180 | 6000 | 58% (3485) | 7.6% (21905 of 288192) | 1.73 |
| wide | 365 | 3884 | 66% (2578) | 12% (33446 of 288192) | 1.56 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6000 scoreable signals (need 30)
- PASS **hit rate**: 58%, 95% interval 57% to 59% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.73 (95% interval 1.66 to 1.80) over a baseline of 34%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.47 (95% interval 4.17 to 4.79) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 21.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-12-23: before 57% (2416 of 4216), after 60% (1069 of 1784)

## Leakage
- Signals with any linked tender: 4039. Tender on or before the signal (and none after): 0. Same procedure as the signal: 50. Share not ahead: 0.3%.
- Hits inside 7 days: 830 (24%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 6000.

## Out of time
- cut 2025-12-23: before 57% (2416 of 4216), after 60% (1069 of 1784). Holds.

## Organisations
- 3967 organisations in the signals, 3967 found as buyers in the corpus (3967 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-06-06: Královéhradecký kraj, Result notice with no winner: Dostavba budovy OKB a nástavba provozně technického objektu v Oblastní nemocnici Trutnov a.s. - dodávka kovového nábytku. [source](https://ted.europa.eu/en/notice/-/detail/367400-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) within 180 days. Window closes 2025-12-03.  
  **Happened** 2025-06-13, 7 days later: Královéhradecký kraj, ZZS KHK – výstavba výjezdového stanoviště v Jičíně – vnitřní vybavení. [ted:383758-2025](https://ted.europa.eu/en/notice/-/detail/383758-2025)
- **Saw** 2025-07-23: Město Bílina, Result notice with no winner: Instalace FVE na objektech a pozemku Města Bíliny. [source](https://ted.europa.eu/en/notice/-/detail/481358-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) within 180 days. Window closes 2026-01-19.  
  **Happened** 2025-11-12, 112 days later: Město Bílina, Instalace FVE na objektech a pozemku Města Bíliny. [ted:748886-2025](https://ted.europa.eu/en/notice/-/detail/748886-2025)
- **Saw** 2025-10-13: Akademia Górniczo-Hutnicza im. Stanisława Staszica w Krakowie, Result notice with no winner: dostawa spektrofotometrów - DE-dzp.272-156/25. [source](https://ted.europa.eu/en/notice/-/detail/672184-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) within 180 days. Window closes 2026-04-11.  
  **Happened** 2025-11-03, 21 days later: Akademia Górniczo-Hutnicza im. Stanisława Staszica w Krakowie, Dostawa analizatora widma dla WIMiIP KC-DE-zp.272-641/25. [ted:724428-2025](https://ted.europa.eu/en/notice/-/detail/724428-2025)
- **Saw** 2026-03-30: Valsts izglītības attīstības aģentūra, Result notice with no winner: Elektroinstrumentu un mērinstrumentu piegāde Valmieras tehnikumam. [source](https://ted.europa.eu/en/notice/-/detail/217689-2026)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) within 180 days. Window closes 2026-09-26.  
  **Happened** 2026-04-01, 2 days later: Valsts izglītības attīstības aģentūra, Elektroinstrumentu un mērinstrumentu piegāde Valmieras tehnikumam. [ted:225491-2026](https://ted.europa.eu/en/notice/-/detail/225491-2026)
- **Saw** 2026-05-18: TenneT TSO GmbH, Result notice with no winner: Rahmenvertrag - Ausführung von Sekundärkonstruktionsleistungen. [source](https://ted.europa.eu/en/notice/-/detail/335754-2026)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) within 180 days. Window closes 2026-11-14.  
  **Happened** 2026-07-14, 57 days later: TenneT TSO GmbH, COSMOS - Instandhaltung von verfahrenstechnischen Systemen an DC-Netzanlagen der TenneT TSO GmbH. [ted:486737-2026](https://ted.europa.eu/en/notice/-/detail/486737-2026)

Signals with no tender (false alarms): 2025-01-02 МИНИ МАРИЦА - ИЗТОК ЕАД; 2025-06-05 ДЪРЖАВНО ПРЕДПРИЯТИЕ "РАДИОАКТИВНИ ОТПАДЪЦИ" ДП; 2025-12-04 Gmina Rabka-Zdrój.
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
