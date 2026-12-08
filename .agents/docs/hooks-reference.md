# Retained check adapters

This edition does not register automatic hooks or supply Claude permission JSON.
Use `.agents/docs/codex-checks.md` for supported explicit invocations. Retained
scripts validate reads, proposed writes, registries, assets and proposed git
commands. Their old event labels describe input formats, not Codex lifecycle events.

Session, notification, compaction and agent audit scripts remain available as
source references; they are not invoked automatically. The coordinator reads
checkpoints and verifies actual agent artifacts explicitly. The files under
`hooks-reference/` document historical payloads for adapter maintenance only.
