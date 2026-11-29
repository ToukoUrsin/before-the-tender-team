# PROVEN: Italy: research ministry recovery-plan project codes (IR, ITEC, PE, PNC)

**Idea.** When the research ministry admits a research-infrastructure or partnership project to funding, its project code is public; the institutes then quote that code in their instrument tenders for three years.
**Rule.** If the research ministry admits a project code to funding, expect a tender notice quoting that code within 1095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Ministero dell'Università e della Ricerca: admission decree tables and final rankings (GEA portal and ministry site)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 76 in the file, 76 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 55%: 42 of 76 (95% interval 44% to 66%) |
| Baseline 1: same organisations, random days away from the signal's own window | 87% (organisation level; after the signal: 98%; n=45) |
| Baseline 2: matched organisations without the signal | 92% (118 control organisations) |
| Same organisations, same length of time just before the signal | 75% |
| Lift over random days | 1.13 (95% interval 0.99 to 1.28) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.03 (95% interval 0.93 to 1.13) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 50 codes ever seen in a notice |
| Lead time (signal to tender) | median 357.0 days; middle half 241.5 to 456.8; 100% at least 30 days ahead (n=42) |
| Real tenders in scope | 1424; caught 87 (6.1%); missed 1337 |
| Of those in Viran's dataset | 13 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 76 | 33% (25) | 2.5% (35 of 1424) | 1.01 |
| balanced | 730 | 76 | 55% (42) | 6.1% (87 of 1424) | 1.13 |
| wide | 1095 | 76 | 61% (46) | 7.9% (112 of 1424) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 76 scoreable signals (need 30)
- PASS **hit rate**: 55%, 95% interval 44% to 66% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 46 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.13 (95% interval 0.99 to 1.28) over a baseline of 87%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 38 of 76 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 357.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-10-30: before 59% (33 of 56), after 45% (9 of 20)

## Leakage
- Signals with any linked tender: 46. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 38. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 50; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 4.

## Out of time
- cut 2022-10-30: before 59% (33 of 56), after 45% (9 of 20). Holds.

## Organisations
- 46 organisations in the signals, 39 found as buyers in the corpus (29 exact name, 7 by name inside name, 3 by key words, 0 by national id); 7 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-28: CNR, IR project SoBigData.it admitted to funding (IR0000013). [source](https://www.gea.mur.gov.it/api/public/documenti/download/fir/Decreti/Decreti%20di%20ammissione%20al%20finanziamento%20Avviso%203264%20del%2028%20dicembre%202021.pdf)  
  **Predicted** If the research ministry admits a project code to funding, expect a tender notice quoting that code within 1095 days. Window closes 2024-06-27.  
  **Happened** 2023-06-20, 357 days later: Istituto di Scienza e Tecnologie dell'Informazione "A.Faedo" (ISTI) del Consiglio Nazionale delle Ricerche (CNR), Procedura aperta ai sensi dell’art. 60 del D.Lgs. 50/2016. [ted:366674-2023](https://ted.europa.eu/en/notice/-/detail/366674-2023)
- **Saw** 2022-06-28: CNR, IR project SEE LIFE admitted to funding (IR0000023). [source](https://www.gea.mur.gov.it/api/public/documenti/download/fir/Decreti/Decreti%20di%20ammissione%20al%20finanziamento%20Avviso%203264%20del%2028%20dicembre%202021.pdf)  
  **Predicted** If the research ministry admits a project code to funding, expect a tender notice quoting that code within 1095 days. Window closes 2024-06-27.  
  **Happened** 2023-09-15, 444 days later: Istituto di Fisiologia Clinica del C.N.R., Fornitura “chiavi in mano” di n. 01 sistema tomografico wholebody dedicato alla diagnosi in modalità ibrida PET/CT. [ted:553914-2023](https://ted.europa.eu/en/notice/-/detail/553914-2023)
- **Saw** 2022-06-28: CNR, IR project iENTRANCE@ENL admitted to funding (IR0000027). [source](https://www.gea.mur.gov.it/api/public/documenti/download/fir/Decreti/Decreti%20di%20ammissione%20al%20finanziamento%20Avviso%203264%20del%2028%20dicembre%202021.pdf)  
  **Predicted** If the research ministry admits a project code to funding, expect a tender notice quoting that code within 1095 days. Window closes 2024-06-27.  
  **Happened** 2022-12-23, 178 days later: Università degli studi Roma Tre, fornitura e posa in opera di un microscopio a doppio fascio Ionico Focalizzato – Scansione Elettronico (FIB-SEM) per il Dipartimento di Ingegneria. [ted:717161-2022](https://ted.europa.eu/en/notice/-/detail/717161-2022)
- **Saw** 2022-06-28: CNR, IR project ITINERIS admitted to funding (IR0000032). [source](https://www.gea.mur.gov.it/api/public/documenti/download/fir/Decreti/Decreti%20di%20ammissione%20al%20finanziamento%20Avviso%203264%20del%2028%20dicembre%202021.pdf)  
  **Predicted** If the research ministry admits a project code to funding, expect a tender notice quoting that code within 1095 days. Window closes 2024-06-27.  
  **Happened** 2023-10-23, 482 days later: Istituto di Ricerca sugli Ecosistemi Terrestri (IRET)  del Consiglio Nazionale delle Ricerche, AFFIDAMENTO DELLA FORNITURA DI TREDICI ANALIZZATORI DI CO2/H2O LI-7200RSF COMPLETI (LI-7550, SMARTFLUX, POMPA, KIT DI MONTAGGIO). [ted:641953-2023](https://ted.europa.eu/en/notice/-/detail/641953-2023)
- **Saw** 2022-07-28: Politecnico di Milano, ITEC project TECHcele admitted to funding (ITEC0000006). [source](https://www.gea.mur.gov.it/api/public/documenti/download/itec/Decreti/Decreti%20di%20ammissione%20al%20finanziamento%20Avviso%203265%20del%2028%20dicembre%202021.pdf)  
  **Predicted** If the research ministry admits a project code to funding, expect a tender notice quoting that code within 1095 days. Window closes 2024-07-27.  
  **Happened** 2023-03-21, 236 days later: Politecnico di Milano, Dialogo competitivo per l'affidamento della realizzazione del Technological Accelerator (TECHCELERA™) mediante un partenariato pubblico-privato. [ted:169110-2023](https://ted.europa.eu/en/notice/-/detail/169110-2023)

Signals with no tender (false alarms): 2022-09-03 ENEA (Agency for New Technologies, Energy and Sustainable Economic Development) (IR0000001); 2022-07-28 Istituto Nazionale di Oceanografia e di Geofisica Sperimentale – OGS (ITEC0000012); 2022-07-28 Università degli Studi di Trento (ITEC0000024).
Tenders with no signal (misses): [ted:819682-2026](https://ted.europa.eu/en/notice/-/detail/819682-2026) 2026-11-25; [ted:811892-2026](https://ted.europa.eu/en/notice/-/detail/811892-2026) 2026-11-23; [ted:813716-2026](https://ted.europa.eu/en/notice/-/detail/813716-2026) 2026-11-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
