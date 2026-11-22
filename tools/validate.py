#!/usr/bin/env python3
"""Check a claims statement (predicate v0.2). Standard library only.

usage: validate.py <statement.json> [--file <published file>] [--related <other statement.json>]...

Checks structure, identifiers, the summary, time ranges, the two-way link between each withdrawn claim and its
correction and, for every --related statement given, each cross-work link. With --file, checks the SHA-256 of the file
against the subject. It does NOT check a signature (use cosign) and it cannot check that a claim is true.

Exit status 0 when there are no errors. Facts a reader should know (claims not located, no human in a trail, sources
without an address) are printed as a report and are not errors.
"""
import hashlib, json, re, sys
from urllib.parse import urlparse

STATEMENT_TYPE = "https://in-toto.io/Statement/v1"
PREDICATE_TYPE = "https://eokyma.com/attestations/claims/v0.2"
POSITIONS = ("asserted", "qualified", "disputed", "withdrawn")
ACTOR_TYPES = ("person", "organisation", "program", "ai-model")
ACTIONS = ("proposed", "checked", "verified", "sourced", "contested", "refused", "locked")
RELATIONS = {"follows-withdrawal": "withdrawn", "follows-dispute": "disputed", "same-as": None}
RELATIONSHIPS = ("supports", "challenges", "context")
HEX64 = re.compile(r"^[0-9a-f]{64}$")
TIME = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?Z$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}(T\d{2}:\d{2}:\d{2}(\.\d+)?Z)?$")

CLAIM_FIELDS = {"id", "idNamespace", "revision", "uri", "assertion", "kind", "position", "where", "sources", "trail", "place", "caveat", "replacedBy", "related", "whole"}
CORRECTION_FIELDS = {"id", "idNamespace", "uri", "assertion", "kind", "position", "sources", "trail", "place", "caveat", "replaces", "publishedAt"}


def is_uri(v):
    if not isinstance(v, str) or not v or any(ch.isspace() for ch in v):
        return False
    p = urlparse(v)
    return bool(p.scheme) and bool(p.netloc or p.path)


def is_str(v):
    return isinstance(v, str) and v.strip() != ""


def is_int(v):
    return isinstance(v, int) and not isinstance(v, bool)


