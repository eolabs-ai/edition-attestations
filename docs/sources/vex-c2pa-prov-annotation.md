# VEX, C2PA, PROV-DM and Web Annotation: reading notes

Reading notes compiled by an AI model on 22 Nov 2026 from the fetched texts; not checked by a person.

Conventions used below.

- Every quotation is verbatim from the text fetched in this session, is 40 words or fewer, and is followed by a locator (section number or heading in the source).
- Quotations appear on lines beginning `>`. Whitespace and line breaks inside a quotation have been normalised; nothing else has been changed. Backticks and bracketed element names are the sources' own.
- "Not addressed" means: not found in the sections read. It is not a claim about parts of a text that were not read.
- Section 6 lists what was not read and what remains uncertain.

Contents: 1. OpenVEX; 2. CISA Minimum Requirements for VEX; 2b. CSAF 2.0 VEX profile; 3. C2PA 2.5; 4. W3C PROV-DM; 5. W3C Web Annotation Data Model; 6. Not read / uncertain.

---

## 1. OpenVEX Specification v0.2.0

### Text obtained

- URL fetched: `https://raw.githubusercontent.com/openvex/spec/main/OPENVEX-SPEC.md` (HTTP 200, 30,580 bytes, 671 lines). The file's own title is "OpenVEX Specification v0.2.0".
- Sections read: the whole file, from "Overview" to "Sources", including both appendices and the "Revisions" table.

### Entities represented

A document, a statement, a product, a subcomponent, a vulnerability, a status, an author.

> "a statement can be defined as an assertion intersecting product, a vulnerability, and an impact status" — "The VEX Statement"

> "A data structure that groups together one or more VEX statements. A document MUST define a timestamp to express when it was issued." — "Definitions", "Document"

> "anything that can be described in a Software Bill of Materials (SBOM) can be thought of as a product" — "Definitions", "Product"

> "Any components possibly included in the product where the vulnerability originates." — "Definitions", "Subcomponent"

> "A cataloged defect in a software product." — "Definitions", "Vulnerability"

### Relations and statuses, with exact names and definitions

Status in general:

> "The known relationship a vulnerability has to a software product. The status expresses if the product is impacted by the vulnerability or not, if the authors are investigating it, or if it has already been fixed." — "Definitions", "Status"

The four status labels ("Status Labels" table):

- `not_affected`

> "No remediation is required regarding this vulnerability. A `not_affected` status required the addition of a `justification` to the statement." — "Status Labels"

- `affected`

> "Actions are recommended to remediate or address this vulnerability." — "Status Labels"

- `fixed`

> "These product versions contain a fix for the vulnerability." — "Status Labels"

- `under_investigation`

> "It is not yet known whether these product versions are affected by the vulnerability. Updates should be provided in further VEX documents as knowledge evolves." — "Status Labels"

The statement is described as a sentence with four parts:

> "One or more products. These are the direct objects of the statement." — "Data Inheritance"

> "A status. The status can be thought of as the verb." — "Data Inheritance"

> "A vulnerability. The vulnerability is the indirect object." — "Data Inheritance"

> "A statement is useless without a timestamp as it cannot be related to others talking about the same subject." — "Data Inheritance"

Other statement fields read in the "Statement Fields" table: `@id`, `version`, `vulnerability`, `timestamp`, `last_updated`, `products`, `status`, `supplier`, `status_notes`, `justification`, `impact_statement`, `action_statement`, `action_statement_timestamp`.

> "A statement MAY convey information about how `status` was determined and MAY reference other VEX information." — "Statement Fields", `status_notes`

> "For a statement with "affected" status, a VEX statement MUST include a statement that SHOULD describe actions to remediate or mitigate the vulnerability." — "Statement Fields", `action_statement`

Note: the same table row marks `action_statement` with the "not required" symbol in its "Required" column, while the description says MUST. The two are side by side in the fetched text.

### Who makes the statement, about whose artefact, and when

The statement is made by the document's author about a product.

> "A statement is an assertion made by the document's author about the impact a vulnerability has on one or more software "products"." — "Statement"

> "`author` MUST be an individual or organization. `author` identity SHOULD be cryptographically associated with the signature of the VEX document or other exchange mechanism." — "Document Struct Fields", `author`

> "role describes the role of the document author." — "Document Struct Fields", `role`

> "Tooling expresses how the VEX document and contained VEX statements were generated." — "Document Struct Fields", `tooling`

Signed or attributed: attribution is required (`author` is a required field); signing is a SHOULD, as quoted above. The specification does not define a signature format in the text read.

Third parties: the OpenVEX text does not say in so many words whether a third party may author a statement. Its worked scenario speaks of "a software author" assessing "their product" ("A Sample Scenario"). A separate `supplier` field exists:

> "Supplier of the product or subcomponent." — "Statement Fields", `supplier`

The CISA document that OpenVEX says it implements does address third parties; see section 2.

When:

> "Another key part of VEX is time. It matters _when_ statements are made." — "The VEX Statement"

> "Timestamp is the time at which the information expressed in the Statement was known to be true." — "Statement Fields", `timestamp`

### What a `not_affected` statement must contain

> "For statements conveying a `not_affected` status, a VEX statement MUST include either a status justification or an impact_statement informing why the product is not affected by the vulnerability." — "Statement Fields", `justification`

> "An impact statement is a free form text containing a description of why the vulnerability cannot be exploited. This field is not intended to be machine readable so its use is highly discouraged for automated systems." — "Statement Fields", `impact_statement`

> "The recommended pattern from OpenVEX is that issuers SHOULD use the machine readable justification labels and optionally enrich the statement with an `impact_statement`" — "Note on `justification` and `impact_statement`"

Note: the "Status Labels" row for `not_affected` (quoted above) mentions only a `justification`; the "Statement Fields" table allows either a justification or an impact statement.

### The justification list, quoted in full ("Status Justifications" table)

- `component_not_present`

> "The product is not affected by the vulnerability because the component is not included." — "Status Justifications"

> "The status justification may be used to preemptively inform product users who are seeking to understand a vulnerability that is widespread, receiving a lot of attention, or is in similar products." — "Status Justifications"

- `vulnerable_code_not_present`

