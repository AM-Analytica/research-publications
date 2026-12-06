## 01 / Executive Summary

Generative AI is transforming digital discoverability, shifting customer journeys from ranked search results toward contextual answers and recommendations. Generative Engine Optimization (GEO) extends traditional Search Engine Optimization (SEO) by addressing business visibility, citation, and accurate representation within AI-generated responses.

This white paper investigates the commercial opportunity for boutique technology firms to deliver accessible GEO services to small and medium-sized businesses through a local-first market strategy.

AM Analytica proposes an Agentic GEO Platform that combines verified business knowledge, customer-intent discovery, AI visibility assessment, competitive intelligence, and human-governed optimization. The architecture integrates deterministic workflows with bounded agentic reasoning to balance operational efficiency, reliability, and cost.

The publication introduces an experimental Generative Visibility Index (GVI) and a structured evaluation methodology to assess discoverability, representation accuracy, and commercial outcomes.

A phased implementation roadmap prioritizes local-market validation, a read-only assessment engine, controlled agentic automation, and subsequent commercial expansion.

The proposed framework establishes a technical and commercial foundation for making AI-driven business discoverability accessible to smaller enterprises. Its effectiveness and commercial viability remain subject to empirical validation.

## 02 / Background and Problem Statement

### 2.1 The Evolution of Digital Discoverability

For decades, search engines have served as a primary mechanism through which businesses establish their digital presence and connect with prospective customers. Traditional search architectures discover publicly accessible information, organize it into searchable indexes, and retrieve relevant documents in response to user queries [1].

This model established Search Engine Optimization (SEO) as an important discipline within digital marketing. Businesses invested in website accessibility, content relevance, technical performance, structured information, and online authority to improve their visibility within search engine results.

The emergence of large language models (LLMs) introduces an additional discovery paradigm. Rather than exclusively presenting ranked documents, generative search systems can synthesize information from multiple sources into contextual answers, comparisons, and recommendations.

This changes the relationship between information providers, search platforms, and consumers. A website is no longer exclusively a destination for customer engagement; it can also serve as an information source from which an AI system constructs an answer.

For commercial organizations, this introduces an additional objective: ensuring that their business is discoverable, accurately represented, and supported by reliable information within AI-mediated customer journeys.

### 2.2 Understanding Traditional Search Engine Optimization

Traditional search engines operate through three fundamental processes: crawling, indexing, and serving relevant search results [1].

Crawlers discover accessible web resources, while indexing systems analyze and organize their contents. When a customer submits a query, retrieval and ranking systems identify documents considered relevant to the request.

SEO seeks to improve a website's eligibility and visibility within this process through technical accessibility, useful content, descriptive metadata, internal linking, structured data, and other established optimization practices.

For a local business, these activities also include maintaining accurate business listings, geographic service information, and consistent business identity across relevant digital channels.

The conventional optimization objective is to attract relevant customer traffic and convert that traffic into measurable business outcomes.

However, search-result visibility and commercial success are not equivalent. A high-ranking website may receive limited customer engagement, while a business with modest website traffic may acquire customers through other discovery channels.

### 2.3 The Emergence of Generative Search

Generative search combines information retrieval with language generation to construct responses that may integrate evidence from multiple sources.

Retrieval-Augmented Generation (RAG), introduced in foundational research by Lewis et al., demonstrates how language models can incorporate externally retrieved information rather than relying exclusively on knowledge encoded within model parameters [2].

Contemporary generative search experiences can extend this principle through query expansion, contextual interpretation, source selection, evidence grounding, and answer synthesis.

These mechanisms enable users to submit more complex questions, such as:

"Which HVAC companies in Durham Region specialize in residential heat-pump installations, and what factors should I consider when selecting a contractor?"

A traditional search experience may retrieve relevant websites and business listings. A generative search experience may additionally summarize available information, compare service providers, and present potential recommendations.

The precise retrieval and ranking mechanisms differ across platforms. Therefore, this publication treats generative search as a generalized architectural pattern rather than assuming that every commercial AI-search system uses an identical implementation.

Importantly, inclusion in a retrieved answer does not necessarily require a business's information to be incorporated into the underlying language model's training dataset. Search-time retrieval and model training represent distinct processes.

### 2.4 Defining Generative Engine Optimization

Generative Engine Optimization (GEO) emerged as a formal research concept in the work of Aggarwal et al., published at the ACM SIGKDD conference in 2024. The research introduced a framework for evaluating and improving the visibility of information sources within generative-engine responses [3].

For the purposes of this publication, GEO is defined as:

*The systematic assessment and improvement of an organization's discoverability, information suitability, citation visibility, and representation accuracy within generative AI-powered information discovery systems.*

This working definition extends the original content-visibility focus to accommodate the requirements of commercial and local-business discovery.

The distinction between SEO and GEO is primarily one of optimization context and measurement. SEO focuses on visibility within conventional search results, while GEO additionally considers whether a business is included, cited, recommended, and accurately represented within generated answers.

Nevertheless, GEO should not be treated as a replacement for SEO. Google's official generative-search guidance reinforces the continued importance of established search optimization practices [4].

The emerging discipline therefore builds upon existing SEO foundations while introducing additional evaluation and operational requirements.

### 2.5 Why GEO Matters Now

Generative search introduces a customer journey in which portions of the information discovery, comparison, and evaluation process can be performed by an AI system.

Independent observational research published by Pew Research Center in 2025 found that Google users were less likely to follow conventional search-result links when AI-generated summaries were present [5].

