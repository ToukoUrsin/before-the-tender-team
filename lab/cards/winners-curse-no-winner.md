# PARTIAL: TED: a lot closes with no winner -> same buyer relaunches the same object

**Idea.** When a buyer's result notice says a lot got no winner, the same buyer publishes a new call for the same object within 90 days.
**Rule.** If a TED result notice reports a lot with no winner, expect a new competition notice from the same buyer in the same CPV group (3 digits) with the same title start within 90 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms) in Viran's dataset sample (hf/notices.parquet, source ted), lot result BT-142 = no winner

**Verdict: PARTIAL.** fails: lead time (median 29.0 days (need 30))

| | |
|---|---|
| Signals | 857 in the file, 395 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 30%: 119 of 395 (95% interval 26% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.8% (organisation level; after the signal: 30%; n=395) |
| Baseline 2: matched organisations without the signal | 0.7% (2015 control organisations) |
| Same organisations, same length of time just before the signal | 19% |
| Lift over random days | 3.83 (95% interval 2.65 to 5.53) |
| Lift over matched organisations | 38.55 (95% interval 12.59 to 118.02) |
| Lead time (signal to tender) | median 29.0 days; middle half 11.0 to 48.0; 50% at least 30 days ahead (n=119) |
| Real tenders in scope | 50207; caught 347 (0.7%); missed 49860 |
| Of those in Viran's dataset | 2581 in scope, 127 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 683 | 14% (94) | 0.3% (152 of 50207) | 3.57 |
| balanced | 90 | 395 | 30% (119) | 0.7% (347 of 50207) | 3.83 |
| wide | 180 | 238 | 36% (86) | 0.9% (460 of 50207) | 3.89 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 395 scoreable signals (need 30)
- PASS **hit rate**: 30%, 95% interval 26% to 35% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.83 (95% interval 2.65 to 5.53) over a baseline of 7.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 38.55 (95% interval 12.59 to 118.02) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.5% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 29.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-06-19: before 28% (80 of 281), after 34% (39 of 114)

## Leakage
- Signals with any linked tender: 195. Tender on or before the signal (and none after): 0. Same procedure as the signal: 3. Share not ahead: 1.5%.
- Hits inside 7 days: 22 (18%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 857.

## Out of time
- cut 2026-06-19: before 28% (80 of 281), after 34% (39 of 114). Holds.

## Organisations
- 613 organisations in the signals, 594 found as buyers in the corpus (198 exact name, 2 by name inside name, 0 by key words, 394 by national id); 19 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-02-05: Landesamt für Umwelt (LfU), Deutschland – Dienstleistungen im Umweltschutz – Monitoring Fließgewässer Makrozoobenthos 2026 bis 2028 | lot result codes: clos-nw,selec-w | reason (BT-144): no-rece (84156-2026). [source](https://ted.europa.eu/en/notice/-/detail/84156-2026)  
  **Predicted** If a TED result notice reports a lot with no winner, expect a new competition notice from the same buyer in the same CPV group (3 digits) with the same title start within 90 days. Window closes 2026-05-06.  
  **Happened** 2026-02-16, 11 days later: Landesamt für Umwelt, Monitoring Fließgewässer Makrozoobenthos Los 3 2026 bis 2028. [ted:108988-2026](https://ted.europa.eu/en/notice/-/detail/108988-2026)
- **Saw** 2026-02-12: Área Sanitaria da Coruña e Cee - Servicio Gallego de Salud, España – Servicios de limpieza de edificios – Servicio de limpieza del Hospital Público de Cee | lot result codes: clos-nw | reason (BT-144): chan-need (102541-2026). [source](https://ted.europa.eu/en/notice/-/detail/102541-2026)  
  **Predicted** If a TED result notice reports a lot with no winner, expect a new competition notice from the same buyer in the same CPV group (3 digits) with the same title start within 90 days. Window closes 2026-05-13.  
  **Happened** 2026-04-22, 69 days later: Área Sanitaria da Coruña e Cee - Servicio Gallego de Salud, Servicio de limpieza del Hospital Público de Cee. [ted:274340-2026](https://ted.europa.eu/en/notice/-/detail/274340-2026) (in Viran's dataset)
- **Saw** 2026-02-23: Sansia Oy, Suomi – Lääketieteelliset kertakäyttötarvikkeet – Vatsaelin- ja keuhkosairauksien endoskopiatoiminnan kertakäyttötuotteet | lot result codes: clos-nw,selec-w | reason (BT-144): other (125121-2026). [source](https://ted.europa.eu/en/notice/-/detail/125121-2026)  
  **Predicted** If a TED result notice reports a lot with no winner, expect a new competition notice from the same buyer in the same CPV group (3 digits) with the same title start within 90 days. Window closes 2026-05-24.  
  **Happened** 2026-02-26, 3 days later: Sansia Oy, Vatsaelin- ja keuhkosairauksien endoskopiatoiminnan kertakäyttötuotteet 2. [ted:136833-2026](https://ted.europa.eu/en/notice/-/detail/136833-2026)
- **Saw** 2026-04-15: Svendborg Kommune, Danmark – Medicinsk udstyr, lægemidler og produkter til personlig pleje – EU-Udbud På indkøb af Forflytningshjælpemidler til et antal KomUdbud-kommuner | lot result codes: clos-nw | reason (BT-144): other (256725-2026). [source](https://ted.europa.eu/en/notice/-/detail/256725-2026)  
  **Predicted** If a TED result notice reports a lot with no winner, expect a new competition notice from the same buyer in the same CPV group (3 digits) with the same title start within 90 days. Window closes 2026-07-14.  
  **Happened** 2026-06-02, 48 days later: Svendborg Kommune, EU-Udbud På indkøb af Forflytningshjælpemidler til et antal KomUdbud-kommuner - Delvist GENUDBUD. [ted:375677-2026](https://ted.europa.eu/en/notice/-/detail/375677-2026) (in Viran's dataset)
- **Saw** 2026-08-13: Magyar Kereskedelmi és Iparkamara, Hungary – Software-related services – Mobil app fejlesztése és üzemeltetése MKIK részére | lot result codes: clos-nw | reason (BT-144): other (560716-2026). [source](https://ted.europa.eu/en/notice/-/detail/560716-2026)  
  **Predicted** If a TED result notice reports a lot with no winner, expect a new competition notice from the same buyer in the same CPV group (3 digits) with the same title start within 90 days. Window closes 2026-11-11.  
  **Happened** 2026-09-11, 29 days later: Magyar Kereskedelmi és Iparkamara, Mobil app fejlesztése és üzemeltetése MKIK részére. [ted:628279-2026](https://ted.europa.eu/en/notice/-/detail/628279-2026)

Signals with no tender (false alarms): 2025-09-19 Hafnarfjordur (615029-2025); 2026-04-07 SZPITAL UNIWERSYTECKI W KRAKOWIE (235627-2026); 2026-06-10 Povrly Copper Industries a.s. (395771-2026).
Tenders with no signal (misses): [ted:824604-2026](https://ted.europa.eu/en/notice/-/detail/824604-2026) 2026-11-27; [ted:824620-2026](https://ted.europa.eu/en/notice/-/detail/824620-2026) 2026-11-27; [ted:824632-2026](https://ted.europa.eu/en/notice/-/detail/824632-2026) 2026-11-27.

## Earlier claim
- {"where": "signals_summary.csv row winners-curse; WRITEUP.md section 3; AUDIT.md section 3", "n_signals": 395, "hit_rate": 0.284, "median_lead_days": 21.5, "baseline": 0.047, "verdict": "PARTIAL", "text": "112/395 (28.4%) same buyer + CPV group + similar title within 90 days, against 17/362 (4.7%) after normal awards; medical and lab 39/101 against 1/52; loose (buyer + CPV group only) 53.7% against 30.4%"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
