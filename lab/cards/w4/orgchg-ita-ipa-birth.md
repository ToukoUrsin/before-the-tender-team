# PARTIAL: Italy: a body newly listed in IndicePA (index of public administrations) -> its first call for tenders

**Idea.** Every Italian public body must register in IndicePA before it can receive e-invoices; a new entry is a new buyer that should start tendering.
**Rule.** If a body is newly listed in IndicePA, expect its first call for tenders on TED within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** IndicePA open data (AgID), datasets amministrazioni, aree-organizzative-omogenee and aree-organizzative-omogenee-cessate, CC BY 4.0

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.15 (95% interval 1.06 to 1.24) over a baseline of 43%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.28 (95% interval 1.18 to 1.39) over a baseline of 39%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 5063 in the file, 1446 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 49%: 715 of 1446 (95% interval 47% to 52%) |
| Baseline 1: same organisations, random days away from the signal's own window | 43% (organisation level; after the signal: 49%; n=1446) |
| Baseline 2: matched organisations without the signal | 39% (706 control organisations) |
| Same organisations, same length of time just before the signal | 42% |
| Lift over random days | 1.15 (95% interval 1.06 to 1.24) |
| Lift over matched organisations | 1.28 (95% interval 1.18 to 1.39) |
| Lead time (signal to tender) | median 114.0 days; middle half 41.0 to 206.0; 80% at least 30 days ahead (n=715) |
| Real tenders in scope | 14472; caught 2699 (19%); missed 11773 |
| Of those in Viran's dataset | 74 in scope, 10 caught |

## What to tune: how long we wait for the new body's first call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 183 | 1493 | 36% (536) | 9.7% (1410 of 14472) | 1.16 |
| balanced | 365 | 1446 | 49% (715) | 19% (2699 of 14472) | 1.15 |
| wide | 730 | 1327 | 65% (858) | 35% (5134 of 14472) | 1.12 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1446 scoreable signals (need 30)
- PASS **hit rate**: 49%, 95% interval 47% to 52% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.15 (95% interval 1.06 to 1.24) over a baseline of 43%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.28 (95% interval 1.18 to 1.39) over a baseline of 39%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 5063 of 5063 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 114.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-06-02: before 48% (482 of 1012), after 54% (233 of 434)

## Leakage
- Signals with any linked tender: 1126. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 38 (5.3%). Signals dated by an archive copy or an estimate: 5063. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-06-02: before 48% (482 of 1012), after 54% (233 of 434). Holds.