class Checker:
    def __init__(self):
        self.errors = []

    def err(self, where, msg):
        self.errors.append(f"{where}: {msg}")

    def sources(self, at, sources, may_be_empty):
        if not isinstance(sources, list):
            return self.err(at, "sources must be a list")
        if not sources and not may_be_empty:
            self.err(at, "has no sources (only a withdrawn claim may have none)")
        for i, s in enumerate(sources):
            here = f"{at}.sources[{i}]"
            if not isinstance(s, dict):
                self.err(here, "must be an object")
            elif s.get("restricted") is True:
                if not is_str(s.get("id")):
                    self.err(here, "a restricted source needs an id")
            else:
                if not is_str(s.get("citation")):
                    self.err(here, "needs a citation")
                if "uri" in s and not is_uri(s["uri"]):
                    self.err(here, "uri is not an absolute URI")
                if "relationship" in s and s["relationship"] not in RELATIONSHIPS:
                    self.err(here, f"relationship must be one of {RELATIONSHIPS}")

    def trail(self, at, trail):
        if not isinstance(trail, list):
            return self.err(at, "trail must be a list")
        last = ""
        for i, t in enumerate(trail):
            here = f"{at}.trail[{i}]"
            if not isinstance(t, dict):
                self.err(here, "must be an object")
                continue
            if not (isinstance(t.get("at"), str) and DATE.match(t["at"])):
                self.err(here, "at must be a date (YYYY-MM-DD) or an RFC 3339 time ending in Z")
            else:
                if t["at"][:10] < last:
                    self.err(here, "is dated before the entry above it")
                last = t["at"][:10]
            actor = t.get("actor")
            if not isinstance(actor, dict) or not is_str(actor.get("name")) or actor.get("type") not in ACTOR_TYPES:
                self.err(here, f"actor must be an object with a name and a type from {ACTOR_TYPES}")
            if t.get("action") not in ACTIONS:
                self.err(here, f"action must be one of {ACTIONS}")

    def entry(self, at, c, fields):
        for k in c:
            if k not in fields:
                self.err(at, f"unknown field {k!r}")
        if not is_str(c.get("assertion")):
            self.err(at, "needs an assertion")
        if "uri" in c and not is_uri(c["uri"]):
            self.err(at, "uri is not an absolute URI")
        if "place" in c and not is_uri(c["place"]):
            self.err(at, "place is not an absolute URI")
        if "trail" in c:
            self.trail(at, c["trail"])

    def statement(self, s):
        if not isinstance(s, dict):
            return self.err("statement", "must be a JSON object")
        if s.get("_type") != STATEMENT_TYPE:
            self.err("_type", f"must be {STATEMENT_TYPE}")
        if s.get("predicateType") != PREDICATE_TYPE:
            self.err("predicateType", f"must be {PREDICATE_TYPE}")
        subject = s.get("subject")
        if not (isinstance(subject, list) and subject and all(isinstance(e, dict) for e in subject)):
            self.err("subject", "must hold at least one entry: the published file, or one entry per published encoding of it")
        else:
            for i, e in enumerate(subject):
                digest = (e.get("digest") or {}).get("sha256")
                if not is_str(e.get("name")):
                    self.err(f"subject[{i}]", "needs a name")
                if not (isinstance(digest, str) and HEX64.match(digest)):
                    self.err(f"subject[{i}]", "needs digest.sha256 as 64 lower-case hex characters")
            for k, what in (("name", "name"), ("digest", "digest")):
                seen = [json.dumps(e.get(k), sort_keys=True) for e in subject]
                if len(set(seen)) != len(seen):
                    self.err("subject", f"two entries share a {what}")
        p = s.get("predicate")
        if not isinstance(p, dict):
            return self.err("predicate", "must be an object")

        ed = p.get("edition")
        if not isinstance(ed, dict):
            self.err("edition", "must be an object")
            ed = {}
        for k in ("publisher", "title"):
            if not is_str(ed.get(k)):
                self.err("edition", f"needs {k}")
        if not is_uri(ed.get("url")):
            self.err("edition", "url must be an absolute URI")
        if not (is_int(ed.get("editionNumber")) and ed["editionNumber"] >= 1):
            self.err("edition", "editionNumber must be a positive integer")
        duration = ed.get("durationMs")
        if duration is not None and not (is_int(duration) and duration > 0):
            self.err("edition", "durationMs must be a positive integer")
            duration = None
        if "releaseHash" in ed and not (isinstance(ed["releaseHash"], str) and HEX64.match(ed["releaseHash"])):
            self.err("edition", "releaseHash must be 64 lower-case hex characters")
        if "publishedAt" in ed and not (isinstance(ed["publishedAt"], str) and TIME.match(ed["publishedAt"])):
            self.err("edition", "publishedAt must be an RFC 3339 time ending in Z")
        method = p.get("method")
        if not (isinstance(method, dict) and is_uri(method.get("uri"))):
            self.err("method", "needs a uri")
        if not (isinstance(p.get("issuedAt"), str) and TIME.match(p["issuedAt"])):
            self.err("issuedAt", "must be an RFC 3339 time ending in Z")
        if "supersedes" in p:
            sup = p["supersedes"]
            if not (isinstance(sup, dict) and isinstance(sup.get("sha256"), str) and HEX64.match(sup["sha256"])):
                self.err("supersedes", "must be { sha256: <64 hex characters> }")

        claims, corrections = p.get("claims"), p.get("corrections", [])
        if not isinstance(claims, list):
            self.err("claims", "must be a list")
            claims = []
        if not isinstance(corrections, list):
            self.err("corrections", "must be a list")
            corrections = []
        claims = [c for c in claims if isinstance(c, dict)] if all(isinstance(c, dict) for c in claims) else self.err("claims", "every entry must be an object") or []
        corrections = [c for c in corrections if isinstance(c, dict)] if all(isinstance(c, dict) for c in corrections) else self.err("corrections", "every entry must be an object") or []

        for name, entries in (("claims", claims), ("corrections", corrections)):
            ids = [c.get("id") for c in entries]
            if any(not is_str(i) for i in ids):
                self.err(name, "every entry needs an id")
            elif ids != sorted(ids):
                self.err(name, "must be sorted by id")
        seen = set()
        for c in claims + corrections:
            if is_str(c.get("id")):
                if c["id"] in seen:
                    self.err(c["id"], "identifier used more than once")
                seen.add(c["id"])
        by_id = {c["id"]: c for c in claims if is_str(c.get("id"))}
        corr_by_id = {c["id"]: c for c in corrections if is_str(c.get("id"))}

        for c in claims:
            at = c.get("id") or "claims[?]"
            self.entry(at, c, CLAIM_FIELDS)
            position = c.get("position")
            if position not in POSITIONS:
                self.err(at, f"position must be one of {POSITIONS}")
            self.sources(at, c.get("sources"), may_be_empty=position == "withdrawn")
            if position == "withdrawn" and not is_str(c.get("caveat")):
                self.err(at, "is withdrawn and gives no reason (caveat)")
            where = c.get("where")
            if not isinstance(where, list):
                self.err(at, "where must be a list (empty when the claim has not been located)")
            else:
                end = -1
                for r in where:
                    if not (isinstance(r, dict) and is_int(r.get("startMs")) and is_int(r.get("endMs")) and 0 <= r["startMs"] < r["endMs"]):
                        self.err(at, "a range needs integers with 0 <= startMs < endMs")
                        continue
                    if r["startMs"] < end:
                        self.err(at, "ranges must be sorted and must not overlap")
                    end = r["endMs"]
                    if duration is not None and r["endMs"] > duration:
                        self.err(at, f"a range ends at {r['endMs']} ms; the file runs {duration} ms")
                    if duration is not None and r["startMs"] == 0 and r["endMs"] >= duration:
                        self.err(at, "a range over the whole file locates nothing; use an empty list")
                if where and duration is None:
                    self.err(at, "has time ranges but edition.durationMs is missing")
            if "whole" in c:
                if c["whole"] is not True:
                    self.err(at, "whole, when present, must be true")
                elif where:
                    self.err(at, "is about the whole file, so where must be empty")
            if "replacedBy" in c:
                target = corr_by_id.get(c["replacedBy"])
                if position != "withdrawn":
                    self.err(at, "has replacedBy but is not withdrawn")
                if target is None:
                    self.err(at, f"replacedBy names {c['replacedBy']!r}, which is not in corrections")
                elif target.get("replaces") != c.get("id"):
                    self.err(at, f"replacedBy names {c['replacedBy']!r}, which does not point back")
            for i, r in enumerate(c.get("related", []) if isinstance(c.get("related", []), list) else [None]):
                here = f"{at}.related[{i}]"
                if not isinstance(r, dict) or r.get("relation") not in RELATIONS or not is_str(r.get("id")):
                    self.err(here, f"needs an id and a relation from {tuple(RELATIONS)}")
                    continue
                if r["id"] in seen:
                    self.err(here, "points at a claim in this same statement; related is for other editions and works")
                for k in ("uri", "edition"):
                    if k in r and not is_uri(r[k]):
                        self.err(here, f"{k} is not an absolute URI")

        for c in corrections:
            at = c.get("id") or "corrections[?]"
            self.entry(at, c, CORRECTION_FIELDS)
            if c.get("position") not in POSITIONS[:3]:
                self.err(at, f"a correction's position must be one of {POSITIONS[:3]}")
            self.sources(at, c.get("sources"), may_be_empty=False)
            target = by_id.get(c.get("replaces"))
            if target is None:
                self.err(at, f"replaces {c.get('replaces')!r}, which is not in claims")
            else:
                if target.get("position") != "withdrawn":
                    self.err(at, f"replaces {c['replaces']!r}, which is not withdrawn")
                if target.get("replacedBy") != c.get("id"):
                    self.err(at, f"replaces {c['replaces']!r}, which does not point back")
            for u in c.get("publishedAt", []) if isinstance(c.get("publishedAt", []), list) else [None]:
                if not is_uri(u):
                    self.err(at, "publishedAt must be a list of absolute URIs")

        summary = p.get("summary")
        counts = {}
        for c in claims:
            if c.get("position") in POSITIONS:
                counts[c["position"]] = counts.get(c["position"], 0) + 1
        if summary != counts:
            self.err("summary", f"says {summary}, the claims count {counts}")
        return claims, corrections

    def related(self, claims, others):
        """Each cross-work link whose edition we were given must name a real claim in the right position."""
        by_edition = {}
        for o in others:
            op = o.get("predicate", {})
            by_edition[op.get("edition", {}).get("url")] = {c.get("id"): c for c in op.get("claims", [])}
        checked = 0
        for c in claims:
            for r in c.get("related", []):
                if not isinstance(r, dict) or r.get("edition") not in by_edition:
                    continue
                checked += 1
                target = by_edition[r["edition"]].get(r.get("id"))
                at = f"{c.get('id')}.related"
                if target is None:
                    self.err(at, f"{r.get('id')!r} is not a claim of {r['edition']}")
                    continue
                want = RELATIONS.get(r.get("relation"))
                if want and target.get("position") != want:
                    self.err(at, f"{r['relation']} points at {r['id']!r}, whose position there is {target.get('position')}")
                if r.get("relation") == "same-as" and target.get("assertion") != c.get("assertion"):
                    self.err(at, f"same-as points at {r['id']!r}, which is worded differently")
        return checked


