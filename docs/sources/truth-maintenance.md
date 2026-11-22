# Truth maintenance: reading notes on Doyle (1979) and de Kleer (1986)

Reading notes compiled by an AI model on 22 Nov 2026 from the fetched texts; not checked by a person.

Conventions used in these notes:

- Every quotation is copied from the text fetched in this session. Both texts are scans read through OCR. Plain OCR letter errors inside quotations have been corrected silently (for example "owt" to "out", "ouflist" to "outlist"). Logical symbols were not reliably recovered by OCR, so passages that turn on a symbol are paraphrased or cut with "[…]" rather than quoted.
- Locators for Doyle are section numbers plus the memo's own page numbers (the journal pagination was not seen). Locators for de Kleer are section numbers plus journal page numbers (127–162).
- "Not stated" means the notes found no statement of it in the text read. "Not addressed" means the topic does not come up.

---

## Source 1. Jon Doyle, "A Truth Maintenance System" (MIT AI Memo 521, June 1979)

### Text obtained

- URL fetched: `https://web.archive.org/web/2id_/https://dspace.mit.edu/bitstream/handle/1721.1/5733/AIM-521.pdf` (Internet Archive copy of the MIT DSpace file). The direct MIT DSpace addresses returned HTTP 429 on every attempt.
- Full text: 45 scanned pages with no text layer, converted with OCR on this machine and read from start to finish (text pp. 1–42 and Figures 1–3). Figure 3 (a table) did not survive OCR.
- Primary. It is the memo version, not the journal article in *Artificial Intelligence* 12(3). The memo's acknowledgements say "the referees of the Journal Artificial Intelligence gave me valuable editorial advice" (Acknowledgements, p. 2), but the two versions were not compared.

### Entities

- Nodes and justifications. "It manipulates two data structures: nodes, which represent beliefs, and justifications, which represent reasons for beliefs." (§1.2, p. 7)
- The statement attached to a node. "We write St(N) to denote the statement of the potential belief represented by the node N." (§1.2, p. 7)
- The system does not read the statements. "The TMS leaves all manipulation of the statements of nodes (for inference, representation, etc.) to the program using the TMS." (§1.2, p. 7)
- In and out. "We say that a node which has at least one valid justification is in (the current set of beliefs), and that a node with no valid justifications is out (of the current set of beliefs)." (§2.1, p. 9)
- In/out is not true/false. "The distinction between in and out is not that between true and false. The former classification refers to current possession of valid reasons for belief." (§2.1, p. 9)
- The two states are not symmetric. "These states are not symmetric, for while reasons can be constructed to make P in, no reason can make P out." (§1.1, p. 6)
- A statement and its negation are separate nodes. "When uncertainty about some statement (e.g. P) exists, one must (eventually) provide nodes for both the statement and its negation." (§2.1, p. 9)
- Reason (general definition). "A reason (or justification) for a belief consists of an ordered pair of sets of other beliefs" (§1.1, p. 6). The sentence goes on to say that the belief is in by virtue of the reason "only if each belief in the first set is in, and each belief in the second set is out." (§1.1, p. 6)
- Support-list justification. "(SL <inlist> <outlist>), and is valid if and only if each node in its inlist is in, and each node in its outlist is out." (§2.3, p. 11)
- Premise. "With empty inlist and empty outlist, we say the justification forms a premise justification. A premise justification is always valid, and so the node it justifies will always be in." (§2.3, p. 11)
- Assumption. "We define assumptions to be nodes whose supporting-justification has a nonempty outlist." (§2.3, p. 11). Also: "by an assumption we mean any node whose well-founded support is a non-monotonic justification." (§1.2, p. 8)
- Conditional-proof justification. "(CP <consequent> <inhypotheses> <outhypotheses>). A CP-justification is valid if the consequent node is in whenever (a) each node of the inhypotheses is in and (b) each node of the outhypotheses is out." (§2.5, p. 13)
- Supporting justification (the one chosen reason). "the TMS singles out one justification, called the supporting justification, in the justification-set of each in node to form part of the non-circular argument for the node." (§2.4, p. 12)
- Well-founded support. "These non-circular arguments distinguish one justification as the well-founded supporting justification of each node representing a current belief." (§1.2, p. 7)
- Contradiction node. "the TMS can mark a node as a contradiction, to represent the inconsistency of any set of beliefs which enter into an argument for the node." (§1.2, p. 7)

