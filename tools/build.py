#!/usr/bin/env python3
"""Build one claims statement (v0.2) for a published edition.

Two systems hold part of the record. The publisher's site (Eokyma) knows the file, the edition and which claims the
edition pins, with the publisher's position on each. The claims bench (Eostrata) knows how each claim was checked, why
a claim was withdrawn and what replaces it. This tool joins them BY CLAIM ID and refuses on any disagreement: it never
matches on the text of an assertion.

usage: build.py <example-dir> [--actors tools/actors.json]  > claims.statement.json

<example-dir> holds:
  eokyma-export/claims.statement.json   the publisher's export (subject, edition, pinned claims, positions)
  bench-rows.raw.json                   the bench rows for this work
  edition.json                          method, alsoPublishedAt, durationMs, locating (how the time ranges were found)
  replacements.json   (optional)        { "<withdrawn claim id>": "<correction id>" }
  anchors.json        (optional)        { "claims": { "<claim id>": [ { "startMs", "endMs" } ] } }
                                        used only when the export binds claims to the whole file; when both locate a
                                        claim they must agree
  not-in-file.json    (optional)        { "<claim id>": "<why the file does not make this claim>" }: bench claims for
                                        this work that the file does not make, whether or not a sealed edition pinned
                                        them. They are left out of the statement.
  links.json          (optional)        { "<claim id>": [ related entries ] }
  source-uris.json    (optional)        { "<citation>": "<uri>" }
"""
import collections, json, os, re, sys

PREDICATE_TYPE = "https://eokyma.com/attestations/claims/v0.2"
POSITION = {"verified": "asserted", "sourced": "qualified", "contested": "disputed", "refused": "withdrawn"}
# A bench "checked" note: <citation> [<kind of check>] — <passage read> <url>
CHECK = re.compile(r"^(?P<cite>.+?) \[(?P<kind>[a-z_]+)\](?: — .*?)?(?: <(?P<url>https?://[^>\s]+)>)?$", re.S)


class Refuse(Exception):
    pass


def load(d, name, default=None):
    p = os.path.join(d, name)
    if not os.path.exists(p):
        if default is None:
            raise Refuse(f"missing {p}")
        return default

    def no_duplicate_keys(pairs):
        keys = [k for k, _ in pairs]
        twice = sorted({k for k in keys if keys.count(k) > 1})
        if twice:
            raise Refuse(f"{name}: the same key appears twice in one object: {', '.join(twice)}")
        return dict(pairs)

    with open(p, encoding="utf-8") as f:
        return json.load(f, object_pairs_hook=no_duplicate_keys)


def by_id(records, what):
    """A record listed twice is a fault in the input, even when the two copies agree. Never keep one and drop the other."""
    out = {}
    for r in records:
        if r["id"] in out:
            raise Refuse(f"{r['id']}: appears more than once in {what}")
        out[r["id"]] = r
    return out


def trail(row, actors):
    out = []
    for step in json.loads(row["trail"]) if row["trail"] else []:
        if step["actor"] not in actors:
            raise Refuse(f"{row['id']}: actor {step['actor']!r} is not in the actors file; say who or what it is")
        entry = {"at": step["at"], "actor": actors[step["actor"]], "action": step["action"]}
        if step.get("verdict"):
            entry["verdict"] = step["verdict"]
        if step.get("note"):
            entry["note"] = step["note"]
        out.append(entry)
    return out


def sources(row, uris):
    """One entry per passage the bench records as read; else one per citation in the row."""
    seen, out = set(), []
    for step in json.loads(row["trail"]) if row["trail"] else []:
        m = CHECK.match(step.get("note") or "") if step["action"] == "checked" else None
        if m and m["cite"] not in seen:
            seen.add(m["cite"])
            entry = {"citation": m["cite"]}
            if m["url"]:
                entry["uri"] = m["url"]
            out.append(entry)
    if not out:
        for c in (row["cite"] or "").split(";"):
            c = c.strip()
            if c and c not in seen:
                seen.add(c)
                out.append({"citation": c, **({"uri": uris[c]} if c in uris else {})})
    return out


def merge(ranges):
    """Sorted, with overlapping or touching ranges joined."""
    out = []
    for r in sorted(ranges, key=lambda r: (r["startMs"], r["endMs"])):
        if out and r["startMs"] <= out[-1]["endMs"]:
            out[-1]["endMs"] = max(out[-1]["endMs"], r["endMs"])
        else:
            out.append({"startMs": r["startMs"], "endMs": r["endMs"]})
    return out


def common(row, actors, uris):
    out = {
        "id": row["id"],
        "idNamespace": "eostrata-bench",
        "uri": f"https://eostrata.com/claim/{row['id']}",
        "assertion": row["assertion"],
        "kind": row["ctype"],
        "position": POSITION[row["status"]],
        "sources": sources(row, uris),
        "trail": trail(row, actors),
    }
    if row.get("place_id"):
        out["place"] = f"https://eostrata.com/place/{row['place_id']}"
    if row.get("autopsy"):
        out["caveat"] = row["autopsy"]
    return out


