# Generative Engine Optimization with an Agentic System

## From Static Heuristics to Self-Evolving Content Visibility

**Anupam Mahapatra & Mona Lisa Senapati**

AM Analytica Inc. | amanalytica.com

info@amanalytica.com

> Static GEO heuristics cannot keep pace with black-box generative engines; an agentic, self-evolving system can adapt content strategies in real time — but the framework is conceptual, and the foundations must be built now.

Draft • Version 0.1.0

---

## 01 / Executive summary

Generative Engine Optimization (GEO) is the practice of optimizing content for visibility and attribution within AI-generated search responses. As generative engines (GEs) — systems that use large language models (LLMs) to synthesize multi-source summaries rather than return ranked link lists — capture a growing share of informational queries, traditional search engine optimization (SEO) techniques are no longer sufficient [1].

This white paper makes three arguments. First, the shift from ranked results to synthesized answers fundamentally changes what visibility means: content must be included and cited in a generated response, not merely ranked. Second, existing GEO methods are static heuristics — manual tactics like adding citations, statistics, or quotations — that cannot adapt to the black-box, fast-moving nature of generative engines [1], [2]. Third, an agentic system that autonomously selects, applies, and refines GEO strategies based on real-time feedback offers a scalable path forward [2].

The evidence is grounded in peer-reviewed research: Aggarwal et al. demonstrated that GEO methods can boost content visibility by up to 40% in generative engine responses [1], and Yuan et al. showed that an agentic, self-evolving approach outperforms 14 static baselines across 3 datasets [2]. The proposed agentic framework in this paper is **conceptual** — it has not been implemented or validated as a production system. Technical leaders should treat it as a design target, not a deployed capability.

## 02 / Background and problem statement

### What is Generative Engine Optimization

A generative engine is a search system that uses an LLM to gather, synthesize, and summarize information from multiple sources in response to a user query [1]. Unlike traditional search engines, which return a ranked list of links, GEs generate a synthesized answer that may cite, quote, or paraphrase source content without requiring the user to click through. Examples include Perplexity, ChatGPT Search, and Microsoft Copilot — systems that are distinct from Google's AI Overviews, which augment rather than replace traditional search results [3].

GEO is the practice of optimizing content so that it appears, is cited, and is accurately represented within GE responses. Where SEO optimizes for ranking position on a results page, GEO optimizes for inclusion and attribution within a generated summary. The two disciplines overlap — authoritative content, clean structure, and entity clarity serve both — but the optimization target differs.

### The problem with SEO and why it matters now

Traditional search is not disappearing, but its informational share is eroding. AI search traffic grew approximately 16× from 2024 to 2026 [4], and ChatGPT alone reached over 400 million weekly active users by January 2026 [5]. Google AI Overviews now appear on a significant and growing share of queries in the United States [6], reducing click-through rates to source sites by synthesizing answers directly.

This shift creates two problems for content creators. First, zero-click search is accelerating: GE responses synthesize content without requiring users to visit source pages, reducing referral traffic even when content is correctly cited. Second, existing GEO methods are static. Aggarwal et al. identified nine optimization tactics — including statistics addition, citation insertion, quotation addition, and fluency optimization — but each is applied manually, is domain-specific, and degrades as generative engines update their underlying models [1]. Yuan et al. confirmed that static heuristics and single-prompt optimization methods "cannot flexibly adapt to diverse content or the changing behaviors of generative engines" and require "an impractical amount of interaction feedback from the engines" [2].

The core problem is that content creators cannot manually keep pace with black-box, fast-moving generative engines. A static checklist applied once is obsolete by the next engine update. What is needed is a system that adapts continuously.

## 03 / Related research and literature review

Aggarwal et al. introduced the GEO paradigm at KDD 2024, defining generative engines as a formal research object and proposing GEO-bench, a large-scale benchmark of diverse user queries across multiple domains [1]. Their evaluation of nine optimization methods across 10,000 search queries demonstrated that GEO can boost visibility by up to 40% in generative engine responses, with domain-specific tactics significantly outperforming generic ones. Notably, they showed that GEO is especially beneficial for lower-ranked websites, which historically struggle to compete on traditional SEO signals like backlinks and domain authority [1].

