# Claims attestation for published editions — v0.1 (draft)

Status: **draft, unpublished, unsigned.** Predicate type: `https://eokyma.com/attestations/claims/v0.1`

## What this is

A published film, essay or other work makes factual claims. This format lets a publisher state, in a signed and
machine-readable record bound to one exact published file:

- which claims that edition makes,
- which sources each claim rests on,
- what checking was done, by whom, and with what result.

It is an [in-toto Statement v1](https://github.com/in-toto/attestation/blob/main/spec/v1/statement.md) with a new
predicate. Existing tools (`cosign`, `in-toto`) can sign it, log it and verify the signature without knowing the predicate.

## What it does and does not prove

A valid signature proves that **the named publisher said this about this exact file**. It does not prove the claims are
true. It makes the publisher's checking inspectable: a reader can open each cited source and repeat the check.

It says nothing about reproducibility. A separate provenance statement (see "Companion statement") records how the file
was produced; the file cannot, in general, be rebuilt bit for bit.

## Statement

```json
{
  "_type": "https://in-toto.io/Statement/v1",
  "subject": [{ "name": "<file name>", "digest": { "sha256": "<hex>" } }],
  "predicateType": "https://eokyma.com/attestations/claims/v0.1",
  "predicate": { "edition": {}, "method": {}, "summary": {}, "claims": [] }
}
```

`subject` MUST include the published primary file with its SHA-256 digest. It MAY also include the edition's sealed
release manifest (whose SHA-256 is the edition's release hash).

## Predicate

| Field | Required | Meaning |
|---|---|---|
| `edition.publisher` | yes | Who publishes the edition. |
| `edition.title` | yes | Title as published. |
| `edition.url` | yes | The edition's permanent URL. |
| `edition.editionNumber` | yes | Integer; a corrected work is a new edition with a new statement. |
| `edition.releaseHash` | no | SHA-256 of the publisher's sealed release manifest. |
| `edition.publishedAt` | no | When this edition was published (ISO 8601). |
| `edition.alsoPublishedAt` | no | Other places the same work appears. Not covered by the digest. |
| `method.uri` | yes | A public description of how claims are checked. |
| `method.summary` | no | One or two sentences. |
| `summary` | yes | Count of claims per `status`. MUST equal the counts in `claims`. |
| `claims` | yes | Every claim the publisher answers for in this edition, including withdrawn ones, sorted by `id`. |

### A claim

| Field | Required | Meaning |
|---|---|---|
| `id` | yes | Stable identifier, unique for the publisher. |
| `uri` | no | A public page for the claim. |
| `assertion` | yes | The claim in one or two plain sentences. |
| `kind` | no | Publisher's category, e.g. `text`, `reception`, `chronology`. |
| `status` | yes | The publisher's stance in this edition: one of the four values below. |
| `sources` | yes | One entry per cited source (see below). May be empty only for a `withdrawn` claim. |
| `where` | no | Where the edition makes the claim: `startMs`/`endMs` ranges from the start of the file. |
| `trail` | no | Ordered history of the checking: `at` (date), `actor`, `action`, `note`. |
| `place` | no | URI of a place the claim is about. |
| `caveat` | no | What a reader should know before relying on the claim; for a withdrawn claim, why it was withdrawn. |
| `replacedBy` | no | For a `withdrawn` claim: the `id` of the claim made in its place. |
| `related` | no | Links to claims in **other** editions or works: `relation`, `id`, `uri`, `note`. |

### Status

| Value | Meaning |
|---|---|
| `asserted` | The edition makes the claim without reservation. |
| `qualified` | The edition makes the claim with a stated reservation (interpretation, a debated reading, a partial check). |
| `disputed` | Sources or scholars disagree, and the edition says so. |
| `withdrawn` | The claim was made or considered and is **not** made any more. `caveat` says why. |

`withdrawn` claims are part of the record on purpose: what a publisher declined or ceased to assert is evidence of the
checking. A status is the publisher's stance. It is never a statement that the claim is true or independently verified;
the `sources` and `trail` are what a reader can check.

### A source

Either `{ "id": "...", "restricted": true }` (the publisher cites a source it does not show publicly), or:

| Field | Required | Meaning |
|---|---|---|
| `citation` | yes | The citation as a reader would write it, to the passage (e.g. `Thuc. 1.138.6`). |
| `id`, `title`, `author`, `publisher`, `uri` | no | Identification of the source. |
| `relationship` | no | `supports`, `challenges` or `context`. |
| `explanation` | no | How the source bears on the claim. |

### Trail

`actor` names who or what acted: a person, a role, or a named automated system. Automated actors MUST be named as such.
`action` is one of `proposed`, `checked`, `verified`, `sourced`, `contested`, `refused`. A `checked` entry SHOULD record
the passage that was read.

### Related claims

`relation` is one of:

- `follows-withdrawal`: this claim was written after, and consistently with, a claim withdrawn elsewhere.
- `follows-dispute`: this claim takes a side in, or records, a dispute recorded elsewhere.
- `same-as`: the same claim as one made in another edition or work.

This is how a correction travels: when one work withdraws a claim, later works that touch the same fact can point at the
withdrawal instead of silently getting it right.

## Verifying

1. Verify the signature and the signer's identity with standard tools.
2. Compute the SHA-256 of the file you hold and compare it with `subject[].digest.sha256`.
3. Check that `summary` matches the claims.
4. Optional, and the point of the format: open any claim's sources and repeat the check recorded in its trail.

## Companion statement (planned)

A second statement over the same subject records how the file was produced, as
[SLSA provenance v1](https://slsa.dev/spec/v1.0/provenance) (`https://slsa.dev/provenance/v1`): build type, the digest
of the uploaded original, tool versions, and digests of captions and renditions. See
`examples/voyage-432bc/eokyma-export/provenance.statement.json`.

## Open questions

- Is there an existing predicate that already covers "this content claim was checked against these sources"?
- `where` is a time range. What is the equivalent for text (a span) and images (a region)?
- Should a source carry a digest of the passage that was read, so a changed source is detectable?
