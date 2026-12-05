# [White Paper Title]

## [Subtitle describing the research contribution]

**[Author name] & [Co-author name]**

AM Analytica Inc. | amanalytica.com

info@amanalytica.com

> [One-sentence thesis or key research proposition.]

Draft • Version 0.1.0

---

## 01 / Executive summary

[Summarize the problem, research contribution, proposed approach and principal findings. Distinguish demonstrated results from intended capabilities.]

### Scope and contribution

[Define the audience, scope and boundaries.]

### Evidence and maturity

[State whether this is conceptual research, a prototype, validated implementation or production deployment.]

## 02 / Background and problem statement

### Understanding traditional SEO

Conventional search engines operate through a multi-stage pipeline: web crawlers discover and index pages; ranking algorithms evaluate relevance signals — including keywords, backlinks, domain authority, page speed, and structured data — to order results on search engine results pages (SERPs) [12]. Technical SEO encompasses the engineering practices that make websites crawlable and indexable: site architecture, XML sitemaps, structured data markup, and mobile optimization [12].

Local SEO adds a geographic dimension. Businesses optimize Google Business Profiles (GBPs), Bing Places listings, and local citations — consistent name, address, and phone (NAP) data across directories — to appear in local search results and map packs [17], [18]. Google's local ranking factors are based primarily on relevance, distance, and prominence: how well a business profile matches the query, how close it is to the searcher, and how widely it is recognized [18].

The traditional customer discovery journey follows a linear path: a user enters a query, reviews ranked results, clicks through to a website, and converts — whether that means making a purchase, booking an appointment, or calling a business [12]. SEO optimizes each step of this funnel: ranking drives visibility, click-through drives traffic, and content quality drives conversion.

### Understanding generative search

Generative search engines use LLMs to answer user queries by synthesizing information from multiple retrieved sources rather than returning a ranked list of links [1], [2]. The technical foundation is retrieval-augmented generation (RAG), which combines a model's parametric knowledge — facts learned during training — with non-parametric memory — real-time retrieval from external sources [2]. When a user submits a query, the system expands and reformulates it (query fan-out), retrieves relevant documents, performs entity recognition to identify businesses and products as discrete entities, selects evidence from retrieved sources, and generates a synthesized answer with citations [2], [4].

This process differs fundamentally from traditional search retrieval. In conventional search, the engine retrieves documents that match the query; the user reads the documents. In generative search, the engine reads the documents and composes an answer on the user's behalf [1], [4]. The distinction between search retrieval (finding documents), model training (learning from data), and answer generation (composing responses) is important: GE systems do not simply retrieve — they interpret, synthesize, and cite [2].

Contemporary platforms illustrate this diversity. Google AI Overviews and AI Mode generate summarized answers atop traditional results [17]. ChatGPT Search performs web searches and cites sources within conversational responses [14]. Perplexity provides cited answers and a publisher revenue-sharing program [15]. Microsoft Copilot integrates search into productivity workflows [16]. Each platform has a different architecture, different citation practices, and different treatment of local business information [4], [22]. It would be inaccurate to imply that all platforms share identical internal architectures.

### Why GEO is the next frontier

GEO represents an emerging extension of traditional SEO that addresses the shift from ranked documents to synthesized answers [1]. Several developments make GEO increasingly relevant:

- **Zero-click search is accelerating.** Google still holds approximately 90% of global search market share [5], but in early 2026, 68% of Google searches ended without a click — up from approximately 50% in 2019 [25], [27]. Google's AI Mode reached a 93% zero-click rate [26], [27]. When AI summaries appear, users click traditional results only 8% of the time, compared to 15% without summaries [21], [11]. This means businesses that rely on organic search traffic face a declining channel.

- **AI-generated recommendations are becoming a discovery channel.** AI platforms account for a growing share of website traffic [10], and 45% of US consumers used AI tools for local business recommendations in the past year, up from 6% the year before [24]. Google Business Profile accounted for 28.5% of all AI citations for local businesses across Google AI Overviews, AI Mode, and ChatGPT [23].

- **Traditional SEO metrics do not measure AI visibility.** Rankings on Google Maps do not translate directly to AI visibility: Google Maps mentions a tracked business in 66% of searches, but AI surfaces mention the same business only 32–38% of the time [23].

- **Citation accuracy is a concern.** A Tow Center study tested eight AI search engines and found that over 60% of citations were incorrect [22]. Liu et al. found that generative search engines have only 51.5% citation recall and 74.5% citation precision [4]. Inaccurate or missing business information in AI responses is a direct visibility problem.

