# Literature review: what happens to later works when a claim is withdrawn

> **Superseded (22 Nov 2026).** A first pass, largely from memory. Use `LITERATURE-ANALYSIS.md` and the reading notes
> in `sources/` for any statement about prior work; treat this file as a list of leads.

**Compiled by an AI model on 22 November 2026. It has not been checked by a person.**

How to read the references. Each one was checked on that date in one of two ways, marked after the link:
*[read]* means the page, abstract or specification text at that address was fetched and the sentence here rests on
it; *[title]* means only that the DOI or URL exists and has that title and those authors (DOIs were checked against
the Crossref metadata API, not by opening the publisher's page), and the description comes from the model's general
knowledge of the work. Treat *[title]* descriptions as unconfirmed. Nothing here is the result of a systematic search.

## The question

A reviewer put it this way. A fixed work makes a claim; the publisher withdraws it. For each later work, say which
of four things holds:

1. it **repeats** the erroneous claim;
2. it has an argument that **depends** on the claim;
3. it **mentions** the same subject without depending on the claim;
4. it **knowingly addresses** the correction.

The format in this repository (`SPEC.md`, v0.2) records hand-written `follows-withdrawal`, `follows-dispute` and
`same-as` links. These roughly cover case 4 and the precondition for case 1. It has nothing for cases 2 and 3.

## Structured claims and arguments

**Nanopublications.** A nanopublication is a small RDF assertion with its provenance and publication information,
made immutable by a hash in its identifier and usually signed. Kuhn and colleagues describe how one is updated or
withdrawn: a new nanopublication carries `npx:supersedes` in its publication info, or a separate one asserts
`npx:retracts`, and either counts only if signed with the same key as the original. Services then hide or replace
the old one.
Refs: Groth, Gibson, Velterop 2010, <https://doi.org/10.3233/ISU-2010-0613> *[title]*; Kuhn et al. 2021,
<https://doi.org/10.7717/peerj-cs.387>, text read at <https://pmc.ncbi.nlm.nih.gov/articles/PMC7959648/> *[read]*;
library documentation, <https://nanopub.readthedocs.io/en/latest/publishing/retraction.html> *[read]*.
*For the four-way distinction:* it gives withdrawal and replacement of the claim itself, which this format also has;
nothing found in these sources says what a retraction means for other nanopublications that used the retracted one.

**Micropublications.** Clark, Ciccarese and Goble model a scientific claim together with its support: statements,
data, methods, and `supports` / `challenges` relations, from a bare attributed statement up to a full argument
graph, as stand-off metadata.
Ref: Clark et al. 2014, <https://doi.org/10.1186/2041-1480-5-28> *[read, abstract]*.
*For the distinction:* a support graph is what case 2 needs, since "depends on" is a path of support edges; the
model does not define what follows when a supporting node is withdrawn.

**Argument Interchange Format and argumentation frameworks.** AIF is an interchange ontology of information nodes
and scheme nodes (inference, conflict). Dung's abstract frameworks reduce arguments to nodes and an attack relation
and define which sets are acceptable. Bipolar frameworks add a support relation; frameworks with necessities add
"A is required for B", which is the nearest formal counterpart of dependence.
Refs: Chesñevar et al. 2006, <https://doi.org/10.1017/S0269888906001044>; Dung 1995,
<https://doi.org/10.1016/0004-3702(94)00041-X>; Cayrol and Lagasquie-Schiex 2005,
<https://doi.org/10.1007/11518655_33>; Nouioua and Risch 2011, <https://doi.org/10.1007/978-3-642-23963-2_14>
*[all title]*.
*For the distinction:* given a graph with necessity edges, losing a premise propagates by definition (case 2); the
theory assumes the graph exists and says nothing on obtaining it from films or prose, nor on cases 1, 3 and 4.

**ClaimReview and MediaReview.** schema.org types by which a fact-checker publishes a verdict on someone else's
claim or media item. Google retired the ClaimReview display in Search in 2025.
Refs: <https://schema.org/ClaimReview>, <https://schema.org/MediaReview> *[read]*; Poynter, 21 July 2025,
<https://www.poynter.org/ifcn/2025/google-claimreview-fact-checks-snippets-removed/> *[read, headline and standfirst]*.
*For the distinction:* a third-party rating of one claim in one place; no link from the rating to later works. The
related research task of matching new statements to already-checked claims (Shaar et al. 2020,
<https://arxiv.org/abs/2005.06058> *[read, abstract]*) addresses detection for case 1 only.

## Belief revision and reason maintenance

**AGM belief revision.** Alchourrón, Gärdenfors and Makinson give rationality postulates for contracting and
revising a logically closed set of beliefs. The theory is about what a single reasoner should still believe after
giving something up, with minimal change.
Refs: AGM 1985, <https://doi.org/10.2307/2274239> *[title]*; overview, Stanford Encyclopedia of Philosophy,
<https://plato.stanford.edu/entries/logic-belief-revision/> *[title]*.
*For the distinction:* AGM works on closed theories that keep no record of why a belief is held, so it cannot by
itself separate case 2 from case 3; the belief-base variants that keep such a record were not reviewed.

**Truth maintenance systems.** Doyle's justification-based TMS stores, for every belief, the justifications that
produced it, and relabels beliefs in and out when a premise is retracted. De Kleer's assumption-based TMS labels
each conclusion with the minimal sets of assumptions it holds under, so the effect of dropping an assumption is read
off the labels, and a conclusion with a second independent support survives.
Refs: Doyle 1979, <https://doi.org/10.1016/0004-3702(79)90008-0>; de Kleer 1986,
<https://doi.org/10.1016/0004-3702(86)90080-9> *[both title]*.
*For the distinction:* this is the classic machinery for case 2, and the ATMS label also captures "depends, but not
solely". It requires that dependencies be recorded when a conclusion is drawn. It has no notion of an agent that
repeats a claim without deriving anything from it (1), or that knows of the retraction (4).

## Provenance and lineage

**W3C PROV and PAV.** PROV describes entities, activities and agents. `prov:wasDerivedFrom` and its subtypes
`prov:wasRevisionOf` and `prov:wasQuotedFrom` link an entity to what it came from; `prov:wasInvalidatedBy` and
`prov:invalidatedAtTime` record that an entity ceased to be valid. PAV is a lightweight vocabulary for authoring
and versioning (previous version, derived from, imported from).
Refs: PROV-O, <https://www.w3.org/TR/prov-o/> *[read, term list]*; PROV-DM, <https://www.w3.org/TR/prov-dm/>
*[title]*; Ciccarese et al. 2013, <https://doi.org/10.1186/2041-1480-4-37> *[title]*.
*For the distinction:* derivation is one undifferentiated relation between whole artefacts. PROV can say a work was
derived from another and that the other was invalidated; as far as this review found, it defines no inference from
the second fact to the first, and does not separate "quoted" from "relied on".

**Why-provenance and lineage in databases.** For a query result, why-provenance is the set of source tuples that
suffice to produce it; provenance semirings generalise this to a polynomial that also shows alternative
derivations. Deletion propagation asks which outputs disappear when a source tuple is deleted. OpenLineage is an
industry standard for job-level lineage.
Refs: Buneman, Khanna, Tan 2001, <https://doi.org/10.1007/3-540-44503-X_20>; Green, Karvounarakis, Tannen 2007,
<https://doi.org/10.1145/1265530.1265535>; Cheney, Chiticariu, Tan 2009, <https://doi.org/10.1561/1900000006>;
Buneman, Khanna, Tan 2002, <https://doi.org/10.1145/543613.543633> *[all title]*; <https://openlineage.io/docs/>
*[title]*.
*For the distinction:* an exact answer to case 2, including redundancy, when the derivation is a query. An argument
in a film is not a query, so the definitions transfer only as an analogy.

## Retraction in the scientific literature

**How retracted papers keep being cited.** Hsiao and Schneider examined 13,252 post-retraction citation contexts in
biomedicine and found that 722 (5.4%) acknowledged the retraction. Avenell and colleagues took 12 retracted trial
reports, found 68 reviews, guidelines and trials citing them, judged that 13 would likely change their findings if
the reports were removed, and found that one had been reassessed. Van der Vet and Nijveen traced one retracted
*Nature* paper through its full citation network and found propagation through direct but not indirect citations.
Other studies exist that were checked by title only.
Refs: Hsiao and Schneider 2021, <https://doi.org/10.1162/qss_a_00155> *[read, abstract]*; Avenell et al. 2019,
<https://doi.org/10.1136/bmjopen-2019-031909> *[read, abstract]*; van der Vet and Nijveen 2016,
<https://pmc.ncbi.nlm.nih.gov/articles/PMC5793988/> *[read, abstract]*; Schneider et al. 2020,
<https://doi.org/10.1007/s11192-020-03631-1>; Bar-Ilan and Halevi 2017,
<https://doi.org/10.1007/s11192-017-2242-0>; Lu et al. 2013, <https://doi.org/10.1038/srep03146>; Azoulay et al.
2015, <https://doi.org/10.1162/REST_a_00469>; Fanelli, Wong, Moher 2022,
<https://doi.org/10.1080/08989621.2021.1947810> *[all title]*; Huang et al. 2025 preprint,
<https://arxiv.org/abs/2501.00473> *[read, abstract]*.
*For the distinction:* these measure cases 4 (acknowledged or not) and, in Avenell's hand assessment, case 2 ("would
the finding change"). They are after-the-fact studies by third parties, at the grain of the paper.

**The keystone framework.** Fu and Schneider ask directly whether a citing paper's findings "fundamentally depend"
on an unreliable one. They define a keystone statement as one whose unreliability threatens the argument for a main
finding, separate citations used in the argument from those that are not (critique, homage), and separate a
citation standing alone from one of several redundant ones. Two pilot case studies, done by hand.
Ref: Fu and Schneider 2020, <https://doi.org/10.1145/3383583.3398514>, text read at
<https://pmc.ncbi.nlm.nih.gov/articles/PMC8300994/> *[read]*.
*For the distinction:* **the closest prior work found for separating case 2 from case 3.** It is an analyst's audit
of papers, not a record the citing author publishes, and it does not cover repetition (1) or acknowledgement (4).

**Retraction infrastructure and alerts.** Crossmark carries a paper's update status; Crossref now holds the
Retraction Watch database openly; NISO's CREC practice covers how retraction metadata should be communicated.
Zotero warns when a library item or a citation in a document has been retracted. RetractoBot emails authors who
cited a paper that was later retracted; its randomised trial (7,958 retracted articles in the intervention arm,
7,963 control) reported no significant fall in citations at one year.
Refs: <https://www.crossref.org/services/crossmark/> *[title]*;
<https://www.crossref.org/blog/news-crossref-and-retraction-watch/> *[title]*;
<https://www.niso.org/publications/rp-45-2024-crec> *[title]*;
<https://www.zotero.org/blog/retracted-item-notifications/> *[read]*; <https://www.retracted.net/> *[read]*; trial
abstract, Peer Review Congress,
<https://peerreviewcongress.org/abstract/notifying-authors-that-they-have-cited-a-retracted-article-and-future-citations-of-retracted-articles-the-retractobot-randomized-controlled-trial/>
*[read; conference abstract, no full paper found]*; design report by Woods et al.,
<https://gwpress.manifoldapp.org/read/retraction-as-a-design-problem> *[title]*.
*For the distinction:* all of these flag "cites something retracted" and stop there. None says which of the four
cases the citation is.

**Citation typing.** CiTO gives a citation a typed relation. Its terms include `cito:citesAsEvidence`,
`cito:obtainsSupportFrom`, `cito:usesConclusionsFrom`, `cito:discusses`, `cito:citesForInformation`,
`cito:disputes`, `cito:refutes`, `cito:qualifies`, `cito:corrects`, `cito:updates`, `cito:retracts` and
`cito:isRetractedBy`. Automatic classifiers assign coarser labels: scite marks each citation statement as
supporting, contrasting or mentioning; the citation-function line (Teufel; Jurgens; SciCite) uses classes such as
background, use and comparison. Recent work moves to claim grain: ClaimFlow annotates 4,871 cross-paper claim
relations as supports, extends, qualifies, refutes or background.
Refs: CiTO, <https://sparontologies.github.io/cito/current/cito.html> *[read, term list]*; Peroni and Shotton 2012,
<https://doi.org/10.1016/j.websem.2012.08.001> *[title]*; Shotton 2010,
<https://doi.org/10.1186/2041-1480-1-S1-S6> *[title]*; Nicholson et al. 2021,
<https://doi.org/10.1162/qss_a_00146> *[read, abstract]*; Teufel et al. 2006,
<https://aclanthology.org/W06-1613/> *[title]*; Jurgens et al. 2018, <https://doi.org/10.1162/tacl_a_00028>
*[title]*; Cohan et al. 2019, <https://arxiv.org/abs/1904.01608> *[title]*; Pramanick et al. 2026,
<https://arxiv.org/abs/2603.16073> *[read, abstract]*; Ding and Omran 2026, <https://arxiv.org/abs/2605.30966>
*[read, abstract]*.
*For the distinction:* CiTO already has words for most of the four cases: `usesConclusionsFrom` for 2, `discusses`
for 3, `corrects` or `disputes` for part of 4. What CiTO types is the citation as written. It does not type the
citing work's status once the cited work has changed, and the term list has nothing for "cites a retracted work,
aware of the retraction".

## Software supply chain

**VEX.** A Vulnerability Exploitability eXchange statement is issued by the supplier of a *downstream* product
about an *upstream* vulnerability. OpenVEX has four statuses: `not_affected`, `affected`, `fixed`,
`under_investigation`. A `not_affected` statement must give a justification from a fixed list:
`component_not_present`, `vulnerable_code_not_present`, `vulnerable_code_not_in_execute_path`,
`vulnerable_code_cannot_be_controlled_by_adversary`, `inline_mitigations_already_exist`. CSAF 2.0 has a VEX profile
with product statuses including `known_affected`, `known_not_affected`, `fixed` and `under_investigation`.
Refs: OpenVEX specification, <https://github.com/openvex/spec/blob/main/OPENVEX-SPEC.md> *[read]*; CSAF 2.0,
<https://docs.oasis-open.org/csaf/csaf/v2.0/os/csaf-v2.0-os.html> *[read]*; CISA minimum requirements,
<https://www.cisa.gov/resources-tools/resources/minimum-requirements-vulnerability-exploitability-exchange-vex>
*[title]*; CycloneDX VEX, <https://cyclonedx.org/capabilities/vex/> *[title]*.
*For the distinction:* the closest structural match found. "Present but not in the execute path" is case 3;
`affected` is case 2; `fixed` is close to case 4; `under_investigation` is an honest fifth state. VEX has no
counterpart to case 1, because software either contains a component or does not, whereas a work can restate a claim
without citing anyone.

**SBOMs, reachability, in-toto, SLSA.** An SBOM lists a product's components and their dependency relations.
Scanners that match SBOMs against advisories over-report, which is why VEX exists; reachability analysis decides
from the code whether the vulnerable part is actually used (Ponta et al. report that 88.8% of the metadata-only
findings they reviewed were false positives). in-toto and SLSA attest how an artefact was built; this repository's
format is an in-toto predicate. The vetted in-toto predicate list, as fetched, has vulnerability-scan and SBOM
predicates but no VEX predicate.
Refs: NTIA minimum elements,
<https://www.ntia.gov/report/2021/minimum-elements-software-bill-materials-sbom> *[title]*; Ponta, Plate, Sabetta
2020, <https://doi.org/10.1007/s10664-020-09830-x> *[read, abstract]*; Torres-Arias et al. 2019,
<https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias> *[title]*;
<https://slsa.dev/spec/v1.0/> *[title]*; <https://github.com/in-toto/attestation/tree/main/spec/predicates>
*[read, file list]*.
*For the distinction:* the SBOM-versus-reachability gap is the same gap as "cites" versus "depends". In software
the question can be settled by program analysis. No equivalent test for prose or film is known to this review.

**C2PA ingredients and Starling Lab.** A C2PA manifest lists the assets a file was made from as ingredients, each
with a relationship of `parentOf`, `componentOf` or `inputTo`, and validators check ingredient manifests
recursively. Starling Lab's Authenticated Attributes attach signed statements to a media file's hash.
Refs: C2PA specification 2.2,
<https://spec.c2pa.org/specifications/specifications/2.2/specs/C2PA_Specification.html> *[read, ingredient
sections]*; <https://github.com/starlinglab/authenticated-attributes> *[title]*.
*For the distinction:* ingredients record that pixels or audio were reused, which is a form of case 1 at the level
of material. They do not record claims, and nothing was found on what a manifest should say when an ingredient's
publisher withdraws something.

## Journalism and Wikipedia

**Corrections practice.** The IFCN code requires signatories to publish and follow a corrections policy and to try
to ensure readers see the corrected version. A Poynter analysis of one month of Associated Press corrections (149)
reported that uncorrected originals of more than half remained on subscriber sites; this is one analyst's count,
not a peer-reviewed study. Research on corrections is mostly about readers: whether a correction changes belief or
trust.
Refs: <https://ifcncodeofprinciples.poynter.org/the-commitments> *[read]*; Poynter, 2018,
<https://www.poynter.org/fact-checking/2018/when-wire-services-make-mistakes-misinformation-spreads-quickly/>
*[read]*; Maier 2007, <https://doi.org/10.1080/17512780601078845>; Karlsson, Clerwall, Nord 2017,
<https://doi.org/10.1177/1077699016654680>; Nyhan and Reifler 2010,
<https://doi.org/10.1007/s11109-010-9112-2>; Lewandowsky et al. 2012,
<https://doi.org/10.1177/1529100612451018> *[all title]*.
*For the distinction:* the wire-copy case is case 1 in its purest form (verbatim repetition) and shows it goes
unrepaired. No machine-readable practice for cases 2 to 4 in journalism was found.

**Wikipedia.** RetractionBot matches cited DOIs and PMIDs against the Retraction Watch database and adds a
`{{Retracted}}` tag. An editor who is citing the retracted paper on purpose sets `intentional=yes`, which removes
the warning and files the article under a separate category. Shi and colleagues found 1,181 citations of retracted
papers on English Wikipedia; 71.6% were initially problematic, and these persisted for a median of 3.68 years.
Refs: <https://en.wikipedia.org/wiki/User:RetractionBot> *[read]*;
<https://en.wikipedia.org/wiki/Template:Retracted> *[read]*; Shi et al. 2025 preprint,
<https://arxiv.org/abs/2509.18403> *[read, abstract]*.
*For the distinction:* `intentional=yes` is a deployed, machine-readable marker for case 4, set by the downstream
author. It is a single flag; cases 1 to 3 all sit together under the red warning.

## Where a contribution could lie

Nothing in the four-way distinction is conceptually new. Each case has a name somewhere above: repetition (claim
matching, `same-as`), dependence (TMS justifications, necessity relations, keystone statements, VEX `affected`),
mention without dependence (VEX `not_affected` with a justification, scite "mentioning", `cito:discusses`), and
knowing treatment (Wikipedia's `intentional=yes`, Hsiao and Schneider's "acknowledged"). A claim to originality
would have to be narrow. Three candidates, none established:

1. **The VEX shape applied to claims.** In every scholarly system reviewed, the status of a later work with respect
   to a retraction is worked out by a third party afterwards (keystone audits, scite, RetractionBot), or not at
   all. VEX has the downstream publisher state it, signed, with a required justification when the answer is "not
   affected", and with "under investigation" allowed. This review found no scholarly or media format that does
   this. One search for the analogy returned nothing relevant; that is weak evidence of absence.
2. **A minimal relation set.** A plausible set is small: `repeats`, `depends-on` (with a marker for sole versus
   redundant support, after the ATMS and keystone distinction), `mentions-only` (with a justification), `addresses`
   (the present `follows-withdrawal`), and `under-review`. Whether these five are sufficient, mutually exclusive
   and usable by people is an empirical matter. CiTO shows that a rich vocabulary can exist for years without
   wide use by authors; this review did not look for adoption figures.
3. **Dependencies declared at the time of writing.** A TMS works because justifications are stored when a
   conclusion is drawn. A format in which each claim lists the claims it rests on (in its own work or an earlier
   one) would make case 2 a graph lookup, not a judgement. That is an application of Doyle's idea, not an
   advance on it. What is unknown is whether a publisher can record such links completely enough to be useful.

What would have to be shown:

- that independent annotators, given a withdrawn claim and a later work, agree on the four-way label at an
  acceptable rate. The examples here contain two cross-work links, both written by the publisher's own AI system.
  That is not a test;
- that declared dependencies match the dependencies a reader finds, using something like Avenell's counterfactual
  ("would this conclusion change if the claim were removed");
- that the "mentions only" justification can be checked by someone other than the publisher. VEX itself notes that
  some justifications are "difficult to prove conclusively";
- that publishing a status changes anything downstream. The RetractoBot result (no significant effect at one year)
  is a caution that telling people is not enough.

If these were shown, the contribution would be an integration and an empirical result about one kind of
publication. It would not be new theory.

## Not established

- **This is not a systematic review.** Sources were chosen from the model's prior knowledge and about ten web
  searches. Important work may be missing.
- **Most primary sources were not read in full.** Every *[title]* entry is described from memory. In particular
  the summaries of Dung, bipolar and necessity frameworks, AGM, Doyle, de Kleer, PAV, the database provenance
  papers, Lu et al., Azoulay et al., Fanelli et al., and the journalism studies have not been checked against the
  texts. The statement that AGM "keeps no record of why a belief is held" is a standard characterisation, not a
  quotation.
- **References that could not be opened** (see also the report that accompanied this file): the Nieman Lab article
  on Google and ClaimReview (HTTP 403), the AIF community site, newsdiffs.org, and the publisher pages of several
  papers, for which PubMed Central copies or Crossref metadata were used instead. The first three are not cited.
- **Not covered at all:** legal citators, which mark later treatment of a case and may be the oldest working
  example of this problem; belief-base revision and defeasible reasoning (rebutting versus undercutting defeat);
  argument mining and natural-language inference as ways to detect dependence automatically; scientific
  claim-verification datasets; Wikidata's deprecated rank; DataCite and JATS relation types; the Open Research
  Knowledge Graph; package deprecation and security-advisory practice outside VEX; any literature in languages
  other than English.
- **Two 2026 items surfaced by search were only skimmed:** a workshop paper proposing retraction indicators and
  trust propagation in scholarly knowledge graphs (<https://ceur-ws.org/Vol-4291/paper14.pdf>, first page read) and
  a system that propagates trust through a per-paper claim graph (<https://arxiv.org/abs/2603.23526>, abstract
  read). Either may be closer to the question than this review recognises.
- **Whether anyone has already proposed "VEX for claims"** under another name is not known.
- **Whether the current state of each standard is as described.** Specifications were read at the versions linked;
  later versions may differ. The RetractoBot result is from a conference abstract.