### What is recorded when a conclusion is drawn, and by whom

- The program using the system (the problem solver) supplies a justification for a node at the time a rule fires. "It can add (or retract) a new justification for a node, to represent a step of an argument for the belief represented by the node." (§1.2, p. 7)
- Rules themselves are nodes and name themselves in what they record. "Usually, the rules or procedures also have TMS nodes, which they include in the justifications they create." (§1.2, p. 7)
- Two forms are kept; only the internal one is used. "The TMS never uses or examines the external forms of justifications, but merely records them for use by the problem solver in constructing externally meaningful explanations." (§2.2, p. 10)
- Links are kept in both directions on the node. "The TMS keeps the supporting-nodes of each node as part of the node data-structure" and "The TMS keeps the consequences of each node as part of the node data-structure" (§2.4, p. 12)
- The system also writes justifications itself in two cases: when it converts a valid CP-justification into an SL-justification (§2.5, p. 13), and when the backtracker creates a nogood node and a new justification for a "denial" of the culprit (§4, Steps 2–3, p. 21).
- The contradiction mark comes from the problem solver, not the system. "The program using the TMS can indicate the inconsistency of the beliefs represented by certain currently believed nodes by using these nodes in an argument for a new node, and by then marking the new node as a contradiction." (§1.2, pp. 7–8)

### What happens when a premise or assumption is retracted

- The normal way to retract is to add a reason, not to delete one. "the reasoner retracts an assumption only by giving a reason for why it should be retracted. If later this reason becomes invalid, then the retraction is no longer effective and the assumption is restored to the current set of beliefs." (§1.1, pp. 6–7)
- In terms of nodes: "when we justify some out belief supporting an assumption […] we are denying or retracting the assumption" (§1.1, p. 6).
- Direct removal of a justification is allowed but its procedure is not described. "Retracting justifications presents no important problems beyond those of adding justifications, so we ignore retractions to simplify the discussion." (§3.2, p. 16)
- Trigger. "The truth maintenance process makes any necessary revisions in the current set of beliefs when the user adds to or subtracts from the justification-set of a node." (§3.2, p. 16)
- Which nodes are re-examined. "The TMS locates the set of nodes to update by finding those nodes whose well-founded arguments depend on changed nodes." (§1.2, p. 7). In the algorithm this set is the node plus its "repercussions": "make a list L containing the node and its repercussions, record the support-status of each of these nodes" (§3.2, Step 2, p. 16).
- Procedure in outline (§3.2, pp. 16–19): the nodes in L are marked as undetermined; each has its justification-set re-evaluated; nodes with a valid justification resting only on well-founded nodes go in, nodes with all justifications invalid go out; leftover circular cases are settled by a relaxation step; contradictions are then checked; finally changes are signalled. "Nodes can have a support-status of nil only during truth maintenance." (Step 3, p. 17)
- What propagates is a support-status (in or out), which Doyle distinguishes from a truth value. "each node has a support-status of either in or out" (§2.1, p. 9), together with the "not that between true and false" sentence quoted above.
- Worked example. "the TMS will revise the current set of beliefs so that N-2 is believed, and N-1 and N-3 are not believed. It does this by tracing "upwards" from the node to be changed, N-2" (§1.2, p. 9)
- The problem solver is told of each change. "call the user supplied signal-recalling functions and signal-forgetting functions to signal changes from out to in and from in to out, respectively." (§3.2, Step 7, p. 19)
- Retraction forced by a contradiction (dependency-directed backtracking). "When the TMS makes a contradiction node in, it invokes dependency-directed backtracking to find and remove at least one of the current assumptions in order to make the contradiction node out." (§4, p. 20). The steps: find the maximal assumptions under the contradiction; create a nogood node recording that the set is inconsistent, justified by a CP-justification; pick a culprit and justify one of the out nodes in its outlist (§4, Steps 1–3, pp. 20–21).
- Premises are outside the backtracker's reach. "Because the TMS does not inspect the statements represented by its nodes, it foregoes the ability, for example, to retract premise justifications of nodes." (§4, Step 1 comment, p. 21)
- Nothing is deleted when a node goes out; it can come back. In the dialectical arrangement of §6: "The system never discards arguments, but accumulates them and uses them whenever possible." (§6, p. 26)