> "The vulnerable component is included in artifact, but the vulnerable code is not present. Typically, this case occurs when source code is configured or built in a way that excluded the vulnerable code." — "Status Justifications"

- `vulnerable_code_not_in_execute_path`

> "The vulnerable code (likely in `subcomponents`) can not be executed as it is used by the product." — "Status Justifications"

> "Typically, this case occurs when the product includes the vulnerable `subcomponent` but does not call or use the vulnerable code." — "Status Justifications"

- `vulnerable_code_cannot_be_controlled_by_adversary`

> "The vulnerable code cannot be controlled by an attacker to exploit the vulnerability." — "Status Justifications"

> "This justification could be difficult to prove conclusively." — "Status Justifications"

- `inline_mitigations_already_exist`

> "The product includes built-in protections or features that prevent exploitation of the vulnerability. These built-in protections cannot be subverted by the attacker and cannot be configured or disabled by the user." — "Status Justifications"

> "These mitigations completely prevent exploitation based on known attack vectors." — "Status Justifications"

> "This justification could be difficult to prove conclusively. History is littered with examples of mitigation bypasses, typically involving minor modifications of existing exploit code." — "Status Justifications"

### Limits of a justification

The two "difficult to prove conclusively" sentences just quoted are the only text in the file about how hard a justification is to prove. They attach to the last two labels only. The first three labels carry no such caveat in the fetched text. The `inline_mitigations_already_exist` definition is also limited by its own wording to "known attack vectors".

The purpose of the labels is stated as follows:

> "These labels are predefined and machine-readable to enable automated uses such as deployment policies." — "Status Justifications"

### What `under_investigation` means

Quoted above under the status labels: it is not yet known whether the product versions are affected, and updates "should be provided in further VEX documents as knowledge evolves".

### Does absence of a statement have a defined meaning?

Not addressed in the OpenVEX text. (The CISA document addresses it; see section 2.)

### Can a status later change, and how?

Yes. Later statements override earlier ones; documents and statements carry versions and timestamps.

> "VEX is designed to be a sequence of statements, each overriding, but also enriching the previous ones with new information." — "The VEX Statement"

> "Version is the document version. It must be incremented when any content within the VEX document changes, including any VEX statements included within the VEX document." — "Document Struct Fields", `version`

> "Optional integer representing the statement's version number. Defaults to zero, required when incremented." — "Statement Fields", `version`

> "When updating a document with statements with data implied via inheritance, the integrity of the untouched statements MUST be preserved." — "Updating Statements with Inherited Data"

The example in that section keeps the earlier `under_investigation` statement, with its original timestamp, alongside a new `fixed` statement in version 2 of the same document. The text does not define a "superseded" or "withdrawn" marker; ordering is by timestamp.

### Does anything propagate automatically from an upstream change to downstream artefacts?

Not addressed as an automatic mechanism. What the text describes is an author informing consumers, and tools choosing to act:

> "To inform consumers downstream of the vulnerability evolution, the author can issue a VEX document (in #1) when the CVE is published to let their users know it is under investigation." — "A Sample Scenario"

> "Scanners could consume this document and stop alerting about the CVE as it no longer impacts the product." — "A Sample Scenario"

What moves between parties is therefore a status asserted by an author. The only inheritance the specification defines is of timestamps and product identifiers from a containing document to its statements ("Inheritance Flow"); that is inheritance of metadata within one document, not propagation between artefacts.

### Is the relationship between artefacts kept separate from the assessment of impact?

Yes, structurally. The containment relationship is expressed by `subcomponents` nested in a product, and the impact by `status`. A product can contain a vulnerable subcomponent and still be `not_affected`:

> "The vulnerable code (likely in `subcomponents`) can not be executed as it is used by the product." — "Status Justifications"

> "The subcomponents SHOULD also list software identifiers and they SHOULD also be listed in the product SBOM." — "Definitions", "Subcomponent"

### Granularity

Product and subcomponent, identified by IRI, software identifier (purl, cpe22, cpe23) or hash. No finer unit (file, function, line, passage) is defined in the text read.

> "The product and its subcomponents fields share an abstract type called `Component` that defines the fields that can be used to identify them." — "Product Data Structure"

### What the specification says it does not establish

The text read contains no general disclaimer. The relevant explicit limits are: the two "difficult to prove conclusively" notes; that `impact_statement` is not machine readable; and that OpenVEX provides no registry:

> "Please note that initially, OpenVEX does not provide a registry of namespaces or hosting or redirection of IRIs." — "Public IRI Namespaces"

---

## 2. CISA, "Minimum Requirements for Vulnerability Exploitability eXchange (VEX)", April 2023

### Text obtained

- URL fetched: `https://www.cisa.gov/sites/default/files/2023-04/minimum-requirements-for-vex-508c.pdf` (HTTP 200, 1,047,967 bytes; 20 pages; converted to text with `pdftotext`).
- Sections read: all of it (1.0 to 4.3 and Annex A). Figures 1 and 2 are images and were not read.

### Entities represented

VEX document, VEX statement, product, subcomponent, vulnerability, status, author, supplier.

> "A VEX document is a container object holding one or more VEX statements (2.3)." — 2.1

> "A VEX statement is a declaration that MUST convey a single [status] that applies to a single [vul_id] for one or more [product_id]s." — 2.3

> "The term “product” as used in this document means “a unit of software as defined by a supplier or author.”" — 3.6.1

### Relations and statuses, with exact names and definitions

> "[status] MUST be one of the following values, some of which have further requirements:" — 2.7.1

The values listed are "not_affected", "affected", "fixed", "under_investigation".

- Not affected

> "No remediation or mitigation is required. The vulnerability does not affect the listed [product_id]s." — 2.7.1.1

- Affected

> "Actions are recommended by [author] to remediate, mitigate, or otherwise address [vul_id]. The vulnerability affects the listed [product_id]s." — 2.7.1.2

> "For status “affected”, a VEX statement MUST include one [action_statement] that SHOULD describe actions to remediate or mitigate [vul_id]." — 2.7.1.2.1

- Fixed

> "The listed [product_id]s contain fixes for [vul_id]." — 2.7.1.3

- Under investigation

> "The [author] of the VEX statement or other relevant parties are investigating and have not yet declared a final [status]." — 2.7.1.4

