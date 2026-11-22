# Handel, Water Music: Air (HWV 348 no. 6)

A music release in three tracks, published at <https://eostrata.com/music/handel-water-music-air>. It is the example
for a work without words (see "Works without words" in `SPEC.md`).

| Track | What it is | Statement |
|---|---|---|
| Air, played three times | Our computer performance of the Air, read from the 1886 Händel-Gesellschaft page | `tracks/air.claims.statement.json` |
| The same, medium wear | The same performance with our wear effect at its medium setting | `tracks/air-medium-wear.claims.statement.json` |
| Deteriorating loop | The second time through, as a loop whose wear rises and returns | `tracks/air-deteriorating-loop.claims.statement.json` |

Each statement has two subjects, the MP3 and the FLAC of that track, and is served unsigned by the publisher's site
at `<track page>/claims.statement.json`. The copies here were fetched on 22 Nov 2026.

- `bench-rows.raw.json`: the fourteen claims as the claims bench holds them, with what was read for each.
- `tracks.json`: where each claim is heard in each track, and which claims are about the whole track.

Things a reader should know:

- Every check was made by an AI model run by the publisher. No person has reviewed a claim, and nobody has listened
  to the files to confirm the time ranges or the loop's join.
- Claim `cl-handel-air-003` is qualified. The score video shows "no source prints it" for the scoring of the third
  time. Two sources that could print an instruction have not been seen: Arnold's score of c. 1788 and the Royal
  Society of Musicians manuscript.
- Nine source entries have no address: they are the publisher's own code and marker files, which are not public.
- The time ranges in the worn tracks differ slightly from the clean one, because the pitch sag stretches time.
- A statement over the score video (the same performance with the page on screen) will be added when that edition is
  published.