### One justification versus several independent justifications

- A node may hold several reasons and needs only one valid one. "A node may have several justifications, each justification representing a different reason for believing the node." and "The node is believed if and only if at least one of its justifications is valid." (§2.1, p. 9)
- On revision each affected node's whole set is tried. "keep picking justifications from the justification-set […] until either a valid one is found or the justification-set is exhausted." (§3.2, Step 4a, p. 17). So a node whose current support is lost stays in if another of its justifications is valid, and that one is installed as the new supporting-justification.
- Only one reason at a time is marked as the support; using several is listed as a possible improvement: "modification of the TMS to make use of multiple supporting-justifications whenever several well-founded arguments can be found for a node" (§9, p. 36).
- The case is acknowledged as a cost. "some circumstances can force the TMS to examine large numbers of nodes, only to leave most of them in their original state after finding alternate non-circular arguments for the supposedly changed nodes." (§9, p. 36)
- The system does not test whether two justifications are independent of each other in content. It does exclude circular support: "the algorithms of the TMS must ensure that it believes no node for circular reasons." (§3.1, p. 15)
- In backtracking, a second argument for the contradiction is handled by repetition. "If the TMS finds other arguments so that the contradiction node C remains in after the addition of the new justification […] repeat this backtracking procedure." (§4, Step 4, p. 21)

### Assumptions that make the propagation sound

- Beliefs exist only through recorded reasons. "the only real component of thought is the current set of reasons - the attitudes such as beliefs and desires arise from the set of reasons, and have no independent existence." (§1.1, p. 5)
- Out means no acceptable reason is currently on record. "P has no currently acceptable reasons (either no reasons at all, or only unacceptable ones), and is thus not a member of the current set of beliefs." (§1.1, pp. 5–6)
- One node per potential belief. "each potential belief to be used as a hypothesis or conclusion of an argument must be given its own distinct node." (§2.1, p. 9)
- The problem solver must flag contradictions and must use the non-monotonic form for anything it may want withdrawn. "it also relies on the problem solver to use non-monotonic assumptions for any beliefs to which backtracking might apply." (§4, Step 1 comment, pp. 20–21)
- The status of a node is fixed by its recorded supporters unless a new justification arrives. Supporting-nodes are defined "so that the support-status of the node in question cannot change without either a change in the support-status of one of the supporting-nodes, or without the addition of a new valid justification." (§2.4, p. 12)
- The assignment found is one of possibly several. "This relaxation procedure finds one assignment of support-statuses to nodes, but there may be several such assignments possible." (§3.2, Step 5 comment, p. 18)
- Complete recording of every inference as a formal condition: not stated. The nearest remarks are about cost: "The overhead required to record justifications for every program belief might seem excessive." and "If we throw away information about derivations, we may be condemning ourselves to continually rederiving information" (§10, p. 38).
- A single reasoner as a condition: not stated. The abstract describes the system as "a problem solver subsystem" (Abstract, p. 1).
- A closed set of nodes: not stated. Nodes can be created at any time (§1.2, p. 7).
- A correctness proof is not given in the memo. Doyle points elsewhere: reference [4] "presents a simplified LISP implementation of a TMS-like program along with a proof of its correctness." (§3.2, p. 19). That reference was not read.

### Same subject without dependence; explicit record of non-dependence

- The system cannot see subject matter at all, because it does not read statements (quotation under "Entities" above). Two nodes about the same thing are related for the system only if a justification links them.
- Doyle criticises the earlier view for the same blindness. "it encourages viewing each belief as an isolated statement, related to other beliefs only through its semantics." (§1.1, p. 4)
- Non-dependence is computed in one place, for conditional proofs. "The Find Independent Support (FIS) procedure computes SL-justifications from valid CP-justifications by finding those nodes supporting the consequent which do not depend on the hypotheses." (§3.3, p. 19)
- That device is used to make a node stand free of certain assumptions. "NG will remain in even after Step 3 makes one of the assumptions out, since the CP-justification means that NG does not depend on any of the assumptions." (§4, Step 2 comment, p. 21)
- It is also used for summaries: the new justification "will support the conclusion as a general result, independent of the particular low-level details used to derive it." (§5, p. 23)
- The set that could affect a node is named. Ancestors are "the set of nodes which might possibly affect the support-status of the node." (§2.4, p. 12). Non-dependence is therefore the absence of a node from that set; a stored statement of the form "X does not depend on Y" is not addressed.

