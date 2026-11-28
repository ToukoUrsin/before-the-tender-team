#!/usr/bin/env python3
"""Writes RESULTS.md: every idea on the bench in one table, from lab/cards/*.json. Standard library only.

    python3 team/results_table.py
"""
import glob, json, os, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIVE = "https://before-the-tender.fly.dev/lab/?card="


def pc(x):
    if x is None:
        return "n/a"
    return "%.1f%%" % (x * 100) if 0 < x < 0.03 else "%d%%" % round(x * 100)


def cell(s):
    return str(s).replace("|", "/").replace("\n", " ")


def row(c):
    b = c.get("baseline") or {}
    lift = (b.get("lift_vs_random_days") or {}).get("lift")
    hr = c.get("hit_rate") or {}
    lead = (c.get("lead_days") or {}).get("median")
    countries = ((c.get("coverage") or {}).get("scope") or {}).get("countries") or []
    why = "; ".join(c.get("why") or [])
    why = why if len(why) <= 150 else why[:147] + "..."
    code = c.get("join") == "identifier"
    return "| [%s](lab/cards/%s.md) | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
        cell(c["title"]), c["id"], ", ".join(countries[:4]) + (" +%d" % (len(countries) - 4) if len(countries) > 4 else "") or "any",
        {"new": "new", "retender": "re-tender", "both": "both"}.get(c.get("demand"), c.get("demand") or ""), "code" if code else "body",
        hr.get("of") if hr.get("of") is not None else "n/a", pc(hr.get("rate")), "-" if code else pc(b.get("same_orgs_random_days")),
        "-" if code else (lift if lift is not None else "n/a"), ("%d d" % round(lead)) if lead is not None else "n/a", cell(why))


def lift_key(c):
    l = ((c.get("baseline") or {}).get("lift_vs_random_days") or {}).get("lift")
    return (-(l if l is not None else -1), c["id"])


def main():
    cards = []
    for p in sorted(glob.glob(os.path.join(ROOT, "lab", "cards", "*.json"))):
        c = json.load(open(p, encoding="utf-8"))
        if "verdict" in c:
            cards.append(c)
    where = lambda c: (c.get("signal_file") or "")
    team = [c for c in cards if "/signals/team/" in where(c)]
    cards = [c for c in cards if "/signals/tested/" not in where(c)]   # ad-hoc tests: move the signal file to lab/signals/team/ to list it
    cand = [c for c in cards if "/signals/candidates/" in where(c)]
    main_ = [c for c in cards if c not in team and c not in cand]
    head = "| Idea (opens its card) | Country | Demand | Link | Signals scored | Tender followed | Same bodies, random day | Lift | Median lead | Why this verdict |\n|---|---|---|---|---|---|---|---|---|---|"
    out = ["# All signals and results", "",
           "One row per idea that went through the bench (`lab/bench.py`). Made by `python3 team/results_table.py` from `lab/cards/`; run it again after you score something.",
           "", "Cards as of %s." % datetime.datetime.fromtimestamp(max(os.path.getmtime(p) for p in glob.glob(os.path.join(ROOT, "lab", "cards", "*.json"))), datetime.timezone.utc).strftime("%-d %b %Y %H:%M UTC"),
           "The same cards as a page with filters, sliders and example pairs: [before-the-tender.fly.dev/lab](https://before-the-tender.fly.dev/lab/) or open `lab/site/index.html`.", "",
           "**%d ideas: %d proven, %d partial, %d dead.**" % (len(main_), *(sum(1 for c in main_ if c["verdict"] == v) for v in ("PROVEN", "PARTIAL", "DEAD"))), "",
           "How to read a row:",
           "- **Tender followed**: share of signals followed by a matching tender call inside the rule's window.",
           "- **Same bodies, random day**: how often the same organisations publish such a tender anyway. This is the number to beat.",
           "- **Lift**: the first divided by the second. Proven needs 1.5 or more, at least 30 signals and a median lead of 30 days or more (all pass marks are at the top of `lab/bench.py`).",
           "- **Link**: how a signal is tied to its tender. \"body\" = the same organisation plus the rule's filter. \"code\" = the tender quotes the signal's own code, letter for letter; those rows are not judged on lift (chance cannot produce the same code) but on the code not being in a tender before the signal was public.",
           "- **Dead** means the test ruled a useful lift out. Dead ideas stay on the list.", ""]
    if team:
        out += ["## Ours, added in this repo", "", head.replace("| Idea", "| Verdict | Idea").replace("|---|", "|---|---|", 1)]
        out += ["| %s %s" % (c["verdict"], row(c)) for c in sorted(team, key=lift_key)] + [""]
    for v, title in (("PROVEN", "Proven"), ("PARTIAL", "Partial: something is there, one or more pass marks missed"), ("DEAD", "Dead")):
        rows = sorted([c for c in main_ if c["verdict"] == v], key=lift_key)
        out += ["## %s (%d)" % (title, len(rows)), "", head] + [row(c) for c in rows] + [""]
    if cand:
        out += ["## Code finder candidates (%d)" % len(cand), "", "Written by `lab/find.py` and scored as they came out, before anyone looked for the register behind the code.", "",
                head.replace("| Idea", "| Verdict | Idea").replace("|---|", "|---|---|", 1)]
        out += ["| %s %s" % (c["verdict"], row(c)) for c in sorted(cand, key=lambda c: (c["verdict"], lift_key(c)))] + [""]
    open(os.path.join(ROOT, "RESULTS.md"), "w", encoding="utf-8").write("\n".join(out))
    print("RESULTS.md: %d ideas, %d of ours, %d finder candidates" % (len(main_), len(team), len(cand)))


if __name__ == "__main__":
    main()
