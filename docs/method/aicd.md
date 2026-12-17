# How this plugin holds AICD

AICD is defined by the specification, `spec/iadd.md` of
[`MichaelYcJo/iadd-workflows`](https://github.com/MichaelYcJo/iadd-workflows).
This document is this plugin's account of how it holds AICD: the principles it
stands on and the source of each, the names of its three layers and of its
parts, and the document that owns the form of each record. The plugin takes
from the specification what serves it, and the specification binds nothing
here. This document governs nothing itself. Each principle names the file that
states it, and that file is the rule.

## What AICD is

AICD is AI-Certified Development. Its line is *Every change is built by one AI
and certified by another before you merge it.* Its tagline is *Zero
Self-Approval: no AI approves its own work*.

A person hands a session one issue. Before the first edit, the session
that runs the work, the orchestrator, asks the person how the work is
routed and everything else only a person can answer, in one batch, and
writes the routing answer into the work item's `routing.md`. Which agents
a work item needs is decided by that answer
(`skills/implement/routing-question.md`), and the orchestrator does what no
agent is spawned for. Where a work item needs them all, a separate agent
takes each part of the work. The framer draws what the work is and how it
is phased. The crafter builds each phase against that frame. The proofer
reviews the diff in rounds, and the crafter fixes what a round finds. In a
migration, the tracer establishes what the original code does. The
orchestrator takes the one broad run of the whole tree. Last, the inspector
reads every party's record against the issue and the tree at one commit
and writes its verdict. The run ends at a pull request whose records carry
that verdict, unless the person asked for the branch back, and the person
merges it, unless they delegated at the outset the merge into a release
branch. The orchestrator then makes that merge, only once the pull
request's checks passed and its inspection is cleared. The merge into the
default branch is a release and stays the person's.

## The principles

- AICD claims only the work run through the AICD process, and a cleared
  inspection says that the work went through it. A session doing other work
  is not bound by the process (`skills/core/SKILL.md`, its opening
  paragraph). The plugin may offer a route outside AICD, and shows where it
  was taken.
  - **The person sees the route.** The answer `direct` names, in its
    description, every party and record that does not run
    (`skills/implement/routing-question.md` *Question 1, the mode*). Under
    the answer `agentic`, the orchestrator that takes it writes its
    grounds into the commit
    (`skills/implement/orchestration.md` *Under agentic*).
  - **The commit and the pull request show it.** Where the root is shared,
    each commit of such a route carries `AICD-Routing: no work item`, and
    the pull request's check prints those commits
    (`docs/checks/the-routing-check.md` *At the pull request*).
  - **An inspection stands only on a work item**, and so does the mark
    drawn from it (`docs/forms/the-inspection.md` *The inspection*).
- No party approves its own work: the party that draws the frame does not
  build to it, and each agent reaches its result on its own target without
  leaning on another's (`skills/core/SKILL.md` *Each agent judges its own
  target, independently of the others*, and
  `docs/running/the-agent-set.md` *The party that draws a contract is not
  the party that executes it*).
- An agent judges where the question is what something means, and a
  script answers what it can answer exactly, such as the suite, the lint
  and the merge check (`skills/core/SKILL.md` *Judgment is spent where
  meaning is the question, and a script answers the rest*).
- A judgment stands on a source document and is written into the work
  item's records with its grounds and that document (`skills/core/SKILL.md`
  *A judgment stands on a source document, and is written down with both*).
- The inspection is bound to one commit: its verdict names the commit it
  read, and it lapses once a commit of the branch's own that touches a file
other than the closing records follows that commit (`docs/forms/the-inspection.md` *The
  three states*).
- What the work needs from a person is asked once, together, before the
  first edit, because asking a person costs more than any other step
  (`skills/core/SKILL.md` *Asking a person is the most expensive step*).
- Some links of the chain no party may skip on its own judgment, and a
  mechanism holds each of them. No review without a build, and no pull
  request without a cleared inspection, are among them (the table of
  `skills/core/SKILL.md` *Judgment is not licence to skip a party*).