### Multiple agents, authors or documents

- Parts of one program can act separately. "On this view, we make each module be a debater rather than an inference rule." (§6, p. 26); "different parts of the problem solver can independently rule in or rule out an alternative" (§8.2, p. 33).
- Another agent's beliefs are modelled inside the one system. "To represent a belief system within our own, we use beliefs in our own system about the beliefs and justifications in the other system." (§7, p. 27)
- The mirroring is node by node. "For each node N in an agent U's belief system, we make two nodes […] one representing that U believes in N, and the other representing that U doesn't believe in N." (§7, pp. 27–28)
- Each of U's justifications becomes a belief of ours. "we make a node UB[J] representing that U's belief system contains J." (§7, p. 28)
- Requirement stated for this use. "we must require the inference rules which draw conclusions inside a belief space to assert the corresponding beliefs about justifications for those conclusions." (§7, p. 28)
- Several independent authors each keeping their own records, or documents as sources: not addressed.

### Limits the author states

- Scope. "The TMS solves part of the belief revision problem" (§10, p. 36).
- Unsatisfiable circles. "The current version of the TMS does not handle unsatisfiable circularities (it goes into a loop)" (§3.1, p. 15).
- Conditional proofs are approximated. "Instead of attempting such a detailed analysis (for which I know no algorithms), the TMS uses the opportunistic and approximate strategy of computing SL-justifications currently equivalent to CP-justifications." (§2.5, p. 13)
- Not always incremental. "if truth maintenance is done properly it must be non-incremental in such cases." (§3.2, Step 5 comment, p. 18)
- Choice of what to withdraw is blind. "The current implementation picks the culprit and denial randomly from the alternatives, and so relies on blind search. Blind search is inadequate for all but the simplest sorts of problems" (§4, Step 3 comment, p. 21)
- No degrees. "the TMS has no non-trivial grading of beliefs." (§10, p. 37)
- The name. Footnote 1 says the term "is probably a misnomer" (§1, p. 3).
- One form described is not built: of SUM-justifications, "I have not implemented them in the TMS." (§2.6, p. 14)

---

## Source 2. Johan de Kleer, "An Assumption-based TMS", *Artificial Intelligence* 28 (1986) 127–162

### Text obtained

