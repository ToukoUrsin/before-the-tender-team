# Signal file format (SIGNAL.json), bench v1

One file = one signal idea = one rule + ALL the dated events the source issued. Run: `python3 lab/bench.py lab/signals/<group>/<id>.json`.
Organisations only. Never put a person's name or an e-mail address in a file.

```json
{
  "id": "es-eqc-grants",
  "title": "Spain: research agency equipment grants (EQC code)",
  "idea": "One plain sentence, as a supplier would say it.",
  "demand": "new",                       // "new" | "retender" | "both"
  "family": "es-aei-equipment",          // existing trace family (folder name in signals/proof), or "fresh"
  "source": {"name": "AEI resolution PDFs", "url": "https://...", "how_dated": "publication date of the list PDF"},
  "events_complete": true,               // true: EVERY signal the source issued in the period, hits and non-hits alike.
                                         // false: only signals that were already matched to a tender (then no hit rate is computed and the verdict cannot be PROVEN)
  "events_note": "all 315 codes of the 2024 provisional list",
  "rule": {
    "sentence": "If a research body is on the equipment grant list, expect its tender quoting the same code within 540 days.",
    "join": "identifier",                // "identifier": the tender text quotes event.id exactly.  "org": same organisation + the tender filter below
    "anchor": "date",                    // "date": window counted from the day the signal was public. "expected_date": from event.expected_date (contract end, planned quarter)
    "window_days": [0, 540],             // tender published in (anchor+lo, anchor+hi]; with anchor=expected_date lo may be negative; the tender must always be after event.date
    "tender": {                          // WHICH tender is predicted. Used for org joins, and for the like-for-like baseline of identifier joins. Keep it as wide as the rule sentence says.
      "kinds": ["competition"],          // corpus notice kinds that count as "the tender". default ["competition"]
      "cpv_prefixes": ["38", "33"],      // any CPV of the notice starts with one of these. [] = any
      "text_regex": null,                // optional regex (case-insensitive) on title + lot titles + description
      "event_regex_field": null,         // optional: name of an event field holding a per-event regex (e.g. the named device, multilingual)
      "same_cpv_digits": null,           // optional int: tender must share event.cpv at this many digits (re-tender rules)
      "min_value_eur": null
    },
    "knob": {                            // the ONE thing to turn for fewer false alarms or fewer misses
      "name": "window_days",             // "window_days" | "min_value" (on the signal's value_eur) | "min_tender_value" (on the tender's value) | "confidence" | "source"
      "label": "how long we wait for the tender",
      "cautious": 365, "balanced": 540, "wide": 730   // window_days: upper bound in days. min_value: EUR. confidence: 0..1 threshold on event.confidence. source: list of allowed event.source values
    },
    "scope": {"countries": ["ESP"], "buyers": "signal_orgs"},  // real tenders the rule should catch = tenders passing rule.tender from these countries.
                                         // buyers: "signal_orgs" (only organisations that ever had a signal) or "all" (every buyer in those countries)
    "cut_date": null                     // optional out-of-time cut; default = the date that puts 70% of scoreable events before it
  },
  "claimed": {                           // what our earlier write-up says about this trace, verbatim numbers; the bench lists the difference. Omit for fresh ideas.
    "where": "signals_summary.csv row es-aei-equipment; WRITEUP.md section 2",
    "n_signals": 315, "hit_rate": 0.24, "median_lead_days": 260, "baseline": null, "verdict": "PROVEN", "text": "2024 cohort 75/315 (24%) within 2 years"
  },
  "events": [
    {
      "date": "2024-11-07",              // REQUIRED. day the signal became PUBLIC (YYYY-MM-DD)
      "date_basis": "published",         // "published" | "archive_capture" (a lower bound) | "estimated"
      "org": "Fundació Centre de Regulació Genòmica",   // REQUIRED. organisation as the source names it (local language is best)
      "org_aliases": ["Centre for Genomic Regulation", "CRG"],  // optional
      "org_id": null,                    // optional national registration number (as TED's buyer id)
      "country": "ESP",                  // REQUIRED. ISO alpha-3 (alpha-2 accepted)
      "id": "EQC2024-008613-P",          // identifier, if the source gives one (required for join=identifier)
      "text": "Next-generation sequencer",   // what the signal says, short
      "url": "https://...",              // REQUIRED source link (the page or file where the signal is)
      "value_eur": 1200320,              // optional
      "confidence": null,                // optional 0..1 (how sure the extraction or the source is)
      "source": "provisional list",      // optional sub-source label (for a source-filter knob)
      "expected_date": null,             // optional: date the rule anchors on (contract end, planned date)
      "cpv": null,                       // optional CPV code of the event (for same_cpv_digits)
      "object_regex": null               // optional per-event regex, see tender.event_regex_field
    }
  ]
}
```

## Tender corpus
Default corpus: the local copy of TED (all 3.3M notices 2023-01-02 to 2026-11-27, every sector) plus the non-TED notices of Viran's dataset, in one table.
A source whose tenders are not on TED (Japan, Taiwan, UK Find a Tender, Greece KIMDIS, Colombia, World Bank ...) needs its own tender list:
`"corpus_extra": "lab/corpus_extra/<name>.jsonl"`, `"corpus_extra_complete": true|false` in the signal file, one JSON object per line:
`{"tid": "jetro:12345", "date": "2025-03-01", "kind": "competition", "country": "JPN", "buyer": "...", "title": "...", "text": "...", "cpvs": [], "value_eur": null, "url": "https://...", "ids": ["identifier tokens quoted in the tender"]}`.
"complete" means every tender that source published in the period, not only the matched ones. If only matched tenders exist, say false: the bench then checks dates and leakage only.

## Rules for whoever writes a signal file
- Never drop the signals that did not lead to a tender. A file with hits only is marked events_complete=false.
- The date is the day the signal was public, not the day we fetched it. If it is an archive capture or an estimate, say so in date_basis.
- If dates are estimates, state in source.date_late_by_days how many days later the real public day can be (0 = the stated date is already the latest possible day). The bench scores estimated dates that many days later. Without it, a file where more than 10% of dates are estimates fails the check "signal dates are public dates".
- One file per rule. A family with three registers is three files.
- The rule sentence must say what tender and in what window; the JSON fields must say the same thing.
