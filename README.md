# edition-attestations

Draft. Not yet public, nothing here is signed.

A format for stating, in a signed record bound to one exact published file, which factual claims a published work makes,
on which sources, and how they were checked. Built on in-toto statements so that standard supply-chain tools can sign
and verify it.

- `SPEC.md` — the format (v0.1 draft).
- `tools/from_bench.py` — builds a statement from Eostrata Claims Bench rows.
- `examples/voyage-432bc/` — a published 11-hour film. `eokyma-export/` holds the two statements exactly as the
  publisher's software exports them for the live edition (47 claims, 16 withdrawn); `claims.statement.UNSIGNED.json`
  is the richer record built from the claims bench, with the reason and replacement for every withdrawal.
- `examples/last-autumn/` — a draft for the film *The Last Autumn Before the War* (119 claims), three of which point
  back at withdrawals and a dispute in the voyage film. The subject digest is a placeholder until the film is sealed
  as an edition.

Licence: Apache-2.0.
