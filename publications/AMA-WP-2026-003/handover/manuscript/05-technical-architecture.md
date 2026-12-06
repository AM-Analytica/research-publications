## 05 / Technical Architecture

### 5.1 Architectural Principles

The proposed AM Analytica Agentic GEO Platform is designed as a modular intelligence, assessment, and optimization system operating on top of existing digital discovery ecosystems.

Its purpose is not to reproduce the indexing, retrieval, or ranking capabilities of established search engines. Instead, it seeks to establish a verified understanding of a business, observe its representation across supported search experiences, identify improvement opportunities, and coordinate authorized optimization activities.

The proposed architecture is governed by seven design principles:

- **Local-first intelligence:** Incorporate geographic context and industry-specific knowledge into business assessments.
- **Evidence-driven reasoning:** Ground assessments and recommendations in traceable business information and observed search responses.
- **Deterministic-first execution:** Use conventional software for repeatable operations and language-model reasoning where contextual interpretation is required.
- **Modular intelligence:** Separate functional responsibilities without requiring every capability to operate as an independently deployed agent.
- **Provider independence:** Abstract language models and search integrations through standardized interfaces.
- **Human-governed execution:** Require appropriate authorization before modifying externally published business information.
- **Continuous evaluation:** Measure visibility, accuracy, operational costs, and assessment quality throughout the optimization lifecycle.

Research into reasoning-and-action architectures, including the ReAct framework proposed by Yao et al., provides a foundation for combining language-model reasoning with external tools and information sources [15].

However, the architecture does not assume that autonomous agents are necessary for every task. Consistent with established agent-engineering guidance [8], it introduces autonomy selectively where the complexity of the assessment justifies its use.

### 5.2 Logical Platform Architecture

The proposed platform comprises seven logical layers.

**Customer Experience Layer**

Provides business onboarding, profile management, assessment reports, recommendations, approval workflows, and historical performance dashboards.

For the initial commercial implementation, the customer experience may be limited to assisted onboarding and periodically generated reports rather than a comprehensive self-service portal.

**Data Acquisition and Integration Layer**

Collects information from customer websites, authorized business profiles, search performance reports, permitted AI-search interfaces, customer-supplied documents, and publicly accessible competitor information.

This layer performs extraction, normalization, deduplication, and source identification before information becomes available to reasoning workflows.

**Business Knowledge and Evidence Layer**

Maintains a structured, verified representation of each participating business.

The knowledge layer stores business attributes, geographic coverage, service descriptions, source references, historical observations, customer-intent libraries, and assessment findings.

It establishes the factual foundation against which AI-generated business representations can be evaluated.

**Agentic Intelligence Layer**

Coordinates contextual interpretation, intent discovery, visibility analysis, competitive intelligence, optimization strategy, and content recommendations.

Specialized reasoning capabilities operate within bounded workflows rather than unrestricted autonomous execution environments.

**Shared Platform Services**

Provide language-model access, tool registration, workflow state, scheduling, security, observability, cost tracking, and evaluation infrastructure.

**Governance and Execution Layer**

Validates proposed changes, manages customer authorization, enforces publication policies, and coordinates approved implementation activities.

**Monitoring and Evaluation Layer**

Collects subsequent visibility observations, evaluates changes against established baselines, identifies information drift, and initiates reassessment when appropriate.

Together, these layers establish a closed-loop architecture connecting business knowledge, assessment, optimization, and evaluation.

### 5.3 Business Knowledge and Data Architecture

An important architectural requirement is the separation of verified business facts from externally observed information and AI-generated inferences.

The platform must not treat all collected information as equally authoritative.

For example, an AI-generated response may incorrectly describe an HVAC contractor as providing commercial installation services. Such an observation should be recorded as an external representation, not automatically incorporated into the verified business profile.

The proposed data architecture distinguishes five information classes:

1. Verified business knowledge.
2. External information sources and supporting evidence.
3. Customer-intent definitions.
4. Search observations and assessment findings.
5. Optimization recommendations and execution history.

Each material business claim should retain metadata identifying its source, collection date, verification status, and applicable geographic or commercial context.

The initial implementation should use a relational database for structured business information, workflow state, assessment records, and authorization data. Document or object storage can retain collected content and permitted evidence artifacts.

Vector retrieval may be introduced to support semantic comparison and retrieval across larger content inventories. A dedicated knowledge graph should be considered only if complex entity relationships demonstrate sufficient practical value to justify the additional operational overhead.

This design avoids introducing specialized data infrastructure before its necessity has been established.

