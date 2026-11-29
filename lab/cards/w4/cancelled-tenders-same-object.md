# PARTIAL: A tender ends with no winner, and the same object comes back

**Idea.** A tender that ends without a winner (cancelled, no offers, all offers rejected, budget too small) leaves the need in place, so the buyer comes back with a new call.
**Rule.** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms) in which no lot got a winner

**Verdict: PARTIAL.** fails: lead time (median 25.0 days (need 30))

| | |
|---|---|
| Signals | 86504 in the file, 86504 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 25283 of 86504 (95% interval 29% to 30%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.0% (organisation level; after the signal: 29%; n=85494) |
| Baseline 2: matched organisations without the signal | 0.2% (10598 control organisations) |
| Same organisations, same length of time just before the signal | 25% |
| Lift over random days | 3.25 (95% interval 3.17 to 3.33) |
| Lift over matched organisations | 129.06 (95% interval 112.17 to 148.50) |
| Lead time (signal to tender) | median 25.0 days; middle half 8.0 to 65.0; 45% at least 30 days ahead (n=25283) |
| Real tenders in scope | 918066; caught 42393 (4.6%); missed 875673 |
| Of those in Viran's dataset | 8710 in scope, 290 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 86504 | 24% (21009) | 3.5% (31704 of 918066) | 4.08 |
| balanced | 180 | 86504 | 29% (25283) | 4.6% (42393 of 918066) | 3.25 |
| wide | 365 | 69641 | 34% (23600) | 6.0% (54857 of 918066) | 2.45 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 86504 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 29% to 30% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.25 (95% interval 3.17 to 3.33) over a baseline of 9.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 129.06 (95% interval 112.17 to 148.50) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 25.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-20: before 28% (17118 of 60553), after 31% (8165 of 25951)

## Leakage
- Signals with any linked tender: 30578. Tender on or before the signal (and none after): 0. Same procedure as the signal: 444. Share not ahead: 1.1%.
- Hits inside 7 days: 5103 (20%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 86504.

## Out of time
- cut 2025-08-20: before 28% (17118 of 60553), after 31% (8165 of 25951). Holds.

## Organisations
- 23921 organisations in the signals, 23921 found as buyers in the corpus (23921 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-06-05: Agência para a Modernização Administrativa, I.P., Result notice with no winner: AQUISIÇÃO DE SERVIÇOS DE CONSULTORIA TÉCNICA PARA APOIO AO COMITÉ CLOUD NA ADMINISTRAÇÃO PÚBLICA. [source](https://ted.europa.eu/en/notice/-/detail/332952-2024)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2024-12-02.  
  **Happened** 2024-08-09, 65 days later: Agência para a Modernização Administrativa, I. P., CPI 91/2024/EMCP/EPED/AQUISIÇÃO DE SERVIÇOS DE CONSULTORIA TÉCNICA PARA APOIO AO COMITÉ CLOUD NA ADMINISTRAÇÃO PÚBLICA. [ted:481554-2024](https://ted.europa.eu/en/notice/-/detail/481554-2024)
- **Saw** 2025-01-24: Herlev Kommune - Indkøb og Udbud, Result notice with no winner: Udbud af Levering og drift af nødkaldssystem til plejecentre i Herlev Kommune. [source](https://ted.europa.eu/en/notice/-/detail/52977-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-07-23.  
  **Happened** 2025-01-27, 3 days later: Herlev Kommune - Indkøb og Udbud, Genudbud af Levering og drift af nødkaldssystem til plejecentre i Herlev Kommune. [ted:54726-2025](https://ted.europa.eu/en/notice/-/detail/54726-2025)
- **Saw** 2025-05-21: ТЕРИТОРИАЛНО ПОДЕЛЕНИЕ ДЪРЖАВНО ГОРСКО СТОПАНСТВО "ТУТРАКАН", Result notice with no winner: „Техническо обслужване и ремонт на служебните МПС/автомобили, микробус, камион/ и селскостопански машини, включително доставка и монтаж на резервни части и конс. [source](https://ted.europa.eu/en/notice/-/detail/328484-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-11-17.  
  **Happened** 2025-09-16, 118 days later: ТЕРИТОРИАЛНО ПОДЕЛЕНИЕ ДЪРЖАВНО ГОРСКО СТОПАНСТВО "ТУТРАКАН", „Техническо обслужване и ремонт на служебните МПС/автомобили, микробус, камион/ и селскостопански машини, включително доставка и монтаж на резервни части и консумативи за превозните средства стопанисвани от ТП ДГС Тутракан" за срок от 12 месеца“, разделена на две обособени позиции. [ted:604412-2025](https://ted.europa.eu/en/notice/-/detail/604412-2025)
- **Saw** 2025-06-11: Tallinna Linnavaraamet, Result notice with no winner: Lasteaed Päikene ehitustööd. [source](https://ted.europa.eu/en/notice/-/detail/375951-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-12-08.  
  **Happened** 2025-06-19, 8 days later: Tallinna Linnavaraamet, Lasteaed Päikene ehitustööd (kordushange). [ted:398405-2025](https://ted.europa.eu/en/notice/-/detail/398405-2025)
- **Saw** 2025-07-07: Eesti Geoloogiateenistus, Result notice with no winner: Puurimistööd maasoojusenergia uuringupuuraukude rajamiseks. [source](https://ted.europa.eu/en/notice/-/detail/438126-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-01-03.  
  **Happened** 2025-08-01, 25 days later: Eesti Geoloogiateenistus, Puurimistööd maasoojusenergia uuringupuuraukude rajamiseks. [ted:505429-2025](https://ted.europa.eu/en/notice/-/detail/505429-2025)

Signals with no tender (false alarms): 2024-01-02 Gulbenes novada pašvaldība; 2024-09-09 Comune di Como; 2025-07-07 Caminul pentru Persoane Varstnice Bacau.
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27.

## Earlier claim
- {"where": "lab/cards/cancelled-tenders-same-object.md (3,000 sample)", "n_signals": 3000, "hit_rate": 0.318, "median_lead_days": 25.0, "baseline": 0.0953, "verdict": "PARTIAL", "text": "954 of 3000 (32%), random days 9.5%, lift 3.33, median lead 25 days"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
