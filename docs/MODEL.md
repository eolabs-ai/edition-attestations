# Correction obligations: a model

**Draft 0.1, written by an AI model on 22 November 2026. Not checked by a person. Not part of the format
(`SPEC.md`) and not implemented.** It replaces the status table in `DEPENDENCY.md`, which mixed two things this
draft keeps apart. Prior work is analysed in `LITERATURE-ANALYSIS.md`.

Nothing here is new in its parts. Dependence is Fu and Schneider's keystone statement ("any statement whose
unreliability threatens the argument for a main finding"). Dispositions, the required reason for a negative and
the rule that silence means nothing are taken from VEX. That what travels is weaker than truth is already in Doyle
("the distinction between in and out is not that between true and false") and in micropublications, which entail
an indirect challenge along a chain of support.

## 1. What exists

- An **edition** is one fixed published file. A **work** has one or more editions.
- A **proposition** is something that can be asserted, identified by the publisher (a claim id).
- An **occurrence** is a proposition as made at a place in an edition: (proposition, edition, location).
- A **position** is a publisher's stance on a proposition at a time: asserted, qualified, disputed or withdrawn.
- A **withdrawal** is a change of position to withdrawn. It has a **ground**, and the ground matters below:
  *held false* (the publisher now denies the proposition), *support failed* (the publisher no longer has reason to
  assert it, and does not deny it), or *other* (legal, privacy).

Occurrences belong to files and never change. Positions belong to publishers and do.

## 2. Two dimensions that must not be merged

**Relationship**: how a later occurrence *d* stands to an earlier occurrence *u*. These are descriptions, they are
candidates until someone gives evidence, and more than one may hold at once.

| Relationship | Holds when | Evidence needed to record it |
|---|---|---|
| `REPEATS` | *d* asserts substantially the same proposition as *u*. | The two wordings, and a judgement that they say the same thing. |
| `EVIDENTIALLY_DEPENDS_ON` | Part of the justification offered for *d* is the proposition of *u*. | A **warrant**: the passage in the later work where the earlier proposition is used as a reason, and whether it is the only support or one of several. |
| `ADDRESSES` | *d* discusses *u* or its withdrawal as such: to correct it, dispute it, or cite it as an error. | The passage. |
| `TOPICALLY_RELATED` | *d* and *u* concern the same subject or cite the same source, and none of the above is shown. | The shared subject or source. |

Shared subject, shared source and even identical wording do not establish dependence. A dependence without a
warrant is recorded as `TOPICALLY_RELATED` or not at all.

**Disposition**: the outcome of someone examining a later edition in the light of a withdrawal. It is an editorial
judgement, not a relationship.

| Disposition | Meaning | Must carry |
|---|---|---|
| `NOT_REVIEWED` | Nobody accountable has examined it. This is the state of every pair until a record says otherwise. | — |
| `UNDER_INVESTIGATION` | Examination has begun. | Who, since when. |
| `AFFECTED` | The withdrawal bears on what the later edition says. | Which occurrences, why, and what the publisher will do. |
| `NOT_AFFECTED` | Within the stated scope, the withdrawal was found not to bear on it. | A reason another person can check, and the scope. |

The dimensions are independent. A later work may `REPEAT` a claim withdrawn because its *support failed* and be
`NOT_AFFECTED`, because it gives its own evidence. It may `ADDRESS` a claim precisely to expose the error and be
`NOT_AFFECTED`. It may `REPEAT` a claim withdrawn as *held false* and then it is `AFFECTED` whatever evidence it
gives. A negative conclusion is never written as a relationship.

## 3. Obligations

When a publisher withdraws the proposition of *u*, every recorded relationship from an occurrence *d* in another
edition to *u* creates a **review obligation** on the publisher of that edition: to reach a disposition. The
obligation is discharged by `AFFECTED` or `NOT_AFFECTED`, and is open under the other two.

What travels is the obligation. No position on any other proposition changes because of a withdrawal, and no later
occurrence is declared false by it.

A disposition records: the withdrawal examined (and which version of its record), the edition examined, the
occurrences looked at, the reviewer, the date, the reason, and the evidence consulted. Its claim is limited to
that scope: "examined on this date, by this person, against these occurrences, and no bearing found" is not
"independent of the withdrawn claim".

## 4. Properties the model commits to

Each is stated so that a counterexample can be constructed and tested against an implementation.

- **P1 Fixed occurrences.** For a given file digest, the set of occurrences never changes. A corrected file is
  another edition.
- **P2 Withdrawal does not erase.** After a withdrawal, the occurrence remains listed for every edition whose file
  makes it.
- **P3 No propagation of truth.** A withdrawal changes exactly one position. Every other change requires a
  recorded decision by an accountable person.
- **P4 A negative needs a reason and a scope.** `NOT_AFFECTED` without both is invalid.
- **P5 Silence is not clearance.** A pair with an obligation and no disposition is reported as `NOT_REVIEWED`. No
  query may return "not affected" for it.
- **P6 Accountable dispositions.** `AFFECTED` and `NOT_AFFECTED` name a person. A program or an AI model may
  propose a relationship or a disposition; it cannot discharge an obligation.
- **P7 Revisable, never edited.** A disposition is replaced by a later one that points at it. If the withdrawal
  record it examined changes (a new ground, a new correction), the disposition is stale and the obligation reopens.
- **P8 Dependence needs a warrant.** No rule derives `EVIDENTIALLY_DEPENDS_ON` from shared wording, source or
  subject.
- **P9 Relationship does not decide disposition.** No relationship alone yields `AFFECTED` or `NOT_AFFECTED`;
  the ground of the withdrawal and the later work's own support are also needed.

## 5. Where it holds, and where it cannot

- **Obligations reach only recorded relationships.** A dependence nobody recorded creates no obligation, and the
  model then says "no obligation known", which a reader may mistake for "none exists". Reason-maintenance systems
  avoid this by recording every justification at the moment of inference, inside one reasoner. A publisher writes
  for people, across years, and will record incompletely. How incompletely is an empirical question.
- **One publisher cannot dispose for another.** Across institutions the model can carry a notice, not a duty.
- **Sameness of proposition is a judgement.** `REPEATS` depends on it, and two careful readers may differ.
- **Dependence is a judgement about an argument.** Whether a passage uses a proposition as a reason, and whether
  the conclusion would stand without it, may not be decidable from the work alone. If qualified readers cannot
  agree on it, P8 and the obligation built on it have no stable footing. The pilot in `PREREGISTRATION.md` tests
  this.
- **Grounds are not always clean.** A withdrawal may be part "held false" and part "support failed".
- **P6 assumes a person is available.** In the examples so far none is recorded for any claim, so under this
  model every obligation in them is open.

## 6. What a program can check, and what it cannot

A program can check P1, P2, P4 (presence, not quality, of a reason), P5, P6 (that a person is named, not that they
looked), P7 and the form of P8. It cannot check that a relationship is real, that a reason is sound, or that a
reviewer examined what the record says. Those rest on the people named.

## 7. Relation to the current format

`follows-withdrawal` in `SPEC.md` is an `ADDRESSES` relationship with an unstated disposition. Nothing in the
format changes until the pilot has been run.
