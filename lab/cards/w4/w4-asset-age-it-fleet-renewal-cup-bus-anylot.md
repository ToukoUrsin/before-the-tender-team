# DEAD: Italy: project code to buy buses -> any vehicle purchase lot quoting the code

**Idea.** A project code (CUP) registered as "purchase of goods" for buses, trains, fire vehicles or ambulances is a dated public promise to buy vehicles: the body has the money line and must quote the code in every lot it buys under it. Most of the 2021-2022 codes are fleet-renewal lines of the recovery plan (M2C2 4.4.1 buses, 4.4.2 regional trains, 4.4.3 fire vehicles) and of the national sustainable-mobility plan.
**Rule.** If a public body or transport company registers a project code to buy buses, expect a vehicle purchase lot of any procedure quoting the same code within 540 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: DEAD.** not ahead of the tender: 69% of linked signals have the tender on or before the signal or in the same procedure

| | |
|---|---|
| Signals | 770 in the file, 770 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 112 of 770 (95% interval 12% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 42% (organisation level; after the signal: 85%; n=483) |
| Baseline 2: matched organisations without the signal | 72% (406 control organisations) |
| Same organisations, same length of time just before the signal | 83% |
| Lift over random days | 2.03 (95% interval 1.82 to 2.27) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.18 (95% interval 1.10 to 1.26) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 384 of 486 codes ever seen in a notice |
| Lead time (signal to tender) | median 334.5 days; middle half 176.0 to 424.8; 96% at least 30 days ahead (n=112) |
| Real tenders in scope | 6533; caught 122 (1.9%); missed 6411 |
| Of those in Viran's dataset | 30 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 770 | 7.7% (59) | 1.3% (83 of 6533) | 1.87 |
| balanced | 540 | 770 | 15% (112) | 1.9% (122 of 6533) | 2.03 |
| wide | 1095 | 120 | 54% (65) | 3.0% (195 of 6533) | 2.38 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 770 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 12% to 17% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 382 of 484 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.03 (95% interval 1.82 to 2.27) over a baseline of 42%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 69% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 334.5 days (need 30)
- FAIL **holds after the cut date**: cut 2023-12-19: before 42% (51 of 122), after 9.4% (61 of 648)

## Leakage
- Signals with any linked tender: 484. Tender on or before the signal (and none after): 334. Same procedure as the signal: 0. Share not ahead: 69%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 770. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 486; already in a notice on or before the signal date: 384; only ever in awards, direct awards or prior notices (no call): 2.

## Out of time
- cut 2023-12-19: before 42% (51 of 122), after 9.4% (61 of 648). Does not hold.

## Organisations
- 225 organisations in the signals, 200 found as buyers in the corpus (23 exact name, 38 by name inside name, 15 by key words, 124 by national id); 25 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-20: COMUNE DI CATANIA - CT -, COMUNE DI CATANIA*COMUNE DI CATANIA*BUS ELETTRICI E A IDROGENO [bus] (D60J22000020006). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/D60J22000020006)  
  **Predicted** If a public body or transport company registers a project code to buy buses, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2023-07-18, 424 days later: AZIENDA METROPOLITANA TRASPORTI CATANIA S.P.A., FORNITURA DI N. 75 AUTOBUS ELETTRICI CORTI KARSAN. [anac:9968616A27:D60J22000020006](https://dettaglio-cig.anticorruzione.it/cig/9968616A27)
- **Saw** 2023-01-31: soggetto privato (holder name masked in OpenCUP), RINNOVO PARCO AUTOBUS TPL*VIA CORSO MAZZINI 619*AUTOBUS CICLO OTTO CNG [bus] (E30B22000030001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/E30B22000030001)  
  **Predicted** If a public body or transport company registers a project code to buy buses, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2024-07-24.  
  **Happened** 2023-12-30, 333 days later: AUTOSERVIZI CERELLA S.R.L., PROCEDURA DI GARA PER LA FORNITURA DI DUE AUTOBUS CLASSE METANO LUNGHEZZA 6.30 M A 9 MT. [anac:A04874272B:E30B22000030001](https://dettaglio-cig.anticorruzione.it/cig/A04874272B)
- **Saw** 2024-02-14: COMUNE DI ALESSANDRIA - AL -, PIANO STRATEGICO DELLA MOBILITÀ SOSTENIBILE: ACQUISTO DI BUS ELETTRICI E A METANO CON CONTRIBUTI DI CUI ALL'ART. 3 DEL DPCM 17 APRILE 2019*COMUNE DI ALESSANDRIA*AUTOBUS [bus] (I30J20000000001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/I30J20000000001)  
  **Predicted** If a public body or transport company registers a project code to buy buses, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-08-05, 173 days later: AMAG MOBILITA' S.P.A., AUTOBUS URBANI CORTI CNG AMAG. [anac:B2AFC62C41:I30J20000000001](https://dettaglio-cig.anticorruzione.it/cig/B2AFC62C41)
- **Saw** 2024-02-14: REGIONE MARCHE, REGIONE MARCHE  PIANO STRATEGICO NAZIONALE DELLA MOBILITÀ SOSTENIBILE - PROGRAMMA DI INVESTIMENTO PER IL RINNOVO DEL MATERIALE ROTABILE PER TRASPORTO PUBBLICO LOCALE SU GOMMA DELLA REGIONE MARCHE E RELATIVE INFRASTRUTTURE DI SUPPORTO -ANNUALITÀ 2019-2033*VIA TERRITORIO REGIONALE [bus] (B79J20002820008). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/B79J20002820008)  
  **Predicted** If a public body or transport company registers a project code to buy buses, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-04-19, 65 days later: ATAC CIVITANOVA S.P.A., GARA A PROCEDURA APERTA PER LA FORNITURA DI N.1 AUTOBUS URBANO NUOVO A METANO MT. 7.70-8.30. [anac:B152F2FBEC:B79J20002820008](https://dettaglio-cig.anticorruzione.it/cig/B152F2FBEC)
- **Saw** 2024-02-14: COMUNE DI PAVIA - PV -, ACQUISTO DI VEICOLI ADIBITI AL TRASPORTO PUBBLICO LOCALE - PIANO STRATEGICO NAZIONALE DELLA MOBILITÀ SOSTENIBILE - CONTRIBUTI DI CUI ALLARTICOLO 3 DPCM 17 APRILE 2019 [B2]*COMUNE DI PAVIA*AUTOBUS [bus] (G19J20001790001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/G19J20001790001)  
  **Predicted** If a public body or transport company registers a project code to buy buses, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2025-05-15, 456 days later: AUTO GUIDOVIE ITALIANE SOCIETA' PER AZIONI ENUNCIABILE ANCHE, IN FORMA ABBREVIATA AUTOGUIDOVIE S.P.A. O AGI S.P.A., FORNITURA DI HW E SW AVM PER 10 BUS DESTINATI AL T.P.L. DI PAVIA. [anac:B6DD3B4193:G19J20001790001](https://dettaglio-cig.anticorruzione.it/cig/B6DD3B4193)

Signals with no tender (false alarms): 2024-02-14 soggetto privato (holder name masked in OpenCUP) (B10B21000000007); 2024-02-14 COMUNE DI PALERMO - PA - (D70J08000000005); 2024-02-14 soggetto privato (holder name masked in OpenCUP) (H30J20000040009).
Tenders with no signal (misses): [ted:749197-2026](https://ted.europa.eu/en/notice/-/detail/749197-2026) 2026-10-29; [ted:749250-2026](https://ted.europa.eu/en/notice/-/detail/749250-2026) 2026-10-29; [ted:749452-2026](https://ted.europa.eu/en/notice/-/detail/749452-2026) 2026-10-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-03-28 to 2026-10-29; plus lab/corpus_extra/w4-asset-age-it-anac-cig-vehicle-fleets.jsonl (1475 tenders). Thresholds: lab/bench.py, top of file.