> "It is expected that [status] “under_investigation” will change once the investigation has reached a conclusion." — 2.7.1.4

### Who makes the statement, about whose artefact, and when

> "VEX documents can be authored by the supplier of the software or by a third party." — 1.0

> "[author] indicates the author of the VEX document. The [author] is responsible for the content of the VEX document." — 2.2.3

> "[author] MUST be an individual or organization. To describe tools or other mechanisms used to generate VEX content, consider [tooling]." — 2.2.3

> "[author_role] MAY use the “category of publisher” roles defined by CSAF 2.0: coordinator, discoverer, other, translator, user, vendor." — 2.2.4

Signing:

> "VEX documents and statements SHOULD be signed. VEX documents and statements MAY be encrypted. VEX documents SHOULD cryptographically associate [author] with the identity of the signer." — 3.3

> "It is important to have authentic (and accurate) VEX information. This largely relies on the identity of the VEX [author]." — 3.5

When: documents and statements each carry a first-issued and a last-updated timestamp (2.2.6, 2.2.7, 2.4.3, 2.4.4).

> "A VEX statement MUST provide the date and time that the VEX statement was first issued." — 2.4.3

### What a `not_affected` statement must contain

> "For [status] “not_affected”, if [justification] is not provided, then a VEX statement MUST provide an [impact_statement] that further explains how or why the listed [product_id]s are “not_affected” by [vul_id]." — 2.7.1.1.1

> "For [status] “not_affected”, a VEX statement SHOULD provide [justification]. If [justification] is not provided then [impact_statement] MUST be provided." — 2.7.1.1.3

### The justification list, quoted in full

> "“Component_not_present”" / "The vulnerable [subcomponent_id] is not included in [product_id]." — 2.7.1.1.3.1

> "The vulnerable [subcomponent_id] is included in [product_id] but the vulnerable code is not present. Typically, this case occurs when source code is configured or built in a way that excludes the vulnerable code." — 2.7.1.1.3.2 “Vulnerable_code_not_present”

> "The vulnerable code (likely in [subcomponent_id]) cannot be executed due to the way it is used by [product_id]. Typically, this case occurs when [product_id] includes the vulnerable code but does not call or otherwise use it." — 2.7.1.1.3.3 “Vulnerable_code_not_in_execute_path”

> "The vulnerable code is present and used by [product_id] but cannot be controlled by an attacker to exploit the vulnerability." — 2.7.1.1.3.4 “Vulnerable_code_cannot_be_controlled_by_adversary”

> "[product_id] includes built-in protections or features that prevent exploitation of the vulnerability. These built-in protections cannot be subverted by the attacker and cannot be configured or disabled by the user." — 2.7.1.1.3.5 “Inline_mitigations_already_exist”

> "These mitigations completely prevent exploitation based on known attack vectors." — 2.7.1.1.3.5

### Limits of a justification

The CISA text read does not contain the "difficult to prove conclusively" sentences that appear in OpenVEX. It does say the list is not closed:

> "this document does not contain an exhaustive list of status justifications, and future work may contain new status justifications as demand arises" — 4.2

### Does absence of a statement have a defined meaning?

Yes: absence implies nothing.

> "VEX does not specify, assume, or imply any default status that is not explicitly provided in VEX statements. VEX information may be incomplete." — 2.0

> "VEX does not require an author to provide a complete and comprehensive list of all products or components from a supplier or known to exist in the universe." — 2.0

### Can a status later change, and how?

Yes, by issuing a changed statement with an incremented version and updated timestamp.

> "[statement_version] MUST be incremented when any content within the VEX statement changes." — 2.4.2

> "[doc_version] MUST be incremented when any content within the VEX document changes, including content in VEX statements contained within the VEX document." — 2.2.2

> "If status or other VEX information changes for a subset of products, additional VEX statements MUST be created for the respective subset." — 3.1.2

### Does anything propagate automatically from an upstream change to downstream artefacts?

Not addressed as a mechanism; exchange and change tracking are explicitly left out.

> "This document does not specify how or when to exchange or track changes to VEX information. Timestamps and versions of VEX documents, VEX statements, and other elements are intended to support change notification and tracking." — 3.4

### Is the relationship between artefacts kept separate from the assessment of impact?

Yes. Inclusion of a subcomponent and the status of the product are distinct assertions, and they may differ.

> "A VEX statement asserts the [status] of [product_id] with respect to [vul_id]. A VEX statement MAY also convey that [subcomponent_id] is included in [product_id]." — 2.5.2

> "A common VEX use case is to convey that [subcomponent_id] is “affected” by [vul_id] while [product_id] is “not_affected” by [vul_id]." — 2.5.2

### Granularity

Product, component, subcomponent, or sets of these; identification is left open.

> "[product_id] and [subcomponent_id] MAY be URIs, URLs, hashes, commit IDs, versions, version ranges, dates, date ranges, or any other identification system." — 2.5

> "This document does not specify how to define sets of products or components, nor does VEX specify how to define version ranges." — 3.1.2

### What the document says it does not establish

> "This document does not represent official CISA policy, nor does the document impose or mandate compliance." — 1.1

> "The drafting of this document did not follow a formal standards development process." — 1.1

> "It is expected that vulnerability identification systems are external to and maintained separately from VEX." — 2.6.1

---

## 2b. OASIS CSAF 2.0, Profile 5: VEX

### Text obtained

- URL fetched: `https://docs.oasis-open.org/csaf/csaf/v2.0/os/csaf-v2.0-os.html` (HTTP 200, 414,858 bytes; title "Common Security Advisory Framework Version 2.0").
- Sections read: 4.5 "Profile 5: VEX"; 3.2.3.5 "Flags"; 3.2.3.9 "Product Status"; 3.2.3.12 and 3.2.3.12.1 "Remediations" and "Category"; 3.2.1.8.1 "Publisher - Category"; 3.2.1.12.6 and 3.2.1.12.7 "Tracking - Revision History" and "Status"; two sentences of 3.2.2.4 "Relationships". The rest of the document was not read.

### Entities represented

A CSAF document with a product tree, a list of vulnerabilities, and per-vulnerability lists of product identifiers under each status.

> "The main purpose of the VEX format is to state that and why a certain product is, or is not, affected by a vulnerability." — 4.5

### Statuses, with exact names and definitions