## Organisations
- 5063 organisations in the signals, 1563 found as buyers in the corpus (199 exact name, 258 by name inside name, 527 by key words, 579 by national id); 3500 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-20: ISTRUZIONE SECONDARIA SUPERIORE - IIS MARCHESI-PADOVA, New entry in IndicePA, category: Istituti di Istruzione Statale di Ogni Ordine e Grado (80010680280). [source](https://indicepa.gov.it/ipa-dati/api/3/action/datastore_search?resource_id=cdaded04-f84e-4193-a720-47d6d5f422aa&filters=%7B%22Codice_IPA%22%3A%20%22istsc_pdis00100n%22%7D)  
  **Predicted** If a body is newly listed in IndicePA, expect its first call for tenders on TED within 730 days. Window closes 2023-03-20.  
  **Happened** 2022-07-12, 114 days later: Istituto di Istruzione Secondaria Superiore Statale "M.T. Cicerone", Acquisto di attrezzature e software per la creazione di un FabLab. [ted:375806-2022](https://ted.europa.eu/en/notice/-/detail/375806-2022)
- **Saw** 2023-08-16: Gisec S.P.A. - Gestione Impianti e Servizi Ecologici Casertani S.P.A., New entry in IndicePA, category: Gestori di Pubblici Servizi (03550730612). [source](https://indicepa.gov.it/ipa-dati/api/3/action/datastore_search?resource_id=cdaded04-f84e-4193-a720-47d6d5f422aa&filters=%7B%22Codice_IPA%22%3A%20%22gisec%22%7D)  
  **Predicted** If a body is newly listed in IndicePA, expect its first call for tenders on TED within 730 days. Window closes 2024-08-15.  
  **Happened** 2024-03-06, 203 days later: GISEC SPA, Aperta. [ted:135991-2024](https://ted.europa.eu/en/notice/-/detail/135991-2024)
- **Saw** 2024-02-21: I.T.S. UMBRIA MADE IN ITALY  INNOVAZIONE, TECNOLOGIA E SVILUPPO, New entry in IndicePA, category: Gestori di Pubblici Servizi (94134240541). [source](https://indicepa.gov.it/ipa-dati/api/3/action/datastore_search?resource_id=cdaded04-f84e-4193-a720-47d6d5f422aa&filters=%7B%22Codice_IPA%22%3A%20%22FHOJA5NS%22%7D)  
  **Predicted** If a body is newly listed in IndicePA, expect its first call for tenders on TED within 730 days. Window closes 2025-02-20.  
  **Happened** 2024-04-02, 41 days later: I.T.S. Umbria Made in Italy – Innovazione, Tecnologia e Sviluppo, PNRR Missione 4 – Componente 1 – Investimento 1.5, finanziato dall’UE – Next Generation EU. Fornitura dotazione PC e Workstation, articolata in quattro lotti. [ted:191888-2024](https://ted.europa.eu/en/notice/-/detail/191888-2024)
- **Saw** 2024-04-11: FONDAZIONE ISTITUTO TECNICO SUPERIORE "NUOVE TECNOLOGIE PER IL MADE IN ITALY" COMPARTO AGROALIMENTARE E VITIVINICOLO, New entry in IndicePA, category: Gestori di Pubblici Servizi (91035160265). [source](https://indicepa.gov.it/ipa-dati/api/3/action/datastore_search?resource_id=cdaded04-f84e-4193-a720-47d6d5f422aa&filters=%7B%22Codice_IPA%22%3A%20%22YL2YG67N%22%7D)  
  **Predicted** If a body is newly listed in IndicePA, expect its first call for tenders on TED within 730 days. Window closes 2025-04-11.  
  **Happened** 2024-04-23, 12 days later: FONDAZIONE ISTITUTO TECNICO SUPERIORE NUOVE TECNOLOGIE PER IL MADE IN ITALY - SISTEMA MODA - TESSILE- CALZATURIERO, Fornitura Stampanti 3D. [ted:239660-2024](https://ted.europa.eu/en/notice/-/detail/239660-2024)
- **Saw** 2025-03-23: Provincia del Sulcis Iglesiente, New entry in IndicePA, category: Province e loro Consorzi e Associazioni (90047420923). [source](https://indicepa.gov.it/ipa-dati/api/3/action/datastore_search?resource_id=cdaded04-f84e-4193-a720-47d6d5f422aa&filters=%7B%22Codice_IPA%22%3A%20%227U0QFN0C%22%7D)  
  **Predicted** If a body is newly listed in IndicePA, expect its first call for tenders on TED within 730 days. Window closes 2026-03-23.  
  **Happened** 2026-01-12, 295 days later: PROVINCIA DEL SULCIS IGLESIENTE, SERVIZIO DI MANUTENZIONE DELLE OPERE IN VERDE NELLA VIABILITA’ DELLA PROVINCIA DEL SULCIS IGLESIENTE. ANNUALITA’ 2026. [ted:17374-2026](https://ted.europa.eu/en/notice/-/detail/17374-2026)

Signals with no tender (false alarms): 2024-04-03 MONZA MOBILITA' S.R.L. (02689470967); 2023-10-25 Comune di Nocera Terinese (00297930794); 2025-03-21 ISTRUZIONE SECONDARIA SUPERIORE - VINCI NERVI FERMI (80004200061).
Tenders with no signal (misses): [ted:824616-2026](https://ted.europa.eu/en/notice/-/detail/824616-2026) 2026-11-27; [ted:824746-2026](https://ted.europa.eu/en/notice/-/detail/824746-2026) 2026-11-27; [ted:824880-2026](https://ted.europa.eu/en/notice/-/detail/824880-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
