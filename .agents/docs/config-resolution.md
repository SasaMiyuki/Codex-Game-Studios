> Codex edition: apply `.agents/docs/codex-runtime.md`. Inherited lifecycle/event descriptions are historical adapter context; only explicitly invoked checks run.

# Configuration resolution in Codex

Run the explicit command supplied by the selected skill from the project root:

```bash
bash .agents/hooks/yaml-helper.sh resolve_config --keys review_mode,automation,workflow
```

The helper preserves upstream local overrides, project values and documented
fallbacks. It is a shell utility, not a Codex hook registration. The command runs
only when explicitly invoked. Additional helpers are listed in yaml-helper.sh.
Do not claim the settings were preloaded. On failure report what could not be
read; use `.agents/docs/codex-runtime.md` for fallback and authorization rules.
