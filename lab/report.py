#!/usr/bin/env python3
"""Signal Lab: write lab/DIFFS.md and signals/proof/w3-signal-lab.md from the verdict cards. Usage: python3 lab/report.py"""
import datetime, glob, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
H = os.path.dirname(HERE)


def pc(x):
    if x is None:
        return "n/a"
    p = x * 100
    return ("%.1f%%" % p) if 0 < p < 3 else ("%d%%" % round(p))


def num(x):
    return "n/a" if x is None else "{:,}".format(x)


def d(x):
    return "n/a" if x is None else "%d d" % round(x)


def lift(l):
    return "n/a" if not l else "%.2f (%.2f to %.2f)" % (l["lift"], l["lo"], l["hi"])


def load():
    cs = {}
    for p in sorted(glob.glob(os.path.join(HERE, "cards", "*.json"))):
        c = json.load(open(p))
        if "verdict" in c and not any(x in (c.get("signal_file") or "") for x in ("/candidates/", "/tested/")):
            cs[c["id"]] = c
    return cs


DEM = {"new": "new demand", "retender": "re-tender", "both": "both"}
VORD = {"PROVEN": 0, "PARTIAL": 1, "DEAD": 2}


def short_why(c):
    w = [x.replace("fails: ", "").split(" (")[0] for x in c["why"]]
    if c["verdict"] == "DEAD":
        w = [x.split(":")[0] for x in w]
    s = "; ".join(w)
    return s if len(s) < 150 else s[:147] + "..."


def row(c):
    b, hr, cov = c["baseline"], c["hit_rate"], c["coverage"]
    if c["join"] == "identifier":   # an exact code cannot match by chance: its own placebo replaces the organisation-level baseline
        lk = c["leakage"]
        return "| %s | %s | code | %s | %s | code already in a call: %s of %s | n/a | %s | %s | **%s** | %s |" % (
            c["id"], DEM.get(c.get("demand"), "?"), num(hr["of"]), "%s (%s to %s)" % (pc(hr["rate"]), pc(hr["ci95"][0]), pc(hr["ci95"][1])) if hr["of"] else "n/a",
            num(lk.get("identifier_in_a_call_on_or_before_signal")), num(lk.get("identifier_seen_in_a_call")),
            d(c["lead_days"].get("median")), pc(cov.get("share_caught")) if cov.get("tenders_in_scope") else "n/a", c["verdict"], short_why(c))
    return "| %s | %s | %s | %s | %s | %s | %s | %s | %s | **%s** | %s |" % (
        c["id"], DEM.get(c.get("demand"), "?"), "code" if c["join"] == "identifier" else "org", num(hr["of"]),
        "%s (%s to %s)" % (pc(hr["rate"]), pc(hr["ci95"][0]), pc(hr["ci95"][1])) if hr["of"] else "n/a",
        pc(b.get("same_orgs_random_days")), ("%.2f" % b["lift_vs_random_days"]["lift"]) if b.get("lift_vs_random_days") else "n/a",
        d(c["lead_days"].get("median")), pc(cov.get("share_caught")) if cov.get("tenders_in_scope") else "n/a", c["verdict"], short_why(c))


HEAD = "| Trace | Demand | Join | Signals scored | Came true (95% interval) | Same bodies, random days | Lift | Median lead | Tenders caught | Verdict | Reason |\n|---|---|---|---|---|---|---|---|---|---|---|"


def knob_txt(c, p):
    k, w, v = c["tuning"]["what_to_turn"]["knob"], p.get("window_days"), p.get("value")
    if k == "window_days" and w:
        return "%d to %d days" % (w[0], w[1])
    if k in ("min_value", "min_tender_value"):
        return "EUR {:,.0f} or more".format(v) if v else "any value"
    if isinstance(v, list):
        return " + ".join(str(x) for x in v)
    return str(v)


def tuning(c):
    out = ["| Setting | %s | Predictions | Came true | Share of in-scope tenders caught | Median lead | Lift over random days |" % c["tuning"]["what_to_turn"].get("label", "knob"), "|---|---|---|---|---|---|---|"]
    for p in c["tuning"]["table"]:
        out.append("| %s | %s | %s | %s (%s) | %s | %s | %s |" % (p["label"], knob_txt(c, p), num(p["predictions"]), pc(p["hit_rate"]), num(p["came_true"]),
                   pc(p.get("share_of_tenders_caught")) if p.get("tenders_in_scope") else "n/a", d(p.get("median_lead_days")), lift(p.get("lift_random_days"))))
    return out


