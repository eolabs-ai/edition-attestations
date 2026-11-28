# Reading notes: Addepalli, Subin and Schneider 2022

**Written by an AI model on 28 November 2026. Not checked by a person.**

Addepalli, A., Subin, K. A., & Schneider, J. (2022). "Testing the Keystone Framework by Analyzing Positive
Citations to Wakefield's 1998 Paper." iConference 2022, LNCS 13192, pp. 79–88.
DOI 10.1007/978-3-030-96957-8_9. Data deposit (CC BY 4.0): DOI 10.13012/B2IDB-2532850_V1.

## What was read

- The paper, in full (publisher's version, 10 pages, sent by the corresponding author on request). Figures were
  read as images; the flowchart in Fig. 2 is small and was read alongside the larger copy in the deposit.
- From the deposit: the annotation manual (29 April 2021, 4 pages, in full), the flowchart image, and both
  annotation spreadsheets (`Annotation-AA.xlsx`, `Annotation-KS.xlsx`), parsed by script.
- Neither the paper nor the deposit is copied into this repository.

## What the paper did

| | |
|---|---|
| Aim | "whether a flowchart process for non-experts could accurately assess dependencies between papers, reducing the need for expert assessment" (abstract, p. 79) |
| Corpus | Citing papers from Suelzer et al. 2019 that cite Wakefield 1998 affirmatively and do not reference the 2004/2010 retractions: 89, of which 85 had full text (§4.1, p. 81) |
| Annotators | Two. "The annotators were high school students with honors biology coursework and a strong interest in science" (§4.4, p. 84) |
| Instrument | A flowchart: how closely the citing paper's title matches Wakefield's topic (a 1–5 range), how many times Wakefield is cited, singleton or cluster citation, whether the citing paper talks about the *existence* of Wakefield's paper or its *information*, where the citation sits (methods or elsewhere), how much information is taken |
| Outcomes | Three: `Independent`, `Dependent`, `Up to a professional` |
| Result | Independent 89.4%, up to a professional 8.2%, dependent 2.4% (§5, pp. 84–87). "only 9 out of the 85 papers we analyzed have a significant chance of needing correction" (§6, p. 87) |
| Agreement | "Two annotators had 92.9% agreement on 85 papers annotated, with 100% agreement after discussion. All 6 disagreements are shown in Table 1" (§5, p. 84). No chance-corrected figure is given |
| Validation | None against experts: "Further work is needed to check whether experts would agree with our assessment" (§6, p. 87) |

## Points that bear on the pilot

1. **The instrument was still changing while it was tested.** One annotator designed it over "the initial,
   year-long process"; the second was "recruited ... to provide suggestions on how to make the manual more
   understandable"; "we ... made revisions to the flowchart accordingly" (§4.2–4.3, pp. 81–82). Table 1 gives
   "Flowchart evolution" as the cause of two of the six disagreements and "Flowchart insufficient" for one.
   The 92.9% is therefore not agreement between two people applying a frozen guide independently.
2. **Agreement is high partly because one answer is nearly always right.** With 89% of items `Independent`,
   two annotators who both say "independent" most of the time agree often by chance. The paper reports raw
   agreement only.
   - Reconstructed from Table 1 (all six disagreements have annotator 2 at `Independent`; five ended
     `Up to a professional`, one `Independent`), Cohen's kappa is about 0.55. This assumes the 79 agreed items
     carry their final labels.
   - Computed from the deposited spreadsheets on the 82 rows that could be compared by study id, raw agreement
     is 77 of 82 (93.9%) and kappa about 0.71. The spreadsheets do not reproduce Table 1 item for item (the
     disagreeing papers and the pathway numbers differ), so they appear to be a different snapshot.
   - Both figures are this note's arithmetic, done quickly by an AI model, and neither is the authors'.
   - Both annotators labelled the same two papers `Dependent`.
3. **All disagreement was at one boundary:** `Independent` against `Up to a professional`. Nobody disagreed
   about `Dependent`, but there were only two.
4. **Dependence was rare even in a set chosen to favour it.** Two of 85 affirmative, retraction-unaware
   citations.
5. **"Independent" includes "uses it, but the information is right".** The manual defines `Independent` as
   taking "either a inconsiderable amount that does not damage the credibility or takes information that is
   accurate" (manual, p. 2), and the flowchart reaches `Dependent` only through "Make sure evidence being used
   is correct using professional ... If incorrect" (manual, p. 4). So the label joins two questions: does the
   later work lean on the earlier one, and is what it took wrong. `MODEL.md` keeps these apart (relationship
   against disposition, and the ground of the withdrawal).
6. **There is a third outcome, and it is the useful one.** `Up to a professional` is "a gray area in which it
   can go both ways" (manual, p. 2). The procedure is triage: clear the many, pass the few to someone
   qualified.
7. **The features are those of a scientific paper.** Title match, citation count, citation cluster, methods
   section. A narrated film has none of these as such. Two carry over in substance: singleton against "true
   cluster" (is the earlier claim the only support offered, or one of several saying the same thing), and
   "talking about the existence of the paper" against "talking about information of the paper" (mentions it
   against uses it).
8. **The instrument is specific to one retracted paper** (the title range lists autism, diet, gastrointestinal
   problems). The authors name generalising it as future work (§6, p. 87).

## Not understood

- The abstract says non-experts "can resolve the question of dependency in about half the cases". The results
  give 91.8% resolved without a professional (89.4% + 2.4%). The paper does not say what "about half" counts.
  Worth asking the author.
- Two papers were labelled `Dependent` by the two students, though the flowchart reaches that label only after
  a check "using professional". Who made that check is not stated beyond "the annotator researched the topics
  discussed" (§4.4, p. 84).
