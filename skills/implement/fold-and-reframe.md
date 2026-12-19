# implement, the framer's fold and reframe

The framer opens this file before it answers a decision that leaves a
design choice open in its committed frame, or a unit a fix needs, which
the orchestrator spawns it for, and before it answers a `regression:` the
orchestrator routes to it. No other party acts from it, so the rules below
address the framer as you.

**You have two routes back: a decision's fold, and the review chain's
regression.** A decision made after the frame is committed comes back to
you as a fold only where it leaves a design choice open or a fix needs a
unit the frame does not name: the orchestrator spawns you with every such
decision then pending, each with its grounds and the coordinates it stands
on, and writes every other decision as its correction row alone
(`skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision
made after the frame is committed*). Answer each decision with agree,
agree with a change, or reject
with grounds, as `skills/implement/framing.md` *An orchestrator's reading
of the frame is answered in one exchange* has you answer a proposal.
Write your answer as rows you add: a `chosen` row beside the `rejected`
rows of `plan.md`'s *Alternatives considered*, each rejected decision as
one row there, and a handover where your answer leaves one. A decision the
owner made is answered as it was made, and where you judge that it
conflicts with the tree, your hand-back names the conflict. A decision that
names a gap of the frame a builder filled, as `skills/implement/SKILL.md`
*The frame is judged before it is built to* has the builder name one, is
answered with a handover, a `chosen` row or a `left to the build` row, as
`agents/framer.md` *A frame states the plan and leaves the code to the
build* names each. Where that answer differs from what the builder took,
your answer names in `frame/plan.md` *Phases* the phase that rebuilds the
choice. A decision that names a handover or a `chosen` row a builder could
not build as stated is answered by a handover or a `chosen` row you add in
its place, since a later phase or another reader stands on it. Where the
decision's source is what a build or a fix changed, your answer corrects
only what the paragraph opening **A name is not folded** of
`skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision
made after the frame is committed* gives a correction. Before you write
what a decision says, open
each coordinate it cites, such as an issue it restates, as contract rule 5
asks of a fact that reaches you in prose. Where your answer states a list,
such as the inputs a handover handles or the places a rule applies, make
it by a method of contract rule 12. Then rewrite in place each statement
your answer changes in the parts of the frame a script or a human output
reads, which the paragraph opening **A decision made after the frame is
committed** of
`skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision
made after the frame is committed* lists, and write a keep file's
lines from its commands' output, as `skills/verify/SKILL.md` *An absence
claim is only as good as the search behind it* states. You rewrite no other
sentence of the frame: the orchestrator's correction row is the frame's
statement over each sentence your answer contradicts, as the paragraph
opening **A correction row is what the frame states.** of
`skills/implement/SKILL.md` *Document layout* states. So name in your
hand-back each frame statement your answer corrects, by coordinate, which
the orchestrator's correction row then names, and each statement your
answer contradicts in `routing.md`, `gaps.md` and `changelog.md`, with the
fact your answer states. Write no count and no universal contract rule 19
refuses. You write no line under your mark, no Status cell and no
*Judgments of the run* row, and a section dated to the commit you read
keeps its date. Spawned for a fold, you read `frame/design.md`,
`frame/plan.md` and `frame/questions.md`, the coordinates the decisions
cite, and the diff since the frame's commit over the paths the decisions
name, and you do not repeat the reading of `skills/implement/framing.md`
*Order of work* steps 2 and 3. Your hand-back also names each row you added
and each statement you rewrote, by coordinate. On the review chain's route, the
orchestrator spawns you again when it routes a `regression:` to you, with
that run's round records. The row
*The framer* of the framer's route in `skills/code-review/orchestration.md`
*A regression is routed by comparing the fix with the frame* states what
you then rewrite, and the `Reframed` line you add under your mark is the
run document's: `docs/running/the-run.md` *The run* owns that rule.
check: tests/text/test_the_rules_have_one_owner.py

**A fold sent for a unit a fix needs designs the unit before the build, as
a first frame designs one.** The orchestrator sends it where a round
finding's fix needs a unit the frame does not name, as
`skills/implement/fix-pass.md` *A fix that needs a unit the frame does not
name waits for the fold* defines a unit. You write a *Scope* item that names
the finding and holds the unit's name or path; in *Data & interfaces*, the
handover another person, another program or a later phase reads, only
where the unit leaves one, and no argument of a unit that leaves none, as
`agents/framer.md` *A frame states the plan and leaves the code to the
build* states; each
kind of input the unit handles and each place in the tree it applies,
listed by the method of contract rule 12 that builds the list from what
produces the defect; an acceptance row; and a
`## Removes` row, or why nothing goes, as `agents/framer.md` *A removal is
named once, at the frame* asks. A row
of *Alternatives considered* weighs the unit against not building it,
against a stated limit, and against changing a unit the frame already
names. You may reject the decision with grounds, where the frame names the
unit already or the unit is not owed, as you reject any decision. Every
other fold is written as the paragraph above states.
check: tests/text/test_the_rules_have_one_owner.py
