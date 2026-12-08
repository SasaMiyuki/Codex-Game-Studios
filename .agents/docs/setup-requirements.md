> Codex edition: apply `.agents/docs/codex-runtime.md`. Inherited lifecycle/event descriptions are historical adapter context; only explicitly invoked checks run.

# Runtime requirements

Use Codex with local file and shell access. Shared helpers require Python 3 and
Bash (Git for Windows provides Bash on Windows). Do not assume the Windows system
bash.exe is Git Bash: select the installed Git Bash executable when necessary.
Three.js vendoring needs Node.js/npm for bundled output; its curl fallback needs
a local HTTP server. Browser checks need Chrome, Edge or Chromium. A grown Web
project also needs the Node version specified by its scaffold/package metadata.
Read `.agents/docs/codex-checks.md` before claiming checks ran. No Claude CLI,
API key, model or settings file is needed.
