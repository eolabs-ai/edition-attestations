# edition-attestations

Draft. **Nothing here is signed under a published identity or logged.** One statement carries a
local draft signature, to show the mechanism (see `keys/README.md`).

A published film or essay makes factual claims. Some turn out to be wrong after publication, and later works repeat or
correct them. This repository is a format, and worked examples (two films, one of them in two files, and a music release), for one question:

> How can a publication stay accountable for its claims after it is published, when those claims are challenged,
> corrected, or reused in later works?

The format is a record, bound to one exact published file, of which claims the file makes and where, which sources
each rests on, how each was checked and by what, the publisher's position on each at a stated date, and what the
publisher says in place of a claim it has withdrawn. It is an in-toto statement, so standard supply-chain tools
(`cosign`, Sigstore) can sign and verify it.

## One correction, followed end to end

An 11-hour film shows a placard citing Aristophanes, *Peace* 137, as the earliest text to name the harbour Kantharos.
A check against the Greek found that line 137 is about feeding a beetle; the harbour is named at line 145. The film
was not re-rendered at the time, so that file still shows 137. The record keeps the claim, marks it withdrawn, gives the reason,
and gives the correction. Six weeks later the film was remade; the new file shows 145 and points back at the withdrawal. A later film touches the same fact, cites 145, and points back at the withdrawal.

```
$ python3 tools/trace.py cl-voyage-001 examples/*/claims.statement.json
Sail Through One Real Day in 432 BC … (edition 2)
  in file   0:09:16–0:18:07, 0:23:45–0:23:54, 0:25:03–0:29:55
  claim     The earliest literary witness in our source corpus that names Kantharos is Aristophanes, Peace 137.
  position  withdrawn as of 2026-10-11
  reason    Wrong line: Peace 137 does not name Kantharos; line 145 does. …
  instead   … Aristophanes, Peace 145.  (cl-voyage-001r; not in the file)
            source: Aristophanes, Peace 145  https://scaife.perseus.org/reader/urn:cts:greekLit:tlg0019.tlg005.perseus-grc2:145/

later: Sail Through One Real Day in 432 BC … (edition 3)
  follows-withdrawal  cl-voyage-001r  at 0:57:34–0:59:08, 1:01:05–1:03:16, …

later: The Last Autumn Before the War: Did Thucydides Say War Was Inevitable? (edition 3)
  follows-withdrawal  cl-lastautumn-kantharos-named  at 0:01:51–0:02:06
```

## The same correction, as a reader meets it

