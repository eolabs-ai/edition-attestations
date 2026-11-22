"""Run with:  python3 -m unittest discover -s tests -v"""
import copy, hashlib, json, os, subprocess, sys, tempfile, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build  # noqa: E402
import trace as tracer  # noqa: E402
import validate  # noqa: E402

AI = {"name": "a model", "type": "ai-model"}
H = "a" * 64


def minimal():
    """One asserted claim, one withdrawn claim the file still makes, and the correction for it."""
    return {
        "_type": "https://in-toto.io/Statement/v1",
        "subject": [{"name": "film.mp4", "digest": {"sha256": H}}],
        "predicateType": "https://eokyma.com/attestations/claims/v0.2",
        "predicate": {
            "edition": {"publisher": "P", "title": "T", "url": "https://example.org/e/1", "editionNumber": 1, "durationMs": 60000},
            "method": {"uri": "https://example.org/method"},
            "issuedAt": "2026-11-22T00:00:00Z",
            "summary": {"asserted": 1, "withdrawn": 1},
            "claims": [
                {"id": "c1", "assertion": "A.", "position": "asserted", "where": [{"startMs": 1000, "endMs": 5000}],
                 "sources": [{"citation": "Thuc. 1.23.6", "uri": "urn:cts:greekLit:tlg0003.tlg001:1.23.6"}],
                 "trail": [{"at": "2026-11-01", "actor": AI, "action": "checked"}]},
                {"id": "c2", "assertion": "B, citing line 137.", "position": "withdrawn", "where": [{"startMs": 7000, "endMs": 9000}],
                 "sources": [], "caveat": "Wrong line: it is 145.", "replacedBy": "c2r"},
            ],
            "corrections": [
                {"id": "c2r", "assertion": "B, citing line 145.", "position": "asserted", "replaces": "c2", "sources": [{"citation": "Ar. Peace 145"}]},
            ],
        },
    }


def errors(s, others=()):
    return validate.validate(s, others)[0]


class Valid(unittest.TestCase):
    def test_minimal_statement_is_valid(self):
        self.assertEqual(errors(minimal()), [])

    def test_unknown_top_level_fields_are_ignored(self):
        s = minimal()
        s["predicate"]["somethingNew"] = 1
        self.assertEqual(errors(s), [])

    def test_report_states_what_a_reader_should_know(self):
        s = minimal()
        s["predicate"]["claims"][0]["where"] = []
        rep = validate.validate(s)[1]
        self.assertEqual(rep["claimsNotLocatedInTheFile"], 1)
        self.assertEqual(rep["entriesCheckedByANamedPerson"], 0)
        self.assertEqual(rep["sourcesWithoutAnAddress"], 1)


