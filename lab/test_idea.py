#!/usr/bin/env python3
"""Signal Lab: test one idea from a sentence and a list. This is what the chat command "test: IDEA" runs.

  python3 lab/test_idea.py "If a university gets a large donation, expect a laboratory equipment call (CPV 38) within 365 days" events.csv
  python3 lab/test_idea.py --find "donation to a university"        # closest ideas already scored, no list needed

The list is a CSV (or JSON list) with a header. Columns, any order; the first name found is used:
  date          day the signal was public (YYYY-MM-DD)                       required
  org           organisation expected to buy (organisation, buyer, name)      required unless every row has a code
  country       ISO code (or give --country for the whole file)
  id            a code the tender will quote (code, identifier, ref)          makes the join exact
  url           where the signal can be read (link, source)                   required: a signal without a link is not scored
  text          what the signal says (what, title, object)
  value_eur     size of the signal, if any
  expected_date the date the signal itself names, if any (the window is then counted from it)

What is read from the sentence, and nothing else:
  "within N days / months / years"  -> the window (default 365 days)
  "CPV 33" or "CPV 33, 38"          -> the tender must carry a CPV code starting with these digits
  "same CPV"                        -> the tender must share the first 4 CPV digits of the row's own cpv column
The knob is the window at half, full and one and a half times its length. No model, no network."""
import argparse, csv, glob, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
COLS = {"date": ["date", "signal_date", "published"], "org": ["org", "organisation", "organization", "buyer", "name"], "country": ["country", "cc"],
        "id": ["id", "code", "identifier", "ref", "reference"], "url": ["url", "link", "source", "source_url"], "text": ["text", "what", "title", "object", "description"],
        "value_eur": ["value_eur", "value", "amount_eur", "amount"], "expected_date": ["expected_date", "expected", "end_date"], "cpv": ["cpv"]}
STOP = set("a an the of to for in on by and or if we see expect then within days months years from same new call tender tenders buyer that this is are be will it its with at as after before".split())


def words(s):
    return {w for w in re.findall(r"[a-zà-ÿ0-9]{3,}", (s or "").lower()) if w not in STOP}


def find(idea, k=5):
    """Closest ideas already scored: shared words with the title, rule and idea of each card, weighted by how rare the word is."""
    cards = [json.load(open(p)) for p in sorted(glob.glob(os.path.join(HERE, "cards", "*.json")))]
    cards = [c for c in cards if "verdict" in c and "/candidates/" not in (c.get("signal_file") or "")]
    docs = [(c, words(" ".join([c["title"], c["rule"], c.get("idea") or "", c.get("family") or ""]))) for c in cards]
    df = {}
    for _, w in docs:
        for x in w:
            df[x] = df.get(x, 0) + 1
    q = words(idea)
    out = []
    for c, w in docs:
        s = sum(1.0 / df[x] ** 0.5 for x in q & w)
        if s > 0:
            out.append((round(s, 3), c))
    out.sort(key=lambda t: (-t[0], t[1]["id"]))
    return out[:k]


def line(c):
    b, hr = c["baseline"], c["hit_rate"]
    pc = lambda x: "n/a" if x is None else ("%.1f%%" % (x * 100) if 0 < x < 0.03 else "%d%%" % round(x * 100))
    return "%s  %s\n    %s\n    %s of %s came true; same bodies on random days %s; median lead %s days. %s" % (
        c["verdict"], c["id"], c["rule"], pc(hr["rate"]), hr["of"], pc(b.get("same_orgs_random_days")), c["lead_days"].get("median"), "; ".join(c["why"])[:220])