def card_md(c, n_examples=3):
    b, hr, L, cov, o, lk = c["baseline"], c["hit_rate"], c["lead_days"], c["coverage"], c["out_of_time"], c["leakage"]
    A = []
    A.append("**Rule.** %s" % c["rule"])
    A.append("")
    A.append("**Verdict: %s.** %s" % (c["verdict"], "; ".join(c["why"])))
    A.append("")
    A.append("| | |")
    A.append("|---|---|")
    A.append("| Signals | %s in the file, %s scoreable (%s to %s) |" % (num(c["signals"]["in_file"]), num(c["signals"]["scoreable"]), c["signals"].get("first"), c["signals"].get("last")))
    A.append("| A matching tender followed | %s: %s of %s (95%% interval %s to %s) |" % (pc(hr["rate"]), num(hr["came_true"]), num(hr["of"]), pc(hr["ci95"][0]), pc(hr["ci95"][1])))
    if c["join"] == "identifier":
        A.append("| Exact code join: was the code already in a tender? | %s of the %s codes seen in a tender call were in one on or before the signal day |" % (num(lk.get("identifier_in_a_call_on_or_before_signal")), num(lk.get("identifier_seen_in_a_call"))))
    A.append("| Same organisations on random days%s | %s, lift %s |" % (" (for reference)" if c["join"] == "identifier" else "", pc(b.get("same_orgs_random_days")), lift(b.get("lift_vs_random_days"))))
    A.append("| Matched organisations without the signal, same days | %s, lift %s |" % (pc(b.get("matched_orgs_same_days")), lift(b.get("lift_vs_matched_orgs"))))
    A.append("| Same organisations, same length of time before the signal | %s |" % pc(b.get("same_orgs_window_before")))
    A.append("| Lead time | median %s; 10%% within %s, 90%% within %s; %s give 30 days or more |" % (d(L.get("median")), d(L.get("p10")), d(L.get("p90")), pc(L.get("share_30_days_or_more"))))
    A.append("| Real in-scope tenders caught | %s: %s of %s, so %s missed |" % (pc(cov.get("share_caught")), num(cov.get("caught")), num(cov.get("tenders_in_scope")), num(cov.get("missed"))))
    if o.get("before") and o.get("after"):
        A.append("| Out of time | cut %s: before %s of %s, after %s of %s: %s |" % (o["cut_date"], pc(o["before"]["hit_rate"]), num(o["before"]["predictions"]), pc(o["after"]["hit_rate"]), num(o["after"]["predictions"]),
                 "holds" if o.get("holds") else ("does not hold" if o.get("holds") is False else "too few signals on one side")))
    A.append("| Leakage | %s of linked signals not ahead of their tender; %s of hits come within 7 days |" % (pc(lk.get("share_not_ahead")), pc(lk.get("share_hits_within_7_days"))))
    A.append("")
    w = c["tuning"]["what_to_turn"]
    A.append("**What to turn: %s.** Fewer false alarms: %s. Fewer misses: %s." % (w.get("label", w["knob"]), w.get("fewer_false_alarms"), w.get("fewer_misses")))
    A.append("")
    A += tuning(c)
    A.append("")
    for x in (c.get("examples") or [])[:n_examples]:
        s, hp = x["saw"], x["happened"]
        A.append("- **Saw** %s, %s: [%s](%s). **Predicted** %s **Happened** %s, +%s days: [%s](%s)." % (
            s["date"], s.get("organisation") or "", (s.get("what") or s.get("identifier") or "signal")[:140].replace("|", "/").replace("[", "(").replace("]", ")"), s.get("url"),
            x["predicted"][:200], hp["date"], hp["days_after_signal"], (hp.get("tender") or "tender")[:120].replace("|", "/").replace("[", "(").replace("]", ")"), hp.get("url")))
    A.append("")
    A.append("Run it: " + chr(96) + "python3 lab/bench.py %s" % c.get("signal_file") + chr(96) + ". Full card: " + chr(96) + "lab/cards/%s.md" % c["id"] + chr(96) + ".")
    return A


