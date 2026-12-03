# code-review, the lines the run prints for the `File length` key

The proofer opens this file at step 7 of `agents/proofer.md` *Order of
work*, where the run of the pull request's check prints a line for the
`File length` key of `agentory/config.json`, or where the diff the round
reviews changes that key, and not otherwise.
`templates/setup/config.md` *File length* says what the key holds.

**A file the change grew past the guide is read for its subjects.** For
each notice of `skills/code-review/scripts/chain_check.py` that names a
file the change grew past the `File length` key's `guide`, the round reads
the file at the target and judges whether it holds one subject or more.
Where it holds one, the round writes one line of prose under
`## Confirmations`, outside every block, that opens with `One subject:`,
then the file's path in backticks as the notice names it, then why in one
sentence, as `templates/records/sdd-round.md` shows. Where it holds more
than one, the round writes a `should` finding to split the file, which
quotes the notice and names the subjects and where the cut falls. A
verifying round weighs such a notice only for a file its fix range
changed. Those lines and quotes are the record `skills/core/SKILL.md` *The
rule a mechanism is kept against* weighs the notice by, counted with
`git grep -F`.

**A refusal of the `File length` key is a `must` finding, and an exception
nobody decided is a finding.** A refusal the check prints at a file past
the key's `limit` that its `exceptions` do not name is a `must` finding
located at that file, and one it prints at `agentory/config.json` for a
key that will not read is a `must` finding located there. Each is never a
refusal the round leaves standing unnamed. An entry the diff adds to the
key's `exceptions` is a finding unless a *Scope* item, a `chosen` row or
an answered row of `frame/questions.md` names it, since the reason an
entry holds is a person's to give. A notice the check prints at
`agentory/config.json` for the key is a finding where the diff wrote the
member, the glob or the entry it names, and no finding otherwise.