Although this observation does not establish a universal decline in website traffic or prove that AI summaries cause particular commercial outcomes, it demonstrates the importance of examining customer engagement beyond traditional click-based measurements.

A business may be prominently represented within an AI-generated answer without receiving an immediately attributable website visit. Conversely, a business with established organic search visibility may not be included in every relevant AI-generated recommendation.

This creates a measurement gap between conventional search performance and AI-mediated discoverability.

### 2.6 The Small-Business Problem

Small and medium-sized businesses represent a particularly relevant context for investigating this emerging challenge.

Statistics Canada research provides evidence that the adoption of artificial intelligence varies across Canadian businesses and industries [6]. However, general AI adoption statistics do not directly establish demand for GEO services.

We hypothesize that local businesses may face practical barriers when attempting to evaluate their visibility across multiple generative search platforms, including limited technical expertise, fragmented business information, the effort required for repeated assessments, and uncertainty surrounding appropriate optimization methods.

These challenges may create an opportunity for specialized technology providers that combine conventional digital marketing foundations with AI visibility assessment and intelligent automation.

The central problem investigated in this publication is therefore not simply how to optimize a website for generative search. It is how to develop a repeatable, economically accessible, and governed capability for measuring and improving business discoverability within an evolving AI-mediated information ecosystem.

The subsequent sections examine whether a local-first, agentic GEO framework could provide a technically feasible and commercially viable response to this problem.

## 03 / Related Research and Literature Review

### 3.1 From Information Retrieval to Generative Discovery

The foundations of generative search originate in the established disciplines of information retrieval, natural language processing, and machine learning.

Conventional information retrieval systems seek to identify documents relevant to a user's information needs. Generative search introduces an additional computational stage in which retrieved information may be interpreted and synthesized into a natural-language response.

The work of Lewis et al. on Retrieval-Augmented Generation (RAG) established an important architectural foundation for combining language generation with externally retrieved knowledge [2].

This approach has significant implications for digital discoverability. Organizations are no longer concerned solely with whether their documents are retrieved but also with whether their information contributes to the resulting answer.

The effectiveness of this process depends on multiple factors, including retrieval quality, source relevance, factual consistency, and the ability of the generation system to faithfully represent retrieved evidence.

Consequently, visibility within a generative search experience cannot be understood exclusively through conventional document-ranking metrics.

### 3.2 Foundational Research in Generative Engine Optimization

Aggarwal et al. formally introduced Generative Engine Optimization in their 2024 ACM SIGKDD publication [3].

Their research proposed a black-box optimization framework for evaluating how modifications to website content influence its visibility within generative-engine responses. The framework examined visibility through measures that account for the presence and prominence of source information within generated answers.

The researchers evaluated several content optimization strategies, including the incorporation of supporting evidence, statistics, quotations, and authoritative references.

Under the experimental conditions examined, selected GEO interventions improved measured content visibility by up to 40% [3].

This finding provides evidence that content presentation and supporting information can influence visibility within certain generative-engine configurations. However, its interpretation requires several important qualifications.

First, the reported improvement concerns experimental visibility metrics rather than website traffic, customer acquisition, or revenue. Second, the effectiveness of individual optimization strategies varies across information domains. Third, commercial search engines continuously evolve, limiting the generalizability of findings obtained from a particular experimental configuration.

For local businesses, an additional distinction is necessary. Visibility of a source document does not necessarily imply that the associated business will be recommended as a suitable service provider.

The framework proposed in this publication therefore extends the research question from document visibility to business discoverability, entity representation, and commercial relevance.

### 3.3 Generative Search Reliability and Attribution

The reliability of generated answers represents a separate but closely related research challenge.

Liu et al. evaluated four generative search engines using human assessments of citation precision and citation recall [7]. Their research identified shortcomings in both the completeness of supporting citations and the accuracy with which citations supported associated statements.

Citation precision measures whether a cited source actually supports the statement attributed to it. Citation recall evaluates whether statements requiring external evidence are adequately supported.

These findings demonstrate that the presence of citations alone is insufficient to establish the reliability of generated information.

For commercial GEO applications, this distinction is particularly important. A business may appear prominently in an AI-generated response while being incorrectly described in relation to its services, geographic coverage, qualifications, operating hours, or other relevant characteristics.

Optimizing exclusively for mention frequency could therefore produce an incomplete or potentially misleading assessment of digital discoverability.

We propose that business representation accuracy should be evaluated independently of visibility and citation frequency.

### 3.4 Changing Search Behavior and Commercial Implications

Research into consumer interaction with generative search provides additional motivation for examining GEO.

In its analysis of Google search behavior during March 2025, Pew Research Center found that users clicked conventional search-result links less frequently when AI-generated summaries were present [5].

Traditional result links were followed in 8% of observed searches containing an AI summary, compared with 15% of searches without such a summary. Links within the AI summaries themselves were followed in approximately 1% of searches containing summaries.

These observations suggest that generative search may alter how users interact with information providers and progress through digital discovery journeys.

However, the study is observational. Differences in query characteristics, user intent, and search-result composition prevent these findings from being interpreted as direct causal estimates of the effect of AI summaries on commercial performance.

For local businesses, the implications require further investigation. A customer who receives a business recommendation through an AI assistant may subsequently contact that business directly, conduct a branded search, or visit its physical location without generating an identifiable referral from the original AI interaction.

This creates a potential attribution challenge that conventional website analytics alone may not fully resolve.

### 3.5 Agentic AI as an Operational Framework

The emergence of agentic AI introduces a potential mechanism for operationalizing GEO at scale.

