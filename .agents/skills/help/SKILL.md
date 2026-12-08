---
name: help
description: "Old name of $next-step. Prints one line, then runs $next-step."
---

Before this workflow, read `.agents/docs/codex-runtime.md` and apply its host mapping, authorization and check rules.

Arguments: [optional: what you just finished, e.g. 'finished design-review' or 'stuck on ADRs']


# $help — old name of $next-step

Most AI tools keep `$help` for a command of their own, so this skill is now
`$next-step`.

1. Print this line exactly, as the first line of your reply:

   $help is now $next-step. Running $next-step.

2. Run the `next-step` skill by reading and following its `.agents/skills/<name>/SKILL.md` entry (substitute the named skill), passing these arguments unchanged
   (none, if this is empty): <user arguments after the skill name>

Do nothing else here: `$next-step` does the work.