class Invalid(unittest.TestCase):
    def bad(self, mutate, expect, others=()):
        s = minimal()
        mutate(s["predicate"], s)
        got = errors(s, others)
        self.assertTrue(any(expect in e for e in got), f"expected an error containing {expect!r}, got {got}")

    def test_wrong_predicate_type(self):
        self.bad(lambda p, s: s.update(predicateType="https://eokyma.com/attestations/claims/v0.1"), "predicateType")

    def test_subject_needs_a_digest(self):
        self.bad(lambda p, s: s["subject"][0].update(digest={"sha256": "xyz"}), "digest.sha256")

    def test_a_claim_about_the_whole_file_has_no_ranges(self):
        s = minimal()
        s["predicate"]["claims"][0].update(whole=True, where=[])
        errors, rep = validate.validate(s)
        self.assertEqual(errors, [])
        self.assertEqual(rep["claimsAboutTheWholeFile"], 1)
        self.assertEqual(rep["claimsNotLocatedInTheFile"], 0)
        self.bad(lambda p, s: p["claims"][0].update(whole=True), "where must be empty")
        self.bad(lambda p, s: p["claims"][0].update(whole=False, where=[]), "must be true")

    def test_subject_must_not_be_empty(self):
        self.bad(lambda p, s: s.update(subject=[]), "at least one entry")

    def test_one_subject_per_encoding_is_allowed(self):
        s = minimal()
        s["subject"].append({"name": "track.flac", "digest": {"sha256": "c" * 64}})
        self.assertEqual(validate.validate(s)[0], [])

    def test_two_subjects_must_differ(self):
        self.bad(lambda p, s: s["subject"].append(dict(s["subject"][0])), "share a")

    def test_summary_must_match_the_claims(self):
        self.bad(lambda p, s: p.update(summary={"asserted": 2}), "summary")

    def test_duplicate_identifier(self):
        self.bad(lambda p, s: p["corrections"][0].update(id="c1"), "more than once")

    def test_claims_must_be_sorted(self):
        self.bad(lambda p, s: p["claims"].reverse(), "sorted by id")

    def test_unknown_position(self):
        self.bad(lambda p, s: p["claims"][0].update(position="verified"), "position must be one of")

    def test_asserted_claim_without_sources(self):
        self.bad(lambda p, s: p["claims"][0].update(sources=[]), "has no sources")

    def test_withdrawn_claim_without_a_reason(self):
        self.bad(lambda p, s: p["claims"][1].pop("caveat"), "gives no reason")

    def test_where_is_required(self):
        self.bad(lambda p, s: p["claims"][0].pop("where"), "where must be a list")

    def test_whole_file_range_locates_nothing(self):
        self.bad(lambda p, s: p["claims"][0].update(where=[{"startMs": 0, "endMs": 60000}]), "whole file")

    def test_range_past_the_end_of_the_file(self):
        self.bad(lambda p, s: p["claims"][0].update(where=[{"startMs": 1000, "endMs": 60001}]), "the file runs")

    def test_overlapping_ranges(self):
        self.bad(lambda p, s: p["claims"][0].update(where=[{"startMs": 1000, "endMs": 5000}, {"startMs": 4000, "endMs": 6000}]), "must not overlap")

    def test_ranges_need_a_duration(self):
        self.bad(lambda p, s: p["edition"].pop("durationMs"), "durationMs is missing")

    def test_replacement_must_exist(self):
        self.bad(lambda p, s: p["claims"][1].update(replacedBy="nope"), "not in corrections")

    def test_replacement_link_must_point_back(self):
        self.bad(lambda p, s: p["corrections"][0].update(replaces="c1"), "does not point back")

    def test_only_a_withdrawn_claim_is_replaced(self):
        self.bad(lambda p, s: p["claims"][0].update(replacedBy="c2r"), "is not withdrawn")

    def test_a_correction_is_not_a_claim_of_the_file(self):
        self.bad(lambda p, s: p["corrections"][0].update(where=[{"startMs": 1, "endMs": 2}]), "unknown field 'where'")

    def test_a_correction_cannot_be_withdrawn(self):
        self.bad(lambda p, s: p["corrections"][0].update(position="withdrawn"), "a correction's position")

    def test_actor_must_say_what_it_is(self):
        self.bad(lambda p, s: p["claims"][0]["trail"][0].update(actor="claude"), "actor must be an object")

    def test_unknown_action(self):
        self.bad(lambda p, s: p["claims"][0]["trail"][0].update(action="approved"), "action must be one of")

    def test_trail_out_of_order(self):
        self.bad(lambda p, s: p["claims"][0]["trail"].append({"at": "2026-10-01", "actor": AI, "action": "verified"}), "dated before")

    def test_source_needs_a_citation(self):
        self.bad(lambda p, s: p["claims"][0].update(sources=[{"uri": "https://example.org"}]), "needs a citation")

    def test_source_uri_must_be_absolute(self):
        self.bad(lambda p, s: p["claims"][0]["sources"][0].update(uri="not a uri"), "not an absolute URI")

    def test_issued_at_must_be_a_utc_time(self):
        self.bad(lambda p, s: p.update(issuedAt="22 Nov 2026"), "issuedAt")

    def test_supersedes_needs_a_digest(self):
        self.bad(lambda p, s: p.update(supersedes={"sha256": "1"}), "supersedes")

    def test_related_is_for_other_works(self):
        self.bad(lambda p, s: p["claims"][0].update(related=[{"relation": "same-as", "id": "c2"}]), "this same statement")


class CrossWork(unittest.TestCase):
    """A later work points at a withdrawal recorded for an earlier one."""

    def later(self, relation="follows-withdrawal", target="c2"):
        s = minimal()
        s["subject"][0]["digest"]["sha256"] = "b" * 64
        p = s["predicate"]
        p["edition"]["url"] = "https://example.org/e/later"
        p["summary"] = {"asserted": 1}
        p["claims"] = [dict(p["claims"][0], id="d1", related=[{"relation": relation, "id": target, "edition": "https://example.org/e/1"}])]
        p.pop("corrections")
        return s

    def test_link_to_a_real_withdrawal(self):
        self.assertEqual(errors(self.later(), [minimal()]), [])
        self.assertEqual(validate.validate(self.later(), [minimal()])[1]["crossWorkLinksChecked"], 1)

    def test_link_to_a_claim_that_does_not_exist(self):
        self.assertTrue(any("is not a claim of" in e for e in errors(self.later(target="zz"), [minimal()])))

    def test_follows_withdrawal_must_point_at_a_withdrawn_claim(self):
        self.assertTrue(any("whose position there is asserted" in e for e in errors(self.later(target="c1"), [minimal()])))

    def test_follows_dispute_must_point_at_a_disputed_claim(self):
        self.assertTrue(any("whose position there is withdrawn" in e for e in errors(self.later(relation="follows-dispute"), [minimal()])))