| Dimension | Traditional SEO | GEO |
|---|---|---|
| Optimization target | Ranking position on SERP | Inclusion, citation, and representation in AI answers |
| Visibility metric | Rank, impressions, CTR | Mention rate, citation rate, citation accuracy |
| Content optimization | Keywords, metadata, backlinks | Entity clarity, factual completeness, source authority |
| Local visibility | Google Maps, GBP, local citations | AI recommendations, local AI mentions, business knowledge accuracy |
| Measurement tools | Search Console, analytics, rank trackers | AI visibility platforms (Profound, Otterly, Peec AI) |
| Primary risk | Ranking fluctuations | Zero-click, citation inaccuracy, representation errors |
| Cost barrier | Moderate (DIY to $500/month) | High ($99–$50,000+/month for enterprise tools) |

**Table 1.** SEO versus GEO comparison across seven operational dimensions.

Whether GEO is a distinct optimization discipline or an extension of SEO remains an open question. Google's own guidance states that foundational SEO practices — creating valuable, original content with clear structure — remain the starting point for generative AI features [17]. We do not claim that traditional SEO is obsolete; rather, GEO extends SEO into a new optimization layer where the target is not a ranking position but a synthesized answer [1], [3].

## 03 / Related research and literature review

[Compare relevant publications, standards and existing approaches. Identify the research gap.]

## 04 / Proposed approach and methodology

[Describe the design principles and methodology. Label proposed or planned components explicitly as conceptual, planned, implemented, or validated.]

## 05 / Technical architecture

[Insert a vector architecture diagram here. Use white or light grey nodes, charcoal labels and restrained yellow accents.]

**Figure 1.** [Descriptive figure caption and source.]

### Technical specification

[Describe interfaces, components, workflows and implementation details.]

```yaml
version: "1.0"
status: proposed
components:
  - name: example
    enabled: true
```

**Listing 1.** Illustrative YAML configuration.

### Comparison table

| Component | Purpose | Status |
|---|---|---|
| [Component] | [Description] | [Planned / validated] |

**Table 1.** [Descriptive caption.]

## 06 / Evaluation and findings

[Describe methods, evidence, metrics and results. If evaluation is pending, state the planned validation approach.]

## 07 / Limitations and future work

[Document assumptions, risks, unresolved questions and next steps.]

## 08 / Conclusion

[Restate the contribution and practical implications without overstating evidence.]

## 09 / References

[1] P. Aggarwal, V. Murahari, T. Rajpurohit, A. Kalyan, K. Narasimhan, and A. Deshpande. "GEO: Generative Engine Optimization." In Proceedings of the 30th ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD '24), pages 5–16. August 2024. https://doi.org/10.1145/3637528.3671900.

[2] P. Lewis, E. Perez, A. Piktus, F. Petroni, V. Karpukhin, N. Goyal, H. Küttler, M. Lewis, W. Yih, T. Rocktäschel, S. Riedel, and D. Kiela. "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks." In Advances in Neural Information Processing Systems (NeurIPS 2020). 2020. https://arxiv.org/abs/2005.11401.

[3] S. Yao, J. Zhao, D. Yu, N. Du, I. Shafran, K. Narasimhan, and Y. Cao. "ReAct: Synergizing Reasoning and Acting in Language Models." In Proceedings of the International Conference on Learning Representations (ICLR 2023). 2023. https://arxiv.org/abs/2210.03629.

[4] N. F. Liu, T. Zhang, and P. Liang. "Evaluating Verifiability in Generative Search Engines." In Findings of the Association for Computational Linguistics: EMNLP 2023, pages 7001–7025. December 2023. https://aclanthology.org/2023.findings-emnlp.467/.

[5] StatCounter. "Search Engine Market Share Worldwide." 2026. https://gs.statcounter.com/search-engine-market-share.

[6] StatCounter. "Search Engine Market Share — Desktop." 2026. https://gs.statcounter.com/search-engine-market-share/desktop.

[7] Similarweb. "AI Search Market Analysis." 2026. https://www.similarweb.com/.

[8] Google. "Google Search Ranking Documentation." 2026. https://developers.google.com/search/docs/fundamentals/search-ranking.

[9] Google. "Google Search Central — Search Engine Optimization (SEO) Guide." 2026. https://developers.google.com/search/docs/fundamentals/seo-starter-guide.

[10] SE Ranking. "Analysis of Top AI Search Engines: Who Is Catching Up to ChatGPT?" June 2026. https://seranking.com/blog/google-ai-overviews-research/.

[11] Search Engine Land. "Google's AI Overviews are Hurting Clicks: Pew Study." July 2025. https://searchengineland.com/google-ai-overviews-hurting-clicks-study-459434.