def write_proof(cs):
    T = next(iter(cs.values()))["thresholds"]
    corp = next(iter(cs.values()))["corpus"]
    cnt = {v: sum(1 for c in cs.values() if c["verdict"] == v) for v in VORD}
    fresh = json.load(open(os.path.join(HERE, "fresh_ideas.json")))
    A = []
    A.append("# The Signal Lab: one bench for every idea")
    A.append("")
    A.append("Updated %s. Page: " % datetime.datetime.now(datetime.timezone.utc).strftime("%d %b %Y %H:%M UTC") + chr(96) + "hackathon/lab/site/index.html" + chr(96) + ". Bench: " + chr(96) + "python3 lab/bench.py SIGNAL.json" + chr(96) + ". Differences from earlier figures: " + chr(96) + "hackathon/lab/DIFFS.md" + chr(96) + ".")
    A.append("")
    A.append("**So far: %d ideas scored under one definition. %d proven, %d partial, %d dead.** Tender side: %s notices (%s tender calls), %s to %s, TED plus Viran's dataset." % (len(cs), cnt["PROVEN"], cnt["PARTIAL"], cnt["DEAD"], num(corp["notices"]), num(corp["calls"]), corp["from"], corp["to"]))
    A.append("")
    A.append("## The bench in plain language")
    A.append("")
    A.append("**What goes in.** A list of dated events (date, organisation, a code if there is one, a link) and one sentence: \"if we see this, expect that kind of tender within N days\". Nothing else. The format is in " + chr(96) + "lab/SCHEMA.md" + chr(96) + ".")
    A.append("")
    A.append("**What comes out.** A card with the same items for every idea:")
    A.append("- how many signals could be scored, and how often a matching tender followed, with a 95% interval;")
    A.append("- the same organisations on 20 random days each (days whose window would overlap the signal's own window are left out, because they would count the very tender the signal predicts), and five matched organisations without the signal on the same days, and the lift over both;")
    A.append("- how early: the spread of days from signal to tender;")
    A.append("- how much of the real demand it sees: the share of in-scope tenders that had a signal before them, and the count it missed;")
    A.append("- a tuning table: one knob at cautious, balanced and wide, with predictions, share that came true and share of tenders caught at each;")
    A.append("- an out-of-time check, a leakage check, and five examples as \"what we saw, what we predicted, what happened\", with both links;")
    A.append("- a verdict: PROVEN, PARTIAL or DEAD.")
    A.append("")
    A.append("**Why it can be trusted.**")
    A.append("- One definition of a hit for everything: a tender call that is a different document, not the same procedure, published strictly after the signal, inside the window, tied by the exact code or by the same organisation and the rule's filter. Award notices and the signal's own procedure never count.")
    A.append("- The thresholds are fixed at the top of the code: at least %d scoreable signals; lower end of the hit-rate interval at %s; lift of %.1f over random days and over matched organisations, with the interval above %.1f; at most %s of linked signals not ahead of the tender; median lead of %d days; after the cut date the hit rate keeps at least %s of its earlier level." % (T["MIN_N"], pc(T["MIN_HIT_LO"]), 1.5, T["MIN_LIFT_LO"], pc(T["MAX_LEAK"]), T["MIN_MEDIAN_LEAD"], pc(T["OOT_MIN_RATIO"])))
    A.append("- DEAD is also fixed: the lift interval lies below %.1f and includes 1; or these bodies publish such a tender on %s of random days anyway; or more than %s of linked signals come after their tender." % (T["DEAD_LIFT_HI"], pc(T["DEAD_BASE"]), pc(T["DEAD_LEAK"])))
    A.append("- The rule and its knob are read from the file and never fitted to the outcome. The random days are seeded, so the same file gives the same card.")
    A.append("- Only complete lists get a hit rate. A list of pairs someone already matched is marked as such and cannot pass.")
    A.append("- A date that is an estimate is scored at the latest day it can have become public. A file that does not state that margin fails a check.")
    A.append("- It says when it cannot judge. A window so long that no random day fits beside it in the tender history gets no baseline and cannot pass; the card says so and the tuning table shows the shorter window that can be compared.")
    A.append("- Known limit, and its guard. Random days come from other periods than the signal, so a buyer whose publishing grew over the years, or whose name changed, gets a random-day rate that is too low. That is why there is a second baseline from the same days (matched organisations without the signal) and why a rule must beat both.")
    A.append("- It kills our own claims. %d of %d come out dead, among them the cyber-attack rule the film quoted. " % (cnt["DEAD"], len(cs)) + "Every difference from the earlier write-up is listed in DIFFS.md.")
    A.append("")
    A.append("**How to tune.** Every card names one knob and says which way to turn it. For fewer false alarms, take the cautious row: fewer predictions, a larger share comes true. For fewer misses, take the wide row: more tenders caught, more predictions that stay open. The page has a slider per rule that moves the three numbers.")
    A.append("")
    A.append("**Finding ideas.** " + chr(96) + "lab/find.py" + chr(96) + " proposes candidates two ways and writes them as signal files the bench can score: code shapes that repeat in tender text (how the Italian project code was found), and for a buyer type and country, who must fund, approve or schedule a purchase and whether they publish it. Results are in the section \"The finder\" below.")
    A.append("")
    A.append("**Testing a new idea.** " + chr(96) + "python3 lab/test_idea.py \"If a university gets a grant, expect a lab equipment call (CPV 38) within 12 months\" events.csv" + chr(96) + " turns a sentence and a list (date, organisation, link) into a signal file, runs the bench and prints the card. " + chr(96) + "lab/INTEGRATE.md" + chr(96) + " says how the same thing becomes the chat command \"test: IDEA\" in Tender Watch.")
    A.append("")
    A.append("## %s fresh ideas, end to end" % {5: "Five", 6: "Six", 7: "Seven", 8: "Eight"}.get(len(fresh), str(len(fresh))))
    A.append("")
    A.append("Ideas 1 and 2 are Viran's from the brief, 3 to 5 are ideas a supplier might suggest, and the rest came up on the call of 28 November. Each was scored as first written. Where a tighter variant was added after the first card, the text says so and both cards are kept.")
    A.append("")
    for i, f in enumerate(fresh, 1):
        have = [cs[x] for x in f["cards"] + f.get("also", []) if x in cs]
        if not have:
            A.append("### %d. %s (%s): not scored yet" % (i, f["title"], f["who"]))
            A.append("")
            continue
        p = cs.get(f["primary"]) or have[0]
        best = min((c["verdict"] for c in have if c["id"] in f["cards"]), key=lambda v: VORD[v])
        A.append("### %d. %s (%s): %s%s" % (i, f["title"], f["who"], p["verdict"], "" if best == p["verdict"] else ", one variant " + best))
        A.append("")
        A.append(f["note"])
        A.append("")
        if f.get("finding_tpl"):
            A.append("**What the bench found.** " + fill(f["finding_tpl"], cs))
            A.append("")
        A += card_md(p)
        if len(have) > 1:
            A.append("")
            A.append("Variants of the same idea:")
            A.append("")
            A.append(HEAD)
            for c in have:
                A.append(row(c))
        A.append("")
    A += finder_md()
    A.append("## Every trace under the single definition")
    A.append("")
    A.append("Sorted by verdict, then lift. \"code\" = exact identifier join, \"org\" = same organisation plus the rule's tender filter. For code joins the hit rate is the share of codes later quoted in a tender call, and the baseline is the code's own: an exact code cannot match by chance, so the bench asks instead how many codes were already in a call on or before the signal day (limit 10%).")
    A.append("")
    A.append(HEAD)
    for c in sorted(cs.values(), key=lambda c: (VORD[c["verdict"]], -((c["baseline"].get("lift_vs_random_days") or {}).get("lift") or 0), c["id"])):
        A.append(row(c))
    A.append("")
    open(os.path.join(H, "signals", "proof", "w3-signal-lab.md"), "w").write("\n".join(A) + "\n")
    # fresh ideas file for the page: verdict and one result line
    for f in fresh:
        p = cs.get(f["primary"])
        if p:
            f["verdict"] = p["verdict"]
            best = min((cs[x]["verdict"] for x in f["cards"] if x in cs), key=lambda v: VORD[v])
            f["best"] = None if best == p["verdict"] else best
            b = p["baseline"]
            f["result"] = "%s of %s came true; random days %s; median lead %s." % (pc(p["hit_rate"]["rate"]), num(p["hit_rate"]["of"]), pc(b.get("same_orgs_random_days")), d(p["lead_days"].get("median")))
            if f.get("finding_tpl"):
                f["finding"] = fill(f["finding_tpl"], cs)
    json.dump(fresh, open(os.path.join(HERE, "fresh_ideas.json"), "w"), ensure_ascii=False, indent=1)