The VEX profile requires at least one of `fixed`, `known_affected`, `known_not_affected`, `under_investigation` under `/vulnerabilities[]/product_status` (4.5). Section 3.2.3.9 defines eight properties in all: `first_affected`, `first_fixed`, `fixed`, `known_affected`, `known_not_affected`, `last_affected`, `recommended`, `under_investigation`.

> "represents that these versions are known not to be affected by the vulnerability. No remediation is required regarding this vulnerability." — 3.2.3.9, `known_not_affected`

> "represents that these versions are known to be affected by the vulnerability. Actions are recommended to remediate or address this vulnerability." — 3.2.3.9, `known_affected`

> "represents that these versions contain a fix for the vulnerability but may not be the recommended fixed versions." — 3.2.3.9, `fixed`

> "represents that it is not known yet whether these versions are or are not affected by the vulnerability. However, it is still under investigation - the result will be provided in a later release of the document." — 3.2.3.9, `under_investigation`

### What must accompany each status

> "an impact statement SHALL exist as machine readable flag in /vulnerabilities[]/flags or as human readable justification in /vulnerabilities[]/threats" — 4.5 (for `known_not_affected`)

> "additional product specific information SHALL be provided in /vulnerabilities[]/remediations as an action statement" — 4.5 (for `known_affected`)

> "The use of the categories no_fix_planned and none_available for an action statement is permitted." — 4.5

> "all products with the status known_not_affected MUST have an impact statement and all products with the status known_affected MUST have additional product specific information" — 4.5

No accompanying element is required for `fixed` or `under_investigation` in the profile text read.

### Justification flags (3.2.3.5)

Valid labels: `component_not_present`, `inline_mitigations_already_exist`, `vulnerable_code_cannot_be_controlled_by_adversary`, `vulnerable_code_not_in_execute_path`, `vulnerable_code_not_present`.

> "component_not_present: The software is not affected because the vulnerable component is not in the product." — 3.2.3.5

> "vulnerable_code_not_present: The product is not affected because the code underlying the vulnerability is not present in the product." — 3.2.3.5

> "However, vulnerable code is used in such a way that an attacker cannot mount any anticipated attack." — 3.2.3.5, `vulnerable_code_cannot_be_controlled_by_adversary`

> "vulnerable_code_not_in_execute_path: The affected code is not reachable through the execution of the code, including non-anticipated states of the product." — 3.2.3.5

> "inline_mitigations_already_exist: Built-in inline controls or mitigations prevent an adversary from leveraging the vulnerability." — 3.2.3.5

A flag can carry its own date:

> "contains the date when assessment was done or the flag was assigned" — 3.2.3.5, `date`

### Who makes the statement

The publisher of the document, whose category is one of `coordinator`, `discoverer`, `other`, `translator`, `user`, `vendor` (3.2.1.8.1). A non-vendor can therefore publish.

> "The value user indicates anyone using a vendor’s product." — 3.2.1.8.1

Signing: not addressed in the sections read.

### Change over time

> "holds one revision item for each version of the CSAF document, including the initial one" — 3.2.1.12.6

> "“Final” status is an indication only, and does not preclude updates." — 3.2.1.12.7

> "This is extremely useful for downstream vendors to constantly inform the end users about ongoing investigation." — 3.2.1.12.7, `interim`

### Propagation; separation of relationship and impact; granularity

- Propagation from upstream to downstream: not addressed in the sections read, beyond the sentence on "downstream vendors" quoted above, which describes informing and more frequent retrieval.
- Separation: component relationships live in the product tree (`/product_tree/relationships`), statuses under each vulnerability. Only two sentences of the relationships section were read:

> "The value default_component_of indicates that the entity labeled with one Product ID (e.g. CSAFPID-0001) is a default component of an entity with another Product ID (e.g. CSAFPID-0002)." — 3.2.2.4

- Granularity: product identifiers and product groups. Flags, threats and remediations each apply to listed product IDs or group IDs (3.2.3.5, 4.5).

### What it says it does not establish

Not addressed in the sections read.

---

## 3. C2PA, "Content Credentials: C2PA Technical Specification", version 2.5

### Text obtained

- `https://spec.c2pa.org/` redirects to `https://spec.c2pa.org/specifications/`, whose own redirect points to version 2.5. URL fetched and read: `https://spec.c2pa.org/specifications/specifications/2.5/specs/C2PA_Specification.html` (HTTP 200, 1,468,438 bytes). The document's version history heading reads "2.5 - October 2026".
- Version 2.2 was also downloaded first, by mistake; nothing below is taken from it.
- Sections read: 1.1 to 1.3.2; 2.1 (all); 2.2.3 to 2.2.8; 2.3.1 to 2.3.17; 8.1; 8.8; 8.9; 10.1; the field descriptions for `created_assertions`, `gathered_assertions` and `redacted_assertions` in 10.2.2; 11.1 to 11.4; 12.2.2.9; 12.3.4; 13.1 to 13.3.6; the first paragraphs of 13.5.2; one paragraph of 14.2.1; 14.10.2; 14.10.3; 14.11.1; 14.11.2; 14.11.3.1 to 14.11.3.3; 16.5 opening, 16.5.1 to 16.5.5; 16.5.11; 16.5.12.1; the start of 16.5.13.1; three paragraphs of 16.5.13.4.1; 16.9.2.1, the start of 16.9.2.2, and 16.9.2.2.3. Single sentences found by search were read in 14.10.4, 16.4.1.1, 16.4.1.4.2, 16.4.1.4.8 and 16.4.1.11.
- The specification is long (about 13,500 lines as converted). Most of it was not read; see section 6.

### Entities represented

Asset, derived asset, composed asset, assertion, claim, claim signature, manifest, manifest store, ingredient, signer, claim generator, validator.

> "A file or stream of data containing digital content, asset metadata and optionally, a C2PA Manifest." — 2.2.3 Asset

> "A data structure which represents a statement either made (or "created") by the signer or simply gathered at claim generation-time, concerning the asset." — 2.3.1 Assertion

> "A digitally signed and tamper-evident data structure that references a set of assertions, concerning an asset, and the information necessary to represent the content binding." — 2.3.3 Claim

> "The digital signature on the claim created using the private key owned by a signer." — 2.3.4 Claim signature

