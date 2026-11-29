# PARTIAL: Italy: project code (CUP) registered for a works project of EUR 5,404,000 or more (all codes to 2026-11-14)

**Idea.** Every Italian public investment gets a project code before money is committed; when a new code for a works project of EUR 5,404,000 or more appears in the open register, the tender that quotes the code follows.
**Rule.** If a project code for a works project of EUR 5,404,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (206 of 1351 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.05 (95% interval 1.96 to 2.15) over a baseline of 41%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (12% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 5842 in the file, 3019 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 20%: 616 of 3019 (95% interval 19% to 22%) |
| Baseline 1: same organisations, random days away from the signal's own window | 41% (organisation level; after the signal: 84%; n=2888) |
| Baseline 2: matched organisations without the signal | 64% (753 control organisations) |
| Same organisations, same length of time just before the signal | 79% |
| Lift over random days | 2.05 (95% interval 1.96 to 2.15) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.31 (95% interval 1.27 to 1.35) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 442 of 2239 codes ever seen in a notice |
| Lead time (signal to tender) | median 191.5 days; middle half 68.0 to 364.5; 87% at least 30 days ahead (n=616) |
| Real tenders in scope | 29229; caught 1116 (3.8%); missed 28113 |
| Of those in Viran's dataset | 225 in scope, 0 caught |

## What to tune: smallest tender lot that counts
Fewer false alarms: raise the smallest tender that counts: predict only large tenders. Fewer misses: lower the smallest tender that counts: small purchases count as hits too.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 216000.0 | 3019 | 19% (559) | 3.5% (953 of 27212) | 2.01 |
| balanced | 40000.0 | 3019 | 20% (616) | 3.8% (1116 of 29229) | 2.05 |
| wide | 0.0 | 3019 | 21% (636) | 3.9% (1192 of 30662) | 2.02 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3019 scoreable signals (need 30)
- PASS **hit rate**: 20%, 95% interval 19% to 22% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 206 of 1351 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.05 (95% interval 1.96 to 2.15) over a baseline of 41%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 5842 of 5842 dates are estimates; scored 0 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 12% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 191.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-20: before 22% (461 of 2113), after 17% (155 of 906)

## Leakage
- Signals with any linked tender: 1351. Tender on or before the signal (and none after): 164. Same procedure as the signal: 0. Share not ahead: 12%.
- Hits inside 7 days: 29 (4.7%). Signals dated by an archive copy or an estimate: 5842. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 2239; already in a notice on or before the signal date: 442; only ever in awards, direct awards or prior notices (no call): 888.

## Out of time
- cut 2025-01-20: before 22% (461 of 2113), after 17% (155 of 906). Holds.

## Organisations
- 5332 organisations in the signals, 5104 found as buyers in the corpus (1145 exact name, 806 by name inside name, 121 by key words, 3032 by national id); 228 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-06-19: COMUNE DI MILANO - MI -, STRADE COMUNALI*MUNICIPI DA 1 A 89*MANUFATTI DI SCAVALCAMENTO E SOTTOPASSI - LOTTO 5 [INFRASTRUTTURE DI TRASPORTO / STRADALI] (B47H21009170004). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/B47H21009170004)  
  **Predicted** If a project code for a works project of EUR 5,404,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2025-12-11.  
  **Happened** 2025-06-18, 364 days later: Comune di Milano, ACCORDO QUADRO N.23 2025
ACCORDO QUADRO CON UNICO OPERATORE ECONOMICO AI SENSI DELL'ART. 59 DEL D. LGS. N. 36/2023 PER INTERVENTI DI MANUTENZIONE E RISTRUTTURAZIONE MANUFATTI DI SCAVALCAMENTO E SOTTOPASSI - LOTTO 5 - MUNICIPI DA 1 A 9 - CUP B47H21009170004. [ted:392640-2025](https://ted.europa.eu/en/notice/-/detail/392640-2025)
- **Saw** 2024-08-02: COMUNE DI CERNUSCO SUL NAVIGLIO - MILANO -, EDIFICI DI PROPRIETA' COMUNALE IN CERNUSCO SUL NAVIGLIO (MI)*VIA VARIE*SERVIZI DI GESTIONE, CONDUZIONE E MANUTENZIONE DEGLI IMPIANTI DI CLIMATIZZAZIONE E LA REALIZZAZIONE DEGLI INTERVENTI DI EFFICIENTAMENTO ENERGETICO DE [INFRASTRUTTURE SOCIALI / DIREZIONALI E AMMINISTRATIVE] (G94J24000230007). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/G94J24000230007)  
  **Predicted** If a project code for a works project of EUR 5,404,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2026-01-24.  
  **Happened** 2024-10-09, 68 days later: COMUNE DI CERNUSCO SUL NAVIGLIO, FORMANO OGGETTO DEL CONTRATTO TUTTE LE ATTIVITÀ DESCRITTE NEL DOCUMENTO PROGETTO DI GESTIONE E DI SEGUITO RIEPILOGATE A TITOLO ESEMPLIFICATIVO E NON ESAUSTIVO:A. PREDISPOSIZIONE DEL PROGETTO ESECUTIVO. [anac:B352F9E81B:G94J24000230007](https://dettaglio-cig.anticorruzione.it/cig/B352F9E81B)
- **Saw** 2024-11-12: ROMA CAPITALE, MANUTENZIONE ORDINARIA E STRAORDINARIA COMPLESSA NON STRUTTURALE SU PATRIMONIO DISPONIBILE ED INDISPONIBILE DI PROPRIETA' O IN USO A ROMA CAPITALE.*PIAZZA GIOVANNI DA VERRAZZANO*MANUTENZIONE ORDINARIA E STRAORDINARIA COM [INFRASTRUTTURE SOCIALI / ALTRE INFRASTRUTTURE SOCIALI] (J89D24000230004). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/J89D24000230004)  
  **Predicted** If a project code for a works project of EUR 5,404,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2026-05-06.  
  **Happened** 2026-02-25, 470 days later: RISORSE PER ROMA S.P.A., PROCEDURA NEGOZIATA SENZA BANDO, AI SENSI DELL'ART. 50, COMMA 1, LETT. C) DEL D.LGS. N. 36/2023, PER L'AFFIDAMENTO DEI LAVORI DI MANUTENZIONE STRAORDINARIA DEL PARCHEGGIO PUBBLICO SITO IN VIA BENEDETT. [anac:BA96C6BED7:J89D24000230004](https://dettaglio-cig.anticorruzione.it/cig/BA96C6BED7)
- **Saw** 2025-01-04: ASL DI TARANTO, REALIZZAZIONE DI NUOVI CORPI DI FABBRICA NELLAREA DELLOSPEDALE SAN CATALDO DI TARANTO DA ADIBIRE  A POLO OSPEDALIERO UNIVERSITARIO*VIA ALBERTO SORDI*IL PROGETTO ESECUTIVO REALIZZANDO  NUOVO OSPEDALE SAN CATALDO È STATO [INFRASTRUTTURE SOCIALI / SANITARIE] (E55F24000630002). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/E55F24000630002)  
  **Predicted** If a project code for a works project of EUR 5,404,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2026-06-28.  
  **Happened** 2025-01-27, 23 days later: ASL TARANTO, OFFERTA ECONOMICA. [anac:B55711A2C8:E55F24000630002](https://dettaglio-cig.anticorruzione.it/cig/B55711A2C8)
- **Saw** 2025-05-20: AZIENDA SANITARIA PROVINCIALE TRAPANI, LAVORI DI COMPLETAMENTO DEL NUOVO PADIGLIONE PER LE EMERGENZE EPIDEMIOLOGICHE DELLOSPEDALE DI MARSALA - REALIZZAZIONE DI 10 POSTI LETTO DI TERAPIA INTENSIVA E 6 POSTI LETTO DI TERAPIA SUBINTENSIVA*VIA SALEMI*COMPLETAMEN [INFRASTRUTTURE SOCIALI / SANITARIE] (G88I25000190003). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/G88I25000190003)  
  **Predicted** If a project code for a works project of EUR 5,404,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public. Window closes 2026-11-11.  
  **Happened** 2025-11-27, 191 days later: AZIENDA SANITARIA PROVINCIALE, LAVORI DI COMPLETAMENTO DEL NUOVO PADIGLIONE PER LE EMERGENZE EPIDEMIOLOGICHE DELL'OSPEDALE PAOLO BORSELLINO DI MARSALA - REALIZZAZIONE DI 10 POSTI LETTO DI TERAPIA INTENSIVA E 6 POSTI LETTO DI TERAPI. [anac:B94AB8DDC4:G88I25000190003](https://dettaglio-cig.anticorruzione.it/cig/B94AB8DDC4)

Signals with no tender (false alarms): 2024-01-11 COMUNE DI ROFRANO - SALERNO - (B78H23015910009); 2024-07-12 soggetto privato (F88B24000080007); 2025-01-16 ADISU PUGLIA (H99I24001210002).
Tenders with no signal (misses): [ted:824616-2026](https://ted.europa.eu/en/notice/-/detail/824616-2026) 2026-11-27; [ted:824646-2026](https://ted.europa.eu/en/notice/-/detail/824646-2026) 2026-11-27; [ted:824816-2026](https://ted.europa.eu/en/notice/-/detail/824816-2026) 2026-11-27.

## Earlier claim
- {"where": "lab/cards/it-cup-works-large.json (same rule, codes generated 2024-01-01..2025-04-30)", "text": "PROVEN   it-cup-works-large                               n=2901   hit=0.1937  random=0.4096  lift=2.03  lead=202.0  caught=0.0292"}

Corpus: 4,720,359 notices (2,120,847 calls), 2017-02-27 to 2026-11-27; plus lab/corpus_extra/w4f-it-anac-cig-cup.jsonl (92227 tenders). Thresholds: lab/bench.py, top of file.