def report(claims, corrections):
    """Facts a reader should know. None of these is an error."""
    unlocated = [c["id"] for c in claims if c.get("where") == [] and c.get("whole") is not True]
    def human(c):
        return any(isinstance(t, dict) and isinstance(t.get("actor"), dict) and t["actor"].get("type") == "person" for t in c.get("trail", []))
    entries = claims + corrections
    sources = [s for c in entries for s in c.get("sources", []) if isinstance(s, dict) and not s.get("restricted")]
    withdrawn = [c for c in claims if c.get("position") == "withdrawn"]
    return {
        "claims": len(claims),
        "corrections": len(corrections),
        "claimsNotLocatedInTheFile": len(unlocated),
        "claimsAboutTheWholeFile": sum(1 for c in claims if c.get("whole") is True),
        "withdrawnClaims": len(withdrawn),
        "withdrawnClaimsWithACorrection": sum(1 for c in withdrawn if "replacedBy" in c),
        "entriesCheckedByANamedPerson": sum(1 for c in entries if human(c)),
        "entriesWithNoPersonInTheTrail": sum(1 for c in entries if not human(c)),
        "sources": len(sources),
        "sourcesWithoutAnAddress": sum(1 for s in sources if "uri" not in s),
        "crossWorkLinks": sum(len(c.get("related", [])) for c in claims),
    }


