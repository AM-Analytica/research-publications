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
