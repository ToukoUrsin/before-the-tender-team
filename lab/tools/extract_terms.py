#!/usr/bin/env python3
"""Fresh idea (a): contract terms from TED's own XML (eForms result notices): duration, start, end, maximum renewals (BT-58),
renewal text (BT-57), options text (BT-54). The local TED table does not carry BT-58, so this reads the raw packages again.
Regex on the XML bytes, no model. Output: one JSON line per result notice.
  python3 lab/tools/extract_terms.py OUTDIR
"""
import sys, os, io, re, json, tarfile, glob
from concurrent.futures import ProcessPoolExecutor

DL = "/bulk2/runs/prompthack-viran/work/ted-mirror/dl"
R = lambda p: re.compile(p, re.S)
RX_TYPE = R(rb"<cbc:NoticeTypeCode[^>]*>([^<]+)<")
RX_PUB = R(rb"<efbc:NoticePublicationID[^>]*>0*(\d+-\d{4})<")
RX_PDATE = R(rb"<efbc:PublicationDate>(\d{4}-\d\d-\d\d)")
RX_PROC = R(rb"<cbc:ContractFolderID>([^<]+)<")
RX_LOT = R(rb"<cac:ProcurementProjectLot>(.*?)</cac:ProcurementProjectLot>")
RX_LOTID = R(rb'<cbc:ID schemeName="(?:Lot|LotsGroup|Part)">([^<]+)<')
RX_PP = R(rb"<cac:PlannedPeriod>(.*?)</cac:PlannedPeriod>")
RX_START = R(rb"<cbc:StartDate>(\d{4}-\d\d-\d\d)")
RX_END = R(rb"<cbc:EndDate>(\d{4}-\d\d-\d\d)")
RX_DUR = R(rb'<cbc:DurationMeasure unitCode="([A-Z]+)">([\d.]+)<')
RX_EXT = R(rb"<cac:ContractExtension>(.*?)</cac:ContractExtension>")
RX_MAX = R(rb"<cbc:MaximumNumberNumeric>(\d+)<")
RX_RDESC = R(rb"<cac:Renewal>.*?<cbc:Description[^>]*>([^<]{0,400})")
RX_ODESC = R(rb"<cbc:OptionsDescription[^>]*>([^<]{0,400})")
RX_SC = R(rb"<efac:SettledContract>(.*?)</efac:SettledContract>")
RX_ISSUE = R(rb"<cbc:IssueDate>(\d{4}-\d\d-\d\d)")
RX_CPV = R(rb'<cbc:ItemClassificationCode listName="cpv">(\d{8})<')


def parse(data):
    m = RX_TYPE.search(data)
    if not m or not m.group(1).startswith(b"can-") or m.group(1) == b"can-modif":
        return None
    pub = RX_PUB.search(data)
    if not pub:
        return None
    d = RX_PDATE.search(data)
    proc = RX_PROC.search(data)
    lots = []
    for lm in RX_LOT.finditer(data):
        b = lm.group(1)
        lot = {}
        x = RX_LOTID.search(b)
        lot["id"] = x.group(1).decode() if x else None
        pp = RX_PP.search(b)
        if pp:
            p = pp.group(1)
            for k, rx in (("start", RX_START), ("end", RX_END)):
                x = rx.search(p)
                if x:
                    lot[k] = x.group(1).decode()
            x = RX_DUR.search(p)
            if x:
                lot["unit"], lot["dur"] = x.group(1).decode(), float(x.group(2))
        e = RX_EXT.search(b)
        if e:
            eb = e.group(1)
            x = RX_MAX.search(eb)
            if x:
                lot["ren_max"] = int(x.group(1))
            x = RX_RDESC.search(eb)
            if x:
                lot["ren_desc"] = x.group(1).decode("utf-8", "replace").strip()
            x = RX_ODESC.search(eb)
            if x:
                lot["opt_desc"] = x.group(1).decode("utf-8", "replace").strip()
        x = RX_CPV.search(b)
        if x:
            lot["cpv"] = x.group(1).decode()
        lots.append(lot)
    issue = sorted({x.group(1).decode() for sc in RX_SC.finditer(data) for x in [RX_ISSUE.search(sc.group(1))] if x})
    return {"pub": pub.group(1).decode(), "date": d.group(1).decode() if d else None, "type": m.group(1).decode(),
            "proc": proc.group(1).decode() if proc else None, "lots": lots, "concluded": issue[:1], "won": b"selec-w" in data}


def iter_xml(path):
    with tarfile.open(path, "r:*") as tf:
        for m in tf:
            if m.name.endswith(".tar.gz"):
                inner = tarfile.open(fileobj=io.BytesIO(tf.extractfile(m).read()), mode="r:gz")
                for im in inner:
                    if im.name.endswith(".xml"):
                        yield inner.extractfile(im).read()
            elif m.name.endswith(".xml"):
                yield tf.extractfile(m).read()


def job(args):
    path, out = args
    tag = os.path.basename(path).replace(".tar.gz", "")
    dst = f"{out}/{tag}.jsonl"
    if os.path.exists(dst):
        return tag, -1
    n = 0
    with open(dst + ".tmp", "w") as f:
        for data in iter_xml(path):
            if b"<cbc:NoticeTypeCode" not in data:
                continue
            try:
                r = parse(data)
            except Exception:
                r = None
            if r:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
                n += 1
    os.rename(dst + ".tmp", dst)
    return tag, n


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    files = sorted(glob.glob(f"{DL}/monthly/*.tar.gz")) + sorted(glob.glob(f"{DL}/daily/*.tar.gz"))
    files = [f for f in files if os.path.basename(f) >= "2023-06"]
    with ProcessPoolExecutor(int(os.environ.get("LAB_WORKERS", "8"))) as ex:
        for tag, n in ex.map(job, [(f, out) for f in files]):
            print(tag, n, flush=True)
