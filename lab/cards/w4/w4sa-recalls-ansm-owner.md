# DEAD: ANSM safety notice for a device model: its known owners tender the same device class

**Idea.** When a ventilator, pump, heart-support or anaesthesia model gets a field safety corrective action in Europe, the hospitals known to own that model tender a replacement.
**Rule.** If a hospital named a device model in an earlier notice and that model gets a field safety corrective action on the ANSM list, expect its call for tenders in the same device class within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** ANSM list of safety notices (informations de sécurité: recalls and user notices for medical devices), joined to model names in TED notices

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.99, interval 0.91 to 1.07, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 3325 in the file, 2519 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 31%: 793 of 2519 (95% interval 30% to 33%) |
| Baseline 1: same organisations, random days away from the signal's own window | 32% (organisation level; after the signal: 31%; n=2519) |
| Baseline 2: matched organisations without the signal | 13% (1402 control organisations) |
| Same organisations, same length of time just before the signal | 35% |
| Lift over random days | 0.99 (95% interval 0.91 to 1.07) |
| Lift over matched organisations | 2.33 (95% interval 2.08 to 2.62) |
| Lead time (signal to tender) | median 124.0 days; middle half 48.0 to 224.0; 81% at least 30 days ahead (n=793) |
| Real tenders in scope | 67071; caught 2138 (3.2%); missed 64933 |
| Of those in Viran's dataset | 766 in scope, 41 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2810 | 22% (606) | 2.0% (1335 of 67071) | 1.03 |
| balanced | 365 | 2519 | 31% (793) | 3.2% (2138 of 67071) | 0.99 |
| wide | 540 | 2011 | 38% (766) | 3.7% (2492 of 67071) | 0.94 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2519 scoreable signals (need 30)
- PASS **hit rate**: 31%, 95% interval 30% to 33% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.99 (95% interval 0.91 to 1.07) over a baseline of 32%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.33 (95% interval 2.08 to 2.62) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 124.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-11-18: before 33% (589 of 1777), after 27% (204 of 742)