Historical observations must remain distinct from the current business profile so that changes in externally generated representations can be evaluated over time.

### 5.4 Agentic Intelligence and Functional Responsibilities

The proposed architecture defines several logical agent responsibilities. These responsibilities may initially be implemented as workflow nodes within a single application and subsequently separated where independent scaling, isolation, or operational requirements justify doing so.

**Orchestrator**

Coordinates assessment execution, task dependencies, workflow state, timeouts, retry policies, cost limits, and approval checkpoints.

The orchestrator should primarily operate as a deterministic stateful workflow controller. Language-model-assisted planning may be introduced for exceptional cases requiring adaptive task selection.

**Business Intelligence Agent**

Establishes and maintains a structured understanding of the participating business by reconciling customer-verified information with permitted external sources.

Conflicting claims are identified for review rather than silently resolved through model inference.

**Intent Discovery Agent**

Develops representative customer questions using business attributes, geographic coverage, service categories, and relevant discovery scenarios.

Generated questions are normalized, categorized, and reviewed before becoming part of the persistent evaluation library.

**AI Visibility Agent**

Coordinates observations across supported search experiences and evaluates business mentions, citations, recommendations, and representation accuracy.

Platform-specific observations must remain identifiable rather than being combined without consideration of their methodological differences.

**Technical Audit Agent**

Interprets findings from deterministic website-analysis tools, including accessibility checks, metadata extraction, structured data inspection, and content inventory assessments.

The underlying technical measurements should not depend exclusively on language-model interpretation.

**Competitive Intelligence Agent**

Analyzes relevant competing businesses, their observed visibility, publicly available service attributes, and potential differentiation opportunities.

Competitor observations should remain evidence-backed and geographically relevant.

**Strategy Agent**

Consolidates assessment findings into prioritized optimization recommendations.

Recommendations should identify the underlying evidence, associated customer intent, anticipated relevance, estimated implementation effort, and uncertainty.

**Content Optimization Agent**

Develops proposed improvements to website content, structured information, and authorized business profiles.

Content generation must be grounded in verified business attributes and must not introduce fabricated qualifications, reviews, service capabilities, or commercial claims.

**Validation Agent**

Evaluates proposed recommendations and content against factual evidence, business requirements, editorial policies, and applicable constraints.

Deterministic validation rules should complement language-model-based assessment. Model-generated validation must not be treated as conclusive proof of correctness.

**Monitoring and Evaluation Agent**

Coordinates recurring evaluations, analyzes differences from prior observations, identifies potential information drift, and recommends reassessment where appropriate.

Scheduling and metric calculations should remain conventional software responsibilities.

### 5.5 Stateful Workflow Orchestration

The platform requires persistent execution state because GEO assessments involve multiple dependent tasks, external integrations, potentially long-running operations, and human approval checkpoints.

A representative assessment workflow begins by retrieving the verified business profile and identifying the relevant customer-intent library.

Website assessment, AI-search observations, and competitive analysis may then execute independently where their dependencies permit.

The resulting findings are consolidated into a structured optimization strategy, followed by recommendation validation and customer review.

Approved recommendations may subsequently enter an authorized implementation workflow. Rejected recommendations should be revised, deferred, or closed without modifying external business information.

Each assessment should retain a unique execution identifier, input versions, completed tasks, collected evidence, model identifiers, tool outcomes, and relevant approval decisions.

Persistent workflow state enables interrupted assessments to resume without unnecessarily repeating successfully completed operations. Frameworks supporting checkpointed execution and human-in-the-loop interruption provide examples of implementation mechanisms for these requirements [16].

The orchestration layer should enforce bounded retries, execution timeouts, resource limits, and idempotency for operations that may produce external changes.

These controls reduce the risk of uncontrolled execution and unnecessary inference expenditure.

### 5.6 External Integrations and Observation Reliability

The feasibility of the proposed platform depends on the availability of legitimate and commercially sustainable information-access mechanisms.

Google Search Console provides programmatic access to supported search analytics, verified site information, and URL inspection capabilities [17].

Google Business Profile APIs support authorized business-information management, subject to access approval, eligibility requirements, and applicable usage policies [18].

Microsoft Bing Webmaster Tools provides AI Performance reporting capabilities covering source citations and associated visibility information across supported Microsoft search experiences [19].

Search-enabled language-model APIs can provide generated responses and supporting citations. OpenAI's web search capability, for example, supports source attribution and approximate geographic context within supported API workflows [20].

However, these interfaces provide different categories of information.

