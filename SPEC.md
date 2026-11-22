# Claims attestation for published editions — v0.2 (draft)

Status: **draft, unpublished, unsigned.** Predicate type: `https://eokyma.com/attestations/claims/v0.2`

## What this is

A published film, essay or other work makes factual claims. After publication some of them turn out to be wrong, and
later works repeat or correct them. This format lets a publisher state, in a signed and machine-readable record bound
to one exact published file:

- which claims **that file makes**, and where in it,
- which sources each claim rests on, and what checking was done, by whom or by what,
- the publisher's **position** on each claim at a stated date: still asserted, qualified, disputed or withdrawn,
- what the publisher says **instead** of a withdrawn claim,
- how a claim relates to a withdrawal or dispute recorded for an **earlier work**.

It is an [in-toto Statement v1](https://github.com/in-toto/attestation/blob/main/spec/v1/statement.md) with a new
predicate. Existing tools (`cosign`, `in-toto`) can sign it, log it and verify the signature without knowing the
predicate.

## Two facts that must not be confused

1. **What the file says.** A file is fixed. If a film cites the wrong line of a play, that file cites the wrong line
   for ever. Listing a claim under `claims` states that the file makes it.
2. **What the publisher now maintains.** This can change. A `position` is the publisher's stance on a claim at
   `issuedAt`. Withdrawing a claim does not remove it from the file, so it does not remove it from `claims`.

Consequences:

- A withdrawn claim that the file still makes stays in `claims`, with `position: "withdrawn"`, the reason, and where
  it occurs, so a reader of that file can be warned at that moment.
- A corrected wording that the file does **not** contain is never listed as a claim of the file. It goes in
  `corrections`.
- When the publisher's position changes and the file does not, the publisher issues a **new statement over the same
  subject** with a later `issuedAt` and a `supersedes` pointer. Nothing is edited in place.
- When the file changes, it is a new edition with a new digest and its own statement.

## What it does and does not prove

A valid signature proves that **the named signer said this about this exact file at that time**. It does not prove
the claims are true, and it does not prove that the checking in a `trail` took place: a trail is the publisher's own
record. What the format adds is that the record is specific enough to be repeated. A reader can open each cited
passage and redo the check.

It says nothing about reproducibility. A separate provenance statement (see "Companion statement") records how the
file was produced; the file cannot, in general, be rebuilt bit for bit.

## Statement

```json
{
  "_type": "https://in-toto.io/Statement/v1",
  "subject": [{ "name": "<file name>", "digest": { "sha256": "<hex>" } }],
  "predicateType": "https://eokyma.com/attestations/claims/v0.2",
  "predicate": { "edition": {}, "method": {}, "issuedAt": "", "summary": {}, "claims": [], "corrections": [] }
}
```

`subject` MUST contain at least one entry: the published primary file with its SHA-256 digest. When the same edition
is published in more than one encoding (a music release as MP3 and FLAC, say), `subject` holds one entry per encoding.
The statement then says the same thing about each of them, so every time range MUST hold for every encoding. A
re-encoding that changes what is seen or heard, or its timing, is a new edition.

## Predicate

| Field | Required | Meaning |
|---|---|---|
| `edition.publisher` | yes | Who publishes the edition. |
| `edition.title` | yes | Title as published. |
| `edition.url` | yes | The edition's permanent URL. |
| `edition.editionNumber` | yes | Integer. A changed file is a new edition with a new statement. |
| `edition.durationMs` | for timed media | Length of the file. Time ranges are checked against it. |
| `edition.releaseHash` | no | SHA-256 of the publisher's sealed release manifest. |
| `edition.publishedAt` | no | When this edition was published (RFC 3339, `Z`). |
| `edition.alsoPublishedAt` | no | Other places the same work appears. Not covered by the digest. |
| `method.uri` | yes | A public description of how claims are checked. |
| `method.summary` | no | One or two sentences. |
| `issuedAt` | yes | The moment at which the positions below are the publisher's (RFC 3339, `Z`). |
| `locating` | no | How the time ranges in `where` were found: `{ "method", "by", "confirmedBy" }`. `method` is a sentence or two, `by` an actor (see Trail). `confirmedBy`, a `person` actor, is present only when that person has compared the ranges with the published file. Without it, a reader should take the ranges as not compared with the file by anyone accountable. |
| `supersedes` | no | `{ "sha256": "<hex>" }`: digest of the earlier statement over the same subject that this one replaces. |
| `summary` | yes | Count of `claims` per `position`. MUST equal the counts in `claims`. |
| `claims` | yes | Every claim **the file makes** that the publisher answers for, sorted by `id`. |
| `corrections` | no | Claims the publisher makes in place of withdrawn ones, which the file does **not** contain. Sorted by `id`. |

Parsing rule: a consumer MUST ignore fields it does not know, and a producer MUST NOT change the meaning of an
existing field within a major version (the in-toto "monotonic" principle).

### A claim

| Field | Required | Meaning |
|---|---|---|
| `id` | yes | The publisher's identifier for the claim, that is, for the proposition. Stable across editions, statements and works, and the same in every system the publisher runs. A corrected wording asserts something else, so it is a different claim with its own `id`, linked by `replacedBy` / `replaces`. Unique within the statement (claims and corrections together). |
| `idNamespace` | no | The naming scheme `id` belongs to, when the publisher has more than one. |
| `revision` | no | The publishing system's internal identifier for the record it pinned. Informative. |
| `uri` | no | A public page for the claim. |
| `assertion` | yes | The claim in one or two plain sentences. |
| `kind` | no | Publisher's category, e.g. `text`, `reception`, `chronology`. |
| `position` | yes | The publisher's stance at `issuedAt`: one of the four values below. |
| `where` | yes | Where the file makes the claim: a list of `{ "startMs", "endMs" }` ranges from the start of the file, sorted, not overlapping. An **empty list** means the publisher has not located the claim. |
| `whole` | no | `true` when the claim is about the entire file and no part of it more than another: how a recording was made, which samples it uses, its tempo. `where` MUST then be empty. Not a substitute for locating a claim that is made at a particular moment. |
| `sources` | yes | One entry per cited source (see below). May be empty only for a `withdrawn` claim. |
| `trail` | no | Ordered history of the checking (see below). |
| `place` | no | URI of a place the claim is about. |
| `caveat` | if withdrawn | What a reader should know before relying on the claim. For a withdrawn claim: why it was withdrawn. |
| `replacedBy` | no | For a `withdrawn` claim: the `id` of the entry in `corrections` that the publisher makes in its place. |
| `related` | no | Links to claims in **other** editions or works (see below). |

A range that covers the whole file locates nothing and MUST NOT be used; use an empty list, with `whole: true` when
the claim really is about all of it. Time ranges correspond to
W3C Media Fragments (`#t=<start>,<end>` in seconds), so a claim can be expressed as a
[Web Annotation](https://www.w3.org/TR/annotation-model/) with a `FragmentSelector`. Selectors for text spans and
image regions are not defined yet.

### Works without words

A piece of music states nothing in words, and still rests on decisions that can be checked: which page the notes were
read from, which reading was taken where the page is unclear, what was added that no source prints, what was done to
the sound. For such a file, "the file makes the claim" means that the claim describes what is heard there. A claim is
located where the decision is audible (the bars with a doubtful note, the repeat whose scoring is the publisher's own)
and marked `whole` when it holds for everything heard. See `examples/handel-air/`.

### Position

| Value | Meaning |
|---|---|
| `asserted` | The publisher makes the claim without reservation. |
| `qualified` | The publisher makes the claim with a stated reservation (an interpretation, a debated reading, a partial check). |
| `disputed` | Sources or scholars disagree, and the publisher says so. |
| `withdrawn` | The file makes the claim and the publisher **no longer does**. `caveat` says why. |

A position is the publisher's stance. It is never a statement that the claim is true or independently verified.

### A correction

A correction is what the publisher says in place of a withdrawn claim. The file does not contain it, so it has no
`where`.

| Field | Required | Meaning |
|---|---|---|
| `id`, `idNamespace`, `uri`, `assertion`, `kind`, `sources`, `trail`, `place`, `caveat` | as for a claim | `sources` MUST NOT be empty. |
| `replaces` | yes | The `id` of the withdrawn claim in `claims`. That claim's `replacedBy` MUST point back. |
| `position` | yes | `asserted`, `qualified` or `disputed`. |
| `publishedAt` | no | URIs where the publisher has published the correction (an errata page, a later edition). |

### A source

Either `{ "id": "...", "restricted": true }` (the publisher cites a source it does not show publicly), or:

| Field | Required | Meaning |
|---|---|---|
| `citation` | yes | The citation as a reader would write it, to the passage (e.g. `Thuc. 1.138.6`). |
| `uri` | no | A stable address for the passage. For classical texts, a CTS URN or a reader URL built on one. |
| `id`, `title`, `author`, `publisher` | no | Identification of the source. |
| `relationship` | no | `supports`, `challenges` or `context`. |
| `explanation` | no | How the source bears on the claim. |

### Trail

Each entry: `at` (date), `actor`, `action`, and optionally `verdict` and `note`.

`actor` is an object: `{ "name": "...", "type": "..." }`, where `type` is one of:

| Type | Meaning |
|---|---|
| `person` | A named human who is accountable for the entry. |
| `organisation` | An institution acting as such. |
| `program` | Deterministic software (a script, a string search). |
| `ai-model` | A language model or other AI system, whoever ran it. |

An entry made by an AI system MUST say so. A claim counts as checked by a person only when its trail has a `checked`,
`verified`, `contested` or `refused` entry whose actor is a `person`. A person who proposed, sourced or locked a claim
has not thereby checked it. A trail without such an entry has not been reviewed by an accountable human, and a reader
is entitled to draw that conclusion.

`action` is one of `proposed`, `checked`, `verified`, `sourced`, `contested`, `refused`, `locked`. A `checked` entry
SHOULD record the passage that was read.

### Related claims

Each entry: `relation`, `id`, and optionally `uri`, `edition` (the permanent URL of the edition whose statement lists
the other claim) and `note`. `relation` is one of:

- `follows-withdrawal`: this claim was written after, and consistently with, a claim withdrawn elsewhere.
- `follows-dispute`: this claim takes a side in, or records, a dispute recorded elsewhere.
- `same-as`: the same claim as one made in another edition or work.

This is how a correction travels: when one work withdraws a claim, a later work that touches the same fact points at
the withdrawal instead of silently getting it right. In v0.2 these links are written by the publisher. Nothing in the
format finds them automatically.

## Verifying

1. Verify the signature and the signer's identity with standard tools.
2. Compute the SHA-256 of the file you hold and compare it with `subject[0].digest.sha256`.
3. Run `tools/validate.py` (or an equivalent): structure, identifiers, `summary`, time ranges, the two-way link
   between each withdrawn claim and its correction, and, given the other statement, each cross-work link. A link
   whose target statement was not supplied has **not** been checked: the validator says how many, and
   `--require-links` turns any such link into an error. Use it before relying on, or signing, a statement.
4. Optional, and the point of the format: open any claim's sources and repeat the check recorded in its trail.

## Companion statement

A second statement over the same subject records how the file was produced, as
[SLSA provenance v1](https://slsa.dev/spec/v1.0/provenance) (`https://slsa.dev/provenance/v1`): build type, the digest
of the uploaded original, tool versions, and digests of captions and renditions. See
`examples/voyage-432bc/eokyma-export/provenance.statement.json`.

## Changes from v0.1

- `status` is now `position`, and is defined as the publisher's stance at `issuedAt`, separate from whether the file
  makes the claim.
- Replacement wordings moved out of `claims` into `corrections`, linked both ways (`replacedBy` / `replaces`).
- `issuedAt` and `supersedes` added, so a position can change without the file changing.
- `where` is required; a whole-file range is not allowed; an empty list means "not located".
- `actor` is an object with a `type`.
- `id` is defined as identifying the proposition, the same in every system; `revision` is the publishing system's internal record id.
- A source may carry a `uri`.
- `subject` may hold one entry per published encoding of the same edition.
- `whole` added, for a claim about the entire file.
- `locating` added: how the time ranges were found, and whether a person compared them with the file.
- "Checked by a person" is defined by the action as well as the actor.

## Open questions

- Is there an existing predicate that already covers "this content claim was checked against these sources"? See
  `RELATED.md` for the nearest ones (in-toto Reference and SCAI, nanopublications, Starling Authenticated Attributes).
- Selectors for text (a span) and images (a region).
- Should a source carry a digest of the passage that was read, so a changed source is detectable?
- Dependency between claims: when a claim is withdrawn, which later claims rested on it? `related` records what the
  publisher noticed. It is not a dependency model.
