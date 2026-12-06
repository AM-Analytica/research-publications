## 07 / Limitations and Future Work

### 7.1 Technical Limitations of Generative Engine Optimization

Generative Engine Optimization remains an emerging discipline operating within an evolving and partially observable technological environment.

Unlike conventional software systems, commercial generative search platforms do not generally expose the complete mechanisms governing information retrieval, source selection, answer synthesis, or business recommendations.

Consequently, an external optimization platform cannot establish a deterministic relationship between a particular website modification and its subsequent inclusion within an AI-generated response.

The foundational GEO research demonstrates that content modifications can influence visibility under specific experimental conditions [3]. However, these findings cannot be generalized automatically across industries, geographic markets, commercial search products, or future model configurations.

The proposed AM Analytica framework must therefore operate as an evidence-driven assessment and optimization system rather than a mechanism for controlling generative search outcomes.

A further limitation arises from the variability of generated responses. Identical or semantically equivalent questions may produce different recommendations due to changes in retrieval results, contextual parameters, model behavior, platform experimentation, and external information sources.

Repeated observations can help characterize this variability but cannot eliminate it.

The platform should consequently communicate visibility measurements as observations collected under defined conditions rather than permanent characteristics of a business.

### 7.2 Measurement and Attribution Challenges

The proposed evaluation methodology depends on the availability of representative and reproducible generative search observations.

However, the relationship between programmatic search interfaces and consumer-facing AI experiences remains a significant technical uncertainty.

Search-enabled APIs may differ from consumer-facing applications in their model configurations, retrieval mechanisms, personalization capabilities, geographic settings, and available tools.

Measurements derived from these interfaces must therefore remain distinguishable.

The platform must also recognize limitations in customer-intent sampling. A collection of predefined questions represents only a subset of the potentially relevant discovery scenarios encountered by prospective customers.

Generated intent libraries may introduce selection bias by emphasizing questions that are easier to formulate or evaluate rather than questions that accurately reflect customer demand.

The proposed Generative Visibility Index introduces additional methodological considerations. A composite score can simplify reporting but may conceal weaknesses in individual dimensions, insufficient observation counts, or differences between platforms.

Future research must investigate the stability, interpretability, and commercial relevance of the proposed index before establishing it as a standardized customer-facing measurement.

Attribution presents a separate challenge.

A customer may discover a business through an AI-generated recommendation and subsequently contact that business through a branded search, telephone inquiry, direct website visit, or physical location.

Conventional website analytics may capture only the final observable interaction rather than the complete discovery journey.

Therefore, increased AI visibility cannot automatically be equated with increased customer acquisition, and observed commercial outcomes cannot necessarily be attributed exclusively to GEO interventions.

### 7.3 Dependency on External Search and AI Platforms

The proposed platform operates within an ecosystem controlled by external search engines, AI providers, business directories, and digital information services.

These dependencies introduce risks associated with:

- Changes to API availability and supported functionality.
- Modification of commercial usage restrictions.
- Changes to model behavior and retrieval mechanisms.
- Provider pricing and rate limits.
- Data retention restrictions.
- Changes to attribution and reporting capabilities.
- Product discontinuation.
- Regional availability.

A commercial GEO platform may become operationally dependent on information sources that it does not control.

The risk is particularly significant if the platform's primary value proposition depends on collecting observations from a single external provider.

Google's official search guidance also restricts certain forms of automated querying and manipulative content practices [25]. Accordingly, technical feasibility alone does not establish that a proposed collection mechanism is commercially permissible.

AM Analytica should maintain a versioned integration capability registry and evaluate each external dependency according to its authorization requirements, permitted uses, costs, operational reliability, and measurement limitations.

The proposed architecture should support replacement or suspension of individual integrations without compromising the integrity of historical assessments.

Where reliable programmatic access is unavailable, the platform should use authorized reporting exports, permitted manual observations, or appropriately licensed commercial data providers.

Unsupported collection mechanisms should not be treated as essential production dependencies.

### 7.4 Architectural Complexity and Operational Risk

Although agentic AI provides a plausible framework for coordinating GEO activities, additional autonomy introduces operational and engineering complexity.

Multi-stage reasoning workflows may increase execution time, model inference expenditure, failure rates, and the effort required to investigate unexpected outputs.

Agent-to-agent communication, persistent state, tool authorization, and error recovery also introduce requirements that may not exist in simpler conventional applications.

The proposed platform should therefore avoid treating the number of deployed agents as an indicator of technical maturity.

A deterministic workflow supplemented by a limited number of language-model tasks may provide sufficient capabilities for many initial GEO assessments.

Future architectural decisions should be informed by the comparative evaluation methodology described in Section 06.

Additional agents, infrastructure components, specialized databases, or autonomous planning capabilities should be introduced only when they demonstrate measurable improvements in assessment quality, reliability, scalability, or operational efficiency.