Agentic systems combine language models with tools, external information sources, workflow state, and feedback mechanisms to accomplish tasks that may require multiple stages of reasoning and execution.

Research and engineering guidance distinguish predefined workflows from more autonomous agents. Anthropic's work on effective agent architectures recommends beginning with comparatively simple, composable patterns and introducing additional autonomy only when justified by task complexity [8].

This principle is directly relevant to GEO.

Many GEO activities, such as website crawling, metadata extraction, response collection, metric calculation, and scheduled monitoring, can be implemented using conventional deterministic software.

Other activities, including interpreting customer intent, identifying semantic information gaps, assessing competitor positioning, and developing context-sensitive recommendations, may benefit from language-model reasoning.

The proposed AM Analytica framework therefore adopts a hybrid architecture in which deterministic software provides reliability and reproducibility, while agentic capabilities support tasks requiring contextual interpretation and adaptive decision-making.

The potential operational advantage is not autonomy for its own sake. It is the ability to coordinate multiple assessment and optimization capabilities within a repeatable, governed workflow.

Whether such automation materially reduces service delivery costs or improves recommendation quality remains an empirical question.

### 3.6 Research Gaps and Proposed Contribution

The literature reviewed establishes foundations for generative content optimization, retrieval-based language generation, citation evaluation, and agentic workflow design.

However, applying these foundations to local commercial businesses introduces several research questions that require further investigation:

- How should generative visibility be measured at the business-entity level rather than exclusively at the document level?
- How can geographic relevance and customer intent be incorporated into repeatable evaluation methodologies?
- How should visibility, citation reliability, and representation accuracy be assessed together?
- Can agentic workflows reduce the operational cost of providing GEO services to smaller businesses?
- Can a geographically and industrially specialized provider establish a commercially sustainable offering?

These questions are not presented as an exhaustive account of gaps in the global GEO literature. Instead, they define the specific research agenda adopted by this publication.

AM Analytica proposes to investigate these questions through a local-first Agentic GEO Platform combining verified business knowledge, AI visibility assessment, competitive intelligence, evidence-backed optimization, human approval, and continuous monitoring.

The proposed contribution is an integrated technical and commercial framework rather than a claim to have invented GEO or demonstrated a new optimization algorithm.

Its effectiveness and commercial viability must ultimately be established through controlled evaluation and customer validation.

## 04 / Proposed Approach and Methodology

### 4.1 The Commercial Opportunity

The emergence of generative search presents an opportunity to extend digital marketing services beyond conventional website optimization and search-ranking analysis.

Small and medium-sized businesses represent a particularly relevant market for investigating this opportunity. Innovation, Science and Economic Development Canada's Key Small Business Statistics 2025 identifies more than 410,000 small employer businesses in Ontario as of December 2024. Nationally, small businesses accounted for approximately 46.6% of private-sector employment in 2024 [9].

These figures establish the economic significance of small businesses but should not be interpreted as estimates of the addressable market for GEO services.

The commercial opportunity arises from the hypothesis that businesses increasingly require assistance understanding how AI-powered discovery systems represent their products, services, locations, qualifications, and competitive positioning.

Unlike larger organizations, smaller businesses may not have dedicated teams capable of continuously evaluating their presence across multiple generative search platforms. A managed GEO service could potentially address this gap by combining technical assessment, business intelligence, optimization recommendations, and recurring performance monitoring.

The proposed value proposition is therefore not simply improved visibility. It is the provision of an accessible and measurable capability for understanding and managing AI-mediated business discoverability.

### 4.2 Target Customer Segmentation

The suitability of GEO services is likely to vary according to industry characteristics, customer acquisition models, geographic dependence, information availability, and the economic value of customer inquiries.

Businesses operating within geographically defined service areas represent a particularly relevant initial research segment.

For example, an HVAC contractor may primarily acquire customers within a limited geographic region. Its suitability for a prospective customer depends on factors such as service coverage, equipment expertise, installation capabilities, operating hours, qualifications, and availability.

These attributes can be represented through structured business information and evaluated against specific customer discovery scenarios.

Other potential customer segments include automotive service providers, restaurants, independent retailers, dental practices, accounting firms, real estate businesses, and local educational service providers.

The proposed initial customer profile is an established small business with:

- A geographically defined customer market.
- An existing website or digital business presence.
- Clearly identifiable products or services.
- Dependence on customer inquiries, appointments, bookings, or local visits.
- Sufficient commercial value associated with acquiring new customers.
- A willingness to verify business information and implement approved recommendations.

AM Analytica proposes to investigate HVAC and related home-service businesses as an initial industry segment because their service offerings can be represented through relatively well-defined customer intents, geographic boundaries, and business attributes.

This prioritization remains a commercial hypothesis requiring customer interviews, competitor analysis, and paid pilot validation.

### 4.3 The Case for a Local-First Strategy

A boutique technology firm entering the GEO market faces a strategic choice between developing a broadly applicable global platform and concentrating on a narrowly defined initial market.

Global-first product development introduces substantial complexity. Customer behavior, language, business categories, regulatory requirements, information sources, geographic contexts, and competitive conditions may vary considerably across markets.

A local-first strategy limits the initial scope of these variables, enabling a provider to investigate customer needs, validate technical capabilities, and establish repeatable service-delivery processes before pursuing broader expansion.

Local relevance is already an established consideration in conventional search. Google's official Business Profile guidance identifies relevance, distance, and prominence as principal considerations in local search ranking [10].

Although this guidance does not establish equivalent ranking mechanisms across generative search platforms, it demonstrates why geographic context and accurate business information are important foundations for local digital discoverability.