class WhatTheReportMayClaim(unittest.TestCase):
    """The report must not make a record look better checked than it is."""

    def person(self, action):
        s = minimal()
        s["predicate"]["claims"][0]["trail"] = [{"at": "2026-11-01", "actor": {"name": "A. Reader", "type": "person"}, "action": action}]
        return validate.validate(s)[1]

    def test_a_person_who_only_proposed_a_claim_has_not_checked_it(self):
        for action in ("proposed", "sourced", "locked"):
            self.assertEqual(self.person(action)["entriesCheckedByANamedPerson"], 0, action)
        self.assertEqual(self.person("proposed")["entriesNotCheckedByANamedPerson"], 3)

    def test_a_person_who_checked_a_claim_is_counted(self):
        for action in ("checked", "verified", "contested", "refused"):
            self.assertEqual(self.person(action)["entriesCheckedByANamedPerson"], 1, action)

    def test_a_link_whose_target_was_not_supplied_is_reported_as_not_checked(self):
        s = CrossWork().later()
        s["predicate"]["claims"][0]["related"].append({"relation": "same-as", "id": "invented", "edition": "https://example.org/e/nowhere"})
        errs, rep = validate.validate(s, [minimal()])
        self.assertEqual(errs, [])
        self.assertEqual((rep["crossWorkLinksChecked"], rep["crossWorkLinksNotChecked"]), (1, 1))

    def run_cli(self, statement, *args):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "s.json")
            with open(path, "w") as f:
                f.write(statement if isinstance(statement, str) else json.dumps(statement))
            return subprocess.run([sys.executable, os.path.join(ROOT, "tools", "validate.py"), path, *args], capture_output=True, text=True)

    def test_an_unchecked_link_is_announced_and_can_be_made_an_error(self):
        s = CrossWork().later()
        r = self.run_cli(s)
        self.assertEqual(r.returncode, 0)
        self.assertIn("NOT CHECKED: 1 cross-work link", r.stdout)
        r = self.run_cli(s, "--require-links")
        self.assertEqual(r.returncode, 1)
        self.assertIn("could not be checked", r.stderr)

    def test_a_key_given_twice_is_refused(self):
        text = json.dumps(minimal()).replace('"issuedAt"', '"issuedAt": "2026-01-01T00:00:00Z", "issuedAt"', 1)
        r = self.run_cli(text)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("appears twice", r.stderr)

    def test_time_ranges_nobody_compared_with_the_file(self):
        s = minimal()
        self.assertEqual(validate.validate(s)[1]["howTimeRangesWereFound"], "not stated")
        s["predicate"]["locating"] = {"method": "Computed from the edit timeline.", "by": AI}
        errs, rep = validate.validate(s)
        self.assertEqual(errs, [])
        self.assertFalse(rep["timeRangesComparedWithTheFileByAPerson"])
        s["predicate"]["locating"]["confirmedBy"] = AI
        self.assertTrue(any("must be a person" in e for e in errors(s)))
        s["predicate"]["locating"]["confirmedBy"] = {"name": "A. Reader", "type": "person"}
        self.assertTrue(validate.validate(s)[1]["timeRangesComparedWithTheFileByAPerson"])


class FileDigest(unittest.TestCase):
    def test_file_digest_is_checked(self):
        with tempfile.TemporaryDirectory() as d:
            media, st = os.path.join(d, "film.mp4"), os.path.join(d, "s.json")
            with open(media, "wb") as f:
                f.write(b"the film")
            s = minimal()
            s["subject"][0]["digest"]["sha256"] = hashlib.sha256(b"the film").hexdigest()
            with open(st, "w") as f:
                json.dump(s, f)
            run = lambda: subprocess.run([sys.executable, os.path.join(ROOT, "tools", "validate.py"), st, "--file", media], capture_output=True, text=True)
            self.assertEqual(run().returncode, 0)
            with open(media, "ab") as f:
                f.write(b"!")
            r = run()
            self.assertEqual(r.returncode, 1)
            self.assertIn("the statement is about", r.stderr)


