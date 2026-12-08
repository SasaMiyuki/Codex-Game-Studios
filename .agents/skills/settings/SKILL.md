---
name: settings
description: "Old name of $project-settings. Prints one line, then runs $project-settings."
---

Before this workflow, read `.agents/docs/codex-runtime.md` and apply its host mapping, authorization and check rules.

Arguments: [key | key=value | --local key=value]


# $settings — old name of $project-settings

Several AI tools keep `$settings` for a command of their own, so this skill is now
`$project-settings`.

1. Print this line exactly, as the first line of your reply:

   $settings is now $project-settings. Running $project-settings.

2. Run the `project-settings` skill by reading and following its `.agents/skills/<name>/SKILL.md` entry (substitute the named skill), passing these arguments unchanged
   (none, if this is empty): <user arguments after the skill name>

Do nothing else here: `$project-settings` does the work.
