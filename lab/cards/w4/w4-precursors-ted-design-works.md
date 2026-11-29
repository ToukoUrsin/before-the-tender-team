# PARTIAL: EU (TED): a design, study or design-contest contract names a project, then the works tender

**Idea.** When a buyer publishes a design, engineering-study or design-contest notice whose title names a project for the first time, the works tender carrying that project name follows.
**Rule.** If a buyer's precursor notice names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (design, engineering, study, consultancy services; design contests), local mirror of TED bulk packages

**Verdict: PARTIAL.** fails: hit rate (6.9%, 95% interval 6.6% to 7.2% (lower end must reach 10%))

| | |
|---|---|
| Signals | 59319 in the file, 23915 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 6.9%: 1644 of 23915 (95% interval 6.6% to 7.2%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.9% (organisation level; after the signal: 7.0%; n=10717) |
| Baseline 2: matched organisations without the signal | 0.1% (4558 control organisations) |
| Same organisations, same length of time just before the signal | 0.7% |
| Lift over random days | 3.60 (95% interval 3.09 to 4.18) |
| Lift over matched organisations | 72.24 (95% interval 47.78 to 109.22) |
| Lead time (signal to tender) | median 408.5 days; middle half 210.0 to 572.0; 95% at least 30 days ahead (n=1644) |
| Real tenders in scope | 252419; caught 5822 (2.3%); missed 246597 |
| Of those in Viran's dataset | 933 in scope, 15 caught |

## What to tune: how specific the project name must be (1.0 = two words each used by at most 5 buyers; 0.67 = two words used by at most 50 buyers; 0.34 = also a single very rare word)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 14326 | 6.2% (881) | 1.2% (3008 of 252419) | 3.76 |
| balanced | 0.67 | 23915 | 6.9% (1644) | 2.3% (5822 of 252419) | 3.60 |
| wide | 0.34 | 35540 | 7.6% (2710) | 4.1% (10412 of 252419) | 3.25 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 23915 scoreable signals (need 30)
- FAIL **hit rate**: 6.9%, 95% interval 6.6% to 7.2% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.60 (95% interval 3.09 to 4.18) over a baseline of 1.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 72.24 (95% interval 47.78 to 109.22) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 408.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-12: before 6.6% (1099 of 16742), after 7.6% (545 of 7173)

## Leakage
- Signals with any linked tender: 3657. Tender on or before the signal (and none after): 0. Same procedure as the signal: 89. Share not ahead: 2.0%.
- Hits inside 7 days: 23 (1.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 59275.

## Out of time
- cut 2024-02-12: before 6.6% (1099 of 16742), after 7.6% (545 of 7173). Holds.

## Organisations
- 22824 organisations in the signals, 22824 found as buyers in the corpus (22824 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-21: Kauno rajono savivaldybės administracija, Pastato Bažnyčios g. 4, Kluoniškių k., Zapyškio sen. naujos statybos ir pastato J. Janonio g. 31, Kačerginės mstl., Kačerginės sen. rekonstravimo techninių projektų koregavimo B laidos paslaugos. [source](https://ted.europa.eu/en/notice/-/detail/581809-2022)  
  **Predicted** If a buyer's precursor notice names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2024-10-20.  
  **Happened** 2022-12-30, 70 days later: Kauno rajono savivaldybės administracija, Kauno rajono kelių (gatvių) ir kiemų taisymo (remonto) darbų su projektinės dokumentacijos parengimu pirkimas. [ted:733637-2022](https://ted.europa.eu/en/notice/-/detail/733637-2022)
- **Saw** 2022-11-14: Regione Calabria Dipartimento Infrastrutture e Lavori Pubblici, servizio di architettura e ingegneria per la progettazione di fattibilità tecnica ed economica del COLLEGAMENTO DALLA STRADA STATALE 106 JONICA AL SANTUARIO DELLA MADONNA DI POLSI - LOTTO II. [source](https://ted.europa.eu/en/notice/-/detail/630256-2022)  
  **Predicted** If a buyer's precursor notice names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2024-11-13.  
  **Happened** 2023-12-27, 408 days later: REGIONE CALABRIA, “COLLEGAMENTO DALLA STRADA STATALE 106 JONICA AL SANTUARIO DELLA MADONNA DI POLSI - LOTTO II (DAL KM 13+400 AL KM 37+684). [ted:791387-2023](https://ted.europa.eu/en/notice/-/detail/791387-2023)
- **Saw** 2023-01-30: Powiat Wrocławski, Opracowanie wariantowej koncepcji projektowej wraz z Programem Funkcjonalno – Użytkowym dla zadania pn. „Budowa i przebudowa drogi powiatowej na odcinku od DK35 w m. Małuszów do DP 1950D w m. Pietrzyk. [source](https://ted.europa.eu/en/notice/-/detail/58309-2023)  
  **Predicted** If a buyer's precursor notice names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2025-01-29.  
  **Happened** 2023-08-28, 210 days later: Powiat Wrocławski, Budowa i przebudowa drogi powiatowej na odcinku od DK 35 w m. Małuszów do DP 1950D w m. Pietrzykowice prowadzącej do Podstrefy Wrocław-Kobierzyce TSSE EURO-PARK. [ted:517297-2023](https://ted.europa.eu/en/notice/-/detail/517297-2023)
- **Saw** 2023-04-28: Sipoon kunta, Miilin liikuntahalli, LVIAJ-suunnittelupalvelut. [source](https://ted.europa.eu/en/notice/-/detail/250563-2023)  
  **Predicted** If a buyer's precursor notice names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2025-04-27.  
  **Happened** 2024-11-20, 572 days later: Sipoon kunta, Miilin liikuntahalli, kokonaisurakka. [ted:707620-2024](https://ted.europa.eu/en/notice/-/detail/707620-2024)
- **Saw** 2023-08-11: Município de Ponta Delgada, Concurso Público para a Elaboração do Projeto de Execução de: Edifício Multifamiliar, sito ao n.º 20 da Rua das Cabaças, S. Pedro (Lote 1); Operação de Loteamento e de Construção de 8 Habitações Unifa. [source](https://ted.europa.eu/en/notice/-/detail/487161-2023)  
  **Predicted** If a buyer's precursor notice names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2025-08-10.  
  **Happened** 2025-06-04, 663 days later: Município de Ponta Delgada, Empreitada de Construção de Oito Fogos sitos ao Beco do Patrício, Fajã de Cima. [ted:360774-2025](https://ted.europa.eu/en/notice/-/detail/360774-2025)

Signals with no tender (false alarms): 2022-01-03 AGENCIA PÚBLICA ANDALUZA DE EDUCACIÓN; 2023-01-13 Douaisis Agglo; 2024-01-10 Stadt Luzern, Baudirektion, Stadtplanung.
Tenders with no signal (misses): [ted:824543-2026](https://ted.europa.eu/en/notice/-/detail/824543-2026) 2026-11-27; [ted:824559-2026](https://ted.europa.eu/en/notice/-/detail/824559-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
