# Follow-up

**What belongs here, and it is a narrow list.**

A **schedulable item in a repository with no tracker** — something a person
could plan, in a project that has nowhere else to file it. This repository has
a tracker, so it should normally hold none of those.

**Every row names a person, with no condition attached.** An answerer column
reading `repository owner, next time X is opened` is a
condition wearing a person's clothes: nobody agreed to open `X`, so nobody
answers. A row that
cannot name who answers it does not belong in this file.

**Anything tied to a coordinate is a `# RIDER:` comment at the line it is
about.** `grep -rn "RIDER:"` is the repository-wide list, and it needs no file
kept in sync. A rider is not "someone should do this" — it is *"if you open
this file, do this too"*, and its whole value is arriving at the person who
opens the file. Moving it to the coordinate is what makes `next time X is
opened` do its job instead of being written down as though a person had
promised it.

An issue is no better for that purpose. It reaches whoever browses the
tracker; nobody greps the issue list before editing a hook. And a rider has no
completion of its own — it closes when the file it rides on is next changed,
which nothing can schedule.

**What that costs.** Nothing forces a rider to be deleted, so a comment can
outlive the fix it asked for. A rider is a comment and nothing more: it
carries no stamp, and no check reads it. **A rider outliving its fix is the
reader's finding.** Whoever opens the file reads the rider against the code in
front of them, then does what it asks and deletes it, or deletes it as spent.
The judgment is that a rider outliving its fix costs a confused reader for a
minute, while a rider nobody ever sees costs the defect. **This is written
down so it can be overturned**: if spent riders mislead more readers than live
ones reach, the trade was wrong and the list comes back.

## Schedulable items with nowhere else to go

| Item | Who must answer |
|---|---|
| Whether the agents of the first runs with the release that carries #2192 still lose their cache on their own waits. Counted is a model request more than 300 seconds after the same agent's previous one, not opened by a message of the orchestrator, whose `cache_read_input_tokens` is under half of what the previous request read and wrote together. A request counts against contract rule 25 only where the calls of the message before it ran longer than the rule's bound for them, that of a wait or that of any other call, from the end of that message to its last result; a stalled model request is not counted against the rule, and any other lost cache is named apart with its cause, one after long thinking among them, which no text of the plugin reaches. The figures it is held against were read on 2026-12-28 for #2192 over the agents of 2026-12-23 to 2026-12-28, where every lost cache of an agent's own wait was of that kind: 104 in 81 inspectors and 149 in 61 crafters that did not run on Sonnet. More than 0.25 for each inspector, or for each such crafter, sends the rule to the weighing of `skills/core/SKILL.md` *The rule a mechanism is kept against*, beginning with `experimental:` `cacheTtl: 1h` in that agent's definition, which costs less than the rule from there on. The wakes are read too: more than one call a minute while an agent waits sends the rule there too. The reading and its cost are posted on #2192. #2192 sent the question here | the repository owner |

## Riders waiting on a file another branch holds

| Target | Who must answer |
|---|---|
