# LLM Coding Skills

Reusable instructions for AI coding agents, from reviewing a requirements document to designing a system, implementing a change, and verifying a release. Each skill gives the agent a workflow, checks for common failure modes, and guidance on what evidence to gather before calling the work complete.

Start with **Software Development** for work that spans several stages. Pick a specialist if you already know where you need help.

## Skill catalog

| Skill | Use it to |
| --- | --- |
| [Software Development](skills/software-development/SKILL.md) | Plan and verify engineering work across the development lifecycle. The [capability router](skills/software-development/references/ROUTER.md) indexes all 91 bundled procedures, from requirements discovery to operations and maintenance. |
| [Headless Architecture](skills/headless-architecture/SKILL.md) | Separate the backend from its user interfaces and design APIs for multiple clients. |
| [User Interface Design](skills/design-user-interfaces/SKILL.md) | Make screens easier to understand and navigate, with checks for feedback, errors, and accessibility. |
| [Application Design Patterns](skills/application-design-patterns/SKILL.md) | Choose patterns for application code, including how to handle dependencies and variation in behavior. |
| [Software Architecture Patterns](skills/software-architecture-patterns/SKILL.md) | Compare system-level patterns and reason about boundaries, deployment, and operational trade-offs. |
| [UML Modeling](skills/uml-modeling/SKILL.md) | Choose and review diagrams that clarify structure, behavior, interactions, or deployment. |
| [Data Persistence](skills/data-persistence/SKILL.md) | Choose one or more storage models and define ownership, consistency, migration, and recovery. |
| [Domain Modeling and Business Rules](skills/domain-modeling-and-business-rules/SKILL.md) | Capture domain language, invariants, policy exceptions, and examples that are ready to test. |
| [Workflow and State Machine Design](skills/workflow-and-state-machine-design/SKILL.md) | Define transitions, approvals, timers, retries, and recovery for work that spans people or systems. |
| [Identity, Authorization, and Tenant Isolation](skills/identity-authorization-and-tenant-isolation/SKILL.md) | Design access rules and verify ownership checks, revocation, and tenant boundaries. |
| [AI Application Engineering](skills/ai-application-engineering/SKILL.md) | Design and evaluate model-powered features, retrieval, assistants, and MCP integrations. |

## Try a skill

For a quick trial in an agent that can read these files, point it to a `SKILL.md` and give it a specific task. Keep the full skill folder available so the agent can read its referenced resources.

For Codex project discovery, clone this repository, then copy the complete folder for each skill you want into `.agents/skills/` in your project. For example, from the root of your project in a POSIX shell:

```sh
git clone https://github.com/edpolanco/llm-coding-skills.git
mkdir -p .agents/skills
cp -R llm-coding-skills/skills/software-development .agents/skills/
```

Start a new Codex session in your project and select **Software Development**. For another agent, check where it discovers skills or whether it can load instructions from a file. For Codex setup details, see [OpenAI's Codex skills documentation](https://developers.openai.com/codex/skills).

**Example prompt**

> Use the Software Development skill to review `requirements.md` for implementation readiness. Identify ambiguous rules and missing acceptance criteria. Cite the requirement or section for each finding, then list what can proceed and what needs a decision.

## Status

The master framework is a release candidate. It includes templates, sample cases, and an offline evaluation harness. See the [release status](skills/software-development/references/RELEASE-STATUS.md) for recorded checks and the model-effectiveness evaluations that remain open. Review agent outputs against your project's requirements and actual test results.

## Feedback and contributions

Open an issue for a missing workflow, unclear instruction, or reproducible failure. Include the skill name, the task you gave the agent, what happened, and the result you expected. A small example with fictional or redacted data makes the issue easier to reproduce.

## License

The skills are available under the [MIT License](LICENSE). Anyone may use, modify, and redistribute them free of charge, including for commercial purposes, as long as copies or substantial portions retain the copyright and license notices.
