#!/usr/bin/env python3
"""Follow one claim through every statement given: where a file makes it, the publisher's position, what replaced it,
and which later works point back at it.

usage: trace.py <claim id> <statement.json>...
"""
import json, sys


def clock(ms):
    s = ms // 1000
    return f"{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}"


def trace(claim_id, statements):
    lines, found = [], False
    for s in statements:
        p = s["predicate"]
        ed = p["edition"]
        corrections = {c["id"]: c for c in p.get("corrections", [])}
        for c in p["claims"]:
            if c["id"] != claim_id:
                continue
            found = True
            lines.append(f"{ed['title']} (edition {ed['editionNumber']})")
            lines.append(f"  file      {s['subject'][0]['name']}  sha256 {s['subject'][0]['digest']['sha256'][:16]}…")
            where = ", ".join(f"{clock(r['startMs'])}–{clock(r['endMs'])}" for r in c["where"]) or ("the whole file" if c.get("whole") else "not located")
            lines.append(f"  in file   {where}")
            lines.append(f"  claim     {c['assertion']}")
            lines.append(f"  position  {c['position']} as of {p['issuedAt'][:10]}")
            if c.get("caveat"):
                lines.append(f"  reason    {c['caveat']}")
            for t in c.get("trail", []):
                if t.get("verdict") or t["action"] in ("refused", "contested"):
                    lines.append(f"  check     {t['at']} {t['actor']['name']} [{t['actor']['type']}]: {t.get('note', t['action'])}")
            r = corrections.get(c.get("replacedBy"))
            if r:
                lines.append(f"  instead   {r['assertion']}  ({r['id']}; not in the file)")
                for src in r["sources"]:
                    lines.append(f"            source: {src.get('citation')}  {src.get('uri', '')}".rstrip())
    for s in statements:
        p = s["predicate"]
        for c in p["claims"]:
            for rel in c.get("related", []):
                if rel["id"] == claim_id:
                    where = ", ".join(f"{clock(r['startMs'])}–{clock(r['endMs'])}" for r in c["where"]) or ("the whole file" if c.get("whole") else "not located")
                    lines.append("")
                    lines.append(f"later: {p['edition']['title']} (edition {p['edition']['editionNumber']})")
                    lines.append(f"  {rel['relation']}  {c['id']}  at {where}")
                    lines.append(f"  claim     {c['assertion']}")
                    if rel.get("note"):
                        lines.append(f"  note      {rel['note']}")
    return lines if found else None


def main(argv):
    if len(argv) < 3:
        sys.exit(__doc__)
    statements = []
    for path in argv[2:]:
        with open(path, encoding="utf-8") as f:
            statements.append(json.load(f))
    lines = trace(argv[1], statements)
    if lines is None:
        sys.exit(f"{argv[1]}: no statement given makes this claim")
    print("\n".join(lines))


if __name__ == "__main__":
    main(sys.argv)