- A mechanism, such as a gate, a check or a rule, is kept only while what
  it has caught is worth more than its cost, and each fact is stated in one
  place that the others link to (`skills/core/SKILL.md` *The rule a
  mechanism is kept against*).
- Each party pays for every byte of each file it opens, so a document holds
  what one kind of reader needs at one step (`skills/core/SKILL.md` *A
  document is cut by who opens it and at which step, so a party opens only
  what its step needs*).

## The names

**AICD is the method, and a product only expresses it.** No AICD name is
chosen to pair with a product, and no product takes the method's name. The
names fall into three layers, the method, the product and the place, and
the first three rows give one name of each with its one sentence.

| Name | Its one sentence |
|---|---|
| AICD | the method the specification defines, whose former name is IADD; *the AICD process* is what a product does with one issue, from the routing question to the final inspector's verdict |
| `agentic` | this plugin, one product that expresses AICD: its `name`, the prefix `agentic:` of every agent and skill, the command line `agentic` and the variables `AGENTIC_*`; its marketplace is `agenticseal` and its repository `MichaelYcJo/AgenticSeal` |
| `agentory/` | the place: the records root, visible beside `docs/`, and under the common git directory in local mode; where it stands in each mode is the opening paragraph of `skills/core/SKILL.md`. It is formed like *directory* and *repository*, the place where an agent's work is kept |
| the thread | one work item: one issue, one branch and one pull request, with one directory that holds its records until the settle after its release |
| `agentory/threads/<id>/` | a thread's directory, with `frame/` for the design before the build, `trail/` for what passed between the parties, and the other records at its top, each placed by what it is and never by which agent wrote it |
| framer, crafter, proofer, inspector, tracer | the agents, each named for its part of one order, which `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each* states |
| the inspection | the inspector's verdict on the work at one commit, and its record `inspection.md`; the stamp and the inspection mark are drawings of it |
| cleared, lapsed, not cleared | the three states of a work item's inspection, which `docs/forms/the-inspection.md` *The three states* defines |
| the settle | the step after a release that reads the released work items' rule changes against the policy root and the code, writes each section that does not state the latest decision, decides every open row of their records, and removes their directories (`skills/settle/SKILL.md`) |
| `AICD-Routing:` | the trailer of a session's commit where the root is shared, naming its work item or reading `no work item` (`skills/commit-pr-convention/SKILL.md`); the readers take `IADD-Routing` as well |
| the `aicd` block | a fenced block whose info string is `aicd`, or `iadd`, the spelling of the method's former name, the form of every block a script reads fields in; a record form of this plugin, whose form `docs/forms/the-round-record.md` *The round record* owns |
| the answer `agentic` | the routing question's first answer, which leaves each item's route to the orchestrator (`skills/implement/routing-question.md`); it shares the product's word, so a sentence that names both says *the answer `agentic`* for the route and *the plugin `agentic`* or *the command `agentic`* for the product |

A directory and an agent say what each is to whoever meets it first, so
neither is named for a metaphor. Every shipped artifact is written in
English, because the plugin is for others and every token is paid for.
The language a repository's own records and pull requests are written in
is that repository's answer, which `docs/layout/one-root-by-lifetime.md`
*What the repository decides for itself, and how it is read* states.

The Korean documents name the inspector 검수자, and 최종 검수자 where a
text introduces it as the final inspector. They name the inspection 검수,
and its three states 합격, 효력을 잃음 and 합격 아님. A Korean document
writes the Korean name with the English identifier in parentheses at its
first use, as `검수자(inspector)`. The agent type, the file names, the
verdict words of a `Verdict:` line and every word a script prints stay
English.

## The record forms

Each record of a work item has one document that owns its form.
`docs/layout/the-record-layout.md` *agentory/threads/<work-item-id>/* lists
every file of a work item's directory and the question each answers.

| Record | The document that owns its form |
|---|---|
| `trail/rounds/round-N.md` | `docs/forms/the-round-record.md` *The round record* |
| `inspection.md` | `docs/forms/the-inspection.md` *The inspection* |
| each other file of a work item's directory | `docs/layout/the-record-layout.md` *agentory/threads/<work-item-id>/* |