> "A C2PA Manifest is a container that bundles together an assertion store holding those assertions, a claim that hashes the assertions and provides information about the claim generator, and a claim signature over that claim." — 11.1

> "A derived asset is an asset that is created by starting from an existing asset and performing actions to it that modify its digital content." — 2.2.4

> "A composed asset is an asset that is created by building up a collection of multiple parts or fragments of digital content (referred to as ingredients) from one or more other assets." — 2.2.6

### Relations and statuses, with exact names and definitions

Ingredient:

> "an asset used in the creation of, or otherwise related to, the asset described by the manifest - together with its relationship to that asset and a reference to its own provenance data" — 16.5

Ingredient relationships (Table 6, 16.5.3):

> "The current asset is a derived asset or asset rendition of this ingredient. This relationship value is also used with update manifests." — 16.5.3, `parentOf`

> "The current asset is composed of multiple parts, this ingredient being one of them." — 16.5.3, `componentOf`

> "This ingredient was used as input to a computational process, such as an AI/ML model, that led to the creation or modification of this asset." — 16.5.3, `inputTo`

Update manifests:

> "In a workflow where additional assertions need to be added to an existing C2PA Manifest, but no changes are made to the digital content or other data covered by content bindings, an Update Manifest should be used." — 11.3.3

> "The Update Manifest shall contain exactly one c2pa.ingredient.v3 assertion" — 11.3.3

The same sentence requires that ingredient to point at the manifest being updated and to have the relationship `parentOf`. Actions permitted in an update manifest are limited to `c2pa.edited.metadata`, `c2pa.opened`, `c2pa.published`, `c2pa.redacted` (11.3.3), for this stated reason:

> "The reason for these requirements is that an action field outside of this list or a thumbnail implies changes to the digital content." — 11.3.3

Redaction:

> "Assertions that are present in an asset-embedded manifest may be removed from that asset’s manifest when the asset is used as an ingredient. This process is called redaction." — 8.8

> "a record that something was removed shall be added to the claim in the form of a URI reference to the redacted assertion in the redacted_assertions field of the claim" — 8.8

> "Because each assertion’s URI reference includes the assertion label, it is also known what type of information (e.g., thumbnail, metadata, etc.) was removed." — 8.8

> "Claim generators shall not redact assertions with a label of c2pa.actions or c2pa.actions.v2 as this assertion type represents essential information in understanding the history of an asset." — 8.8

> "A claim’s redacted_assertions field shall never include a JUMBF URI to any of its own assertions." — 14.10.2

> "When using a c2pa.redacted action, the reason field shall contain the rationale for the redaction." — 16.4.1.4.2

Assertions are not edited in place:

> "they cannot be modified once made as part of a claim" — 8.1

Validation states of a manifest are `Well-Formed`, `Valid`, `Trusted` (13.3.2); an asset can be a "Valid asset" (13.3.3).

> "Any Trusted manifest is also Valid, and any Valid manifest is also Well-Formed." — 13.3.2

### Who makes the statement, about whose artefact, and when

The signer, through a claim generator, about an asset.

> "The credential holder of a private key that is used to sign the claim. The signer is identified by the subject of the credential." — 2.1.3 Signer

> "This claim is digitally signed by the claim generator on behalf of the signer, using the signer’s signing credential, producing the claim signature." — 1.3

> "is not the Signer itself and thus does not assume responsibility for the content of the Claim or Assertions" — 2.1.2 Claim generator (note)

Which assertions the signer answers for:

> "All created_assertions are attributed to the signer as the Trust Model is rooted in the trust of the signer." — 10.2.2

> "the claim generator is declaring that the assertion is part of the claim, but it was not sourced from the claim generator and is not attributed to the signer" — 10.2.2 (on `gathered_assertions`)

Can a third party make it? A later actor can add an update manifest or a new manifest that takes the earlier asset as an ingredient, and can redact assertions in ingredient manifests:

> "Assertions can be redacted from ingredient assets at any point in the final asset’s provenance history, and not necessarily by the claim generator that first uses an ingredient asset as an ingredient." — 14.10.2

The sections read do not say who is permitted to add an update manifest; no restriction to the original signer was found in 11.3.3.

When:

> "A claimed time of signing specifically records the time (or interval) of signing, as claimed by the signer. It is not independently authoritative." — 8.9

> "A trusted time stamp contains evidence from a Time-Stamping Authority (TSA) about the data submitted to that TSA." — 8.9

### What the claim signature does and does not attest

It gives tamper evidence and ties the claim to a signer's credential; trust decisions rest on the signer's identity.

> "The basis of making trust decisions in C2PA, our trust model, is the identity of the signer associated with the cryptographic signing key used to sign a claim in a C2PA Manifest." — 1.3.1

> "This means that copying or linking a C2PA Manifest to a different asset is detectable and will fail validation." — 11.1

It does not decide whether assertions are true; that is left to the consumer.

> "the consumer (who is not specified in the trust model), who uses the identity of the signer, along with other trust signals, to decide whether the assertions made about an asset are true" — 13.1

> "the signer is not responsible for the accuracy of a GPS location appearing in EXIF metadata, even if that metadata is covered by the hard binding" — 12.2.2.9

> "A property of digital content comprising a set of facts (such as the provenance data and hard bindings) that can be cryptographically verified as not having been tampered with." — 2.3.11 Authenticity

### Does anything propagate automatically from an upstream change to downstream artefacts?

What carries forward is the upstream provenance data and a recorded validation result, at the moment the downstream asset is made.

> "Each time an asset is changed, the existing provenance of the asset is preserved, with each new change being added to the provenance." — 1.1

> "When a claim generator adds an ingredient asset via an ingredient assertion, it shall act as a validator, and perform the full validation algorithm described in this section on the ingredient." — 14.2.1

> "shall be copied by the claim generator into the asset’s C2PA Manifest Store" — 16.5.12.1 (on validated manifests of an ingredient)

> "an explicit statement by the claim generator that an actor has acknowledged validation errors in the ingredient’s C2PA Claim itself and has chosen to proceed with incorporating the ingredient" — 16.5.13.4.1

> "The validator shall recursively validate all ingredient manifests in the asset" — 14.11.3.3

