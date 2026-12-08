# Codex Game Studios -- Game Studio Agent Architecture

Indie game development managed through 49 available studio role briefs.
Each agent owns a specific domain, enforcing separation of concerns and quality.

## Technology Stack

- **Engine**: [CHOOSE: Web / Godot 4 / Unity / Unreal Engine 5]
- **Language**: [CHOOSE: TypeScript / GDScript / C# / C++ / Blueprint]
- **Version Control**: Git with trunk-based development
- **Build System**: [SPECIFY after choosing engine]
- **Asset Pipeline**: [SPECIFY after choosing engine]

> **Note**: Engine-specialist agents exist for Godot, Unity, and Unreal with
> dedicated sub-specialists. Use the set matching your engine.

## Project Structure

Read `.agents/docs/directory-structure.md` when relevant.

## Engine Version Reference

<!-- ENGINE-REFERENCE-IMPORT: the line under this comment is engine-specific,
     and there is none until an engine is set. $setup-engine, the grow's record
     step and $project-settings (engine.name) write
     @docs/engine-reference/<engine>/VERSION.md here for the chosen engine. Skills
     that need the pinned version read that file on demand either way. -->


## Technical Preferences

`project.yaml` at the repo root is the primary config store — engine, specialists,
naming, platform, performance, modes. Skills resolve it via `resolve_config`
(see `.agents/docs/config-resolution.md`).

`.agents/docs/technical-preferences.md` is the **legacy fallback**, read on demand
when a key is absent from `project.yaml`. It is not imported here: before
`$setup-engine` runs it is almost entirely `[TO BE CONFIGURED]` placeholders, and
after it runs `project.yaml` holds the real values.

## Coordination Rules

Read `.agents/docs/coordination-rules.md` when relevant.

## Runtime and collaboration

Read `.agents/docs/codex-runtime.md` before using this template. It defines native
skill discovery, explicit config commands, role delegation and authorization.
Read relevant `.agents/rules/` files when editing their paths; they are guidance,
not automatically loaded rules. Check the actual host capabilities.

First session: `$start`. For a browser/Three.js game: `$prototype` and your idea.
The project has no registered automatic hooks; use `.agents/docs/codex-checks.md`.

## Coding Standards

Read `.agents/docs/coding-standards.md` when relevant.

## Context Management

Read `.agents/docs/context-management.md` on demand — it is a reference, not
session context. Two of its conventions are load-bearing and cited by name
elsewhere in the repo, so they are restated here rather than lost:

- **`production/session-state/active.md` is the session checkpoint.** The file is
  the memory, not the conversation. Read it first after any compaction, crash, or
  `/clear`.
- **Helpers in `.agents/scripts/` emit observations, never verdicts.** A script
  that scores or judges will eventually contradict a mode or override it cannot
  see. (Cited by `artifact-check.sh` and `adr-dep-graph.sh`.)