def fill(tpl, cs):
    """Finding text with the numbers read from the cards: {id:hit}, {id:rnd}, {id:lift}, {id:lead}, {id:n}; add @cautious, @balanced or @wide for a tuning row."""
    import re

    def one(m):
        c, what, lab = cs.get(m.group(1)), m.group(2), m.group(4)
        if not c:
            return "n/a"
        if lab:
            p = next((x for x in c["tuning"]["table"] if x["label"] == lab), None)
            if not p:
                return "n/a"
            o, l = p.get("org_level") or {}, p.get("lift_random_days")
            return {"hit": pc(p["hit_rate"]), "rnd": pc(o.get("random_day_rate")), "lift": ("%.2f" % l["lift"]) if l else "n/a", "lead": d(p.get("median_lead_days")).replace(" d", " days"), "n": num(p["predictions"])}[what]
        b = c["baseline"]
        l = b.get("lift_vs_random_days")
        return {"hit": pc(c["hit_rate"]["rate"]), "rnd": pc(b.get("same_orgs_random_days")), "lift": ("%.2f" % l["lift"]) if l else "n/a", "lead": d(c["lead_days"].get("median")).replace(" d", " days"), "n": num(c["hit_rate"]["of"])}[what]
    return re.sub(r"\{([a-z0-9-]+):(hit|rnd|lift|lead|n)(@(cautious|balanced|wide))?\}", one, tpl)


