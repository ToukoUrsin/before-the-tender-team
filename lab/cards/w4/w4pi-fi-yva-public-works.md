# PARTIAL: Finland: a public developer starts an environmental impact assessment

**Idea.** When a public body or public company opens an impact assessment for a road, port, plant or power line, its design or works tender naming the same place follows.
**Rule.** If a Finnish public body opens an environmental impact assessment, expect its works or design tender (CPV 45, 71) naming the same place within 1460 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** ymparisto.fi register of environmental impact assessments (YVA)

**Verdict: PARTIAL.** fails: enough signals (23 scoreable signals (need 30)); fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))

| | |
|---|---|
| Signals | 82 in the file, 23 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 61%: 14 of 23 (95% interval 41% to 78%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 11% (96 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 4.68 (95% interval 1.58 to 13.89) |
| Lead time (signal to tender) | median 129.0 days; middle half 81.2 to 384.0; 100% at least 30 days ahead (n=14) |
| Real tenders in scope | 2178; caught 232 (11%); missed 1946 |
| Of those in Viran's dataset | 59 in scope, 1 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 26 | 50% (13) | 6.4% (139 of 2178) | 0.94 |
| balanced | 1095 | 23 | 61% (14) | 11% (232 of 2178) | n/a |
| wide | 1460 | 16 | 69% (11) | 14% (304 of 2178) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 23 scoreable signals (need 30)
- PASS **hit rate**: 61%, 95% interval 41% to 78% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **beats matched organisations without the signal**: lift 4.68 (95% interval 1.58 to 13.89) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 129.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-06-03: before 62% (8 of 13), after 60% (6 of 10)

## Leakage
- Signals with any linked tender: 40. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-06-03: before 62% (8 of 13), after 60% (6 of 10). Holds.

## Organisations
- 41 organisations in the signals, 39 found as buyers in the corpus (38 exact name, 1 by name inside name, 0 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-02-23: Vantaan Energia Oy, Vantaan Energia Oy:n synteettisen metaanin tuotanto, Vantaa (VANTAAN-ENERGIA-OYN-SYNTEETTISEN-METAANIN-TUOTANTO-VANTAA). [source](https://www.ymparisto.fi/fi/osallistu-ja-vaikuta/ymparistovaikutusten-arviointi/vantaan-energia-oyn-synteettisen-metaanin-tuotanto-vantaa)  
  **Predicted** If a Finnish public body opens an environmental impact assessment, expect its works or design tender (CPV 45, 71) naming the same place within 1460 days. Window closes 2025-02-22.  
  **Happened** 2022-05-13, 79 days later: Vantaan Energia Oy, Tuotantolaitosten telinetyöt. [ted:257482-2022](https://ted.europa.eu/en/notice/-/detail/257482-2022)
- **Saw** 2022-10-10: Lentorata Oy, Lentorata Oy:n Lentorata, Helsinki, Vantaa, Tuusula, Kerava (LENTORATA-OYN-LENTORATA-HELSINKI-VANTAA-TUUSULA-KERAVA). [source](https://www.ymparisto.fi/fi/osallistu-ja-vaikuta/ymparistovaikutusten-arviointi/lentorata-oyn-lentorata-helsinki-vantaa-tuusula-kerava)  
  **Predicted** If a Finnish public body opens an environmental impact assessment, expect its works or design tender (CPV 45, 71) naming the same place within 1460 days. Window closes 2025-10-09.  
  **Happened** 2024-03-28, 535 days later: Lentorata Oy, Lentoradan yleissuunnitelma. [ted:186115-2024](https://ted.europa.eu/en/notice/-/detail/186115-2024)
- **Saw** 2022-10-17: Helsingin Satama Oy, Helsingin Satama Oy:n Länsisataman laajentaminen, Helsinki (HELSINGIN-SATAMA-OYN-LANSISATAMAN-LAAJENTAMINEN-HELSINKI). [source](https://www.ymparisto.fi/fi/osallistu-ja-vaikuta/ymparistovaikutusten-arviointi/helsingin-satama-oyn-lansisataman-laajentaminen-helsinki)  
  **Predicted** If a Finnish public body opens an environmental impact assessment, expect its works or design tender (CPV 45, 71) naming the same place within 1460 days. Window closes 2025-10-16.  
  **Happened** 2023-02-14, 120 days later: Helsingin Satama Oy, Länsisataman aluesuunnittelun hankinta. [ted:92619-2023](https://ted.europa.eu/en/notice/-/detail/92619-2023)
- **Saw** 2022-11-04: Fingrid Oyj, Kristiinankaupunki-Nokia 400 + 110 kilovoltin voimajohtohanke (KRISTIINANKAUPUNKI-NOKIA-400-110-KILOVOLTIN-VOIMAJOHTOHANKE). [source](https://www.ymparisto.fi/fi/osallistu-ja-vaikuta/ymparistovaikutusten-arviointi/kristiinankaupunki-nokia-400-110-kilovoltin-voimajohtohanke)  
  **Predicted** If a Finnish public body opens an environmental impact assessment, expect its works or design tender (CPV 45, 71) naming the same place within 1460 days. Window closes 2025-11-03.  
  **Happened** 2023-11-17, 378 days later: Fingrid Oyj, Kristinestad STATCOM. [ted:700656-2023](https://ted.europa.eu/en/notice/-/detail/700656-2023)
- **Saw** 2023-08-21: Väylävirasto, Lielahti-Lakiala -kaksoisraide, Tampere ja Ylöjärvi (LIELAHTI-LAKIALA-KAKSOISRAIDE-TAMPERE-JA-YLOJARVI). [source](https://www.ymparisto.fi/fi/osallistu-ja-vaikuta/ymparistovaikutusten-arviointi/lielahti-lakiala-kaksoisraide-tampere-ja-ylojarvi)  
  **Predicted** If a Finnish public body opens an environmental impact assessment, expect its works or design tender (CPV 45, 71) naming the same place within 1460 days. Window closes 2026-08-20.  
  **Happened** 2023-10-04, 44 days later: Väylävirasto, Muukko - Joutseno kaksoisraide ratasuunnittelu, RaS. [ted:599511-2023](https://ted.europa.eu/en/notice/-/detail/599511-2023)

Signals with no tender (false alarms): 2021-01-25 Fingrid Oyj (400-110-KVN-VOIMAJOHTOHANKE-VALILLA-PETAJASKOSKI-NUOJUANKANG); 2023-11-09 Fingrid Oyj (FINGRID-OYJN-400-KVN-VOIMAJOHTO-VALILLA-SIPOO-HAUSJARVI); 2022-06-03 Seinäjoen kaupunki (PIRTTIKORVEN-YLIJAAMAMAIDEN-SIJOITUSALUE-JA-MATERIAALIPANKKI).
Tenders with no signal (misses): [ted:824972-2026](https://ted.europa.eu/en/notice/-/detail/824972-2026) 2026-11-27; [ted:827346-2026](https://ted.europa.eu/en/notice/-/detail/827346-2026) 2026-11-27; [ted:827879-2026](https://ted.europa.eu/en/notice/-/detail/827879-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
