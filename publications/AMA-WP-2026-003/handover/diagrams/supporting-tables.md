# Supporting tables and design inputs (proposed, not manuscript baseline)

## SEO vs GEO (Section 02)
| Dimension | SEO | GEO |
|---|---|---|
| Objective | Search result visibility | Generated answer visibility |
| Unit | Document/page | Entity/evidence/context |
| Indicators | Rankings, impressions, traffic | Mentions, citations, recommendations, accuracy |
| Foundations | Accessibility, relevance, authority | Same plus information suitability |
| Outcomes | Leads/conversions | Leads/conversions; attribution incomplete |

## Customer segments (Section 04)
HVAC, plumbing/electrical, automotive and restaurants: proposed high priority; accounting, retail, dental, real estate: medium; agencies: expansion. Healthcare/real estate higher compliance complexity. Local-first vs global-first: bounded geography and industry, direct relationships, personalized onboarding and potentially lower initial complexity versus larger reach, standardized onboarding, greater jurisdiction/domain complexity; not guaranteed advantages. Competitors Semrush and BrightLocal already provide AI visibility features; differentiation hypothesis is verified business knowledge, managed implementation and local contextual service.

## Commercial service categories
GEO Assessment (one-time), GEO Monitor (recurring), Managed GEO (recurring implementation support), agency white-label later. Illustrative model: 25 customers × CAD149 = 3725 monthly revenue; 4 runs × CAD3 + 45 min × CAD60/hr = CAD57 variable/customer; shared infrastructure CAD150; modeled contribution CAD2150, not net profit. Excludes acquisition, development, onboarding, taxes and other overhead.

## Proposed implementation profile (Section 05)
Python/FastAPI, LangGraph or equivalent, Pydantic, HTTPX/BeautifulSoup/selective Playwright, LiteLLM or equivalent, PostgreSQL, pgvector only as needed, S3-compatible storage, worker/scheduler, lightweight web UI, managed identity, OpenTelemetry, Docker, HTML/PDF reports. No mandatory stack or tested dependencies. Logical workers: research, assessment, strategy, validation; deterministic orchestrator and shared tools.

## Integration matrix
Search Console authorized API/exports; Business Profile customer data then approved API; Bing reports/exports; OpenAI search API probes; consumer Google/ChatGPT only permitted observation or validated provider; website controlled crawl; competitor data permitted collection; analytics authorized integration; vendor datasets license/quality/cost evaluation. Separate series.

## Evaluation metrics (Section 06)
Mention responses/eligible responses; recommended responses/eligible recommendation responses; cited business-owned source responses/eligible responses; correct claims/evaluable claims; verification coverage=evaluable/all material claims; intent categories meeting threshold/eligible categories; target appearances/all defined competitor appearances; supported citations/evaluated citations; cost/completed assessments. Preserve denominators and unknowns.

Hypothetical GVI weights and values in Figure 15. Pilot design in Figure 16. Illustrative observation-cost example: 10 customers × 40 questions × 3 platforms × 3 repeats × 4 runs = 14,400 monthly observations; CAD0.02 each = CAD288; 45 min/customer at CAD60/hr = CAD450; revenue CAD1490; modeled contribution CAD752 before other costs.

## Risks and acceptance gates (Section 07)
Critical: access, API/consumer comparability, demand, prompt injection, unauthorized changes, tenant leakage. High: drift, variability, costs, competition, fabricated facts, composite misuse, regulatory risk. Medium: overengineering. Proposed targets: 15 interviews, two permitted channels, three willing pilots; MVP five representative assessments; compare workflows; paying customers and security tests; retention and second industry/region repeatability. No unauthorized changes or cross-tenant access in tests; no fabricated approved claims; evidence and approval records required. Targets are illustrative and need calibration.