So, in the sections read, what propagates downstream is (a) copies of the ingredient's manifests, (b) the validation status codes recorded when the ingredient was added, and (c) a duty on later validators to re-validate ingredient manifests and report differences from the recorded results (14.11.3.3). These are validation statuses about the integrity of provenance data, not statements about the truth of content.

Propagation in the other direction in time — a change made to an upstream asset after a downstream asset has been produced reaching that downstream asset — is not addressed in the sections read. An update manifest attaches to the asset it updates; nothing read says that existing derived assets are notified or altered.

### Is the relationship between artefacts kept separate from the assessment of impact?

The relationship is a required, separate field of the ingredient assertion:

> "When adding an ingredient, its relationship to the current asset shall be described." — 16.5.3

The only assessment stored beside it in the sections read is the validation result (`validationResults`), which concerns whether the ingredient's manifest validated. The sections read define no status equivalent to "affected / not affected" describing what a change or defect in an ingredient means for the asset built from it. Not addressed.

### Granularity

Whole asset by default; portions are possible for bindings and for assertions through regions of interest, including time ranges.

> "One or more cryptographic hashes that uniquely identifies either the entire asset or a portion thereof." — 2.3.13 Hard binding

> "a given assertion, such as an actions assertion, may only be relevant to a specific portion of an asset as opposed to the entire asset" — 16.9.2.1

> "describe a temporal range, a spatial range, a frame range, a textual range or a combination of them" — 16.9.2.2

> "Temporal ranges are described using a time object, which represents a range from a starting time to an ending time. Times are normally described using a value that is relative to the start of the media." — 16.9.2.2.3

> "While the specification allows for specifying a combination of ranges, it is not defined how a Manifest Consumer will use them." — 16.9.2.2 (note)

Redaction operates on whole assertions (8.8), not on parts of an assertion.

### What the specification says it does not establish

> "C2PA specifications DO NOT provide value judgements about whether a given set of provenance data is 'good' or 'bad,' merely whether the assertions included within can be validated as associated with the underlying asset, correctly formed, and free from tampering." — 1.2

> "Any asset metadata outside of this specific mechanism, whether included in hard bindings or not, is not attributed to the signer by this specification." — 12.2.2.9

The consumer, not the specification, decides "whether the assertions made about an asset are true" (13.1, quoted above).

---

## 4. W3C PROV-DM: The PROV Data Model (W3C Recommendation, 30 April 2013)

### Text obtained

- URL fetched: `https://www.w3.org/TR/prov-dm/` (HTTP 200, 271,572 bytes).
- Sections read: 1 (opening paragraphs); 2.1.1 (opening); 2.1.2; 2.1.3 (opening); 2.2.2; 4.3; 5.1.1; 5.1.3 (opening); 5.1.8; 5.2 and 5.2.1 to 5.2.4; 5.3.2; 5.3.5; 5.4.1; 5.4.2 (opening); 5.5.1; 5.5.2; 7. Every line of the document containing "invalidat" was also listed by search and read.
- The companion document PROV-CONSTRAINTS was not fetched.

### Entities represented

Entities, activities and agents, and relations among them; a bundle is a set of provenance descriptions that is itself an entity.

> "is a physical, digital, conceptual, or other kind of thing with some fixed aspects; entities may be real or imaginary" — 5.1.1 Entity

> "An agent is something that bears some form of responsibility for an activity taking place, for the existence of an entity, or for another agent's activity." — 2.1.3

> "A bundle is a named set of provenance descriptions, and is itself an entity, so allowing provenance of provenance to be expressed." — 2.2.2

### Relations, with exact names and definitions

Derivation, `wasDerivedFrom(id; e2, e1, a, g2, u1, attrs)`:

> "is a transformation of an entity into another, an update of an entity resulting in a new one, or the construction of a new entity based on a pre-existing entity" — 5.2.1

Revision, `prov:Revision`:

> "is a derivation for which the resulting entity is a revised version of some original" — 5.2.2

> "The implication here is that the resulting entity contains substantial content from the original." — 5.2.2

Quotation, `prov:Quotation`:

> "is the repeat of (some or all of) an entity, such as text or image, by someone who may or may not be its original author" — 5.2.3

Primary source, `prov:PrimarySource`:

> "refers to something produced by some agent with direct experience and knowledge about the topic, at the time of the topic's study, without benefit from hindsight" — 5.2.4

> "It is also important to note that a given entity might be a primary source for one entity but not another. It is the reason why Primary Source is defined as a relation as opposed to a subtype of Entity." — 5.2.4

> "the determination of primary sources can be up to interpretation, and should be done according to conventions accepted within the application's domain" — 5.2.4

The three subtypes are expressed as a `prov:type` attribute on a `wasDerivedFrom` relation (examples 31 to 33). PROV defines no attributes specific to any of them (5.2.2 to 5.2.4).

Invalidation, `wasInvalidatedBy(id; e, a, t, attrs)`:

> "is the start of the destruction, cessation, or expiry of an existing entity by an activity. The entity is no longer available for use (or further invalidation) after invalidation." — 5.1.8

> "Entities have a duration. Generation marks the beginning of an entity, whereas invalidation marks its end." — 5.1.8

> "an entity attribute is changing: e.g. the traffic light changed from green to red" — 5.1.8 (one of five listed reasons a lifetime can end)

> "there may be an "offer voucher" that still exists, but it is no longer valid" — 5.1.8

> "While each of id, activity, time, and attributes is OPTIONAL, at least one of them MUST be present." — 5.1.8

Influence, `wasInfluencedBy`:

> "is a generic dependency of o2 on o1 that signifies some form of influence of o1 on o2" — 5.3.5

Attribution, `wasAttributedTo`:

> "is the ascribing of an entity to an agent" — 5.3.2

### Who makes the statement, about whose artefact, and when

PROV-DM describes; it does not fix who the describer is. Provenance descriptions can themselves be attributed by placing them in a bundle and describing the bundle.

> "PROV allows for multiple sources to provide the provenance of a subject." — 4.3

> "these bundles must be seen as entities, and all PROV constructs are now available to express their provenance" — 4.3

A third party can therefore describe someone else's entity. Signing: the words "signature", "signed" and "cryptographic" do not occur in the fetched text.

When: generation and invalidation each take an optional time.