def finder_md():
    """The finder's own candidates, scored by the same bench (they are not traces, so they stay out of the big table)."""
    cand = []
    for p in sorted(glob.glob(os.path.join(HERE, "cards", "shape-*.json"))):
        c = json.load(open(p))
        if "verdict" in c:
            cand.append(c)
    A = ["## The finder", ""]
    A.append("**Route A, code shapes.** " + chr(96) + "python3 lab/find.py shapes --country ITA" + chr(96) + " reads every code-shaped token in one country's notices, drops the noise (dates, phone numbers, company numbers, law references; the rules and the count each one dropped are printed), groups codes by shape, and ranks shapes by how many buyers quote them and how often a code is seen first outside a call and later in one. For Italy the first row is the project code (CUP) and the second the programme-line code (CUI): the two codes behind the proven Italian traces, found from the tender text alone. " + chr(96) + "--emit" + chr(96) + " writes a shape as a signal file. Scored by the bench:")
    A.append("")
    if cand:
        A.append("| Candidate | Codes scored | Quoted again in a later call | Already in a notice on or before | Median lead | Verdict |")
        A.append("|---|---|---|---|---|---|")
        for c in sorted(cand, key=lambda c: (VORD[c["verdict"]], -(c["hit_rate"]["rate"] or 0))):
            lk, hr = c["leakage"], c["hit_rate"]
            A.append("| %s | %s | %s (%s) | %s of %s | %s | **%s** |" % (c["title"][:90] if c.get("title") else c["id"], num(hr["of"]), pc(hr["rate"]), num(hr["came_true"]),
                     num(lk.get("identifier_in_a_call_on_or_before_signal")), num(lk.get("identifier_seen_in_a_call")), d(c["lead_days"].get("median")), c["verdict"]))
        A.append("")
    A.append("How to read it: these are self-tests inside the tender corpus, where the event is the first non-call notice quoting a code. A code that is first printed in the call itself (the Italian project code, the Spanish grant code, a buyer's file number) comes out DEAD here, which is the right answer: tender text alone gives no advance notice. The advance notice is in the register that issues the code, and those register traces are in the table below (it-cup-*, it-cui-*, es-eqc-*). The live candidates are the small ones the finder surfaced without being told: Italian research-infrastructure project codes (PIR01_, IR000) quoted in instrument tenders, and a Spanish file-number family that links prior notices to calls a median 219 days later. Details: " + chr(96) + "lab/notes/find.md" + chr(96) + ".")
    A.append("")
    ap = os.path.join(HERE, "approvals.json")
    if os.path.exists(ap):
        rows = json.load(open(ap))
        rows = rows.get("rows", rows) if isinstance(rows, dict) else rows
        A.append("**Route B, who must say yes.** " + chr(96) + "python3 lab/find.py approvals --country FIN --buyer hospital" + chr(96) + " lists, for a buyer type and country, each body that must fund, approve or schedule a purchase before the tender, whether it publishes, and the bench verdict of the trace that tested it. %s rows so far across 18 countries and the EU; rows nobody has checked are marked as such. " % num(len(rows)) + chr(96) + "--emit" + chr(96) + " writes each step as a signal file, or as an empty skeleton with a field map where the events still have to be fetched.")
        A.append("")
    return A