AM Analytica proposes Whitby and the broader Durham Region in Ontario, Canada, as illustrative initial markets.

Durham Region maintains a regional business directory covering its constituent municipalities, providing a potential starting point for understanding the local business landscape [11]. The Town of Whitby also maintains economic development resources supporting businesses and entrepreneurs [12].

These resources could inform market research and business discovery, subject to applicable access permissions and usage restrictions.

A geographically concentrated approach may allow a boutique provider to develop:

- Reusable regional customer-intent libraries.
- Industry-specific business knowledge models.
- Standardized assessment workflows.
- Contextual knowledge of local competitors.
- Direct customer relationships.
- More manageable onboarding and support processes.

Such capabilities could reduce the initial operational scope of the platform while enabling more focused experimentation.

However, geographic specialization is not inherently a durable competitive advantage. Larger providers may introduce equivalent localized capabilities, and smaller markets may limit customer acquisition and revenue potential.

The proposed strategy therefore treats localization as an initial market-entry mechanism rather than a permanent restriction on the platform's architecture.

### 4.4 Competitive Landscape and Differentiation

The commercial GEO market already includes established SEO providers and specialized AI visibility platforms.

Semrush offers an AI Visibility Toolkit incorporating capabilities for brand monitoring, prompt tracking, competitor analysis, and visibility reporting [13].

BrightLocal provides a local AI visibility tracking offering designed to evaluate business recommendations across supported generative search experiences and identify potential improvement opportunities [14].

The existence of these offerings demonstrates that local AI visibility is not an uncontested market.

Consequently, AM Analytica's proposed differentiation cannot rely solely on AI visibility tracking, geographic specialization, or the use of agentic AI.

Instead, differentiation must be evaluated across the complete service-delivery lifecycle, including customer onboarding, verified business knowledge, contextual analysis, actionable recommendations, human-governed implementation, and continuous evaluation.

The proposed platform should also consider integrating existing commercial capabilities where doing so is more economical or technically reliable than developing equivalent functionality internally.

A boutique provider may initially be better positioned as a managed intelligence and optimization service supported by proprietary workflows than as a direct replacement for established SEO software platforms.

The commercial strategy should therefore remain adaptable between software-as-a-service, technology-enabled consulting, and hybrid managed-service models.

### 4.5 Proposed GEO Service Methodology

AM Analytica proposes a continuous assessment and optimization methodology consisting of seven operational stages.

**Stage 1 — Business Onboarding and Verification**

Establish a verified understanding of the customer business, including its identity, products, services, geographic coverage, qualifications, digital assets, and operating characteristics.

Business-supplied information should be distinguished from independently observed information, with appropriate source provenance retained.

**Stage 2 — Customer-Intent Discovery**

Develop a representative set of questions and discovery scenarios reflecting the customer's industry, geographic market, services, and prospective customer needs.

The resulting intent library provides a structured foundation for repeatable AI visibility assessments.

**Stage 3 — Baseline Visibility Assessment**

Evaluate how the business appears across supported AI-search experiences using defined observation methods.

Assess business mentions, recommendations, citations, representation accuracy, and competitor presence.

Results must be interpreted within the context of the specific platform, observation date, geographic parameters, and customer-intent sample.

**Stage 4 — Technical and Competitive Intelligence**

Assess website accessibility, content structure, business information consistency, and relevant competitor characteristics.

The objective is to identify observable information gaps and potential improvement opportunities rather than infer proprietary search-ranking mechanisms without evidence.

**Stage 5 — Optimization Strategy**

Translate assessment findings into prioritized recommendations.

Recommendations should identify the associated evidence, anticipated business relevance, implementation effort, and uncertainty surrounding potential outcomes.

**Stage 6 — Validation and Authorized Implementation**

Verify the factual accuracy and suitability of proposed improvements.

Obtain customer approval before modifying websites, business profiles, or other externally published information.

**Stage 7 — Continuous Evaluation**

Repeat defined observations, monitor information changes, assess implementation outcomes, and refine the optimization roadmap.

This stage establishes a recurring feedback mechanism through which the service can respond to changes in the business, competitive environment, and generative search ecosystem.

The methodology is intentionally independent of any particular search platform, language model, or agentic orchestration framework.

### 4.6 Commercial Service Delivery Model

The proposed service can be delivered through three principal commercial offerings.

A one-time GEO assessment provides customers with a structured evaluation of their current digital discoverability, information quality, competitive presence, and recommended improvements.

A recurring monitoring subscription extends this assessment through scheduled observations, historical comparisons, information consistency checks, and periodic customer reporting.

A managed optimization service adds professional review, implementation support, content improvement, and customer-approved changes.

A subsequent commercial offering could enable digital marketing agencies to use the platform as an intelligence layer supporting their existing customer relationships.

The proposed market-entry strategy is to begin with technology-enabled assessments and managed services before investing extensively in a fully self-service platform.

This allows the provider to investigate customer willingness to pay, assessment quality, operational costs, and repeatability while maintaining direct engagement with customers.

Capabilities that repeatedly demonstrate value can subsequently be standardized and incorporated into a multi-tenant software platform.

### 4.7 Agentic AI as an Operational Enabler

The commercial feasibility of providing recurring GEO services to smaller businesses depends partly on the amount of effort required to onboard customers, collect observations, interpret findings, and develop useful recommendations.

Agentic AI may provide an operational advantage by coordinating these activities through repeatable workflows.

For example, an intelligent workflow could combine verified business information, customer-intent generation, technical website assessments, competitor observations, and language-model reasoning to propose an evidence-backed optimization roadmap.

