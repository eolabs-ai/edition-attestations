# Keystone framework, citation of retracted papers, and Crossmark: reading notes

Reading notes compiled by an AI model on 22 Nov 2026 from the fetched texts; not checked by a person.

Conventions. Every quotation is verbatim from the text fetched in this session and is followed by a locator. "Not addressed" means the fetched text was searched for the topic and nothing was found. Square-bracketed numbers inside quotations are the source's own reference numbers. All requests were made with the User-Agent `eostrata-research/0.1`.

Contents

1. Fu & Schneider (2020), the keystone framework (read in full)
2. Follow-up work from the same group
   - 2a. Fu, Schneider & Blake (2021), finding keystone citations automatically (read in full)
   - 2b. Addepalli, Subin & Schneider (2022), testing the keystone framework on Wakefield citations (abstract only; full text not obtained)
   - 2c. Hsiao & Schneider (2021), continued use of retracted papers (read in part)
   - 2d. Schneider, Ye et al. (2020), the Matsuyama case study (read in part)
   - 2e. Schneider, Woods, Proescholdt & the RISRS Team (2022), RISRS recommendations (read in part)
3. Crossref documentation on Crossmark and registering updates (four pages read in full)
4. Not read / uncertain

---

## 1. Fu & Schneider (2020), "Towards Knowledge Maintenance in Scientific Digital Libraries with the Keystone Framework"

### Text obtained

- URL fetched: `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8300994&rettype=xml` (the PubMed Central XML of PMC8300994, an NIH author manuscript; DOI 10.1145/3383583.3398514). The HTML page `https://pmc.ncbi.nlm.nih.gov/articles/PMC8300994/` was also fetched.
- Read in full: abstract, sections 1 to 7, footnotes, Tables 1 to 4, figure captions, reference list. The six figures are images; only their captions were read, not the diagrams themselves.

### Definitions of key terms

- Keystone statement: "We define a keystone statement as any statement whose unreliability threatens the argument for a main finding of a paper." (§3.2)
- Keystone citation context: "We focus on keystone citation contexts, which we define as citation contexts supporting keystone statements." (§3.2)
- Citation context: "A citation context consists of some text (generally a sentence but also potentially a clause or multiple contiguous sentences) along with a reference to one or more cited items" (§2.2)
- The model of a paper that the definitions rest on: "a scientific research paper puts forward at least one main finding, along with a logical argument, giving reasons and evidence to support the main finding." (§3.2)
- Origin of the name: "The term ‘keystone’ is inspired by masonry, where damage to the keystone can threaten the arch it supports." (§3)
- Singleton and cluster: "A singleton citation context cites one item, e.g. ‘[2]’" and "A cluster citation context cites multiple items" (§3.2)
- Main-findings support: "Main-findings support, if the citation context closely relates to a main finding of the cited item." (§3.2)
- Pass-through support: "Pass-through support, if support can be found within the cited item but only in an unsupported statement or a statement referencing one or more other work(s)." (§3.2)
- No clear support: "No clear support, if the citation context does not clearly relate to the cited item, either its main findings, or other statements it makes." (§3.2)

### Categories of relationship between citing work and unreliable work

- The basic division is between citations used in the argument and those not used. "Of course, merely citing a retracted paper does not necessarily invalidate the citing paper, because not all citations are used in the logical argument." (§1.1)
- Examples given of citations outside the argument: "it is customary to cite a paper when critiquing it [42], and sometimes a foundational paper is cited as an ‘homage to pioneers’ [20] without the intention that it support the logical argument." (§1.1)
- Motivation for a study is excluded: "Keystone citations are only found in the logical argument supporting the main findings, which does not include the rationale for conducting a study." (§3.3)
- Three named types of keystone citation are tabulated: "Main-finding keystone citation", "Main-finding keystone citation cluster" and "Pass-through keystone citation" (Table 1, column "Corresponding cited article"). The table's three properties are "Removing the citation context would weaken the argument supporting a main finding", "Only one paper is cited." and "The main findings of the cited paper(s) provide evidence to support the argument." (Table 1)
- The table covers only what was seen: "Table 1 summarizes the three types of keystone citation contexts observed in our case studies." (§3.2)
- Why the count of cited items matters: "removal of a unique item can be considered more risky to the argument than removal of one of several redundant items" (§3.2)
- The term "non-keystone" appears as the alternative in the screening questions: "What type of citation context is it (i.e., keystone or non-keystone, if keystone, which type)? Why?" (Table 4, question 4)
- For systematic reviews the paper uses the notion of a linked argument: "In a linked argument, all evidence must be combined together to support a conclusion. Thus, if any one of the synthesized studies is retracted, the overall conclusions need to be reexamined." (§3.1) It adds that "a systematic review may also cite but not synthesize a paper, whose retraction does not threaten the synthesized conclusion." (§3.1)
- The authors say their category does not match earlier citation-function schemes exactly: "None correspond precisely with keystone citations." (§3.3)

### Procedure for deciding

