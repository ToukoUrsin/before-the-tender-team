# DEAD: Some lots of a tender get no winner, and the buyer then buys without a call

**Idea.** Lots nobody won are small; the buyer may place them directly instead of calling again.
**Rule.** If a buyer's result notice reports no winner for some of the lots, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms) in which some lots got a winner and some did not; tender side: TED award notices without a call

**Verdict: DEAD.** almost never followed by a tender: 1.0% of 6000, interval tops out at 1.3%

| | |
|---|---|
| Signals | 6000 in the file, 6000 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.0%: 62 of 6000 (95% interval 0.8% to 1.3%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.1% (organisation level; after the signal: 1.0%; n=6000) |
| Baseline 2: matched organisations without the signal | 0.0% (2554 control organisations) |
| Same organisations, same length of time just before the signal | 0.4% |
| Lift over random days | 7.15 (95% interval 3.53 to 14.50) |
| Lift over matched organisations | 56.82 (95% interval 8.63 to 374.16) |
| Lead time (signal to tender) | median 37.0 days; middle half 13.2 to 70.8; 55% at least 30 days ahead (n=62) |
| Real tenders in scope | 22102; caught 84 (0.4%); missed 22018 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the award without a call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 6000 | 0.9% (51) | 0.3% (69 of 22102) | 9.33 |
| balanced | 180 | 6000 | 1.0% (62) | 0.4% (84 of 22102) | 7.15 |
| wide | 365 | 4539 | 1.2% (54) | 0.5% (103 of 22102) | 4.20 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6000 scoreable signals (need 30)
- FAIL **hit rate**: 1.0%, 95% interval 0.8% to 1.3% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.15 (95% interval 3.53 to 14.50) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 56.82 (95% interval 8.63 to 374.16) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 3.7% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 37.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-08: before 1.0% (42 of 4204), after 1.1% (20 of 1796)

## Leakage
- Signals with any linked tender: 81. Tender on or before the signal (and none after): 0. Same procedure as the signal: 3. Share not ahead: 3.7%.
- Hits inside 7 days: 8 (13%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 6000.

## Out of time
- cut 2025-10-08: before 1.0% (42 of 4204), after 1.1% (20 of 1796). Holds.

## Organisations
- 3513 organisations in the signals, 3513 found as buyers in the corpus (3513 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-07-17: DEPARTEMENT DE LA HAUTE-SAVOIE, Result notice, some lots without a winner (other reason): Fourniture de matériel de balisage pour les itinéraires de randonnées dans le cadre du Plan Départemental d'Itinéraires de Promenade et de Randonnée (PDIPR). [source](https://ted.europa.eu/en/notice/-/detail/428669-2024)  
  **Predicted** If a buyer's result notice reports no winner for some of the lots, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2025-01-13.  
  **Happened** 2024-07-30, 13 days later: DEPARTEMENT DE LA HAUTE-SAVOIE, Fourniture de matériel de balisage pour les itinéraires de randonnées dans le cadre du Plan Départemental d'Itinéraires de Promenade et de Randonnée (PDIPR) -  Lot n°1 : poteaux et balises en bois. [tednc:456167-2024](https://ted.europa.eu/en/notice/-/detail/456167-2024)
- **Saw** 2024-08-12: Sansia Oy, Result notice, some lots without a winner (several reasons): Hammashuollon instrumentit ja pienlaitteet. [source](https://ted.europa.eu/en/notice/-/detail/483594-2024)  
  **Predicted** If a buyer's result notice reports no winner for some of the lots, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2025-02-08.  
  **Happened** 2024-11-22, 102 days later: Sansia Oy, Hammashuollon instrumentit ja pienlaitteet 2. [tednc:713407-2024](https://ted.europa.eu/en/notice/-/detail/713407-2024)
- **Saw** 2025-06-03: Slovenski državni gozdovi, d. o. o., Result notice, some lots without a winner (all tenders rejected): NSAD 2025: Centralna nabava gozdnega reprodukcijskega materiala
za obdobje 2025 – 2028. [source](https://ted.europa.eu/en/notice/-/detail/356442-2025)  
  **Predicted** If a buyer's result notice reports no winner for some of the lots, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2025-11-30.  
  **Happened** 2025-07-10, 37 days later: Slovenski državni gozdovi, d. o. o., NSAD 2025: Centralna nabava gozdnega reprodukcijskega materiala
za obdobje 2025 – 2028. [tednc:450690-2025](https://ted.europa.eu/en/notice/-/detail/450690-2025)
- **Saw** 2025-06-25: Finnish National Agency for Education, Result notice, some lots without a winner (no tenders received): Regional Teachers Initiative for Africa (RTIA): Technical Expertise for Mozambique. [source](https://ted.europa.eu/en/notice/-/detail/410439-2025)  
  **Predicted** If a buyer's result notice reports no winner for some of the lots, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2025-12-22.  
  **Happened** 2025-07-01, 6 days later: Finnish National Agency for Education, Regional Teachers Initiative for Africa  (RTIA): Technical Expertise for Mozambique - TA 3: Development of dialogue platforms in education sector that involve all relevant actors. [tednc:424309-2025](https://ted.europa.eu/en/notice/-/detail/424309-2025)
- **Saw** 2025-10-02: REGION NORMANDIE - DIRECTION DES BATIMENTS REGIONAUX, Result notice, some lots without a winner (other reason): Amélioration de la performance énergétique des bâtiments du lycée Marie Curie à Vire (14). [source](https://ted.europa.eu/en/notice/-/detail/644627-2025)  
  **Predicted** If a buyer's result notice reports no winner for some of the lots, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2026-03-31.  
  **Happened** 2025-12-11, 70 days later: REGION NORMANDIE - DIRECTION DES BATIMENTS REGIONAUX, Amélioration de la performance énergétique des bâtiments du lycée Marie Curie à Vire (14) - relance lot n°02 &amp;amp; n°05 suite à infructuosité. [tednc:821502-2025](https://ted.europa.eu/en/notice/-/detail/821502-2025)

Signals with no tender (false alarms): 2024-01-04 Beskidzkie Centrum Onkologii- Szpital Miejski im. Jana Pawła II w Bielsku-Białej; 2024-11-28 Wojewódzki Szpital im. Św. Ojca Pio w Przemyślu; 2025-09-05 Politechnika Wrocławska.
Tenders with no signal (misses): [tednc:824707-2026](https://ted.europa.eu/en/notice/-/detail/824707-2026) 2026-11-27; [tednc:824739-2026](https://ted.europa.eu/en/notice/-/detail/824739-2026) 2026-11-27; [tednc:824858-2026](https://ted.europa.eu/en/notice/-/detail/824858-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4fd-nocall-awards.jsonl (177178 tenders). Thresholds: lab/bench.py, top of file.
