# The Agentic Engineering Playbook – Condensed Factual Transcript

## Editorial note

This document is a structured, factual condensation of the four workshop recordings. It is not a verbatim transcript. Repetitions, anecdotes, conversational transitions, live troubleshooting commentary and other narrative material have been removed. The technical ideas, workflow steps, tools, decisions, examples and qualifications discussed in the recordings have been retained where they contribute to understanding the method.

The section structure follows the German workshop summary. Prompt examples are reconstructed from the instructions and demonstrations in the recordings; they are not presented as verbatim quotations.

## 1. The central idea

The workshop presents an agentic software-development process rather than a workflow in which an AI assistant receives a broad instruction and simply generates code. The proposed process connects product requirements, architecture, prototyping, work planning, ticket preparation, implementation, testing, review and deployment.

The human role shifts towards technical and product leadership: defining the outcome, making important decisions, setting quality criteria, resolving ambiguity and approving consequential changes. Agents perform research, draft and refine specifications, split work into tickets, check ticket readiness, implement changes and produce evidence for review.

The central principle is that useful autonomy depends less on granting an agent unrestricted freedom than on giving it a well-defined task, sufficient context and reliable ways to verify its work. The process should also remain tool-independent. The presenter uses a particular set of tools for the workshop, but describes the underlying methods as transferable to other coding agents and, in some cases, to a simple collection of Markdown files.

## 2. The end-to-end process – from an idea to shipped code

### Phase A: Product idea, requirements and architecture

The process starts with product source material and an initial product idea. The example application is a task-management tool based on ideas from the Getting Things Done approach. Its initial scope is deliberately familiar, while the broader concept leaves room for features such as rapid task capture, later triage, contexts or locations, and classification support.

The agent is asked to turn the source material and product requirements into an initial technical architecture. The architecture should identify the main components and their relationships, data storage, authentication and authorization, and the proposed technical environment. The human then reviews the result, discusses alternatives and resolves open questions.

Architecture decisions should take likely future needs into account without automatically pulling every future capability into the first release. Examples discussed include supporting parallel work in separate Git worktrees and potentially adding an MCP interface later. The workshop also stresses that tool choices are examples rather than mandatory dependencies: the same planning principles can be used with different coding agents or a Markdown-based workflow.

**Output:** an architecture proposal, recorded decisions, visible open questions and a shared understanding of the product's intended behaviour.

### Phase B: Define the MVP and the “Steel Thread”

The next step is to identify the smallest useful release. The presenter uses “Steel Thread” for a narrow, end-to-end path through the product: a real workflow that works from beginning to end, rather than a collection of partially implemented features.

The agent should distinguish what is essential for the first release from features that can be deferred. This helps prevent scope expansion and reduces the risk that implementation agents pursue side tasks before the core workflow is complete.

**Output:** a bounded MVP specification, one coherent first user journey and a sensible implementation order.

### Phase C: Interactive prototype and feedback

The specification is translated into interactive mockups or a working prototype. The prototype gives the team something concrete to inspect before committing to implementation. Changes to layout, navigation or interaction are generally cheaper to make at this stage than after they have become embedded in application code.

Feedback should be turned into reusable design rules rather than treated only as isolated corrections. The workshop covers navigation, use of screen space, interaction patterns, dropdowns, empty states, dangerous actions and the visual prominence of controls. It also calls for considering less common but important conditions: large data sets, pagination, network loss, server errors, expired authentication and accessibility.

The prototype and a theme or design brief become references for later tickets and implementation. Visual links or screenshots should be attached to relevant work items so that implementers know which behaviour and appearance are expected.

**Output:** an interactive prototype, a design or theme brief, reusable design rules and visual references for implementation.

### Phase D: Break the work into tickets

Larger requirements and research findings are divided into individual issues in Linear. A project describes the overall goal; tickets define specific pieces of work that can be implemented and verified. The workshop distinguishes user stories for user-facing behaviour from infrastructure, technical and research tasks.

