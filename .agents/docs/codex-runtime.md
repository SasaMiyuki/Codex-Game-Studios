# Codex runtime contract

This edition adapts Donchitos/Claude-Code-Game-Studios for Codex. Preserve the
game-development workflows, 49 role briefs, project settings and Three.js helpers.
Read this contract before a skill or delegated role. It supersedes inherited
Claude-specific execution assumptions and repeated per-file approval examples.

## Root, discovery and inputs

Open the whole project in Codex. Skills live in `.agents/skills/<name>/SKILL.md`.
Use `$start`, `$prototype`, or `$help`; these are conversation inputs, not shell commands.
Plain-language requests may select a matching skill. If discovery is unavailable,
read the requested SKILL.md directly and follow its instructions. Other ChatGPT
surfaces need filesystem/shell access or a packaged plugin; uploading this folder
does not itself install tools or grant local access.

All `.agents/...` commands and references are relative to the project root, even
when a skill was loaded by absolute path. `references/...` inside a skill is relative
to that skill folder. Do not copy only the skill folders into a global directory:
they depend on the rest of this template. Inputs come from the user's message;
there is no automatic argument-variable substitution or shell preprocessing.

## Tools and configuration

Use the actual host's file reader/editor, shell, search and browser capabilities.
Read/Glob/Grep/Write/Edit/Bash in inherited prose describe operations, not required
tool names. Use `rg` for local search when available. For web claims and uncertain
APIs, use the host web tools. For browser evidence, use the available browser tools
or the supplied local browser scripts, and inspect screenshots.

Execute each skill's explicit startup command before using its resolved settings:
`bash .agents/hooks/yaml-helper.sh resolve_config --keys ...`. This preserves
project.local.yaml -> project.yaml -> documented defaults. A shell failure is not
a successfully resolved default: disclose it, inspect config directly when possible,
and ask about settings that cannot be established. Rerun after changing config.

Use a host question tool when available; otherwise ask in conversation and wait.
A skipped prompt is not consent. Subagents return questions to the parent, which
asks the user. Never assume a question tool exists inside a child context.

## Roles, delegation and task state

Files in `.agents/agents/` are role briefs, not automatically registered Codex agent
types. A `studio role: NAME` selects that file for the delegation prompt, never a
tool schema field. No role or skill chooses a model or changes reasoning effort.
Use the session/host defaults; report a model or effort only if actually known.

When delegation is requested or authorized and supported, the coordinator reads
the role brief and passes its instructions, this contract, objective, inputs,
output paths, allowed writes and acceptance criteria to a real host child agent.
On this desktop host use `collaboration.spawn_agent`, `send_message`, `wait_agent`
and follow-up tools. Other hosts may expose different tools; inspect availability.
Do not pass a studio role name as a native `subagent_type`, assume named agent types
exist, or silently start 49 workers. Respect actual concurrency limits and do not
let overlapping writers change the same files concurrently. Await independent
results before dependent phases; a child return must be checked against artifacts.

Without authorized delegation, perform the needed role passes sequentially in the
current session and disclose that they are in-session reviews, not independent
review. A gate requiring independent evidence stays PENDING until obtained.
Host task operations mean the available plan/task tools; otherwise maintain a
small task ledger in the approved session checkpoint. Do not invent task APIs.

## Authorization and evidence

The user's instructions and existing authorization govern. Ask when requirements
are materially ambiguous or scope changes; do not ask again for already authorized
routine writes. Project automation modes never expand authorization. Follow any
user requirement to explain a bug and obtain approval before fixing it. Do not
commit, push, publish, deploy or contact third parties without authorization.

`.agents/rules/` contains path guidance, not automatically enforced host rules.
Read the relevant rule files before editing matching paths. The legacy hooks in
`.agents/hooks/` are NOT registered with Codex. No automatic read/write/commit,
session, compaction or subagent event enforcement is claimed. See
`.agents/docs/codex-checks.md` for explicit checks. A missing invocation, tool or
artifact must be reported NOT ASSESSED; source/spec inspection is not a game run.
