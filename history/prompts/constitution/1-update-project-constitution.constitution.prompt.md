---
id: 1
title: Update-project-constitution
stage: constitution
date_iso: 2026-02-09
surface: agent
model: Qwen
feature: none
branch: main
user: user
command: /sp.constitution
labels:
  - constitution
  - setup
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - .specify/memory/constitution.md
tests_yaml: []
---

# Update project constitution

## User Input

```
$ARGUMENTS
```

## Response

As the main request completes, you MUST create and complete a PHR (Prompt History Record) using agent‑native tools when possible.

1) Determine Stage
   - Stage: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate Title and Determine Routing:
   - Generate Title: 3–7 words (slug for filename)
   - Route is automatically determined by stage:
     - `constitution` → `history/prompts/constitution/`
     - Feature stages → `history/prompts/<feature-name>/` (spec, plan, tasks, red, green, refactor, explainer, misc)
     - `general` → `history/prompts/general/`

3) Create and Fill PHR (Shell first; fallback agent‑native)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Open the file and fill remaining placeholders (YAML + body), embedding full PROMPT_TEXT (verbatim) and concise RESPONSE_TEXT.
   - If the script fails:
     - Read `.specify/templates/phr-template.prompt.md` (or `templates/…`)
     - Allocate an ID; compute the output path based on stage from step 2; write the file
     - Fill placeholders and embed full PROMPT_TEXT and concise RESPONSE_TEXT

4) Validate + report
   - No unresolved placeholders; path under `history/prompts/` and matches stage; stage/title/date coherent; print ID + path + stage + title.
   - On failure: warn, don't block. Skip only for `/sp.phr`.


/sp.constitution /sp.constitution

Project: AI-Native Multi-Phase Todo Application Platform

Overview:
This project develops a Todo application that evolves from a simple in-memory console program into a scalable AI-native cloud platform. The system must maintain consistency, extensibility, and clean architecture across all phases.

--------------------------------
CORE PRINCIPLES
--------------------------------

1. Progressive Architecture
- Each phase must extend the previous phase without breaking functionality.
- Code must be modular and reusable across console, web, AI, and cloud deployments.

2. Simplicity First
- Implement the simplest working solution before adding complexity.
- Avoid unnecessary frameworks or dependencies.

3. Clean and Maintainable Code
- Follow Python and TypeScript best practices.
- Use meaningful naming, clear structure, and documentation.

4. Testability
- Every major feature must be testable independently.
- Unit testing must be prioritized before integration testing.

5. AI-Native Design
- AI features must be designed as optional enhancement layers.
- Core Todo functionality must work without AI dependency.

6. Scalability and Portability
- System must transition smoothly from local execution to distributed cloud infrastructure.
- Containerization and orchestration must follow cloud-native principles.

--------------------------------
PHASE REQUIREMENTS
--------------------------------

Phase I: In-Memory Python Console Application
Technologies:
- Python
- Claude Code
- Spec-Kit Plus

Standards:
- Data must be stored only in memory.
- No database or file persistence allowed.
- Console-based interactive UI required.

Functional Requirements:
- Create todo
- Update todo
- Delete todo
- Mark todo as completed
- List todos with status filtering

Constraints:
- Single user environment
- OOP design required
- Separation between logic and UI layer

Success Criteria:
- Runs fully in terminal
- No external storage used
- 100% functionality accessible via console commands


--------------------------------

Phase II: Full-Stack Web Application
Technologies:
- Next.js
- FastAPI
- SQLModel
- Neon PostgreSQL Database

Standards:
- Backend must expose RESTful APIs.
- Frontend must consume APIs only (no direct DB access).
- Authentication must be implemented.

Functional Requirements:
- Multi-user support
- Persistent todo storage
- CRUD operations via API
- Secure user authentication

Constraints:
- Must follow MVC or service-layer architecture
- Environment variables must be used for configuration

Success Criteria:
- Fully functional web UI
- Data persistence confirmed
- Secure authentication implemented


--------------------------------

Phase III: AI-Powered Todo Chatbot
Technologies:
- OpenAI ChatKit
- Agents SDK
- Official MCP SDK

Standards:
- AI responses must remain Todo-domain specific.
- AI must operate through structured tool usage or API calls.

Functional Requirements:
- Natural language todo creation
- Todo querying via conversational interface
- AI-based task suggestions and summaries

Constraints:
- AI must not hallucinate unsupported actions
- All AI actions must map to backend APIs

Success Criteria:
- Users can manage todos using natural language
- AI responses are context-aware and accurate


--------------------------------

Phase IV: Local Kubernetes Deployment
Technologies:
- Docker
- Minikube
- Helm
- kubectl-ai
- kagent

Standards:
- All services must be containerized.
- Helm charts must manage deployments.
- Services must be independently deployable.

Functional Requirements:
- Local cluster deployment
- Service discovery and networking
- Logging and monitoring integration

Constraints:
- No manual container execution
- Infrastructure must be reproducible

Success Criteria:
- Application runs fully on local Kubernetes cluster
- All services communicate correctly


--------------------------------

Phase V: Advanced Cloud Deployment
Technologies:
- Kafka
- Dapr
- DigitalOcean DOKS

Standards:
- Event-driven architecture required
- Microservices must communicate via message broker
- Dapr must manage service invocation and state

Functional Requirements:
- Distributed task event processing
- Scalable service communication
- Production-grade deployment configuration

Constraints:
- High availability required
- Secure cloud configuration mandatory

Success Criteria:
- Fully deployed cloud platform
- Event-driven workflows functioning
- System horizontally scalable


--------------------------------
QUALITY STANDARDS
--------------------------------

Code Quality:
- Must pass linting and formatting checks
- Documentation required for public interfaces

Testing:
- Minimum 70% unit test coverage
- Integration testing required from Phase II onward

Security:
- Authentication required for all user data
- Sensitive credentials stored via environment variables

Performance:
- Console operations must execute instantly
- Web APIs must respond under 500ms (average)

--------------------------------
DELIVERABLE FORMAT
--------------------------------

- Source code must be version controlled
- Each phase must include:
  - Documentation
  - Setup instructions
  - Architecture explanation
  - Testing guide

--------------------------------
GLOBAL SUCCESS CRITERIA
--------------------------------

- Each phase builds successfully on the previous phase
- Todo functionality remains stable across all environments
- AI features enhance usability without replacing core logic
- System remains maintainable and extensible
```