Tickets should identify milestones, sequencing and dependencies: what a ticket depends on and what it blocks. Relevant research and changes in the codebase should be checked before tickets are prepared, so that work is not based on stale assumptions. Decisions should be resolved during planning where possible, rather than being deferred into isolated “decision tickets”.

Reusable skills can support ticket creation by checking existing research, applying ticket templates and splitting a larger work area into manageable tasks. The resulting backlog should make the project goal and the dependency structure visible.

**Output:** a structured Linear project with tickets, user stories where appropriate, acceptance criteria, milestones, sequencing and dependencies.

### Phase E: Define what “Ready” means

A ticket is not ready merely because an agent has written it. “Ready” means that an implementer can start without having to invent important requirements or make unapproved product decisions.

The workshop's readiness criteria include:

- A concrete user story for user-facing work, with a workflow that can be tested, preferably with Playwright.
- Requirements and acceptance criteria that make it possible to determine whether the work is done.
- A link or screenshot to the relevant prototype when it defines the intended design or behaviour.
- Known dependencies and sufficient understanding of the relevant research and code areas.
- Clear identification of blockers, including work that is ready in itself but cannot start until another ticket is complete.

An agent can prepare and support the readiness check, but the status should not be assigned blindly. Triage and human oversight remain part of the process.

**Output:** tickets that are actionable and testable, with unresolved questions and blockers made explicit.

### Phase F: Use a “Junior Engineer” as an independent ticket reviewer

The “Junior Engineer” is a central agent pattern in the workshop. It receives one ticket draft with as little surrounding conversation history as practical. It reviews the ticket as a new team member would, rather than relying on assumptions made by the planning agent.

It checks whether the task is understandable, whether terminology is ambiguous, what an implementer would have to guess, whether the available information is sufficient to proceed without clarification, and whether acceptance criteria and tests are specific enough. It should ask questions until the important gaps are resolved, then return a clear “ready” or “not ready” assessment together with outstanding questions.

Limiting the reviewer's context is intentional: it is meant to expose hidden assumptions and gaps that may be obvious only to people who already know the project. The workshop discusses the trade-off between starting a fresh reviewer for each check and reusing an agent with conversation history. A fresh agent may repeat questions; a continuing agent may inherit earlier assumptions.

The readiness rubric should evolve as problems are discovered. If implementation later exposes an omission that the reviewer should have caught, the rubric should be updated with a corresponding check. Re-review may also be appropriate when the codebase has changed substantially or a ticket has been sitting for a while. A 14-day interval is mentioned as an early working idea, not as a universal rule.

**Output:** a more independent ticket-quality check, explicit follow-up questions and a reusable skill or checklist for readiness reviews.

### Phase G: Specialized agents and testing

The workshop favours a small number of clearly separated roles over a large hierarchy of specialized agents. The roles discussed include:

- A planning or coordinating agent that prepares and distributes work.
- The Junior Engineer, which checks requirements and ticket readiness.
- An implementation agent that changes the product code.
- A test-focused agent that writes tests without changing the implementation.
- Review agents that inspect code changes or pull requests.

Separating test creation from implementation is intended to support a more test-driven workflow. One agent defines tests while another implements the behaviour, reducing the risk that a single agent unconsciously adjusts its tests to fit its own implementation. This separation is presented as an approach being explored, not as a fully settled system.

The amount of process should match the task's size and risk. A small text correction or a minor dependency update should not necessarily go through the same elaborate ticket-grooming process as a substantial feature.

**Output:** a small set of defined agent responsibilities, with testing and implementation separated where that provides a meaningful quality benefit.

### Phase H: Implementation, review and deployment

Once a ticket is sufficiently prepared, it can be assigned to an implementation agent. Well-defined tickets can be processed in parallel. The presenter describes a background machine in Denver working through prepared tickets, with implementation followed by code review and validation. Human review remains part of the process before deployment, particularly for consequential changes.

