# DEAD: EU (TED): an IT, management, legal or procurement adviser contract names a system, then the IT tender

**Idea.** When a buyer publishes an IT-consultancy, management-consultancy, legal or procurement-advice notice naming a system or programme, the IT supply or service tender with that name follows.
**Rule.** If a buyer's precursor notice names a project for the first time, expect a IT tender (CPV 48, 72, 30, 32, 64) from the same buyer carrying that project name within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (design, engineering, study, consultancy services; design contests), local mirror of TED bulk packages

**Verdict: DEAD.** almost never followed by a tender: 3.6% of 5726, interval tops out at 4.2%

| | |
|---|---|
| Signals | 13178 in the file, 5726 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 3.6%: 209 of 5726 (95% interval 3.2% to 4.2%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.7% (organisation level; after the signal: 3.3%; n=3801) |
| Baseline 2: matched organisations without the signal | 0.2% (4955 control organisations) |
| Same organisations, same length of time just before the signal | 1.7% |
| Lift over random days | 1.94 (95% interval 1.44 to 2.61) |
| Lift over matched organisations | 14.55 (95% interval 8.54 to 24.78) |
| Lead time (signal to tender) | median 225.0 days; middle half 69.0 to 419.0; 85% at least 30 days ahead (n=209) |
| Real tenders in scope | 97119; caught 524 (0.5%); missed 96595 |
| Of those in Viran's dataset | 1448 in scope, 7 caught |

## What to tune: how specific the project name must be (1.0 = two words each used by at most 5 buyers; 0.67 = two words used by at most 50 buyers; 0.34 = also a single very rare word)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 3388 | 3.6% (122) | 0.3% (287 of 97119) | 2.40 |
| balanced | 0.67 | 5726 | 3.6% (209) | 0.5% (524 of 97119) | 1.94 |
| wide | 0.34 | 7978 | 3.9% (310) | 0.7% (717 of 97119) | 2.09 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5726 scoreable signals (need 30)
- FAIL **hit rate**: 3.6%, 95% interval 3.2% to 4.2% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.94 (95% interval 1.44 to 2.61) over a baseline of 1.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 14.55 (95% interval 8.54 to 24.78) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 45% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 225.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-05: before 3.9% (156 of 4013), after 3.1% (53 of 1713)

## Leakage
- Signals with any linked tender: 770. Tender on or before the signal (and none after): 0. Same procedure as the signal: 380. Share not ahead: 45%.
- Hits inside 7 days: 7 (3.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 13139.

## Out of time
- cut 2024-02-05: before 3.9% (156 of 4013), after 3.1% (53 of 1713). Holds.

## Organisations
- 6894 organisations in the signals, 6891 found as buyers in the corpus (6891 exact name, 0 by name inside name, 0 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-02-09: Development Agency of Kavala SA, Υπηρεσίες συμβουλευτικής, πληροφορικής και δημοσιότητας για την προώθηση της επιχειρηματικότητας» του έργου με τίτλο “Promotion of Entrepreneurship and Innovation in the Rural Area of Kavala, Drama, S. [source](https://ted.europa.eu/en/notice/-/detail/71939-2022)  
  **Predicted** If a buyer's precursor notice names a project for the first time, expect a IT tender (CPV 48, 72, 30, 32, 64) from the same buyer carrying that project name within 730 days. Window closes 2024-02-09.  
  **Happened** 2022-02-28, 19 days later: Development Agency of Kavala SA, Υπηρεσίες συμβουλευτικής, πληροφορικής και δημοσιότητας για την προώθηση της επιχειρηματικότητας» του έργου με τίτλο “Promotion of Entrepreneurship and Innovation in the Rural Area of Kavala, Drama, S. [ted:106805-2022](https://ted.europa.eu/en/notice/-/detail/106805-2022)
- **Saw** 2023-01-27: BGZ Gesellschaft für Zwischenlagerung mbH, Unterstützungsleistungen zur Umsetzung der SEWD-Richtlinie IT, der SEWD-Richtlinie sonstige radioaktive Stoffe (SisoraSt) und von Weiterleitungsnachrichten mit IT-Bezug im Rahmen der Autarkieprojekte. [source](https://ted.europa.eu/en/notice/-/detail/56487-2023)  
  **Predicted** If a buyer's precursor notice names a project for the first time, expect a IT tender (CPV 48, 72, 30, 32, 64) from the same buyer carrying that project name within 730 days. Window closes 2025-01-26.  
  **Happened** 2024-03-21, 419 days later: BGZ Gesellschaft für Zwischenlagerung mbH, Rahmenvertrag zur Umsetzung der SEWD-Richtlinie IT und von Weiterleitungsnachrichten mit IT-Bezug  im Rahmen des Autarkieprojektes für den  BGZ Standort Krümmel. [ted:171922-2024](https://ted.europa.eu/en/notice/-/detail/171922-2024)
- **Saw** 2023-06-07: Entidade de Serviços Partilhados da Administração Pública, I. P., Aquisição de serviços no modelo Microsoft Unified Enterprise Support Partner Model, do tipo ou equivalente, para apoio transversal às tecnologias Microsoft utilizadas na ESPAP, apoio à migração do TFS. [source](https://ted.europa.eu/en/notice/-/detail/338920-2023)  
  **Predicted** If a buyer's precursor notice names a project for the first time, expect a IT tender (CPV 48, 72, 30, 32, 64) from the same buyer carrying that project name within 730 days. Window closes 2025-06-06.  
  **Happened** 2025-03-17, 649 days later: Entidade de Serviços Partilhados da Administração Pública, I. P., 2025/P069 - Projeto 16 - Aquisição de serviços, no modelo Microsoft Unified Enterprise Support Partner Model, do tipo ou equivalente, para apoio transversal às tecnologias Microsoft utilizadas na ESPAP, I.P., de soluções customizadas de serviços proativos para apoio à área de Segurança, apoio ao posto de trabalho e Datacenter e apoio ao desenvolvimento centrado na segurança - Componente 17 do PRR. [ted:170505-2025](https://ted.europa.eu/en/notice/-/detail/170505-2025)
- **Saw** 2023-09-06: Digitális Kormányzati Ügynökség Zártkörűen Működő Részvénytársaság, IT szakértői szolgáltatások (ITSZ23). [source](https://ted.europa.eu/en/notice/-/detail/537765-2023)  
  **Predicted** If a buyer's precursor notice names a project for the first time, expect a IT tender (CPV 48, 72, 30, 32, 64) from the same buyer carrying that project name within 730 days. Window closes 2025-09-05.  
  **Happened** 2023-11-14, 69 days later: Digitális Kormányzati Ügynökség Zártkörűen Működő Részvénytársaság, IT szakértői szolgáltatások (ITSZ23). [ted:691788-2023](https://ted.europa.eu/en/notice/-/detail/691788-2023)
- **Saw** 2024-03-05: CONSORZIO TUTELA FORMAGGIO ASIAGO, Promotion campaign of charcuterie and Asiago PDO cheese in South Korea, Vietnam and Taiwan. [source](https://ted.europa.eu/en/notice/-/detail/135330-2024)  
  **Predicted** If a buyer's precursor notice names a project for the first time, expect a IT tender (CPV 48, 72, 30, 32, 64) from the same buyer carrying that project name within 730 days. Window closes 2026-03-05.  
  **Happened** 2024-10-16, 225 days later: CONSORZIO TUTELA FORMAGGIO ASIAGO, Evaluation of the Promotion campaign of FICT charcuterie and Asiago Pdo cheese in South Korea, Vietnam and Taiwan. [ted:625447-2024](https://ted.europa.eu/en/notice/-/detail/625447-2024)

Signals with no tender (false alarms): 2022-01-03 Stadt Ulm; 2022-12-13 Région Normandie; 2023-12-26 conseil Départemental du Nord.
Tenders with no signal (misses): [ted:824558-2026](https://ted.europa.eu/en/notice/-/detail/824558-2026) 2026-11-27; [ted:824565-2026](https://ted.europa.eu/en/notice/-/detail/824565-2026) 2026-11-27; [ted:824568-2026](https://ted.europa.eu/en/notice/-/detail/824568-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
