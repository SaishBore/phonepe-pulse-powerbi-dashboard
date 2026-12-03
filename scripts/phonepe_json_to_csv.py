"""
PhonePe Pulse: clone repo and convert JSON -> CSV (for Power BI)
Updated for the CURRENT repo format (registeredCount, no appOpens/brands/insurance).

Requirements:  Python 3.8+, git, pandas   (pip install pandas)
Run from the folder where you want 'pulse' and 'csv_output' to live:
               python phonepe_json_to_csv.py
"""
import os
import json
import subprocess
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_URL = "https://github.com/PhonePe/pulse.git"
REPO_DIR = os.path.join(HERE, "pulse")
OUT_DIR = os.path.join(HERE, "csv_output")

if not os.path.exists(REPO_DIR):
    subprocess.run(["git", "clone", REPO_URL, REPO_DIR], check=True)

BASE = os.path.join(REPO_DIR, "data")
os.makedirs(OUT_DIR, exist_ok=True)


def first(d, *keys):
    """Return the first key present in dict d (handles renamed fields)."""
    for k in keys:
        if d.get(k) is not None:
            return d[k]
    return None


def clean_state(slug):
    return slug.replace("-", " ").title()


def clean_district(name):
    return (name or "").lower().replace(" district", "").title()


def iter_files(*parts):
    root = os.path.join(BASE, *parts, "country", "india", "state")
    if not os.path.isdir(root):
        print("  (folder not found, skipping):", root)
        return
    for state in sorted(os.listdir(root)):
        sdir = os.path.join(root, state)
        if not os.path.isdir(sdir):
            continue
        for year in sorted(os.listdir(sdir)):
            ydir = os.path.join(sdir, year)
            if not os.path.isdir(ydir):
                continue
            for qfile in sorted(os.listdir(ydir)):
                if not qfile.endswith(".json"):
                    continue
                with open(os.path.join(ydir, qfile), encoding="utf-8") as f:
                    data = json.load(f)
                yield clean_state(state), int(year), int(qfile.split(".")[0]), data


def save(rows, name):
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(OUT_DIR, name + ".csv"), index=False)
    print(f"{name}.csv  ->  {len(df)} rows")


# ---------- AGGREGATED (state level) ----------
def aggregated_transaction():
    rows = []
    for state, y, q, d in iter_files("aggregated", "transaction"):
        for t in (d.get("data") or {}).get("transactionData") or []:
            for p in t.get("paymentInstruments") or []:
                rows.append({"State": state, "Year": y, "Quarter": q,
                             "Transaction_Type": t.get("name"),
                             "Count": p.get("count"),
                             "Amount": p.get("amount")})  # blank in current repo
    return rows


def aggregated_user():
    rows = []
    for state, y, q, d in iter_files("aggregated", "user"):
        agg = (d.get("data") or {}).get("aggregated") or {}
        rows.append({"State": state, "Year": y, "Quarter": q,
                     "Registered_Users": first(agg, "registeredCount", "registeredUsers"),
                     "App_Opens": agg.get("appOpens")})  # blank in current repo
    return rows


# ---------- MAP (district level) ----------
def map_transaction():
    rows = []
    for state, y, q, d in iter_files("map", "transaction", "hover"):
        for h in (d.get("data") or {}).get("hoverDataList") or []:
            for m in h.get("metric") or []:
                rows.append({"State": state, "Year": y, "Quarter": q,
                             "District": clean_district(h.get("name")),
                             "Count": m.get("count"), "Amount": m.get("amount")})
    return rows


def map_user():
    rows = []
    for state, y, q, d in iter_files("map", "user", "hover"):
        hd = (d.get("data") or {}).get("hoverData") or {}
        for dist, v in hd.items():
            rows.append({"State": state, "Year": y, "Quarter": q,
                         "District": clean_district(dist),
                         "Registered_Users": first(v, "registeredCount", "registeredUsers"),
                         "App_Opens": v.get("appOpens")})
    return rows


# ---------- TOP ----------
def top_transaction():
    rows = []
    for state, y, q, d in iter_files("top", "transaction"):
        data = d.get("data") or {}
        for level in ("districts", "pincodes"):
            for e in data.get(level) or []:
                m = e.get("metric") or {}
                rows.append({"State": state, "Year": y, "Quarter": q,
                             "Level": level[:-1].title(),
                             "Name": clean_district(first(e, "entityName", "name")),
                             "Count": m.get("count"), "Amount": m.get("amount")})
    return rows


def top_user():
    rows = []
    for state, y, q, d in iter_files("top", "user"):
        data = d.get("data") or {}
        for level in ("districts", "pincodes"):
            for e in data.get(level) or []:
                rows.append({"State": state, "Year": y, "Quarter": q,
                             "Level": level[:-1].title(),
                             "Name": clean_district(first(e, "name", "entityName")),
                             "Registered_Users": first(e, "registeredCount", "registeredUsers")})
    return rows


if __name__ == "__main__":
    save(aggregated_transaction(), "aggregated_transaction")
    save(aggregated_user(), "aggregated_user")
    save(map_transaction(), "map_transaction")
    save(map_user(), "map_user")
    save(top_transaction(), "top_transaction")
    save(top_user(), "top_user")
    print("\nDone. Files are in:", OUT_DIR)