The presenter reports that this workflow had recently shipped a number of pieces of work, including a reported 73 items over a 72-hour period. This is the presenter's account of an operating experiment, not independent evidence that every task can be delivered autonomously or safely without oversight.

The intended operating loop is **Build – Measure – Learn**: implement, observe the result, identify failures or friction, and improve the tickets, tests, skills or workflow before the next cycle.

**Output:** a repeatable implementation pipeline in which prepared tasks can be delegated, checked and improved through feedback.

### Phase I: Develop components in parallel and validate them visually

The fourth recording focuses on producing many working UI components from prepared tickets. Before implementation begins, the overall scope should pass a “shape test” or “smell test”: the work should fit the architecture, components should be sensibly scoped and dependencies should be understood. Tickets are expected to contain the user story, relevant materials to inspect, expected changes and likely affected files, so that much of the reasoning is completed before implementation starts.

Work takes place in a monorepo. A dependency graph determines which components can be developed concurrently and which are blocked by foundational work. Workspace and Cloudflare are mentioned as important dependencies in the demonstrated environment. Parallelism should increase only when the underlying structure is ready. The number of concurrent tasks also needs to be limited: too many agents can create resource pressure, port conflicts, flaky tests and difficult-to-diagnose failures.

Visual evidence becomes a major part of review. Playwright is used to run component flows and generate screenshots and videos. Screenshots should cover the relevant views and, where useful, different screen sizes. A central screenshot gallery is proposed, with results stored in Obsidian and linked to the corresponding Linear ticket. Videos can demonstrate a complete workflow and may include a spoken explanation for stakeholders who do not need to inspect every code change.

The “Steel Thread” idea is extended into a focused visual validation path: select a component or user journey, run it, inspect the screenshots and actual behaviour, and record errors with screenshots, descriptions and likely causes. Repeated workflows should be captured as reusable skills. Two examples discussed are a skill for creating screenshot galleries and a possible `SteelThreadSkill` for running and documenting a focused component check.

This recording explores a shift from exhaustive line-by-line review of every agent-produced change towards a combination of automated checks, visual outcome validation and targeted human review. The discussion does not establish one final merge policy. It includes both the idea of preventing GitHub merges while unresolved comments remain and a more deployment-oriented approach in which a functional component is deployed early to a Cloudflare environment for testing, even if some review comments are still open. Database-schema changes and other high-impact work are explicitly identified as requiring human scrutiny.

The practical approach is iterative and observational: start with small components, run them, inspect screenshots and videos, diagnose issues, improve tickets or skills, and repeat. Phrases such as “let it rip” and “machine-up-and-running” describe the emphasis on getting a working system running quickly; they should be understood in the context of prior ticket preparation and subsequent validation, not as a general recommendation to abandon planning or review.

**Output:** a component workflow combining Linear tickets, a dependency graph, monorepo development, bounded parallel agent work, Playwright screenshots and videos, a central visual gallery and reusable skills for component generation and validation.

## 3. Prompts and their intended outcomes

The following are reconstructed prompt patterns based on the workshop's instructions. They summarize the intended task and are not verbatim quotations.

### 1. Develop an architecture from source material

> Read the supplied product material and requirements. Propose an application architecture, including the main components and their relationships, data storage, authentication and authorization. Respect the stated technology constraints. Identify unresolved decisions, explain alternatives and ask questions where requirements are unclear.

**Intended outcome:** an architecture proposal, technical options and a list of open decisions.

### 2. Define the MVP / Steel Thread

> Identify the smallest end-to-end product workflow that can be implemented and delivered as a complete first release. Separate essential functionality from later enhancements and state the boundaries of the MVP.

**Intended outcome:** a bounded MVP specification and one complete initial user journey.

### 3. Create and iterate on a prototype