However, automation must not introduce unnecessary complexity or reduce factual reliability.

Consistent with established guidance on effective agent architectures [8], the proposed methodology combines deterministic software with bounded language-model reasoning.

Conventional software should perform repeatable data collection, normalization, scheduling, metric calculations, and approval-state management. Agentic capabilities should be reserved for activities requiring contextual interpretation, semantic comparison, and recommendation development.

This hybrid approach seeks to reduce unnecessary inference costs while retaining the flexibility required for business-specific assessments.

The technical architecture supporting this methodology is developed in the following section.

### 4.8 Commercial Feasibility and Unit Economics

The viability of the proposed business model depends on the relationship between customer revenue and the cost of delivering measurable value.

Principal cost components include AI inference, search observations, third-party data acquisition, website crawling, infrastructure, human review, customer support, and implementation activities.

For a recurring service, the direct contribution per customer can be represented conceptually as:

Customer contribution = Customer revenue − Variable service delivery costs − Allocated delivery overhead.

The economic objective of agentic automation is to reduce repetitive service-delivery effort without compromising assessment quality, customer trust, or factual accuracy.

Commercial evaluation should therefore measure:

- Customer acquisition cost.
- Onboarding effort.
- Assessment cost.
- Human review requirements.
- Customer willingness to pay.
- Recurring service utilization.
- Customer retention.
- Contribution margin.

No validated commercial results are currently available for the proposed platform.

AM Analytica recommends an initial paid pilot involving a limited number of consenting local businesses before significant investment in scalable infrastructure or extensive autonomous capabilities.

Expansion into additional industries and geographic markets should follow demonstrated customer demand, repeatable assessment quality, manageable delivery costs, and evidence of sustained customer value.

The proposed methodology therefore connects technical development with commercial validation rather than treating platform development as sufficient evidence of product-market fit.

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

## 06 / Evaluation and Findings

### 6.1 Evaluation Objectives

The effectiveness of the proposed Agentic GEO Platform must be established through repeatable technical evaluation and commercial validation rather than through isolated demonstrations of AI-generated recommendations.

Foundational GEO research demonstrates that modifications to information sources can influence their visibility within experimental generative-engine configurations [3]. However, applying these findings to local commercial businesses introduces additional requirements related to geographic relevance, entity identification, factual accuracy, and customer acquisition.

The proposed evaluation framework therefore addresses four principal research objectives:

- Determine whether local-business discoverability can be measured consistently across supported generative search experiences.
- Evaluate whether evidence-backed optimization interventions influence business visibility and representation accuracy.
- Assess whether agentic workflows improve the efficiency of delivering GEO services.
- Investigate whether the resulting service provides sufficient commercial value to support recurring customer relationships.

These objectives establish a distinction between the effectiveness of GEO interventions, the operational effectiveness of the proposed platform, and the commercial viability of the service.

No production implementation or controlled customer experiment has been completed at the time of this publication. Accordingly, the following methodology and illustrative case study constitute proposed evaluation mechanisms rather than experimentally validated findings.

### 6.2 Illustrative Use Case: A Local HVAC Business

Consider a hypothetical residential heating, ventilation, and air-conditioning contractor operating in Whitby and surrounding municipalities within Durham Region, Ontario.

The business provides residential furnace maintenance, heat-pump installations, and air-conditioning services. It maintains an existing website and local business listings but does not possess dedicated capabilities for monitoring its representation within generative AI search experiences.

Its commercial objective is to increase awareness among prospective customers searching for relevant HVAC services within its verified service area.

The proposed GEO assessment begins by collecting and verifying the company's identity, service offerings, geographic coverage, operating characteristics, qualifications, and existing digital assets.

The resulting business profile serves as the factual reference against which subsequent external observations are evaluated.

The Intent Discovery capability then develops a structured collection of customer questions reflecting different discovery scenarios.

These may include:

- Which HVAC companies in Whitby specialize in residential heat-pump installations?
- Who provides furnace maintenance services in Durham Region?
- Which local contractors install energy-efficient heating systems?
- What should homeowners consider when selecting an HVAC contractor?
- Which companies provide heat-pump maintenance near Oshawa?

These questions represent different combinations of geographic intent, service requirements, technical considerations, and commercial decision-making.

The intent library should distinguish discovery-oriented questions from informational questions and branded business queries, as their expected responses and evaluation criteria differ.

### 6.3 GEO Assessment Methodology

The proposed assessment methodology comprises five principal analytical stages.

**Verified Business Knowledge**

Establish an authoritative baseline of business information, recording the verification status and supporting evidence for each material attribute.

Unverified information should remain distinguishable from established business facts.

**Customer-Intent Sampling**

Construct a representative evaluation dataset organized around service categories, geographic coverage, customer needs, and discovery intent.

The dataset should include a stable collection of benchmark questions for longitudinal comparison and a separate exploratory collection for identifying emerging discovery scenarios.

**Generative Search Observation**

Execute permitted observations across selected search experiences, recording the exact question, collection method, geographic parameters, date, platform, generated response, and available citations.

Repeated observations should be used to characterize response variability.

Publisher analytics, programmatic search probes, and consumer-facing observations should remain separate measurement channels until their comparability has been established.

**Representation and Competitive Assessment**

Identify whether the business is mentioned, recommended, cited, and accurately represented.

Evaluate competing businesses appearing within the same relevant discovery scenarios.

The assessment must distinguish absence of a business from incorrect representation of that business. These are different outcomes requiring different optimization responses.

