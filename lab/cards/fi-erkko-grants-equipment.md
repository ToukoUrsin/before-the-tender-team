# DEAD: Finland: Jane and Aatos Erkko Foundation grants to universities, then a lab-equipment tender

**Idea.** When a private foundation gives a Finnish university a large research grant, that university soon tenders laboratory or scientific equipment.
**Rule.** If a Finnish university, university hospital or research institute is named in a Jane and Aatos Erkko Foundation grant of EUR 500,000 or more, expect that organisation to publish a competition for laboratory, scientific or medical equipment (CPV 38 or 33) 30 to 540 days after the grant was announced.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Jane and Aatos Erkko Foundation: "Donations granted" lists 2023-2025 (jaes.fi) joined to the foundation's records on research.fi (decision date, grant number)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.00, interval 0.95 to 1.05, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 98% of random days are followed by one inside the window, so the best possible lift is 1.02 and the measured one is 1.00

| | |
|---|---|
| Signals | 132 in the file, 65 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 98%: 64 of 65 (95% interval 92% to 100%) |
| Baseline 1: same organisations, random days away from the signal's own window | 98% (organisation level; after the signal: 98%; n=65) |
| Baseline 2: matched organisations without the signal | 52% (39 control organisations) |
| Same organisations, same length of time just before the signal | 97% |
| Lift over random days | 1.00 (95% interval 0.95 to 1.05) |
| Lift over matched organisations | 1.88 (95% interval 1.49 to 2.38) |
| Lead time (signal to tender) | median 78.0 days; middle half 49.2 to 136.0; 100% at least 30 days ahead (n=64) |
| Real tenders in scope | 842; caught 362 (43%); missed 480 |
| Of those in Viran's dataset | 145 in scope, 108 caught |

## What to tune: smallest grant we act on (EUR)
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1000000 | 25 | 96% (24) | 37% (313 of 842) | 0.98 |
| balanced | 500000 | 65 | 98% (64) | 43% (362 of 842) | 1.00 |
| wide | 100000 | 105 | 98% (103) | 45% (378 of 842) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 65 scoreable signals (need 30)
- PASS **hit rate**: 98%, 95% interval 92% to 100% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.95 to 1.05) over a baseline of 98%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.88 (95% interval 1.49 to 2.38) over a baseline of 52%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 5 of 132 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 78.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-10-04: before 100% (45 of 45), after 95% (19 of 20)

## Leakage
- Signals with any linked tender: 127. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 5. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-04: before 100% (45 of 45), after 95% (19 of 20). Does not hold.

## Organisations
- 17 organisations in the signals, 16 found as buyers in the corpus (16 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-10-10: Helsingin yliopisto, Jane and Aatos Erkko Foundation grant (medicine): Extracellular Matrix Microenvironment in Breast Cancer Initiation. 3 years. (JAES-A787/1). [source](https://jaes.fi/tiedotteet/ennatysmaara-avustuksia-riskipitoisille-proof-of-concept-hankkeille/)  
  **Predicted** If a Finnish university, university hospital or research institute is named in a Jane and Aatos Erkko Foundation grant of EUR 500,000 or more, expect that organisation to publish a competition for laboratory, scientific or medical equipment (CPV 38 or 33) 30 to 540 days after the grant was announced. Window closes 2025-04-02.  
  **Happened** 2024-02-23, 136 days later: University of Helsinki, Two Photon polymerization laser micro 3D bio-printer. [ted:113277-2024](https://ted.europa.eu/en/notice/-/detail/113277-2024)
- **Saw** 2023-12-19: Åbo Akademi, Jane and Aatos Erkko Foundation grant (technology): The next generation biohybrid systems for photosynthetic fuels and chemicals production. 5 years. (JAES-A801/2). [source](https://jaes.fi/tiedotteet/32-miljoonaa-euroa-tieteelle-ja-taiteelle-vuonna-2023/)  
  **Predicted** If a Finnish university, university hospital or research institute is named in a Jane and Aatos Erkko Foundation grant of EUR 500,000 or more, expect that organisation to publish a competition for laboratory, scientific or medical equipment (CPV 38 or 33) 30 to 540 days after the grant was announced. Window closes 2025-06-11.  
  **Happened** 2024-07-23, 217 days later: Åbo Akademi, High-precision printing system. [ted:440563-2024](https://ted.europa.eu/en/notice/-/detail/440563-2024)
- **Saw** 2024-06-11: Tampereen korkeakoulusäätiö sr, Jane and Aatos Erkko Foundation grant (medicine): EVIL-AI (”evil eye”) – The identification and the mitigation of the negative effects of Artificial Intelligence Agents (JAES-A840/1). [source](https://jaes.fi/tiedotteet/merkittava-avustuskokonaisuussuomalaiselle-musiikkikoulutukselle/)  
  **Predicted** If a Finnish university, university hospital or research institute is named in a Jane and Aatos Erkko Foundation grant of EUR 500,000 or more, expect that organisation to publish a competition for laboratory, scientific or medical equipment (CPV 38 or 33) 30 to 540 days after the grant was announced. Window closes 2025-12-03.  
  **Happened** 2024-08-26, 76 days later: Tampere University Foundation sr, Flip-chip bonder. [ted:509783-2024](https://ted.europa.eu/en/notice/-/detail/509783-2024)
- **Saw** 2025-04-02: Turun yliopisto, Jane and Aatos Erkko Foundation grant (medicine): Towards new diagnostic and therapeutic approaches (EarlyAD): Immunometabolic mechanisms and disease progression in the early stages of Alzheimer’s disease. 3 vuotta. (JAES-A884/1). [source](https://jaes.fi/en/releases/11-million-euros-from-the-jane-and-aatos-erkko-foundation-for-medical-science-and-culture/)  
  **Predicted** If a Finnish university, university hospital or research institute is named in a Jane and Aatos Erkko Foundation grant of EUR 500,000 or more, expect that organisation to publish a competition for laboratory, scientific or medical equipment (CPV 38 or 33) 30 to 540 days after the grant was announced. Window closes 2026-09-24.  
  **Happened** 2025-05-19, 47 days later: Åbo Akademi, Invitation to tender for a cyclotron. [ted:321494-2025](https://ted.europa.eu/en/notice/-/detail/321494-2025)
- **Saw** 2025-04-02: Helsingin yliopisto, Jane and Aatos Erkko Foundation grant (medicine): Genomic Background of Uterine Tumors 3 years. (JAES-A890/1). [source](https://jaes.fi/en/releases/11-million-euros-from-the-jane-and-aatos-erkko-foundation-for-medical-science-and-culture/)  
  **Predicted** If a Finnish university, university hospital or research institute is named in a Jane and Aatos Erkko Foundation grant of EUR 500,000 or more, expect that organisation to publish a competition for laboratory, scientific or medical equipment (CPV 38 or 33) 30 to 540 days after the grant was announced. Window closes 2026-09-24.  
  **Happened** 2025-05-06, 34 days later: University of Helsinki, Spectral analyzing flow cytometer. [ted:289020-2025](https://ted.europa.eu/en/notice/-/detail/289020-2025)

Signals with no tender (false alarms): 2024-12-31 Taideyliopisto (JAES-NODATE2024-2/1).
Tenders with no signal (misses): [ted:807537-2026](https://ted.europa.eu/en/notice/-/detail/807537-2026) 2026-11-20; [ted:786630-2026](https://ted.europa.eu/en/notice/-/detail/786630-2026) 2026-11-12; [ted:736023-2026](https://ted.europa.eu/en/notice/-/detail/736023-2026) 2026-10-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
