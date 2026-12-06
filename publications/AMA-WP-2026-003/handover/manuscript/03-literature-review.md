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