def reference(cs):
    """The traces the audit re-measured: what the write-up said, what the audit found, what the bench prints, and why they differ."""
    def g(i):
        return cs.get(i)

    def hit(c, label=None):
        if not c:
            return "not scored"
        p = c["hit_rate"] if not label else next((x for x in c["tuning"]["table"] if x["label"] == label), None)
        if not p:
            return "n/a"
        k, n, r = (p["came_true"], p["of"], p["rate"]) if not label else (p["came_true"], p["predictions"], p["hit_rate"])
        return "%s (%s of %s)" % (pc(r), num(k), num(n))

    def base(c):
        return "n/a" if not c else pc(c["baseline"].get("same_orgs_random_days"))

    def lead(c):
        return "n/a" if not c else d(c["lead_days"].get("median"))

    def v(c):
        return "not scored" if not c else c["verdict"]
    cy, it, e21, e24, cz, nw, nwc = g("cyber-shocks-attacked-bodies"), g("it-cup-supplies"), g("es-eqc-grants-2021"), g("es-eqc-grants-2024"), g("cz-device-commission"), g("winners-curse-no-winner"), g("winners-curse-control-normal-awards")
    A = ["## The figures the audit re-measured", "",
         "| Trace | Write-up or CSV said | Audit (AUDIT.md) | Bench | Bench verdict | Why the bench differs from the audit |", "|---|---|---|---|---|---|"]
    if cy:
        A.append("| Cyber attacks, then IT tenders | 12 of 16 attacked bodies went to tender | 13 of 16 after, 14 of 16 before: no lift | %s after; %s of the same bodies in the same length of time before; random days %s | **%s** | Same finding. The bench scores %d bodies, the ones it finds as TED buyers with a closed window. |" % (
            hit(cy), pc(cy["leakage"]["same_window_before_signal"]["rate"]), base(cy), v(cy), cy["hit_rate"]["of"]))
    if it:
        lk = it["leakage"]
        A.append("| Italy, project code (CUP), supplies | about half lead to a tender, six months out (53%% counts direct awards) | 33%% to a non-direct procedure (1,251 of 3,804); 16%% to a large competitive tender, median 108.5 days | %s to a tender lot of EUR 40,000 or more quoting the code within 540 days; %s at the EU threshold; median %s | **%s** | The audit counts any non-direct lot on the code at any date. The bench counts only lots published after the day the code was public (creation plus 8 days): %s of the %s codes seen in a tender call have one on or before that day. It also stops at 540 days. |" % (
            hit(it), hit(it, "cautious"), lead(it), v(it), num(lk.get("identifier_in_a_call_on_or_before_signal")), num(lk.get("identifier_seen_in_a_call"))))
    if e21:
        A.append("| Spain, equipment grants 2021 (EQC code) | 68%%, eleven months out | 59%% to a tender or prior notice (129 of 217), median 371 days; 68%% counts award-only notices | %s to a tender call, median %s | **%s** | The bench counts tender calls only, not prior notices, and stops at 540 days after the list. |" % (hit(e21), lead(e21), v(e21)))
    if e24:
        A.append("| Spain, equipment grants 2024 | (mixed into the 68%%) | 23%% to any notice (73 of 315), 21%% to a tender or prior notice, median 337 days | %s to a tender call, median %s | **%s** | Tender calls only; the list is scored 14 days later than its PDF date, the margin stated for its estimated date. |" % (hit(e24), lead(e24), v(e24)))
    if cz:
        A.append("| Czechia, device commission opinions | 47%% against 26%% | 166 of 355 against 93 of 355 (placebo: the same hospital and device a year earlier) | %s against %s on random days (lift %s); matched hospitals %s | **%s** | The hit rate holds. The baseline differs: the bench draws 20 random days for the same hospital and device words, which is a harder comparison than one placebo year. |" % (
            hit(cz), base(cz), lift(cz["baseline"].get("lift_vs_random_days")), pc(cz["baseline"].get("matched_orgs_same_days")), v(cz)))
    if nw:
        A.append("| TED, tender with no winner | 28%% come back within 90 days, against 4.7%% after a normal award; median 21.5 days | 112 of 395 against 17 of 362: holds | %s against %s on random days; after normal awards %s; median %s | **%s** | Same data. The bench's title match is slightly looser, and it leaves out relaunches inside the same procedure. Half the relaunches come within a month, which is the one threshold it misses. |" % (
            hit(nw), base(nw), hit(nwc) if nwc else "n/a", lead(nw), v(nw)))
    A.append("")
    return A


