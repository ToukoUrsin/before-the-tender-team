# DEAD: TED: a planning-services notice for medical or lab technology

**Idea.** A hospital or institute that tenders planning services for medical or laboratory technology will tender the equipment itself later.
**Rule.** If a buyer publishes a planning-services notice for medical or lab technology, expect its competition notice for medical, laboratory or lab-furniture equipment within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Local TED mirror: planning-services notices (CPV 71) whose text names medical-technology or lab planning (e.g. 'Fachplanung Medizintechnik', 'Anlagengruppe 7', 'Laborplanung'), text-checked by the earlier script

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.04, interval 0.74 to 1.46, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 491 in the file, 273 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 65 of 273 (95% interval 19% to 29%) |
| Baseline 1: same organisations, random days away from the signal's own window | 23% (organisation level; after the signal: 24%; n=212) |
| Baseline 2: matched organisations without the signal | 35% (392 control organisations) |
| Same organisations, same length of time just before the signal | 24% |
| Lift over random days | 1.04 (95% interval 0.74 to 1.46) |
| Lift over matched organisations | 0.69 (95% interval 0.53 to 0.90) |
| Lead time (signal to tender) | median 174.0 days; middle half 46.0 to 277.0; 80% at least 30 days ahead (n=65) |
| Real tenders in scope | 2390; caught 1136 (48%); missed 1254 |
| Of those in Viran's dataset | 62 in scope, 22 caught |

## What to tune: how long we wait for the equipment tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 377 | 18% (67) | 27% (649 of 2390) | 1.08 |
| balanced | 730 | 273 | 24% (65) | 48% (1136 of 2390) | 1.04 |
| wide | 1100 | 157 | 32% (51) | 61% (1456 of 2390) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 273 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 19% to 29% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.04 (95% interval 0.74 to 1.46) over a baseline of 23%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.69 (95% interval 0.53 to 0.90) over a baseline of 35%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 174.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-02-23: before 28% (53 of 191), after 15% (12 of 82)

