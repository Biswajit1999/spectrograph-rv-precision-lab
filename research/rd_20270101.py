#!/usr/bin/env python3
"""Where the legacy precision proxy overstates the resolving-power benefit

Within each intrinsic width, depth and line-count stratum, compare exact and proxy gain between minimum and maximum resolving power, then aggregate by width.
Boundary: The grid is simulated and depends on stipulated photon counts and profile assumptions, not measured instrument performance.

Run from any directory: python research/rd_20270101.py
Prints JSON; requires only the Python standard library.
"""
import csv
import hashlib
import io
import json
import math
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = "research/results/proxy-audit.csv"
EXPECTED_GIT_BLOB = "e6b8b3e0040dde1fce4cea4b756abc667b9cf49a"
payload = (ROOT / SOURCE).read_bytes()
blob = hashlib.sha1(f"blob {len(payload)}\0".encode() + payload).hexdigest()
if blob != EXPECTED_GIT_BLOB:
    raise SystemExit(f"Input revision mismatch: {blob} != {EXPECTED_GIT_BLOB}")
raw = payload.decode("utf-8-sig")

def read_csv():
    return list(csv.DictReader(io.StringIO(raw)))

def read_json():
    return json.loads(raw)

r=read_csv()
g={}
for x in r:
    k=(float(x["intrinsic_fwhm_km_s"]),float(x["line_depth"]),int(x["line_count"]))
    g.setdefault(k,[]).append(x)
by={}
for k,v in g.items():
    v.sort(key=lambda x:float(x["resolution"]))
    lo,hi=v[0],v[-1]
    ge=float(lo["exact_sigma_m_s"])/float(hi["exact_sigma_m_s"])
    gp=float(lo["proxy_sigma_m_s"])/float(hi["proxy_sigma_m_s"])
    by.setdefault(k[0],[]).append((ge,gp,gp/ge))
out=[]
for w,v in sorted(by.items()):
    out.append([w,len(v),round(statistics.median(x[0] for x in v),3),round(statistics.median(x[1] for x in v),3),round(statistics.median(x[2] for x in v),3)])
headline=f"Evaluated {len(g)} matched line-profile strata across {len(out)} intrinsic-width values; proxy/exact gain ratio spans {min(x[4] for x in out):.3f}–{max(x[4] for x in out):.3f} across width-bin medians."

columns = ["Intrinsic FWHM km/s","Strata","Median exact gain","Median proxy gain","Median proxy/exact"]
assert out and all(len(r) == len(columns) for r in out)
result = {
    "input": SOURCE,
    "input_git_blob": blob,
    "input_sha256": hashlib.sha256(payload).hexdigest(),
    "question": "Where the legacy precision proxy overstates the resolving-power benefit",
    "method": "Within each intrinsic width, depth and line-count stratum, compare exact and proxy gain between minimum and maximum resolving power, then aggregate by width.",
    "headline": headline,
    "columns": columns,
    "rows": out,
    "boundary": "The grid is simulated and depends on stipulated photon counts and profile assumptions, not measured instrument performance.",
}
print(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False))