Open `demo/reader.html` in a browser (it is one file; the films play from the publisher's site). Play the voyage
film at 0:12:00: the page shows the Kantharos claim as withdrawn, with the reason and what the publisher says
instead, and offers the moment in the later film that takes it up, which links back. The page is built by
`tools/reader.py` from the two statements and nothing else. It has been run in one desktop browser by an AI model;
no reader has used it, so whether it helps anyone is untested.

## What this is not

- **Not proof that a claim is true.** A signature will show who said what about which file, and when.
- **Not independent review.** Every check recorded in the examples was made by an AI system run by the publisher.
  No accountable human reviewer is recorded for any claim, and the record says so (`actor.type`). The validator
  prints the count.
- **Not automatic.** The links between a withdrawal in one work and a claim in a later one were written by hand.
  Nothing here works out which later claims depend on a withdrawn one.
- **Not new machinery.** Hashes, in-toto and Sigstore are existing tools. See `RELATED.md` for the neighbouring work
  and how this differs.

## Contents

- `SPEC.md` — the format (v0.2 draft). Start with "Two facts that must not be confused".
- `RELATED.md` — related work.
- `tools/build.py` — joins the publisher's export with the claims bench, by claim id, and refuses on any disagreement.
- `tools/validate.py` — checks a statement; standard library only.
- `tools/trace.py` — follows one claim across statements.
- `tools/reader.py`, `demo/reader.html` — a page that plays a film and shows what it is claiming at that moment.
- `examples/spot-check-2026-11-22.json` — ten claim locations compared with the published files by an AI model, with
  what it found. Awaiting a person: the same ten are a check sheet inside the reader page.
- `tools/dsse.py`, `keys/`, `signed/` — sign a statement with a local key and verify it; nothing is written to a
  public log.
- `docs/LITERATURE-ANALYSIS.md`, `docs/sources/` — what about ten primary texts say on withdrawal and later
  works, with quoted reading notes, and the one-sentence contribution that is left to claim.
- `docs/MODEL.md` — a model of correction obligations: relationships between occurrences, editorial dispositions,
  and nine properties. Draft, outside the format.
- `docs/PREREGISTRATION.md` — protocol for a pilot on whether independent reviewers agree. Draft, not frozen.
- `docs/LITERATURE.md`, `docs/DEPENDENCY.md` — earlier passes, superseded in part.
- `tests/` — `python3 -m unittest discover -s tests -v`
- `examples/voyage-432bc/` — an 11-hour film whose file shows 11 claims the publisher has withdrawn.
- `examples/voyage-432bc-remake/` — the same film remade (edition 3, a new file): it shows the corrected citations, and
  11 of its claims point back at the withdrawals in the earlier file.
- `examples/last-autumn/` — a 70-minute film, *The Last Autumn Before the War*, edition 3; two of its claims point
  back at withdrawals in the voyage film.

- `examples/handel-air/` — a music release in three tracks (Handel's Air, clean, worn and as a loop): what a claim
  means for a work with no words. See its own README.

Each film example folder holds the inputs and the built statement:

| File | What it is |
|---|---|
| `eokyma-export/claims.statement.json` | What the publisher's site exports for the live edition: file digest, edition, pinned claims, positions. |
| `eokyma-export/provenance.statement.json` | How the file was produced (SLSA provenance v1). |
| `bench-rows.raw.json` | The claims bench rows: how each claim was checked. |
| `anchors.json` | Where in the file each claim is made, with the method and its limits. |
| `replacements.json`, `links.json`, `source-uris.json` | Explicit links: withdrawn claim → correction; claim → earlier work; citation → stable address. |
| `not-in-file.json` | Bench claims for this work that the file does not make, each with the reason. Left out of the statement. |
| `claims.statement.json` | The statement built from the above. This is the file that would be signed. |

## Check it yourself

```
python3 tools/validate.py examples/voyage-432bc/claims.statement.json
python3 tools/validate.py examples/last-autumn/claims.statement.json --related examples/voyage-432bc/claims.statement.json --require-links
python3 tools/validate.py <statement> --file <the published video file>     # also checks the file's SHA-256
python3 tools/validate.py examples/handel-air/tracks/air.claims.statement.json
```

The validator prints what a reader should know before relying on a statement, then any errors:

| | Voyage film (original file) | Voyage film (remade, edition 3) | Last Autumn (edition 3) |
|---|---|---|---|
| Claims the file makes | 34 | 34 | 86 |
| Located in the file | 34 | 34 | 86 |
| Withdrawn, and still shown by the file | 11, each with a correction | 0 | 0 |
| Entries checked by a named person | 0 of 45 | 0 of 34 | 0 of 86 |
| Sources with a stable address | 44 of 45 | 34 of 34 | 197 of 198 |
| Links to an earlier work, checked against its statement | 0 | 11 of 11 | 2 of 2 |
| Time ranges compared with the file by a person | no | no | no |

These are counts of what the record contains. A located claim is one with a time range, not one whose range has been
watched; a source with an address is one that can be opened, not one that has been shown to say what the claim says.
Without `--related`, the validator still passes a statement and says how many links it could not check; with
`--require-links` an unchecked link is an error. The builder refuses an input that lists a claim twice.

## Known limits of the examples

- **Time ranges were computed, not watched.** For the voyage film they come from running the film's own placard
  code every half second; for *Last Autumn* from matching each claim against the narration lines and overlays of the
  final cut. Both were done by an AI model and neither has been checked by a person against the video. Each
  `anchors.json` states its method.
- **A placard's range is the time it is drawn at half strength or more.** That is the definition the voyage ranges
  use, in both files. A placard fades in and out and can be read outside its range: a first comparison with the
  original file found one readable at least 10 seconds before its range begins. The ranges were not widened.
- **That comparison also found one claim worded more broadly than the film, since corrected.** *Last Autumn* says
  "holy Sounion, the cape of Athens" and shows Odyssey 3.278; edition 2's record added what Apollo did there to
  Menelaus' helmsman, which the film neither says nor shows. On 28 November 2026 the claim was narrowed on the bench
  and published as edition 3 (same file); the other half is a separate bench claim, listed in `not-in-file.json`.
  The ten checks in `examples/spot-check-2026-11-22.json` were made against edition 2.
- **Claims the files do not make were taken out.** 13 voyage placards are never drawn legibly by that computation
  (5 of them among the 16 withdrawn on the bench), and 33 *Last Autumn* claims are research the narration never
  states. Each is listed with its reason in `not-in-file.json` and left out of the statement. The decision rests on
  the same unwatched computation, so a claim could have been removed wrongly.
- **The voyage film's sealed edition still pins all 47 claims to the whole film.** A sealed edition cannot be edited,
  so for that file the statement is built from the edition plus `anchors.json` and `not-in-file.json`. *Last Autumn*
  edition 3 carries its time ranges itself; `anchors.json` there records how they were found.
- **The date of a position is the edition's publication date** on the publisher's site, not the day each check was
  made. The trail carries the dates of the checks.
- **One voyage source has no address** (Stephanus of Byzantium): no open edition with a stable citation
  address was found.
- **Nobody has watched the remade file.** Its time ranges come from the same kind of computation, and its placards
  show place, author, work, passage and date without the words "earliest witness", so each is recorded under a bench
  claim worded more strongly than the screen. A check of the published file's
  frames by an AI model found that it was rendered with the departure time the ranges assume. See its `anchors.json`.
- **The media files are not in this repository.** `--file` needs the published file from the edition's page.

Licence: Apache-2.0.