## Leakage
- Signals with any linked tender: 124. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (6.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 491.

## Out of time
- cut 2024-02-23: before 28% (53 of 191), after 15% (12 of 82). Does not hold.

## Organisations
- 490 organisations in the signals, 490 found as buyers in the corpus (487 exact name, 3 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-06: Sondervermögen Immobilien und Technik der Stadtgemeinde Bremen, vertreten durch Immobilien Bremen Eigenbetrieb der Stadtgemeinde Bremen, Planning-services notice naming medical or lab technology planning (F03_2014; 1 such notices of this buyer): Bildungscampus Dresdener Straße - Generalplanung - Verhandlungsverfahren | ff. HOAI bzgl. Anlagengruppen 1-8 (Anlagengruppe 6 hierbei nur bzgl. Aufzug und Anlagengruppe 7 nur bzgl. Küchenplan (10577-2023). [source](https://ted.europa.eu/en/notice/-/detail/10577-2023)  
  **Predicted** If a buyer publishes a planning-services notice for medical or lab technology, expect its competition notice for medical, laboratory or lab-furniture equipment within 730 days. Window closes 2025-01-05.  
  **Happened** 2023-02-21, 46 days later: Immobilien Bremen - Eigenbetrieb der Stadtgemeinde Bremen, Rahmenvertrag Lieferung von Hygienepapieren, Seifen und Spendern, V0010/2023, Freie Hansestadt Bremen. [ted:108087-2023](https://ted.europa.eu/en/notice/-/detail/108087-2023)
- **Saw** 2023-03-22: Väylävirasto, Planning-services notice naming medical or lab technology planning (F15_2014; 18 such notices of this buyer): HERI1 Tikkurilan käyttöönotto- ja JKV-tarkastukset | tto- ja JKV-tarkastukset | Toimeksiantoon kuuluu Tikkurilan vaiheittaisten turvalaitesuunnitelmien, turvalaitejärjestelmien käyttöönottot (171924-2023). [source](https://ted.europa.eu/en/notice/-/detail/171924-2023)  
  **Predicted** If a buyer publishes a planning-services notice for medical or lab technology, expect its competition notice for medical, laboratory or lab-furniture equipment within 730 days. Window closes 2025-03-21.  
  **Happened** 2024-07-08, 474 days later: Väylävirasto, Väyläviraston ratajohtoverkon sähköenergiamittareiden hankinta 2024-2025. [ted:403749-2024](https://ted.europa.eu/en/notice/-/detail/403749-2024)
- **Saw** 2023-04-25: Landeshauptstadt Dresden, GB Arbeit, Soziales, Gesundheit und Wohnen, Städtisches Klinikum Dresden, Planning-services notice naming medical or lab technology planning (F02_2014; 17 such notices of this buyer): San., Umbau, Brandschutz u. Erweit. SKDF Haus P - Techn. Ausrüstung Medizintechnik | San., Umbau, Brandschutz u. Erweit. SKDF Haus P - Techn. Ausrüstung Medizintechnik | Fachplanung Techisch (243412-2023). [source](https://ted.europa.eu/en/notice/-/detail/243412-2023)  
  **Predicted** If a buyer publishes a planning-services notice for medical or lab technology, expect its competition notice for medical, laboratory or lab-furniture equipment within 730 days. Window closes 2025-04-24.  
  **Happened** 2023-05-08, 13 days later: EK-UNICO GmbH, Persönliche Schutzausrüstung. [ted:274713-2023](https://ted.europa.eu/en/notice/-/detail/274713-2023)
- **Saw** 2023-12-20: Klinikum Aschaffenburg-Alzenau gGmbH, Planning-services notice naming medical or lab technology planning (competition; 2 such notices of this buyer): VE_001_Generalplanung Wahlleistungsstation | gemäß HOAI § 34 Objektplanung, 55 Fachplanung Technische Gebäudeausrüstung inkl Medizintechnik, AHO Heft Nr. 17 Fachplanung Brandschutz, Anlage (772549-2023). [source](https://ted.europa.eu/en/notice/-/detail/772549-2023)  
  **Predicted** If a buyer publishes a planning-services notice for medical or lab technology, expect its competition notice for medical, laboratory or lab-furniture equipment within 730 days. Window closes 2025-12-19.  
  **Happened** 2024-06-11, 174 days later: Klinikum Aschaffenburg-Alzenau gGmbH, Ausschreibung Kommissionierautomat. [ted:344939-2024](https://ted.europa.eu/en/notice/-/detail/344939-2024)
- **Saw** 2024-03-18: Klinikum St. Marien Amberg, Planning-services notice naming medical or lab technology planning (competition; 4 such notices of this buyer): Erweiterung und Neustrukturierung Klinikum St. Marien Amberg | trag umfasst Planungsleistungen nach § 53 ff HOAI in Verbindung mit Anlage 15 – Medizintechnik, ALG 7, LPH 1-3 und 5-9 für di (162344-2024). [source](https://ted.europa.eu/en/notice/-/detail/162344-2024)  
  **Predicted** If a buyer publishes a planning-services notice for medical or lab technology, expect its competition notice for medical, laboratory or lab-furniture equipment within 730 days. Window closes 2026-03-18.  
  **Happened** 2024-12-20, 277 days later: Klinikum St. Marien Amberg, Mammograpiesystem. [ted:784505-2024](https://ted.europa.eu/en/notice/-/detail/784505-2024)

Signals with no tender (false alarms): 2023-01-06 Stadt Nürnberg - Hochbauamt (11018-2023); 2023-05-26 Zweckverband Wasserversorgung Unteres Inntal (311227-2023); 2024-03-05 Kur- und Tourismusservice Pellworm (133260-2024).
Tenders with no signal (misses): [ted:820599-2026](https://ted.europa.eu/en/notice/-/detail/820599-2026) 2026-11-26; [ted:822035-2026](https://ted.europa.eu/en/notice/-/detail/822035-2026) 2026-11-26; [ted:818365-2026](https://ted.europa.eu/en/notice/-/detail/818365-2026) 2026-11-25.

## Earlier claim
- {"where": "signals/proof/medtech-planners.md; work/medtech-planners/measure.json", "n_signals": 105, "hit_rate": 0.533, "median_lead_days": 120, "baseline": 0.487, "verdict": "PARTIAL", "text": "cohort 2023H1-2024H1: 56 of 105 buyers with a planning notice later tendered equipment (53%) vs 604 of 1,241 other CPV-71 buyers of the same types (49%); Germany 52% vs 31%; median 120 days to the first equipment tender; the signal covers 2.8% of equipment tenders"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