> Create interactive mockups from the specification and design brief. Cover navigation, interaction patterns, empty and error states, large data sets and accessibility. Incorporate feedback, and turn repeated corrections into general design rules.

**Intended outcome:** a clickable prototype, design rules and visual references for tickets.

### 4. Turn research and requirements into tickets

> Check whether existing research is still current and whether relevant files have changed. Split the work into Linear tickets. Describe the project goal, milestones, dependencies and acceptance criteria. Use the ticket template and ask questions when important information or decisions are missing.

**Intended outcome:** an ordered backlog with clear dependencies and actionable acceptance criteria.

### 5. Have the Junior Engineer review a ticket

> Review this ticket independently, with as little additional context as possible. Identify ambiguous requirements, missing information, undefined terms and assumptions an implementer would otherwise have to make. Ask all necessary questions. Recommend “ready” only when the task can be implemented and verified from the available information. Return remaining questions and, where useful, a model or effort recommendation.

**Intended outcome:** a “ready” or “not ready” assessment with concrete questions and a rationale.

### 6. Structure Obsidian as project memory

> Create a reusable skill for working with the Obsidian vault. Use the Obsidian CLI for file operations and consult its help. Add a `+index.md` file to each folder with titles and descriptions, and use consistent YAML metadata such as creation and modification dates. Keep the structure easy to navigate and ask before making significant structural decisions.

**Intended outcome:** a reusable vault-management skill, consistent metadata and a navigable project knowledge base.

### 7. Separate automated testing from implementation

> Assign test creation and implementation to separate roles. The test agent may create or modify tests but must not change the product implementation. The implementation agent may change the implementation but should not rewrite the tests to make its own work pass. Run the tests and compare the results with the acceptance criteria and prototype.

**Intended outcome:** a more independent test and implementation process, with clearer responsibility boundaries.

### 8. Implement a component and document it visually

> Take the prepared Linear ticket and inspect its dependencies and relevant project material. Implement the smallest functional component in the existing monorepo. Run the application and execute the relevant flow with Playwright. Capture screenshots for the required views and screen sizes, and record a video of the workflow. Link the evidence to the Linear ticket. Document errors with screenshots and likely causes, and turn recurring workflows or fixes into reusable skills.

**Intended outcome:** a working component, visual evidence, documented defects and reusable workflow skills where appropriate.

## 4. Knowledge management: Obsidian, prompts and documentation

A recurring problem in agentic development is that decisions and useful discoveries become scattered across chat histories, files and individual memory. The workshop explores Obsidian as a local, file-based project memory. The important requirements are quick capture, searchability, navigability and version history, rather than an elaborate knowledge-management taxonomy.

The proposed structure includes:

- An inbox for notes that have not yet been classified.
- Relatively shallow folders instead of a complex hierarchy.
- A `+index.md` file in each folder, listing note titles and short descriptions.
- Consistent YAML metadata, including creation and modification dates.
- Separate places for project decisions, prompts, research, working notes and frustrations.
- Periodic review and cleanup so that the vault remains useful.
- Git commits and pushes to retain a change history and backup.
- Consideration of keeping the vault local or offline to reduce synchronization and data-integrity problems.

The presenter considers Obsidian alongside other ways of organizing information, including Artifacts, Google Workspace and Notion. The direction is deliberately incremental rather than an attempt to design a comprehensive system in advance.

One practical pattern is described as “rant at the agent”: dictate unstructured thoughts or frustrations first, then ask an agent to turn them into organized notes, prompts, decisions or documentation. This separates capturing information from structuring it.

## 5. Model selection, cost and security boundaries

Not every task requires the strongest or most expensive model. Smaller models may be sufficient for constrained classification and preliminary checks, while complex planning, implementation or ambiguous reasoning may justify a more capable model. The Junior Engineer can also recommend a model and effort level based on the ticket's complexity.

TypeSafe is mentioned as an example of a constrained evaluation approach in which the output is limited to formats such as true/false, multiple choice or confidence scores. Such formats can be useful for narrow checks, but are not intended for open-ended explanations or essays.