> "the time at which the entity was completely created" — 5.1.3 (`time` of a generation)

> "the time at which the entity began to be invalidated" — 5.1.8 (`time` of an invalidation)

### What invalidation implies for derived entities

Not addressed in PROV-DM. Every occurrence of "invalidat" in the fetched document was read; none states any consequence of an entity's invalidation for entities derived from it. Invalidation is defined only as the end of the invalidated entity's own lifetime, and the listed reasons (destroyed, consumed, expired, time limited, attribute changing) concern that entity alone.

### Does anything propagate automatically from an upstream change to downstream artefacts?

Not addressed. The model records that a derivation exists and leaves its conditions open:

> "PROV does not attempt to specify the conditions under which derivations exist; rather, derivation is considered to have been determined by unspecified means." — 2.1.2

> "If an artifact was used by an activity that also generated a new artifact, it does not always follow that the second artifact was derived from the first." — 2.1.2

The text frames primary-source links as something a reader can use to investigate, which is an activity for a person or application, not a propagated status:

> "it is important for secondary sources to reference those primary sources from which they were derived, so that their reliability can be investigated" — 5.2.4

### Is the relationship between artefacts kept separate from the assessment of impact?

PROV-DM has the relationship (derivation and its subtypes) and has invalidation of a single entity. It defines no construct for assessing the impact of one entity's change on another in the sections read. Not addressed. The alternate relation carries an explicit note that it licenses little inference:

> "in reasoning, only states that the two alternate entities respectively fix some aspects of some common thing" — 5.5.2

### Granularity

Whole entities. A part can be addressed only by naming it as an entity in its own right, as example 32 does for a quoted paragraph (`dm:bl-dagstuhl`). Quotation covers "some or all of" an entity (5.2.3, quoted above). PROV-DM defines no selector for a passage or time range in the sections read.

### What the specification says it does not establish

It does not establish that descriptions are sensible or valid, nor when a derivation holds.

> "with this data model, it is also possible to compose descriptions that would not make sense" — 7

Derivation is "determined by unspecified means" (2.1.2, quoted above). The introduction says provenance "can help those users to make trust judgements" (section 1); it does not say PROV makes them.

---

## 5. W3C Web Annotation Data Model (W3C Recommendation, 23 February 2017)

### Text obtained

- URL fetched: `https://www.w3.org/TR/annotation-model/` (HTTP 200, 284,185 bytes).
- Sections read: 1 (opening) and 1.1; 1.3 and 1.3.1; 2; 3.1; 3.2.3; 3.3.1; 3.3.2; 3.3.5; 3.3.7; 4 (opening and model); 4.2; 4.2.1 with example 20; 4.3 (opening and model); 4.3.1; the table in Appendix A.
- The Media Fragments specification that FragmentSelector points to was not fetched.

### Entities represented

Annotation, Body, Target, SpecificResource, Selector, State, Agent, Motivation.

> "An Annotation is a rooted, directed graph that represents a relationship between resources." — 2

> "The content of the Body resources is related to, and typically "about", the content of the Target resources." — 2

> "Annotations have 0 or more Bodies." / "Annotations have 1 or more Targets." — 2

### Relations, with exact names and definitions

Motivations defined in 3.3.5: `assessing`, `bookmarking`, `classifying`, `commenting`, `describing`, `editing`, `highlighting`, `identifying`, `linking`, `moderating`, `questioning`, `replying`, `tagging`.

> "The Motivation for an Annotation is a reason for its creation, and might include things like Replying to another annotation, Commenting on a resource, or Linking to a related resource." — 3.3.5

> "The motivation for when the user intends to assess the target resource in some way, rather than simply make a comment about it." — 3.3.5, `assessing`

> "The motivation for when the user intends to describe the Target, as opposed to (for example) a comment about it." — 3.3.5, `describing`

> "The motivation for when the user intends to request a change or edit to the Target resource. For example an Annotation that requests a typo to be corrected." — 3.3.5, `editing`

> "The motivation for when the user intends to assign some value or quality to the Target." — 3.3.5, `moderating`

> "The motivation for when the user intends to ask a question about the Target. For example to ask for assistance with a particular section of text, or question its veracity." — 3.3.5, `questioning`

> "The motivation for when the user intends to reply to a previous statement, either an Annotation or another resource." — 3.3.5, `replying`

> "There SHOULD be exactly 1 motivation for each Annotation, and MAY be 0 or more than 1." — 3.3.5

A `purpose` plays the same role for a single textual body (3.3.5).

### Selectors for time-based media

> "A Selector is used to describe how to determine the Segment from within the Source resource." — 4.2

> "A resource which describes the Segment through the use of the fragment component of an IRI." — 4.2.1, `FragmentSelector`

> "The relationship between the FragmentSelector and the specification that defines the syntax of the IRI fragment in the value property." — 4.2.1, `conformsTo`

Example 20 selects a time range in a video with `"type": "FragmentSelector"`, `"conformsTo": "http://www.w3.org/TR/media-frags/"`, `"value": "t=30,60"`. The accompanying note says:

> "the IRI from the example below would be http://example.org/video1#t=30,60" — 4.2.1 (note)

In the Appendix A table, the row "Video (video/*)" marks the Fragment and SVG selectors as relevant, CSS, XPath, Text Quote and Text Position as not relevant, and Data Position with "?". The table has no separate audio row. The conformance meaning of a tick:

> "A conforming implementation MUST implement that particular combination if it handles the corresponding media type." — 1.3.1

Cautions the text gives about bare fragment IRIs:

> "annotation systems may not discover annotations with fragment components when searching by means of the IRI without the fragment" — 3.2.3

> "It is RECOMMENDED to use FragmentSelector as a consistent method compatible with other means of describing SpecificResources, rather than using the IRI with a fragment directly." — 4.2.1

Versions of a changing target are handled by a State, separately from the Selector:

> "Web resources change over time, and a State might be used to describe how to recover the intended previous version." — 4.3

> "A Time State resource records the time at which the resource is appropriate for the Annotation, typically the time that the Annotation was created and/or a link to a persistent copy of the current version." — 4.3.1

> "States MUST be processed before processing Selector or Style information." — 4.3

### Who makes the statement, about whose artefact, and when

> "The agent responsible for creating the resource. This may be either a human, an organization or a software agent." — 3.3.1, `creator`

