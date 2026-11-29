# PARTIAL: Italy, May 2023 floods: listed municipality, competitive reconstruction tender naming the flood

**Idea.** After the emergency awards, a municipality on the official flood list runs proper tenders for reconstruction; the flood date gives a supplier months of notice.
**Rule.** If a municipality is on the official list of flood-hit areas, expect a competitive procedure (open, restricted or negotiated) from it that names the flood or the Commissioner's ordinance within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Decreto-legge 1 giugno 2023, n. 61, Allegato 1 (Gazzetta Ufficiale n. 127 of 1 June 2023): municipalities hit by the floods from 1 May 2023

**Verdict: PARTIAL.** fails: beats matched organisations without the signal (lift 0.53 (95% interval 0.34 to 0.83) over a baseline of 42%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-06-01: before 22% (20 of 91), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 91 in the file, 91 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 20 of 91 (95% interval 15% to 32%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.2% (organisation level; after the signal: 24%; n=80) |
| Baseline 2: matched organisations without the signal | 42% (26 control organisations) |
| Same organisations, same length of time just before the signal | 3.3% |
| Lift over random days | 13.00 (95% interval 2.54 to 66.48) |
| Lift over matched organisations | 0.53 (95% interval 0.34 to 0.83) |
| Lead time (signal to tender) | median 568.0 days; middle half 379.5 to 681.8; 100% at least 30 days ahead (n=20) |
| Real tenders in scope | 80; caught 36 (45%); missed 44 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 91 | 5.5% (5) | 7.5% (6 of 80) | 0.62 |
| balanced | 730 | 91 | 22% (20) | 45% (36 of 80) | 13.00 |
| wide | 900 | 91 | 24% (22) | 68% (54 of 80) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 91 scoreable signals (need 30)
- PASS **hit rate**: 22%, 95% interval 15% to 32% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 13.00 (95% interval 2.54 to 66.48) over a baseline of 1.2%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.53 (95% interval 0.34 to 0.83) over a baseline of 42%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 568.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-06-01: before 22% (20 of 91), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 30. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-06-01: before 22% (20 of 91), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 91 organisations in the signals, 91 found as buyers in the corpus (91 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-01: Comune di San Lazzaro di Savena, Decreto-legge 61/2023, Allegato 1: SAN LAZZARO DI SAVENA (BO), EMILIA ROMAGNA. Limitatamente alla frazione di Ponticella, Farneto, Pizzocalbo, Borgatella di Idice e Cicogna. [source](https://www.gazzettaufficiale.it/atto/serie_generale/caricaArticolo?art.versione=1&art.idGruppo=8&art.flagTipoArticolo=1&art.codiceRedazionale=23G00074&art.idArticolo=1&art.idSottoArticolo=1&art.idSottoArticolo1=10&art.dataPubblicazioneGazzetta=2023-06-01&art.progressivo=0)  
  **Predicted** If a municipality is on the official list of flood-hit areas, expect a competitive procedure (open, restricted or negotiated) from it that names the flood or the Commissioner's ordinance within 730 days. Window closes 2025-05-31.  
  **Happened** 2024-12-16, 564 days later: COMUNE DI SAN LAZZARO DI SAVENA, INTERVENTO DI MESSA IN SICUREZZA DEL TERRITORIO A SEGUITO DELL'ALLUVIONE DEL MESE DI OTTOBRE 2024 IN LOCALITÀ MURA SAN CARLO E ALTRE ZONE MINORI DEL TERRITORIO, TRASPORTO IN DISCARICA DI FANGO E DETRITI E PREDISPOSIZIONE AREE ATTREZZATE PER LO STOCCAGGIO DEI RIFIUTI.. [anac:B4DADC3193](https://dettaglio-cig.anticorruzione.it/cig/B4DADC3193)
- **Saw** 2023-06-01: Comune di San Leo, Decreto-legge 61/2023, Allegato 1: SAN LEO (RN), EMILIA ROMAGNA. Tutto il territorio comunale. [source](https://www.gazzettaufficiale.it/atto/serie_generale/caricaArticolo?art.versione=1&art.idGruppo=8&art.flagTipoArticolo=1&art.codiceRedazionale=23G00074&art.idArticolo=1&art.idSottoArticolo=1&art.idSottoArticolo1=10&art.dataPubblicazioneGazzetta=2023-06-01&art.progressivo=0)  
  **Predicted** If a municipality is on the official list of flood-hit areas, expect a competitive procedure (open, restricted or negotiated) from it that names the flood or the Commissioner's ordinance within 730 days. Window closes 2025-05-31.  
  **Happened** 2024-05-29, 363 days later: COMUNE DI SAN LEO, INTERVENTI DI MESSA IN SICUREZZA FINALIZZATI ALLA TUTELA DELLA PUBBLICA E PRIVATA INCOLUMITA' - RIPRISTINO VIABILITA' INFRASTRUTTURE STRADALI DI CUI ALL'ORDINANZA N.13/2023 - FRANA DI MONTE DI PIETRACUTA INTERESSANTE LA SEDE STRADALE, VIA MONTE DI PIETRACUTA - CUP D29J23000270001 - ID ER-URVI-001457. [anac:B1E0AD0A68](https://dettaglio-cig.anticorruzione.it/cig/B1E0AD0A68)
- **Saw** 2023-06-01: Comune di Argenta, Decreto-legge 61/2023, Allegato 1: ARGENTA (FE), EMILIA ROMAGNA. Limitatamente alla frazione di Campotto e Lavezzola. [source](https://www.gazzettaufficiale.it/atto/serie_generale/caricaArticolo?art.versione=1&art.idGruppo=8&art.flagTipoArticolo=1&art.codiceRedazionale=23G00074&art.idArticolo=1&art.idSottoArticolo=1&art.idSottoArticolo1=10&art.dataPubblicazioneGazzetta=2023-06-01&art.progressivo=0)  
  **Predicted** If a municipality is on the official list of flood-hit areas, expect a competitive procedure (open, restricted or negotiated) from it that names the flood or the Commissioner's ordinance within 730 days. Window closes 2025-05-31.  
  **Happened** 2025-04-11, 680 days later: COMUNE DI ARGENTA, INDAGINE DI MERCATO PER I LAVORI DI RIPRISTINO ORDINANZA NR. 35/2024 – VIA BASTIA PONENTE – PONTE DI VIA BASTIA PONENTE – VIA PONTE CANALE. [anac:B671073489](https://dettaglio-cig.anticorruzione.it/cig/B671073489)
- **Saw** 2023-06-01: Comune di Fano, Decreto-legge 61/2023, Allegato 1: FANO (PU), MARCHE. Tutto il territorio comunale. [source](https://www.gazzettaufficiale.it/atto/serie_generale/caricaArticolo?art.versione=1&art.idGruppo=8&art.flagTipoArticolo=1&art.codiceRedazionale=23G00074&art.idArticolo=1&art.idSottoArticolo=1&art.idSottoArticolo1=10&art.dataPubblicazioneGazzetta=2023-06-01&art.progressivo=0)  
  **Predicted** If a municipality is on the official list of flood-hit areas, expect a competitive procedure (open, restricted or negotiated) from it that names the flood or the Commissioner's ordinance within 730 days. Window closes 2025-05-31.  
  **Happened** 2023-11-28, 180 days later: Ministero delle Infrastrutture e dei Trasporti - Provveditorato Interregionale alle OO.PP. per la Toscana, le Marche e l'Umbria, CUP E32B22000030006 - CIG A03079F0E5  - Determina a   contrarre prot. n. 21302 del 23/11/2023. [ted:720483-2023](https://ted.europa.eu/en/notice/-/detail/720483-2023)
- **Saw** 2023-06-01: Comune di Pianoro, Decreto-legge 61/2023, Allegato 1: PIANORO (BO), EMILIA ROMAGNA. Limitatamente alla frazione di Paleotto, Botteghino e Livergnano. [source](https://www.gazzettaufficiale.it/atto/serie_generale/caricaArticolo?art.versione=1&art.idGruppo=8&art.flagTipoArticolo=1&art.codiceRedazionale=23G00074&art.idArticolo=1&art.idSottoArticolo=1&art.idSottoArticolo1=10&art.dataPubblicazioneGazzetta=2023-06-01&art.progressivo=0)  
  **Predicted** If a municipality is on the official list of flood-hit areas, expect a competitive procedure (open, restricted or negotiated) from it that names the flood or the Commissioner's ordinance within 730 days. Window closes 2025-05-31.  
  **Happened** 2025-05-14, 713 days later: COMUNE DI PIANORO, RIPRISTINO DELLA VIABILITÀ E DELLE INFRASTRUTTURE STRADALI – PRIORITÀ 6 , IN COMUNE DI PIANORO (BO) GUZZANO. FONDI PNRR M2C4 INVESTIMENTO 2.1A CUP:E87H23002410001- ID ER-URVI-001680. [anac:B6DCE6E783](https://dettaglio-cig.anticorruzione.it/cig/B6DCE6E783)

Signals with no tender (false alarms): 2023-06-01 Comune di Bologna; 2023-06-01 Comune di Bertinoro; 2023-06-01 Comune di Alfonsine.
Tenders with no signal (misses): [anac:BD4E161A8B](https://dettaglio-cig.anticorruzione.it/cig/BD4E161A8B) 2026-10-09; [anac:BCD736E0CA](https://dettaglio-cig.anticorruzione.it/cig/BCD736E0CA) 2026-09-02; [anac:BCD736DFF2](https://dettaglio-cig.anticorruzione.it/cig/BCD736DFF2) 2026-09-02.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-10-30; plus lab/corpus_extra/w4sa-disasters-it-anac.jsonl (383584 tenders). Thresholds: lab/bench.py, top of file.
