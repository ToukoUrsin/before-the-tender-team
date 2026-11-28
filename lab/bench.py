#!/usr/bin/env python3
"""Signal Lab bench: one definition for every signal idea.

    python3 lab/bench.py SIGNAL.json [--out lab/cards] [--corpus lab/corpus] [--quiet]

Input : a signal file (format: lab/SCHEMA.md) = dated public events + a one-sentence rule.
Output: a verdict card, lab/cards/<id>.json and lab/cards/<id>.md. Same input, same card: no model, no clock, seeded draws.

What "a matching tender followed" means here (the strict two-ended test, the same for every card):
  the tender is a CALL in the tender corpus (not an award, a direct award or a prior notice), it is a different document from
  the signal and not the same procedure, it was published strictly after the day the signal was public, inside the rule's window,
  and it is linked either by quoting the signal's identifier exactly, or by the same organisation plus the rule's tender filter.
"""
import sys, os, re, json, math, hashlib, unicodedata, datetime as dt

# ---------------------------------------------------------------- fixed thresholds: change them here, nowhere else
MIN_N = 30            # PROVEN needs at least this many scoreable signals
MIN_HIT_LO = 0.10     # PROVEN: lower end of the 95% interval of the hit rate
MIN_LIFT = 1.5        # PROVEN: hit rate / baseline, against BOTH baselines (same organisations on random days; matched organisations without the signal)
MIN_LIFT_LO = 1.2     # PROVEN: lower end of the 95% interval of each lift
MAX_LEAK = 0.10       # PROVEN: at most this share of linked signals have the tender on or before the signal, or in the same procedure
MIN_MEDIAN_LEAD = 30  # PROVEN: median days from signal to tender
OOT_MIN_N = 10        # out-of-time check needs this many signals after the cut date
OOT_MIN_RATIO = 0.5   # after the cut the hit rate must keep at least this share of its value before the cut
DEAD_MIN_N = 10       # DEAD needs at least this many scoreable signals ...
DEAD_LIFT_HI = 1.5    # ... and the 95% interval of the lift over random days lies entirely below this and includes 1.0 (no lift seen, a useful one ruled out)
DEAD_HIT_HI = 0.05    # ... or, with 50+ signals, the 95% interval of the hit rate lies entirely below this
DEAD_LEAK = 0.50      # ... or more than this share of linked signals are not ahead of the tender
DEAD_BASE = 1 / MIN_LIFT  # ... or the same organisations publish such a tender this often on a random day: the required lift is then arithmetically out of reach
RANDOM_DRAWS = 20     # random days drawn per signal for the first baseline (fewer for very large files, see draws())
CONTROLS = 5          # matched organisations per signal for the second baseline
SEED = "signal-lab-v1"
# ----------------------------------------------------------------------------------------------------------------

HERE = os.path.dirname(os.path.abspath(__file__))
A2 = {"FI": "FIN", "SE": "SWE", "NO": "NOR", "DK": "DNK", "DE": "DEU", "FR": "FRA", "ES": "ESP", "IT": "ITA", "PL": "POL", "PT": "PRT",
      "NL": "NLD", "BE": "BEL", "AT": "AUT", "CH": "CHE", "IE": "IRL", "GB": "GBR", "UK": "GBR", "GR": "GRC", "EL": "GRC", "RO": "ROU",
      "CZ": "CZE", "HU": "HUN", "EE": "EST", "LV": "LVA", "LT": "LTU", "HR": "HRV", "SI": "SVN", "SK": "SVK", "BG": "BGR", "LU": "LUX",
      "CY": "CYP", "MT": "MLT", "IS": "ISL", "LI": "LIE", "MK": "MKD", "RS": "SRB", "US": "USA", "JP": "JPN", "TW": "TWN", "CN": "CHN",
      "CO": "COL", "CA": "CAN", "AL": "ALB", "BA": "BIH", "ME": "MNE", "TR": "TUR", "UA": "UKR", "MD": "MDA", "XK": "XKX"}

GENERIC = set("""university universitat universitet universita universidad universidade uniwersytet univerzita univerzitet univerzity yliopisto
universite universiteit uni univ hospital hospitals hopital ospedale ospedaliera ospedaliero szpital szpitale nemocnice nemocnica sairaala sairaanhoitopiiri
sjukhus sykehus klinikum kliniken klinik klinika clinic clinica clinico clinique centre center centrum centro central national nationale narodowy narodni
institute institut istituto instituto instytut foundation stiftung fundacion fundacao fundacja azienda aziende sanitaria sanitario universitaria
universitario region regione regional county wellbeing hyvinvointialue hyvinvointialueen medical medicine medizin medicina research forschung recherche
ricerca investigacion gmbh ggmbh the and for von der des del della dei degli di de la le les und fur zu oy oyj ab as asa sa spa srl ltd plc nhs trust
public publico publique pubblico spolka zoz spzoz sp samodzielny wojewodzki fakultni fakultna krajska oblastni college hochschule school
health salud sante sanita salute zdrowia zdravotni zdravotny servicio service services servizio consejeria departamento department ministry
ministerio ministere ministero city stadt ville citta comune gemeente kommune kommun kunta kaupunki district ente agenzia agency kreis landkreis
universitaetsklinikum universitatsklinikum universitatsmedizin universitaire universitair academic academisch akademicky science sciences scienze
locale socio sociosanitaria territoriale asst asl usl ulss aulss ausl aou aop provinciale nazionale regionale per irccs fondazione studi
publiczny zaklad opieki zdrowotnej specjalistyczny szpitala med servicos unidade local spitalul judetean urgenta judeteana
inc corp company limited group grupo gruppo groupe hopitaux chu chru ch gcs groupement hospitalier hospitaliere universitaires of in i och og ja et e y a z w im am
""".split())

TYPES = {
    "university": r"universit|univerzit|uniwersyt|yliopist|korkeakoulu|hochschule|hogskol|egyetem|ulikool|politecn|polytech|politechn|college|ecole|sveucilis|panepistim|πανεπιστημ|университет|akadem|academ|tekniska|teknillinen|\buni\b|\bkth\b|\bdtu\b|\beth\b",
    "hospital": r"hospital|hopital|ospedal|szpital|nemocnic|sairaala|sjukhus|sykehus|sygehus|klinik|clinic|krankenhaus|ziekenhuis|korhaz|spital|νοσοκομει|bolnic|haigla|ligonin|slimnic|\bchu\b|\bhus\b|hyvinvointialue|sanitar|\basl\b|\basst\b|\bausl\b|helse|sairaanhoito|болниц|spzoz",
    "municipality": r"kaupunki|\bkunta\b|kommun|gemeente|\bstadt\b|gemeinde|comune|ayuntamiento|mairie|commune|\bville\b|miasto|gmina|\bmesto\b|\bobec\b|municip|\bcity\b|\btown\b|δημος|община|savivaldyb|concello|ajuntament|primaria",
    "region": r"\bregion|maakunt|landsting|fylke|provinc|county|wojewodztw|\bkraj\b|\bland\b|departement|comunidad|generalitat|junta de|περιφερει|област",
}
TYPES = {k: re.compile(v) for k, v in TYPES.items()}


def norm(s):
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", re.sub(r"[\W_]+", " ", s.lower())).strip()


def org_type(n):
    for k, rx in TYPES.items():
        if rx.search(n):
            return k
    return None


def keys_of(n):
    out = []
    for w in n.split():
        if len(w) >= 3 and w not in GENERIC and not w.isdigit() and w not in out:
            out.append(w)
    return out[:3]


def wilson(k, n, z=1.96):
    if not n:
        return [None, None]
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return [max(0.0, (c - h) / d), min(1.0, (c + h) / d)]


def lift_ci(p1, n1, p0, n0):
    """Ratio of two rates with a 95% interval (log method, half a count added to each cell so zero baselines stay finite)."""
    if not n1 or not n0 or p1 is None or p0 is None:
        return None
    a, b = p1 * n1 + 0.5, p0 * n0 + 0.5
    r1, r0 = a / (n1 + 1), b / (n0 + 1)
    se = math.sqrt(max(0.0, 1 / a - 1 / (n1 + 1) + 1 / b - 1 / (n0 + 1)))
    rr = r1 / r0
    return {"lift": round(rr, 2), "lo": round(rr * math.exp(-1.96 * se), 2), "hi": round(rr * math.exp(1.96 * se), 2)}


def quantile(xs, q):
    if not xs:
        return None
    xs = sorted(xs)
    i = (len(xs) - 1) * q
    lo, hi = int(math.floor(i)), int(math.ceil(i))
    return round(xs[lo] + (xs[hi] - xs[lo]) * (i - lo), 1)


def D(s):
    return dt.date.fromisoformat(str(s)[:10])


