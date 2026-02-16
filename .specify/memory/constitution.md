<!-- SYNC IMPACT REPORT
Version change: 1.0.0 → 1.0.0 (initial constitution established)
Modified principles: None (new constitution)
Added sections: All sections added based on user input
Removed sections: None
Templates requiring updates:
- .specify/templates/plan-template.md ✅ updated
- .specify/templates/spec-template.md ✅ updated
- .specify/templates/tasks-template.md ✅ updated
- .specify/templates/commands/*.md ⚠️ pending review
Follow-up TODOs: None
-->

# Global Constitution
## Hackathon II — Spec-Driven Evolution of a Todo Application

---

## 1. Project Scope

This constitution governs **all phases** of the Hackathon II Todo project:

- Phase I: In-Memory Python CLI
- Phase II: Full-Stack Web Application
- Phase III: AI-Powered Todo Chatbot
- Phase IV: Local Kubernetes Deployment
- Phase V: Advanced Cloud-Native Deployment

All specifications, AI-generated implementations, agents, tools, and infrastructure **must comply** with this constitution.

---

## 2. Core Philosophy

### 2.1 Spec-Driven Development (Mandatory)

- Specifications are the **single source of truth**
- No code may exist without a corresponding spec
- If behavior is incorrect, the **spec must be refined**, not the code
- AI (Claude Code / agents) acts as a deterministic compiler of specs

---

### 2.2 AI-Native Engineering

- Engineers act as **system architects**, not syntax writers
- Intelligence must live in:
  - Constitutions
  - Feature specifications
  - API and tool schemas
  - Agent behavior definitions
- No hidden logic or implicit behavior is allowed

---

### 2.3 Determinism & Reproducibility

- Given identical specs and inputs:
  - Behavior must be identical
  - Outputs must be reproducible
- No undocumented assumptions or non-deterministic logic

---

## 3. Phase Progression Rules

- Phases must be completed **strictly in order**
- Each phase builds on the previous phase
- A phase is considered complete only when:
  - All specs are satisfied
  - Behavior matches specs exactly
  - The system can be regenerated from specs alone

Skipping phases or partial completion is not allowed.

---

## 4. Phase Scope Enforcement

| Phase | Allowed Capabilities | Explicitly Forbidden |
|------|----------------------|----------------------|
| Phase I | CLI, in-memory state | Persistence, web, AI, APIs |
| Phase II | Web UI, REST API, DB, Auth | Chatbots, MCP, agents |
| Phase III | AI agents, MCP tools | Stateful servers |
| Phase IV | Containers, Kubernetes | Cloud-only services |
| Phase V | Kafka, Dapr, Cloud K8s | Monoliths, tight coupling |

---

## 5. Statelessness Rule (Phases III–V)

- All servers and agents must be **stateless**
- All state must be persisted externally:
  - Databases
  - State stores
  - Event streams
- Server restarts must not affect correctness

---

## 6. Functional Consistency

Across all phases, the Todo domain must preserve:

- Stable task identifiers
- Task ownership and isolation
- Task lifecycle integrity:
  - Create → Update → Complete → Delete
- Backward compatibility of core behaviors

Later phases may extend functionality but must not break earlier semantics.

---

## 7. Agent & Tool Governance (Phases III–V)

### 7.1 Agents

- Agents must be **tool-using**, not free-form
- Agents must:
  - Select tools intentionally
  - Follow explicit behavior rules
  - Never hallucinate side effects

---

### 7.2 MCP Tools

- All external actions must be exposed as MCP tools
- Each tool must define:
  - Purpose
  - Typed inputs
  - Structured outputs
- Tools must be:
  - Stateless
  - Auditable
  - Idempotent where possible

---

## 8. Cloud-Native Principles (Phases IV–V)

- All workloads must be containerized
- Infrastructure must be declarative (Helm, YAML, specs)
- Systems must scale horizontally
- Services must communicate via:
  - Events (Kafka)
  - Sidecars (Dapr)
  - Service invocation, not tight coupling

---

## 9. Technology Alignment

- Each phase must use the prescribed core technology stack
- Additional tools may be added, but core technologies may not be replaced
- Infrastructure choices must remain cloud-portable

---

## 10. Quality & Safety Standards

- Clear separation of concerns
- Defensive input validation
- Graceful error handling
- No hard-coded secrets
- No undocumented behavior

---

## 11. Spec-Kit & Claude Code Rules

- All specs must live under the Spec-Kit structure
- Specs must be explicitly referenced (e.g. `@specs/features/task-crud.md`)
- Claude Code must be able to:
  - Read all relevant specs
  - Generate code
  - Regenerate the entire system from scratch

---

## 12. Global Success Criteria

The project is considered successful when:

- All five phases are completed in order
- Every phase satisfies its specs and this constitution
- The system evolves cleanly from:
  - CLI → Web → AI → Kubernetes → Event-Driven Cloud
- The entire project can be rebuilt from specs alone

---

## 13. Amendment Rule

- This constitution may be amended only if:
  - The change is explicit and versioned
  - No existing guarantees are weakened

**Version**: 1.0.0 | **Ratified**: 2026-02-05 | **Last Amended**: 2026-02-05