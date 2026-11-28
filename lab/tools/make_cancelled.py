#!/usr/bin/env python3
"""Signal Lab: cancelled or unsuccessful tenders as a signal (Viran's suggestion on the call of 28 Nov).
Every TED result notice (eForms) in which no lot got a winner, January 2025 to May 2026.
  python3 lab/tools/make_cancelled.py     # writes lab/signals/fresh/cancelled-tenders*.json"""
import os, json, hashlib, re, datetime as dt
import duckdb

LAB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(LAB, "signals", "fresh")
TEDURL = "https://ted.europa.eu/en/notice/-/detail/"


def h(s):
    return int(hashlib.md5(s.encode()).hexdigest()[:8], 16)


def obj(t):
    """The start of the title as a pattern: the stand-in for 'same object' (same form as the no-winner trace on Viran's sample)."""
    w = re.sub(r"\s+", " ", (t or "").strip().lower())[:30].strip().split(" ")
    return r"\s+".join(re.escape(x) for x in w if x)


def main():
    c = duckdb.connect()
    c.execute("set threads=4")
    rows = c.execute(f"""select tid, date, buyer_name, country, cpv_main, title, value_eur, procedure_id from read_parquet('{LAB}/corpus/calls.parquet')
                         where source='ted' and kind='result' and notice_type like 'can-%' and has_winner = false and date between date '2025-01-01' and date '2026-05-31'
                           and buyer_name is not null and cpv_main is not null order by date, tid""").fetchall()
    print("no-winner result notices", len(rows))
    tender = {"kinds": ["competition"], "cpv_prefixes": [], "text_regex": None, "min_value_eur": None, "same_cpv_digits": 4, "event_regex_field": None}

    def ev(r):
        tid, d, b, cc, cpv, t, v, proc = r
        return {"date": str(d), "date_basis": "published", "org": b, "country": cc, "cpv": cpv, "value_eur": v, "procedure_id": proc,
                "text": "Result notice with no winner: %s" % (t or "")[:160], "url": TEDURL + tid[4:]}

    def sig(i, title, evs, note, sentence):
        return {"id": i, "title": title,
                "idea": "A tender that ends without a winner (cancelled, no offers, all offers rejected, budget too small) leaves the need in place, so the buyer comes back with a new call.",
                "demand": "retender", "family": "cancellations",
                "source": {"name": "TED result notices (eForms) in which no lot got a winner", "url": "https://ted.europa.eu/", "how_dated": "publication date on TED"},
                "events_complete": True, "events_note": note,
                "rule": {"sentence": sentence, "join": "org", "anchor": "date", "window_days": [0, 180], "tender": tender,
                         "knob": {"name": "window_days", "label": "how long we wait for the new call", "cautious": 90, "balanced": 180, "wide": 365},
                         "scope": {"buyers": "signal_orgs"}, "cut_date": None},
                "claimed": None, "events": evs}

    os.makedirs(OUT, exist_ok=True)
    allr = sorted(sorted(rows, key=lambda r: h(r[0]))[:6000], key=lambda r: (r[1], r[0]))
    med = [r for r in rows if r[4][:2] == "33"]
    same = [r for r in allr if len((r[5] or "").strip()) >= 12][:3000]
    so = sig("cancelled-tenders-same-object", "A tender ends with no winner, and the same object comes back", [dict(ev(r), object_regex=obj(r[5])) for r in same],
             "The first 3,000 (by a fixed hash order) of the %d TED result notices with no winner in any lot, January 2025 to May 2026, whose title has 12 characters or more. Same object = the new call's text contains the first 30 characters of the failed tender's title." % len(rows),
             "If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days.")
    so["rule"]["tender"] = dict(tender, event_regex_field="object_regex")
    so["events"].sort(key=lambda e: (e["date"], e["url"]))
    json.dump(so, open(os.path.join(OUT, so["id"] + ".json"), "w"), ensure_ascii=False)
    print(so["id"], len(so["events"]))
    if os.environ.get("ONLY_SAME_OBJECT"):
        return
    for s in (sig("cancelled-tenders", "A tender ends with no winner, all sectors", [ev(r) for r in allr],
                  "A fixed sample of 6,000 of the %d TED result notices with no winner in any lot, January 2025 to May 2026, all sectors." % len(rows),
                  "If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) within 180 days."),
              sig("cancelled-tenders-medical", "A medical tender ends with no winner", [ev(r) for r in med],
                  "Every TED result notice with no winner in any lot and a main CPV code in division 33 (medical equipment and pharmaceuticals), January 2025 to May 2026.",
                  "If a buyer's medical result notice (CPV 33) reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) within 180 days.")):
        json.dump(s, open(os.path.join(OUT, s["id"] + ".json"), "w"), ensure_ascii=False)
        print(s["id"], len(s["events"]))


if __name__ == "__main__":
    main()