First-party publisher analytics describe activity observed by the corresponding platform. Search-enabled API evaluations represent responses generated under a particular programmatic configuration. Consumer-facing AI-search observations reflect the experience presented to a user within a specific context.

These categories must not be assumed to be interchangeable.

In particular, responses obtained through a search-enabled language-model API may differ from responses generated within the provider's consumer-facing search application because of differences in model configuration, personalization, location, retrieval systems, product features, and experimentation.

The proposed platform should therefore establish a capability registry identifying:

- Supported information sources.
- Available collection methods.
- Authorization requirements.
- Geographic controls.
- Observation limitations.
- Usage costs.
- Platform-specific restrictions.
- Data retention requirements.

Where direct integration is unavailable, the initial implementation may support authorized manual observations or customer-supplied reporting exports.

The platform must not circumvent access restrictions or rely on unauthorized collection mechanisms.

### 5.7 Security, Governance, and Human Authorization

The platform processes information originating from business owners, public websites, external search systems, and language-model outputs.

These information sources introduce distinct security and integrity risks.

Externally retrieved content must be treated as untrusted data. Instructions embedded in websites, documents, or search responses must not be permitted to alter agent authorization, platform policies, or execution objectives.

Prompt injection represents a recognized security risk in language-model applications, particularly where models can invoke tools or influence external actions [21].

The proposed architecture separates read-only assessment capabilities from privileged execution capabilities.

Assessment workflows should not possess unrestricted access to customer publishing credentials. External modifications must pass through an independently enforced authorization mechanism.

The following controls are proposed:

- Tenant-scoped data access and identity management.
- Least-privilege integration credentials.
- Encrypted credential storage.
- Input and output schema validation.
- Restricted tool permissions.
- Network and crawler access controls.
- Human approval of externally published changes.
- Versioned recommendations and approval records.
- Idempotent execution and rollback support.
- Audit logging and operational monitoring.
- Configurable data retention and deletion policies.

Approval should bind the customer decision to the specific version of the proposed change. Material revisions should invalidate the previous approval and require renewed authorization.

The NIST Generative AI Profile provides a relevant foundation for incorporating risk identification, evaluation, and governance throughout the AI system lifecycle [22].

These controls should be supplemented by applicable privacy, advertising, professional-services, and platform-specific requirements.

### 5.8 Minimum Viable Architecture

For a boutique technology firm, the initial implementation should prioritize assessment quality and commercial validation over infrastructure sophistication.

The proposed minimum viable product consists of a modular application supporting:

- Assisted business onboarding.
- Structured business knowledge management.
- Website crawling and technical assessment.
- Customer-intent generation.
- A limited number of permitted search observation integrations.
- Competitive analysis.
- Evidence-backed recommendations.
- Human-reviewed customer reports.
- Persistent assessment history.
- Operational cost measurement.

A single application service, a background worker, a relational database, document storage, and a language-model gateway may be sufficient to support the initial operational requirements.

The initial architecture should remain compatible with future expansion into multi-tenant customer portals, additional integrations, independently scalable workers, scheduled monitoring, and authorized publishing.

Distributed microservices, Kubernetes clusters, dedicated graph databases, and independently deployed agents should be introduced only when measurable requirements justify their operational complexity.

This approach aligns technical investment with the local-first commercial strategy established in Section 04.

### 5.9 Continuous Optimization and Operational Feedback

The final architectural requirement is the establishment of a continuous learning and evaluation process.

Following an approved optimization intervention, the platform should repeat relevant observations using a documented evaluation methodology.

New observations should be compared with historical results while accounting for changes in prompts, geographic context, search platforms, business information, and external market conditions.

The resulting measurements may inform revised recommendations, updated customer-intent libraries, or further investigation.

The platform must not automatically interpret every improvement as the result of its own interventions. External changes and natural response variability may contribute to observed differences.

Operational feedback should also evaluate the platform itself, including assessment completion rates, recommendation quality, human review effort, inference expenditure, integration reliability, and cost per completed assessment.

The architecture therefore contains two complementary feedback mechanisms: one evaluating customer discoverability and another evaluating the effectiveness and efficiency of the GEO service.

Neither feedback mechanism requires autonomous model retraining. Improvements may instead be implemented through controlled updates to assessment workflows, evaluation datasets, prompt templates, integration policies, and business knowledge.

The proposed technical architecture establishes a foundation for delivering continuous, evidence-driven GEO services while preserving human accountability and commercial discipline.

Its technical feasibility and commercial effectiveness remain subject to prototype development, integration verification, controlled experimentation, and customer validation.