- URL fetched: `https://www.dekleer.org/Publications/An%20Assumption-Based%20TMS.pdf` (author's site). An Internet Archive copy of the old PARC address was also fetched but was truncated and unusable.
- Full text: 36 pages, a scan of the journal article with an embedded OCR text layer, read from start to finish. Gaps: journal p. 135 (a search trace and the paragraph around it) is unreadable in the text layer; several formulas, node examples in §4.4–4.7 and Figure 2 are garbled.
- Primary.

### Entities

- Node. "An ATMS node corresponds to a problem-solver datum. An assumption is a special kind of node." (§4.2, p. 142)
- Assumption, as against what is assumed. "An assumption is restricted to designate a decision to assume without any commitment as to what is assumed. An assumed datum is the problem-solver datum that has been assumed to hold." (§4.2, p. 142)
- Justification. "An ATMS justification describes how a node is derivable from other nodes." Its parts are "the node being justified, called the consequent; a list of nodes, called the antecedents, and the problem solver's description of the justification, called the informant" (§4.2, pp. 142–143)
- Logical form. "the justifications are propositional Horn clauses." (§4.2, p. 143)
- Environment. "An ATMS environment is a set of assumptions. Logically, an environment is a conjunction of assumptions." (§4.2, p. 143)
- Holding. "A node n is said to hold in environment E if n can be derived from E and the current set of justifications J." (§4.2, p. 143)
- Context. "An ATMS context is the set formed by the assumptions of a consistent environment combined with all nodes derivable from those assumptions." (§4.2, p. 143)
- Label. "An ATMS label is a set of environments associated with every node." (§4.3, p. 144)
- What a label says, compared with a justification. "While a justification describes how the datum is derived from immediately preceding antecedents, a label environment describes how the datum ultimately depends on assumptions." (§4.3, p. 144)
- Nogood. "The inconsistent environments are called nogoods because they represent inconsistent conjunctions of assumptions." (§4.4, p. 147)
- Premise. "A premise has a justification with no antecedents, i.e., it holds universally." (§4.4, p. 146)
- Out, in this system. "The out set contains nodes whose label is empty. These nodes hold in no known consistent context." (§4.3, p. 145)
- A footnote begins "It is important to distinguish lack of belief in a datum from belief in the negation of a datum" (footnote 1, p. 129); the rest of the footnote is cut off in the copy.

### What is recorded when a conclusion is drawn, and by whom

- The problem solver reports each inference. "The problem solver is usually at least first order and includes all domain knowledge and inference procedures. Every inference made is communicated to the TMS." (§4.1, p. 141)
- What a node holds. "It contains the problem-solver datum with which it is associated, the justifications the problem solver has created for it, and a label computed for it by the ATMS" (§4.4, p. 146)
- Who owns which part. "The label is computed by the ATMS and must not be changed by the problem solver. The datum is supplied by the problem solver, and is never examined by the ATMS." (§4.4, p. 146)
- "The justifications are supplied by the problem solver and are examined but never modified by the ATMS." (§4.4, p. 146)
- The content is opaque to the system. "When this inference is recorded as a justification, the TMS treats the expressions as uninterpreted symbols or propositional atoms." (§4.1, p. 142)
- The derived record is as general as possible. "When a derivation is made, the ATMS records it in the most general way so that it covers as large a region of the space as possible." (§1.1, p. 130)

### What happens when a premise or assumption is retracted

- The design aims to make retraction unnecessary. The abstract says "most backtracking (and all retraction) is avoided" (Abstract, p. 127); later, "There is no backtracking, no retraction, and no context switching." (§5, p. 155)
- Dropping an assumption is a change of context, answered by a subset test on labels that already exist. "The new context includes all the derivations of the preceding contexts which depend solely on the assumptions of the current context." and "Context membership is a simple subset test in the ATMS." (§1.1, p. 130)
- No status is flipped or signalled. "It is not necessary to explicitly mark data as believed or disbelieved, or signal the problem solver when the statuses of data change." (§5, p. 155)
- When assumptions are found inconsistent, what changes is the labels. "each environment of the label is added to a nogood database and all inconsistent environments (i.e., it and all its supersets) are removed from every node label." (§4.7, p. 152)
- A single assumption can be ruled out the same way. "A contradiction of length one indicates an individual assumption has become inconsistent. Each environment containing this assumption becomes inconsistent." (§6, p. 157)
- What propagates is a label (a set of assumption sets), neither a truth value nor an in/out mark. On a new justification, "the updating process recurs updating the labels of all the consequent nodes (i.e., other nodes having justifications which mention the node whose label changed)." (§4.7, p. 152)
- Retracting a justification is done indirectly. "To make a justification retractable, it is conjoined with an extra assumption which represents its defeasability. To retract the justification, the problem solver contradicts the conjoined assumption." (§4.9, p. 153)
- Direct removal exists and is discouraged. "Removing a justification from a node requires invalidating the labels of all the consequents (recursively) and recomputing them from correct labels." (§4.9, p. 153). Correct removal "means that all the labels of the datum will be as if the removed justification never existed" (§4.9, p. 153).
- The scope of a contradiction is stated as narrow. "only other data which depend on both contradicting data are removed. This is exactly the result desired from a contradiction—no more, no less." (§5, p. 154)

### One justification versus several independent justifications

- Yes, and it is visible in the label: each minimal supporting assumption set is a separate environment. A derived node example "represents the fact that w = 1 is derived from either the node b or the nodes c and d. In addition, the node holds in environments {A, B} and {C} and {E}." (§4.4, p. 147)
- A node drops out only when no environment is left. "A node has an empty label if it is not derivable from a consistent set of assumptions." (§4.3, p. 145)
- A second derivation adds an environment. In the worked example a node first labelled with {A} becomes, after another derivation via a premise and assumption C, a node "under its new label {{C}, {A}}" (§5, p. 156).
- Redundant routes are not shown in the label. "The environment {A, B, C, D} is removed because it is subsumed by {A, B, C}." (§4.7, p. 151). The justifications themselves are kept on the node.
- Minimality is tied to sensitivity. "it ensures that changing any label assumption affects the node's status." (§7, p. 160)
- Circular support is harmless without a special check. "Although it is simple to construct circular justifications, the basic ATMS mechanism will never mistakenly use it as a basis for support." (§5, p. 155)
- De Kleer's contrast with Doyle (his account of Doyle, so secondary as regards Doyle): "Although a node may have many justifications, only a few may hold, and one of these is chosen as the current supporting justification." (§3.1, p. 138)

### Assumptions that make the propagation sound

- Soundness is relative to what has been recorded. "The TMS determines belief given the justifications encountered thus far and not with respect to the logic of the problem solver." (§4.1, p. 142)
- Restated at the end. "All the ATMS can ensure is, given the justifications and assumptions so far, that these properties hold." (§7, p. 161)
- The four guaranteed properties. "The task of the ATMS is to guarantee that each label of each node is consistent, sound, complete and minimal with respect to the justifications." (§4.3, p. 144)
- Every inference is reported (quotation above, §4.1, p. 141).
- The same datum must always map to the same node. "It is crucial that two data which are the "same" be associated with the same ATMS node. This can only be achieved by some indexing scheme within the problem solver" (§4.6, p. 150)
- The problem solver must not act on statuses behind the system's back. "The difficulties arise when the problem solver is permitted to make a control decision based on the statuses, assumptions and justifications of nodes without informing the TMS." (§1.1, p. 130)
- Finite assumptions give termination. "the process must terminate because there are a finite number of assumptions." (§4.7, p. 152)
- Order does not matter. "node labels are completely insensitive to the order in which the assumptions, nodes, and justifications are introduced." (§4.6, p. 150)
- Guarantees hold only between operations. "labels are not guaranteed to be consistent and complete until the algorithm terminates." (§4.7, p. 152)
- Restricted logic in the basic system. "the ATMS does not allow negated literals and treats implication unconventionally." (§4.2, p. 143)
- A single reasoner as a condition: not stated. The architecture is described as "two components: a problem solver and a TMS" (§4.1, p. 141).
- A closed set of nodes: not stated. Nodes, assumptions and justifications arrive "one at a time" (§4.2, p. 143).

### Same subject without dependence; explicit record of non-dependence

- The system does not see subject matter. "the same expressions have internal structure to the problem solver but are atomic to the TMS." (§4.1, p. 142)
- Whether a datum is touched by a contradiction can be read off directly. "In an assumption-based TMS, one can tell directly whether an assertion is affected or not, so demanding consistency is unnecessary." (§1.2, p. 131)
- The stated principle. "Assertions derived from data unaffected by the contradiction remain useful. Only assertions directly affected by the contradiction should be retracted." (§1.2, p. 131)
- Dependence between two data can be compared through labels. "a implies b if every environment of a is a superset of one of the environments of b" (§5, p. 155)
- Non-dependence is thus the absence of an assumption from every environment of a label. A separate stored statement that one datum does not depend on another is not addressed.
- There is a grouping of nodes by subject that is independent of support: classes. "The membership of a node in a class has no relation to whether it holds in any environment." (§4.10, p. 154). A class may stand for a variable and its nodes for values: "a cell can simultaneously have many values." (§4.10, p. 154)

### Multiple agents, authors or documents

- Not addressed. The paper speaks throughout of one problem solver paired with one ATMS. "Multiple" refers to contexts: "The ATMS, on the other hand, is oriented towards problem solving in multiple contexts simultaneously." (§1.1, p. 131)
- The only per-inference attribution is the informant, "the problem solver's description of the justification" (§4.2, pp. 142–143).
- A work titled "Reasoning in multiple belief spaces" (Martins) appears in the references ([13], p. 161); the paper says only that the ATMS "is similar to systems of Martins [13] and Williams [22]" (§1.2, p. 132).

### How de Kleer says it differs from Doyle's system

- Status per datum against label per datum. "In a justification-based TMS a status of in (believed) or out (not believed) is associated with every problem-solver datum. The entire set of in data define the current context." (§1.1, p. 129)
- "in an ATMS each datum is labeled with the sets of assumptions (representing the contexts) under which it holds. These assumption sets are computed by the ATMS from the problem-solver-supplied justifications." (§1.1, p. 129)
- Consistency is not required. "There is no necessity that the overall database be consistent" (§1.1, p. 129)
- What counts as an assumption. "What Doyle [12] calls an assumption is context-dependent: an assumption is any node whose current supporting justification depends on some other node being out." (§3.2, p. 139)
- Stable support records. "Also, the justifications underlying a datum never change." (§5, p. 155)
- Summary claim. "The ATMS extends the cache idea, simplifies truth maintenance and avoids most dependency-directed backtracking." (§1.1, p. 129)

### Limits the author states

- "The ATMS is not a panacea and is not suited to all tasks." (§3, p. 137)
- Bias toward all solutions. "The ATMS is oriented to finding all solutions, and extra cost is incurred to control the ATMS to find fewer solutions." (§3, p. 137)
- Cost grows with environments. "The efficiency of the ATMS is thus directly proportional to the number of environments it is forced to consider" (§4.8, p. 153); with n assumptions "there are potentially 2^n contexts" (§4.5, p. 148; exponent restored from garbled OCR).
- Retraction. "Retraction is inherently inefficient for all TMSs." (§4.9, p. 153)
- Choosing assumptions is left outside. "Identifying what assumptions should be created, however, can be a difficult task for the problem solver or its designer." (§4.6, p. 150)
- Relevance is not guaranteed. "With the addition of every justification, the set of contexts may change and nodes that were irrelevant become relevant and vice versa." (§7, p. 161)
- Node types are fixed for efficiency. "nonassumptions cannot become assumptions, or assumptions cannot become another type of node." (§4.4, p. 147)
- Default reasoning, general propositional expressions, the interface protocol and the detailed comparison with other systems are deferred to two companion papers ([7], [8]; §1, p. 128).

---

## Source 3. Secondary fallback

Not used. Both primary texts were obtained, so the Stanford Encyclopedia entry "Logic of Belief Revision" and textbook accounts were not fetched or read.

---

## Not read / uncertain

- Doyle's journal article (*Artificial Intelligence* 12(3), 1979) was not obtained. All Doyle notes rest on AI Memo 521. Whether the journal text differs in any quoted passage is unknown.
- Both texts were read through OCR and quotations were not checked against the page images. Silent corrections of OCR letter errors may themselves be wrong. Symbols for negation, implication and subscripts are unreliable in both; anything depending on them should be checked against the scans.
- Doyle page numbers are the memo's printed numbers as recovered by OCR and from the contents list; some may be one page out.
- Doyle Figure 3 (table of dependency relationships) was unreadable; Figures 1 and 2 only partly readable.
- De Kleer journal p. 135 was unreadable in the text layer. It appears to hold the search trace and the introduction of chronological backtracking in §2.2. Garbled formulas in §1.2, §4.4, §4.5 and §4.7 were not reconstructed.
- De Kleer's companion papers, "Extending the ATMS" ([7]) and "Problem solving with the ATMS" ([8]), were not read. He places there the handling of defaults, the problem-solver protocol and "an extensive comparison of the ATMS with other TMSs" (§1, p. 128).
- Works that Doyle cites for further detail were not read: his technical report TR-419, the Charniak, Riesbeck and McDermott chapter said to contain a correctness proof, and McDermott and Doyle's "Non-Monotonic Logic I".
- Whether either system has been given a formal soundness proof under stated conditions cannot be answered from these two texts alone. Doyle gives none in the memo; de Kleer defines the four label properties and asserts that the algorithms maintain them, without a proof in this paper.
- The direct MIT DSpace record page was never retrieved (HTTP 429), so the memo's catalogue metadata was not seen; identification rests on the title page of the scan.
