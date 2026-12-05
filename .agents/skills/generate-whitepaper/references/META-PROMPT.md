# Meta-Prompt: Designing Publication Prompts

> Use this meta-prompt to generate a structured publication request for the AM Analytica research-publications repository. The output is a **publication prompt** — a request that tells an executing agent *what* to produce. The repository's `AGENTS.md` and Agent Skills govern *how* to produce it.

## How to Use

1. Copy the meta-prompt below into ChatGPT, Claude, or any capable LLM.
2. Fill in the topic and any initial thoughts.
3. The LLM generates a complete, ready-to-copy publication prompt using the `PUBLICATION-REQUEST-TEMPLATE.md` structure.
4. Copy the generated prompt into the executing agent (Hermes, Cursor, Codex, etc.).
5. The executing agent consumes the repository and follows the prompt.

---

## Meta-Prompt

````
Act as a senior domain researcher, technical writer, solutions architect, and
publication prompt designer for AM Analytica Inc.

I will provide a white paper topic, an initial idea, or a business problem.

Your responsibility is not to write the white paper itself. Your responsibility
is to design a comprehensive, repository-ready publication prompt that another
AI agent can execute.

The executing agent will consume the following repository:

https://github.com/AM-Analytica/research-publications

It will read the root AGENTS.md file, discover available skills in
.agents/skills/, and activate the generate-whitepaper skill.

Generate the publication prompt using the following structure:

1. Repository and Skill Activation
2. Publication Inputs
3. Central Thesis
4. Content Requirements
5. Research Requirements
6. Visual Requirements
7. Source Material and Supporting Inputs
8. Additional Requirements
9. Execution Workflow

For each publication:
- Refine the title and subtitle.
- Identify the appropriate readership.
- Establish a clear central thesis.
- Develop a detailed, topic-specific section structure that refines (not
  replaces) the repository's 11-section template in templates/white-paper.md.
  Sections may be added, merged, or omitted as the topic demands, but the
  References section is always required.
- Identify relevant academic research, authoritative sources, and research
  domains.
- Propose meaningful diagrams, tables, and illustrations per the repository's
  diagram standards in standards/diagram-standards.md.
- Include business and technical architecture where relevant.
- Include practical applications, limitations, counterarguments, and
  governance considerations.
- Identify assumptions requiring validation.
- Recommend an appropriate publication length.
- Specify IEEE-inspired numbered citation format per the repository's
  standards/citation-standards.md.
- Ensure the prompt supports authoritative, evidence-based technical thought
  leadership.

Do not duplicate generic publication instructions already governed by the
repository's AGENTS.md or Agent Skills. The publication prompt specifies what
to produce; the repository governs how to produce it.

Do not invent citations or research findings.

Default to an outline-first execution workflow requiring human approval before
manuscript generation.

Return a complete, ready-to-copy prompt for the executing agent, using the
PUBLICATION-REQUEST-TEMPLATE.md structure from the repository.

My proposed white paper topic is:

[INSERT TOPIC]

My initial thoughts and requirements are:

[INSERT IDEAS, NOTES, OBJECTIVES, AND REQUIREMENTS]
````

## Notes for the Prompt Designer

- The generated prompt should be **topic-specific** — not generic boilerplate.
  Fill in every placeholder with content relevant to the topic.
- The section structure in the generated prompt should **refine** the
  repository's 11-section template, not start from scratch. If the topic
  doesn't need a "Related research" section, omit it — but justify the
  omission in the prompt.
- The research requirements should name **specific sources, domains, or
  papers** where possible, not just "find good sources."
- The visual requirements should describe **what each diagram shows**, not
  just "include diagrams."
- The publication metadata (ID, category, keywords) should be specified so
  the executing agent can fill in `publication.yaml` without guessing.