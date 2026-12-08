---
name: changelog
description: "Old name of $write-changelog. Prints one line, then runs $write-changelog."
---

Before this workflow, read `.agents/docs/codex-runtime.md` and apply its host mapping, authorization and check rules.

Arguments: [version|sprint-number]


# $changelog — old name of $write-changelog

Several AI tools keep `$changelog` for a command of their own, so this skill is now
`$write-changelog`.

1. Print this line exactly, as the first line of your reply:

   $changelog is now $write-changelog. Running $write-changelog.

2. Run the `write-changelog` skill by reading and following its `.agents/skills/<name>/SKILL.md` entry (substitute the named skill), passing these arguments unchanged
   (none, if this is empty): <user arguments after the skill name>

Do nothing else here: `$write-changelog` does the work.