The preferred architecture is the simplest implementation that satisfies validated customer and engineering requirements.

### 7.5 Commercial Risks and Market Uncertainty

The commercial opportunity investigated in this publication remains unvalidated.

Although generative search introduces additional considerations for digital discoverability, it does not necessarily follow that small businesses will allocate separate budgets for GEO services.

Customers may prefer conventional SEO services, digital marketing packages, or existing software products that incorporate AI visibility monitoring.

Established providers already offer relevant GEO and local visibility capabilities. Consequently, the proposed market-entry strategy cannot depend on the assumption that the commercial market lacks competition.

A boutique provider may face challenges involving customer acquisition, limited brand recognition, pricing pressure, customer education, and the availability of specialized human expertise.

The recurring economics of GEO monitoring also depend on the relationship between measurement frequency, data acquisition costs, inference expenditure, and human review requirements.

A service that produces technically sophisticated assessments may remain commercially unsuitable if customers cannot understand the findings, implement the recommendations, or associate the service with meaningful business value.

AM Analytica should therefore investigate whether GEO is best delivered initially as:

- An extension of conventional local SEO services.
- A standalone digital discoverability assessment.
- A recurring monitoring capability.
- A managed optimization service.
- An intelligence component supporting existing marketing agencies.

The initial commercial model should remain flexible until customer purchasing behavior and retention provide stronger evidence of demand.

Geographic specialization should similarly be treated as a bounded market-entry strategy rather than an established competitive advantage.

### 7.6 Ethical Optimization and Information Integrity

An important distinction exists between improving the accessibility and accuracy of business information and attempting to manipulate generative search systems.

GEO interventions should improve the quality, completeness, accessibility, and usefulness of information available to customers and information retrieval systems.

They should not introduce misleading claims or manufacture artificial signals of authority.

The proposed platform must explicitly prohibit:

- Fabricated customer reviews and testimonials.
- Invented professional qualifications or certifications.
- Misleading geographic service information.
- Unsupported commercial and performance claims.
- Artificial citations and references.
- Deceptive competitor comparisons.
- Mass publication of substantially duplicated content.
- Content designed primarily to manipulate AI-generated recommendations.

Google's search policies identify scaled content abuse and manipulative practices as potential violations of search quality requirements [25].

Canadian competition authorities have also warned that misleading online reviews, including undisclosed reviews originating from employees, may create liability under deceptive marketing provisions [26].

These considerations reinforce the importance of maintaining verified business knowledge and human authorization as foundational architectural requirements.

The objective of GEO should be improved discoverability through trustworthy information, not increased visibility at the expense of factual accuracy or customer welfare.

### 7.7 Privacy and Regulatory Considerations

The proposed platform may process publicly accessible business information, customer-supplied documents, contact details, website analytics, external search observations, and customer inquiry information.

Depending on the information collected and its intended use, these activities may involve personal information subject to applicable Canadian privacy requirements.

The Personal Information Protection and Electronic Documents Act establishes requirements governing the collection, use, and disclosure of personal information within its applicable commercial scope [27].

The Office of the Privacy Commissioner of Canada identifies principles concerning accountability, consent, appropriate purposes, information accuracy, safeguards, access, and retention [28].

Canadian privacy regulators have also published principles specifically addressing the responsible development and use of generative AI technologies [29].

The proposed platform should incorporate privacy requirements through:

- Data minimization.
- Clearly documented collection purposes.
- Appropriate consent or other applicable legal authorization.
- Customer data isolation.
- Restricted access to personal information.
- Configurable retention and deletion policies.
- Appropriate safeguards for external model providers.
- Review of cross-border information processing arrangements.
- Procedures for responding to applicable access and correction requests.
- Documented incident response mechanisms.

The platform should not assume that publicly accessible personal information can be collected and reused without restriction.

Where commercial customer acquisition involves electronic marketing, applicable requirements under Canada's Anti-Spam Legislation must also be considered [30].

Additional sector-specific obligations may arise when serving healthcare, financial services, legal practices, or other regulated professions.

These considerations support initially concentrating on comparatively less complex service industries while establishing the platform's foundational governance mechanisms.

Regulatory applicability must be assessed according to the specific information processed, jurisdiction, commercial activities, and customer industry. The proposed controls do not constitute a formal legal compliance determination.

### 7.8 Security and Agentic Governance

Agentic architectures introduce security risks because language-model outputs may influence external tools, data access, or operational decisions.

The OWASP guidance discussed in Section 05 identifies prompt injection as a significant risk when external content is processed by language-model applications [21].

Excessive agency introduces a related risk when model-generated instructions can reach privileged functionality without appropriate constraints [31].

For the proposed GEO platform, untrusted websites, external search responses, customer documents, and competitor information must not be treated as authoritative execution instructions.

