# PARTIAL: EU (TED): same rule without the first-appearance filter

**Idea.** Same as the design-to-works rule, but also for project names that already had a works tender before the design notice.
**Rule.** If a buyer's precursor notice names a project, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (design, engineering, study, consultancy services; design contests), local mirror of TED bulk packages

**Verdict: PARTIAL.** fails: hit rate (8.8%, 95% interval 8.5% to 9.2% (lower end must reach 10%))

| | |
|---|---|
| Signals | 65664 in the file, 25644 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.8%: 2263 of 25644 (95% interval 8.5% to 9.2%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.3% (organisation level; after the signal: 9.1%; n=11625) |
| Baseline 2: matched organisations without the signal | 0.1% (4469 control organisations) |
| Same organisations, same length of time just before the signal | 4.5% |
| Lift over random days | 2.10 (95% interval 1.89 to 2.32) |
| Lift over matched organisations | 71.26 (95% interval 50.22 to 101.11) |
| Lead time (signal to tender) | median 357.0 days; middle half 146.0 to 546.0; 92% at least 30 days ahead (n=2263) |
| Real tenders in scope | 257848; caught 10416 (4.0%); missed 247432 |
| Of those in Viran's dataset | 949 in scope, 29 caught |

## What to tune: how specific the project name must be (1.0 = two words each used by at most 5 buyers; 0.67 = two words used by at most 50 buyers; 0.34 = also a single very rare word)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 15188 | 7.7% (1176) | 1.9% (4910 of 257848) | 2.10 |
| balanced | 0.67 | 25644 | 8.8% (2263) | 4.0% (10416 of 257848) | 2.10 |
| wide | 0.34 | 38688 | 10% (3880) | 7.7% (19842 of 257848) | 2.02 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 25644 scoreable signals (need 30)
- FAIL **hit rate**: 8.8%, 95% interval 8.5% to 9.2% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.10 (95% interval 1.89 to 2.32) over a baseline of 4.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 71.26 (95% interval 50.22 to 101.11) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.5% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 357.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-14: before 8.6% (1542 of 17968), after 9.4% (721 of 7676)

## Leakage
- Signals with any linked tender: 5615. Tender on or before the signal (and none after): 0. Same procedure as the signal: 105. Share not ahead: 1.5%.
- Hits inside 7 days: 48 (2.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 65618.

## Out of time
- cut 2024-02-14: before 8.6% (1542 of 17968), after 9.4% (721 of 7676). Holds.

## Organisations
- 23732 organisations in the signals, 23732 found as buyers in the corpus (23732 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-07: AGENCIA NAVARRA DE AUTONOMÍA Y DESARROLLO DE LAS PERSONAS, Contrato de servicios para la redacción del Proyecto y la Dirección de obra y Coordinación de Seguridad y Salud de la obra de adecuación del edificio sito en Monasterio de Irache 11 de Estella (actual. [source](https://ted.europa.eu/en/notice/-/detail/119645-2022)  
  **Predicted** If a buyer's precursor notice names a project, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2024-03-06.  
  **Happened** 2023-12-19, 652 days later: AGENCIA NAVARRA DE AUTONOMÍA Y DESARROLLO DE LAS PERSONAS, OBRAS PARA LA ADECUACIÓN DEL EDIFICIO SITO EN MONASTERIO DE IRACHE 11 DE ESTELLA-LIZARRA COMO RESIDENCIA DE MAYORES SANTO DOMINGO. [ted:767475-2023](https://ted.europa.eu/en/notice/-/detail/767475-2023)
- **Saw** 2022-08-24: Jastrzębska Spółka Węglowa S.A. z siedzibą w Jastrzębiu Zdroju, Zakład Wsparcia Produkcji, Modernizacja dla JSW S.A. KWK „Borynia-Zofiówka” Ruch „Borynia” 2 sztuk kolejek podwieszonych spalinowych typu KP-148 produkcji Becker-Warkop. [source](https://ted.europa.eu/en/notice/-/detail/462367-2022)  
  **Predicted** If a buyer's precursor notice names a project, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2024-08-23.  
  **Happened** 2023-08-16, 357 days later: Jastrzębska Spółka Węglowa S.A. z siedzibą w Jastrzębiu Zdroju, Zakład Wsparcia Produkcji, Drążenie upadowej transportowej do poziomu 1120 m w JSW S.A KWK „Borynia-Zofiówka-Bzie” Ruch „Borynia”. [ted:497323-2023](https://ted.europa.eu/en/notice/-/detail/497323-2023)
- **Saw** 2023-01-27: Държавно предприятие Ръководство на въздушното движение, Проектиране на вентилационни инсталации за помещения „Кухня“ в бл. 5 на ЕЦ за УВД. [source](https://ted.europa.eu/en/notice/-/detail/53959-2023)  
  **Predicted** If a buyer's precursor notice names a project, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2025-01-26.  
  **Happened** 2024-07-26, 546 days later: ДЪРЖАВНО ПРЕДПРИЯТИЕ "РЪКОВОДСТВО НА ВЪЗДУШНОТО ДВИЖЕНИЕ" ТПП, Изграждане на вентилационни инсталации за помещения „Кухня“ в бл. 5 на ЕЦ за УВД. [ted:450337-2024](https://ted.europa.eu/en/notice/-/detail/450337-2024)
- **Saw** 2024-03-06: Stadtwerke München GmbH, SV-APE-240304-003 - KREA Wohnungsbau Dachauer-/Heßstr., Technische Gebäudeausrüstung TA 1-3. [source](https://ted.europa.eu/en/notice/-/detail/136765-2024)  
  **Predicted** If a buyer's precursor notice names a project, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2026-03-06.  
  **Happened** 2024-07-30, 146 days later: Stadtwerke München GmbH, SV-APE-240729-001 - Freimachung / Rückbau Kreativquartier - Heßstraße 121, Abbruch und Rückbauarbeiten. [ted:455957-2024](https://ted.europa.eu/en/notice/-/detail/455957-2024)
- **Saw** 2024-06-26: COMPANIA NATIONALA DE ADMINISTRARE A INFRASTRUCTURII RUTIERE S.A., Elaborare Studiu De Fezabilitate, Proiect pentru Autorizarea Lucrarilor de Construire și Proiect Tehnic de Executie pentru obiectivul “Implementare măsuri de canalizare/semnalizare în cadrul proiectul. [source](https://ted.europa.eu/en/notice/-/detail/377226-2024)  
  **Predicted** If a buyer's precursor notice names a project, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2026-06-26.  
  **Happened** 2024-08-05, 40 days later: COMPANIA NATIONALA DE ADMINISTRARE A INFRASTRUCTURII RUTIERE S.A., Acord cadru avand ca obiect: „Cresterea sigurantei rutiere prin iluminarea si semnalizarea trecerilor de pietoni in localitatile tranzitate de DN-uri”. [ted:470640-2024](https://ted.europa.eu/en/notice/-/detail/470640-2024)

Signals with no tender (false alarms): 2022-01-03 AGENCIA PÚBLICA ANDALUZA DE EDUCACIÓN; 2023-01-17 ADIF-ALTA VELOCIDAD; 2024-01-12 Swissgrid AG, Procurement & Claim Management.
Tenders with no signal (misses): [ted:824543-2026](https://ted.europa.eu/en/notice/-/detail/824543-2026) 2026-11-27; [ted:824559-2026](https://ted.europa.eu/en/notice/-/detail/824559-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
