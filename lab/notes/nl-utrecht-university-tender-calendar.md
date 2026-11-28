# nl-utrecht-university-tender-calendar
- Family: the Utrecht calendar lives in portal-lag-exhaust (not cpb-calendars). Events: proof/portal-lag-exhaust/uu_calendar_snapshots.json (table rows of 12 Internet Archive captures in /bulk2/runs/prompthack-viran/work/portal-lag-exhaust/uu_wayback/ plus the live page of 28 Nov 2026). 79 distinct items at first appearance.
- Date: first archive capture showing the row (archive_capture = an upper bound on the publication day; the item was public earlier). Three captures had no table.
- Match: per-event regex from the Dutch item name (three longest word stems). The earlier 34 pairs were matched by hand, including English tender titles ("Heupimplantaten" -> "Implants for total hip prothesis"); the bench regex cannot do that, so expect fewer hits.
- Earlier claim: 34 of about 49 items (69%), median 122 days. The denominator was "about 49"; this file has the exact list.
- Skeptic: one buyer; no baseline measured; items already tendered when first captured count as leakage.
- Bench verdict (card of 28 Nov, read 17:20 UTC): PARTIAL. 26 of 79 signals scoreable; 21 of 26 followed (80.8%), median lead 103 days. Earlier claim: PROVEN. Main difference: 81% (21 of 26) against 69% (34 of 49) claimed, lead 103 against 122 days; lift 1.8 but only 26 signals have a closed window, 30 are needed.
