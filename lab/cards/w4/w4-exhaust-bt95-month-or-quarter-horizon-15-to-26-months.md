# PROVEN: TED next-notice field: the buyer names a day, month or quarter (stated date 15 to 26 months ahead)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states that the next call comes 15 to 26 months later, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3228 in the file, 3028 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 61%: 1853 of 3028 (95% interval 59% to 63%) |
| Baseline 1: same organisations, random days away from the signal's own window | 40% (organisation level; after the signal: 61%; n=3028) |
| Baseline 2: matched organisations without the signal | 20% (3371 control organisations) |
| Same organisations, same length of time just before the signal | 41% |
| Lift over random days | 1.54 (95% interval 1.46 to 1.63) |
| Lift over matched organisations | 3.05 (95% interval 2.83 to 3.29) |
| Lead time (signal to tender) | median 686.0 days; middle half 636.0 to 731.0; 100% at least 30 days ahead (n=1853) |
| Real tenders in scope | 149443; caught 3932 (2.6%); missed 145511 |
| Of those in Viran's dataset | 563 in scope, 8 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 3039 | 50% (1506) | 1.9% (2850 of 149443) | 1.49 |
| balanced | 90 | 3028 | 61% (1853) | 2.6% (3932 of 149443) | 1.54 |
| wide | 270 | 2962 | 69% (2039) | 3.9% (5848 of 149443) | 1.28 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3028 scoreable signals (need 30)
- PASS **hit rate**: 61%, 95% interval 59% to 63% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.54 (95% interval 1.46 to 1.63) over a baseline of 40%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.05 (95% interval 2.83 to 3.29) over a baseline of 20%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 686.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-03-31: before 61% (1305 of 2127), after 61% (548 of 901)

## Leakage
- Signals with any linked tender: 2212. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3228.

## Out of time
- cut 2023-03-31: before 61% (1305 of 2127), after 61% (548 of 901). Holds.

## Organisations
- 1595 organisations in the signals, 1595 found as buyers in the corpus (807 exact name, 1 by name inside name, 0 by key words, 787 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-13: Land Schleswig-Holstein und Träger der öffentlichen Verwaltung, vertreten durch die Gebäudemanagement Schleswig-Holstein AöR, Rahmenvereinbarung zur Lieferung von elektrischer Energie (Ökostrom) für diverse Abnahmestellen von Trägern öffentlicher Verwaltung des Landes Schlesw | Estimated timing for further notices: August 2023. | parsed window 2023-08-01..2023-08-31 (month) (411763-2021). [source](https://ted.europa.eu/en/notice/-/detail/411763-2021)  
  **Predicted** If a buyer's notice states that the next call comes 15 to 26 months later, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-11-14.  
  **Happened** 2023-09-15, 763 days later: Land Schleswig-Holstein und Träger der öffentlichen Verwaltung, vertreten durch die Gebäudemanagement Schleswig-Holstein AöR., Rahmenvereinbarung zur Lieferung von elektrischer Energie (Ökostrom) für diverse Abnahmestellen von Trägern öffentlicher Verwaltung des Landes Schleswig-Holstein. [ted:555891-2023](https://ted.europa.eu/en/notice/-/detail/555891-2023)
- **Saw** 2021-10-20: Debreceni Egyetem, DEK-1076_Neuro-traumatológiai implantátumok | Estimated timing for further notices: 2023. október | parsed window 2023-10-01..2023-10-31 (month) (532381-2021). [source](https://ted.europa.eu/en/notice/-/detail/532381-2021)  
  **Predicted** If a buyer's notice states that the next call comes 15 to 26 months later, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-01-14.  
  **Happened** 2023-09-06, 686 days later: Debreceni Egyetem, DEK-1303 Vérszűrő és tartozékai besz.. [ted:538169-2023](https://ted.europa.eu/en/notice/-/detail/538169-2023)
- **Saw** 2022-08-29: AMW Towarzystwo Budownicwa Społecznego "KWATERA" Sp. z o.o., Usługa sprzątania budynków internatowych wraz z przynależnymi do budynku terenami zewnętrznymi utwardzonymi i zielonymi oraz sprzątania kwater interna | Estimated timing for further notices: II kwartał 2024 r. | parsed window 2024-04-01..2024-06-30 (quarter) (469177-2022). [source](https://ted.europa.eu/en/notice/-/detail/469177-2022)  
  **Predicted** If a buyer's notice states that the next call comes 15 to 26 months later, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-08-14.  
  **Happened** 2024-02-20, 540 days later: AMW Towarzystwo Budownictwa Społecznego "KWATERA" Sp. z o.o., Wykonywanie usługi sprzątania internatów i kwater internatowych w Oddziale Terenowym Warmińsko-Mazurskim. [ted:105925-2024](https://ted.europa.eu/en/notice/-/detail/105925-2024)
- **Saw** 2023-03-15: Regionalne Centrum Krwiodawstwa i Krwiolecznictwa w Kaliszu, Dostawa rozłącznych zestawów do plazmaferezy do posiadanych przez RCKiK w Kaliszu separatorów PCS2 i MCS firmy Haemonetics | Estimated timing for further notices: zamówienie zostanie powtórzone w I kwartale 2025 r. | parsed window 2025-01-01..2025-03-31 (quarter) (155634-2023). [source](https://ted.europa.eu/en/notice/-/detail/155634-2023)  
  **Predicted** If a buyer's notice states that the next call comes 15 to 26 months later, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-05-15.  
  **Happened** 2024-12-10, 636 days later: Regionalne Centrum Krwiodawstwa i Krwiolecznictwa w Kaliszu, Dostawa rozłącznych zestawów do plazmaferezy do posiadanych przez RCKiK w Kaliszu separatorów PCS2 i MCS firmy Haemonetics. [ted:752318-2024](https://ted.europa.eu/en/notice/-/detail/752318-2024)
- **Saw** 2023-08-11: Związek Gmin Dorzecza Wisłoki, „Wspólny zakup gazu dla Jednostek Samorządu Terytorialnego wraz z jednostkami organizacyjnymi i instytucjami kultury w okresie od 01.01.2024r. do 31.1 | Estimated timing for further notices: lipiec 2025 | parsed window 2025-07-01..2025-07-31 (month) (490370-2023). [source](https://ted.europa.eu/en/notice/-/detail/490370-2023)  
  **Predicted** If a buyer's notice states that the next call comes 15 to 26 months later, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-10-14.  
  **Happened** 2025-08-11, 731 days later: Związek Gmin Dorzecza Wisłoki, Dostawa paliwa gazowego dla Grupy Zakupowej Związku Gmin Dorzecza Wisłoki w okresie od 01.01.2026r. do 31.12.2026r.. [ted:524424-2025](https://ted.europa.eu/en/notice/-/detail/524424-2025)

Signals with no tender (false alarms): 2023-01-30 ОБЩИНА КНЕЖА (58625-2023); 2023-10-27 soc dvlpt habitat sdh constructeur sa (656605-2023); 2022-02-15 chu de bordeaux (81475-2022).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
