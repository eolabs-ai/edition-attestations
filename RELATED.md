# Related work

Draft, from a search on 22 November 2026. Corrections welcome. Each entry says what the project does and how this
format differs. Nothing here is a criticism: most of these solve a neighbouring problem and can be used alongside.

## Signing and attestation

- **in-toto attestation framework** and **Sigstore**. This format is an in-toto Statement with a new predicate type,
  meant to be signed and logged with Sigstore; nothing has been yet. The vetted in-toto predicates all describe software (build provenance, bills of
  materials, test results, vulnerability scans, verification summaries). Two come close in shape:
  - *Reference* (`in-toto.io/attestation/reference/v0.1`) points a subject at out-of-band documents, but applies to
    the subject as a whole and has no notion of a claim.
  - *SCAI* (`in-toto.io/attestation/scai/v0.3`) carries free-form attribute assertions with optional evidence. A claim
    could be squeezed into one, but there is no place for status (withdrawn, disputed), the passage read, or links
    between claims.
- **Model signing** (OpenSSF / Sigstore model-transparency). The same toolchain applied to machine-learning models:
  the clearest precedent for using it on artefacts that are not software.

## Media provenance

- **C2PA / Content Credentials**, with the CAWG identity and metadata assertions. A signed manifest, usually embedded
  in the file, recording capture device, edits, AI involvement and publisher identity. The specification says
  explicitly that it makes no judgement about whether content is true. It answers "where did these pixels come from";
  this format answers "what does the work assert, on what evidence". They can sit side by side on one file.
- **Starling Lab, Authenticated Attributes.** Signed, timestamped key-value facts anchored to the hash of a media
  file, built for photojournalism and legal archives. The closest in mechanism. It differs in purpose (context about
  evidence, added by archivists and investigators) and has no schema for an author's own claims and their sources.

## Signed scholarly claims

- **Nanopublications** with trusty URIs and signatures. Small RDF assertions with provenance, immutable by hash,
  published to a decentralised server network. The closest in spirit. **PeriodO** applied them to the humanities
  (period definitions from archaeology and history, each tied to the publication it came from). They are not bound
  to a media file, and they need RDF tooling; this format is plain JSON checked with tools developers already have.
- **The Underlay** (Knowledge Futures). Signed, append-only RDF assertions "attributed to their source, not truth".
  Same stance; a knowledge graph, not a record attached to a published work.
- **Signed data citations** (content-hash citations, *Scientific Data* 2023). Pins a citation to exact bytes. This
  format pins in the other direction too: the claims are pinned to the exact bytes of the work that makes them.
- **W3C Web Annotation.** A standard way to attach a note to a span of text, a region of an image or a time range of
  a video. This format's time ranges map onto its selectors (see `SPEC.md`). It says where something is, not what
  the publisher's position on it is, and it is not signed.
- **W3C Verifiable Credentials.** A general signed-claims model that could carry the same content. Not chosen because
  the checking tools and public log already exist for in-toto and Sigstore.

## Claims and sources without signatures

- **schema.org ClaimReview / MediaReview.** Machine-readable fact-checks, written by a third party about someone
  else's claim, after the fact. Google stopped showing ClaimReview in Search in 2025.
- **FRONTLINE Transparency Project.** Publishes the full source interviews behind a documentary, with linkable
  transcript quotes. The closest in documentary practice. Unsigned, not per claim, not tied to a file.
- **Source documents for video essays** (Kurzgesagt and others). Per-video source lists; unsigned, editable, not
  machine-readable.
- **Pleiades, Pelagios, ToposText, World Historical Gazetteer.** Linked data connecting ancient places to the texts
  and objects that attest them. The Eostrata atlas, which supplies the sources in the examples here, builds on this
  tradition. None of it is signed or bound to a published work.

## What we did not find

- A published film, video or podcast whose own factual claims are listed one by one with sources and bound by a
  signature to the exact file.
- An in-toto predicate, vetted or proposed, for the factual content of a work. (The open proposals in late 2026 are
  mostly about AI agents, AI-written code and model evaluation.)
- A publisher that keeps withdrawn and disputed claims in the signed record, with the reason.

Absence from a search is weak evidence. If you know of one, please open an issue.