def build(d, actors):
    export = load(d, "eokyma-export/claims.statement.json")
    rows = by_id(load(d, "bench-rows.raw.json"), "the bench rows")
    extra = load(d, "edition.json")
    replaced_by = load(d, "replacements.json", {})
    anchors = load(d, "anchors.json", {}).get("claims", {})
    links = load(d, "links.json", {})
    uris = load(d, "source-uris.json", {})
    if export["predicateType"] != PREDICATE_TYPE:
        raise Refuse(f"the publisher's export is {export['predicateType']}, expected {PREDICATE_TYPE}")
    pred = export["predicate"]
    duration = extra.get("durationMs")

    not_in_file = load(d, "not-in-file.json", {})
    pinned = by_id(pred["claims"], "the publisher's export")
    for cid in not_in_file:
        if cid not in rows:
            raise Refuse(f"{cid}: listed as not in the file but unknown to the bench")
        if cid in anchors or cid in links:
            raise Refuse(f"{cid}: listed as not in the file but has an anchor or a link")
    # A sealed edition cannot be edited; the statement leaves out what the file does not make, and says so in the folder.
    pinned = {cid: c for cid, c in pinned.items() if cid not in not_in_file}
    dropped = {replaced_by[cid] for cid in not_in_file if cid in replaced_by}
    replaced_by = {k: v for k, v in replaced_by.items() if k not in not_in_file}
    rows = {rid: r for rid, r in rows.items() if rid not in not_in_file and rid not in dropped}
    for cid in list(anchors) + list(links) + list(replaced_by):
        if cid not in pinned:
            raise Refuse(f"{cid}: has an anchor, link or replacement but the edition does not pin it")
    replaces = {v: k for k, v in replaced_by.items()}
    if len(replaces) != len(replaced_by):
        raise Refuse("two withdrawn claims name the same correction")

    def located(cid, pin):
        """The publisher's own ranges when it has real ones; a range over the whole file locates nothing."""
        own = [r for r in pin.get("where", []) if not (duration and r["startMs"] == 0 and r["endMs"] >= duration)]
        own = merge(own)
        extra = merge(anchors.get(cid, []))
        if own and extra and own != extra:
            raise Refuse(f"{cid}: the edition and anchors.json locate this claim differently")
        return own or extra

    claims = []
    for cid, pin in sorted(pinned.items()):
        row = rows.get(cid)
        if row is None:
            raise Refuse(f"{cid}: pinned by the edition but absent from the bench")
        if row["assertion"] != pin["assertion"]:
            raise Refuse(f"{cid}: the edition and the bench word this claim differently")
        if POSITION[row["status"]] != pin["position"]:
            raise Refuse(f"{cid}: the edition says {pin['position']}, the bench says {POSITION[row['status']]}")
        c = common(row, actors, uris)
        c["revision"] = pin["revision"]
        c["where"] = located(cid, pin)
        if cid in replaced_by:
            if c["position"] != "withdrawn":
                raise Refuse(f"{cid}: has a replacement but is not withdrawn")
            c["replacedBy"] = replaced_by[cid]
        if cid in links:
            c["related"] = links[cid]
        claims.append(c)

    corrections = []
    for rid, row in sorted(rows.items()):
        if rid in pinned:
            continue
        if rid not in replaces:
            raise Refuse(f"{rid}: on the bench for this work, not pinned by the edition and not named as a correction")
        c = common(row, actors, uris)
        if c["position"] == "withdrawn":
            raise Refuse(f"{rid}: a correction cannot itself be withdrawn")
        c["replaces"] = replaces[rid]
        c["publishedAt"] = [c["uri"]] + extra.get("correctionsPublishedAt", [])
        corrections.append(c)
    missing = set(replaces) - {c["id"] for c in corrections}
    if missing:
        raise Refuse(f"corrections named but absent from the bench: {sorted(missing)}")

    edition = dict(pred["edition"])
    if duration is not None:
        edition["durationMs"] = duration
    if extra.get("alsoPublishedAt"):
        edition["alsoPublishedAt"] = extra["alsoPublishedAt"]
    predicate = {
        "edition": edition,
        "method": extra["method"],
        "issuedAt": extra.get("issuedAt", pred["issuedAt"]),
        **({"locating": extra["locating"]} if extra.get("locating") and any(c["where"] for c in claims) else {}),
        "summary": dict(sorted(collections.Counter(c["position"] for c in claims).items())),
        "claims": claims,
    }
    if corrections:
        predicate["corrections"] = corrections
    return {"_type": export["_type"], "subject": export["subject"], "predicateType": PREDICATE_TYPE, "predicate": predicate}


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--") and (argv[argv.index(a) - 1] != "--actors")]
    if len(args) != 1:
        sys.exit(__doc__)
    here = os.path.dirname(os.path.abspath(__file__))
    actors_path = argv[argv.index("--actors") + 1] if "--actors" in argv else os.path.join(here, "actors.json")
    with open(actors_path, encoding="utf-8") as f:
        actors = {k: v for k, v in json.load(f).items() if not k.startswith("_")}
    try:
        statement = build(args[0], actors)
    except Refuse as e:
        sys.exit(f"build refused: {e}")
    json.dump(statement, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv)