def validate(statement, others=()):
    ch = Checker()
    got = ch.statement(statement)
    claims, corrections = got if got else ([], [])
    links_checked = ch.related(claims, others) if got else 0
    rep = report(claims, corrections) if got else {}
    if got:
        rep["crossWorkLinksChecked"] = links_checked
    return ch.errors, rep


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main(argv):
    args = argv[1:]
    file_path, related, positional = None, [], []
    while args:
        a = args.pop(0)
        if a == "--file":
            file_path = args.pop(0)
        elif a == "--related":
            related.append(args.pop(0))
        else:
            positional.append(a)
    if len(positional) != 1:
        sys.exit(__doc__)
    with open(positional[0], encoding="utf-8") as f:
        statement = json.load(f)
    others = []
    for r in related:
        with open(r, encoding="utf-8") as f:
            others.append(json.load(f))
    errors, rep = validate(statement, others)
    if file_path:
        want = [e.get("digest", {}).get("sha256") for e in statement.get("subject") or [] if isinstance(e, dict)]
        got = sha256_file(file_path)
        if got not in want:
            errors.append(f"--file: the file's SHA-256 is {got}; the statement is about {', '.join(map(str, want))}")
        else:
            rep["fileDigestMatches"] = True
    for k, v in rep.items():
        print(f"{k}: {v}")
    if errors:
        print(f"\nINVALID: {len(errors)} error(s)", file=sys.stderr)
        for e in errors:
            print(f"  {e}", file=sys.stderr)
        sys.exit(1)
    print("\nstructure valid (signature not checked; truth of the claims cannot be checked by a program)")


if __name__ == "__main__":
    main(sys.argv)
