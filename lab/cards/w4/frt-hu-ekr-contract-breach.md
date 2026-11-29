# PARTIAL: Hungary: a buyer reports its supplier to the public register of serious contract breaches

**Idea.** When a buyer terminates a contract because the supplier seriously breached it, the need is still there and the buyer must buy the same object again.
**Rule.** If a Hungarian buyer reports a supplier to the public register of serious contract breaches, expect a new competition notice from that buyer for the same object within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** EKR public registers, 'Szerződésszegések' (serious contract breaches reported by buyers to the Public Procurement Authority under Kbt. 142. § (5), kept public for three years)

**Verdict: PARTIAL.** fails: enough signals (14 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.10 (95% interval 0.41 to 2.93) over a baseline of 32%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 3.67 (95% interval 0.70 to 19.24) over a baseline of 7.1%; need 1.5 with the lower end above 1.2); fails: signal dates are public dates (41 of 41 dates are estimates and the file does not say how late the real public day can be (limit 10%)); fails: holds after the cut date (cut 2024-07-04: before 30% (3 of 10), after 50% (2 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 41 in the file, 14 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 36%: 5 of 14 (95% interval 16% to 61%) |
| Baseline 1: same organisations, random days away from the signal's own window | 32% (organisation level; after the signal: 36%; n=14) |
| Baseline 2: matched organisations without the signal | 7.1% (111 control organisations) |
| Same organisations, same length of time just before the signal | 21% |
| Lift over random days | 1.10 (95% interval 0.41 to 2.93) |
| Lift over matched organisations | 3.67 (95% interval 0.70 to 19.24) |
| Lead time (signal to tender) | median 99.0 days; middle half 50.0 to 103.0; 100% at least 30 days ahead (n=5) |
| Real tenders in scope | 1503; caught 12 (0.8%); missed 1491 |
| Of those in Viran's dataset | 13 in scope, 0 caught |

## What to tune: how hard the consequence was (termination, and the kind of contract)
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["terminated or rescinded, services or supplies"] | 9 | 44% (4) | 0.7% (10 of 1503) | 1.04 |
| balanced | ["terminated or rescinded, services or supplies", "terminated or rescinded, works"] | 14 | 36% (5) | 0.8% (12 of 1503) | 1.10 |
| wide | ["terminated or rescinded, services or supplies", "terminated or rescinded, works", "other sanction or none stated"] | 27 | 26% (7) | 1.3% (20 of 1503) | 0.94 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 14 scoreable signals (need 30)
- PASS **hit rate**: 36%, 95% interval 16% to 61% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.10 (95% interval 0.41 to 2.93) over a baseline of 32%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 3.67 (95% interval 0.70 to 19.24) over a baseline of 7.1%; need 1.5 with the lower end above 1.2
- FAIL **signal dates are public dates**: 41 of 41 dates are estimates and the file does not say how late the real public day can be (limit 10%)
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 99.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-07-04: before 30% (3 of 10), after 50% (2 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 8. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 41. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-07-04: before 30% (3 of 10), after 50% (2 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 38 organisations in the signals, 31 found as buyers in the corpus (10 exact name, 0 by name inside name, 0 by key words, 21 by national id); 7 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-20: Encs Város Önkormányzata, Register of serious contract breaches: Encs Város Önkormányzata reported that Takács és Társa Sütőipari és Kereskedelmi Korlátolt Felelősségű Társaság (tax no. 11447108205) seriously breached the contract "Élelmiszerek beszerzése 2 termékcsoportban – 1. rész: Kenyér és pékáru" (supplies); breach dat (EKR-SZSZ-43355). [source](https://ekr.gov.hu/nyilvantartasok/api/szerzodesszeges/43355)  
  **Predicted** If a Hungarian buyer reports a supplier to the public register of serious contract breaches, expect a new competition notice from that buyer for the same object within 365 days. Window closes 2024-03-19.  
  **Happened** 2023-06-27, 99 days later: Encs Város Önkormányzata, Élelmiszerek beszerzése 2023. [ted:382046-2023](https://ted.europa.eu/en/notice/-/detail/382046-2023)
- **Saw** 2024-04-04: Fővárosi Vízművek Zártkörűen Működő Részvénytársaság, Register of serious contract breaches: Fővárosi Vízművek Zártkörűen Működő Részvénytársaság reported that Société Étoile Első Francia-Magyar Kft. (tax no. 32155927243) seriously breached the contract "Takarítási feladatok ellátása" (services); breach dated 2024-04-04; consequence: FELMONDASHOZ_VEZET (EKR-SZSZ-71161). [source](https://ekr.gov.hu/nyilvantartasok/api/szerzodesszeges/71161)  
  **Predicted** If a Hungarian buyer reports a supplier to the public register of serious contract breaches, expect a new competition notice from that buyer for the same object within 365 days. Window closes 2025-04-04.  
  **Happened** 2024-07-16, 103 days later: Fővárosi Vízművek Zártkörűen Működő Részvénytársaság, Takarítási feladatok ellátása 5 részben. [ted:426176-2024](https://ted.europa.eu/en/notice/-/detail/426176-2024)
- **Saw** 2024-07-04: MVM Égáz-Dégáz Földgázhálózati Zrt., Register of serious contract breaches: MVM Égáz-Dégáz Földgázhálózati Zrt. reported that Alfa Gázgépész Korlátolt Felelősségű Társaság (tax no. 27044704202) seriously breached the contract "Gázelosztó vezeték tervezése – 4. rész: Tervezés Bajai és Kiskunhalasi Üzemegység" (services); breach dated 20 (EKR-SZSZ-76102). [source](https://ekr.gov.hu/nyilvantartasok/api/szerzodesszeges/76102)  
  **Predicted** If a Hungarian buyer reports a supplier to the public register of serious contract breaches, expect a new competition notice from that buyer for the same object within 365 days. Window closes 2025-07-04.  
  **Happened** 2024-08-22, 49 days later: MVM Égáz-Dégáz Földgázhálózati Zrt., Gázelosztó vezetékek kivitelezése. [ted:504548-2024](https://ted.europa.eu/en/notice/-/detail/504548-2024)
- **Saw** 2024-08-21: Székesfehérvár Megyei Jogú Város Önkormányzata, Register of serious contract breaches: Székesfehérvár Megyei Jogú Város Önkormányzata reported that 2F-BAU Építőipari és Kereskedelmi Szolgáltató Korlátolt Felelősségű Társaság (tax no. 13103581242) seriously breached the contract "Barátság Háza részleges felújítása" (works); breach dated 2024-08-16 (EKR-SZSZ-127702). [source](https://ekr.gov.hu/nyilvantartasok/api/szerzodesszeges/127702)  
  **Predicted** If a Hungarian buyer reports a supplier to the public register of serious contract breaches, expect a new competition notice from that buyer for the same object within 365 days. Window closes 2025-08-21.  
  **Happened** 2024-10-10, 50 days later: Székesfehérvár Megyei Jogú Város Önkormányzata, Barátság Háza részleges felújítása II.. [ted:611046-2024](https://ted.europa.eu/en/notice/-/detail/611046-2024)
- **Saw** 2025-10-06: Győr-Sopron-Ebenfurti Vasút Zártkörűen Működő Részvénytársaság, Register of serious contract breaches: Győr-Sopron-Ebenfurti Vasút Zártkörűen Működő Részvénytársaság reported that Metal Consulting Korlátolt Felelősségű Társaság (tax no. 14643901243) seriously breached the contract "Különféle kőanyagok közúti szállítása" (services); breach dated 2023-04-30; conse (EKR-SZSZ-267852). [source](https://ekr.gov.hu/nyilvantartasok/api/szerzodesszeges/267852)  
  **Predicted** If a Hungarian buyer reports a supplier to the public register of serious contract breaches, expect a new competition notice from that buyer for the same object within 365 days. Window closes 2026-10-06.  
  **Happened** 2026-09-04, 333 days later: Győr-Sopron-Ebenfurti Vasút Zártkörűen Működő Részvénytársaság, Különféle kőanyagok közúti szállítása. [ted:610844-2026](https://ted.europa.eu/en/notice/-/detail/610844-2026)

Signals with no tender (false alarms): 2023-01-06 Erzsébetvárosi Piacüzemeltetési Kft. (EKR-SZSZ-44452); 2023-11-15 Sárospatak Város Önkormányzata (EKR-SZSZ-56052); 2024-06-18 Belügyminisztérium Országos Katasztrófavédelmi Főigazgatóság Gazdasági Ellátó Központ (EKR-SZSZ-71158).
Tenders with no signal (misses): [ted:825095-2026](https://ted.europa.eu/en/notice/-/detail/825095-2026) 2026-11-27; [ted:827422-2026](https://ted.europa.eu/en/notice/-/detail/827422-2026) 2026-11-27; [ted:822417-2026](https://ted.europa.eu/en/notice/-/detail/822417-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