> "There SHOULD be exactly 1 creator relationship for Annotation and Body, but MAY be 0 or more than 1, as the resource's creator may wish to remain anonymous, or multiple agents may have worked together on it." — 3.3.1

> "The time at which the resource was created." — 3.3.1, `created`

> "The datetime MUST be a xsd:dateTime with the UTC timezone expressed as "Z"." — 3.3.1

> "The agent responsible for generating the serialization of the Annotation." — 3.3.1, `generator`

> "The time at which the resource was modified, after creation." — 3.3.1, `modified`

Agent classes are `Person`, `Organization`, `Software` (3.3.2).

Third parties: the model is built for a party other than the target's owner to annotate it; the use case in 3.1 has a person's post annotating "a particular web page", and nothing read restricts annotation to the target's owner. Signing: the words "signature", "signed" and "cryptographic" do not occur in the fetched text. Attribution is by the `creator` property only, and it is optional.

> "The creator of the Annotation is also useful for determining the trustworthiness of the Annotation." — 3.3.1

### Does anything propagate automatically from an upstream change to downstream artefacts?

Not addressed. The model provides `modified` for the annotation itself, a State for pinning the version of a target, and `canonical` / `via` for tracking copies of an annotation:

> "In order to track the provenance of the Annotation and other related resources, it is possible to record additional IRIs that also identify the resource." — 3.3.7

Nothing in the sections read says what happens to an annotation when its target changes, or to anything built on an annotation when the annotation changes.

### Is the relationship between artefacts kept separate from the assessment of impact?

The model has one relationship (body is "about" target) qualified by a motivation. An assessment is expressed as an annotation with a motivation such as `assessing`, `questioning` or `moderating`; there is no fixed status vocabulary. The link (target, selector) and the reason (motivation) are separate properties:

> "the "why" rather than the "who" and "when" described in the previous sections" — 3.3.5

A status of the "affected / not affected" kind: not addressed.

### Granularity

Whole resource, or a segment of it: a time range, spatial region, text range and others, through a SpecificResource with a Selector.

> "The Target or Body resource may be a specific segment of the resource." — 2

> "Many Annotations refer to part of a resource, rather than all of it, as the Target. We call that part of the resource a Segment (of Interest)." — 4.2

### What the specification says it does not establish

> "The properties of external resources, such as Bodies and Targets, included in the Annotation document are intended as hints to the client, and are not to be considered authoritative information." — 2

> "inferencing and other graph-based queries are explicitly not a priority for optimization in the design of the model" — 1.1

The model says nothing in the sections read about whether a body is true of its target.

---

## 6. Not read / uncertain

Not read.

- CISA "Vulnerability Exploitability eXchange (VEX) - Status Justifications" (June 2022) and "VEX - Use Cases" (April 2022). Both are cited by the texts read as the fuller source for the justification labels and for multi-product cases. Any further wording on how hard each justification is to prove would be there; it was not fetched.
- OpenVEX companion files (`JSON-LD.md`, OPEV-0014, OPEV-0015) and the JSON-LD context.
- CSAF 2.0 outside the sections listed in 2b, including the rest of the product tree section, the threats property that the VEX profile refers to, and everything after section 5.1. Whether CSAF sets signing or distribution requirements elsewhere was not checked.
- C2PA 2.5: most of the specification. In particular not read: section 10.3 (creating a claim, including 10.3.2.1 "Adding Assertions and Redactions"); section 12 other than 12.2.2.9 and 12.3.4; 13.4 and 13.5 beyond the first paragraphs of 13.5.2; section 14 other than the parts listed; section 15 (live media); 16.4.1 (actions) other than single sentences; 16.5.6 to 16.5.10 and most of 16.5.13; 16.9.1; Appendix B and the separate C2PA documents it names (Security Considerations, Harms Modelling, Explainer, guidance documents); Appendices D, E, F, G.
- W3C PROV-CONSTRAINTS, PROV-O and PROV-N. Any inference rules about invalidation and derivation would be in PROV-CONSTRAINTS, which was not fetched.
- W3C Media Fragments URI 1.0 (the syntax of `t=30,60`), the Web Annotation Vocabulary and the Web Annotation Protocol.
- Web Annotation Data Model sections 3.2.1, 3.2.2, 3.2.4 to 3.2.7, 3.3.3, 3.3.4, 3.3.6, 4.1, 4.2.2 to 4.2.9, 4.3.2, 4.3.3, 4.4 to 4.6, section 5 and Appendices B to G.

Uncertain.

- OpenVEX: whether a third party may author statements is not stated in the OpenVEX file itself. The CISA document says a VEX document can be authored "by a third party" (1.0); OpenVEX states that it meets that document's requirements but does not repeat the sentence.
- OpenVEX: the `action_statement` row is marked not required while its description says MUST; the `not_affected` label row names only `justification` while the field table allows `impact_statement` instead. These were recorded as found, not resolved.
- OpenVEX: the file on the `main` branch was read on 22 Nov 2026. It carries the title "v0.2.0"; its "Revisions" table ends at 2023-07-18 and mentions a bump to "v0.0.2". No tagged release was compared.
- C2PA: the statement above that nothing reaches already-produced downstream assets when an upstream asset later receives an update manifest or redaction rests on the sections read only. Sections 10.3, 14.5 and 16.5.13 in full might bear on it.
- C2PA: who is permitted to add an update manifest or perform a redaction was not found stated as a restriction in the sections read; this is an absence in a partial reading, not a finding that there is no restriction.
- C2PA: whether a failed ingredient validation causes the containing manifest to be rejected, or is only reported, was not determined. Section 14.11.3.3 was read as far as the start of 14.11.3.3.1; the detailed methods after that were not.
- CSAF: no statement about signing or about absence of a status was found, but only a small part of the document was read.
- PROV-DM: the conclusion that invalidation has no stated consequence for derived entities is based on a search for "invalidat" across the whole fetched document plus a reading of 5.1.8 and 5.2. It does not cover PROV-CONSTRAINTS.
- Text conversion: HTML sources were reduced to plain text by a script, and the CISA PDF by `pdftotext`. Tables, figures and notes may have lost structure. Quotations were checked mechanically against the converted text, not against the rendered pages.
