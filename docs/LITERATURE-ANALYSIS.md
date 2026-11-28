# What the primary texts say, and what is left to claim

**Written by an AI model on 22 November 2026 from reading notes made the same day; not checked by a person.**
This replaces `LITERATURE.md` as the basis for any statement about prior work. That earlier file was largely
written from memory and should be read as a list of leads.

## How this was made, and its limits

Four AI reading agents each fetched a set of texts and filled a fixed template, supporting each statement with a
short verbatim quotation and a locator. Their notes are in `sources/`; three of the four checked their quotations
by script against the fetched text. This document is written from those notes. Its author did not re-read the
primary texts, and no person has checked either layer.

| Text | How much was read |
|---|---|
| Clark, Ciccarese, Goble 2014, micropublications | In full, with its additional files; most figures by caption only |
| Kuhn et al. 2021, nanopublication services | In full |
| Groth, Gibson, Velterop 2010 | **Published version not obtained**; a four-page draft only |
| Doyle 1979 | In full, as MIT AI Memo 521 (not the journal version), through OCR |
| de Kleer 1986 | In full, through OCR; one page unreadable |
| Fu and Schneider 2020, keystone framework | In full |
| Fu, Schneider and Blake 2021 | In full |
| Addepalli, Subin and Schneider 2022 | In full, with its annotation manual and data (28 November 2026) |
| Hsiao and Schneider 2021; Schneider et al. 2020; RISRS 2022 | In part |
| OpenVEX 0.2.0; CISA minimum requirements for VEX | In full |
| CSAF 2.0; C2PA 2.5; PROV-DM; Web Annotation Data Model | Relevant sections only |
| Crossref documentation on Crossmark | Four pages |

This is ten or so sources read closely. It is not a systematic review and cannot establish that something has not
been done. Not covered at all: legal citators, defeasible reasoning beyond the two systems read, argument mining,
ORKG, Wikidata ranks, anything after 2022 on keystone analysis, and the journalism literature.

## Comparison

| | Unit and medium | Kinds of link between a later item and an earlier one | Who states the link, and when | When the earlier item fails | A record of "examined, not affected"? | What was demonstrated |
|---|---|---|---|---|---|---|
| **Micropublications** | Statements, data, methods inside scholarly text; anchored by annotation | `supports`, `challenges` (direct and indirect); similarity groups for repetition; `discusses` | Anyone, later; each such statement is itself an attributed micropublication | Retraction is not modelled. A challenge to a supporting element is *entailed* upward along `supports`: the supported claim's validity "is called into question" | No | Worked examples; evaluation deferred |
| **Nanopublications** | One small signed assertion | Retracts, supersedes | The original signer only (same key) | The retracted item drops out of listings; nothing is said of items that referred to it; consumers filter at query time | No | Query performance and usability; not retraction |
| **Doyle's TMS** | Nodes and justifications inside one reasoner | Justification (a node's recorded reasons) | The problem solver, at the moment of inference | Support status (in or out) is recomputed for nodes whose arguments depended on the change. "The distinction between in and out is not that between true and false" | No; non-dependence is the absence of a link | A working program |
| **de Kleer's ATMS** | As above, with assumption sets | Label: every minimal assumption set under which a node holds | As above; "every inference made is communicated" | Nothing is retracted; a node with several independent supports shows each | No | A working program |
| **Keystone framework** | Statements and citations in scientific papers | Keystone statement or citation (unreliability "threatens the argument for a main finding") against other citations | A third-party analyst, after the fact, by hand | Authors are asked to "double-check their results and either amend their findings or document how the findings are sustained" | Reported in prose, with reasons, for six of ten papers; no defined record, and no distinction in any record between not examined and examined | One expert analyst, eleven papers; no agreement figure. A 2022 follow-up, not read, reports two annotators at 92.9% on 85 papers |
| **VEX** (OpenVEX, CISA, CSAF) | A software product and a vulnerability | Kept apart from status: a product may contain an affected component and be `not_affected` | The supplier or a third party; statements are issued in sequence, each overriding the last | Downstream supplier states `affected`, `not_affected`, `fixed` or `under_investigation` | **Yes.** `not_affected` must carry a justification or impact statement. No default: VEX "does not specify, assume, or imply any default status" | A specification in use; two of its five justifications are flagged as "difficult to prove conclusively" |
| **C2PA** | A media asset and its ingredients; time ranges available | Ingredient of | The tool or signer producing the asset | Validators re-validate ingredients; the specification gives no "value judgements" about content | No | A specification |
| **PROV-DM** | Entities and activities | Derivation, revision, quotation, primary source; invalidation | Whoever asserts provenance | Invalidation ends the entity's own lifetime; nothing follows for derived entities | No | A specification |
| **Crossmark** | A whole publication | Notice updates work | The publisher of the updated work | The update is recorded on the notice; nothing is recorded about citing works | No | A service in use |

