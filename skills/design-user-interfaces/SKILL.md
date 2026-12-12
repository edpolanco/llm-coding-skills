---
name: design-user-interfaces
description: Design, implement, or review software user interfaces using principles of human perception, attention, memory, learning, decision-making, and motor interaction. Use when planning UI flows, creating or modifying screens and components, building forms or dashboards, or assessing usability of web, mobile, or desktop software.
---

# Design User Interfaces

Apply human-centered interface principles while solving the user's software task. Use the existing product conventions and design system where they fit. Treat the principles below as evidence-informed heuristics, not rigid laws; validate choices against the product's users, tasks, platform, accessibility needs, and constraints.

## Workflow

1. **Understand the user task.** Identify the user, their goal, the common path, important exceptions, and what information or decisions the interface must support. Inspect the existing application and design system before changing it. Ask only for details that block a sound design; otherwise state a reasonable assumption and proceed.
2. **Map the interaction.** Outline the task steps and the information needed at each step. Identify entry points, progress, completion, errors, empty/loading states, interruptions, and recovery. Keep the common path direct and make secondary actions available without competing with it.
3. **Structure the screen.** Group related content, establish a clear hierarchy, and make the next action and current status easy to find. Prefer familiar platform patterns unless the task or user evidence justifies a departure.
4. **Implement consistently.** Reuse the project's components, tokens, terminology, navigation patterns, and interaction behavior. Preserve existing architecture and avoid adding a new UI dependency unless the task requires it.
5. **Review the result.** Inspect the implemented screen or diff against the principles and the project constraints. Where the environment supports it, inspect rendered states and relevant viewport sizes. Report what was inspected and what remains unverified; do not claim usability validation without user evidence.

## Principles to apply

### Perception and visual organization

- **Expectations shape perception.** Build on familiar conventions and make unfamiliar behavior explicit. Use labels and examples that match users' vocabulary and goals.
- **Group by visual relationships.** Use proximity, alignment, similarity, and boundaries to show which items belong together. Keep labels close to controls; distinguish unrelated groups.
- **Create a meaningful hierarchy.** Emphasize the primary task, important information, and actionable status. Use heading levels, spacing, size, and contrast consistently; do not make every element equally prominent.
- **Use color as a supporting cue.** Never rely on color alone for meaning, status, or errors. Pair color with text, icons, shape, or position, and preserve adequate contrast in supported themes and states.
- **Place important signals in the user's focus.** Do not rely on peripheral vision or brief animation for critical information. Put feedback near the action or in a consistent status area and leave it visible long enough to understand.

### Reading, attention, and memory

- **Reduce unnecessary reading.** Use concise, specific labels and instructions. Prefer scannable sections and meaningful defaults over long explanatory text.
- **Limit working-memory demands.** Keep necessary context visible, preserve user-entered data, show progress in multi-step flows, and summarize consequential choices before commitment.
- **Favor recognition over recall.** Make available actions, valid formats, choices, and relevant prior values visible. Use examples, suggestions, and contextual help instead of requiring users to remember commands or hidden rules.
- **Keep attention on the task.** Avoid irrelevant prompts, competing calls to action, and unnecessary context switches. Explain where a workflow is going and what remains to be done.

### Learning and decision-making

- **Reuse learned patterns.** Keep terminology, control behavior, and navigation consistent across the product. Make novel interactions task-focused and explain them at the point of use.
- **Make exploration low-risk.** Provide preview, undo, cancel, or confirmation when an action has meaningful cost or is difficult to reverse. Use confirmation selectively; do not add friction to routine reversible actions.
- **Reduce decision burden.** Show a manageable set of relevant choices, use safe defaults when appropriate, and describe consequences in plain language. Do not hide important tradeoffs behind a default.
- **Support realistic user behavior.** Users may act quickly, miss details, or forget cleanup steps. Make completion visible, handle partial progress, and provide a clear way to recover.

### Interaction and responsiveness

- **Make controls easy to operate.** Provide sufficient target size and spacing for the input method, especially touch. Put frequent actions where they are easy to reach and avoid ambiguous clickable regions.
- **Give immediate, meaningful feedback.** Acknowledge input, show changed state, prevent duplicate submissions where appropriate, and make errors specific and actionable.
- **Respect time expectations.** Keep interactions responsive. For longer work, show progress or a useful intermediate state; explain delays and preserve the user's context if the operation fails.

## UI pitfalls and review checklist

Before considering UI work complete, check the relevant items:

- Is the user's primary goal apparent, and is the next action easy to identify?
- Do grouping, hierarchy, labels, and status communicate the intended meaning without guesswork?
- Can users scan the screen, or must they read and remember too much?
- Are choices, formats, and actions visible when users need them?
- Are color, animation, or peripheral notices the only way important information is conveyed?
- Are common patterns consistent, and are unusual actions explained where they occur?
- Can users see progress, recover from errors, and understand whether the action succeeded?
- Are destructive or costly actions appropriately reversible or confirmed?
- Are controls operable with the intended input method and accessible with supported assistive technology?
- Have relevant screen states and sizes been inspected, and are validation claims limited to observed evidence?

## Related skills

- Use `workflow-and-state-machine-design` for allowed transitions, handoffs, and recovery states shown in the interface.
- Use `identity-authorization-and-tenant-isolation` when screens or actions differ by role or site. Use the resulting permissions to design visible actions and access-denied states.
- Use `ai-application-engineering` for model-driven interactions. Design how users see supporting sources, recover from failures, and approve consequential actions.

## Working with project artifacts

- For a design request without a repository, provide a concise task flow, screen structure, interaction states, and rationale before or alongside any requested mockup or code.
- For repository changes, first locate the relevant UI components and existing conventions; make focused changes in the project's stack.
- For a UI review, report concrete findings tied to user impact and location, then recommend prioritized fixes. Separate observed defects from hypotheses that need user testing.
- If requirements conflict with a principle, explain the tradeoff briefly and follow the user's stated product constraints unless doing so would create a serious accessibility or safety issue.

This skill distills the human-perception and cognition themes in Jeff Johnson's *Designing with the Mind in Mind* into an implementation workflow. Apply the ideas to the specific interface rather than treating this summary as a complete substitute for the book or user research.