def write_diffs(cs):
    A = ["# Where the bench differs from what we said before", "",
         "Updated %s. Left: the figure in signals_summary.csv or the write-up (as recorded in each signal file under \"claimed\"). Right: the figure the bench prints under its single definition. The audit (submission/AUDIT.md) is the reference for the first table." % datetime.datetime.now(datetime.timezone.utc).strftime("%d %b %Y %H:%M UTC"), ""]
    A += reference(cs)
    A.append("## Every trace with a stated figure")
    A.append("")
    A.append("| Trace | Verdict said | Verdict now | Hit rate said | Hit rate now | Baseline said | Random days now | Lead said | Lead now | What changed |")
    A.append("|---|---|---|---|---|---|---|---|---|---|")
    same = []
    for c in sorted(cs.values(), key=lambda c: c["id"]):
        cl = c.get("claimed") or {}
        if not cl or (cl.get("hit_rate") is None and cl.get("median_lead_days") is None and not cl.get("verdict")):
            continue
        hr, b, L = c["hit_rate"], c["baseline"], c["lead_days"]
        notes = []
        if cl.get("verdict") and not str(cl["verdict"]).startswith(c["verdict"]):
            notes.append("verdict")
        if cl.get("hit_rate") is not None and hr["rate"] is not None and abs(cl["hit_rate"] - hr["rate"]) >= 0.03:
            notes.append("hit rate %+d points" % round((hr["rate"] - cl["hit_rate"]) * 100))
        if cl.get("hit_rate") is not None and hr["rate"] is None:
            notes.append("no hit rate can be computed (%s)" % ("list is not complete" if not c["signals"]["complete_list"] else "no scoreable signals"))
        if cl.get("median_lead_days") is not None and L.get("median") is not None and abs(cl["median_lead_days"] - L["median"]) > max(14, 0.15 * cl["median_lead_days"]):
            notes.append("lead %+d days" % round(L["median"] - cl["median_lead_days"]))
        if cl.get("baseline") is not None and b.get("same_orgs_random_days") is not None and abs(cl["baseline"] - b["same_orgs_random_days"]) >= 0.05:
            notes.append("baseline %+d points" % round((b["same_orgs_random_days"] - cl["baseline"]) * 100))
        if not notes:
            same.append(c["id"])
            continue
        A.append("| %s | %s | %s | %s%s | %s (%s of %s) | %s | %s | %s | %s | %s |" % (c["id"], cl.get("verdict") or "none", c["verdict"], pc(cl.get("hit_rate")), (" (n=%s)" % cl["n_signals"]) if cl.get("n_signals") else "",
                 pc(hr["rate"]), num(hr["came_true"]), num(hr["of"]), pc(cl.get("baseline")), pc(b.get("same_orgs_random_days")), d(cl.get("median_lead_days")), d(L.get("median")), "; ".join(notes)))
    A.append("")
    A.append("Why figures move, in general: (1) the bench counts only tender calls, never awards or direct awards; (2) the tender must come strictly after the signal and must not be the signal's own procedure; (3) only signals whose window has closed inside the tender corpus are scored; (4) the baseline is the same organisations on random days, which is harder to beat than a baseline of all organisations; (5) estimated dates are scored at their latest possible day.")
    A.append("")
    A.append("## Traces where the bench agrees with the stated figures (%d)" % len(same))
    A.append("")
    A.append(", ".join(same) if same else "none")
    A.append("")
    open(os.path.join(HERE, "DIFFS.md"), "w").write("\n".join(A) + "\n")


if __name__ == "__main__":
    cs = load()
    write_proof(cs)
    write_diffs(cs)
    print("cards", len(cs), {v: sum(1 for c in cs.values() if c["verdict"] == v) for v in VORD})
