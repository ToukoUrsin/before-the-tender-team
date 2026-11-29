# PROVEN: TED prior notices with a planned date: ITA

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 864 in the file, 722 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 35%: 254 of 722 (95% interval 32% to 39%) |
| Baseline 1: same organisations, random days away from the signal's own window | 14% (organisation level; after the signal: 35%; n=722) |
| Baseline 2: matched organisations without the signal | 3.7% (495 control organisations) |
| Same organisations, same length of time just before the signal | 19% |
| Lift over random days | 2.50 (95% interval 2.04 to 3.07) |
| Lift over matched organisations | 9.39 (95% interval 6.41 to 13.77) |
| Lead time (signal to tender) | median 52.5 days; middle half 29.2 to 92.0; 75% at least 30 days ahead (n=254) |
| Real tenders in scope | 6141; caught 405 (6.6%); missed 5736 |
| Of those in Viran's dataset | 36 in scope, 6 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 776 | 23% (179) | 3.7% (225 of 6141) | 2.37 |
| balanced | 90 | 722 | 35% (254) | 6.6% (405 of 6141) | 2.50 |
| wide | 270 | 569 | 44% (253) | 9.0% (553 of 6141) | 1.85 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 722 scoreable signals (need 30)
- PASS **hit rate**: 35%, 95% interval 32% to 39% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.50 (95% interval 2.04 to 3.07) over a baseline of 14%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.39 (95% interval 6.41 to 13.77) over a baseline of 3.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 52.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-14: before 34% (171 of 505), after 38% (83 of 217)

## Leakage
- Signals with any linked tender: 366. Tender on or before the signal (and none after): 17. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 15 (5.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 864.

## Out of time
- cut 2025-10-14: before 34% (171 of 505), after 38% (83 of 217). Holds.

## Organisations
- 255 organisations in the signals, 255 found as buyers in the corpus (123 exact name, 1 by name inside name, 0 by key words, 131 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-02: Scuola Superiore Meridionale, Italy – Telescopes – Fornitura e posa in opera di una stazione osservativa di astronomia ottica e radio per le esigenze della Scuola Superiore Meridionale | planned date of the contract notice (BT-127): 2025-01-31 | notice type pin-only (248-2025). [source](https://ted.europa.eu/en/notice/-/detail/248-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-05-01.  
  **Happened** 2025-04-04, 92 days later: Scuola Superiore Meridionale, FORNITURA E POSA IN OPERA DI UNA STAZIONE OSSERVATIVA DI ASTRONOMIA OTTICA PER LE ESIGENZE DELLA SCUOLA SUPERIORE MERIDIONALE-CUP:F63C24000490001. [ted:217673-2025](https://ted.europa.eu/en/notice/-/detail/217673-2025)
- **Saw** 2025-04-07: Agenzia delle dogane e dei monopoli, Italy – Detection and analysis apparatus – CONSULTAZIONE PRELIMINARE DI MERCATO, AI SENSI DELL’ ART. 77, D.LGS 31 MARZO 2023, N. 36 E SS.MM.II, PER LA FORNITURA, CONSEGNA, GARANZIA, ASSISTENZA E MANUTENZIONE PREVENTIVA, INSTALLAZIONE, MESSA IN SERVIZIO DI N. 1 MACCHINA DA FUMO (VAPING MACHINE) PER F (220552-2025). [source](https://ted.europa.eu/en/notice/-/detail/220552-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-08-13.  
  **Happened** 2025-08-07, 122 days later: AGENZIA DELLE DOGANE E DEI MONOPOLI, Fornitura di attrezzature scientifiche ad elevato contenuto tecnologico per le esigenze dei laboratori chimici di Catania e Palermo. [ted:517317-2025](https://ted.europa.eu/en/notice/-/detail/517317-2025)
- **Saw** 2025-09-11: European Food Safety Authority, Italy – Research and development services and related consultancy services – Developing, organizing and delivering of training activities under the EFSA European Food Risk Assessment Fellowship Programme. | planned date of the contract notice (BT-127): 2025-11-11 | notice type pin-only (592459-2025). [source](https://ted.europa.eu/en/notice/-/detail/592459-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-02-09.  
  **Happened** 2025-09-25, 14 days later: European Food Safety Authority, Scientific Risk Assessment training coordination. [ted:629205-2025](https://ted.europa.eu/en/notice/-/detail/629205-2025)
- **Saw** 2026-05-04: Azienda sanitaria universitaria integrata del Trentino, Italy – Miscellaneous medical devices and products – AVVISO ESPLORATIVO PER MANIFESTAZIONE DI INTERESSE - Dispositivi medici per otorinolaringoiatria | planned date of the contract notice (BT-127): 2026-07-06 | notice type pin-only (304236-2026). [source](https://ted.europa.eu/en/notice/-/detail/304236-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-10-04.  
  **Happened** 2026-06-25, 52 days later: Azienda sanitaria universitaria integrata del Trentino, DM Anestesia, Terapia Intensiva e Rianimazion. [ted:438388-2026](https://ted.europa.eu/en/notice/-/detail/438388-2026)
- **Saw** 2026-05-27: Azienda sanitaria universitaria integrata del Trentino, Italy – Miscellaneous medical devices and products – AVVISO ESPLORATIVO PER MANIFESTAZIONE DI INTERESSE - Materiale consumabile per ventilatori polmonari con tecnologia Nava Servo-n | planned date of the contract notice (BT-127): 2026-06-17 | notice type pin-only (360196-2026). [source](https://ted.europa.eu/en/notice/-/detail/360196-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-09-15.  
  **Happened** 2026-06-25, 29 days later: Azienda sanitaria universitaria integrata del Trentino, DM Anestesia, Terapia Intensiva e Rianimazion. [ted:438388-2026](https://ted.europa.eu/en/notice/-/detail/438388-2026)

Signals with no tender (false alarms): 2023-10-09 European Commission, DG JRC - Joint Research Centre (608823-2023); 2024-12-17 Università degli Studi di Padova (770510-2024); 2025-07-25 Università degli Studi di Padova (489377-2025).
Tenders with no signal (misses): [ted:826233-2026](https://ted.europa.eu/en/notice/-/detail/826233-2026) 2026-11-27; [ted:827633-2026](https://ted.europa.eu/en/notice/-/detail/827633-2026) 2026-11-27; [ted:827817-2026](https://ted.europa.eu/en/notice/-/detail/827817-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
