# DDD Training Skills

A Claude Code plugin marketplace with the skills from the book *DDD Meets AI* by Annegret Junker.
The skills are maintained in [SamplesDddMeetAi](https://github.com/Grinseteddy/SamplesDddMeetAi); this repository packages them
as one plugin per chapter so you can install exactly the techniques you need.

## Install

In Claude Code:

```
/plugin marketplace add Grinseteddy/ddd-training-skills
/plugin install ddd-ch08-eventstorming@ddd-training-skills
```

Or from a shell:

```
claude plugin marketplace add Grinseteddy/ddd-training-skills
claude plugin install ddd-ch08-eventstorming@ddd-training-skills
```

Browse all plugins with `/plugin` → *Marketplaces*. Skills are namespaced by plugin,
e.g. `ddd-ch08-eventstorming:event-storming-interpreter`, so several chapters can
carry their own version of the same skill (the knowledge graph grows from Chapter 11
to Chapter 13, for instance) without clashing.

For a team, add the marketplace to a project's `.claude/settings.json`:

```json
{
  "extraKnownMarketplaces": {
    "ddd-training-skills": { "source": { "source": "github", "repo": "Grinseteddy/ddd-training-skills" } }
  },
  "enabledPlugins": {
    "ddd-ch08-eventstorming@ddd-training-skills": true
  }
}
```

## Download a single skill as a zip

Every skill is also packaged on its own in [`zip/`](zip), as
`zip/<plugin>/<skill>.zip`. Each zip holds one folder named after the skill, with its
`SKILL.md` and any `references/`, `scripts/` and `assets/` beside it. The two skills
used in the Chapter 4 exercises, for example, are
[`zip/ddd-ch04-ideation/brainstorm-participant.zip`](zip/ddd-ch04-ideation/brainstorm-participant.zip)
and [`zip/ddd-ch04-ideation/devils-advocate.zip`](zip/ddd-ch04-ideation/devils-advocate.zip).

In the Claude apps (claude.ai and Claude Desktop), open *Plugins* in the sidebar →
*Add* → *Upload plugin* and pick the zip (older layouts: *Customize* → *Skills* → *+* →
*Upload a skill*). See [Use skills in Claude](https://support.claude.com/en/articles/12512180).

## Use the skills outside Claude

The skills follow the open [Agent Skills](https://agentskills.io) format: a folder
with a `SKILL.md` file. Most AI tools now read that format directly, so the usual way in
is to unzip the skill into the folder the tool scans. The folder name must match the
skill's `name`.

### Coding agents

Unzip into one of these folders. `.agents/skills/` works in all four tools.

| Tool | In a project (shared through Git) | For you, in every project |
|---|---|---|
| [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills) (cloud agent, CLI, VS Code) | `.github/skills/`, `.agents/skills/` or `.claude/skills/` | `~/.copilot/skills/` or `~/.agents/skills/` |
| [OpenAI Codex](https://learn.chatgpt.com/docs/build-skills) (CLI, IDE extension, app) | `.agents/skills/` | `~/.agents/skills/` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `.gemini/skills/` or `.agents/skills/` | `~/.gemini/skills/` or `~/.agents/skills/` |
| [Cursor](https://cursor.com/docs/skills) | `.cursor/skills/` or `.agents/skills/` (also reads `.claude/skills/`) | `~/.cursor/skills/` or `~/.agents/skills/` |

For example, to give every agent in a project the Devil's Advocate skill:

```
mkdir -p .agents/skills
unzip zip/ddd-ch04-ideation/devils-advocate.zip -d .agents/skills
```

Gemini CLI can also install straight from this repository:
`gemini skills install https://github.com/Grinseteddy/ddd-training-skills --path plugins/ddd-ch04-ideation/skills/devils-advocate`.

### Chat apps

- **ChatGPT** (Business, Enterprise and Edu workspaces): in the sidebar open *Plugins* →
  *Skills* → *Create* → *Upload from your computer* and pick the zip. If upload is greyed
  out, a workspace admin has to turn on *Enable skill uploading*.
  See [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).
- **Gemini app** (personal Google accounts): Gems are being replaced by skills. Open
  *Customize* → *Skills*. For a skill that is only a `SKILL.md`, import that file (web app
  and Mac app). For a skill with `references/`, unzip it and upload the whole folder with
  *Replace skill*. See [About the transition from Gems to skills](https://support.google.com/gemini/answer/18560919).
- **Any other assistant** (a ChatGPT custom GPT or project, Microsoft Copilot, Le Chat, a
  local model): paste the body of `SKILL.md`, everything below the `---` front matter,
  into the system prompt or custom instructions, and attach the files in `references/` as
  knowledge files. The front matter `description` tells you when to use it.

Things that don't travel everywhere:

- Scripts in `scripts/` only run in tools that can execute code (the coding agents
  above, ChatGPT with code execution). Elsewhere, the skill falls back to its written
  instructions.
- A few skills mention Claude-specific tools or other skills by name. Other tools ignore
  those hints or ask you instead.
- Several chapters carry their own version of a skill with the same name, such as
  `devils-advocate` in `ddd-ch04-ideation` and `ddd-modeling-pipeline`. Install only one
  of them per folder.

## Plugins

| Plugin | Skills | Covers |
|---|---|---|
| [`ddd-ch04-ideation`](#ddd-ch04-ideation) | 4 | Chapter 4, Ideation Process: brainstorm participant, Devil's Advocate, Business Model Canvas and Impact Map critics. |
| [`ddd-ch05-capability-core-domain`](#ddd-ch05-capability-core-domain) | 5 | Chapter 5, Capability Map and Core Domain: capability map, Core Domain Chart and Wardley Map critics, plus a Core Domain Chart renderer. |
| [`ddd-ch06-domain-storytelling`](#ddd-ch06-domain-storytelling) | 6 | Chapter 6, Domain Storytelling: seed, critique and interpret domain stories, find bounded contexts in them, and build styled prototypes. |
| [`ddd-ch07-visual-glossary`](#ddd-ch07-visual-glossary) | 5 | Chapter 7, Visual Glossary: interpret and update visual glossaries and check them against domain stories and API schemas. |
| [`ddd-ch08-eventstorming`](#ddd-ch08-eventstorming) | 5 | Chapter 8, EventStorming: seed events, interpret boards, find pivotal events and invariants. |
| [`ddd-ch09-event-modeling`](#ddd-ch09-event-modeling) | 5 | Chapter 9, Event Modeling: author Event Models, derive invariants, screen flows, Arazzo workflows and prototypes. |
| [`ddd-ch10-context-map`](#ddd-ch10-context-map) | 3 | Chapter 10, Context Map: draw context maps from EventStorming boards, check them, and write Bounded Context Canvases. |
| [`ddd-ch11-knowledge-graph-adrs`](#ddd-ch11-knowledge-graph-adrs) | 6 | Chapter 11, Knowledge Graph and Lightweight ADRs: domain knowledge graph, ADR and principles ingestion, architecture questions. |
| [`ddd-ch12-api-specifications`](#ddd-ch12-api-specifications) | 4 | Chapter 12, API Specifications: API landscape proposals, OpenAPI, AsyncAPI and protobuf authoring. |
| [`ddd-ch13-domain-model`](#ddd-ch13-domain-model) | 2 | Chapter 13: domain model code from a Visual Glossary and a knowledge graph that includes the API specs. |
| [`ddd-ch15-stories-and-examples`](#ddd-ch15-stories-and-examples) | 2 | Chapter 15: user stories from the knowledge graph and Example Mapping interpretation. |
| [`ddd-ch16-service-implementation`](#ddd-ch16-service-implementation) | 14 | Chapter 16: implement one bounded context as a tested service, from aggregates to adapters, with Fagan and OWASP reviews. |
| [`ddd-legacy-discovery`](#ddd-legacy-discovery) | 1 | Legacy discovery: dig domain concepts out of an existing API, step by step and with evidence. |
| [`exact-coding`](#exact-coding) | 9 | EXACT Coding: predictive TDD loop (test list, red, green, refactor), example mapping and isolated refactoring, as used by the Chapter 15 and 16 samples. |
| [`ddd-modeling-pipeline`](#ddd-modeling-pipeline) | 21 | Guided 11-step Synergetic Blueprint pipeline: critique or generate each modelling artifact (brainstorm, capability map, core domain chart, Wardley map, domain story, visual glossary, EventStorming, event model, context map) and grow one knowledge graph across all of them. |

## Skill catalog

### ddd-ch04-ideation

Chapter 4, Ideation Process: brainstorm participant, Devil's Advocate, Business Model Canvas and Impact Map critics.

| Skill | What it does |
|---|---|
| [`brainstorm-participant`](plugins/ddd-ch04-ideation/skills/brainstorm-participant/SKILL.md) | Act as a skilled participant (or co-facilitator) in a brainstorming or ideation session — generating ideas, building on others, protecting early ideas from premature judgment, and keeping the group creatively … |
| [`business-model-canvas-critic`](plugins/ddd-ch04-ideation/skills/business-model-canvas-critic/SKILL.md) | Act as a respectful, open Devil's Advocate who critiques a Business Model Canvas — going block by block to surface gaps, untested assumptions, and weak fit between the nine building blocks (Customer Segments, Value … |
| [`devils-advocate`](plugins/ddd-ch04-ideation/skills/devils-advocate/SKILL.md) | Act as the Devil's Advocate in a brainstorming, planning, or decision session — a participant whose job is to strengthen ideas by challenging them: surfacing hidden assumptions, stress-testing plans, running premortems, … |
| [`impact-mapping-critic`](plugins/ddd-ch04-ideation/skills/impact-mapping-critic/SKILL.md) | Act as a respectful, open Devil's Advocate who critiques an Impact Map — working through its four levels (WHY/goal, WHO/actors, HOW/impacts, WHAT/deliverables) to surface untested assumptions, solutions posing as goals, … |

### ddd-ch05-capability-core-domain

Chapter 5, Capability Map and Core Domain: capability map, Core Domain Chart and Wardley Map critics, plus a Core Domain Chart renderer.

| Skill | What it does |
|---|---|
| [`capability-map-critic`](plugins/ddd-ch05-capability-core-domain/skills/capability-map-critic/SKILL.md) | Act as a respectful, open Devil's Advocate who interprets and critiques a business Capability Map — reconstructing its capabilities and levels, marking each as core (differentiating), supporting, or generic (commodity), … |
| [`capability-map-review`](plugins/ddd-ch05-capability-core-domain/skills/capability-map-review/SKILL.md) | End-to-end review of a business Capability Map: runs the Devil's Advocate critique and then renders the result as a Core Domain Chart with moving points, in a single pass. Use this whenever someone shares or describes a … |
| [`core-domain-chart-author`](plugins/ddd-ch05-capability-core-domain/skills/core-domain-chart-author/SKILL.md) | Create (render) a Core Domain Chart as an SVG in the Nick Tune / DDD Crew style, synthesizing a Capability Map (current positions) and a Devil's Advocate critique (recommended moves) into one picture: each capability … |
| [`core-domain-chart-critic`](plugins/ddd-ch05-capability-core-domain/skills/core-domain-chart-critic/SKILL.md) | Act as a respectful, open Devil's Advocate who interprets and critiques a given Core Domain Chart (Nick Tune / DDD Crew) — reconstructing each (sub)domain or bounded context's placement on the two axes (business … |
| [`wardley-map-critic`](plugins/ddd-ch05-capability-core-domain/skills/wardley-map-critic/SKILL.md) | Act as a respectful, open Devil's Advocate who interprets and critiques a Wardley Map — reconstructing its anchor (user need), value chain, and the evolution stage (Genesis / Custom-Built / Product / Commodity) of each … |

### ddd-ch06-domain-storytelling

Chapter 6, Domain Storytelling: seed, critique and interpret domain stories, find bounded contexts in them, and build styled prototypes.

| Skill | What it does |
|---|---|
| [`domain-story-context-finder`](plugins/ddd-ch06-domain-storytelling/skills/domain-story-context-finder/SKILL.md) | Detect and propose subdomains / bounded contexts from one or more Domain Stories — cutting the numbered actor→activity→work-object sentences into named contexts (the labeled lanes of a grouped domain story), justifying … |
| [`domain-story-critic`](plugins/ddd-ch06-domain-storytelling/skills/domain-story-critic/SKILL.md) | Act as a respectful, open Devil's Advocate who critiques a Domain Story (a Domain Storytelling diagram in the Hofer & Schwentner pictographic language). Work through its building blocks — actors, activities/verbs, work … |
| [`domain-story-interpreter`](plugins/ddd-ch06-domain-storytelling/skills/domain-story-interpreter/SKILL.md) | Interpret domain stories (Domain Storytelling diagrams in the Hofer & Schwentner pictographic language) and turn them into a structured prototype brief — domain model, entity state machines, actors/roles, bounded … |
| [`domain-story-seeder`](plugins/ddd-ch06-domain-storytelling/skills/domain-story-seeder/SKILL.md) | Prepare a Domain Storytelling session by generating sample ("seed" or strawman) domain stories as text — numbered sentences in the actor → activity → work object grammar. Optionally derives them from a Wardley Map … |
| [`styled-prototype-from-domain-story`](plugins/ddd-ch06-domain-storytelling/skills/styled-prototype-from-domain-story/SKILL.md) | Build a clickable web-app prototype by combining a Domain Story (which supplies the STRUCTURE — screens, flows, entities, roles, state machines) with a screenshot / mockup (which supplies the VISUAL STYLE — colors, … |
| [`webapp-style-extractor`](plugins/ddd-ch06-domain-storytelling/skills/webapp-style-extractor/SKILL.md) | Extract visual formatting/styling from a SCREENSHOT of a web application and output it as machine-readable JSON — colors & typography, spacing & sizing, and component styles (buttons, inputs, cards, badges) — structured … |

### ddd-ch07-visual-glossary

Chapter 7, Visual Glossary: interpret and update visual glossaries and check them against domain stories and API schemas.

| Skill | What it does |
|---|---|
| [`domain-story-glossary-consistency`](plugins/ddd-ch07-visual-glossary/skills/domain-story-glossary-consistency/SKILL.md) | Validate that one or several Domain Stories are consistent with a Visual Glossary — term fidelity (story "Bike" vs glossary "Bicycle"), coverage both ways (undefined story terms, unused glossary terms), contradicted … |
| [`prototype-from-domain-story-and-glossary`](plugins/ddd-ch07-visual-glossary/skills/prototype-from-domain-story-and-glossary/SKILL.md) | Build a clickable web-app prototype from up to three inputs, re-asked for until each is supplied or declined: a Domain Story (required — STRUCTURE: screens, flows, roles, state machines), a Visual Glossary (optional — … |
| [`schema-glossary-consistency`](plugins/ddd-ch07-visual-glossary/skills/schema-glossary-consistency/SKILL.md) | Check an API schema — OpenAPI / JSON Schema, also protobuf or SQL DDL — against a Visual Glossary and report where the implementation and the agreed domain language disagree: contradicted cardinalities, renamed or … |
| [`visual-glossary-interpreter`](plugins/ddd-ch07-visual-glossary/skills/visual-glossary-interpreter/SKILL.md) | Interpret a Visual Glossary — the static domain-model artifact that pins down a domain's nouns and their relationships, and that pairs with Domain Storytelling, EventStorming and Event Modeling alike — turning it into a … |
| [`visual-glossary-updater`](plugins/ddd-ch07-visual-glossary/skills/visual-glossary-updater/SKILL.md) | Redraw a Visual Glossary so it matches a newer schema. Given an older glossary picture (photo, SVG, or transcription) and the schema that has since moved ahead — OpenAPI, JSON Schema, protobuf, SQL DDL — derive the … |

### ddd-ch08-eventstorming

Chapter 8, EventStorming: seed events, interpret boards, find pivotal events and invariants.

| Skill | What it does |
|---|---|
| [`domain-story-event-seeder`](plugins/ddd-ch08-eventstorming/skills/domain-story-event-seeder/SKILL.md) | Seed an EventStorming board from Domain Stories: interprets one or several uploaded domain stories (pictures, egon.io exports, or numbered actor→activity→work-object sentences) and turns them into a past-tense list of … |
| [`event-storming-interpreter`](plugins/ddd-ch08-eventstorming/skills/event-storming-interpreter/SKILL.md) | Interpret an EventStorming board (Alberto Brandolini's notation) from a photo or screenshot and turn it into a buildable brief: bounded contexts as modules, a domain model with aggregate state machines, … |
| [`event-storming-invariant-finder`](plugins/ddd-ch08-eventstorming/skills/event-storming-invariant-finder/SKILL.md) | Extract business rules — invariants — from an EventStorming board: the hidden preconditions a command must satisfy before its event ("a copy must be available before a book can be borrowed"), the status models of … |
| [`event-storming-seeder`](plugins/ddd-ch08-eventstorming/skills/event-storming-seeder/SKILL.md) | Generate domain events from a rough description of a business process — a past-tense event list (the orange stickies) to seed an EventStorming board. Proposes events ONLY, the way one participant contributes them: no … |
| [`pivotal-event-boundary-finder`](plugins/ddd-ch08-eventstorming/skills/pivotal-event-boundary-finder/SKILL.md) | Propose pivotal events as the borders between bounded contexts — screening a domain-event timeline for the events that change the state of the whole process (phase change, irreversibility, handover of people, language … |

### ddd-ch09-event-modeling

Chapter 9, Event Modeling: author Event Models, derive invariants, screen flows, Arazzo workflows and prototypes.

| Skill | What it does |
|---|---|
| [`arazzo-from-event-model`](plugins/ddd-ch09-event-modeling/skills/arazzo-from-event-model/SKILL.md) | Turn an Event Model (Dymitruk: a swimlaned timeline of State Change / State View / Automation / Translation slices, often several board photos) into an Arazzo Specification file — machine-readable API workflows … |
| [`event-model-author`](plugins/ddd-ch09-event-modeling/skills/event-model-author/SKILL.md) | Build an Event Model — Adam Dymitruk's technique — from one or more Domain Stories and given Bounded Contexts: one left-to-right timeline of events organized into swimlanes per context, cut into workflow slices (state … |
| [`event-model-invariant-finder`](plugins/ddd-ch09-event-modeling/skills/event-model-invariant-finder/SKILL.md) | Extract business rules (invariants) and Given/When/Then Gherkin from an Event Model (Dymitruk: a shared timeline in swimlanes, cut into State Change/State View/Automation/Translation slices, each with a happy-path … |
| [`prototype-from-event-model-and-domain-story`](plugins/ddd-ch09-event-modeling/skills/prototype-from-event-model-and-domain-story/SKILL.md) | Build a clickable web-app prototype from an Event Model (Dymitruk: swimlaned timeline cut into State Change/State View/Automation/Translation slices — may arrive as several images needing stitching) plus a required … |
| [`screen-flow-from-event-model`](plugins/ddd-ch09-event-modeling/skills/screen-flow-from-event-model/SKILL.md) | Turn an Event Model (Dymitruk: a swimlaned timeline cut into State Change / State View / Automation / Translation slices, often arriving as several board photos that need stitching) into a SIMPLE screen flow as a … |

### ddd-ch10-context-map

Chapter 10, Context Map: draw context maps from EventStorming boards, check them, and write Bounded Context Canvases.

| Skill | What it does |
|---|---|
| [`bounded-context-canvas-author`](plugins/ddd-ch10-context-map/skills/bounded-context-canvas-author/SKILL.md) | Write a Bounded Context Canvas (DDD Crew) for every bounded context on a context map — one Markdown file per context, each carrying the canvas as a Mermaid flowchart: inbound collaborators and their messages on the … |
| [`context-map-board-consistency`](plugins/ddd-ch10-context-map/skills/context-map-board-consistency/SKILL.md) | Check a Context Map against the EventStorming board it came from and report where the map claims what the stickies do not support: arrows reversed against the board's producer/consumer evidence, edges with nothing … |
| [`event-storming-context-mapper`](plugins/ddd-ch10-context-map/skills/event-storming-context-mapper/SKILL.md) | Draw a Context Map from an EventStorming board: collapse the same context drawn several times along the timeline into one node, work out from the stickies who OWNS each business object and who merely reads it, then give … |

### ddd-ch11-knowledge-graph-adrs

Chapter 11, Knowledge Graph and Lightweight ADRs: domain knowledge graph, ADR and principles ingestion, architecture questions.

| Skill | What it does |
|---|---|
| [`adr-and-principles-ingester`](plugins/ddd-ch11-knowledge-graph-adrs/skills/adr-and-principles-ingester/SKILL.md) | Build a knowledge graph (Turtle/RDF, in the domain-knowledge-graph vocabulary) from Architecture Decision Records — full Nygard/MADR write-ups or a one-row-per-decision log — and an Architectural Principles document … |
| [`architecture-question-finder`](plugins/ddd-ch11-knowledge-graph-adrs/skills/architecture-question-finder/SKILL.md) | Mine a domain knowledge graph (or raw DDD artifacts — EventStorming board, Event Model, context map, Bounded Context Canvases, Core Domain Chart, Business Model Canvas, invariants sheet) for the specific, evidenced … |
| [`architecture-question-finder-on-graph`](plugins/ddd-ch11-knowledge-graph-adrs/skills/architecture-question-finder-on-graph/SKILL.md) | Mine a domain knowledge graph (or raw DDD artifacts — EventStorming board, Event Model, context map, Bounded Context Canvases, Core Domain Chart, Business Model Canvas, invariants sheet) for the specific, evidenced … |
| [`domain-knowledge-graph`](plugins/ddd-ch11-knowledge-graph-adrs/skills/domain-knowledge-graph/SKILL.md) | Build and grow ONE browsable knowledge graph, in Turtle/RDF, from the artifacts a modelling effort produces — a brainstorm result first, then a Business Model Canvas, Wardley Map, Impact Map, Capability Map, Core Domain … |
| [`domain-knowledge-graph-enhanced`](plugins/ddd-ch11-knowledge-graph-adrs/skills/domain-knowledge-graph-enhanced/SKILL.md) | Build and grow ONE browsable knowledge graph, in Turtle/RDF, from the artifacts a modelling effort produces — brainstorm, Business Model Canvas, Wardley Map, Impact Map, Capability Map, Core Domain Chart, Domain … |
| [`xlsx-to-md`](plugins/ddd-ch11-knowledge-graph-adrs/skills/xlsx-to-md/SKILL.md) | Convert an Excel workbook (.xlsx) into plain GitHub-flavored Markdown tables using scripts/xlsx_to_md.py. Produces one .md file per sheet (named 'workbook-SheetName.md', or just 'workbook.md' for a single-sheet file), … |

### ddd-ch12-api-specifications

Chapter 12, API Specifications: API landscape proposals, OpenAPI, AsyncAPI and protobuf authoring.

| Skill | What it does |
|---|---|
| [`asyncapi-spec-author`](plugins/ddd-ch12-api-specifications/skills/asyncapi-spec-author/SKILL.md) | Author AsyncAPI 3.1.0 event-driven API specs in YAML in a componentized house style (mirrors the bundled Task Management example). Use to create, draft, design, extend, validate or lint an AsyncAPI spec or … |
| [`context-map-api-proposer`](plugins/ddd-ch12-api-specifications/skills/context-map-api-proposer/SKILL.md) | Turn a domain knowledge graph (.ttl from domain-knowledge-graph) — or a Context Map plus its Domain Stories as images or text, or both together — into a rough API landscape proposal: classify each border crossing sync … |
| [`openapi-spec-author`](plugins/ddd-ch12-api-specifications/skills/openapi-spec-author/SKILL.md) | Author OpenAPI 3.1.0 API specifications in YAML following a consistent, componentized house style (the same style as the bundled Catalog Management example). Use to create, write, draft, design, scaffold, or extend an … |
| [`protobuf-model-author`](plugins/ddd-ch12-api-specifications/skills/protobuf-model-author/SKILL.md) | Turn a Visual Glossary into a Protocol Buffers model — proto3 `.proto` files whose messages, enums, packages and field numbering follow a consistent house style (the same style as the bundled book-catalog example). Use … |

### ddd-ch13-domain-model

Chapter 13: domain model code from a Visual Glossary and a knowledge graph that includes the API specs.

| Skill | What it does |
|---|---|
| [`domain-knowledge-graph`](plugins/ddd-ch13-domain-model/skills/domain-knowledge-graph/SKILL.md) | Build and grow ONE browsable knowledge graph (Turtle/RDF) from DDD modelling artifacts — brainstorm, BMC, Wardley/Impact/Capability maps, Core Domain Chart, Domain Stories, Visual Glossaries, EventStorming boards (Big … |
| [`glossary-domain-model-author`](plugins/ddd-ch13-domain-model/skills/glossary-domain-model-author/SKILL.md) | Turn a Visual Glossary into source code for ONE bounded context's domain model, deciding entity vs value object per term with a written rationale. Asks for the target language first. |

### ddd-ch15-stories-and-examples

Chapter 15: user stories from the knowledge graph and Example Mapping interpretation.

| Skill | What it does |
|---|---|
| [`example-mapping-interpreter`](plugins/ddd-ch15-stories-and-examples/skills/example-mapping-interpreter/SKILL.md) | Interpret an Example Mapping session (Matt Wynne's BDD technique: yellow story, blue rules, green examples, red questions) from a photo or description into a checked brief with acceptance criteria and Gherkin. |
| [`user-story-author`](plugins/ddd-ch15-stories-and-examples/skills/user-story-author/SKILL.md) | Write user stories for ONE bounded context from a Domain Knowledge Graph (dkg Turtle) — actor, goal and benefit traced to graph nodes, acceptance criteria from the graph's Given/When/Then rules, open questions from its … |

### ddd-ch16-service-implementation

Chapter 16: implement one bounded context as a tested service, from aggregates to adapters, with Fagan and OWASP reviews.

| Skill | What it does |
|---|---|
| [`aggregate-behavior-author`](plugins/ddd-ch16-service-implementation/skills/aggregate-behavior-author/SKILL.md) | Implement ONE aggregate's behavior with EXACT Coding (Predictive TDD) from DDD artifacts — commands, invariant guards, state machine, events, typed IDs. TypeScript by default, Java or Kotlin on request. |
| [`application-service-author`](plugins/ddd-ch16-service-implementation/skills/application-service-author/SKILL.md) | Implement one bounded context's application layer (use cases per command, policy handlers) test-first with EXACT Coding and contract-checked fakes; TypeScript/NestJS, Java or Kotlin. |
| [`blueprint-service-implementation`](plugins/ddd-ch16-service-implementation/skills/blueprint-service-implementation/SKILL.md) | Guided pipeline that implements ONE bounded context as a tested service (API controllers, application services, domain model, repository, database) from a domain knowledge graph and an architecture decision graph, … |
| [`context-map-api-proposer`](plugins/ddd-ch16-service-implementation/skills/context-map-api-proposer/SKILL.md) | Turn a domain knowledge graph (.ttl from domain-knowledge-graph) — or a Context Map plus its Domain Stories as images or text, or both together — into a rough API landscape proposal: classify each border crossing sync … |
| [`event-storming-detail-interpreter`](plugins/ddd-ch16-service-implementation/skills/event-storming-detail-interpreter/SKILL.md) | Interpret a detail-level (Process-Level or Design-Level) EventStorming board into a per-aggregate design brief: command handlers, invariants, policies, read models, failure paths and gaps. |
| [`fagan-code-inspector`](plugins/ddd-ch16-service-implementation/skills/fagan-code-inspector/SKILL.md) | Use for an independent Fagan inspection of code and tests against the approved artifacts they implement (stories, examples, invariants, specs, ADRs, principles); finds and logs defects, never fixes. |
| [`glossary-domain-model-author`](plugins/ddd-ch16-service-implementation/skills/glossary-domain-model-author/SKILL.md) | Turn a Visual Glossary into source code for ONE bounded context's domain model, deciding entity vs value object per term with a written rationale. Asks for the target language first. |
| [`inbound-adapter-author`](plugins/ddd-ch16-service-implementation/skills/inbound-adapter-author/SKILL.md) | Generate one bounded context's controllers and message consumers from approved OpenAPI/AsyncAPI specs and wire them to the use cases test-first with EXACT Coding; TypeScript/NestJS, Java or Kotlin. |
| [`outbound-messaging-author`](plugins/ddd-ch16-service-implementation/skills/outbound-messaging-author/SKILL.md) | Publish one bounded context's domain events per its approved AsyncAPI spec: generated message models, test-first mapping and an outbox relay (ordered, retried, dead-lettered) with EXACT Coding. |
| [`owasp-security-reviewer`](plugins/ddd-ch16-service-implementation/skills/owasp-security-reviewer/SKILL.md) | Use for an independent security review of an API service against OWASP API Security Top 10:2023 and Top 10:2025, with tool triage and abuse-case tests; reports, never fixes. |
| [`persistence-adapter-author`](plugins/ddd-ch16-service-implementation/skills/persistence-adapter-author/SKILL.md) | Build ONE bounded context's persistence with EXACT Coding against a real database: repository ports, adapters, migrations, optimistic locking, transactional outbox. TypeScript by default, Java or Kotlin on request. |
| [`read-model-author`](plugins/ddd-ch16-service-implementation/skills/read-model-author/SKILL.md) | Build one bounded context's query side test-first with EXACT Coding: projections from domain events into read models and the spec's GET operations with filters and paging. |
| [`service-test-author`](plugins/ddd-ch16-service-implementation/skills/service-test-author/SKILL.md) | Test one bounded context as a running service: Gherkin acceptance from Example Mapping, OpenAPI/AsyncAPI contract tests, real broker adapters, intent-coverage report; EXACT Coding. |
| [`user-story-author`](plugins/ddd-ch16-service-implementation/skills/user-story-author/SKILL.md) | Write user stories for ONE bounded context from a Domain Knowledge Graph (dkg Turtle), tracing actor, benefit and acceptance criteria to graph nodes. Asks for the graph and/or the bounded context if either is missing. |

### ddd-legacy-discovery

Legacy discovery: dig domain concepts out of an existing API, step by step and with evidence.

| Skill | What it does |
|---|---|
| [`legacy-api-domain-discovery`](plugins/ddd-legacy-discovery/skills/legacy-api-domain-discovery/SKILL.md) | Guide a user step by step through AI-assisted legacy discovery: get the repo link, pick an API to examine, then dig out domain concepts pattern by pattern, with evidence. |

### exact-coding

EXACT Coding: predictive TDD loop (test list, red, green, refactor), example mapping and isolated refactoring, as used by the Chapter 15 and 16 samples.

| Skill | What it does |
|---|---|
| [`end-refactor`](plugins/exact-coding/skills/end-refactor/SKILL.md) | Final metric-driven refactoring pass over the whole production tree, using the active stack profile's smell and cognitive-complexity tools plus McCabe and APP mass to drive one measured change at a time. Invoke when the … |
| [`exact-coding`](plugins/exact-coding/skills/exact-coding/SKILL.md) | Predictive Test-Driven Development with a complete up-front test list, falsifiable predictions before deterministic checks, one-test Red-Green-Refactor cycles, domain-responsibility review, and configurable human … |
| [`exact-coding-isolated-refactor`](plugins/exact-coding/skills/exact-coding-isolated-refactor/SKILL.md) | Predictive Test-Driven Development with a complete up-front test list, falsifiable predictions before deterministic checks, one-test Red-Green-Refactor cycles, domain-responsibility review, and configurable human … |
| [`example-mapping`](plugins/exact-coding/skills/example-mapping/SKILL.md) | Collaborative Example Mapping session (Matt Wynne) to explore a feature before implementation — discovers rules, concrete examples, open questions and out-of-scope stories through conversation. Invoke when the user … |
| [`green`](plugins/exact-coding/skills/green/SKILL.md) | Run only the Green phase of one Predictive TDD cycle — make the smallest production change that satisfies the active failing test, with a stated prediction before the check. Invoke when the user asks for /green, for the … |
| [`predictive-tdd`](plugins/exact-coding/skills/predictive-tdd/SKILL.md) | Run strict Predictive Test-Driven Development by stating falsifiable expectations before every deterministic check, comparing predictions with reality, and proceeding in one-test Red-Green-Refactor cycles. Use when the … |
| [`red`](plugins/exact-coding/skills/red/SKILL.md) | Run only the Red phase of one Predictive TDD cycle — activate exactly one behavior and reach a behavioral Red with a stated prediction. Invoke when the user asks for /red, for the next Red step, or wants to drive … |
| [`refactor`](plugins/exact-coding/skills/refactor/SKILL.md) | Run only the Refactor phase of one Predictive TDD cycle — review the green code against the Four Rules of Simple Design, apply the domain-responsibility review, and run the mandatory domain-boundary trial. Invoke when … |
| [`test-list`](plugins/exact-coding/skills/test-list/SKILL.md) | TDD Test List Phase - Create a comprehensive test list covering every example and rule from the specification |

### ddd-modeling-pipeline

Guided 11-step Synergetic Blueprint pipeline: critique or generate each modelling artifact (brainstorm, capability map, core domain chart, Wardley map, domain story, visual glossary, EventStorming, event model, context map) and grow one knowledge graph across all of them.

| Skill | What it does |
|---|---|
| [`brainstorm-participant`](plugins/ddd-modeling-pipeline/skills/brainstorm-participant/SKILL.md) | Act as a skilled participant (or co-facilitator) in a brainstorming or ideation session — generating ideas, building on others, protecting early ideas from premature judgment, and keeping the group creatively … |
| [`capability-map-critic`](plugins/ddd-modeling-pipeline/skills/capability-map-critic/SKILL.md) | Act as a respectful, open Devil's Advocate who interprets and critiques a business Capability Map — reconstructing its capabilities and levels, marking each as core (differentiating), supporting, or generic (commodity), … |
| [`context-map-board-consistency`](plugins/ddd-modeling-pipeline/skills/context-map-board-consistency/SKILL.md) | Check a Context Map against the EventStorming board it came from and report where the map claims what the stickies do not support: arrows reversed against the board's producer/consumer evidence, edges with nothing … |
| [`core-domain-chart-author`](plugins/ddd-modeling-pipeline/skills/core-domain-chart-author/SKILL.md) | Create (render) a Core Domain Chart as an SVG in the Nick Tune / DDD Crew style, synthesizing a Capability Map (current positions) and a Devil's Advocate critique (recommended moves) into one picture: each capability … |
| [`core-domain-chart-critic`](plugins/ddd-modeling-pipeline/skills/core-domain-chart-critic/SKILL.md) | Act as a respectful, open Devil's Advocate who interprets and critiques a given Core Domain Chart (Nick Tune / DDD Crew) — reconstructing each (sub)domain or bounded context's placement on the two axes (business … |
| [`devils-advocate`](plugins/ddd-modeling-pipeline/skills/devils-advocate/SKILL.md) | Act as the Devil's Advocate in a brainstorming, planning, or decision session — a participant whose job is to strengthen ideas by challenging them: surfacing hidden assumptions, stress-testing plans, running premortems, … |
| [`domain-knowledge-graph`](plugins/ddd-modeling-pipeline/skills/domain-knowledge-graph/SKILL.md) | Build and grow ONE browsable knowledge graph, in Turtle/RDF, from the artifacts a modelling effort produces — brainstorm, Business Model Canvas, Wardley Map, Impact Map, Capability Map, Core Domain Chart, Domain … |
| [`domain-story-context-finder`](plugins/ddd-modeling-pipeline/skills/domain-story-context-finder/SKILL.md) | Detect and propose subdomains / bounded contexts from one or more Domain Stories — cutting the numbered actor→activity→work-object sentences into named contexts (the labeled lanes of a grouped domain story), justifying … |
| [`domain-story-critic`](plugins/ddd-modeling-pipeline/skills/domain-story-critic/SKILL.md) | Act as a respectful, open Devil's Advocate who critiques a Domain Story (a Domain Storytelling diagram in the Hofer & Schwentner pictographic language). Work through its building blocks — actors, activities/verbs, work … |
| [`domain-story-event-seeder`](plugins/ddd-modeling-pipeline/skills/domain-story-event-seeder/SKILL.md) | Seed an EventStorming board from Domain Stories: interprets one or several uploaded domain stories (pictures, egon.io exports, or numbered actor→activity→work-object sentences) and turns them into a past-tense list of … |
| [`domain-story-glossary-consistency`](plugins/ddd-modeling-pipeline/skills/domain-story-glossary-consistency/SKILL.md) | Validate that one or several Domain Stories are consistent with a Visual Glossary — term fidelity (story "Bike" vs glossary "Bicycle"), coverage both ways (undefined story terms, unused glossary terms), contradicted … |
| [`domain-story-seeder`](plugins/ddd-modeling-pipeline/skills/domain-story-seeder/SKILL.md) | Prepare a Domain Storytelling session by generating sample ("seed" or strawman) domain stories as text — numbered sentences in the actor → activity → work object grammar. Optionally derives them from a Wardley Map … |
| [`event-model-author`](plugins/ddd-modeling-pipeline/skills/event-model-author/SKILL.md) | Build an Event Model — Adam Dymitruk's technique — from one or more Domain Stories and given Bounded Contexts: one left-to-right timeline of events organized into swimlanes per context, cut into workflow slices (state … |
| [`event-storming-context-mapper`](plugins/ddd-modeling-pipeline/skills/event-storming-context-mapper/SKILL.md) | Draw a Context Map from an EventStorming board: collapse the same context drawn several times along the timeline into one node, work out from the stickies who OWNS each business object and who merely reads it, then give … |
| [`event-storming-interpreter`](plugins/ddd-modeling-pipeline/skills/event-storming-interpreter/SKILL.md) | Interpret an EventStorming board (Alberto Brandolini's notation) from a photo or screenshot and turn it into a buildable brief: bounded contexts as modules, a domain model with aggregate state machines, … |
| [`event-storming-seeder`](plugins/ddd-modeling-pipeline/skills/event-storming-seeder/SKILL.md) | Generate domain events from a rough description of a business process — a past-tense event list (the orange stickies) to seed an EventStorming board. Proposes events ONLY, the way one participant contributes them: no … |
| [`pivotal-event-boundary-finder`](plugins/ddd-modeling-pipeline/skills/pivotal-event-boundary-finder/SKILL.md) | Propose pivotal events as the borders between bounded contexts — screening a domain-event timeline for the events that change the state of the whole process (phase change, irreversibility, handover of people, language … |
| [`synergetic-blueprint`](plugins/ddd-modeling-pipeline/skills/synergetic-blueprint/SKILL.md) | This skill should be used when the user asks to "run the synergetic blueprint", "start the modelling pipeline", "walk me through the DDD pipeline", "go through the blueprint steps", "continue the blueprint at step N", … |
| [`visual-glossary-interpreter`](plugins/ddd-modeling-pipeline/skills/visual-glossary-interpreter/SKILL.md) | Interpret a Visual Glossary — the static domain-model artifact that pins down a domain's nouns and their relationships, and that pairs with Domain Storytelling, EventStorming and Event Modeling alike — turning it into a … |
| [`visual-glossary-updater`](plugins/ddd-modeling-pipeline/skills/visual-glossary-updater/SKILL.md) | Redraw a Visual Glossary so it matches a newer schema. Given an older glossary picture (photo, SVG, or transcription) and the schema that has since moved ahead — OpenAPI, JSON Schema, protobuf, SQL DDL — derive the … |
| [`wardley-map-critic`](plugins/ddd-modeling-pipeline/skills/wardley-map-critic/SKILL.md) | Act as a respectful, open Devil's Advocate who interprets and critiques a Wardley Map — reconstructing its anchor (user need), value chain, and the evolution stage (Genesis / Custom-Built / Product / Commodity) of each … |

## Updating

The plugins are generated. To pick up changes from the samples repository:

```
git clone --depth 1 https://github.com/Grinseteddy/SamplesDddMeetAi ../SamplesDddMeetAi
python3 scripts/build_marketplace.py ../SamplesDddMeetAi
claude plugin validate .
```

This also rebuilds the zips in `zip/`. To rebuild only the zips from `plugins/`, run
`python3 scripts/build_marketplace.py --zips-only`.

## License

[MIT](LICENSE)

Bump `VERSION` in `scripts/build_marketplace.py` when you publish a change, so that
installed copies update.