Security and data integrity remain explicit concerns. Agents should receive only the permissions needed for their role. Read-only access is considered appropriate for some tasks. File access can be constrained through naming conventions and tool rules. Actions taken outside the development environment, or communications made on behalf of a person, should not happen without appropriate control. Human approval is particularly important for sensitive or consequential changes, including database-schema work.

## 6. Concrete outputs of the workshop

The workflow produces or proposes several categories of artifacts:

1. **Product artifacts:** architecture proposal, MVP and Steel Thread definition, interactive mockups, theme or design brief, and reusable design rules.
2. **Planning artifacts:** Linear project, tickets, user stories, acceptance criteria, milestones and dependency relationships.
3. **Agent artifacts:** skills for ticket decomposition, ticket grooming, Junior Engineer readiness reviews and Obsidian operations; role definitions for implementation, testing and review agents.
4. **Quality artifacts:** Playwright tests, linting and Git hooks where applicable, code-review steps and validation procedures.
5. **Knowledge artifacts:** Obsidian notes, folder indexes, YAML metadata, prompt collections and recorded decisions.
6. **Component and review artifacts:** dependency graph, Playwright screenshots and videos, screenshot gallery, visual evidence linked to each Linear ticket, and reusable skills for component workflows and reviews.
7. **Operating model:** prepared tickets are assigned to background agents and taken through implementation, automated or visual validation, and targeted human review. People retain control over high-impact decisions and deployment approvals.

## 7. Main lessons

- **A few clearly defined agents are often more useful than a complex agent hierarchy.** Avoid adding roles and tools without a concrete need.
- **Implementation quality depends heavily on ticket quality.** A stronger model does not automatically resolve an ambiguous task.
- **An independent reviewer can expose hidden assumptions.** The Junior Engineer is deliberately given limited context so that it can identify what a new implementer would not know.
- **“Ready” must be an operational standard.** It should mean that the work can be implemented and verified, not simply that an agent has assigned a status.
- **Prototypes and tests make requirements verifiable.** Text alone often leaves too much room for interpretation.
- **Important knowledge must leave the chat history.** Decisions, prompts and repeatable processes belong in tickets and versioned files.
- **Automation needs boundaries.** Permissions, human approvals, reviews and validation remain necessary parts of the system.
- **Start with the simplest workable process and improve it through use.** The workflow should respond to observed failures rather than accumulate unnecessary ceremony.
- **Make results visible.** Screenshots and videos from real Playwright runs provide a shared basis for review and stakeholder feedback.
- **Parallel work requires dependency management.** More agents help only when foundational components, shared resources and blockers are understood.
- **Fast deployment is not the same as deployment without control.** The fourth recording explores the tension between early deployment and formal review but does not settle on one universal policy.

## 8. What was demonstrated and what remains a target state

Across the four recordings, the presenter demonstrates or describes concrete work with architecture and design artifacts, a ticket structure, a readiness-review role, reusable skills, Obsidian integration, dependency-aware component development and Playwright-based visual validation. The presenter also reports using background agents to process prepared tickets through implementation, review and validation.

Other elements are still experiments or proposed next steps: the exact design of the two-agent testing and implementation arrangement, how to balance a fresh Junior Engineer against a continuing one, model evaluation, and the degree to which review and deployment can be automated. The component-focused recording also contains an unresolved tension between strict merge requirements and an early-deployment approach for rapid validation.

The workshop is therefore best understood as a description of an evolving engineering operating model, not as a finished, universally applicable production recipe. Its recurring pattern is to prepare work carefully, delegate bounded tasks, make results observable, review consequential changes and refine the process based on what actually happens.

**In short:** the human contribution moves upstream towards product definition, architecture, task quality and quality standards. Agents take on more of the implementation work, but their autonomy depends on a process that can prepare, observe, verify and correct their output.
