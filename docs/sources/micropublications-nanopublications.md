# Micropublications and nanopublications: reading notes

Reading notes compiled by an AI model on 22 Nov 2026 from the fetched texts; not checked by a person.

Conventions used below.

- Every quotation is verbatim from the text fetched in this session and is at most 40 words. The locator in brackets is the section heading, figure or table of the source.
- "Not addressed" means the fetched text was searched (by reading and by term search) and nothing was found. The search terms are given each time.
- Sentences that begin "Reading note:" are the compiler's inference from the quoted text, not a statement by the authors.
- Class and predicate names are spelled as in the sources (American spelling where the source uses it).

Sources covered:

1. Clark, Ciccarese, Goble (2014), Micropublications (article and its three additional files).
2. Kuhn et al. (2021), Semantic micro-contributions with decentralized nanopublication services.
3. Groth, Gibson, Velterop, The Anatomy of a Nano-publication (a four-page draft copy only; see caveat).
4. nanopub.net: Nanopublication Guidelines (working draft) and two handbook pages (versions and retractions; trust and approval).

---

## 1. Clark, Ciccarese, Goble (2014), "Micropublications: a semantic model for claims, evidence, arguments and annotations in biomedical communications", J. Biomedical Semantics 5:28

### Text obtained

- Article: `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4530550&rettype=xml` (PubMed Central full-text XML for PMC4530550). The whole article body, abstract, table and figure captions, endnotes and back matter were read in full as text.
- Figures: the 21 figures are images. Only Figures 18 and 19 were opened as images (from `media.springernature.com`, the publisher's figure files). For all other figures only the captions were read.
- Additional files (all three read in full as text extracted from the PDFs), fetched from `https://static-content.springer.com/esm/art%3A10.1186%2F2041-1480-5-28/MediaObjects/13326_2013_208_MOESM{1,2,3}_ESM.pdf`:
  - "Class, Predicate and Rule Definitions for Micropublications" (headed "Additional Material 1" inside the PDF).
  - "OWL Vocabulary and RDF Examples" (headed "Additional Material 2" inside the PDF).
  - "Relationship of Micropublications to the SWAN Model" (headed "Additional Material 3").
  - The article and the PDFs number the first two files differently (the article calls the OWL file "Additional file 1" in the abstract and the class definitions "Additional file 2" in Results). They are cited below by title.
- The OWL vocabulary itself at `http://purl.org/mp/` was not obtained (HTTP 400).

### Entities the model represents

- Representation is the top class for anything in an argument: "a class whose subclasses include Sentence, Statement, Claim, Data, and Method." [Results, "Representing arguments"]
- "A Representation may be a Sentence, Data, Method, Micropublication, Attribution, or ArticleText." [Results, "Outline semantic representation of the model", 1g]
- Sentence, Statement, Claim: "A Sentence is a well-formed series of symbols intended to convey meaning." "A Statement is a declarative Sentence." "A Claim is the single principal Statement arguedBy a Micropublication." [Outline semantic representation, 3a–3c]
- Qualifier, Reference, SemanticQualifier: "A Qualifier is a Sentence, which may modify a Statement. References and SemanticQualifiers (tags) are two varieties of Qualifier." [Outline semantic representation, 3d]
- Reference: "a Qualifier purporting to indicate a certain document; when deployed as a Qualifier of a Statement, indicating that support for the Statement may be found in the referenced document." [Class, Predicate and Rule Definitions, A.1.1.1]
- Data, Method, Material: "A Method is a reusable recipe showing how the Data were obtained; it specifies an Activity, and may refer to some Material as a component of the recipe." [Outline semantic representation, 4g] "A Procedure or a Material is a Method." [Representing arguments]
- Attribution: "a Representation showing how, by whom, and in what context, an Artifact was made, modified, and/or acquired" [Class, Predicate and Rule Definitions, A.1.1.1]
- Agent: "A Person or an Organization is an Agent." [Outline semantic representation, 1c]
- Micropublication: "A Micropublication is a set of Representations, having supports and/or challenges relations to one another and potentially to those which are an elementOf other Micropublications." [Outline semantic representation, 5a]
- Minimal and maximal forms: "The minimal form of a micropublication is a statement with its attribution. The maximal form is a statement with its complete supporting argument" [Abstract, Results]
- SupportGraph and ChallengeGraph: "The supporting Representations which are elementOf the Micropublication will be in its SupportGraph; challenging elements, will be in its ChallengeGraph. Dashed-line boundaries indicate graphs instantiated by query." [Figure 5 caption]
- Holotype and similarity group: "a Statement which expresses the same or substantially similar meaning to one or more other Statements, and which is selected for convenience to represent them." [Class, Predicate and Rule Definitions, A.1.1.4]
- Annotation target (taken from an external annotation ontology, not a class of the model itself): see "Anchoring" below.

### Relations between entities, with exact names

Names as printed: `supports` / `supportedBy`; `challenges` / `challengedBy`; `directlyChallenges`; `indirectlyChallenges`; `discusses` / `discussedBy`; `argues` / `arguedBy`; `asserts` / `assertedBy`; `quotes` / `quotedBy`; `hasElement` / `elementOf`; `qualifies` / `qualifiedBy`; `hasAttribution`; `attributionOfAgent`; `attributionAsAuthor`, `attributionAsCurator`, `attributionAsEditor`, `attributionAsPublisher`; `atTime`; `hasHolotype` / `holotypeFor`; `represents` / `representedBy`; `hasSupportGraphElement`; `hasChallengeGraphElement`; `evidenceSupports`, `dataSupports`, `methodSupports`; `supportedByData`, `supportedByMethod`; `produces`; `usedIn`. [Outline semantic representation; Class, Predicate and Rule Definitions, A.1.1–A.1.2]

- supports: "The supports property is a transitive relation between Representations." [Outline semantic representation, 2a]
- supports, defined: "A Representation supports another Representation, when the second Representation provides a warrant for belief in the first." [Class, Predicate and Rule Definitions, A.1.2] (Reading note: the direction in this sentence appears reversed relative to the examples; it is quoted as printed.)
- One relation name is used on purpose for different kinds of backing: "the relation between data and its interpretation in a textual statement is called support, as is the relationship between a statement and the reference cited to justify it." [Methods, "Modeling considerations"]
- The authors decline separate warrant/backing relation types: "we avoid that, because these concepts become relativized across a large network: one publication’s backing is another’s warrant." [Modeling considerations]
- challenges: "The challenges property is inferred when a Representation either directlyChallenges another, or indirectlyChallenges it by undercutting (directlyChallenges) a Representation which supports it." [Outline semantic representation, 2b]
- directlyChallenges: "a Representation which directlyChallenges another, says that it is false." [Class, Predicate and Rule Definitions, A.1.2]
- discusses: "A Representation discusses another when it comments neutrally upon it." [Class, Predicate and Rule Definitions, A.1.2] The string "discusses" as a predicate does not occur in the article body; it is defined only in this additional file.
- asserts and quotes: "A Representation assertedBy a Micropublication is originally instantiated by that Micropublication." "A Representation quotedBy a Micropublication is referred to by that Micropublication, after first being instantiated by another Micropublication." [Outline semantic representation, 5b]
- Attribution counts as support: "hasAttribution; domain Artifact; range: Attribution; subproperty of supports." [Class, Predicate and Rule Definitions, A.1.1.1]

Same work versus across works:

- Within one micropublication: "The supports relationships amongst the Representations in a single Micropublications are structured as a directed acyclic graph (DAG), whose root is the Micropublication’s Claim." [Outline semantic representation, 5c]
- The same `supports` and `challenges` names are used across works: "Defining this relationship consistently across the model – whether we are dealing with supporting statements, data, or methods – also allows us to bridge the gap between internal argument structure, and inter-argument structure." [Representing arguments]
- Cross-work links are stated by a further micropublication that quotes the elements and asserts the new link: "MP6 quotes C3, S1, S2, C1.1 and C2.1. It asserts the (new) support relationships between C1.1/S1, and C2.1/S2." [Example 4]
- "Micropublication MP6 asserts the new information that C1.1 is support for S1; and C2.1 is the support for S2." [Figure 11 caption]
- Cross-work chains are named: "We call the graphs C1.1 → S1 and C2.1 → S2, Claim lineages, by analogy with biological lineages." [Example 4] "Claim lineages are chains of citing/cited claims." [Use case analysis, 4]
- `hasHolotype` / `holotypeFor` relates statements in different works: "The Holotype is from one of three additional publications, outside the Claim Lineage C1→ S1." [Figure 12 caption]
- `challenges` across works, two cases: "The first way (Case 1) is to model the challenges made within a scientific article, against claims of another publication. The second way (Case 2) is to model disagreement of two articles “from the outside”" [Example 8]

### Does it distinguish (a) repeating, (b) depending, (c) discussing/criticising, (d) shared topic?

(a) A later work repeating a claim.

- Sameness of meaning is modelled with similarity groups: "We call these Statements similogs of one another. Groups of similar statements are equivalence classes, defined as having "sufficient" closeness in meaning to a representative exemplar, or Holotype Claim." [Example 5]
- Two sources of repetition are named: "Resolution of references often entails finding a claim in a cited document, which is similar to the claim formulated in the citing document. Further, parallel claims, of equivalent or near-equivalent meaning, may arise from different lines of research" [Use case analysis, 5]
- Repetition through citation is the motivating problem: "These can be made even more problematic as they are repeatedly cited and transformed in claim networks." [Use case analysis, 4]
- In the RDF example the holotype both groups and is supported by its similogs: `mp:supportedBy :C1, :C1_1, :C4, :C5, :C6; mp:holotypeFor :C1, :C1_1, :C4, :C5, :C6` [OWL Vocabulary and RDF Examples, A.2.4]

(b) A later work's argument depending on a claim.

- Dependence is expressed with `supports`, resolved from document level to claim level: "The citing Statements in [27] are now connected directly and transparently to their backing in other publications at the level of Claims." [Example 4]
- "Claim C3 in Figure 10, relies on three logical elements" and "A flaw in any of these elements undercuts Claim C3, which is the essential argument of the publication." [Example 4]
- Reading note: there is no separate predicate named for dependence. A later statement that paraphrases and cites an earlier claim is linked to it by `supports`; whether the later work merely repeats the claim or builds on it is not given distinct predicates. The holotype relation adds "same meaning" on top of, not instead of, `supports`.

(c) A later work discussing or criticising a claim.

- Criticism: `challenges`, `directlyChallenges`, `indirectlyChallenges` (quoted above).
- Neutral comment: `discusses` (quoted above; defined in the additional file only).
- Annotation and comment by a reader is a new micropublication: "The reader could then create annotation, modeled as a new, independent micropublication, referencing the original" [Example 7]
- In the worked annotation example the link drawn is `supports`, not `discusses`: "C10 is a Claim made by the annotator, “A. Neuroscientist”. It is supported by Statement C1 in Spilman et al. 2010, which it annotates." [Figure 16 caption]

(d) Mere shared topic.

- Not addressed as a relation between claims. Terms searched in the article and the three additional files: "topic", "tag", "about", "SemanticQualifier". The nearest device is a tag on a single statement: "References and SemanticQualifiers (tags) are two varieties of Qualifier." [Outline semantic representation, 3d]
- The word "topic" occurs only in general phrases such as "Topic-centric claim networks may be equivalent to domain-centric knowledgebasees" [Use case analysis]

### Retraction, withdrawal, revision

- Not addressed as a modelled status. Terms searched in the article and three additional files: "retract", "withdraw", "revis", "version", "supersed", "obsolete". "Retract" occurs twice, both as motivation: "Retractions themselves are an increasingly common event [6]." [Background, "The role and importance of empirical evidence"] "Version" occurs only for software versions, the "annotator’s version" of a holotype, and manuscript versions.
- The model treats claims as defeasible rather than as having a status flag: "What claims are considered true, may evolve over time, based on re-examination of evidence and development of new evidence. Assertions may be criticised and refuted. Thus scientific reasoning is defeasible" [Methods, "Formalizing scientific publications as arguments"]
- What is propagated is a challenge relation, by inference along `supports`: "If I challenge the Method published by Bob, and used by Mary in some other publication to derive her Data, this challenge should propagate up to the central Claim of Mary’s study, because we have undercut its support." [OWL Vocabulary and RDF Examples, A.2.1.5]
- Mechanism: "the indirectlyChallenges property will be entailed as a property chain on directlyChallenges and supports." [OWL Vocabulary and RDF Examples, A.2.1.5]
- "a Representation which challenges any Representation in the chain of support for another Representation, indirectlyChallenges that Representation." [Class, Predicate and Rule Definitions, A.1.2]
- Tracing forward from flawed methods is stated as a use, without a mechanism beyond the graph: "methods and materials later found to be flawed might be easily traced to claims based upon them." [Example 2, Use Case Details]
- The stated purpose is an alert: "Since this is an attack on the validity of the model of AD used in the Spilman et al. experiments, in constructing an extended network of Claims we would like to be alerted to this." [Example 8]
- Effect on the dependent claim is worded as doubt, not falsity: "If the warrant does not adequately represent, distorts, or fabricates its backing, and this is known, the validity of the Claim it supports is called into question." [Discussion, "Supporting reproducibility in research"]
- Reading note: the thing propagated is an inferred `indirectlyChallenges` / `challenges` relation. The texts read do not describe propagation of a truth value, a status field, or an obligation on anyone to review. A direct challenge is defined as saying the target "is false", but the inferred indirect challenge is described as undercutting support.
- The additional file notes a difference between the two relations: "Unlike supports, the challenges property is not transitive. But we want it to propagate across the network of relations." [OWL Vocabulary and RDF Examples, A.2.1.5]

### Who makes each statement and when; signed or attributed?

- Two attributions are kept apart, one for the original claim and one for the formalisation: "Both the micropublication itself, and the argumentation it formalizes, have Attribution." [Representing arguments]
- A micropublication is listed as consisting of, among other parts, "the Micropublication’s Attribution, i.e. of this formalization of the argument’s content" and "the Claim’s Attribution (to the original author)". [Class, Predicate and Rule Definitions, A.1.1.3]
- The claim's attribution is to the work it appears in: "the Claim Attribution for C1, represents the attribution of the article in which the text of C1 appears, not the article cited in support of C1." [Figure 7 caption]
- Time is recorded on the attribution: "*atTime: domain Attribution; range: dateTime" [Class, Predicate and Rule Definitions, A.1.1.1] In the RDF example the claim's attribution carries `mp:atTime "2010-01-01T00:00:00Z"` and the micropublication's attribution carries `mp:atTime "2013-08-01T00:00:00Z"`, with different agents. [OWL Vocabulary and RDF Examples, A.2.2]
- Roles: "attributionAsAuthor, attributionAsCurator, attributionAsEditor, attributionAsPublisher." [Class, Predicate and Rule Definitions, A.1.1.1]
- Responsibility is split by asserts/quotes: "A Micropublication asserts Representations for which its publishing authority takes direct responsibility." "A Micropublication quotes Representations that it borrows, but for which its publishing authority takes indirect responsibility" [Class, Predicate and Rule Definitions, A.1.2]
- "A Representation may be assertedBy only one Micropublication. It may be quotedBy many" [OWL Vocabulary and RDF Examples, A.2.1.2]
- Third parties may state relations between other people's claims, each as its own attributed micropublication: "annotations of inconsistency between micropublications, are themselves micropublications. This allows consistency/inconsistency relations to be asserted – and selectively consumed - at any point in the ecosystem." [Example 8]
- "each view can be accorded its own attribution and authorship status, which can be selected for upon retrieval." [Example 8]
- The case where the criticising author did not name the target is handled by a third party: "This would only be a good representation of Bryant et al., however, if the specific challenge to Spilman’s paper was actually made in Bryant’s text. In this case, it is not." [Example 8, Case 1]
- Figure 18 (image viewed) shows MP12 with `hasAttribution` to A_MP12, labelled "K.B. Curator", arguing C12, with `challenges` drawn between MP3:S3 and MP11:C11 inside MP12's SupportGraph.
- Cryptographic signing: not addressed. The words "signature", "signed" and "cryptograph…" do not occur in the article or the three additional files. Statements are attributed, not signed.

### "Examined and found NOT affected / not dependent, for a stated reason"

- Not addressed. Terms searched in the article and additional files: "not affected", "unaffected", "independen", "depend", "negat", "refut", "consisten". No class or predicate records a negative finding of dependence.
- The nearest passages:
  - The neutral relation: "A Representation discusses another when it comments neutrally upon it." [Class, Predicate and Rule Definitions, A.1.2]
  - Consistency is mentioned as assertable alongside inconsistency, without a predicate for it: "This allows consistency/inconsistency relations to be asserted" [Example 8]
  - The authors make such a judgement in prose, not in the model: "Spilman et al.’s principal Claim is still technically valid regardless of whether this is true or not, because the paper wisely restricts it to an assertion about the PDAPP mice only." [Example 8]

### Anchoring to a place in a document or in audio/video

- Anchoring is delegated to an annotation ontology: "We use an annotation ontology such as AO [85,86] or OAM [92] to associate micropublication class instances with specific content segments in Web documents, and to record the annotation attribution." [Use case analysis, 9]
- "We contextualize micropublications using an OWL ontology of annotations, which is orthogonal to the domain ontologies, and to the model of micropublications." [Example 9]
- Figure 19 (image viewed) shows an `oa:Annotation` A1 with `oa:hasBody` pointing to Claim C3 and `oa:hasTarget` pointing to T1, typed `oa:SpecificResource`; T1 has `oa:hasSource` (a DOI) and `oa:hasSelector` (Sel 1), with a highlighted sentence in the full text. The figure does not say what kind of selector Sel 1 is. The word "selector" does not occur in the article text.
- Stand-off annotations are meant to survive a change of document format: "annotation created on HTML target documents can be exported as RDF, and referenced independently by a PDF viewer (Utopia) [118,119], which successfully mashed it up again into the correct text positions" [Example 9]
- Media other than text, as content: Data is "in the form of tables, images, etc." [Representing arguments]; "D1 is a composite image of graphs produced from the primary data." [Figure 8 caption]; Representation examples include "a photograph, an audio or video recording" [Class, Predicate and Rule Definitions, A.1.1.1].
- In the tool, images are annotatable objects: "Data, in the form of images in the article, also already parsed out as computable and annotatable objects" [Discussion, "Implementation in software"]
- Anchoring to a time span in audio or video, or to a region of an image: not addressed (terms searched: "video", "audio", "image", "selector", "segment", "time").

### What the paper actually demonstrates

- Worked examples only, from one paper and its neighbours: "These examples begin with the use case of a single referenced statement and proceed to more complex cases. The models in these case studies constitute a set of design patterns." [Results, "Case studies and design patterns"]
- One larger hand-built network: "an example of citation distortion based on a section of Greenberg’s supplemental data, represented as a micropublication citation network drawn from eight publications" [Discussion, "Supporting reproducibility in research"]
- A software implementation exists: "We have now also implemented a Micropublications-based annotation functionality as a plugin to Domeo version 2." [Implementation in software]
- No evaluation is reported; it is deferred: "an evaluation of the model in this context will be presented in a forthcoming article." [Conclusions]
- No user study, annotator-agreement figure or corpus size is reported (terms searched: "agreement", "inter-annotator", "user study", "evaluat").

### Limits the authors themselves state

- Adoption: "To be most useful, it requires reasonably widespread adoption." [Implementation in software]
- Document-level citation as a stopgap: "While a citation of an entire article may be acceptable as a temporary measure, reflecting pragmatic boundaries, ultimately we wish to have the full claim network at hand." [Representing arguments]
- Similarity is a judgement: "Your “similarity” may not be my “similarity”, depending upon both the particular application (think of this as a kind of “manufacturing tolerance”), or in some cases, professional judgement." [Example 5]
- References may not resolve: "We do not assume a cited reference is necessarily valid – it is a representation which may or may not resolve to a real document." [Example 1]
- Reagent citation: "It is true that reagent citation is a more complex problem than simply providing and implementing this model can resolve." [Supporting reproducibility in research]
- Publishing annotations openly: "This will not always be desirable due to privacy concerns for certain kinds of annotations and comments, and/or licensing issues." [Conclusions]
- Past formalisation efforts: "authors have little incentive to formalize their claims, only to publish them [36,37], and tooling support is poor for those that have that desire." [Background, "The importance of natural language"]

---

## 2. Kuhn, Taelman, Emonet, Antonatos, Soiland-Reyes, Dumontier (2021), "Semantic micro-contributions with decentralized nanopublication services", PeerJ Computer Science (PMC7959648)

### Text obtained

- `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7959648&rettype=xml` (PubMed Central full-text XML). The whole article text was read in full, including code listings.
- Figures 1–4 are images and were not viewed. Tables 1 and 2 are images in the XML with a flattened text alternative; the numbers were read only in that run-together form. The Zenodo supplements (SPARQL templates, questionnaire) were not fetched.

### Entities the model represents

- Nanopublication with three parts: "small independent pieces of Linked Data that encapsulate atomic statements in the form of a few RDF triples (this part is called the assertion graph) together with formal provenance information (the provenance graph…" [Background]
- "…and metadata (the publication info graph, e.g., by whom and when was the nanopublication created)." [Background]
- Scope of what a nanopublication may say: "to use them also to express bibliographic and other meta-level information, statements about other nanopublications, vocabulary definitions, and generally any kind of small and coherent snippet of Linked Data" [Background]
- Trusty URI: "cryptographic hash values can be calculated on their content and included in their identifiers in the form of trusty URIs" [Background]
- Introduction nanopublication (identity and key): "a signed nanopublication declaring the link between the personal identifier (such as an ORCID identifier) and the public key in its assertion graph" [Approach, "Identities and updates"]
- Retraction nanopublication, template nanopublication, index nanopublication: "index nanopublications, which allow for assigning nanopublications to versions of larger datasets" [Background]; "Templates are published as nanopublications as well" [Nanobench client and templates]
- Digital signature in the publication info graph (see below).

### Relations between entities, with exact names

- Between nanopublications: `npx:supersedes`, `npx:retracts`. Structure: `np:hasAssertion` (and, in the guidelines, `np:hasProvenance`, `np:hasPublicationInfo`). Identity: `npx:declaredBy`, `npx:hasAlgorithm`, `npx:hasPublicKey`, `npx:hasSignature`. Provenance: `prov:wasAttributedTo`. Template link: `wasCreatedFromTemplate`. Service-side administrative triples: `npa:hasHeadGraph`, `npa:hasValidSignatureForPublicKey`, `npa:refersToNanopub`. Example domain predicates: `foaf:knows`, `pc:hasRead`. [Identities and updates; Nanopublication services; Nanobench client and templates; Performance evaluation design]
- "new versions of a nanopublication can be declared with the npx:supersedes property in the publication info graph of the nanopublication containing the update" [Identities and updates]
- "the npx:retracts property can be used in the assertion graph of a separate retraction nanopublication" [Identities and updates]
- Any link from one nanopublication to another is recorded generically by the services: "In the npa:networkGraph, all instances of linking to another nanopublication with the linking nanopublication URI in subject position are added (e.g., with npx:supersedes)." [Nanopublication services]
- "In the cases where another nanopublication is linked but not with the pattern of the linking nanopublication in subject position (e.g., as with npx:retracts), npa:refersToNanopub is used as predicate to link the two nanopublications." [Nanopublication services]
- Same work versus across works: each nanopublication is a separate published unit, so `npx:supersedes`, `npx:retracts` and backlinks all cross units. The paper defines no relation between two statements inside one assertion graph.

### Does it distinguish (a) repeating, (b) depending, (c) discussing/criticising, (d) shared topic?

- Not addressed. Terms searched: "support", "challeng", "depend", "repeat", "cite", "comment", "topic", "derive". The paper defines no vocabulary for relations between claims.
- What it offers is undifferentiated backlinks: "get_backlinks returns all identifiers of nanopublications that directly point to a given nanopublication; get_deep_backlinks does the same thing but includes deep links through chains of nanopublications linking to the given one" [Nanopublication services]
- Comment exists only as one of the templates: "templates for free-text commenting on a URL, expressing a foaf:knows relation to another person, declaring that the user has read a given paper, expressing a gene–disease association, retracting a nanopublication" [Nanobench client and templates]
- Argumentation is named as future possibility only: "from Linked Data publications of the latest scientific findings, to formally organized argumentation and automated real-time aggregations." [Discussion and conclusion]

### Retraction, withdrawal, revision

- Why a mechanism is needed: "Immutability is a desirable property to ensure stable and reliable linking, but for practical purposes it has to come with a mechanism to declare updates and mark obsolete entries." [Identities and updates]
- Supersession is a statement in the new nanopublication's publication info graph (`this: npx:supersedes <old>`). Retraction is a separate nanopublication whose assertion is `<person> npx:retracts <old>`: "In order to declare a nanopublication obsolete without an update, the npx:retracts property can be used in the assertion graph of a separate retraction nanopublication" [Identities and updates]
- Who may retract or supersede: "Of course, updated versions and retractions should only be considered valid if authorized by the author of the original nanopublication." [Identities and updates]
- How that is checked in this work: "For the scope of this work, we only consider them valid if the retraction or update is signed with the same key pair, but more flexible solutions are possible in the future." [Identities and updates]
- The original is not altered or removed (it is immutable); status is derived at query time. Latest version: "get_latest_version returns the latest version of a given nanopublication signed by the same public key by following npx:supersedes backlinks" [Nanopublication services]
- What happens to other nanopublications that referred to a retracted one: not addressed. Nothing is propagated to them. The paper shows only that a consumer's query must itself exclude retracted or superseded items. The quick query "does not check … that neither of the nanopublications is superseded or retracted." [Performance evaluation design; middle of sentence omitted]
- The thorough query (16) tests only whether the nanopublication itself has a validly signed retraction: the listed fragment is "necessary to check that the second nanopublication ?np2 with public key ?pubkey2 was not retracted" [Performance evaluation design]
- The burden is acknowledged: "The inconvenience of writing such rather complicated queries can be addressed by future versions of the services, which could include predefined options to restrict the query to the assertion graphs and to up-to-date content." [Performance evaluation design]
- Reading note: what changes is a status computed by the reader's query (retracted / superseded / current). The paper describes no propagation of truth, of status, or of a duty to review to nanopublications that linked to the retracted one; `get_backlinks` would let a tool find them.

### Who makes each statement and when; signed or attributed?

- Creator claims alone are not trusted: "because anybody can publish anything they want through the existing open nanopublication network, there is no guarantee that this creator link is accurate." [Identities and updates]
- Signature: "the digital signature that is calculated with the respective private key on the entire nanopublication, excluding only the npx:hasSignature triple and the hash code of the trusty URI." [Identities and updates]
- "This makes the nanopublication including its signature verifiable and immutable." [Identities and updates]
- Binding the key to a person: "users can add the link of their introduction nanopublication to their ORCID profile under “Websites & Social Links”, which proves that they have control of that account." [Identities and updates]
- Time and creator: "In the publication info graph, Nanobench adds a timestamp, specifies the user as the creator of the nanopublication, and adds a wasCreatedFromTemplate link that points to the underlying template nanopublication." [Nanobench client and templates]
- Provenance of the assertion: "For the provenance graph, only a simple prov:wasAttributedTo link to the user’s identifier is currently added" [Nanobench client and templates]
- A retraction is made later, by the holder of the original key, and names the retractor in its assertion (`orcid:… npx:retracts <…>`). A third party can publish such a statement, but it is not treated as valid under the same-key rule quoted above.

### "Examined and found NOT affected / not dependent, for a stated reason"

- Not addressed. Terms searched: "affect", "depend", "independen", "review", "check". "Check" occurs only for signature and query checks.

### Anchoring to a place in a document or in audio/video

- Not addressed. Terms searched: "selector", "annotat", "video", "audio", "image", "fragment" ("fragment" occurs only in Triple/Quad Pattern Fragments and SPARQL fragments). Things are referred to by whole URI, for example the template for "free-text commenting on a URL". [Nanobench client and templates]

### What the paper actually demonstrates

- Scale of the existing network: "at the time of writing consists of eleven severs in five countries and storing more than 10 million nanopublications" [Nanopublication services]
- Performance test of the query services: "We ran the Dockerized evaluation process described above at five places in four different countries. Each of them ran all of the compatible queries on each of the six existing service instance for both of the two kinds." [Performance evaluation results]
- "With grlc, 96% of the calls succeeded and only 4% resulted in an error (mostly due to downtime of one particular service). With LDF, 73% fully succeeded, 21% reached the timeout, and 6% gave an error." [Performance evaluation results]
- Usability study: "Overall, 42 users registered in the decentralized system by publishing an introduction nanopublication." "Collectively, they published 81 nanopublications, not counting their introduction nanopublications, via the use of seven distinct templates." [Usability evaluation results]
- "we arrived at a set of 29 users to whom we sent the anonymous usability questionnaire … we received responses from all of them." [Usability evaluation results; middle omitted]
- "Overall, our system achieved a SUS score of 77.76, which is clearly above the average score reported in the literature (70.14)" [Usability evaluation results]
- Retraction and supersession were not themselves evaluated beyond being exercised in queries (13) and (16). One participant comment touches it: "the fact that the confirmation checkbox did not mention the possibility of retraction." [Usability evaluation results]

### Limits the authors themselves state

- Key loss or change breaks the same-key rule: "This will also require modifications in how we deal with retracted and superseded nanopublications, as they might then be signed with a different key." [Discussion and conclusion]
- "Another issue that needs to be taken care of in future work is identity management when private keys are compromised, lost, or simply replaced as a measure of precaution." [Discussion and conclusion]
- Services may misreport: "there is no guarantee that all services are well-behaved and return complete and correct results." [Discussion and conclusion]
- Central identifiers: "our otherwise decentralized approach currently uses centralized ORCID identifiers." [Discussion and conclusion]
- Timing figures: "(but they can be a bit misleading as they ignore the fact that the LDF services repeatedly hit the time limit of 60 s)" [Performance evaluation results]
- Scale: "further measures will be needed in the future if the number of nanopublications keeps growing to new orders of magnitude." [Nanopublication services]
- Templates cover the assertion only: "(we are working on extending the coverage of templates to the provenance and publication info graphs)" [Nanobench client and templates]

---

## 3. Groth, Gibson, Velterop, "The Anatomy of a Nano-publication" (draft copy)

### Text obtained

- The published version (Information Services & Use 30 (2010) 51–56, DOI 10.3233/ISU-2010-0613) was NOT obtained: the publisher's pages returned HTTP 403, and no repository copy was found through the OpenAlex, Unpaywall or Semantic Scholar records. The Internet Archive was offline.
- What was read, in full, is a four-page PDF titled "The Anatomy of a Nano-publication" by the same three authors, fetched from `https://www.w3.org/wiki/images/c/c0/HCLSIG$$SWANSIOC$$Actions$$RhetoricalStructure$$meetings$$20100215$cwa-anatomy-nanopub-v3.pdf`. The file name marks it "v3" for a meeting dated 2010-02-15; it has placeholder text ("Keywords are your own designated keywords.") and so is a draft. Everything below describes this draft only and may differ from the published article. The model figure was not legible in the text extraction.

### Entities the model represents

- "Concept - a concept is the smallest, unambiguous unit of thought. A concept is uniquely identifiable." [2. Core Model]
- "Triple – is a tuple of three concepts (subject, predicate, object)"; "Statement – A triple that is uniquely identifiable."; "Annotation – A triple such that the subject of the triple is a statement." [2. Core Model]
- "Nanopublication – A set of annotations that refer to the same statement and contains a minimum set of (community) agreed upon annotations." [2. Core Model]
- "S-Evidence – all the nanopublications that refer the same statement." [2. Core Model]
- Serialisation: "the simplest nano-publication has two Named Graphs, one with a statement and another containing the annotations on that statement." [3. A Realization as Named Graphs]

### Relations between entities, with exact names

- Annotation predicates taken from SWAN: "importedFromSource (identifies where the research statement was extracted from), importedBy (identifies what entity is responsible for importing a statement), authoredBy (identifies the author of a research statement)." [4. Annotations]
- The example also uses `swan:createdOn`, `ann:assertedBy`, `ann:isApprovedBy`, `ann:isAssertedBy`. [Figure 2 and adjoining listing]
- Relations between statements are deliberately left out: "While SWAN enables one to describe complex associations between research statements to build a larger model of scientific discourse, we propose not to use the capabilities for nano-publications to decrease the overhead on aggregators." [4. Annotations]
- All relations are from annotations to one statement, or about the nanopublication as a whole; none links two claims, in the same work or across works.

### Does it distinguish (a) repeating, (b) depending, (c) discussing/criticising, (d) shared topic?

- (a) Repetition is the starting observation and is handled by grouping: "On its own, this statement exists many times over in published literature." [1. Introduction] "There may be more than one nano-publication about the same statement." [5. Attribution, Review, Citation] The group is S-Evidence (quoted above).
- "A key role for aggregators will be to find, filter, and combine all the evidence for a statement from a variety of nano-publications to ascertain the veracity of a statement." [7. Aggregation and the Concept Wiki]
- (b), (c), (d): not addressed (terms searched: "depend", "support", "challeng", "discuss", "topic", "cite"). "Cite" appears only as a wish: "to provide a way for people to vote for or cite a nano-publication." [5. Attribution, Review, Citation]

### Retraction, withdrawal, revision

- Not addressed. Terms searched: "retract", "withdraw", "revis", "supersed", "obsolete", "version". "Version" occurs only in "the provenance, annotation and versioning SWAN ontology" [4. Annotations] and "a condensed version of the annotations".

### Who makes each statement and when; signed or attributed?

- Author, importer and date are annotations on the statement; a separate party may assert the nanopublication: "Bob Smith authored the statement. It was imported by a text extractor and was created in September 2009. The nano-publication was asserted by Some Organization." [6. Example]
- "This ontology provides as assertedBy relationship, which relates a particular NamedGraph to an entity (i.e. an authority)." [5. Attribution, Review, Citation]
- Signatures are mentioned as a capability, not shown: "this ontology provides the capability to express digital signatures on each of the graphs. This signature capability may be important in verifying claims." [5. Attribution, Review, Citation]
- Trust is left to the reader: "users (software or human agents) of a nano-publication may decide which accounts they trust and which they don’t based on any number of heuristics." [5. Attribution, Review, Citation]
- Review by a later party is foreseen: "to claim attribution on it, allow a reviewer to approve it, or to provide a way for people to vote for or cite a nano-publication." [5. Attribution, Review, Citation]

### "Examined and found NOT affected / not dependent, for a stated reason"

- Not addressed (terms searched: "affect", "depend", "review", "approve"). Only approval is mentioned.

### Anchoring to a place in a document or in audio/video

- Only the source as a whole: `importedFromSource` "(identifies where the research statement was extracted from)". [4. Annotations] Selectors, positions within a document, and media other than text: not addressed (terms searched: "selector", "video", "audio", "image").

### What the paper actually demonstrates

- One small example, no evaluation: "To illustrate our model, Figure 2 provides is a small example nano-publication about the statement that malaria is transmitted by mosquitoes." [6. Example]
- Its stated purpose is partly to open discussion: "perhaps more important role, is to act as an impetus for discussion between the Web community, the Health Care and Life Science community and the Concept Web Alliance" [1. Introduction]

### Limits the authors themselves state

- "Here, we have proposed an initial nano-publication model" [8. Conclusion]
- Aggregation depends on shared identifiers that the model does not require: "However, in the model there is no requirement to use the same identifiers." [7. Aggregation and the Concept Wiki]
- "We are currently investigating approaches to implement this mapping." [7. Aggregation and the Concept Wiki]
- Attribution gap in the borrowed ontology: "It does not yet provide a good mechanism to for claiming the contents of a nano-publication." [5. Attribution, Review, Citation]

---

## 4. nanopub.net: guidelines and handbook pages on versions, retractions and trust

### Text obtained

- `https://nanopub.net/guidelines/working_draft/` ("Nanopublication Guidelines"), read in full.
- `https://nanopub.net/docs/handbook/nanopublication-versions-and-retractions/` (page footer: "Last updated on Sep 10, 2026"), read in full.
- `https://nanopub.net/docs/handbook/trust-and-approval/` (page footer: "Last updated on Nov 18, 2026"), read in full.
- `https://nanopub.net/docs/` and `https://nanopub.net/docs/examples/`: only the passages containing "retract" or "supersed" were read.
- These are web pages current on 22 Nov 2026, not a dated publication; they describe present practice, which is later than and in places differs from Kuhn et al. 2021. The `npx` vocabulary at `http://purl.org/nanopub/x/` was not obtained (HTTP 400).

### Entities the model represents

- "A nanopublication consists of an assertion, the provenance of the assertion (simply called "provenance"), and the provenance of the whole nanopublication (called "publication info")." [Guidelines, Introduction]
- Content may include contested or negative material: "Nanopublications may be used to expose quantitative and qualitative data, as well as hypotheses, claims, negative results, and opinions that usually go unpublished." [Guidelines, Introduction]
- Handbook entities: new version, retraction, derivation, override, fork, introduction, approval, space, key, trust state. [Handbook pages, headings]

### Relations between entities, with exact names

- Structure: `np:hasAssertion`, `np:hasProvenance`, `np:hasPublicationInfo`; examples use `prov:wasDerivedFrom`, `prov:wasAttributedTo`, `dct:creator`, `dct:created`. [Guidelines, Basic Elements]
- Between nanopublications: `npx:supersedes`, `npx:retracts`, `prov:wasDerivedFrom`, `npx:introduces`, `npx:approvesOf`. [Handbook, versions and retractions; trust and approval]
- "A new version is a complete nanopublication of its own that names the one it replaces in its publication info with npx:supersedes." [Handbook, "New versions"]
- Derivation: "The new nanopublication records prov:wasDerivedFrom pointing to the old one, mints fresh identifiers for what it introduces, and leaves the old nanopublication as it is." [Handbook, "Deriving: a new thing based on an old one"]
- All of these cross publication units. The guidelines page defines none of them: the strings "retract" and "supersed" do not occur on the guidelines page.

### Does it distinguish (a) repeating, (b) depending, (c) discussing/criticising, (d) shared topic?

- Not addressed as claim relations (pages read in full; terms searched: "support", "challeng", "depend", "cite", "topic", "disagree"). The handbook distinguishes ways of acting on another nanopublication, not ways of relating claims: supersede (same author replaces), derive ("a variant of a definition, an adaptation of a template, a claim narrowed to another case" [Handbook, "Deriving"]), and override ("an in-place revision of the same thing by a different person" [Handbook, "Overriding"]).

### Retraction, withdrawal, revision

- Nothing is deleted or edited: "correcting a mistake, updating a definition, or withdrawing a claim is done by publishing another nanopublication that refers to the first one. The original stays on the network, but every tool learns to treat it as outdated." [Handbook, "Why there are versions"]
- Effect of retraction: "The retracted one remains on the network and can still be opened, but it disappears from listings and search results, and anything it introduced no longer counts." [Handbook, "Retractions"]
- When to use which: "Retracting is the right move for something published by mistake or found to be wrong with nothing to put in its place." [Handbook, "Retractions"]
- Who may do it: "a new version or a retraction is honoured only if it is signed with the same key as the nanopublication it refers to. Otherwise it is stored like any other nanopublication but has no effect on the original." [Handbook, "Only the same key counts"]
- "And you cannot revise someone else's nanopublication this way, however wrong it is" [Handbook, "Only the same key counts"]
- "A trusted person still cannot retract another trusted person's nanopublication." [Handbook, trust and approval, "What trust does not decide"]
- Lost keys: "A nanopublication signed with a key that is lost can no longer be superseded or retracted by that route." [Handbook, "Only the same key counts"]
- Links to an old version: "Any address in the chain can be resolved to the current version, so a link to an old version keeps working and leads to the latest state." [Handbook, "New versions"]
- Concurrent revisions: "two nanopublications both supersede the same original, and tools cannot tell which is current." [Handbook, "Forks"]
- Community exception to the same-key rule: "the current version is the newest one published by a member of that space, whatever key signed it." [Handbook, "How the current version is found"]
- What happens to other nanopublications that referred to a retracted one: not addressed beyond the clause "anything it introduced no longer counts" and this remark: "a superseded or retracted nanopublication is hidden from everyday use, but it remains available to anyone who cites it" [Handbook, "Good practice"]
- A consequence of not retracting is stated: "Retract promptly when something is wrong and there is no replacement, since the retracted nanopublication is otherwise taken at face value." [Handbook, "Good practice"]
- Reading note: what is changed is how tools display and count the retracted item (hidden, outdated). The pages describe no flag, notice or review duty placed on nanopublications that cite or derive from it.

### Who makes each statement and when; signed or attributed?

- The publication info "SHOULD contain attribution and timestamp." [Guidelines, Basic Elements]
- Signature proves key, not person: "A signature proves that a nanopublication was made with a particular key, but not whose key that is." [Handbook, trust and approval, "Why the network needs trust"]
- Identity is vouched for by others: "An approval is itself a nanopublication: the approver states, with npx:approvesOf, the address of the introduction they vouch for." [Handbook, trust and approval, "Seeds and approvals"]
- Trust is not about correctness: "Trust is about identity, not about content. Whether a nanopublication is correct, useful or appropriate is not something the network judges" [Handbook, trust and approval, "What trust does not decide"]
- Change notes on new versions: "Add a short change note when a new version is more than a typo fix; the form offers a field for it." [Handbook, "Good practice"]

### "Examined and found NOT affected / not dependent, for a stated reason"

- Not addressed (pages read in full; terms searched: "affect", "depend", "review", "examin"). "Examined" occurs once, about keys: "A key that the round has examined and found no path for is marked as skipped." [Handbook, trust and approval, "Pending and skipped"]

### Anchoring to a place in a document or in audio/video

- Not addressed on the pages read (terms searched: "selector", "annotat", "video", "audio", "image").

### What the pages demonstrate

- They are documentation; no evaluation is reported. The handbook states of itself: "This page is a copy of the topic Nanopublication versions and retractions of the Nanopublication Docs. Each paragraph is a nanopublication." [Handbook, page footer]

### Limits stated

- Lost keys and forks (quoted above).
- Override is by convention, not enforced: "Whether an override takes effect is not decided by the key but by convention on the page where the thing appears" [Handbook, "Overriding: revising someone else's work"]
- Delay in trust: "a newly approved person or bot stays pending for a few minutes, sometimes longer, however quickly the approval was published." [Handbook, trust and approval, "Rounds"]

---

## Not read / uncertain

- Groth, Gibson, Velterop (2010), published version in Information Services & Use 30:51–56: not obtained (publisher HTTP 403; Internet Archive offline; no repository copy located). Section 3 rests on a four-page "v3" draft from the W3C wiki and may not match the published text in wording, section numbering or content.
- Micropublications figures: 19 of the 21 figures were not viewed as images (captions only). Figures 18 and 19 were viewed. Statements about what a figure shows are limited to those two and to captions.
- Micropublications OWL file at `http://purl.org/mp/`: not obtained (HTTP 400). Predicate definitions are taken from the article and the additional files, not from the ontology file.
- "OWL Vocabulary and RDF Examples" announces a "Section 2.5" on interfacing micropublications and nanopublications "using the mp:supports and mp:argues relations (Figure 20)". No such section is present in the PDF as fetched (it ends after A.2.4 and the references). The article's promised "notes on an interface to nanopublications" were therefore not found in detail.
- The article and its additional files disagree on which file is "1" and which "2"; they are cited here by title.
- The micropublications additional file "Class, Predicate and Rule Definitions" contains evident slips in the printed text (for example the definition of `supports` reads in the reverse direction to the examples, and `hasSupportGraphElement` is given twice where the second should presumably be `hasChallengeGraphElement`). These are quoted or reported as printed, not corrected.
- Kuhn et al. 2021: Figures 1–4 not viewed; Tables 1 and 2 read only as flattened text; Zenodo supplements (full SPARQL templates, including the `get_latest_version` query, and the questionnaire) not fetched. How the services treat a retraction of a retraction, or a superseded nanopublication that is later retracted, was not found in the article text.
- nanopub.net: only the guidelines page and two handbook pages were read in full. Other handbook pages (for example "protected nanopublication", "space", "nanopublication index") and the `npx` vocabulary (`http://purl.org/nanopub/x/`, HTTP 400) were not read. The site's `/docs/guidelines` page was fetched but only term-searched, not read; the working-draft guidelines page was read instead.
- "Not addressed" findings rest on reading plus literal term searches of extracted text; a concept expressed in words other than the listed search terms and outside the passages read closely could have been missed in the two short pages that were only term-searched (`/docs/`, `/docs/examples/`).
- One request to the Unpaywall API carried a placeholder address (`research@example.org`) because the API requires an email parameter; no personal data was sent.