Yuan et al. extended this work with AgenticGEO, a self-evolving agentic framework that formulates GEO optimization as a content-conditioned control problem [2]. Unlike fixed-strategy methods, AgenticGEO employs a MAP-Elites archive to evolve diverse, compositional strategies and introduces a Co-Evolving Critic — a lightweight surrogate that approximates engine feedback for content-specific strategy selection. Through in-domain and cross-domain experiments on two representative engines, AgenticGEO outperformed 14 baselines across 3 datasets and demonstrated robust transferability [2].

On the industry side, Search Engine Journal proposed a maturity model for agentic SEO spanning five levels — from Level 0 (manual SEO) to Level 4 (autonomous acquisition systems tied to revenue) [3]. Contentful published three GEO playbooks addressing content, technical, and authority dimensions [7], and Search Engine Land outlined an enterprise blueprint for AI search visibility built on four foundational elements: technical accessibility, helpful content, entity optimization, and authority [8].

The research gap: no published framework combines agentic automation with domain-specific GEO strategy at the enterprise content-operations level. Academic work optimizes content for a single engine response [1], [2]; industry frameworks describe maturity models and playbooks [3], [7], [8] but do not propose an autonomous, self-refining system. This paper bridges that gap.

## 04 / Proposed approach and methodology

We propose a four-layer agentic framework for enterprise GEO. The framework is **conceptual** — it is informed by the evidence above but has not been implemented or validated as a production system.

### Layer 1 — Content analysis

An agent ingests the enterprise content inventory, maps each content item to an entity taxonomy (products, concepts, authors, organizational entities), and identifies visibility gaps. This layer answers: what content do we have, what entities does it cover, and where are we invisible to GEs?

### Layer 2 — Strategy selection

Based on content type, query intent, and domain, the agent selects domain-appropriate GEO tactics. Aggarwal et al. demonstrated that tactic efficacy varies significantly by domain — for example, citation insertion improved visibility by 115.1% for Rank-4 sources in the "Law & Government" category, while authoritative language performed better in "Debate" and "History" [1]. The agent encodes these domain-tactic mappings as configuration rules.

### Layer 3 — Optimization execution

The agent applies the selected tactics to source content: inserting citations, adding relevant statistics, improving fluency, and adding quotations where appropriate [1]. Content modifications are versioned and reversible. The agent does not publish — a human reviews each modification before it goes live, per the editorial guidelines requiring human review before publication.

### Layer 4 — Feedback loop

The agent monitors generative engine responses for queries relevant to the enterprise's content. For each query, it checks: did our content appear in the response, was it cited, and was the attribution accurate? The agent evaluates tactic effectiveness per domain and refines its strategy selection accordingly. This mirrors Yuan et al.'s Co-Evolving Critic approach — a surrogate that approximates engine feedback without requiring direct API access to the engine's internals [2].

### Relationship to AgenticGEO

Yuan et al.'s AgenticGEO optimizes content via evolutionary search over engine feedback signals [2]. Our framework targets a different layer: enterprise content operations at the content management system (CMS) and workflow level. Where AgenticGEO asks how to optimize a single content item for a single engine response, our framework asks how to manage GEO across a content portfolio at scale. The two are complementary — AgenticGEO could serve as the optimization engine within our Layer 3.

## 05 / Technical architecture

**Figure 1.** Proposed four-layer agentic GEO architecture — content analysis, strategy selection, optimization execution, and feedback loop. Solid borders indicate implemented capabilities; dashed borders indicate planned capabilities.

The architecture flows sequentially: content sources enter Layer 1 for entity analysis, flow to Layer 2 for strategy selection based on domain-tactic mappings, proceed to Layer 3 for tactic application with versioning and human review, and feed into the planned Layer 4 feedback loop that monitors GE responses and refines strategy back at Layer 2. Impact Yellow (`#F2D64B`) accents mark the feedback loop — the key innovation — while Charcoal (`#161616`) borders define implemented components and dashed borders mark planned ones.