## What each element of `MODEL.md` owes

- **Occurrence at a place in a fixed file.** Web Annotation gives the selector (a media-fragment time range), C2PA
  the binding to a file. Nothing new.
- **Position separate from occurrence.** Close to a nanopublication's status and to VEX's sequence of statements.
- **`EVIDENTIALLY_DEPENDS_ON` with a warrant.** This is Fu and Schneider's keystone statement, and the model should
  use their definition and say so. Micropublications deliberately use one word, `supports`, for both evidence
  bearing on a statement and a citation offered for it, so they do not separate repeating from depending.
- **Obligations travel, truth does not.** Not new in substance. Doyle's statuses are explicitly not truth values.
  Micropublications already entail an indirect challenge up a support chain and describe the result as doubt. The
  keystone paper already ends in a request to authors. What the model adds is only that the thing carried is a
  named duty on an identified publisher, with a recorded outcome.
- **Disposition separate from relationship; a negative needs a reason; silence means nothing.** This is VEX,
  almost clause for clause.
- **Soundness only relative to what was recorded.** Both TMS texts state it; de Kleer also states the assumption
  the model shares about sameness: "two data which are the 'same'" must be one node.
- **Ground of a withdrawal.** Not found in the texts read as a determinant of downstream impact. This may only
  mean it was not looked for.

## What is not in the texts read

1. A record, made by the **later work's own publisher**, that joins a keystone-style judgement of dependence to a
   VEX-style disposition with reason and scope. The keystone work reports such negatives in prose and asks authors
   to document them; VEX has the record but for software.
2. Any of this for **non-scholarly, time-based media**, at the level of a located passage.
3. Evidence on whether people **agree** on dependence outside scientific papers.

Each is an absence in about ten sources, which is weak evidence.

## The proposed contribution, in one sentence

> A record in which the publisher of a later work states, for a located passage of a fixed media file, how that
> passage relates to an earlier withdrawn claim and what was concluded on examining it, with the reason and scope,
> together with a test of whether such judgements can be made reproducibly outside scientific papers.

No theoretical novelty survives the reading. Every part exists: the dependence judgement (keystone), the
disposition with a required reason and no default (VEX), propagation of something weaker than truth (Doyle,
micropublications), anchoring (Web Annotation). The sentence above describes an application of known parts to a
different kind of publication, plus an empirical question. If the pilot fails, or if the 2022 keystone test
already answers the question well enough, there is no contribution beyond a worked example.

## The 2022 keystone test, now read

Added 28 November 2026. Addepalli, Subin and Schneider (2022) was obtained from its corresponding author and
read in full, with its annotation manual and data. Notes: `sources/keystone-2022-addepalli.md`. What it changes:

- **It is not a like-for-like benchmark.** The 92.9% is raw agreement between two high-school annotators on a
  three-way triage (independent, dependent, up to a professional), with the flowchart revised between them as
  they went, and 89% of items in one category. No chance-corrected figure is reported; this project's rough
  reconstructions put kappa between about 0.55 and 0.71. No expert checked the labels.
- **Dependence was rare:** 2 of 85, in a set selected for affirmative citation. A pilot that needs eight
  documented cases of dependence will have to look hard for them.
- **Its "independent" merges two questions** that `MODEL.md` separates: whether the later work leans on the
  earlier one, and whether what it took is wrong.
- **Its flowchart cannot be reused as it stands** (title match, citation counts, methods sections), but its
  shape can: triage with an explicit "needs someone qualified" outcome, and two of its tests (sole support
  against one of several; mentions against uses).
- **It leaves open what the pilot asks.** Agreement under a frozen guide, agreement with experts, and any
  material other than citations to one retracted paper are all named by the authors as future work. So point 3
  of "What is not in the texts read" stands, and is now based on the nearest paper having been read.

The table row above for the keystone framework still describes the 2022 follow-up as "not read"; read it with
this section.

## Consequences

- `MODEL.md`: cite the keystone definition for dependence and VEX for dispositions; describe "obligations, not
  truth" as a restatement, not a finding.
- `PREREGISTRATION.md`: the 2022 paper has been read (28 November); see the changes proposed at the head of
  that file. Its agreement figure is context, not a comparison point.
- An observation for the record: the first review (`LITERATURE.md`) described 21 references from memory and
  looked complete. Reading the primary texts found things it did not contain (that micropublications already
  entail a challenge along a chain of support; that the keystone paper rests on one analyst and reports no
  agreement figure) and found that the most relevant paper is one that has still not been read. The two files
  have not been compared line by line.
