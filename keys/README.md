# Keys

`draft-2026-11-22.pub.pem` is the public half of a draft ECDSA P-256 key made on 22 November 2026 to show that a
statement can be signed and verified end to end. The private half is on the publisher's own machine and in no
repository. It is **not** a published identity: nothing outside this repository shows who holds it, and a signature
made with it carries no time. It should be replaced, and this file with it, when the publisher chooses how to sign
for real (a logged Sigstore signature under a project identity).

    python3 tools/dsse.py verify --key keys/draft-2026-11-22.pub.pem signed/last-autumn.claims.dsse.json \
        --related examples/voyage-432bc/claims.statement.json --require-links --file <the published file>

On 22 November 2026 this was run against the file served from the edition's page (866,004,936 bytes): the signature
verified, the statement was valid with both cross-work links checked, and the file's SHA-256 matched the subject.
The run was made by an AI model on the publisher's machine, so it is not an independent verification.

On 28 November 2026 the statement was rebuilt for edition 3 (one claim narrowed; the file is the same) and signed
again with the same draft key. That signature was verified by the same script, without `--file`.