class Build(unittest.TestCase):
    """The join between the publisher's export and the bench is by id and refuses on disagreement."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        d = self.d = self.tmp.name
        os.mkdir(os.path.join(d, "eokyma-export"))
        self.export = {
            "_type": "https://in-toto.io/Statement/v1", "subject": [{"name": "film.mp4", "digest": {"sha256": H}}],
            "predicateType": build.PREDICATE_TYPE,
            "predicate": {"edition": {"publisher": "P", "title": "T", "url": "https://example.org/e/1", "editionNumber": 1}, "issuedAt": "2026-11-22T00:00:00Z",
                          "claims": [{"id": "c1", "revision": "r1", "assertion": "A.", "position": "asserted"}, {"id": "c2", "revision": "r2", "assertion": "B 137.", "position": "withdrawn"}]},
        }
        t = json.dumps([{"at": "2026-11-01", "actor": "claude", "action": "proposed", "note": "x"}])
        self.rows = [
            {"id": "c1", "assertion": "A.", "cite": "Thuc. 1.1", "ctype": "text", "status": "verified", "place_id": None, "autopsy": None, "trail": t},
            {"id": "c2", "assertion": "B 137.", "cite": "Ar. Peace 137", "ctype": "text", "status": "refused", "place_id": None, "autopsy": "Wrong line.", "trail": t},
            {"id": "c2r", "assertion": "B 145.", "cite": "Ar. Peace 145", "ctype": "text", "status": "verified", "place_id": None, "autopsy": None, "trail": t},
        ]
        self.files = {"edition.json": {"durationMs": 60000, "method": {"uri": "https://example.org/m"}}, "replacements.json": {"c2": "c2r"},
                      "anchors.json": {"claims": {"c1": [{"startMs": 1000, "endMs": 2000}]}}}
        self.actors = {"claude": AI}

    def tearDown(self):
        self.tmp.cleanup()

    def run_build(self):
        with open(os.path.join(self.d, "eokyma-export", "claims.statement.json"), "w") as f:
            json.dump(self.export, f)
        with open(os.path.join(self.d, "bench-rows.raw.json"), "w") as f:
            json.dump(self.rows, f)
        for name, content in self.files.items():
            with open(os.path.join(self.d, name), "w") as f:
                json.dump(content, f)
        return build.build(self.d, self.actors)

    def test_builds_a_valid_statement(self):
        s = self.run_build()
        self.assertEqual(errors(s), [])
        self.assertEqual([c["id"] for c in s["predicate"]["claims"]], ["c1", "c2"])
        self.assertEqual([(c["id"], c["replaces"]) for c in s["predicate"]["corrections"]], [("c2r", "c2")])
        self.assertEqual(s["predicate"]["claims"][1]["where"], [])

    def test_refuses_a_claim_the_export_lists_twice(self):
        self.export["predicate"]["claims"].append(dict(self.export["predicate"]["claims"][0]))
        with self.assertRaisesRegex(build.Refuse, "c1: appears more than once in the publisher's export"):
            self.run_build()

    def test_refuses_a_bench_row_listed_twice(self):
        self.rows.append(dict(self.rows[0]))
        with self.assertRaisesRegex(build.Refuse, "c1: appears more than once in the bench rows"):
            self.run_build()

    def test_refuses_an_input_object_with_the_same_key_twice(self):
        self.run_build()
        with open(os.path.join(self.d, "replacements.json"), "w") as f:
            f.write('{"c2": "c2r", "c2": "other"}')
        with self.assertRaisesRegex(build.Refuse, "replacements.json: the same key appears twice"):
            build.build(self.d, self.actors)

    def test_refuses_when_the_wording_differs(self):
        self.rows[0]["assertion"] = "A, more or less."
        with self.assertRaisesRegex(build.Refuse, "word this claim differently"):
            self.run_build()

    def test_refuses_when_the_position_differs(self):
        self.rows[0]["status"] = "contested"
        with self.assertRaisesRegex(build.Refuse, "the edition says asserted, the bench says disputed"):
            self.run_build()

    def test_refuses_a_pinned_claim_the_bench_does_not_know(self):
        self.rows.pop(0)
        with self.assertRaisesRegex(build.Refuse, "absent from the bench"):
            self.run_build()

    def test_refuses_a_bench_claim_that_is_neither_pinned_nor_a_correction(self):
        self.files["replacements.json"] = {}
        with self.assertRaisesRegex(build.Refuse, "not named as a correction"):
            self.run_build()

    def test_refuses_an_actor_nobody_has_identified(self):
        self.actors = {}
        with self.assertRaisesRegex(build.Refuse, "say who or what it is"):
            self.run_build()

    def test_replacement_is_never_guessed_from_the_id(self):
        # c2r exists on the bench, but without an explicit entry it is not treated as the correction of c2.
        self.files["replacements.json"] = {}
        self.rows.pop(2)
        s = self.run_build()
        self.assertNotIn("replacedBy", s["predicate"]["claims"][1])


class Examples(unittest.TestCase):
    """The committed examples are exactly what the tools produce, and they are valid."""

    def load(self, name):
        with open(os.path.join(ROOT, "examples", name, "claims.statement.json"), encoding="utf-8") as f:
            return json.load(f)

    def actors(self):
        with open(os.path.join(ROOT, "tools", "actors.json"), encoding="utf-8") as f:
            return {k: v for k, v in json.load(f).items() if not k.startswith("_")}

    def test_examples_rebuild_identically(self):
        for name in ("voyage-432bc", "voyage-432bc-remake", "last-autumn"):
            self.assertEqual(build.build(os.path.join(ROOT, "examples", name), self.actors()), self.load(name), name)

    def test_examples_are_valid_and_their_cross_work_links_hold(self):
        voyage, autumn = self.load("voyage-432bc"), self.load("last-autumn")
        self.assertEqual(errors(voyage), [])
        errs, rep = validate.validate(autumn, [voyage])
        self.assertEqual(errs, [])
        self.assertEqual(rep["crossWorkLinksChecked"], rep["crossWorkLinks"])
        self.assertEqual(rep["crossWorkLinks"], 2)

    def test_the_remade_film_shows_no_withdrawn_claim_and_points_back_at_each_one_it_corrects(self):
        voyage, remake = self.load("voyage-432bc"), self.load("voyage-432bc-remake")
        errs, rep = validate.validate(remake, [voyage])
        self.assertEqual(errs, [])
        self.assertEqual(rep["withdrawnClaims"], 0)
        self.assertEqual((rep["crossWorkLinks"], rep["crossWorkLinksChecked"]), (11, 11))
        self.assertNotEqual(remake["subject"], voyage["subject"])

    def test_the_publisher_export_and_the_statement_agree_claim_by_claim(self):
        for name in ("voyage-432bc", "voyage-432bc-remake", "last-autumn"):
            with open(os.path.join(ROOT, "examples", name, "eokyma-export", "claims.statement.json"), encoding="utf-8") as f:
                export = json.load(f)
            s = self.load(name)
            self.assertEqual(export["subject"], s["subject"])
            # A sealed edition may pin claims the file turned out not to make; those are listed, with reasons, and left out.
            path = os.path.join(ROOT, "examples", name, "not-in-file.json")
            left_out = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
            self.assertEqual([(c["id"], c["revision"], c["assertion"], c["position"]) for c in export["predicate"]["claims"] if c["id"] not in left_out],
                             [(c["id"], c["revision"], c["assertion"], c["position"]) for c in s["predicate"]["claims"]])


class MusicExample(unittest.TestCase):
    """A release in three tracks: each statement covers two encodings and is valid; its claims are the bench's."""

    def test_track_statements_are_valid_and_match_the_bench(self):
        d = os.path.join(ROOT, "examples", "handel-air")
        rows = {r["id"]: r for r in json.load(open(os.path.join(d, "bench-rows.raw.json"), encoding="utf-8"))}
        tracks = json.load(open(os.path.join(d, "tracks.json"), encoding="utf-8"))["tracks"]
        for slug, t in tracks.items():
            s = json.load(open(os.path.join(d, "tracks", slug + ".claims.statement.json"), encoding="utf-8"))
            errs, rep = validate.validate(s)
            self.assertEqual(errs, [], slug)
            self.assertEqual(rep["claimsNotLocatedInTheFile"], 0)
            self.assertEqual(sorted((e["name"], e["digest"]["sha256"]) for e in s["subject"]), sorted((f["name"], f["sha256"]) for f in t["files"]))
            claims = {c["id"]: c for c in s["predicate"]["claims"]}
            self.assertEqual(sorted(claims), sorted(list(t["claims"]) + t["whole"]))
            for cid, c in claims.items():
                self.assertEqual(c["assertion"], rows[cid]["assertion"])
                self.assertEqual(c["position"], build.POSITION[rows[cid]["status"]])
                self.assertEqual(c.get("whole", False), cid in t["whole"])
                if cid in t["claims"]:
                    self.assertEqual(c["where"], build.merge(t["claims"][cid]))