def draws(n):
    return RANDOM_DRAWS if n <= 5000 else max(3, 100000 // n)


def sqlstr(s):
    return "'" + str(s).replace("'", "''") + "'"


class Bench:
    def __init__(self, sig, corpus, quiet=False):
        import duckdb
        self.sig, self.quiet = sig, quiet
        self.rule = sig["rule"]
        self.tf = dict({"kinds": ["competition"], "cpv_prefixes": [], "text_regex": None, "event_regex_field": None,
                        "same_cpv_digits": None, "min_value_eur": None}, **(self.rule.get("tender") or {}))
        self.con = duckdb.connect()
        self.con.execute("set threads=%d" % int(os.environ.get("LAB_THREADS", "6")))
        self.meta = json.load(open(os.path.join(corpus, "META.json")))
        self.c0, self.c1 = D(self.meta["from"]), D(self.meta["to"])
        c = self.con
        for t in ("calls", "call_buyers", "buyers", "tokens"):
            c.execute(f"create view {t}_p as select * from read_parquet('{corpus}/{t}.parquet')")
        self.extra = None
        if sig.get("corpus_extra"):
            self.load_extra(sig["corpus_extra"])
        else:
            for t in ("calls", "call_buyers", "buyers", "tokens"):
                c.execute(f"create view {t} as select * from {t}_p")
        self.warn = []

    def log(self, *a):
        if not self.quiet:
            print(*a, file=sys.stderr, flush=True)

    # ------------------------------------------------------------ a source whose tenders are not on TED
    def load_extra(self, path):
        c = self.con
        if not os.path.isabs(path):
            path = os.path.join(os.path.dirname(HERE), path) if path.startswith("lab/") else os.path.join(HERE, path)
        rows = [json.loads(l) for l in open(path) if l.strip()]
        tmp = os.path.join(HERE, "tmp", "_x_%s_%d.jsonl" % (self.sig["id"], os.getpid()))
        os.makedirs(os.path.dirname(tmp), exist_ok=True)
        bkeys, toks = {}, []
        # a row that is a TED notice already in the corpus only adds its identifiers to that notice
        for r in rows:
            if re.fullmatch(r"\d{1,8}-20\d\d", r["tid"]):
                r["tid"] = "ted:" + r["tid"].lstrip("0")
        known = {}
        cand_t = sorted({r["tid"] for r in rows if r["tid"].startswith(("ted:", "v:"))})
        if cand_t:
            c.execute("create temp table _xt(tid varchar)")
            c.executemany("insert into _xt values (?)", [(t,) for t in cand_t])
            known = dict(c.execute("select tid, k from calls_p where tid in (select tid from _xt)").fetchall())
        added = []
        with open(tmp, "w") as f:
            for i, r in enumerate(rows):
                if r["tid"] in known:
                    for t in r.get("ids") or []:
                        toks.append((str(t).upper().strip("._/-"), known[r["tid"]]))
                    continue
                added.append(r)
                k = 2000000000 + i
                cc = A2.get((r.get("country") or "").upper(), (r.get("country") or "").upper())
                key = (cc, norm(r.get("buyer")))
                gid = bkeys.setdefault(key, [50000000 + len(bkeys), r.get("buyer"), 0])
                gid[2] += 1
                for t in r.get("ids") or []:
                    toks.append((str(t).upper().strip("._/-"), k))
                f.write(json.dumps({"k": k, "tid": r["tid"], "source": r["tid"].split(":")[0], "date": r["date"][:10], "kind": r.get("kind") or "competition",
                                    "procedure_id": r.get("procedure_id"), "country": cc, "buyer_name": r.get("buyer"), "cpvs": [str(x) for x in r.get("cpvs") or []],
                                    "title": r.get("title") or "", "descr": (r.get("text") or "")[:700], "lots": "", "value_eur": r.get("value_eur"),
                                    "in_viran": False, "url": r.get("url"), "gid": gid[0]}, ensure_ascii=False) + "\n")
        cols = "{k:'INTEGER',tid:'VARCHAR',source:'VARCHAR',date:'DATE',kind:'VARCHAR',procedure_id:'VARCHAR',country:'VARCHAR',buyer_name:'VARCHAR',cpvs:'VARCHAR[]',title:'VARCHAR',descr:'VARCHAR',lots:'VARCHAR',value_eur:'DOUBLE',in_viran:'BOOLEAN',url:'VARCHAR',gid:'INTEGER'}"
        c.execute(f"create temp table x_calls as select * from read_json('{tmp}', format='newline_delimited', columns={cols})")
        c.execute("create temp table x_buyers(gid integer, country varchar, name_norm varchar, name varchar, n_all integer, n_calls integer)")
        c.executemany("insert into x_buyers values (?,?,?,?,?,?)", [(v[0], k[0], k[1], v[1], v[2], v[2]) for k, v in bkeys.items()] or [(0, "", "", "", 0, 0)])
        c.execute("create temp table x_tokens(tok varchar, k integer)")
        if toks:
            c.executemany("insert into x_tokens values (?,?)", toks)
        cl = "k, tid, source, date, kind, procedure_id, country, buyer_name, cpvs, title, descr, lots, value_eur, in_viran, url"
        c.execute(f"create view calls as select {cl} from calls_p union all select {cl} from x_calls")
        c.execute("create view call_buyers as select k, gid from call_buyers_p union all select k, gid from x_calls")
        c.execute("create view buyers as select * from buyers_p union all select * from x_buyers where gid>0")
        c.execute("create view tokens as select tok, k from tokens_p union all select tok, k from x_tokens")
        ds = [D(r["date"]) for r in added if r.get("date")]
        self.extra = {"file": os.path.relpath(path, os.path.dirname(HERE)), "tenders": len(rows), "added": len(added), "already_in_corpus": len(rows) - len(added),
                      "from": str(min(ds)) if ds else None, "to": str(max(ds)) if ds else None,
                      "complete": bool(self.sig.get("corpus_extra_complete")) or not added}
        os.remove(tmp)

    # ------------------------------------------------------------ events
    def load_events(self):
        sig, rule = self.sig, self.rule
        anchor_f = rule.get("anchor", "date")
        evs, bad = [], 0
        # an estimated date is moved to the latest day it can have become public, when the file states that margin
        late = (sig.get("source") or {}).get("date_late_by_days")
        self.date_late, self.n_estimated = late, 0
        for i, e in enumerate(sig["events"]):
            try:
                d = D(e["date"])
                if (e.get("date_basis") or "published") == "estimated":
                    self.n_estimated += 1
                    if late:
                        d = d + dt.timedelta(days=int(late))
                a = D(e["expected_date"]) if anchor_f == "expected_date" else d
            except Exception:
                bad += 1
                continue
            cc = (e.get("country") or "").upper()
            cc = A2.get(cc, cc)
            eid = str(e["id"]).upper().strip().strip("._/-") if e.get("id") not in (None, "") else None
            m = re.search(r"ted\.europa\.eu/.*?(\d{1,8}-20\d\d)", e.get("url") or "")
            src_tid = "ted:" + m.group(1).lstrip("0") if m else ("ted:" + eid.lstrip("0") if eid and re.fullmatch(r"\d{1,8}-20\d\d", eid) else None)
            evs.append({"eid": i, "date": d, "anchor": a, "country": cc, "org": e.get("org") or "", "aliases": e.get("org_aliases") or [], "org_id": e.get("org_id"),
                        "id": eid, "text": (e.get("text") or "")[:300], "url": e.get("url") or "", "value": e.get("value_eur"), "conf": e.get("confidence"),
                        "source": e.get("source"), "basis": e.get("date_basis") or "published", "cpv": str(e.get("cpv") or "") or None,
                        "rx": e.get(self.tf["event_regex_field"]) if self.tf.get("event_regex_field") else None, "src_tid": src_tid,
                        "proc": e.get("procedure_id")})
        self.events, self.bad_dates = evs, bad
        self.anchor_f = anchor_f

    def steps(self):
        """Named settings of the knob plus intermediate points for the slider. Each step = (window lo, hi) + an event filter."""
        rule = self.rule
        lo0, hi0 = rule["window_days"]
        knob = rule.get("knob") or {"name": "window_days", "label": "how long we wait", "cautious": max(30, hi0 // 2), "balanced": hi0, "wide": hi0 * 2}
        self.knob = knob
        name = knob["name"]
        named = {}
        out = []

        def win(v):
            return (v[0], v[1]) if isinstance(v, (list, tuple)) else (lo0, v)

        LABS = ("cautious", "balanced", "wide")
        if name == "window_days":
            named = [(lab, win(knob[lab])) for lab in LABS]
            his = sorted({h for _, (_, h) in named})
            extra = []
            if len({l for _, (l, _) in named}) == 1 and his:
                mids = {int(round(his[0] * 0.5)), int(round(his[-1] * 1.5))} | {int(round((x + y) / 2)) for x, y in zip(his, his[1:])}
                extra = [(None, (lo0, h)) for h in sorted(mids - set(his)) if h > lo0]
            for lab, (l, h) in sorted(named + extra, key=lambda x: (x[1][1] - x[1][0], LABS.index(x[0]) if x[0] else 9)):
                out.append({"label": lab, "value": [l, h] if l != lo0 else h, "lo": l, "hi": h, "minv": None, "conf": None, "sources": None})
        elif name in ("min_value", "confidence"):
            fld = "value" if name == "min_value" else "conf"
            vals = sorted(v for v in (e[fld] for e in self.events) if v is not None)
            named = [(lab, knob[lab]) for lab in LABS]
            have = {v for _, v in named}
            extra = []
            if vals:
                for q in (0.1, 0.25, 0.4, 0.6, 0.75, 0.9):
                    v = vals[int(q * (len(vals) - 1))]
                    v = float("%.3g" % v) if name == "min_value" else round(v, 2)
                    if v not in have:
                        have.add(v)
                        extra.append((None, v))
            for lab, v in sorted(named + extra, key=lambda x: (-x[1], LABS.index(x[0]) if x[0] else 9)):
                out.append({"label": lab, "value": v, "lo": lo0, "hi": hi0, "minv": v if name == "min_value" else None, "conf": v if name == "confidence" else None, "sources": None})
        elif name == "min_tender_value":
            named = [(lab, float(knob[lab])) for lab in LABS]
            vs = sorted({v for _, v in named})
            extra = [(None, float("%.2g" % ((x + y) / 2))) for x, y in zip(vs, vs[1:])]
            for lab, v in sorted(named + extra, key=lambda x: (-x[1], LABS.index(x[0]) if x[0] else 9)):
                out.append({"label": lab, "value": v, "lo": lo0, "hi": hi0, "minv": None, "conf": None, "sources": None, "tmin": v})
        elif name == "source":
            for lab in ("cautious", "balanced", "wide"):
                out.append({"label": lab, "value": knob[lab], "lo": lo0, "hi": hi0, "minv": None, "conf": None, "sources": list(knob[lab])})
        else:
            raise SystemExit("unknown knob: %s" % name)
        for s in out:
            s["tmin"] = s.get("tmin") or 0
        return out

    @staticmethod
    def passes(e, st):
        if st["minv"] is not None and st["minv"] > 0 and (e["value"] is None or e["value"] < st["minv"]):
            return False
        if st["conf"] is not None and st["conf"] > 0 and (e["conf"] is None or e["conf"] < st["conf"]):
            return False
        if st["sources"] is not None and e["source"] not in st["sources"]:
            return False
        return True

    # ------------------------------------------------------------ organisations -> corpus buyers
    def resolve_orgs(self):
        c = self.con
        countries = sorted({e["country"] for e in self.events if e["country"]})
        if not countries:
            self.org_stats = {"organisations": 0, "resolved": 0}
            return
        inl = ",".join(sqlstr(x) for x in countries)
        rows = c.execute(f"select gid, country, name_norm, name, n_calls from buyers where country in ({inl})").fetchall()
        by_c = {}
        for gid, cc, nn, name, nc in rows:
            b = by_c.setdefault(cc, {"exact": {}, "pre": {}, "pair": {}, "rows": {}})
            b["exact"].setdefault(nn, []).append(gid)
            ws = nn.split()
            b["rows"][gid] = (nn, name, nc, org_type(nn), ws)
            for w in set(ws):
                if len(w) >= 3:
                    b["pre"].setdefault(w[:4], []).append(gid)
            if len(ws) >= 2 and len(nn) >= 10:
                b["pair"].setdefault((ws[0], ws[1]), []).append(gid)
        # explicit national ids
        ids = sorted({(e["country"], str(e["org_id"])) for e in self.events if e.get("org_id") and not re.match(r"(?i)(ORG|TPO|BUY)[-_ ]?\d", str(e["org_id"])) and len(re.sub(r"\D", "", str(e["org_id"]))) >= 6})
        id_map = {}
        if ids:
            c.execute("create temp table _oid(country varchar, oid varchar)")
            c.executemany("insert into _oid values (?,?)", ids)
            try:
                for cc, oid, gid in c.execute("select o.country, o.oid, b.gid from _oid o join calls_p c on c.country=o.country and c.buyer_id=o.oid join call_buyers b using (k) group by all").fetchall():
                    id_map.setdefault((cc, oid), set()).add(gid)
                id_map = {k: v for k, v in id_map.items() if len(v) <= 6}   # an id shared by many buyer names is not an organisation id
            except Exception as ex:
                self.warn.append("org_id lookup failed: %s" % str(ex)[:80])
        cache, stats, unresolved, samples = {}, {"exact": 0, "id": 0, "contains": 0, "keys": 0, "none": 0}, [], []
        for e in self.events:
            key = (e["country"], e["org"], tuple(e["aliases"]), e.get("org_id"))
            if key in cache:
                e["gids"], e["how"] = cache[key]
                continue
            b = by_c.get(e["country"])
            gids, how = set(), "none"
            if e.get("org_id") and (e["country"], str(e["org_id"])) in id_map:
                gids, how = set(id_map[(e["country"], str(e["org_id"]))]), "id"
            names = [norm(x) for x in [e["org"]] + list(e["aliases"]) if x]
            names = [n for n in names if n]
            if b and names:
                for n in names:
                    if n in b["exact"]:
                        gids |= set(b["exact"][n])
                        how = "exact" if how == "none" else how
                if True:
                    found = set()
                    for n in names:
                        ws = n.split()
                        t1 = org_type(n)
                        # buyer name contains the organisation name as a phrase
                        if len(n) >= 8 and len(ws) >= 2:
                            rare = min((w for w in ws if len(w) >= 3), key=lambda w: len(b["pre"].get(w[:4], ())), default=None)
                            if rare:
                                for gid in b["pre"].get(rare[:4], ()):
                                    nn = b["rows"][gid][0]
                                    if (" " + nn + " ").find(" " + n + " ") >= 0:
                                        found.add(gid)
                        # organisation name contains the buyer name as a phrase
                        for i in range(len(ws) - 1):
                            for gid in b["pair"].get((ws[i], ws[i + 1]), ()):
                                nn = b["rows"][gid][0]
                                if (" " + n + " ").find(" " + nn + " ") >= 0:
                                    found.add(gid)
                    if found:
                        gids |= found
                        how = "contains" if how == "none" else how
                if not gids:
                    for n in names:
                        ks = keys_of(n)
                        if not ks or (len(ks) == 1 and len(ks[0]) < 7):
                            continue
                        t1 = org_type(n)
                        cand = None
                        for k in ks:
                            s = {gid for gid in b["pre"].get(k[:4], ()) if any(w.startswith(k) for w in b["rows"][gid][4])}
                            cand = s if cand is None else cand & s
                        cand = {g for g in (cand or ()) if not (t1 and b["rows"][g][3] and b["rows"][g][3] != t1)}
                        if len(cand) > 25:
                            cand = {g for g in cand if t1 and b["rows"][g][3] == t1}
                        if 0 < len(cand) <= (25 if len(ks) > 1 else 5):
                            gids |= cand
                            how = "keys"
                            if len(samples) < 8:
                                samples.append({"org": e["org"], "matched": [b["rows"][g][1] for g in sorted(cand)[:3]]})
            cache[key] = (gids, how)
            e["gids"], e["how"] = gids, how
            stats[how] += 1
            if how == "none" and len(unresolved) < 15:
                unresolved.append(e["org"])
        n_org = len(cache)
        self.buyer_rows = by_c
        self.org_stats = {"organisations": n_org, "resolved": n_org - stats["none"], "by_exact_name": stats["exact"], "by_national_id": stats["id"],
                          "by_name_inside_name": stats["contains"], "by_key_words": stats["keys"], "not_found_in_corpus": stats["none"],
                          "not_found_examples": unresolved, "key_word_examples": samples}

    # ------------------------------------------------------------ main
    def run(self):
        sig, rule, tf, c = self.sig, self.rule, self.tf, self.con
        self.load_events()
        ev = self.events
        if not ev:
            raise SystemExit("no usable events")
        steps = self.steps()
        bal = next(s for s in steps if s["label"] == "balanced")
        join = rule["join"]
        self.log("events", len(ev), "join", join)
        self.resolve_orgs()
        self.log("orgs", self.org_stats.get("resolved"), "/", self.org_stats.get("organisations"))

        # event tables
        tmp = os.path.join(HERE, "tmp", "_ev_%s_%d.jsonl" % (sig["id"], os.getpid()))
        os.makedirs(os.path.dirname(tmp), exist_ok=True)
        with open(tmp, "w") as f:
            for e in ev:
                f.write(json.dumps({"eid": e["eid"], "date": str(e["date"]), "anchor": str(e["anchor"]), "country": e["country"], "id": e["id"], "value": e["value"],
                                    "conf": e["conf"], "source": e["source"], "cpv": e["cpv"], "rx": e["rx"], "src_tid": e["src_tid"], "proc": e["proc"], "url": e["url"]}) + "\n")
        c.execute(f"""create temp table ev as select * from read_json('{tmp}', format='newline_delimited', columns={{eid:'INTEGER',date:'DATE',anchor:'DATE',country:'VARCHAR',id:'VARCHAR',
            value:'DOUBLE',conf:'DOUBLE',source:'VARCHAR',cpv:'VARCHAR',rx:'VARCHAR',src_tid:'VARCHAR',proc:'VARCHAR',url:'VARCHAR'}})""")
        with open(tmp, "w") as f:
            for e in ev:
                for g in e["gids"]:
                    f.write('{"eid":%d,"gid":%d}\n' % (e["eid"], g))
        c.execute(f"create temp table ev_org as select * from read_json('{tmp}', format='newline_delimited', columns={{eid:'INTEGER',gid:'INTEGER'}})")
        os.remove(tmp)
        # the procedure of a signal that is itself a notice in the corpus
        c.execute("""create temp table ev2 as select e.*, coalesce(e.proc, s.procedure_id) sproc from ev e left join
                     (select tid, any_value(procedure_id) procedure_id from calls where tid in (select src_tid from ev where src_tid is not null) group by 1) s on s.tid = e.src_tid""")

        # candidate tenders: the rule's tender filter
        ev_countries = sorted({e["country"] for e in ev if e["country"]})
        scope = dict({"countries": ev_countries, "buyers": "signal_orgs"}, **(rule.get("scope") or {}))
        scope["countries"] = [A2.get(x.upper(), x.upper()) for x in scope["countries"]]
        countries = sorted(set(ev_countries) | set(scope["countries"]))
        kinds = ",".join(sqlstr(k) for k in tf["kinds"])
        w = [f"kind in ({kinds})", "country in (%s)" % ",".join(sqlstr(x) for x in countries)]
        if tf["cpv_prefixes"]:
            w.append("regexp_matches(array_to_string(cpvs,' '), '(^| )(%s)')" % "|".join(re.escape(str(p)) for p in tf["cpv_prefixes"]))
        if tf["text_regex"]:
            w.append("regexp_matches(coalesce(title,'')||' '||coalesce(lots,'')||' '||coalesce(descr,''), %s, 'i')" % sqlstr(tf["text_regex"]))
        if tf["min_value_eur"]:
            w.append("value_eur >= %f" % tf["min_value_eur"])
        txt = "coalesce(title,'')||' '||coalesce(lots,'')||' '||coalesce(descr,'')" if tf.get("event_regex_field") else "''"
        c.execute(f"""create temp table cand as select k, tid, date, country, procedure_id, title, url, value_eur, in_viran, cpvs, source,
                      {txt} txt from calls where {' and '.join(w)}""")
        n_cand = c.execute("select count(*) from cand").fetchone()[0]
        self.log("candidate tenders", n_cand)
        ncpv = tf.get("same_cpv_digits")
        if ncpv:
            c.execute(f"create temp table cand_cpv as select distinct k, left(x, {int(ncpv)}) p from (select k, unnest(cpvs) x from cand)")

        los = sorted({s["lo"] for s in steps})
        lo_min, hi_max = min(s["lo"] for s in steps), max(s["hi"] for s in steps)
        wins = sorted({(s["lo"], s["hi"], s["tmin"]) for s in steps})

        def wc(lo, hi, tm, d="dta", v="tv"):
            return f"{d} > {lo} and {d} <= {hi}" + (f" and {v} >= {tm}" if tm else "")

        use_rx = bool(tf.get("event_regex_field")) and any(e["rx"] for e in ev)

        def cond(e="e", cc="c"):
            return " and (e.rx is null or m.k is not null)" if use_rx else ""

        cpv_join = f" join cand_cpv cp on cp.k = c.k and cp.p = left(e.cpv, {int(ncpv)})" if ncpv else ""
        c.execute("create temp table rxm(rx varchar, k integer)")
        c.execute("create temp table rx_seen(rx varchar, k integer)")

        def add_rxm(orgtable):
            """Per-signal object words: test each distinct (pattern, tender) pair once, with the pattern as a constant."""
            if not use_rx:
                return
            c.execute(f"""create or replace temp table rx_need as select distinct e.rx, c.k from ev2 e join {orgtable} o using (eid) join call_buyers b on b.gid = o.gid
                          join cand c on c.k = b.k where e.rx is not null except select rx, k from rx_seen""")
            c.execute("create or replace temp table rx_pair as select n.rx, n.k, c.txt from rx_need n join cand c using (k)")
            rxs = [r[0] for r in c.execute("select distinct rx from rx_need order by 1").fetchall()]
            done = False
            if len(rxs) > 200:
                try:
                    c.execute("insert into rxm select rx, k from rx_pair where regexp_matches(txt, rx, 'i')")
                    done = True
                except Exception:
                    c.execute("delete from rxm where (rx, k) in (select rx, k from rx_pair)")
            if not done:
                for rx in rxs:
                    try:
                        c.execute("insert into rxm select rx, k from rx_pair where rx = ? and regexp_matches(txt, %s, 'i')" % sqlstr(rx), [rx])
                    except Exception as ex:
                        self.warn.append("pattern skipped (%s): %s" % (str(ex)[:60], rx[:60]))
            c.execute("insert into rx_seen select * from rx_need")

        if use_rx:
            cpv_join += " left join rxm m on m.rx = e.rx and m.k = c.k"
            add_rxm("ev_org")
        notself = " and (e.src_tid is null or c.tid <> e.src_tid) and (e.url is null or e.url = '' or c.url is null or c.url <> e.url)"
        # baselines and the look-back window leave out the signal's own notice and its own procedure, exactly as the hit test does
        notown = notself + " and (e.sproc is null or c.procedure_id is null or c.procedure_id <> e.sproc)"

        # ---- links
        if join == "identifier":
            c.execute(f"""create temp table link_all as select e.eid, c.k, c.kind, c.date tdate, c.procedure_id, c.tid, c.value_eur tv,
                          (c.kind in ({kinds})) is_call from ev2 e join tokens t on t.tok = e.id join calls c on c.k = t.k
                          where e.id is not null {notself.replace('c.url', 'c.url')}""")
            c.execute("""create temp table link as select l.eid, l.k, l.tdate, l.tv, datediff('day', e.anchor, l.tdate) dta, datediff('day', e.date, l.tdate) lead,
                         (e.sproc is not null and l.procedure_id = e.sproc) samep from link_all l join ev2 e using (eid) where l.is_call""")
        else:
            c.execute(f"""create temp table link as select distinct e.eid, c.k, c.date tdate, c.value_eur tv, datediff('day', e.anchor, c.date) dta, datediff('day', e.date, c.date) lead,
                          (e.sproc is not null and c.procedure_id = e.sproc) samep
                          from ev2 e join ev_org o using (eid) join call_buyers b on b.gid = o.gid join cand c on c.k = b.k {cpv_join}
                          where c.date > e.anchor + {lo_min} and c.date <= e.anchor + {hi_max} {notself} {cond()}""")
        n_link = c.execute("select count(*) from link").fetchone()[0]
        self.log("links", n_link)

        # per event, per window: first tender strictly after the signal, not the same procedure
        cols = []
        for i, (lo, hi, tm) in enumerate(wins):
            f = f"filter (where lead > 0 and not samep and {wc(lo, hi, tm)})"
            cols.append(f"min(lead) {f} l{i}, arg_min(k, lead) {f} k{i}")
        res = c.execute(f"""select eid, {', '.join(cols)}, count(*) filter (where lead <= 0) n_notbefore, count(*) filter (where samep and lead > 0) n_samep,
                            min(lead) any_lead, count(*) n_any from link group by eid""").fetchall()
        per = {r[0]: r for r in res}
        widx = {wn: i for i, wn in enumerate(wins)}

        def first(eid, st):
            r = per.get(eid)
            if not r:
                return None, None
            i = widx[(st["lo"], st["hi"], st["tmin"])]
            return r[1 + 2 * i], r[2 + 2 * i]

        # ---- which signals can be scored
        complete = bool(sig.get("events_complete", True))
        corpus_complete = self.extra["complete"] if self.extra else True
        c0, c1 = self.c0, self.c1
        if self.extra and self.extra["added"] and self.extra["to"]:
            if self.extra["complete"]:      # a complete register defines its own period
                c0, c1 = D(self.extra["from"]), D(self.extra["to"])
            else:                           # matched tenders only: no period of its own
                c0, c1 = min(c0, D(self.extra["from"])), max(c1, D(self.extra["to"]))

        def scoreable(e, st):
            return bool(e["url"]) and e["date"] >= c0 and e["anchor"] + dt.timedelta(days=st["hi"]) <= c1 and (join == "identifier" and e["id"] or join == "org" and e["gids"])

        # ---- baselines (organisation level; needs resolved organisations and a complete tender list)
        R = draws(len(ev))
        span_lo = c0 - dt.timedelta(days=min(0, lo_min))
        span_hi = c1 - dt.timedelta(days=min(s["hi"] for s in steps))
        span = (span_hi - span_lo).days
        base = {}      # eid -> {window index: rate over random days}
        ctl = {}       # eid -> {window index: rate over matched organisations}
        mirror = {}    # eid -> bool: a matching tender in the same length of time just before the signal
        orglift_sig = {}
        n_ctl_orgs = 0
        have_orgs = any(e["gids"] for e in ev)
        if have_orgs and corpus_complete and span > 30:
            seed = SEED + "|" + sig["id"]
            c.execute(f"""create temp table pl as select e.eid, r, (date '{span_lo}' + cast((('0x'||substr(md5('{seed}|'||e.eid||'|'||r),1,8))::bigint % {span}) as integer)) a,
                          cast(datediff('day', e.date, e.anchor) as integer) off, e.anchor anc from ev2 e, range({R}) t(r) where e.eid in (select eid from ev_org)""")
            pcols = ", ".join(f"bool_or({wc(lo, hi, tm)}) h{i}" for i, (lo, hi, tm) in enumerate(wins))
            # a random day counts only if its window lies wholly outside the signal's own window: an overlapping window would count the very tender the signal predicts
            acols = ", ".join(f"avg(case when p.a + {hi} <= date '{c1}' and p.a + {lo} >= date '{c0}' and abs(datediff('day', p.anc, p.a)) >= {hi - lo} then coalesce(x.h{i}, false)::int end) b{i}" for i, (lo, hi, tm) in enumerate(wins))
            q = f"""with j as (select p.eid, p.r, datediff('day', p.a, c.date) dta, c.value_eur tv from pl p join ev2 e using (eid) join ev_org o using (eid) join call_buyers b on b.gid = o.gid
                      join cand c on c.k = b.k {cpv_join}
                      where c.date > p.a + {lo_min} and c.date <= p.a + {hi_max} and c.date > p.a - p.off {notown} {cond()}),
                    x as (select eid, r, {pcols} from j group by 1,2)
                    select p.eid, {acols} from pl p left join x using (eid, r) group by 1"""
            for r in c.execute(q).fetchall():
                base[r[0]] = r[1:]
            self.log("random-day baseline done, draws per signal", R)
            # organisation-level outcome at the true date (for identifier joins this differs from the exact link)
            if join == "identifier":
                q = f"""select e.eid, {', '.join("bool_or(" + wc(lo, hi, tm, "datediff('day', e.anchor, c.date)", "c.value_eur") + ")" for (lo, hi, tm) in wins)}
                        from ev2 e join ev_org o using (eid) join call_buyers b on b.gid = o.gid join cand c on c.k = b.k {cpv_join}
                        where c.date > e.date and c.date > e.anchor + {lo_min} and c.date <= e.anchor + {hi_max} {notown} {cond()} group by 1"""
                for r in c.execute(q).fetchall():
                    orglift_sig[r[0]] = r[1:]
            # mirror window before the signal
            L = bal["hi"] - bal["lo"]
            q = f"""select distinct e.eid from ev2 e join ev_org o using (eid) join call_buyers b on b.gid = o.gid join cand c on c.k = b.k {cpv_join}
                    where c.date < e.date and c.date >= e.date - {L} {notown} {cond()}"""
            hit_m = {r[0] for r in c.execute(q).fetchall()}
            for e in ev:
                if e["gids"] and e["date"] - dt.timedelta(days=L) >= c0:
                    mirror[e["eid"]] = e["eid"] in hit_m
            # matched organisations without the signal: same country, same kind of body where we can tell, nearest in how often they publish such tenders
            act = dict(c.execute("select b.gid, count(*) from cand c join call_buyers b using (k) group by 1").fetchall())
            sig_gids = {g for e in ev for g in e["gids"]}
            pools = {}
            for cc, b in self.buyer_rows.items():
                for gid, (nn, name, nc, typ, ws) in b["rows"].items():
                    if gid in sig_gids:
                        continue
                    a = act.get(gid, 0)
                    if a > 0:
                        pools.setdefault((cc, typ), []).append((a, gid))
                        pools.setdefault((cc, "*"), []).append((a, gid))
            for v in pools.values():
                v.sort()
            import bisect
            pairs, memo = [], {}
            for e in ev:
                if not e["gids"]:
                    continue
                key = (e["country"], tuple(sorted(e["gids"])))
                if key not in memo:
                    a = sum(act.get(g, 0) for g in e["gids"])
                    typ = org_type(norm(e["org"]))
                    pool = pools.get((e["country"], typ)) if typ and len(pools.get((e["country"], typ), ())) >= CONTROLS * 4 else pools.get((e["country"], "*"))
                    chosen = []
                    if pool:
                        i = bisect.bisect_left(pool, (max(a, 1), 0))
                        lo_i, hi_i = i - 1, i
                        while len(chosen) < CONTROLS and (lo_i >= 0 or hi_i < len(pool)):
                            dl = abs(math.log(pool[lo_i][0]) - math.log(max(a, 1))) if lo_i >= 0 else 1e9
                            dh = abs(math.log(pool[hi_i][0]) - math.log(max(a, 1))) if hi_i < len(pool) else 1e9
                            if dl <= dh:
                                chosen.append(pool[lo_i][1]); lo_i -= 1
                            else:
                                chosen.append(pool[hi_i][1]); hi_i += 1
                    memo[key] = chosen
                for g in memo[key]:
                    pairs.append((e["eid"], g))
            n_ctl_orgs = len({g for _, g in pairs})
            if pairs:
                tmp2 = os.path.join(HERE, "tmp", "_ct_%s_%d.csv" % (sig["id"], os.getpid()))
                with open(tmp2, "w") as f:
                    f.write("eid,gid\n" + "\n".join("%d,%d" % p for p in pairs) + "\n")
                c.execute(f"create temp table ctl as select * from read_csv('{tmp2}', header=true, columns={{'eid':'INTEGER','gid':'INTEGER'}})")
                os.remove(tmp2)
                add_rxm("ctl")
                ccols = ", ".join("bool_or(" + wc(lo, hi, tm, "datediff('day', e.anchor, c.date)", "c.value_eur") + f") h{i}" for i, (lo, hi, tm) in enumerate(wins))
                q = f"""with x as (select o.eid, o.gid, {ccols} from ctl o join ev2 e using (eid) join call_buyers b on b.gid = o.gid join cand c on c.k = b.k {cpv_join}
                          where c.date > e.date and c.date > e.anchor + {lo_min} and c.date <= e.anchor + {hi_max} {cond()} group by 1,2)
                        select o.eid, {', '.join(f'avg(coalesce(x.h{i}, false)::int)' for i in range(len(wins)))} from ctl o left join x using (eid, gid) group by 1"""
                for r in c.execute(q).fetchall():
                    ctl[r[0]] = r[1:]
            self.log("matched-organisation baseline done, control organisations", n_ctl_orgs)

        # ---- recall: real tenders in scope, and how many a signal was ahead of
        p_start = min(e["date"] for e in ev)
        sc_where = "c.country in (%s) and c.date > date '%s' and c.date <= date '%s'" % (",".join(sqlstr(x) for x in scope["countries"]) or "''", p_start, c1)
        if scope["buyers"] == "signal_orgs" and have_orgs:
            c.execute(f"create temp table scope_t as select distinct c.k from cand c join call_buyers b using (k) where b.gid in (select gid from ev_org) and {sc_where}")
        else:
            scope["buyers"] = "all"
            c.execute(f"create temp table scope_t as select c.k from cand c where {sc_where}")
        tms = sorted({tm for (_, _, tm) in wins})
        sc_row = c.execute("select count(*) filter (where in_viran), %s from scope_t join cand using (k)" % ", ".join("count(*)" + (f" filter (where value_eur >= {tm})" if tm else "") for tm in tms)).fetchone()
        n_scope_v, scope_n = sc_row[0], dict(zip(tms, sc_row[1:]))
        n_scope = scope_n[bal["tmin"]]
        rc = []
        for i, (lo, hi, tm) in enumerate(wins):
            rc.append(f"bool_or(l.lead > 0 and not l.samep and {wc(lo, hi, tm, 'l.dta', 'l.tv')}) w{i}")
        inb = f"l.lead > 0 and not l.samep and {wc(bal['lo'], bal['hi'], bal['tmin'], 'l.dta', 'l.tv')}"
        rrows = c.execute(f"""select s.k, {', '.join(rc)}, max(e.value) filter (where {inb}) mv, max(e.conf) filter (where {inb}) mc,
                              list(distinct e.source) filter (where {inb}) srcs, max(coalesce(e.value, 0)) filter (where {inb}) mv0, any_value(cd.in_viran) inv
                              from scope_t s join cand cd using (k) join link l using (k) join ev2 e using (eid) group by 1""").fetchall()
        nW = len(wins)

        def recall(st):
            i = widx[(st["lo"], st["hi"], st["tmin"])]
            k = kv = 0
            for r in rrows:
                ok = bool(r[1 + i])
                if ok and st["minv"]:
                    ok = r[1 + nW] is not None and r[1 + nW] >= st["minv"]
                if ok and st["conf"]:
                    ok = r[2 + nW] is not None and r[2 + nW] >= st["conf"]
                if ok and st["sources"] is not None:
                    ok = any(s in st["sources"] for s in (r[3 + nW] or []))
                if ok:
                    k += 1
                    kv += 1 if r[5 + nW] else 0
            return k, kv

        # ---- score each step
        def score(st, subset=None):
            i = widx[(st["lo"], st["hi"], st["tmin"])]
            es = [e for e in (subset if subset is not None else ev) if self.passes(e, st) and scoreable(e, st)]
            n = len(es)
            hits, leads, b_n, b_sum, c_n, c_sum, o_n, o_sum, m_sum = 0, [], 0, 0.0, 0, 0.0, 0, 0, 0
            for e in es:
                l, k = first(e["eid"], st)
                if l is not None:
                    hits += 1
                    leads.append(l)
                b = base.get(e["eid"])
                if b is not None and b[i] is not None:
                    b_n += 1
                    b_sum += b[i]
                    if join == "identifier":
                        o_n += 1
                        o_sum += 1 if (orglift_sig.get(e["eid"]) or [False] * len(wins))[i] else 0
                    else:
                        o_n += 1
                        o_sum += 1 if l is not None else 0
                cv = ctl.get(e["eid"])
                if cv is not None and cv[i] is not None:      # matched organisations do not depend on the random days
                    c_n += 1
                    c_sum += cv[i]
                    m_sum += (1 if (orglift_sig.get(e["eid"]) or [False] * len(wins))[i] else 0) if join == "identifier" else (1 if l is not None else 0)
            out = {"label": st["label"], "value": st["value"], "window_days": [st["lo"], st["hi"]], "predictions": n, "came_true": hits,
                   "hit_rate": round(hits / n, 4) if n else None, "hit_ci": [round(x, 4) if x is not None else None for x in wilson(hits, n)],
                   "median_lead_days": quantile(leads, 0.5)}
            # organisation-level rates on the same signals, for the like-for-like lift
            sig_org = o_sum / o_n if o_n else None
            out["org_level"] = {"n": o_n, "signal_rate": round(sig_org, 4) if sig_org is not None else None,
                                "random_day_rate": round(b_sum / b_n, 4) if b_n else None,
                                "matched_org_rate": round(c_sum / c_n, 4) if c_n else None}
            out["lift_random_days"] = lift_ci(sig_org, o_n, b_sum / b_n, b_n) if b_n and sig_org is not None else None
            out["lift_matched_orgs"] = lift_ci(m_sum / c_n, c_n, c_sum / c_n, c_n) if c_n else None
            k, kv = recall(st)
            ns = scope_n[st["tmin"]]
            out["tenders_in_scope"] = ns
            out["tenders_caught"] = k
            out["share_of_tenders_caught"] = round(k / ns, 4) if ns else None
            out["_leads"] = leads
            return out

        scored = [score(s) for s in steps]
        head = next(x for x in scored if x["label"] == "balanced")
        es_bal = [e for e in ev if self.passes(e, bal) and scoreable(e, bal)]

        # ---- lead times (balanced)
        leads = head.pop("_leads")
        for x in scored:
            x.pop("_leads", None)
        bins = [(0, 7), (8, 30), (31, 90), (91, 180), (181, 365), (366, 730), (731, 100000)]
        lead = {"n": len(leads), "p10": quantile(leads, .1), "p25": quantile(leads, .25), "median": quantile(leads, .5), "p75": quantile(leads, .75), "p90": quantile(leads, .9),
                "share_30_days_or_more": round(sum(1 for x in leads if x >= 30) / len(leads), 3) if leads else None,
                "share_90_days_or_more": round(sum(1 for x in leads if x >= 90) / len(leads), 3) if leads else None,
                "histogram": [{"from": a, "to": b if b < 100000 else None, "n": sum(1 for x in leads if a <= x <= b)} for a, b in bins]}
        # pairs-only files: leads of every link we can see
        if not complete:
            al = [r[-2] for r in res if r[-2] is not None and r[-2] > 0]
            lead["all_links_median"] = quantile(al, .5)

        # ---- leakage
        linked = [r for r in res]
        n_linked = len(linked)
        n_notbefore = sum(1 for r in linked if r[-4] > 0 and all(r[1 + 2 * i] is None for i in range(len(wins))))
        n_notbefore_any = sum(1 for r in linked if r[-4] > 0)
        n_samep = sum(1 for r in linked if r[-3] > 0)
        week = sum(1 for x in leads if x < 7)
        nohit = lambda r: all(r[1 + 2 * i] is None for i in range(len(wins)))
        if join == "identifier":   # the code is in a tender on or before the signal date, or only in the signal's own procedure
            leak_events = sum(1 for r in linked if (r[-4] > 0 or r[-3] > 0) and nohit(r))
        else:                      # an organisation's earlier tenders are not leakage; only the signal's own procedure is
            leak_events = sum(1 for r in linked if r[-3] > 0 and nohit(r))
        leak = {"signals_with_any_linked_tender": n_linked,
                "tender_on_or_before_signal_only": n_notbefore, "tender_on_or_before_signal_any": n_notbefore_any,
                "same_procedure_as_signal": n_samep,
                "share_not_ahead": round(leak_events / n_linked, 3) if n_linked else None,
                "hits_within_7_days": week, "share_hits_within_7_days": round(week / len(leads), 3) if leads else None,
                "signals_dated_by_archive_or_estimate": sum(1 for e in ev if e["basis"] != "published"),
                "signals_without_source_link": sum(1 for e in ev if not e["url"]),
                "signal_is_a_tender_portal_notice": sum(1 for e in ev if e["src_tid"])}
        if join == "identifier":
            r = c.execute("""select count(distinct l.eid) filter (where l.tdate <= e.date), count(distinct l.eid) filter (where not l.is_call),
                             count(distinct l.eid), count(distinct l.eid) filter (where l.is_call and l.tdate <= e.date), count(distinct l.eid) filter (where l.is_call)
                             from link_all l join ev2 e using (eid)""").fetchone()
            only_noncall = c.execute("select count(*) from (select eid from link_all group by 1 having not bool_or(is_call))").fetchone()[0]
            leak.update({"identifier_seen_in_any_notice": r[2], "identifier_in_a_notice_on_or_before_signal": r[0], "identifier_only_in_awards_or_prior_notices": only_noncall,
                         "identifier_seen_in_a_call": r[4], "identifier_in_a_call_on_or_before_signal": r[3]})
        mir_n = sum(1 for e in es_bal if e["eid"] in mirror)
        mir_k = sum(1 for e in es_bal if mirror.get(e["eid"]))
        leak["same_window_before_signal"] = {"n": mir_n, "with_matching_tender": mir_k, "rate": round(mir_k / mir_n, 4) if mir_n else None}

        # ---- out of time
        ds = sorted(e["date"] for e in es_bal)
        # the cut is the file's cut_date; if that leaves too few signals on one side, the date below which 70% of signals fall;
        # if that fails too, the latest signal date that leaves OOT_MIN_N on both sides. It depends on signal dates only, never on outcomes.
        def sides(x):
            return sum(1 for d in ds if d <= x) >= OOT_MIN_N and sum(1 for d in ds if d > x) >= OOT_MIN_N
        cuts = ([D(rule["cut_date"])] if rule.get("cut_date") else []) + ([ds[int(0.7 * (len(ds) - 1))]] if ds else [])
        cut = next((x for x in cuts if sides(x)), None) or next((x for x in sorted(set(ds), reverse=True) if sides(x)), None) or (cuts[0] if cuts else None)
        oot = {"cut_date": str(cut) if cut else None}
        if cut:
            before = score(bal, [e for e in ev if e["date"] <= cut])
            after = score(bal, [e for e in ev if e["date"] > cut])
            for nm, x in (("before", before), ("after", after)):
                x.pop("_leads", None)
                oot[nm] = {k: x[k] for k in ("predictions", "came_true", "hit_rate", "hit_ci", "median_lead_days", "lift_random_days")}
            ok = None
            if after["predictions"] >= OOT_MIN_N and before["predictions"] >= OOT_MIN_N and before["hit_rate"]:
                ok = after["hit_rate"] >= OOT_MIN_RATIO * before["hit_rate"]
                if ok and join == "org" and after["lift_random_days"]:
                    ok = after["lift_random_days"]["lift"] > 1.0
            oot["holds"] = ok
            oot["note"] = "The rule and its knob are read from the file and never fitted. Signals up to the cut date give the stated confidence; signals after it are scored on their own."

        # ---- examples
        ex = []
        hit_e = [(first(e["eid"], bal), e) for e in es_bal]
        hit_e = sorted([(l, k, e) for (l, k), e in hit_e if l is not None], key=lambda x: (x[0], x[2]["eid"]))
        picks = []
        if hit_e:
            for q in (0.5, 0.25, 0.75, 0.1, 0.9):
                x = hit_e[int(q * (len(hit_e) - 1))]
                if x not in picks:
                    picks.append(x)
            for x in hit_e:
                if len(picks) >= 5:
                    break
                if x not in picks:
                    picks.append(x)
        if picks:
            ks = ",".join(str(k) for _, k, _ in picks)
            info = {r[0]: r for r in c.execute(f"select k, tid, date, title, url, buyer_name, in_viran, kind from calls where k in ({ks})").fetchall()}
            for l, k, e in sorted(picks, key=lambda x: x[2]["date"]):
                t = info[k]
                by = e["anchor"] + dt.timedelta(days=bal["hi"])
                ex.append({"saw": {"date": str(e["date"]), "organisation": e["org"], "what": e["text"], "identifier": e["id"], "url": e["url"]},
                           "predicted": "%s Window closes %s." % (rule["sentence"].rstrip(".") + ".", by),
                           "happened": {"date": str(t[2]), "days_after_signal": l, "tender": t[3], "buyer": t[5], "notice": t[1], "url": t[4], "in_viran_dataset": bool(t[6])},
                           "link": "exact identifier quoted in the tender" if join == "identifier" else "same organisation and the rule's tender filter"})
        miss_e = [e for e in es_bal if first(e["eid"], bal)[0] is None]
        ex_miss = [{"date": str(e["date"]), "organisation": e["org"], "what": e["text"], "identifier": e["id"], "url": e["url"],
                    "happened": "no matching tender in the corpus by %s" % (e["anchor"] + dt.timedelta(days=bal["hi"]))}
                   for e in (miss_e[:: max(1, len(miss_e) // 3)][:3] if miss_e else [])]
        caught_k = {r[0] for r in rrows if r[1 + widx[(bal["lo"], bal["hi"], bal["tmin"])]]}
        mt = c.execute("select c.tid, c.date, c.title, c.url, c.k from scope_t s join cand c using (k) order by c.date desc, c.k limit 400").fetchall()
        ex_missed_t = [{"date": str(r[1]), "tender": r[2], "notice": r[0], "url": r[3]} for r in mt if r[4] not in caught_k][:3]

        # ---- verdict
        n, hr = head["predictions"], head["hit_rate"]
        lr, lm = head["lift_random_days"], head["lift_matched_orgs"]
        checks, why = [], []

        def chk(name, ok, text):
            checks.append({"check": name, "ok": ok, "detail": text})

        chk("complete signal list", complete, "every signal the source issued, hits and non-hits" if complete else "only signals already matched to a tender: no hit rate can be computed")
        chk("complete tender list", corpus_complete, "tender corpus covers the whole period" if corpus_complete else "only matched tenders exist for this source: no baseline")
        chk("enough signals", n >= MIN_N, "%d scoreable signals (need %d)" % (n, MIN_N))
        chk("hit rate", bool(complete and hr is not None and head["hit_ci"][0] >= MIN_HIT_LO), ("%s, 95%% interval %s to %s (lower end must reach %d%%)" % (pc(hr), pc(head["hit_ci"][0]), pc(head["hit_ci"][1]), MIN_HIT_LO * 100)) + ("" if complete else "; not a hit rate, the list holds only signals someone already matched"))
        if join == "org":
            chk("beats the same organisations on random days", bool(lr and lr["lift"] >= MIN_LIFT and lr["lo"] >= MIN_LIFT_LO), lift_txt(lr, head["org_level"]["random_day_rate"]))
            chk("beats matched organisations without the signal", bool(lm and lm["lift"] >= MIN_LIFT and lm["lo"] >= MIN_LIFT_LO), lift_txt(lm, head["org_level"]["matched_org_rate"]))
        else:
            pre = leak.get("identifier_in_a_call_on_or_before_signal", 0)
            tot = leak.get("identifier_seen_in_a_call", 0)
            chk("the code is not in tenders before the signal", bool(tot and pre / tot <= MAX_LEAK), "%d of %d codes that appear in a tender call were already in one on or before the signal date (limit %d%%). For reference, organisation level: %s" % (pre, tot, MAX_LEAK * 100, lift_txt(lr, head["org_level"]["random_day_rate"])))
        est_share = self.n_estimated / max(1, len(sig["events"]))
        chk("signal dates are public dates", bool(est_share <= MAX_LEAK or self.date_late is not None),
            "every date is the day the signal was public" if not self.n_estimated else
            ("%d of %d dates are estimates; scored %d days later, the latest day they can have become public" % (self.n_estimated, len(sig["events"]), int(self.date_late)) if self.date_late is not None else
             "%d of %d dates are estimates and the file does not say how late the real public day can be (limit %d%%)" % (self.n_estimated, len(sig["events"]), MAX_LEAK * 100)))
        chk("signal really ahead of the tender", bool(n_linked and leak["share_not_ahead"] is not None and leak["share_not_ahead"] <= MAX_LEAK),
            "%s of linked signals have their only tender on or before the signal or in the same procedure (limit %d%%)" % (pc(leak["share_not_ahead"]), MAX_LEAK * 100))
        chk("lead time", bool(lead["median"] is not None and lead["median"] >= MIN_MEDIAN_LEAD), "median %s days (need %d)" % (lead["median"], MIN_MEDIAN_LEAD))
        chk("holds after the cut date", bool(oot.get("holds")), oot_txt(oot))

        dead = []
        if complete and corpus_complete and join == "org" and n >= DEAD_MIN_N and lr and lr["hi"] < DEAD_LIFT_HI and lr["lo"] <= 1.0:
            dead.append("no better than the same organisations on a random day: lift %.2f, interval %.2f to %.2f, a lift of %.1f is ruled out" % (lr["lift"], lr["lo"], lr["hi"], DEAD_LIFT_HI))
        b0 = head["org_level"]["random_day_rate"]
        if corpus_complete and join == "org" and n >= DEAD_MIN_N and head["org_level"]["n"] >= DEAD_MIN_N and b0 is not None and b0 >= DEAD_BASE and lr and lr["lift"] < MIN_LIFT:
            dead.append("these organisations publish such a tender anyway: %s of random days are followed by one inside the window, so the best possible lift is %.2f and the measured one is %.2f" % (pc(b0), 1 / b0, lr["lift"]))
        if complete and corpus_complete and join == "org" and n >= 50 and head["hit_ci"][1] is not None and head["hit_ci"][1] < DEAD_HIT_HI:
            dead.append("almost never followed by a tender: %s of %d, interval tops out at %s" % (pc(hr), n, pc(head["hit_ci"][1])))
        if n >= DEAD_MIN_N and n_linked >= 10 and leak["share_not_ahead"] is not None and leak["share_not_ahead"] > DEAD_LEAK:
            dead.append("not ahead of the tender: %s of linked signals have the tender on or before the signal or in the same procedure" % pc(leak["share_not_ahead"]))
        if lead["n"] == 0 and n >= DEAD_MIN_N and n_linked >= 10 and complete:
            dead.append("no linked tender falls after the signal inside the window")
        if dead:
            verdict, why = "DEAD", dead
        elif all(x["ok"] for x in checks):
            verdict, why = "PROVEN", ["passes every fixed threshold"]
        else:
            verdict, why = "PARTIAL", ["fails: " + x["check"] + " (" + x["detail"] + ")" for x in checks if not x["ok"]]

        # ---- what to tune
        nm = self.knob["name"]
        tune = {"knob": nm, "label": self.knob.get("label") or nm,
                "fewer_false_alarms": {"window_days": "shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed",
                                       "min_value": "raise the minimum value: keep only large signals",
                                       "min_tender_value": "raise the smallest tender that counts: predict only large tenders",
                                       "confidence": "raise the confidence threshold: keep only the signals the source or the extraction is sure about",
                                       "source": "keep only the strictest source"}[nm],
                "fewer_misses": {"window_days": "widen the window: wait longer for the tender",
                                 "min_value": "lower the minimum value: let smaller signals through",
                                 "min_tender_value": "lower the smallest tender that counts: small purchases count as hits too",
                                 "confidence": "lower the confidence threshold",
                                 "source": "add the looser sources"}[nm]}

        card = {
            "id": sig["id"], "title": sig.get("title") or sig["id"], "idea": sig.get("idea"), "demand": sig.get("demand"), "family": sig.get("family"),
            "source": sig.get("source"), "rule": rule["sentence"], "join": join, "anchor": self.anchor_f, "window_days": [bal["lo"], bal["hi"]],
            "tender_filter": tf, "verdict": verdict, "why": why, "checks": checks,
            "signals": {"in_file": len(sig["events"]), "usable": len(ev), "bad_dates": self.bad_dates, "scoreable": n, "complete_list": complete,
                        "dates_estimated": self.n_estimated, "estimated_dates_scored_days_later": self.date_late,
                        "note": sig.get("events_note"), "first": str(min(e["date"] for e in ev)), "last": str(max(e["date"] for e in ev)),
                        "not_scoreable_reason": "window not yet closed, signal before the corpus starts, no source link, or organisation not found"},
            "hit_rate": {"came_true": head["came_true"], "of": n, "rate": hr, "ci95": head["hit_ci"]},
            "baseline": {"definition": "organisation level: did the same organisation publish a tender passing the rule's filter inside the window? Random days whose window would overlap the signal's own window are left out.",
                         "signals_compared": head["org_level"]["n"], "after_signal": head["org_level"]["signal_rate"],
                         "same_orgs_random_days": head["org_level"]["random_day_rate"], "random_draws_per_signal": R if base else 0,
                         "matched_orgs_same_days": head["org_level"]["matched_org_rate"], "matched_orgs_used": n_ctl_orgs,
                         "same_orgs_window_before": leak["same_window_before_signal"]["rate"],
                         "lift_vs_random_days": lr, "lift_vs_matched_orgs": lm},
            "lead_days": lead,
            "coverage": {"scope": scope, "period": [str(p_start), str(c1)], "tenders_in_scope": n_scope, "caught": head["tenders_caught"],
                         "missed": n_scope - head["tenders_caught"], "share_caught": head["share_of_tenders_caught"],
                         "in_viran_dataset": {"tenders_in_scope": n_scope_v, "caught": recall(bal)[1]}},
            "tuning": {"what_to_turn": tune, "table": [x for x in scored if x["label"]], "curve": scored},
            "out_of_time": oot, "leakage": leak, "organisations": self.org_stats,
            "examples": ex, "example_signals_without_tender": ex_miss, "example_tenders_without_signal": ex_missed_t,
            "corpus": {"notices": self.meta["notices"], "calls": self.meta["competition_notices"], "from": str(c0), "to": str(c1), "extra": self.extra,
                       "candidate_tenders_for_this_rule": n_cand},
            "claimed": sig.get("claimed"), "warnings": self.warn,
            "thresholds": {"MIN_N": MIN_N, "MIN_HIT_LO": MIN_HIT_LO, "MIN_LIFT": MIN_LIFT, "MIN_LIFT_LO": MIN_LIFT_LO, "MAX_LEAK": MAX_LEAK, "MIN_MEDIAN_LEAD": MIN_MEDIAN_LEAD,
                           "OOT_MIN_N": OOT_MIN_N, "OOT_MIN_RATIO": OOT_MIN_RATIO, "DEAD_MIN_N": DEAD_MIN_N, "DEAD_LIFT_HI": DEAD_LIFT_HI, "DEAD_HIT_HI": DEAD_HIT_HI, "DEAD_LEAK": DEAD_LEAK, "DEAD_BASE": round(DEAD_BASE, 3)},
        }
        return card


def pc(x):
    return "n/a" if x is None else ("%.0f%%" % (100 * x) if x >= 0.1 or x == 0 else "%.1f%%" % (100 * x))


def lift_txt(l, b):
    if not l:
        return "no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)"
    return "lift %.2f (95%% interval %.2f to %.2f) over a baseline of %s; need %.1f with the lower end above %.1f" % (l["lift"], l["lo"], l["hi"], pc(b), MIN_LIFT, MIN_LIFT_LO)


def oot_txt(o):
    if not o.get("cut_date") or "after" not in o:
        return "no cut possible"
    a, b = o["after"], o["before"]
    s = "cut %s: before %s (%d of %d), after %s (%d of %d)" % (o["cut_date"], pc(b["hit_rate"]), b["came_true"], b["predictions"], pc(a["hit_rate"]), a["came_true"], a["predictions"])
    if o.get("holds") is None:
        s += "; fewer than %d signals on one side of the cut (one list or one date: score the next list when it is published)" % OOT_MIN_N
    return s


def to_md(c):
    L = []
    A = L.append
    hr, b, ld, cv = c["hit_rate"], c["baseline"], c["lead_days"], c["coverage"]
    A("# %s: %s" % (c["verdict"], c["title"]))
    A("")
    if c.get("idea"):
        A("**Idea.** %s" % c["idea"])
    A("**Rule.** %s" % c["rule"])
    A("**Kind of demand.** %s. **Join.** %s. **Source.** %s" % ({"new": "new demand", "retender": "re-tender", "both": "re-tender and new demand"}.get(c.get("demand"), "not stated"),
        "exact identifier" if c["join"] == "identifier" else "same organisation plus the rule", (c.get("source") or {}).get("name") or "not stated"))
    A("")
    A("**Verdict: %s.** %s" % (c["verdict"], "; ".join(c["why"])))
    A("")
    A("| | |")
    A("|---|---|")
    A("| Signals | %d in the file, %d can be scored (window closed, source link present, inside the corpus)%s |" % (c["signals"]["in_file"], c["signals"]["scoreable"], "" if c["signals"]["complete_list"] else " **matched pairs only: no hit rate**"))
    A("| A matching tender followed | %s: %d of %d (95%% interval %s to %s) |" % (pc(hr["rate"]), hr["came_true"], hr["of"], pc(hr["ci95"][0]), pc(hr["ci95"][1])))
    A("| Baseline 1: same organisations, random days away from the signal's own window | %s (organisation level; after the signal: %s; n=%d) |" % (pc(b["same_orgs_random_days"]), pc(b["after_signal"]), b["signals_compared"]))
    A("| Baseline 2: matched organisations without the signal | %s (%d control organisations) |" % (pc(b["matched_orgs_same_days"]), b["matched_orgs_used"]))
    A("| Same organisations, same length of time just before the signal | %s |" % pc(b["same_orgs_window_before"]))
    for nm, k in (("Lift over random days", "lift_vs_random_days"), ("Lift over matched organisations", "lift_vs_matched_orgs")):
        l = b[k]
        A("| %s | %s%s |" % (nm, "%.2f (95%% interval %.2f to %.2f)" % (l["lift"], l["lo"], l["hi"]) if l else "n/a", " organisation level, for reference: the hit above needs the exact code" if c["join"] == "identifier" and l else ""))
    if c["join"] == "identifier":
        lk0 = c["leakage"]
        A("| Placebo: the code in a notice on or before the signal date | %d of %d codes ever seen in a notice |" % (lk0.get("identifier_in_a_notice_on_or_before_signal", 0), lk0.get("identifier_seen_in_any_notice", 0)))
    A("| Lead time (signal to tender) | median %s days; middle half %s to %s; %s at least 30 days ahead (n=%d) |" % (ld["median"], ld["p25"], ld["p75"], pc(ld["share_30_days_or_more"]), ld["n"]))
    A("| Real tenders in scope | %d; caught %d (%s); missed %d |" % (cv["tenders_in_scope"], cv["caught"], pc(cv["share_caught"]), cv["missed"]))
    A("| Of those in Viran's dataset | %d in scope, %d caught |" % (cv["in_viran_dataset"]["tenders_in_scope"], cv["in_viran_dataset"]["caught"]))
    A("")
    t = c["tuning"]
    A("## What to tune: %s" % t["what_to_turn"]["label"])
    A("Fewer false alarms: %s. Fewer misses: %s." % (t["what_to_turn"]["fewer_false_alarms"], t["what_to_turn"]["fewer_misses"]))
    A("")
    A("| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |")
    A("|---|---|---|---|---|---|")
    for x in t["table"]:
        l = x["lift_random_days"]
        A("| %s | %s | %d | %s (%d) | %s (%d of %d) | %s |" % (x["label"], json.dumps(x["value"]), x["predictions"], pc(x["hit_rate"]), x["came_true"], pc(x["share_of_tenders_caught"]), x["tenders_caught"], x["tenders_in_scope"], "%.2f" % l["lift"] if l else "n/a"))
    A("")
    A("## Checks")
    for x in c["checks"]:
        A("- %s **%s**: %s" % ("PASS" if x["ok"] else "FAIL", x["check"], x["detail"]))
    lk = c["leakage"]
    A("")
    A("## Leakage")
    A("- Signals with any linked tender: %d. Tender on or before the signal (and none after): %d. Same procedure as the signal: %d. Share not ahead: %s." % (lk["signals_with_any_linked_tender"], lk["tender_on_or_before_signal_only"], lk["same_procedure_as_signal"], pc(lk["share_not_ahead"])))
    A("- Hits inside 7 days: %d (%s). Signals dated by an archive copy or an estimate: %d. Signals that are themselves tender-portal notices: %d." % (lk["hits_within_7_days"], pc(lk["share_hits_within_7_days"]), lk["signals_dated_by_archive_or_estimate"], lk["signal_is_a_tender_portal_notice"]))
    if "identifier_seen_in_any_notice" in lk:
        A("- Codes seen in any notice: %d; already in a notice on or before the signal date: %d; only ever in awards, direct awards or prior notices (no call): %d." % (lk["identifier_seen_in_any_notice"], lk["identifier_in_a_notice_on_or_before_signal"], lk["identifier_only_in_awards_or_prior_notices"]))
    o = c["out_of_time"]
    A("")
    A("## Out of time")
    A("- %s. %s" % (oot_txt(o), {True: "Holds.", False: "Does not hold.", None: "Not enough signals to say."}[o.get("holds")]))
    og = c["organisations"]
    A("")
    A("## Organisations")
    A("- %d organisations in the signals, %d found as buyers in the corpus (%d exact name, %d by name inside name, %d by key words, %d by national id); %d not found." % (og.get("organisations", 0), og.get("resolved", 0), og.get("by_exact_name", 0), og.get("by_name_inside_name", 0), og.get("by_key_words", 0), og.get("by_national_id", 0), og.get("not_found_in_corpus", 0)))
    A("")
    A("## Examples: what we saw, what we predicted, what happened")
    for e in c["examples"]:
        s, h = e["saw"], e["happened"]
        A("- **Saw** %s: %s, %s%s. [source](%s)  " % (s["date"], s["organisation"], s["what"] or "signal", " (%s)" % s["identifier"] if s["identifier"] else "", s["url"]))
        A("  **Predicted** %s  " % e["predicted"])
        A("  **Happened** %s, %d days later: %s, %s. [%s](%s)%s" % (h["date"], h["days_after_signal"], h["buyer"], h["tender"], h["notice"], h["url"], " (in Viran's dataset)" if h["in_viran_dataset"] else ""))
    if c["example_signals_without_tender"]:
        A("")
        A("Signals with no tender (false alarms): " + "; ".join("%s %s%s" % (m["date"], m["organisation"], " (%s)" % m["identifier"] if m["identifier"] else "") for m in c["example_signals_without_tender"]) + ".")
    if c["example_tenders_without_signal"]:
        A("Tenders with no signal (misses): " + "; ".join("[%s](%s) %s" % (m["notice"], m["url"], m["date"]) for m in c["example_tenders_without_signal"]) + ".")
    if c.get("claimed"):
        A("")
        A("## Earlier claim")
        A("- %s" % json.dumps(c["claimed"], ensure_ascii=False))
    A("")
    A("Corpus: %s notices (%s calls), %s to %s%s. Thresholds: lab/bench.py, top of file." % (format(c["corpus"]["notices"], ","), format(c["corpus"]["calls"], ","), c["corpus"]["from"], c["corpus"]["to"], "; plus %s (%d tenders)" % (c["corpus"]["extra"]["file"], c["corpus"]["extra"]["tenders"]) if c["corpus"]["extra"] else ""))
    return "\n".join(L) + "\n"


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    opt = {}
    av = sys.argv[1:]
    for i, a in enumerate(av):
        if a in ("--out", "--corpus") and i + 1 < len(av):
            opt[a] = av[i + 1]
            args = [x for x in args if x != av[i + 1]]
    if not args:
        raise SystemExit(__doc__)
    quiet = "--quiet" in av
    rc = 0
    for path in args:
        sig = json.load(open(path))
        b = Bench(sig, opt.get("--corpus") or os.path.join(HERE, "corpus"), quiet)
        card = b.run()
        card["signal_file"] = os.path.relpath(os.path.abspath(path), os.path.dirname(HERE))
        out = opt.get("--out") or os.path.join(HERE, "cards")
        os.makedirs(out, exist_ok=True)
        json.dump(card, open(os.path.join(out, sig["id"] + ".json"), "w"), indent=1, ensure_ascii=False, sort_keys=True)
        md = to_md(card)
        open(os.path.join(out, sig["id"] + ".md"), "w").write(md)
        h = card["hit_rate"]
        print("%-8s %-44s n=%-6d hit %s (%d/%d)  %s  lead %s d  caught %s" % (card["verdict"], sig["id"][:44], card["signals"]["scoreable"], pc(h["rate"]), h["came_true"], h["of"],
              ("placebo %s/%s" % (card["leakage"].get("identifier_in_a_notice_on_or_before_signal"), card["leakage"].get("identifier_seen_in_any_notice"))) if card["join"] == "identifier" else "lift %s" % (card["baseline"]["lift_vs_random_days"] or {}).get("lift"),
              card["lead_days"]["median"], pc(card["coverage"]["share_caught"])))
        if not quiet:
            print(md)
    return rc


if __name__ == "__main__":
    # the bench needs duckdb; re-run under the lab's interpreter when the system python lacks it
    try:
        import duckdb  # noqa
    except ImportError:
        VENV = "/bulk2/runs/prompthack-viran/venv/bin/python"
        if os.path.exists(VENV) and sys.executable != VENV:
            os.execv(VENV, [VENV, "-I"] + [os.path.abspath(sys.argv[0])] + sys.argv[1:])
        raise
    sys.exit(main())