## Leakage
- Signals with any linked tender: 1243. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 27 (3.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-18: before 33% (589 of 1777), after 27% (204 of 742). Does not hold.

## Organisations
- 992 organisations in the signals, 986 found as buyers in the corpus (972 exact name, 10 by name inside name, 4 by key words, 0 by national id); 6 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-23: Klinički bolnički centar Zagreb, ANSM safety notice ANSM systeme-dassistance-ventriculaire-medtronic-heartwaretm-medtronic-heartware-inc (Medtronic/Heartware Inc.): Système d'assistance ventriculaire Medtronic HeartWare™ - Medtronic/Heartware Inc. . Owner evidence: TED notice 187254-2021 of 2021-04-16 names the model.. [source](https://ansm.sante.fr/informations-de-securite/systeme-dassistance-ventriculaire-medtronic-heartwaretm-medtronic-heartware-inc)  
  **Predicted** If a hospital named a device model in an earlier notice and that model gets a field safety corrective action on the ANSM list, expect its call for tenders in the same device class within 365 days. Window closes 2022-12-23.  
  **Happened** 2022-04-26, 124 days later: KLINIČKI BOLNIČKI CENTAR ZAGREB, NABAVA POTROŠNOG MATERIJALA ZA POTREBE EKSTRAKORPORALNE FOTOFEREZE. [ted:217655-2022](https://ted.europa.eu/en/notice/-/detail/217655-2022)
- **Saw** 2022-06-09: A.S.S.T. degli Spedali Civili di Brescia, ANSM safety notice ANSM ventilateur-de-reanimation-carescape-r860-engstrom-carestation-engstrom-pro-datex-ohmeda-inc (Datex Ohmeda Inc): Ventilateur de réanimation – Carescape R860, Engström Carestation, Engström Pro – Datex Oh. Owner evidence: TED notice 143695-2021 of 2021-03-23 names the model.. [source](https://ansm.sante.fr/informations-de-securite/ventilateur-de-reanimation-carescape-r860-engstrom-carestation-engstrom-pro-datex-ohmeda-inc)  
  **Predicted** If a hospital named a device model in an earlier notice and that model gets a field safety corrective action on the ANSM list, expect its call for tenders in the same device class within 365 days. Window closes 2023-06-09.  
  **Happened** 2023-04-04, 299 days later: A.S.S.T. degli Spedali Civili di Brescia, Procedura aperta,aggregata,finalizzata alla conclusione accordo quadro, per fornitura sistemi terapie inalatorie,aspirazione,trattamenti per fibrosi cistica,con materiale consumo,accessori per 72 mesi. [ted:201538-2023](https://ted.europa.eu/en/notice/-/detail/201538-2023)
- **Saw** 2023-07-12: Spital Clinic Judetean de Urgenta "Pius Brinzeu" Timisoara, ANSM safety notice ANSM incubateur-neonatal-couveuse-giraffe-omnibed-et-station-dincubation-giraffe-omnibed-datex-ohmeda-ge-healthcare (GE HealthCare): Incubateur néonatal (couveuse) - Giraffe OmniBed et Station d’incubation Giraffe OmniBed -. Owner evidence: TED notice 125665-2023 of 2023-03-01 nam. [source](https://ansm.sante.fr/informations-de-securite/incubateur-neonatal-couveuse-giraffe-omnibed-et-station-dincubation-giraffe-omnibed-datex-ohmeda-ge-healthcare)  
  **Predicted** If a hospital named a device model in an earlier notice and that model gets a field safety corrective action on the ANSM list, expect its call for tenders in the same device class within 365 days. Window closes 2024-07-11.  
  **Happened** 2024-02-21, 224 days later: Spital Clinic Judetean de Urgenta "Pius Brinzeu" Timisoara, Echipamente medicale în cadrul proiectului Imbunatatirea capacitatii de tratament si screening a pacientului critic neonatal la SCJUPB Timisoara. [ted:106550-2024](https://ted.europa.eu/en/notice/-/detail/106550-2024)
- **Saw** 2024-08-14: Wojewódzki Szpital Specjalistyczny im. Najświętszej Maryi Panny, ANSM safety notice ANSM ventilateur-de-reanimation-et-ventilateur-pour-usage-a-domicile-trilogy-evo-trilogy-evo-o2-trilogy-ev300-philips-respironics (Philips Respironics): Ventilateur de réanimation et ventilateur pour usage à domicile – Trilogy Evo ,Trilogy Evo. Owner evidence: TED notice 574527-20. [source](https://ansm.sante.fr/informations-de-securite/ventilateur-de-reanimation-et-ventilateur-pour-usage-a-domicile-trilogy-evo-trilogy-evo-o2-trilogy-ev300-philips-respironics)  
  **Predicted** If a hospital named a device model in an earlier notice and that model gets a field safety corrective action on the ANSM list, expect its call for tenders in the same device class within 365 days. Window closes 2025-08-14.  
  **Happened** 2024-10-01, 48 days later: Wojewódzki Szpital Specjalistyczny Im. Najświętszej Maryi Panny, DOSTAWA SPRZĘTU MEDYCZNEGO JEDNORAZOWEGO UŻYTKU I  AKCESORIÓW. [ted:588684-2024](https://ted.europa.eu/en/notice/-/detail/588684-2024)
- **Saw** 2025-10-01: Samodzielny Publiczny Zakład Opieki Zdrowotnej Wojewódzki Szpital Specjalistyczny Nr 2, ANSM safety notice ANSM ventilateur-danesthesie-atlan-drager-1 (Dräger): Ventilateur d'anesthésie – Atlan – Dräger . Owner evidence: TED notice 512221-2024 of 2024-08-27 names the model.. [source](https://ansm.sante.fr/informations-de-securite/ventilateur-danesthesie-atlan-drager-1)  
  **Predicted** If a hospital named a device model in an earlier notice and that model gets a field safety corrective action on the ANSM list, expect its call for tenders in the same device class within 365 days. Window closes 2026-10-01.  
  **Happened** 2025-10-16, 15 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej, Dostawy sprzętu jednorazowego i wielorazowego użytku dla SPZOZ w Mławie. [ted:682137-2025](https://ted.europa.eu/en/notice/-/detail/682137-2025)

Signals with no tender (false alarms): 2021-01-13 VšĮ Respublikinė Vilniaus universitetinė ligoninė; 2023-07-11 chu de montpellier; 2024-10-14 ΥΠΟΥΡΓΕΙΟ ΕΘΝΙΚΗΣ ΑΜΥΝΑΣ.
Tenders with no signal (misses): [ted:824574-2026](https://ted.europa.eu/en/notice/-/detail/824574-2026) 2026-11-27; [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27; [ted:824715-2026](https://ted.europa.eu/en/notice/-/detail/824715-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