The agent's strategy selection configuration is expressed as domain-tactic mapping rules:

```yaml
version: "0.1.0"
status: conceptual
strategy_selection:
  domains:
    facts:
      tactics:
        - cite_sources
        - statistics_addition
      priority: high
    history:
      tactics:
        - quotation_addition
        - authoritative_language
      priority: medium
    debate:
      tactics:
        - authoritative_language
      priority: medium
  content_types:
    technical_documentation:
      tactics: [cite_sources, fluency_optimization]
    marketing_copy:
      tactics: [statistics_addition, quotation_addition]
  feedback:
    engine_monitoring: planned
    visibility_measurement: planned
    strategy_refinement: planned
```

**Listing 1.** Agent strategy selection configuration in YAML. Domain-tactic mappings are derived from Aggarwal et al.'s findings [1]. `status: conceptual` indicates the framework has not been implemented.

| Dimension | Static GEO | Agentic GEO | Advantage |
|---|---|---|---|
| Adaptation | Manual; updated per release cycle | Continuous; agent refines per feedback cycle | Responds to engine changes without human intervention |
| Scalability | Per-content-item; manual effort scales linearly | Portfolio-level; agent processes inventory in bulk | Feasible for large content estates |
| Feedback | None; no visibility measurement | Agent monitors GE responses and evaluates tactic efficacy | Closed-loop improvement |
| Domain specificity | Manual domain analysis; one-time | Agent learns domain-tactic efficacy from feedback | Improves over time |
| Manual effort | High; every content item optimized by hand | Low; human reviews agent modifications only | Reduces cost of GEO at scale |

**Table 1.** Static vs. agentic GEO approaches across five operational dimensions.

## 06 / Evaluation and findings

### Evidence from peer-reviewed research

Aggarwal et al. evaluated nine GEO methods across 10,000 search queries on a system resembling BingChat, using two metrics: Position-Adjusted Word Count (measuring content inclusion and citation position) and Subjective Impression (measuring overall response quality) [1]. Their results demonstrated that GEO methods improved content visibility by up to 40% in generative engine responses, that domain-specific tactics significantly outperformed generic ones, and that GEO is especially beneficial for lower-ranked websites which lack the backlink and domain-authority signals that traditional SEO rewards [1].

Yuan et al. evaluated AgenticGEO through in-domain and cross-domain experiments on two representative generative engines, comparing against 14 baselines across 3 datasets [2]. AgenticGEO achieved state-of-the-art performance and demonstrated robust transferability — strategies optimized for one engine generalized to another without retraining [2].

### Practical application

For an enterprise content team, an agentic GEO system would enable the following workflow:

1. **Audit** — the agent ingests the content inventory and identifies which content is invisible to GEs for relevant queries.
2. **Prioritize** — the agent ranks content by business value and visibility gap, surfacing the highest-impact optimization targets.
3. **Optimize** — the agent applies domain-appropriate tactics and produces modified content for human review.
4. **Monitor** — the agent checks GE responses for target queries, measures whether optimized content now appears, and refines strategy.

### Market context

The AI search market reached approximately $12.4 billion in 2025 and is projected to grow to $42.8 billion by 2028, representing a 51% compound annual growth rate [9]. McKinsey estimates that $750 billion in U.S. revenue will flow through AI-powered search by 2028 [8]. These figures underscore the strategic urgency: organizations that do not optimize for generative engine visibility risk losing informational share of voice as the channel matures.

### Important caveat

The research findings above are from peer-reviewed academic publications [1], [2] and industry reports [3], [4], [5], [6], [7], [8], [9]. They are not our own benchmarks. We have not implemented or validated the proposed agentic framework; the framework's evaluation is a future milestone.

## 07 / Limitations and future work

### Limitations