**Evidence-Backed Recommendations**

Identify observable information gaps, inconsistencies, or technical limitations that may warrant improvement.

Each recommendation should reference supporting evidence, describe the proposed change, identify relevant customer-intent categories, and acknowledge uncertainty regarding its potential effect on external AI-search behavior.

### 6.4 Illustrative Assessment Findings

For the hypothetical HVAC business, an initial assessment could identify several categories of optimization opportunities.

The business may provide residential heat-pump installation services but describe these capabilities only within a general heating-services page. Its website may contain inconsistent geographic service information, while other business profiles may lack detailed descriptions of supported services.

Generative search observations could potentially identify responses in which competing businesses are mentioned more frequently, the participating business is omitted, or its service capabilities are incorrectly described.

The platform would not automatically attribute these observations to a particular search-ranking factor. Instead, it would investigate whether independently verifiable information gaps or inconsistencies exist.

Potential recommendations could include:

- Improving the accuracy and completeness of heat-pump service information.
- Clarifying verified geographic service coverage.
- Aligning information across authorized business profiles.
- Publishing customer-oriented explanations of relevant installation and maintenance services.
- Correcting inaccurate or outdated business attributes.
- Improving technical accessibility and applicable structured data.
- Maintaining source-backed information about qualifications and supported equipment.

Recommendations should improve the usefulness and factual quality of information for both customers and information retrieval systems.

The platform must not generate unsupported claims, fabricated reviews, artificial qualifications, or geographically targeted pages containing substantially duplicated or misleading content.

All proposed modifications should remain subject to customer verification and authorization.

These examples are illustrative findings demonstrating the intended functionality of the proposed system. They are not observations collected from an actual participating business.

### 6.5 Generative Search Performance Metrics

The proposed evaluation framework measures business discoverability through multiple complementary indicators.

**Business Mention Rate**

The proportion of eligible responses in which the target business is correctly identified.

**Recommendation Inclusion Rate**

The proportion of eligible recommendation-oriented responses in which the target business is presented as a potential provider.

A business mention does not necessarily constitute a recommendation.

**Citation Rate**

The proportion of eligible responses containing at least one citation to an authorized business-owned information source.

**Representation Accuracy**

The proportion of evaluated business claims that agree with verified business information.

Claims that cannot be independently verified should be reported separately rather than automatically classified as correct or incorrect.

**Intent Coverage**

The proportion of evaluated customer-intent categories meeting a predefined visibility criterion.

**Competitive Presence**

The target business's relative representation within an explicitly defined set of relevant competing businesses.

**Referral and Conversion Indicators**

Identifiable AI-referred website sessions, qualified inquiries, appointments, and commercial conversions.

These indicators should be interpreted cautiously because traffic attribution may be incomplete and customer journeys may span multiple channels. Google Analytics provides traffic-source and attribution dimensions that can contribute to this analysis but cannot independently establish the full customer discovery journey [23].

Citation quality should also be assessed independently of citation frequency. Prior research demonstrates the importance of verifying whether cited sources actually support associated generated statements [7].

The proposed platform should preserve the underlying observations and denominators for all reported metrics to enable reproducibility and methodological review.

### 6.6 Proposed Generative Visibility Index

To simplify customer-facing reporting, AM Analytica proposes investigating a composite Generative Visibility Index (GVI).

The proposed index combines five normalized dimensions:

- Business mention rate.
- Citation visibility.
- Representation accuracy.
- Customer-intent coverage.
- Competitive presence.

The composite score is calculated as the weighted sum of the individual dimension scores, each normalized to a scale of zero to one hundred.

The initial weighting model assigns greater emphasis to business discoverability and citation visibility while retaining representation accuracy as an essential quality dimension.

However, the proposed weights are conceptual design parameters rather than empirically calibrated coefficients.

The index must not conceal uncertainty, insufficient observations, or significant factual inaccuracies. When a business is rarely mentioned, representation accuracy may be based on an insufficient number of evaluated claims and should not be presented as a reliable estimate.

Similarly, missing measurements should not automatically be assigned zero or silently excluded from the scoring calculation.

The composite score should therefore be accompanied by:

- Individual dimension scores.
- Observation counts and denominators.
- Platform-specific results.
- Measurement dates.
- Data completeness indicators.
- Uncertainty estimates where appropriate.
- Explicit information-quality warnings.

A final decision regarding the commercial adoption of GVI should depend on whether it provides meaningful interpretability without obscuring the underlying evidence.

### 6.7 Proposed Experimental Validation

A controlled pilot is proposed to investigate the technical effectiveness of GEO interventions.

The initial research scope should focus on a limited number of consenting HVAC and home-service businesses operating within Durham Region.

A baseline observation period would establish existing visibility, representation accuracy, citation frequency, and relevant competitive context.

Following customer approval, selected businesses would implement evidence-backed improvements to their digital information.

Subsequent assessments would repeat a predefined collection of benchmark questions while preserving the original evaluation methodology.

Where feasible, businesses should be assigned to immediate-intervention and delayed-intervention groups. This would enable comparisons between businesses receiving GEO improvements and businesses continuing their existing practices during the corresponding observation period.

Controlled experimentation is an established approach for evaluating interventions while reducing the influence of external factors [24]. However, the proposed GEO context introduces additional limitations because external search algorithms, indexing systems, competitor activities, and generated responses remain outside the platform's control.

The experimental design must therefore account for:

- Response variability across repeated observations.
- Geographic and contextual differences.
- Changes in search platform behavior.
- External business and competitor activities.
- Conventional SEO interventions.
- Delays between publication, discovery, and indexing.
- Potential interactions between participating businesses.
- Incomplete customer attribution.