The platform should enforce authorization independently of language-model reasoning.

Read-only assessment workflows must remain separated from privileged publishing and business-profile management operations.

Additional controls should include:

- Restricted tool capabilities.
- Scoped integration credentials.
- Independent authorization enforcement.
- Network access restrictions for crawlers.
- Input and output validation.
- Execution budgets and timeouts.
- Tenant-isolation testing.
- Immutable or appropriately protected approval records.
- Versioned change proposals.
- Audit logging.
- Revocation and rollback capabilities.
- Security monitoring and incident escalation.

Human approval should remain mandatory for material external modifications.

However, human review must complement rather than replace technical authorization controls. A language model should not be capable of granting itself additional privileges or bypassing required approval mechanisms.

The NIST Generative AI Profile provides a relevant framework for incorporating risk identification, measurement, governance, and management throughout the system lifecycle [22].

No security architecture can be considered effective solely because its proposed controls have been documented. The platform must undergo implementation-level testing, including adversarial evaluations, authorization tests, and tenant-isolation assessments.

### 7.9 Phased Implementation Roadmap

The proposed Agentic GEO Platform should evolve through five implementation phases, each associated with explicit technical and commercial acceptance criteria.

**Phase 1 — Market and Integration Validation**

Investigate the initial customer segment, conduct structured business-owner interviews, examine competing offerings, and validate the availability of permitted information sources.

The principal objective is to establish whether a sufficiently important customer problem exists and whether the information required to assess that problem can be obtained reliably.

**Phase 2 — Read-Only GEO Assessment MVP**

Develop assisted business onboarding, verified business knowledge, website assessment, customer-intent libraries, limited AI visibility observations, and manually reviewed customer reports.

The initial implementation should prioritize reproducibility, evidence quality, and customer usefulness.

External publishing should remain outside this phase.

**Phase 3 — Agentic Intelligence and Controlled Evaluation**

Introduce bounded language-model reasoning for intent discovery, competitive interpretation, optimization strategy, and recommendation validation.

Compare agentic workflows with manual and conventional AI-assisted alternatives.

Conduct an exploratory local-business pilot using the evaluation methodology proposed in Section 06.

**Phase 4 — Commercial Platform and Recurring Services**

Introduce multi-tenant customer management, recurring assessments, monitoring dashboards, operational cost tracking, and customer approval workflows.

Authorized external implementation capabilities may be added after appropriate security, privacy, and integration requirements have been satisfied.

Commercial progression should depend on demonstrated purchasing behavior, repeatable assessment quality, and acceptable service delivery costs.

**Phase 5 — Controlled Geographic and Industry Expansion**

Expand into additional industries, municipalities, and agency partnerships only after the initial offering demonstrates sufficient repeatability and commercial sustainability.

Industry expansion should incorporate relevant domain knowledge, regulatory requirements, customer-intent libraries, and evaluation criteria.

Geographic expansion should account for regional business characteristics, information sources, language requirements, and applicable legal obligations.

This phased approach aligns engineering expenditure with progressively stronger evidence of technical feasibility and customer value.

### 7.10 Future Research Opportunities

Several research opportunities emerge from the proposed framework.

**Entity-Level Generative Visibility**

Investigate whether business-level representation can be measured more reliably than document-level citation visibility, particularly when multiple information sources describe the same organization.

**Geographic and Industry-Aware Evaluation**

Develop benchmark datasets that reflect realistic local customer questions, regional search contexts, and industry-specific business attributes.

**Longitudinal Search Stability**

Evaluate the variation of generative search responses over extended periods and investigate the frequency of observations required to obtain useful visibility measurements.

**Comparative Optimization Effectiveness**

Compare conventional SEO improvements, business-information corrections, GEO-specific recommendations, and combined interventions through controlled evaluation.

**Adaptive Measurement and Cost Optimization**

Investigate whether dynamic sampling strategies can reduce observation costs while maintaining sufficient evaluation coverage and reliability.

**Agentic Workflow Benchmarking**

Evaluate whether bounded agentic reasoning produces measurable improvements in recommendation relevance, factual quality, completion time, and human review requirements.

**Generative Visibility Index Calibration**

Investigate appropriate metric normalization, weighting, uncertainty representation, missing-data handling, and customer interpretability.

**Commercial and Market Validation**

Study whether geographically concentrated GEO services can establish sustainable customer relationships and whether the associated service methodology can be replicated across industries and regions.

These research directions should be pursued through transparent methodologies and clearly documented limitations.

The proposed AM Analytica Agentic GEO Platform represents a conceptual foundation for investigating these opportunities. It should evolve through controlled experimentation, customer validation, and evidence-based architectural decisions rather than assumptions about the inevitable commercial adoption of generative search optimization.