def build(sentence, path, sid=None, country=None, demand="new"):
    if path.endswith(".json"):
        rows = json.load(open(path))
        rows = rows["events"] if isinstance(rows, dict) else rows
    else:
        rows = list(csv.DictReader(open(path, newline="", encoding="utf-8-sig")))
    if not rows:
        raise SystemExit("the list is empty")
    head = {k.lower().strip(): k for k in rows[0].keys()}
    col = {k: next((head[a] for a in al if a in head), None) for k, al in COLS.items()}
    missing = [k for k in ("date", "url") if not col[k]]
    if missing:
        raise SystemExit("the list needs a column for: %s. Found columns: %s" % (", ".join(missing), ", ".join(rows[0].keys())))
    ev = []
    for r in rows:
        e = {k: (str(r[c]).strip() if r.get(c) not in (None, "") else None) for k, c in col.items() if c}
        if not e.get("date"):
            continue
        e["country"] = e.get("country") or country
        e["date_basis"] = "published"
        if e.get("value_eur"):
            try:
                e["value_eur"] = float(str(e["value_eur"]).replace(" ", "").replace(",", "."))
            except ValueError:
                e["value_eur"] = None
        ev.append({k: v for k, v in e.items() if v is not None})
    with_id = sum(1 for e in ev if e.get("id"))
    join = "identifier" if with_id >= 0.8 * len(ev) else "org"
    if join == "org" and not col["org"]:
        raise SystemExit("the list needs an organisation column (or a code in at least 80% of rows)")
    m = re.search(r"within\s+(\d+)\s*(day|week|month|year)", sentence.lower())
    win = int(m.group(1)) * {"day": 1, "week": 7, "month": 30, "year": 365}[m.group(2)] if m else 365
    cpv = []
    m = re.search(r"cpv\s+((?:\d{2,8}(?:\s*(?:,|and|or)\s*)?)+)", sentence.lower())
    if m:
        cpv = re.findall(r"\d{2,8}", m.group(1))
    same = 4 if re.search(r"same cpv", sentence.lower()) and col["cpv"] else None
    anchor = "expected_date" if col["expected_date"] and all(e.get("expected_date") for e in ev) else "date"
    sid = sid or "test-" + re.sub(r"[^a-z0-9]+", "-", sentence.lower())[:40].strip("-")
    lo = -180 if anchor == "expected_date" else 0
    sig = {"id": sid, "title": sentence[:90], "idea": sentence, "demand": demand, "family": "tested-idea",
           "source": {"name": os.path.basename(path), "url": None, "how_dated": "as given in the list"},
           "events_complete": True, "events_note": "List as supplied to test_idea.py; the bench assumes it holds every signal, hits and non-hits.",
           "rule": {"sentence": sentence, "join": join, "anchor": anchor, "window_days": [lo, win],
                    "tender": {"kinds": ["competition"], "cpv_prefixes": cpv, "text_regex": None, "min_value_eur": None, "same_cpv_digits": same, "event_regex_field": None},
                    "knob": {"name": "window_days", "label": "how long we wait for the tender", "cautious": [lo // 2, win // 2], "balanced": [lo, win], "wide": [lo * 3 // 2, win * 3 // 2]},
                    "scope": {"buyers": "signal_orgs"}, "cut_date": None},
           "claimed": None, "events": ev}
    out = os.path.join(HERE, "signals", "tested", sid + ".json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump(sig, open(out, "w"), ensure_ascii=False, indent=1)
    return out, sig


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("sentence", nargs="?")
    ap.add_argument("list", nargs="?")
    ap.add_argument("--find", metavar="IDEA", help="only look up the closest ideas already scored")
    ap.add_argument("--id")
    ap.add_argument("--country")
    ap.add_argument("--demand", default="new", choices=["new", "retender", "both"])
    a = ap.parse_args()
    idea = a.find or a.sentence
    if not idea:
        ap.error("give a sentence and a list, or --find IDEA")
    near = find(idea)
    if near:
        print("Closest ideas already on the bench:")
        for s, c in near[:3 if a.list else 5]:
            print("  " + line(c).replace("\n", "\n  "))
    if not a.list:
        if not a.find:
            print("\nTo score this idea itself, add the list: a CSV with date, org (or a code), url. See --help.")
        return
    out, sig = build(a.sentence, a.list, a.id, a.country, a.demand)
    print("\nSignal file: %s (%d events, join by %s, window %s days%s)" % (os.path.relpath(out, os.path.dirname(HERE)), len(sig["events"]), "exact code" if sig["rule"]["join"] == "identifier" else "organisation",
          sig["rule"]["window_days"], ", CPV " + ",".join(sig["rule"]["tender"]["cpv_prefixes"]) if sig["rule"]["tender"]["cpv_prefixes"] else ""))
    r = subprocess.run([sys.executable, os.path.join(HERE, "bench.py"), out, "--quiet"], capture_output=True, text=True)
    print(r.stdout.strip() or r.stderr.strip()[-600:])
    md = os.path.join(HERE, "cards", sig["id"] + ".md")
    if os.path.exists(md):
        print("\n" + "\n".join(open(md).read().split("\n")[:24]))
        print("\nFull card: lab/cards/%s.md and .json. Ad-hoc tests stay out of the page; move the signal file to lab/signals/existing/ and run lab/run_all.sh to add it." % sig["id"])


if __name__ == "__main__":
    main()
