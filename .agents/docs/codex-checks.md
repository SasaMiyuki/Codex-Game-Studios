# Explicit checks in Codex

No event hooks are registered. Before using a workflow, explicitly resolve its
configuration. Read relevant `.agents/rules/*.md` files for their `paths:` patterns;
their frontmatter does not cause Codex to load them automatically.

The following adapter constructs the retained validators' JSON input. This is an
internal compatibility format, not a claim that Codex emits Claude events:

```text
python scripts/studio_check.py before-read --file design/gdd/example.md
python scripts/studio_check.py before-read --file design/gdd/example.md --offset 1 --limit 80
python scripts/studio_check.py before-write --file design/game-brief.md --content-file <proposed-content-file>
python scripts/studio_check.py after-write --file assets/data/example.json
python scripts/studio_check.py before-command --command "git commit -m example"
```

Use a scratch file containing the proposed complete content for before-write;
after-write checks inspect the actual disk file. The before-command operation
inspects text only and NEVER executes the proposed command. It cannot authorize
committing, pushing, tagging, deployment or publication. Return codes/output keep
the underlying checks' meaning: warnings can exit zero, and a zero exit does not
prove gameplay. Missing tools, adapters not invoked and untested hook paths stay
NOT ASSESSED. `STUDIO_BASH` or `--bash` can select Git Bash on Windows.

Before a read/write/commit that calls for the corresponding check, run it
explicitly and examine the output. Do not claim automatic coverage. Session
orientation, checkpoint recovery and subagent-artifact checks are performed by the
coordinator using actual project artifacts; the retained lifecycle scripts are
reference adapters, not an active lifecycle integration.

Framework structure:

```text
python scripts/validate_codex.py
```

This validator needs PyYAML. Normal helpers use their own upstream parsing/fallback
logic. Skill/spec reading is distinct from running games, browser screenshots,
performance tests or human playtesting. Run relevant checks and report actual
commands and results; never turn skipped checks into passes.