class Reader(unittest.TestCase):
    """The reader page is exactly what tools/reader.py makes from the committed statements."""

    def test_the_committed_page_is_current(self):
        ex = os.path.join(ROOT, "examples")
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "reader.py"), "--media", os.path.join(ROOT, "demo", "media.json"),
                            "--checks", os.path.join(ex, "spot-check-2026-11-22.json"),
                            os.path.join(ex, "voyage-432bc", "claims.statement.json"), os.path.join(ex, "last-autumn", "claims.statement.json")],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        with open(os.path.join(ROOT, "demo", "reader.html"), encoding="utf-8") as f:
            self.assertEqual(r.stdout, f.read())
        self.assertIn("cl-voyage-001r", r.stdout)

    def test_no_page_from_an_invalid_statement(self):
        with tempfile.TemporaryDirectory() as d:
            s = minimal()
            s["predicate"]["summary"] = {"asserted": 2}
            path = os.path.join(d, "s.json")
            with open(path, "w") as f:
                json.dump(s, f)
            r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "reader.py"), path], capture_output=True, text=True)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("no page built", r.stderr)


class Signed(unittest.TestCase):
    """A local signature: the committed envelope verifies, and a changed payload or another key does not."""

    DSSE = os.path.join(ROOT, "tools", "dsse.py")
    PUB = os.path.join(ROOT, "keys", "draft-2026-11-22.pub.pem")
    ENV = os.path.join(ROOT, "signed", "last-autumn.claims.dsse.json")

    def verify(self, env, key=None):
        return subprocess.run([sys.executable, self.DSSE, "verify", "--key", key or self.PUB, env, "--related",
                               os.path.join(ROOT, "examples", "voyage-432bc", "claims.statement.json"), "--require-links"], capture_output=True, text=True)

    def test_the_committed_envelope_verifies_and_holds_the_committed_statement(self):
        import base64
        r = self.verify(self.ENV)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("signature valid", r.stdout)
        with open(self.ENV) as f, open(os.path.join(ROOT, "examples", "last-autumn", "claims.statement.json"), "rb") as g:
            self.assertEqual(base64.b64decode(json.load(f)["payload"]), g.read())

    def test_a_changed_payload_is_refused(self):
        import base64
        with open(self.ENV) as f:
            env = json.load(f)
        env["payload"] = base64.b64encode(base64.b64decode(env["payload"]).replace(b"Peace 145", b"Peace 137", 1)).decode()
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "e.json")
            with open(path, "w") as f:
                json.dump(env, f)
            r = self.verify(path)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("SIGNATURE INVALID", r.stderr)

    def test_another_key_is_refused_and_a_fresh_signature_round_trips(self):
        with tempfile.TemporaryDirectory() as d:
            key, pub, env = (os.path.join(d, n) for n in ("k.pem", "p.pem", "e.json"))
            subprocess.run(["openssl", "ecparam", "-name", "prime256v1", "-genkey", "-noout", "-out", key], check=True, capture_output=True)
            subprocess.run(["openssl", "ec", "-in", key, "-pubout", "-out", pub], check=True, capture_output=True)
            self.assertNotEqual(self.verify(self.ENV, pub).returncode, 0)
            signed = subprocess.run([sys.executable, self.DSSE, "sign", "--key", key, os.path.join(ROOT, "examples", "last-autumn", "claims.statement.json")], capture_output=True, text=True, check=True)
            with open(env, "w") as f:
                f.write(signed.stdout)
            self.assertEqual(self.verify(env, pub).returncode, 0)


class Trace(unittest.TestCase):
    """The one end-to-end case: a withdrawn citation in one film, its correction, and the later film that follows it."""

    def test_kantharos_correction_travels_from_one_film_to_the_next(self):
        ex = Examples()
        out = "\n".join(tracer.trace("cl-voyage-001", [ex.load("voyage-432bc"), ex.load("last-autumn")]))
        self.assertIn("position  withdrawn", out)
        self.assertIn("Peace 145", out)
        self.assertIn("not in the file", out)
        self.assertIn("follows-withdrawal  cl-lastautumn-kantharos-named", out)

    def test_unknown_claim(self):
        self.assertIsNone(tracer.trace("nope", [minimal()]))


if __name__ == "__main__":
    unittest.main()