Where randomization is impractical, matched comparison groups or staggered implementation schedules may provide useful exploratory evidence.

The analysis should report effect sizes, observation counts, uncertainty, and methodological limitations.

Repeated observations of the same question should not automatically be treated as statistically independent measurements.

The initial pilot should be regarded as a feasibility and methodology-validation exercise rather than a statistically conclusive demonstration of commercial GEO effectiveness.

### 6.8 Agentic Workflow Evaluation

In addition to evaluating customer discoverability, the proposed platform must evaluate the effectiveness of its own intelligence workflows.

A comparative assessment should examine three implementation approaches:

1. A conventional manually executed GEO assessment.
2. A deterministic assessment workflow supplemented by language-model assistance.
3. A bounded agentic workflow coordinating research, analysis, recommendation generation, and validation.

Each approach should process comparable business inputs and produce assessment outputs evaluated using a consistent quality rubric.

Relevant operational measurements include:

- Assessment completion time.
- Human review effort.
- Model inference expenditure.
- External data acquisition costs.
- Technical audit accuracy.
- Business-claim verification accuracy.
- Recommendation relevance.
- Recommendation actionability.
- Evidence completeness.
- Workflow failure and recovery rates.

Where practicable, independent reviewers should evaluate anonymized assessment outputs without knowing which workflow produced them.

This comparison is necessary because additional agentic capabilities may increase complexity and inference expenditure without necessarily improving customer value.

The preferred architecture should be determined by observed quality, reliability, operational cost, and commercial requirements rather than by the number of autonomous agents deployed.

### 6.9 Commercial Validation

The commercial hypothesis established in Section 04 requires independent validation.

Technical improvements in visibility do not automatically establish willingness to pay, customer retention, or sustainable service economics.

The proposed commercial validation process should include:

- Structured interviews with local business owners.
- Initial GEO assessments using verified business information.
- Paid pilot offerings.
- Customer feedback on report usefulness and recommendation relevance.
- Measurement of implementation acceptance.
- Tracking of onboarding and recurring service costs.
- Evaluation of customer renewal decisions.
- Analysis of contribution margins.

Commercial validation should distinguish interest expressed during customer interviews from actual purchasing behavior.

The service should not progress to extensive platform development solely because prospective customers express general interest in AI or generative search.

Instead, investment decisions should be based on evidence that customers recognize the identified problem, value the proposed service, and are willing to pay for its delivery.

The initial commercial objective is to establish a repeatable and economically sustainable service for a narrowly defined customer segment.

### 6.10 Findings and Interpretation

The literature reviewed in this publication supports several preliminary conclusions.

Generative search introduces visibility and attribution considerations that extend beyond conventional search-result rankings. Existing SEO foundations remain important, while citation quality and factual representation require independent evaluation.

Research into agentic workflows provides a plausible architectural foundation for coordinating complex assessment activities, although the operational advantages of the proposed application remain unverified.

The illustrative HVAC case demonstrates how these research foundations could be integrated into a local-business assessment methodology.

The proposed Generative Visibility Index offers a potential mechanism for simplifying customer-facing reporting, provided its dimensions, weights, and limitations remain transparent.

However, the effectiveness of the proposed optimization methodology, the reliability of its measurements, and the commercial viability of the local-first strategy have not yet been established experimentally.

The appropriate next step is therefore a bounded proof of concept and controlled local-market pilot rather than immediate large-scale platform deployment.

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

## 08 / Conclusion

Generative Engine Optimization represents an emerging evolution of digital discoverability, extending established SEO practices to address visibility, citation, and accurate business representation within AI-generated responses.

For boutique technology firms, this presents a potential commercial opportunity to deliver specialized GEO services to small and medium-sized businesses through geographic and industry-focused strategies.

The proposed AM Analytica Agentic GEO Platform establishes a conceptual framework integrating verified business knowledge, intelligent assessment, evidence-backed optimization, human governance, and continuous evaluation. Its hybrid architecture balances agentic intelligence with deterministic workflows to manage operational complexity and delivery costs.

The proposed Generative Visibility Index and experimental evaluation methodology provide a foundation for investigating technical effectiveness and commercial viability.

However, platform dependencies, measurement uncertainty, attribution challenges, and unvalidated customer demand necessitate a disciplined implementation approach.

AM Analytica recommends beginning with local-market validation and a read-only assessment engine, introducing agentic automation incrementally as its value is demonstrated.

Ultimately, responsible GEO should prioritize trustworthy business representation and measurable customer value over the pursuit of visibility alone.

## 09 / References

[1] Google. In-Depth Guide to How Google Search Works. Google Search Central. [Undated]. Accessed December 5, 2026. https://developers.google.com/search/docs/fundamentals/how-search-works

[2] P. Lewis et al. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. Advances in Neural Information Processing Systems, 2020. https://doi.org/10.48550/arXiv.2005.11401

[3] P. Aggarwal et al. GEO: Generative Engine Optimization. Proceedings of the 30th ACM SIGKDD Conference on Knowledge Discovery and Data Mining, pp. 5–16, 2024. https://doi.org/10.1145/3637528.3671900

[4] Google. Guide to Optimizing for Generative AI Features on Google Search. Google Search Central. Accessed December 5, 2026. https://developers.google.com/search/docs/fundamentals/ai-optimization-guide

[5] A. Chapekis and A. Lieb. Google Users Are Less Likely to Click on Links When an AI Summary Appears in the Results. Pew Research Center, July 22, 2025. https://www.pewresearch.org/short-reads/2025/07/21/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/