- Who decides: third-party analysts, not the authors of the citing papers. "Both case studies rely on the domain expertise of the first author, a PhD-level chemist." (§3.4)
- When: after the fact, once a problem in the cited work is known. "In the wake of a retraction or an erratum, hundreds or thousands of citing papers may need to be screened." (§6.2)
- Two procedures are described, and the paper says so: "Our two case studies used different procedures in applying the keystone framework, depending on the task at hand." (§6.4)
- Procedure of case study 1 (start from the unreliable source). Step one: "first we developed an argument graph to illustrate the role that the Willoughby-Hoye protocol (WH protocol) could play in formulating an argument within a research article" (§4.1). Step two: "We then devised a list of questions to help us determine the impact of the code glitch on the citing papers." (§4.1). Step three: "The first author manually analyzed the ten articles and recorded the answer to each of the questions shown in Table 2." (§4.1)
- The four questions of case study 1 (Table 2): "Does the citing paper use the WH protocol to calculate NMR chemical shifts?"; "What NMR chemical shifts were calculated using the protocol?"; "What does the theoretical NMR chemical shifts support?"; "Will a main finding be threatened if the numerical values of the chemical shifts are unreliable? Why?"
- Procedure of case study 2 (start from the citing paper's argument). "Our analysis was guided by argument diagrams we previously developed [34, 35], which delineated the reasoning of the four major findings made by the article." (§5.1) Then: "One author manually screened each citation in the body of the text (omitting “Experimental Procedures” ...) and recorded the answers to each of the questions shown in Table 4." (§5.1)
- The four questions of case study 2 (Table 4): "What does the citation context support?"; "Does the citation context support one or more components of the argument diagrams?"; "What is the function of the citation context?"; and the keystone or non-keystone question quoted above.
- Materials: the full text of the citing papers, the citation contexts, an argument diagram, and a question checklist. In case study 1 the cited item's own bibliography was also consulted, since support was found to be "provided not directly by the WH protocol but rather by its bibliography (WH protocol’s Ref 19)" (§4.2).
- Proposed staffing for larger use (a proposal, not something carried out in the paper): "We envision this task being performed by a team comprising of one domain expert and several non-experts." (§6.2) "The domain expert develops a generalized argument model showing the roles that a particular piece of unreliable knowledge can play" (§6.2), and "With such a list, non-experts can quickly and consistently identify which articles are most likely to be impacted and to set up alerts for the authors." (§6.2)

### Is there a category or record for "examined and found not dependent, with a reason"?

- In the results of case study 1 there is such a group, with reasons. "We conclude that, contrary to the speculation in Organic Letters [5], six of the ten articles are not be affected by the code glitch. The reasons, shown with examples in Table 3, are as follows." (§4.2)
- Table 3 has two groups, "Unaffected by the code glitch" and "Potentially affected by the code glitch", and a "Function" column giving the reason for each sub-group: "Support linear regression", "Support conformational analysis", "Successful example", "Support NMR chemical shift calculations". (Table 3)
- An example of a stated reason: two articles "cited the WH protocol for adopting conformation analysis, which is up-stream in the protocol from the problematic Python script D, thus not impacted by the code glitch." (§4.2)
- The screening questions ask for a reason in both case studies: "Why?" ends question 4 of Table 2 and question 4 of Table 4.
- The authors state the value of the negative result: "identifying that the problem from the cited paper did not transfer to the other 6/10 of the papers examined helps both authors and readers." (§4.3)
- A published statement of that kind is envisaged for flagged papers: "reliability flags should remain on the papers until their conclusions are checked and either verification or correction statements can be published." (§4.3)
- Not addressed: a defined metadata field, record format or standing label for "examined, not dependent". The paper reports the negative findings in prose and in Table 3; it does not define how such a finding would be stored, nor does it distinguish in any record between "not examined" and "examined and cleared". The only call for metadata is general: "Librarians and database maintainers should develop and incorporate metadata and indexes, to support knowledge maintenance tasks" (§6.1).

### What follows once a dependency is found

- The citing work is not declared wrong. The paper frames this as an open question, "Are papers citing it necessarily wrong?" (§1), and its wording for the affected group is conditional: the four papers "could be significantly impacted" (§4.2).
- The reason for the conditional wording: "We say “could be” because the non-reproducibility comes from the protocol’s implementation rather than the protocol itself." (§4.2) and "since such implementation details were not provided in the articles, clarification is needed from authors." (§4.2)
- The action asked of authors: "authors of these four papers should double-check their results and either amend their findings or document how the findings are sustained despite the code glitch." (§4.2)
- The action asked of digital libraries: "Digital libraries should mark the papers whose conclusions rely on unreliable findings and should alert authors to check their conclusions." (§4.3)
- Selectivity: "A sophisticated digital library could mark only keystone citations to unreliable findings." (§4.3) and "The keystone framework could support selective alerting of authors whose publications are most likely to be impacted by errors in a paper they cited." (§6.2)
- Further generations: pass-through citations "demonstrate that when validity problems are found, a second or further generation of citations may need assessment." (§4.3)
- Automatic propagation: none is described as existing. The present state is given as "currently, these citations are not flagged for review, and no auditing process is available" (§1). On automation the authors write: "Currently, distinguishing support as main findings, pass-through, or non-support is particularly challenging, and this is likely to remain a manual process for the foreseeable future." (§6.4)

### Evaluation

- The paper calls its studies pilots: "Through two pilot case studies, we demonstrate how the keystone framework can be applied" (Abstract).
- Case study 1: ten citing papers. "we applied the keystone framework to analyze the ten ‘affected articles’ mentioned in the paper identifying the glitch [5]." (§4.1) Result: "In this case, 4/10 of the papers examined were affected, i.e., keystone citations." (§4.3) Of the six unaffected, "Three of the articles [1, 50, 51] cited the WH protocol in order to support a linear regression fitting" and are called "pass-through keystone citations" (§4.2).
- Case study 2: one citing paper. "we analyzed one neuroscience paper [14] in-depth using the keystone framework." (§5.1) Result: "we discovered four main-finding keystone citations, one main-finding keystone citation cluster, and one pass-through keystone citation." (§5.1)
- Annotators: one. "The first author manually analyzed the ten articles" (§4.1); "One author manually screened each citation" (§5.1).
- Inter-annotator agreement: not addressed (the text was searched for "agreement" and "kappa"; neither occurs).
- Time taken: not addressed for keystone analysis. The only time figure in the paper concerns a different task, modelling articles into the micropublication model, cited from another source: "this takes 10–20 minutes per article [12]." (§2.1)
- One uncertainty is recorded by the authors in their own analysis: "in Figure 6 we add a question mark to indicate our uncertainty about whether the author intended Witter et al., 1988 to also help support Interpretation 2." (§5.4)

### Media and unit

- Medium: scientific research papers in scientific digital libraries. The two cases are in computational chemistry and Alzheimer's disease research.
- Unit of analysis: statements and citation contexts within a paper, tied to the paper's main findings. See the definitions above and "Evidence from earlier literature may be incorporated into the argument by citing a paper and presenting it as support, using a citation context." (§3.2)
- The unreliable item in case study 1 is software accompanying a protocol paper: "the non-reproducibility comes from the protocol’s implementation rather than the protocol itself." (§4.2)
- Beyond scholarly articles: not addressed as an object of analysis. A news article is mentioned only as press coverage of the code glitch ("The discovery also caught the mass media’s attention", §4.1). The text was searched for "video", "audio" and "journalis"; none occurs.

### Limits and future work stated by the authors

- Four limitations (§6.3): "First, it depends on explicit citation, and does not scrutinize statements that slip into literature without citation."; "Second, the keystone framework does not scrutinize the validity of domain-specific argumentation patterns themselves."; "Third, it depends on explicit labeling of invalid literature, which is only standard practice for retracted papers."; "Fourth, application of the keystone framework beyond retracted papers needs to proceed cautiously to avoid stifling innovation, since ‘abandoned’ or ‘non-reproducible’ findings may turn out be correct."
- Future work (§6.4): "Future discussions with stakeholders, such as journal editors retracting papers and curators maintaining knowledge bases, will help us perfect the existing procedures"; "In the future we will experiment with using different approaches to argument-based curation, in place of the micropublications model."; "Future work should develop a taxonomy of validity for indicating the confidence a reader can have in relying on or reusing the methods and the findings of a paper."
- Open questions named (§6.4): "Further work on pass-through citations is needed to address why and how often authors cite main findings compared to other parts of empirical research papers."

### Inconsistencies noticed in the fetched text

- §4.2 gives the two conformational-analysis papers as "[8, 25]"; Table 3 gives "[9, 22]". In the fetched reference list, [9] and [22] are not chemistry papers, so the table's numbers appear to be stale in this manuscript version. The notes above follow §4.2.
- §3.4 cites the non-reproducible protocol as "[28]", and §4.2 also lists "[28]" among the four potentially affected citing papers. In the fetched reference list [28] is a 2019 citing paper, not the protocol.

---

## 2a. Fu, Schneider & Blake (2021), "Finding Keystone Citations for Constructing Validity Chains among Research Papers"

### Text obtained

- Venue as printed in the paper: "In Companion Proceedings of the Web Conference 2021. DOI:https://doi.org/10.1145/3442442.3451368" (ACM Reference Format block).
- URL fetched: `https://web.archive.org/web/20251205050921id_/https://www.ideals.illinois.edu/items/117424/bitstreams/385273/data.pdf` (an Internet Archive copy of the authors' repository PDF, 8 pages). Direct requests to `www.ideals.illinois.edu` and `dl.acm.org` returned HTTP 403.
- Read in full as extracted text: abstract, sections 1 to 6, Tables 1 to 3, references. Figures 1 and 2 are images; only their captions and the prose describing them were read.

### Definitions of key terms

- Keystone citation (restated here at the level of whole papers): "A keystone citation indicates that the validity of a given paper depends on a previously published paper it cites." (§1)
- Methods keystone citations: "citations that support research methods and materials (referred to as “methods keystone citations” hereafter)" (§2.1)
- How this differs from "used" citations: "methods keystone citations provide justifications for the use of methods or materials, which is broader than simply “being used.”" (§2.2)
- Citation context, as used here: "the citation context (i.e., the text surrounding a citation)" (§1); the working unit is the "citation context sentence (CCS)" (§3).

### Categories of relationship distinguished

- Keystone citations in general versus the subset that supports methods and materials. "a subset of keystone citations is more feasible to automatically detect: Keystone citations that support research methods and materials, as their keystone status can be determined only by using the citation context" (§1)
- Within the test data, each examined sentence is marked as containing a methods keystone citation or not (Table 3, column "No. of instances where Willoughby-Hoye protocol is a methods keystone citation").
- Roles observed for the non-keystone cases: "Background sentences situate the Willoughby-Hoye protocol to a research landscape." (§5) and, for two Conclusions sentences, "the protocol played an auxiliary role (i.e., reinforcing or contrasting the findings), and neither was a methods keystone citation." (§5)

### Procedure for deciding

- The paper's summary of the original, manual keystone procedure, in two steps plus a checklist: "In the first step, a paper’s claims and supporting arguments are modeled into graph-like argument diagrams. In the second step, users try to match citations to components in the diagram using the citation contexts." (§2.1) Then: "Through a checklist provided in [6], users can determine whether a citation is a keystone citation, and if it is, what type of keystone citation it is." (§2.1)
- The stated obstacle to automating that procedure: "in general, finding keystone citations requires a global understanding of a scientific paper, which may limit automated approaches." (§1)
- The automated strategy tested here: "a citation context sentence (CCS) is passed through the RC classifiers. If the CCS is classified as Methods, the citation is a methods keystone citation. Otherwise, it is not." (§3) "RC" is "rhetorical category".
- Who decides: a classifier proposes; one author checks. "One of the authors, YF, examined those 43 sentences and determined whether the Willoughby-Hoye protocol is a methods keystone citation in those cases, drawing on experience from the previous analysis [6]." (§5)
- When: after the fact, on published citing papers. The second test set is "a collection of 99 citation context sentences citing the Willoughby-Hoye protocol [18]", downloaded from scite.ai "on Dec 30, 2020." (§4.1)
- Materials: single citation context sentences, without the rest of the citing paper.
- Revised strategy after the tests: it "considers citations contained in Methods or Results sentences to have a high likelihood of being methods keystone citations, while sentences classified as Background or Conclusions have a low likelihood of containing methods keystone citations." (§5)

### Is there a category or record for "examined and found not dependent, with a reason"?

- There is a per-sentence annotation of keystone status, stored outside the paper: "The citation context sentences, their rhetorical category classifications, and keystone citation annotation can be found in Doc 2 of the GitHub repository" (§5). That repository was not fetched, so the form of the record is not known to these notes.
- In the paper itself, negative cases are counted in Table 3 and explained in prose only for Background and Conclusions sentences (quoted above). A per-item reason field is not addressed.
- Not examined is visible in Table 3 as a separate row: the 56 "No hit" sentences have a dash, not a number, in the keystone column; only the 43 sentences that received a positive classification were examined (§5, Table 3).

### What follows once a dependency is found

- Not addressed as an action on the citing paper. The purpose is stated as tracking: dependency graphs could be used "to track what else in the knowledge graph is affected when a paper loses its validity." (§1)
- Nothing is propagated automatically in the paper; the classifier output is treated as a likelihood and as a screening aid: "the rhetorical category classifiers may serve as a useful screening tool for constructing such a dataset." (§5)

### Evaluation

- Training data: "An unpublished dataset (5,517 sentences) was used to train the models." (§4.1) It was built from "500 abstracts ... randomly selected from PubMed" (§4.1) and annotated by "Three experts in biomedical informatics" (§4.1).
- Agreement on the training data (rhetorical categories, not keystone status): "The inter-annotator agreement was found to be high (Fleiss’ kappa = 0.92) for the 50 abstracts, so the rest 440 abstracts were split among the three." (§4.1)
- Classifier performance for the Methods class in 10-fold cross-validation: accuracy 0.865, precision 0.820, recall 0.542, F1 0.652 (Table 1).
- Test set 1: "the JCDL dataset contains nine keystone citation context sentences collected by the authors YF and JS for [6], all supporting methods and materials" (§4.1). Result: "Four sentences were captured by the Methods classifier." (§5); one more was captured by the Results classifier; "Among the four sentences that were missed, sentence 1, 2, and 8 describe “ways of doing research” but were not captured, a failure of the Methods classifier." (§5)
- Test set 2: "When applying the rhetorical category classifiers to the Willoughby-Hoye dataset, 43 of the 99 instances received a positive classification." (§5) Table 3 gives, for sentences classified Methods, 21 of 22 (95%) as methods keystone citations; Results, 10 of 10 (100%); Background, 1 of 10 (10%); Conclusions, 0 of 2 (0%); No hit, 56 not examined.
- Annotators of keystone status: one (YF). Inter-annotator agreement on keystone status: not addressed. Time taken: not addressed.
- The authors' own caution: "the Willoughby-Hoye dataset is small, and the revised strategy needs to be verified using more data." (§5)

### Media and unit

- Unit: one citation context sentence. Medium: biomedical and chemistry research papers; training data are PubMed abstracts.
- Beyond scholarly articles: not addressed.

### Limits and future work stated by the authors

- "One limitation of this dataset is that it is from abstracts, whose language styles may differ from that of the full text of a research paper [5]." (§3)
- One of the nine gold sentences shows a case the sentence-level approach cannot see: it "provides a justification for a method ..., and the relation between sentence 4 and methods used in the paper is not explicit in sentence 4." (§5)
- "since no Objective sentence were captured, whether citations contained in Objective sentences can be methods keystone citations remains unknown." (§5)
- "Ultimately, a sizable gold-standard keystone citation context dataset is needed" (§5)
- "Future work will focus on fine-tuning the rhetorical category classifiers, experimenting with multiclass classifiers, evaluating the revised strategy with more data, and constructing a larger gold-standard citation context sentences dataset for model training." (§6)

---

## 2b. Addepalli, Subin & Schneider (2022), "Testing the Keystone Framework by Analyzing Positive Citations to Wakefield's 1998 Paper"

### Text obtained

- URL fetched: `https://link.springer.com/chapter/10.1007/978-3-030-96957-8_9`. Only the abstract was available; the page states "This is a preview of subscription content". Author surnames and year are from the Crossref API record for DOI 10.1007/978-3-030-96957-8_9.
- No open copy was found (OpenAlex and Semantic Scholar both report the chapter as closed; no repository copy was located). The full text was not obtained, so the template is not filled for this item. Only what the abstract itself says is recorded below.

### What the abstract says (all quotations: Abstract)

- On the framework: "Fu and Schneider (2020) introduced the keystone framework for auditing how and whether a paper fundamentally depends on another paper, and proposed that an alerting system be developed to flag papers that fundamentally depend on retracted papers."
- The problem addressed: "The need for expert labor is the main challenge of such alerting in such systems."
- The test: "This paper tests whether a flowchart process for non-experts could accurately assess dependencies between papers, reducing the need for expert assessment."
- Scope: "We do this by developing such a process and testing it on citations to one highly cited retracted paper."
- Result: "In our case study, non-experts using our process can resolve the question of dependency in about half the cases."
- Agreement: "Two annotators had 92.9% agreement on 85 papers annotated, with 100% agreement after discussion."
- Future work: "In future work we will assess the reliability of non-experts’ decisions as compared to experts, and identify possibilities for automation."

Everything else about this paper (the flowchart, the categories, what happens to the unresolved half, how many were found dependent) is unknown to these notes.

---

## 2c. Hsiao & Schneider (2021), "Continued use of retracted papers: Temporal trends in citations and (lack of) awareness of retractions shown in citation contexts in biomedicine"

### Text obtained

- URL fetched: `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9520488&rettype=xml` (PubMed Central XML of PMC9520488; Quantitative Science Studies 2(4), DOI 10.1162/qss_a_00155).
- Read in part. Read: abstract, §1, §2.1, most of §2.2, §3 (all subsections), §4.2, the opening of §4.3, §4.4, §5, acknowledgements. Not read closely: Table 1 rows, §4.1, the remainder of §4.3 (Tables 7 and 8, Figures 5 and 6), the worked examples in §4.4.2. Figures and the supplementary materials (decision map, annotation manual, confusion matrix) were not read.
- This paper does not use the keystone framework; the word "keystone" does not occur in the fetched text. It is included because it classifies how retracted papers are cited.

### Definitions of key terms

- Postretraction citation: "Here we operationalize a postretraction citation as a citation made after the calendar year of retraction." (§3.1.2)
- Citation context: "each citation context is a sentence (or a text cell in a table) containing at least one citation." (§3.1.3)
- Acknowledgment window: "the acknowledgment window, which we defined as the five sentences before or after the citation context." (§3.3)
- Intentional postretraction citation: used for postretraction citation contexts that acknowledge the retraction; the three identifying rules are in Table 4, titled "Postretraction citation contexts acknowledging the retraction".
- Citedness over time (§3.2): "Active: Papers actively receiving citations until a given year or beyond."; "Inactive: Papers having been cited in the past but no longer being cited in a given year and beyond."; "Uncited: Papers never having been cited as of a given year."

### Categories of relationship distinguished

- First division: postretraction citation contexts that acknowledge the retraction versus those that do not.
- Second division, applied only to the acknowledging contexts: "we created a classification scheme consisting of 11 categories." (§3.4) The names in Table 6 are Comparison, Correction, Example of problematic science, Exclusion rationale, Notify retraction included, Related work, Republication of retraction, Reproduce, Subject of study, Use, Other.
- Selected definitions (Table 6). Use: "Citing paper uses something from the cited retracted paper. This type of citation is often found in the Methods section." Exclusion rationale: "The retracted paper was cited to explain why it is excluded from use/consideration." Related work: "The retracted paper was cited to show what has been done or found in the past". Reproduce: "A citation to the retracted paper was made because the citing paper tried to reproduce/repeat the finding or experiment mentioned in the retracted paper."
- The scheme classifies the purpose of the citation. Whether the citing paper's argument depends on the retracted paper is not a category; that question is not addressed in the parts read.

### Procedure for deciding

- Who decides: third-party analysts. "The annotation was done primarily by the first author." (§4.4.2)
- When: after the fact, on a database snapshot. Retracted papers were found by a PubMed search "on August 20, 2020" (§3.1.1); citation contexts come from PMC open access articles "retrieved in May 2019" (§3.1.3).
- Step 1, rule-based candidate finding (Table 4): "At least one of the cue words (retract*, withdr*, and error) appears in the citation context"; "At least one of the cue words (retract*, withdr*) appears in the acknowledgment window"; "Retraction notice is cited together with the retracted paper in the citing paper’s full text".
- Step 2, manual check: "As the cue word approach might falsely capture some citations that did not refer to the retractions, we manually reviewed each identified citation context." (§3.3)
- Step 3, extension to other mentions in the same paper: "We counted all the citation contexts in a paper as acknowledging the retraction if at least one did so explicitly." (§3.3)
- Step 4, purpose annotation: "we first read the citing article’s title, the section title for the section in which the citation context appeared, and the paragraph containing the citation context." (§3.4) If still unclear, "we read the abstract and skim-read the paper to identify the purpose." (§3.4) A "decision map (Supplementary material 2)" was used (§3.4).

### Is there a category or record for "examined and found not dependent, with a reason"?

- Not addressed in those terms. The nearest category is on the citing author's side, not the analyst's: "Exclusion rationale", where the citing paper itself explains why it left the retracted paper out (Table 6). The authors note of this category: "they need to perform thorough literature searches, report the search results, and provide explicit reasons for excluding papers from the analysis." (§4.4.2)
- The 12,530 postretraction contexts that do not acknowledge the retraction were not classified by purpose.

### What follows once a dependency is found

- Dependency is not assessed, so no consequence for individual citing papers is stated. The paper's position on citing retracted work: "We are not against citing retracted papers if retracted papers are appropriately cited. The problem is that the vast majority (94.6%) of postretraction citations did not document the retraction." (§5)
- Recommendation to authors: "it is crucial for authors to check the retraction status and cite retracted papers carefully." (§5)
- Automatic propagation: not addressed.

### Evaluation

- Scale: "7,813 retracted papers indexed in PubMed, 169,434 citations collected from iCite, and 48,134 citation contexts identified from the XML version of the PubMed Central Open Access Subset." (Abstract)
- "within the 48,134 citation contexts citing retracted papers, 13,252 (27.53%) were postretraction citation contexts." (§3.1.3)
- "among the 13,252 postretraction citation contexts, only 722 (5.4%) citation contexts acknowledged the retraction." (Abstract) These were "722 intentional postretraction citation contexts in 430 papers." (§3.3)
- Purposes: "the most prevalent purpose, related work, accounted for 453 (62.74%) of the 722 citation contexts." (§4.4.2) Table 9 also gives Example of problematic science 62, Reproduce 40 (5.54%), Exclusion rationale 35 (4.85%), Subject of study 33 (4.57%), Comparison 26 (3.60%), Notify retraction included 24 (3.32%), Use 20 (2.77%), Other 14 (1.94%), Correction 10 (1.39%), Republication of retraction 5 (0.69%).
- Annotators and agreement: "we randomly sampled 100 citation contexts from the 722 citation contexts and assigned the sampled contexts to a graduate student in scientometrics who was not involved in developing the classification scheme. The Kappa coefficient of the intercoder agreement is .63" (§4.4.2)
- Source of disagreement: "the second annotator annotated all instances of the first annotator’s Notify retraction included as Related work, and interpreted Example of problematic science differently than the first annotator." (§4.4.2)
- Time taken: not addressed in the parts read.
- A related finding on location: "Retraction did not change the way they were cited." (§4.3)

### Media and unit

- Unit: the citation context (one sentence or table cell), with a window of five sentences either side for acknowledgement. Medium: biomedical articles in the PMC Open Access Subset.
- Beyond scholarly articles: not addressed in the parts read.

### Limits and future work stated by the authors

- No section headed "Limitations" was found (the text was searched for "limitation"). Caveats stated in passing: "our findings cannot be projected into the future because journals and authors can reach back in time to retract articles" (§5); cue words can mislead, "Cue words do not always refer to retraction." (Table 4 note); and "uncited and inactive retracted papers could become active in the future." (§4.2)
- The citation-context data cover only PMC open access articles (§3.1.3).

---

## 2d. Schneider, Ye et al. (2020), "Continued post-retraction citation of a fraudulent clinical trial report, 11 years after it was retracted for falsifying data"

### Text obtained

- URL fetched: `https://link.springer.com/article/10.1007/s11192-020-03631-1` (Scientometrics, open access HTML).
- Read in part. Read: abstract, "Methods and results" (direct citations, citation context analysis, second-generation analysis, the visibility expectations and the opening of the search results), "Discussion and conclusions". Not read: the Introduction. The contents of Tables 1 to 6 and the figures were not extracted; only their captions were read. The remainder of the retraction-visibility results (database records) was skimmed, not read closely. The supplementary data and methods were not fetched.

### Definitions of key terms

- Post-retraction, for this case: "we use a 2-month washout period after the retraction notice was issued in October 2008" (Methods and results).
- Possible spread of misinformation in a second-generation citation: "relying on information in one of Matsuyama’s direct citations that seemed to have come at least in part from the Matsuyama paper." (section "Citation context analysis applied to selected second-generation citations ...")
- Positive citation by default: "We deemed that not mentioning the article in-text but including it in the bibliography counted as positive citation" (Citation context analysis).

### Categories of relationship distinguished

- Three aspects annotated per citation context: "whether they were positive or negative; whether they described methods or results of the Matsuyama paper as opposed to citing a general concept ...; and, for post-retraction publications, whether they mentioned the retraction" (Citation context analysis).
- Depth of use (Table 3 caption): "We distinguish whether articles describe methods or results of the Matsuyama paper versus cite a general concept versus cite the Matsuyama paper only in their bibliography with no in-text citation".
- Negative means: citations "that refer to the article as poor research" (Citation context analysis).
- Second generation: marked or not marked "as possibly spreading misinformation" (same section as the definition above).
- Dependence of the citing paper's argument is not a category in this paper. It appears once, in the discussion, with a pointer to the keystone paper: "This is particularly important for papers whose conclusions fundamentally depend on retracted work (Fu and Schneider 2020)." (Discussion and conclusions)

### Procedure for deciding

- Who decides: the study's authors, as third-party analysts, after the fact. Which of them annotated is not stated in the parts read.
- Materials and steps: "We examined bibliographies to verify that each publication cited the Matsuyama paper and to determine how it was cited in the text. We manually extracted all citation contexts referring to the Matsuyama paper." (Citation context analysis) Translation: "Primarily we used Google Translate to translate citation contexts." (same)
- Selection for the second-generation step: "we limited our attention to the most recent 35 direct (2010–2019) citations that do not mention the retraction but do mention methods or results of the Matsuyama paper, and the 161 second-generation citations associated with them." (section "Diffusion of misinformation ...")
- The premise behind that selection: "misinformation is most likely to be transmitted by citing a direct citation that describes the methods and results of the Matsuyama paper." (same)

### Is there a category or record for "examined and found not dependent, with a reason"?

- Not addressed as a named category. Arithmetically, 152 second-generation citations were examined and 23 were marked, leaving 129 examined and not marked; the parts read give no reasons for those. The annotations are said to be in a data supplement, which was not fetched.
- One marked case is given a graded description with a reason: "A weaker case of possible spread of misinformation is found in Thesing et al. (2018)" and "This statement is not exactly wrong, since Thesing mentions the wider class of inflammatory diseases without specifying COPD." (section "Citation context analysis applied to selected second-generation citations ...")

### What follows once a dependency is found

- The paper does not call individual citing papers wrong; its wording is "possible diffusions of misinformation" (Abstract) and, for one case, "adds fragility to this statement" (second-generation section).
- Actions recommended: those responsible for a retraction "should search citation databases and notify citing authors directly to the retraction notice, for follow-up action (such as corrections, retrenchment in new citations, etc.)." (Discussion and conclusions)
- For publishers: "Publishers and typesetters should also surveil bibliographies for papers recognized as retracted, for follow up editorial action, whether to acknowledge the retraction or to replace the cited paper." (Discussion and conclusions)
- Automatic propagation: reported as absent. "While currently no tools provide notification to the authors of pre-retraction citations, such tools could also be beneficial." (Discussion and conclusions)
- The second-generation network figure is described as an upper bound: it "represents the worst case: that the faked data in the Matsuyama paper impacts its direct citations as well as each publication citing one of the direct citations." (Analysis of second-generation citations)

### Evaluation

- "The current study covers 148 direct citations from 2006 through 2019 and their 2542 second-generation citations and assesses retraction status visibility of the case study paper and its retraction notice on 12 digital platforms as of 2020." (Abstract)
- "Of the 148 direct citations to the Matsuyama paper ..., ultimately, we examined and report on citation contexts of 144 items (112 post-retraction)." (Citation context analysis)
- "The retraction is not mentioned in 96% (107/112) of direct post-retraction citations for which we were able to conduct citation context analysis." (Abstract)
- "Over 41% (44/107) of direct post-retraction citations that do not mention the retraction describe the case study paper in detail" (Abstract)
- "There were only 5 negative citations, i.e., that refer to the article as poor research (5/144; 3.5%)." and "Only 5 publications mentioned the retraction (5/112; 4.5%)—these were exactly the same as the negative citations mentioned above." (Citation context analysis)
- Second generation: "we were able to access 152 second-generation citations. Of these we marked 23 as possibly spreading misinformation" (second-generation section). "They were spread by 4 different review articles, with the bulk spread by Giudetti and Cagnazzo (2012), cited in 18 of the 23 cases" (same).
- Number of annotators, inter-annotator agreement, time taken: not addressed in the parts read (the fetched text was searched for "agreement" and "kappa"; neither occurs in the article body).

### Media and unit

- Unit: the citation context within each citing publication, plus citation-network links between whole publications.
- Publication types go beyond journal articles: "All forms of publications, published before December 31, 2019, in any language were included." (Methods and results) Among the citing items the paper names "four U.S. patents", "one Spanish textbook chapter", "two 2019 Ph.D. dissertations", "A government research bulletin from Nepal" and "an Irish nutritional support shop" (Citation context analysis; second-generation section; Discussion).
- Languages: "Articles in fourteen languages cited the Matsuyama paper" (Methods and results).
- Video or audio: not addressed in the parts read.

### Limits and future work stated by the authors

- "this work is limited to evaluation of a single case (N = 1)." (Discussion and conclusions)
- "Future research should conduct large-scale examination of the correlation between visibility of retraction status and post-retraction citation, especially positive post-retraction citation." (Discussion and conclusions)
- Feasibility limited the second-generation analysis: "To make a second-generation citation context analysis feasible, we limited our attention to the most recent 35 direct (2010–2019) citations" (section "Diffusion of misinformation ...").
- "the effects of the continued citation of the retracted Matsuyama paper on the research field are difficult to quantify" (Discussion and conclusions)

---

## 2e. Schneider, Woods, Proescholdt & the RISRS Team (2022), "Reducing the Inadvertent Spread of Retracted Science: recommendations from the RISRS report"

### Text obtained

- URL fetched: `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9483880&rettype=xml` (PubMed Central XML of PMC9483880; Research Integrity and Peer Review, DOI 10.1186/s41073-022-00125-x).
- Read in part. Read: the structured abstract, the opening of Methods, the passages on time to retraction and on stakeholder education, the opening of Discussion, Limitations, Conclusions. Searched but not read through: the Background, Table 1, Table 2 and the detailed text of recommendations 1 and 2. The longer RISRS report that this article summarises was not fetched.
- The word "keystone" does not occur in the fetched text.

### Definitions of key terms

- Retraction: "Retraction is a mechanism for alerting readers to unreliable material and other problems in the published scientific and scholarly record." (Abstract, Background)
- Its intended effect: "Retracted publications generally remain visible and searchable, but the intention of retraction is to mark them as “removed” from the citable record of scholarship." (Abstract, Background)

### Categories of relationship distinguished

- Not addressed at the level of individual citations in the parts read. The paper's distinction is between citing with and without awareness: the stated aim is "ensuring retracted papers are never cited without awareness of the retraction" (Abstract, Conclusions).
- It calls for a taxonomy of retraction statuses, not of citing relationships: "Recommend a taxonomy of retraction categories/classifications and corresponding retraction metadata that can be adopted by all stakeholders" (Abstract, Results).

### Procedure for deciding

- Not a classification procedure. The recommendations came from consultation: "a scoping review of empirical literature and successive rounds of stakeholder consultation, culminating in a three-part online workshop that brought together a diverse body of 65 stakeholders in October–November 2020" (Abstract, Methods).
- Researchers are assigned a duty at writing time (Table 2, Researchers column, as extracted): "Evaluate and assess references; clearly indicate if cited work is retracted; notify publisher if cited work in evidence synthesis is retracted".

### Is there a category or record for "examined and found not dependent, with a reason"?

- Not addressed in the parts read or in a search of the full fetched text for "depend".

### What follows once a dependency is found

- The paper states that there is no process: "there is currently no systematic process for updating knowledge claims when publications have already been cited by the time they are retracted [45]." (passage on time to retraction, within the text of recommendation 3)
- Propagation of retraction metadata is listed as an open research question: "Further work will be needed to determine how well retractions are currently documented, how retraction of code and datasets impacts related publications, and to identify if retraction metadata (fails to) propagate." (Abstract, Conclusions)

### Evaluation

- This is a consultation, not an annotation study. "Sixty-five stakeholders were formally enrolled (9 stakeholders participated just in the interview process, 18 in the workshop alone, and 38 participated in both interview and workshop)." (Methods) "Workshop discussions were seeded by materials derived from stakeholder interviews (N = 47)" (Abstract, Methods).
- The four recommendations (Abstract, Results): "(1) Develop a systematic cross-industry approach to ensure the public availability of consistent, standardized, interoperable, and timely information about retractions"; (2) the taxonomy quoted above; "(3) Develop best practices for coordinating the retraction process to enable timely, fair, unbiased outcomes"; "(4) Educate stakeholders about pre- and post-publication stewardship, including retraction and correction of the scholarly record."
- It restates the Hsiao & Schneider figure: "Over 94% of post-retraction citations in biomedicine do not demonstrate awareness that the cited item was retracted [24]." (text of recommendation 1)

### Media and unit

- Unit: whole publications and their retraction status.
- Beyond journal articles, the paper mentions "preprints, data, software, study protocols, registered reports, and repository content" as sources of practice for persistent identifiers (text on versioning), and names "science communicators and journalists as well other knowledge brokers" as a possible future audience for education (text of recommendation 4). It also aims that "in public fora outside of science, retracted papers are not treated as valid scientific outputs." (Abstract, Conclusions)

### Limits and future work stated by the authors

- "As we began to involve stakeholders, we may have influenced them with our preconceived notions and our understanding of the problem." (Limitations)
- "Yet there is still more work to be done" (Conclusions); the abstract's list of further work is quoted above.

---

## 3. Crossref documentation: Crossmark and registering updates

### Text obtained

Four documentation pages were fetched and their main content read in full:

- A. "Crossmark", `https://www.crossref.org/documentation/crossmark/` (page footer: "Last updated: 2020-April-08").
- B. "Participating in Crossmark", `https://www.crossref.org/documentation/crossmark/participating-in-crossmark/` (page footer: "Last updated: 2026-August-12").
- C. "Version control, corrections, and retractions", `https://www.crossref.org/documentation/principles-practices/best-practices/versioning/` (page footer: "Last updated: 2025-August-13"). The older address `.../documentation/crossmark/version-control-corrections-and-retractions/` redirects here.
- D. "Registering updates", `https://www.crossref.org/documentation/register-maintain-records/maintaining-your-metadata/registering-updates/` (page footer: "Last updated: 2024-May-27").

Not obtained: `https://www.crossref.org/documentation/schema-library/markup-guide-metadata-segments/crossmark/` returned HTTP 404. The linked example XML files, the deposit schema itself and the REST API documentation were not fetched. Two REST API calls were made as a spot check; they are reported separately below and are an observation, not documentation.

### Definitions of key terms

- Crossmark: "The Crossmark button gives readers quick and easy access to the current status of an item of content, including any corrections, retractions, or updates to that record." (A, heading text)
- What triggers an update: "Crossmark lets readers know when a substantial change affecting the citation or interpretation has occurred, and that the member has updated the metadata record to reflect the new status." (A, introduction)
- Editorially significant change: "Updates should only be deposited for changes that are likely to affect the interpretation or crediting of the work (editorially significant changes), and instead of simply asserting a relationship, these should be recorded as updates." (C, "Publication stages and DOIs")
- In-situ update: "When a member does not issue a separate update/correction/retraction notice and instead just makes the change to the document (without changing its DOI either), this is called an in-situ update." (D, Example 3)

### What an update records

- A separate notice with its own identifier: "you should not modify the original document, but instead issue a separate document (such as a correction or retraction notice) which explains the change." It continues: "This separate document will have a different DOI and different metadata from the document that it updates." (C, "Best practices for handling retractions and other post-publication updates")
- Contents of the record: "The metadata for the update should include a link to the item being updated, as well as information on the type of update, as part of the Crossmark section of the metadata" (C, same section). The example given is `<update type="retraction" label="Retraction" date="2009-09-14">10.5555/12345678</update>` (C, same section), that is, a type, a label, a date and the DOI of the updated work.
- Update types: "There are 12 defined types of update accepted in our schema" (B, Step three). The list as printed: addendum, clarification, correction, corrigendum, erratum, expression_of_concern, new_edition, new_version, partial_retraction, removal, retraction, withdrawal.
- Anything else: "If an update does not fall into one of these categories, it should instead be placed in the more information section of the pop-up box in the web deposit form by being deposited as an assertion." (B, Step three)
- Direction of the link: "Each document has Crossmark metadata, but the fact that RN updates article A is only recorded in the RN’s Crossmark deposit." Then: "The Crossmark internal API has to tie the two documents together and indicate in metadata of the original document (A), that it has been updated_by the second document (RN)." (D, introduction)
- Requirement: "When deposited content corrects or updates earlier content, the DOI(s) of the corrected content must be supplied in the Crossmark metadata." (B, Step three)
- One notice can update several works: "one correction/clarification document provides updates to two documents (F and G)" (D, Example 5).
- A work without Crossmark metadata can still be the target: "we will generate a “stub” Crossmark for the item being updated." (D, Example 4)
- Title convention on the updated work: "You should also reflect the status of the work in the original DOI’s metadata record by adding “RETRACTED:” in front of the article title." (C, "Best practices ...")
- Optional extra metadata: "use the assertion element in your XML" (B, "Further options"); typical contents are "publication history dates, details of the peer review process used, and links to supporting information." (B, same section)

### Categories of relationship between a citing work and the updated work

- Not addressed. The only relationship recorded by an update is between the notice and the work it updates (quotations above). Pages A to D were searched for "citing", "cites", "cited" and "cited-by". The only occurrences in the main content are general remarks about readers: "It’s important to know if the content being cited has been updated, corrected, or retracted." (A, introduction); "what research can be relied upon and cited" (C, "Best practices ..."); and a remark about citing in-situ versions (D, Example 3). "Cited-by" appears only as the name of another Crossref service in the site navigation menu.
- On these four pages, nothing is recorded in a Crossmark update about other works that cited the updated one.

### Procedure: who records an update, and when

- Who: the Crossref member responsible for the content. "They commit to informing us if there is an update such as a correction or retraction" (A, "How Crossmark works"). Members must "Maintain your content and promptly register any updates." (A, "Obligations for Crossmark")
- When: after publication, when the notice is issued. "When the retraction is issued, it is issued as a separate “retraction notice” with its own DOI, PDF, and Crossref metadata." (D, Example 1)
- No guarantee: "the presence of Crossmark itself is not a guarantee." (A, "How Crossmark works")
- Steps to participate, as listed (A, "How to participate in Crossmark"): "Devise an update policy, assign it a DOI, and register it with us."; "Add the update policy and, optionally, other relevant metadata to your metadata records."; "Publish corrections, retractions, and other updates for works where necessary, and register their metadata."; "Implement the Crossmark button online and in PDFs."

### Is there a category or record for "examined and found NOT dependent, with a reason"?

- Not addressed on pages A to D. No update type or field of that kind is described; the twelve update types all describe a change to the updated work itself.

### What follows; is anything propagated automatically?

- What is propagated is the status of the updated work to its own record and to readers of that work. Crossref links notice and work (quotation from D above), and the button shows status to a reader who clicks it: "With one click, you can see if content has changed" (A, introduction).
- The button reaches downloaded copies: "the Crossmark button can also be embedded in PDFs, which means that members have a way of alerting readers to changes months or even years after it’s been downloaded." (A, introduction)
- The link passes a date so the system can decide whether to alert: "The system will then use the date_stamp in order to tell whether the reader needs to be alerted to updates or not." (B, Step four)
- Machine access: "Anyone can access metadata associated with Crossmark through our REST API, providing a myriad of opportunities for integration with other systems and analysis of changes to the scholarly record." (A, "Benefits of Crossmark")
- Propagation to works that cite the updated work: not addressed on pages A to D.

### Evaluation

- Not applicable; these are documentation pages. No counts, annotators or agreement figures are given.

### Media and unit

- Unit: a whole registered work identified by a DOI, and a whole notice identified by another DOI. Nothing on pages A to D describes updates at the level of a statement or passage.
- Formats named for the button: "Include the Crossmark button on all digital formats (HTML, PDF, ePub)." (A, "Obligations for Crossmark")
- Record types: a limit is stated for one deposit route only: "Crossmark metadata for types other than journal articles (such as books or preprints) is not supported by the web deposit form." (B, Step two)
- Video, audio, journalism: not addressed on pages A to D.

### Limits stated in the documentation

- "the presence of Crossmark itself is not a guarantee. However, it allows the community to more easily verify how members are updating their content." (A, "How Crossmark works")
- On partial adoption: "Selective implementation means that a reader, such as a researcher or librarian, who downloaded a PDF version before the update would have no way to know that it has been updated." (A, "How Crossmark works")
- On in-situ changes: "In-situ updates or corrections are not recommended because they tend to obscure the scholarly record." (D, Example 3)

### Spot check of live API output (an observation, not documentation)

- Two calls were made on 22 Nov 2026: `https://api.crossref.org/works?filter=update-type:retraction&rows=1&select=DOI,update-to,type,title` and then `https://api.crossref.org/works/10.1177/1758835919874651`.
- The notice record carried an `update-to` list whose entries had the keys `DOI`, `type` ("retraction"), `label`, `source` and `updated`; one of the two entries also had `record-id`. The two entries had `source` values "retraction-watch" and "publisher".
- The record of the retracted work carried an `updated-by` list pointing back to the notice with the same keys. It also carried `is-referenced-by-count` (a number, 38 at the time). No field in that record listed or characterised the citing works in relation to the retraction.
- This is one record pair. It does not establish what other records contain, and the meaning of these fields was not checked against the REST API documentation, which was not fetched.

---

## 4. Not read / uncertain

Not obtained

- Addepalli, Subin & Schneider (2022): full text not obtained; only the publisher's abstract was read. This is the one located paper whose stated purpose is to test the keystone framework with non-expert annotators, so the notes lack its flowchart, its categories, its counts of dependent and non-dependent papers, and its treatment of the cases that non-experts could not resolve.
- The full RISRS report (the longer document behind item 2e) was not fetched.
- Crossref's schema markup guide page for Crossmark (HTTP 404), the deposit schema, the example XML files and the REST API documentation were not fetched.
- Supplementary materials were not fetched for any paper: the GitHub repository cited in item 2a (which holds the per-sentence keystone annotations), the Illinois Data Bank deposits for items 2c and 2d, and the decision map and annotation manual of item 2c.

Read only in part

- Item 2c (Hsiao & Schneider): the parts not read are listed under "Text obtained". A limitations statement may exist in a part not read closely; the search for the word "limitation" found none.
- Item 2d (Schneider, Ye et al.): the Introduction and table contents were not read. The full author list was not recorded from the fetched page; the short form "Schneider, Ye et al." is taken from the citation in item 2c. Who performed the annotation, and whether any agreement check was made, may be stated in the unread methods supplement.
- Item 2e (RISRS): the Background, both tables and the detailed text of recommendations 1 and 2 were searched, not read through. The identity of its reference [45], cited for the statement that no systematic process exists for updating knowledge claims, was not confirmed.

Read as text only

- For items 1 and 2a the figures (argument diagrams and strategy diagrams) were not viewed; only captions and the prose describing them were read. Anything conveyed only by a diagram is missing from these notes.
- Item 2a was read from an Internet Archive capture of the authors' repository copy, not from the publisher's version; differences between the two were not checked.

Uncertain

- Item 1: the reference-number inconsistencies recorded at the end of that section (Table 3 versus §4.2; reference [28]) were not resolved against the publisher's version of record.
- Search coverage for item 2: follow-ups were looked for through Europe PMC, Crossref, OpenAlex and Semantic Scholar queries on "keystone framework", "keystone citation" and the named titles. Other papers by the group that apply the framework may exist and were not found by these queries. In particular, no search was made for work published after 2022.
- "Not addressed" statements for the partly read items (2c, 2d, 2e) apply to the parts read and to keyword searches of the fetched text, not to a full reading.