- The proposed framework is **conceptual**. No production implementation exists. The four-layer architecture is a design target informed by research evidence, not a validated system.
- Generative engine APIs are black-box. The feedback loop depends on indirect visibility measurement — querying the engine and inspecting the response — rather than structured API access to ranking or inclusion signals.
- GEO tactics may not generalize across all generative engines. Aggarwal et al. noted that efficacy varies across domains [1]; cross-engine generalization is even less certain.
- Over-optimization poses an ethical risk. Tactics like keyword stuffing or excessive quotation addition could degrade content quality or mislead engines. The agent must operate within guardrails that preserve content integrity.
- The framework depends on human review before publication. The agent proposes modifications; a human approves them. This is a feature, not a limitation — but it means throughput is bounded by human review capacity.

### Future work

- **Prototype the feedback loop** with a specific generative engine that offers API access (e.g., Perplexity) to validate the visibility-measurement approach.
- **Benchmark agentic GEO against manual GEO** in a controlled enterprise setting — same content, same queries, same engine — to quantify the performance differential.
- **Develop governance guardrails** for agentic content modification: maximum edit scope, prohibited tactics, content-quality thresholds, and audit trails for all agent actions.
- **Integrate with AgenticGEO** [2] as the optimization engine within Layer 3, leveraging its evolutionary search and Co-Evolving Critic for strategy refinement.

## 08 / Conclusion

The shift from ranked search results to synthesized generative answers is the most significant change in search behavior since the introduction of mobile-first indexing. Static GEO heuristics — applied manually, domain by domain — cannot keep pace with black-box engines that update their models continuously.

An agentic system that autonomously selects, applies, and refines GEO strategies based on real-time feedback offers a scalable path forward. The research evidence supports the approach: static GEO improves visibility by up to 40% [1], and agentic GEO outperforms 14 static baselines across 3 datasets [2]. The proposed four-layer framework is conceptual, not deployed; but its foundations — entity-structured content, domain-tactic mappings, and feedback-driven refinement — are buildable today.

Technical leaders should begin investing in the data and entity foundations now. The agentic layer can be added when production tooling matures, but the content architecture it depends on must already be in place.

## 09 / References

[1] P. Aggarwal, V. Murahari, T. Rajpurohit, A. Kalyan, K. Narasimhan, and A. Deshpande. GEO: Generative Engine Optimization. In Proceedings of the 30th ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD '24), pages 5–16. August 2024. https://doi.org/10.1145/3637528.3671900.

[2] J. Yuan, J. Wang, Z. Wang, Q. Sun, R. Wang, and J. Li. AgenticGEO: A Self-Evolving Agentic System for Generative Engine Optimization. arXiv:2603.20213. March 2026. https://arxiv.org/abs/2603.20213.

[3] Search Engine Journal. Deploying Agentic AI For SEO: A Playbook For Technology Leaders. 2025. https://www.searchenginejournal.com/deploying-agentic-ai-for-seo-a-playbook-for-technology-leaders/559800.

[4] SE Ranking. Analysis of Top AI Search Engines: Who Is Catching Up to ChatGPT? June 2026. https://seranking.com/blog/google-ai-overviews-research/.

[5] StatCounter. Search Engine Market Share Worldwide. 2026. https://gs.statcounter.com/search-engine-market-share.

[6] BrightEdge. Weekly AI Search Insights: AI Overviews One-Year Presence and Size. February 2026. https://www.brightedge.com/resources/weekly-ai-search-insights/.

[7] Contentful. Three GEO Playbooks to Prepare Content for Generative Search. June 2025. https://www.contentful.com/blog/geo-playbooks-prepare-content-generative-search.

[8] Search Engine Land. The Enterprise Blueprint for Winning Visibility in AI Search. 2026. https://searchengineland.com/enterprise-blueprint-ai-search-visibility-466262.

[9] GrackerAI. State of GEO 2026 Data Sheet. 2026. https://gracker.ai/data-and-research-reports/state-of-geo-2026-data-sheet.

## About AM Analytica

AM Analytica Inc. | amanalytica.com | info@amanalytica.com