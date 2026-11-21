#!/usr/bin/env python3
"""Turn Eostrata Claims Bench rows into a draft in-toto Statement with the claims predicate.

usage: from_bench.py bench-rows.json edition.json [links.json] > claims.statement.json
"""
import collections, json, sys

PREDICATE_TYPE = "https://eokyma.com/attestations/claims/v0.1"

STATUS = {"verified": "asserted", "sourced": "qualified", "contested": "disputed", "refused": "withdrawn"}

def claim(row, ids, links):
    out = {
        "id": row["id"],
        "uri": f"https://eostrata.com/claim/{row['id']}",
        "assertion": row["assertion"],
        "kind": row["ctype"],
        "status": STATUS[row["status"]],
        "sources": [{"citation": c.strip()} for c in (row["cite"] or "").split(";") if c.strip()],
        "trail": json.loads(row["trail"]) if row["trail"] else [],
    }
    if row.get("place_id"):
        out["place"] = f"https://eostrata.com/place/{row['place_id']}"
    if row.get("autopsy"):
        out["caveat"] = row["autopsy"]
    if row["status"] == "refused" and row["id"] + "r" in ids:
        out["replacedBy"] = row["id"] + "r"
    if row["id"] in links:
        out["related"] = links[row["id"]]
    return out

def main():
    rows = json.load(open(sys.argv[1]))
    edition = json.load(open(sys.argv[2]))
    links = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
    ids = {r["id"] for r in rows}
    claims = [claim(r, ids, links) for r in sorted(rows, key=lambda r: r["id"])]
    statement = {
        "_type": "https://in-toto.io/Statement/v1",
        "subject": edition["subject"],
        "predicateType": PREDICATE_TYPE,
        "predicate": {
            "edition": edition["edition"],
            "method": edition["method"],
            "summary": dict(sorted(collections.Counter(c["status"] for c in claims).items())),
            "claims": claims,
        },
    }
    json.dump(statement, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")

main()
