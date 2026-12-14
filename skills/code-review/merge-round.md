# code-review, a round after a merge of the base

The proofer opens this file from the rule on a verifying round in
`agents/proofer.md` *Rules*, where the range of the round holds a merge of
the base, before it reviews, and not otherwise. The orchestrator spawns
such a round as `skills/code-review/orchestration.md` *Orchestrator: the
pull request opens once the work item is cleared* states.

**A round after a merge of the base reviews the branch's own commits and
the merge's resolution, and holds the work item against the merged tree.**
Where a verifying round's range `<a>..<b>` holds a merge of the base, the
code the round reviews is what the branch's own commits changed, which
`git log --ignore-submodules=none --no-merges -p <a>..<b> ^<base>` prints,
and what the merge's resolution changed, which
`git show --ignore-submodules=none <merge>` prints. The flag keeps a moved
submodule pointer in both whatever the repository's settings say, as
`lib/gitcmd.py#FLAGS` does for the scripts. What the merge brought
in from the base is other work items' text, which the row *No pull request
without a cleared inspection* of `skills/core/SKILL.md` *Judgment is not licence to skip
a party* held at their own pull requests, and the round reviews none
of it. That text is part of the target all the same. The round holds this
work item's diff, and the records a later step acts on by the rule of
`agents/proofer.md` opening **A round reads the records a later step acts
on**, against the tree as merged, the policy root as the merge left it
among it. A unit of
the diff that the merged tree contradicts, or a sentence of those records
that it contradicts where the sentence's reader would then do something
wrong, is a finding located in the file that holds it, the file of this
work item's diff for a unit and the file of its records for a sentence,
and never in the merged-in text, which the finding names on
`evidence:`. No part of this read is left to the settle, which reads and
writes only the sections the released designs' `## Rule changes` name
(`skills/settle/rule-changes.md` *Rule changes*).
