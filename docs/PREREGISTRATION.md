# Pilot protocol: can independent reviewers agree on correction obligations across publications?

**Draft 0.1, written by an AI model on 22 November 2026. Not yet frozen and not checked by a person.** The
protocol is frozen by a tagged commit (`prereg-v1`) before any item is annotated. Changes after that are logged
at the end with their dates and reasons, and the analysis says which results they touch.

This is a feasibility pilot. With 30 to 50 items it cannot establish accuracy in general, and it will not be
reported as doing so.

**The 2022 keystone test has been read** (Addepalli, Subin and Schneider; notes in
`sources/keystone-2022-addepalli.md`), which was the condition for freezing. It is still not frozen: the changes
below are proposed by an AI model on 28 November 2026 and none has been accepted by a person or written into
the sections that follow.

1. **Add a third disposition for annotators, `NEEDS_EXPERT`,** distinct from `CANNOT_DECIDE`: "a qualified
   person could settle this; I cannot". The 2022 study's every disagreement lay on that boundary.
2. **Report agreement so that a lopsided set cannot flatter it.** Alongside raw agreement and kappa, give
   agreement separately on the items either annotator marked `AFFECTED` and on those either marked
   `NOT_AFFECTED`. The 2022 figure of 92.9% sits beside a kappa this project estimates at roughly 0.55 to 0.71.
3. **Do not use 92.9% as the point of comparison.** It was raw agreement on a different task, between
   annotators who revised the guide together. Cite it as context.
4. **Keep the guide frozen and say so.** That is the difference between this pilot and the 2022 study, and the
   main thing this one can add.
5. **Borrow two tests for the annotation guide:** is the earlier claim the only support offered or one of
   several that say the same; does the later work mention the earlier claim or use it.
6. **Expect the stop rule to bite.** Dependence was 2 of 85 there. The search effort for the eight documented
   cases should be set with that in mind, and the corpus-failure outcome is a likely one.
7. **Keep dependence and correctness apart in the packet and the labels.** The 2022 instrument calls a later
   work independent when what it took was accurate; here that is `EVIDENTIALLY_DEPENDS_ON` with `NOT_AFFECTED`.

## Question

Given an earlier claim that its publisher has withdrawn and a later work, can two qualified people, working
independently from a fixed guide, agree on (a) how the later work relates to the claim and (b) whether the later
work is affected, and can each give a reason the other can check?

The terms are those of `MODEL.md`: relationships `REPEATS`, `EVIDENTIALLY_DEPENDS_ON`, `ADDRESSES`,
`TOPICALLY_RELATED` (more than one may hold); dispositions `AFFECTED`, `NOT_AFFECTED` with a reason, and
`CANNOT_DECIDE` with a reason.

## Materials

**Real items** (the result of the pilot rests on these): 30 to 50 pairs of (withdrawn or corrected claim, passage
in a later work).

- Sources, in this order of preference: published corrections or retractions for which an independent analysis has
  already said which later works depend on the error; published corrections in journalism or documentary with
  later works that repeat or use the claim; the publisher's own films.
- Strata, fixed before selection: at least 8 pairs where a prior independent analysis found dependence; at least 8
  where the later work repeats the claim; at least 8 plausible false positives (same subject or same source, no
  apparent use); at least 5 where the later work discusses the error. No stratum more than 40% of the set. Not
  more than a quarter from the publisher's own films.
- Each item is a packet: the claim, the withdrawal or correction notice with its ground, the passage of the later
  work with enough context to follow its argument, and source links. The packet does not say which stratum the
  item came from or what any earlier analysis concluded.
- Selection is made by someone who does not annotate. An AI model may propose candidates; every proposed item is
  recorded, with the reason for including or dropping it.

**Synthetic items** (reported separately, never pooled): up to 10 constructed pairs, labelled as constructed in
the records but not to the annotators, covering indirect dependence, duplicated wording without dependence, and a
withdrawal whose ground is "support failed".

**Stop rule for corpus construction.** If, after a recorded search of fixed effort (stated in the frozen
version), fewer than 8 real pairs with independently documented dependence are found, the pilot is not run on
dependence. That outcome is reported as a failure to build the corpus. It is not evidence that dependence is rare.

## Annotators

Two people, each with competence stated in the report (at least one trained to read sources critically). They do
not confer, do not see each other's labels, and do not see any label proposed by a program or an AI model.

Before the human annotation begins, an AI model labels every item from the same packets and guide. Its labels
are committed under a hash and opened only after both people have finished. They are a third column, not a
reference.

## Procedure

1. Guide frozen (`ANNOTATION-GUIDE.md`, written after `MODEL.md` is reviewed; tested on 5 practice items that are
   not in the set).
2. For each item, each annotator records: every relationship that holds, and for `EVIDENTIALLY_DEPENDS_ON` the
   passage that serves as the warrant and whether it is sole support; one disposition; a reason in one to three
   sentences; minutes spent.
3. After both finish, each annotator is given the other's reason and evidence for every `NOT_AFFECTED` and
   `AFFECTED`, without the label, and says which disposition that record supports.
4. Disagreements are then discussed and an adjudicated label recorded, with the cause of each disagreement
   classified (guide unclear; different reading of the later work; different view of the ground; error).

## Baseline

A rule that uses no judgement of argument: flag the later work as affected when it cites the same source passage
as the withdrawn claim or states the same proposition (matched on the publisher's claim id where there is one,
otherwise on the cited passage). It is compared, like the annotators and the AI labels, with the adjudicated
disposition.

## Measures

- Agreement between the two people, separately for each relationship (present or absent) and for disposition:
  raw agreement, Cohen's kappa, and a bootstrap 95% interval. The intervals will be wide and will be shown.
- Reproduction from the record (step 3): the share of dispositions the other annotator recovers from reason and
  evidence alone.
- Baseline and AI labels against the adjudicated disposition: precision and recall for `AFFECTED`, with counts.
- Minutes per item.
- Every disagreement, listed with its classified cause. This list is a result, whatever the numbers are.

## What would count against the method

Fixed now, so that they cannot be chosen after the data are seen.

| Finding | Reading |
|---|---|
| Kappa for `EVIDENTIALLY_DEPENDS_ON` below 0.4, or its interval includes 0 | The category, or the guide, does not support reproducible judgement. The model's warrant rule (P8) has no stable footing as written. |
| Disposition agreement no better than agreement on `REPEATS` alone would give | The disposition adds nothing reviewers can apply consistently. |
| The baseline's precision and recall for `AFFECTED` are each within 0.10 of the better annotator's | The relationship machinery is not justified over source matching on this set. |
| Fewer than 80% of dispositions recovered from the record in step 3 | The recorded reason and scope are not enough for a negative or positive judgement to be accountable. |
| More than a fifth of `NOT_AFFECTED` reasons judged uncheckable by the other annotator | Documented non-dependence, as defined, is not operational. |
| AI labels agree with the adjudicated labels at least as well as the second person does | Not a failure of the model; reported as a question about what the human review adds, with the caveat that adjudicators had not seen the AI labels. |

Any of the first five is reported as a negative result for the corresponding part of `MODEL.md`. Passing all of
them shows only that the distinctions were usable by two people on this set.

## Not tested here

Whether readers or editors benefit; whether a publisher records relationships completely; whether dispositions
stay current; anything about truth of the claims; any media-specific question of locating a claim in a file.

## Reporting

Real and synthetic items in separate tables. All packets, labels, reasons and the adjudication log published with
the report, subject to rights in the quoted material. No pooled headline figure.

## Deviations

None yet.