[6] V. Do, S. Sood and C. Johnston. Analysis on Artificial Intelligence Use by Businesses in Canada, Second Quarter of 2026. Statistics Canada, June 11, 2026. https://www150.statcan.gc.ca/n1/pub/11-621-m/11-621-m2026010-eng.htm

[7] N. F. Liu, T. Zhang and P. Liang. Evaluating Verifiability in Generative Search Engines. Findings of the Association for Computational Linguistics: EMNLP 2023, pp. 7001–7025, 2023. https://doi.org/10.18653/v1/2023.findings-emnlp.467

[8] Anthropic. Building Effective Agents. December 19, 2024. https://www.anthropic.com/research/building-effective-agents

[9] Innovation, Science and Economic Development Canada. Key Small Business Statistics 2025. 2025. https://ised-isde.canada.ca/site/sme-research-statistics/en/key-small-business-statistics/key-small-business-statistics-2025

[10] Google. Tips to Improve Your Local Ranking on Google. Google Business Profile Help. [Undated]. Accessed December 5, 2026. https://support.google.com/business/answer/7091/

[11] Regional Municipality of Durham. Business Directory. [Undated]. Accessed December 5, 2026. https://www.durham.ca/doing-business/business-directory

[12] Town of Whitby. Economic Development. [Undated]. Accessed December 5, 2026. https://www.whitby.ca/business-and-economy/economic-development/

[13] Semrush. AI Visibility Toolkit. Product Documentation. [Undated]. Accessed December 5, 2026. https://www.semrush.com/kb/1493-ai-visibility-toolkit

[14] BrightLocal. Local AI Visibility Tracker. Product Documentation. [Undated]. Accessed December 5, 2026. https://www.brightlocal.com/local-seo-tools/local-ai-visibility/

[15] S. Yao et al. ReAct: Synergizing Reasoning and Acting in Language Models. International Conference on Learning Representations, 2023. https://doi.org/10.48550/arXiv.2210.03629

[16] LangChain. LangGraph: Persistence. Technical Documentation. [Undated]. Accessed December 5, 2026. https://docs.langchain.com/oss/python/langgraph/persistence

[17] Google. Search Console API Reference. Google for Developers. [Undated]. Accessed December 5, 2026. https://developers.google.com/webmaster-tools/v1/api_reference_index

[18] Google. Business Profile APIs Policies. Google for Developers. [Undated]. Accessed December 5, 2026. https://developers.google.com/my-business/content/policies

[19] Microsoft. Introducing AI Performance in Bing Webmaster Tools Public Preview. February 10, 2026. https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/

[20] OpenAI. Web Search. API Documentation. [Undated]. Accessed December 5, 2026. https://developers.openai.com/api/docs/guides/tools-web-search

[21] OWASP Foundation. LLM01:2026 Prompt Injection. OWASP Generative AI Security Project, 2026. https://genai.owasp.org/llm2026/llm012026-prompt-injection/

[22] National Institute of Standards and Technology. Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile. NIST AI 600-1, July 2024. https://doi.org/10.6028/NIST.AI.600-1

[23] Google. Traffic-Source Dimensions. Google Analytics Help. [Undated]. Accessed December 5, 2026. https://support.google.com/analytics/answer/15567068

[24] R. Kohavi et al. Controlled Experiments on the Web: Survey and Practical Guide. Data Mining and Knowledge Discovery, vol. 18, pp. 140–181, 2009. https://doi.org/10.1007/s10618-008-0114-1

[25] Google. Spam Policies for Google Web Search. Google Search Central. Accessed December 5, 2026. https://developers.google.com/search/docs/essentials/spam-policies

[26] Competition Bureau Canada. Online Reviews Posted by Employees: Businesses Could Be Liable. January 18, 2024. https://www.canada.ca/en/competition-bureau/news/2024/01/online-reviews-posted-by-employees-businesses-could-be-liable.html

[27] Government of Canada. Personal Information Protection and Electronic Documents Act. Statutes of Canada 2000, Chapter 5. https://laws-lois.justice.gc.ca/eng/acts/P-8.6/

[28] Office of the Privacy Commissioner of Canada. PIPEDA Fair Information Principles. Accessed December 5, 2026. https://www.priv.gc.ca/en/privacy-topics/privacy-laws-in-canada/the-personal-information-protection-and-electronic-documents-act-pipeda/p_principle/

[29] Canadian Privacy Regulators. Principles for Responsible, Trustworthy and Privacy-Protective Generative AI Technologies. 2023. https://www.priv.gc.ca/en/privacy-topics/technology/artificial-intelligence/gd_principles_ai/

[30] Canadian Radio-television and Telecommunications Commission. Canada's Anti-Spam Legislation: Guidance on Implied Consent. Accessed December 5, 2026. https://crtc.gc.ca/eng/com500/guide.htm

[31] OWASP Foundation. LLM03:2026 Excessive Agency. OWASP Generative AI Security Project, 2026. https://genai.owasp.org/llm2026/llm032026-excessive-agency/

## About AM Analytica

AM Analytica Inc. is a boutique digital and AI transformation firm specializing in artificial intelligence, data engineering, cloud infrastructure, technology governance, and digital transformation.

Through research, engineering, and practical innovation, AM Analytica seeks to make emerging technologies accessible and commercially meaningful for businesses.

**Website:** [amanalytica.com](https://amanalytica.com)

**Contact:** [info@amanalytica.com](mailto:info@amanalytica.com)
