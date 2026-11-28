# DEAD: EU: ERC grants of EUR 1.5m+ to a host institution, then an instrument tender by the host

**Idea.** A professor who has just won a big ERC grant has money for equipment, so the host university tenders a scientific instrument within a year.
**Rule.** If an EU or EEA organisation is the beneficiary of EUR 2 million or more in a newly signed ERC grant, expect that organisation to publish a competition for laboratory, optical or precision equipment (CPV 38) within 365 days of the signature date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** CORDIS open data, Horizon Europe projects (project.csv + organization.csv, snapshot of 5 Nov 2026)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.01, interval 0.97 to 1.05, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 81% of random days are followed by one inside the window, so the best possible lift is 1.24 and the measured one is 1.01

| | |
|---|---|
| Signals | 2524 in the file, 1122 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 82%: 915 of 1122 (95% interval 79% to 84%) |
| Baseline 1: same organisations, random days away from the signal's own window | 81% (organisation level; after the signal: 82%; n=1122) |
| Baseline 2: matched organisations without the signal | 75% (747 control organisations) |
| Same organisations, same length of time just before the signal | 81% |
| Lift over random days | 1.01 (95% interval 0.97 to 1.05) |
| Lift over matched organisations | 1.09 (95% interval 1.04 to 1.14) |
| Lead time (signal to tender) | median 39.0 days; middle half 15.0 to 97.0; 58% at least 30 days ahead (n=915) |
| Real tenders in scope | 9316; caught 4209 (45%); missed 5107 |
| Of those in Viran's dataset | 325 in scope, 169 caught |

## What to tune: smallest ERC share we act on (EUR)
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 2400000 | 776 | 81% (632) | 39% (3592 of 9316) | 1.00 |
| balanced | 2000000 | 1122 | 82% (915) | 45% (4209 of 9316) | 1.01 |
| wide | 1500000 | 2057 | 82% (1678) | 64% (5939 of 9316) | 1.02 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1122 scoreable signals (need 30)
- PASS **hit rate**: 82%, 95% interval 79% to 84% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.01 (95% interval 0.97 to 1.05) over a baseline of 81%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.09 (95% interval 1.04 to 1.14) over a baseline of 75%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 39.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-02-14: before 82% (642 of 785), after 81% (273 of 337)

## Leakage
- Signals with any linked tender: 1949. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 114 (12%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-02-14: before 82% (642 of 785), after 81% (273 of 337). Does not hold.

## Organisations
- 492 organisations in the signals, 441 found as buyers in the corpus (419 exact name, 15 by name inside name, 7 by key words, 0 by national id); 51 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-17: UNIVERSITEIT GENT, ERC grant ERC-2022-COG 'PASTIME': Memory dependent PAth Sampling methods for understanding long TIMEscale molecular processes (101086145). [source](https://cordis.europa.eu/project/id/101086145)  
  **Predicted** If an EU or EEA organisation is the beneficiary of EUR 2 million or more in a newly signed ERC grant, expect that organisation to publish a competition for laboratory, optical or precision equipment (CPV 38) within 365 days of the signature date. Window closes 2024-03-16.  
  **Happened** 2023-06-22, 97 days later: Universiteit Gent, RASTER ELECTRONEN MICROSCOOPZie bestek. [ted:373389-2023](https://ted.europa.eu/en/notice/-/detail/373389-2023)
- **Saw** 2024-04-23: PHILIPPS UNIVERSITAET MARBURG, ERC grant ERC-2023-ADG 'K-S-H-Raksa': Saving the Kashmirian Sanskrit Heritage (101141738). [source](https://cordis.europa.eu/project/id/101141738)  
  **Predicted** If an EU or EEA organisation is the beneficiary of EUR 2 million or more in a newly signed ERC grant, expect that organisation to publish a competition for laboratory, optical or precision equipment (CPV 38) within 365 days of the signature date. Window closes 2025-04-23.  
  **Happened** 2024-05-08, 15 days later: Philipps-Universität Marburg, Beschaffung Streak-Kamera-Messplatz in 2 Losen. [ted:272946-2024](https://ted.europa.eu/en/notice/-/detail/272946-2024)
- **Saw** 2024-11-30: RIJKSUNIVERSITEIT GRONINGEN, ERC grant ERC-2024-SyG 'MetaDivide': Metabolism-driven division of minimal cell-like systems (101167181/1). [source](https://cordis.europa.eu/project/id/101167181)  
  **Predicted** If an EU or EEA organisation is the beneficiary of EUR 2 million or more in a newly signed ERC grant, expect that organisation to publish a competition for laboratory, optical or precision equipment (CPV 38) within 365 days of the signature date. Window closes 2025-11-30.  
  **Happened** 2024-12-05, 5 days later: Rijksuniversiteit Groningen, NMR equipment and upgrades. [ted:742279-2024](https://ted.europa.eu/en/notice/-/detail/742279-2024)
- **Saw** 2025-04-14: FUNDACIO INSTITUT DE RECERCA CONTRA LA LEUCEMIA JOSEP CARRERAS, ERC grant ERC-2024-SyG 'BEMOSAIC': Decoding endothelial cell BEhavioral MOSAICism within single vessels (101167365). [source](https://cordis.europa.eu/project/id/101167365)  
  **Predicted** If an EU or EEA organisation is the beneficiary of EUR 2 million or more in a newly signed ERC grant, expect that organisation to publish a competition for laboratory, optical or precision equipment (CPV 38) within 365 days of the signature date. Window closes 2026-04-14.  
  **Happened** 2025-10-16, 185 days later: FUNDACIÓ INSTITUT RECERCA CONTRA LA LEUCÈMIA JOSEP CARRERAS, SUBMINISTRAMENT I INSTAL·LACIÓ D’UN CITÒMETRE SEPARADOR CEL·LULAR I DOS CITÒMETRES ANALITZADORS DE FLUX. [ted:681054-2025](https://ted.europa.eu/en/notice/-/detail/681054-2025)
- **Saw** 2025-08-28: AARHUS UNIVERSITET, ERC grant ERC-2024-ADG 'RanGe': Random dynamics and Geometric analysis (101199772). [source](https://cordis.europa.eu/project/id/101199772)  
  **Predicted** If an EU or EEA organisation is the beneficiary of EUR 2 million or more in a newly signed ERC grant, expect that organisation to publish a competition for laboratory, optical or precision equipment (CPV 38) within 365 days of the signature date. Window closes 2026-08-28.  
  **Happened** 2025-10-06, 39 days later: Aarhus Universitet, Udbud af Blandede forbrugsartikler og forbrugsartikler til blodtagning til danske universiteter (KU, AU, AAU, DTU, SDU). [ted:652169-2025](https://ted.europa.eu/en/notice/-/detail/652169-2025)

Signals with no tender (false alarms): 2023-02-17 UNIVERSITAETSKLINIKUM HAMBURG-EPPENDORF (101071843/3); 2024-02-20 STICHTING RADBOUD UNIVERSITEIT (101118536/1); 2024-11-21 INSTITUT NATIONAL DE LA SANTE ET DE LA RECHERCHE MEDICALE (101140666).
Tenders with no signal (misses): [ted:826170-2026](https://ted.europa.eu/en/notice/-/detail/826170-2026) 2026-11-27; [ted:827835-2026](https://ted.europa.eu/en/notice/-/detail/827835-2026) 2026-11-27; [ted:822926-2026](https://ted.europa.eu/en/notice/-/detail/822926-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