[12] S. Brin and L. Page. "The Anatomy of a Large-Scale Hypertextual Web Search Engine." Computer Networks and ISDN Systems, 30:107–117. 1998.

[13] J. Yuan, J. Wang, Z. Wang, Q. Sun, R. Wang, and J. Li. "AgenticGEO: A Self-Evolving Agentic System for Generative Engine Optimization." arXiv:2603.20213. March 2026. https://arxiv.org/abs/2603.20213.

[14] OpenAI. "Searching the web with ChatGPT." OpenAI Help Center. 2026. https://help.openai.com/en/articles/9237897-searching-the-web-with-chatgpt.

[15] Perplexity. "Welcoming Gannett to the Perplexity Publisher Program." July 2025. https://www.perplexity.ai/hub/blog/welcoming-gannett-to-the-perplexity-publisher-program.

[16] Microsoft. "Microsoft Copilot documentation." 2026. https://support.microsoft.com/en-us/copilot.

[17] Google Search Central. "Optimizing your website for generative AI features on Google Search." May 2026. https://developers.google.com/search/docs/fundamentals/ai-optimization-guide.

[18] Google. "Google Business Profile help — Improve your local ranking." 2026. https://support.google.com/business/answer/7091.

[19] Pew Research Center. "Google users are less likely to click on links when an AI summary appears in the results." July 2025. https://pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/.

[20] K. Jaźwińska and A. Chandrasekar. "AI search has a citation problem." Columbia Journalism Review / Tow Center for Digital Journalism. March 2025. https://www.cjr.org/tow_center/we-compared-eight-ai-search-engines-theyre-all-bad-at-citing-news.php.

[21] BrightLocal. "Study: AI local search data — What 200k local AI searches tell us about what businesses get recommended, and why your website matters." September 2026. https://www.brightlocal.com/research/local-ai-visibility-study/.

[22] BCC Interactive. "Local AI Search Statistics: How AI Finds Local Businesses." 2026. https://www.bccinteractive.com/blog/local-ai-search-statistics/.

[23] SparkToro / Datos. "In 2026, Less than One Third of Google Searches Still Send a Click." 2026. https://sparktoro.com/blog/in-2026-less-than-one-third-of-google-searches-still-send-a-click/.

[24] Omnibound. "Zero-Click Search Statistics (2026)." 2026. https://www.omnibound.ai/blog/zero-click-search-statistics.

[25] Bain & Company. "Goodbye Clicks, Hello AI: Zero-Click Search Redefines Marketing." September 2025. https://www.bain.com/insights/goodbye-clicks-hello-ai-zero-click-search-redefines-marketing/.

[26] Anthropic. "Building Effective Agents." December 2024. https://www.anthropic.com/engineering/building-effective-agents.

[27] National Institute of Standards and Technology. "AI Risk Management Framework (AI RMF 1.0): Generative Artificial Intelligence Profile." NIST AI 600-1. July 2024. https://www.nist.gov/itl/ai-risk-management-framework.

[28] Canadian Federation of Independent Business. "SMEs Digital Transformation Journey." 2025. https://cfib-fcei.ca/hubfs/research/reports/2025/SMEs%20Digital%20transformation%20journey%202025-EN.pdf.

[29] Statistics Canada. "Canadian Survey on Business Conditions — Artificial Intelligence Use." 2026. https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=3310116701.

[30] Region of Durham. "2025 Business Count Highlights." 2025. https://durham.ca/en/doing-business/resources/Documents/PlanningandDevelopment/2025-Business-Count-Highlights.pdf.

[31] Canadian Federation of Independent Business. "Small Business Digital Presence: Navigating Opportunities and Obstacles." September 2025. https://cfib-fcei.ca/en/research-economic-analysis/sme-digital-presence.

[32] Goodfirms. "Best Answer Engine Optimization Platforms 2026." September 2026. https://www.goodfirms.co/blog/best-aeo-software-vs-hiring-agency.

[33] V1BE. "Best GEO Tools 2026: 12 Platforms Ranked and Compared." October 2026. https://v1be.io/blog/best-geo-tools/.

[34] Promptive. "The Complete 2026 Guide to GEO and AI Visibility Platforms, 25 Tools Reviewed." 2026. https://getpromptive.ai/blog-ultimate-guide-geo-platforms-2026.

[35] CB Insights. "The GEO companies winning the AI search arms race." October 2025. https://www.cbinsights.com/research/geo-companies-winning-ai-search/.

## About AM Analytica

AM Analytica Inc. | amanalytica.com | info@amanalytica.com