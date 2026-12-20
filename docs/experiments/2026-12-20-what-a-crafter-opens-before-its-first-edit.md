# What fills a crafter's context before its first edit?

Read on 2026-12-20 for #2057, over the six crafters of the 0.64.0 run that
#2057 names and over Owlery's crafters on the measuring machine since
2026-12-11. The probe stands in
`2026-12-20-what-a-crafter-opens-before-its-first-edit/probe.py`.

## Question

Which reads fill a crafter's context before its first edit, and how much of
them is a plugin document opened whole of which the crafter's step needs a
part? #2057 reported a crafter's context at 150K to 235K tokens by the end of
its first quarter of turns. Reading the plugin's files says what a crafter is
sent to open. It does not say what a crafter opened, how large each result
was, or which copy of a skill it read. Only the crafters' transcripts hold
that.

## What it established

1. **A crafter of the 0.64.0 run starts at about 24K tokens of context and
   reaches 145,643 to 226,534 at its first edit, at its 26th to 43rd turn.**
   The median over the six crafters is 163,466 tokens at the first edit. The
   six crafters' cache-read tokens sum to 172,508,331, which is the 172.5M
   #2057 reports.
2. **Before their first edits, the six crafters' tool results held 1,961,040
   bytes, and over half of them were shell results.** Shell results held
   1,046,061 bytes (53.3 %). `skills/implement/SKILL.md` read whole held
   313,531 bytes over six reads, one for each crafter (16.0 %).
   `frame/design.md` read whole held 186,766 over six reads (9.5 %), and
   `frame/plan.md` read whole held 95,959 over five reads (4.9 %).
   `skills/verify/SKILL.md` held 78,810 over six reads, and each of them read
   a part of the file.
3. **Owlery's crafters show the same order.** The 71 crafters whose first
   stamps run from 2026-12-18 to 2026-12-20 held 20,275,130 bytes of tool
   results before their first edits. Shell results held 9,843,619 (48.6 %).
   `skills/implement/SKILL.md` read whole held 2,811,892 over 54 reads, one
   for each of 54 crafters (13.9 %). `frame/design.md` read whole held
   1,700,857 over 49 reads (8.4 %), and `frame/plan.md` read whole held
   539,441 over 33 reads (2.7 %). `skills/implement/fix-pass.md` read whole
   held 380,042 over 17 reads (1.9 %). The median context at the first edit
   is 155,168 tokens, the median turns 104, and the median cache-read
   19,414,449 tokens.
4. **`skills/implement/SKILL.md` is the one plugin document a crafter opens
   whole of which its step needs a part, at 14 % to 16 % of what its tool
   results held before its first edit.** The larger part is the crafter's
   own shell reads: in the 0.64.0 run they were ranges and whole files of
   the modules and tests each phase changed, which #2057's frame read by
   command (its design, G3). Which of those files a phase reads is the
   judgment a crafter is spawned for, so no rule of the plugin sends a
   crafter to them.
5. **No crafter read both copies of `skills/implement/SKILL.md` whole.** In
   the 0.64.0 run, three crafters read the installed copy whole and three
   read the tree's copy whole. One of them, #2050 phase 2, read the installed
   copy whole and 7,766 bytes of the tree's copy. #2057 reported twelve whole
   reads over the six crafters, and this reading shows six. Each `skills/`
   file Owlery's 71 crafters read before their first edits was the
   installed copy. #2057's frame also found, by probes its framer ran over
   the same session (its design, G5 and G6), that `skills/implement/fix-pass.md`
   was read whole at each fix pass, that a crafter read a frame file again
   in slices through the shell after its first whole read, and that no
   framer and no inspector read `skills/implement/SKILL.md` through `Read`.
6. **A crafter in this repository reads the installed copy of each plugin
   file as its rules, and the tree's copy only as the text its phase
   changes.** This answers #2057's *Asked* item 3. `skills/agent-contract/SKILL.md`
   rule 11 already says that each `skills/` path a definition names stands
   in the plugin the harness loaded the contract from, which is the
   installed plugin, in this repository as in any other. Point 5 shows no
   doubled read to remove, so no text changes for it.
7. **The growth of the preloads gets no new mechanism.** This answers
   #2057's *Asked* item 4. The release pull request's table already shows
   each agent's preload bytes and each document's bytes against the last
   tag and an older one, and the orchestrator weighs each row that grew in
   the pull request's body (`docs/releasing/release-checklist.md` *The
   release pull request*). This probe adds what a crafter opened, by file. A
   check that refuses a file past a size cannot tell which step a new rule
   belongs to, refuses a correct rule at the pull request, and keeps a count
   beside the tree, which `skills/core/SKILL.md` *The rule a mechanism is
   kept against* does not allow.

## Method

The probe reads transcripts and writes nothing, so nothing is restored after
a run. In the commands below, `<transcripts>` is the directory under which
Claude Code keeps this repository's session transcripts on the measuring
machine, and `<session>` is `bc2f2f24-0a26-470f-9fdd-2f981631c776`, the
session #2057 names. `<Owlery's transcripts>` is the same directory for
Owlery's clone. `<Owlery's sessions>` is a file that lists each directory
under `<Owlery's transcripts>` that holds `subagents/`, one a line, and
`<the 71>` a file that lists the 71 transcripts of point 3, one a line.

```
python3 docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit/probe.py <transcripts>/<session>
xargs python3 docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit/probe.py --since 2026-12-11 < <Owlery's sessions>
xargs python3 docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit/probe.py < <the 71>
```

- **Which transcripts.** A crafter's transcript is a file under a session's
  `subagents/` whose `.meta.json` names the agent type `crafter`, with or
  without a plugin's prefix. The 71 are the crafter transcripts of Owlery
  whose first stamps fall from 2026-12-11 to 2026-12-20T10:41Z, which were
  all of them when #2057's framer read them. The next crafter started at
  2026-12-20T14:47Z.
- **Turns and tokens.** A turn is one assistant message, its entries joined
  by the message id. A turn's context is its input, cache-read and
  cache-write tokens, as #2057 counts them.
- **The first edit and the first hand-back.** The first edit is the first
  call of `Edit`, `Write`, `MultiEdit` or `NotebookEdit`, wherever it writes.
  The first hand-back is the first call of `SubagentHandback`. A crafter
  resumed for a fix pass after it goes on in the same transcript, so the
  probe prints its turns and cache-read tokens both to the first hand-back
  and over the transcript.
- **Bytes.** A result counts before the first edit where the turn that made
  its call comes before the turn of the first edit. Its size is the UTF-8
  bytes of its text as the transcript holds it. A `Read` with neither
  `offset` nor `limit` read the file whole.
- **Which copy.** A path under the plugin cache is the installed copy of the
  version the path names. A path under a directory the transcript names as
  a tree it worked in, its `cwd`, the directory above the records root or a
  `git -C` directory, is the tree's copy. A path under a plugin directory
  that a preload names outside the cache is that directory's copy, named by
  its path from the directory, unless such a tree holds it at the same depth
  or deeper. A preload of a skill under `.claude/skills/`, the project's or
  the user's, names no plugin directory. Every other path is outside the
  tree.

## Results

**The 0.64.0 run.** The probe read the six crafters and passed over the
session's 27 other subagent transcripts. Exit 0.

| Crafter | Turns to the first hand-back | Turns | First edit at turn | Context at turn 1 | Context at the first edit | Largest context | Cache-read |
|---|---|---|---|---|---|---|---|
| #2042 phase 1 | 155 | 180 | 43 | 24,281 | 226,534 | 365,776 | 38,386,983 |
| #2049 phase 1 | 120 | 138 | 26 | 24,046 | 152,593 | 359,151 | 30,056,808 |
| #2050 phase 1 | 104 | 104 | 28 | 24,275 | 162,692 | 273,463 | 19,761,830 |
| #2050 phase 2 | 88 | 106 | 29 | 24,303 | 145,643 | 251,640 | 17,243,349 |
| #2053 phase 1 | 137 | 137 | 36 | 24,352 | 164,240 | 302,564 | 28,118,078 |
| #2053 phase 2 | 100 | 192 | 32 | 24,291 | 174,036 | 366,880 | 38,941,283 |

A compaction fell after turn 131 of #2042 phase 1, before its first
hand-back, and after turn 135 of #2053 phase 2, after it. The crafter of
#2049 phase 1 held 24,613,398 cache-read tokens and a largest context of
304,317 to its first hand-back.

**Owlery's 71 crafters.** Exit 0. The shares of point 3 are the probe's
summed table.

**Owlery since 2026-12-11, at the time of this reading.** The probe read 80
crafters and left out 313 whose first stamps fall earlier. Exit 0. The nine
crafters beyond the 71 started after #2057's framer read Owlery's
transcripts.

**Against #2057's frame.** The turns, the turn of the first edit, the
contexts and the cache-read tokens of the six crafters are the figures of
#2057's design, G1, and the medians of the 71 are those of its G4. The bytes
differ: the frame's probes counted characters, and a result in blocks by its
JSON text. A probe of this work counted both over the 49 whole reads of
`frame/design.md` among the 71: 1,588,744 characters, the frame's figure,
and 1,700,857 bytes, this probe's. The two counts agree where a result is
ASCII, as each whole read of `skills/implement/SKILL.md` was: 2,811,892 in
both.

## What it did not establish

- **The reading under the cut.** #2057 changes which parts of
  `skills/implement/SKILL.md` a crafter opens at each step. The reading of a
  crafter under that change stands in the pull request that closes #2057,
  not here.
- **A baseline.** One run of six crafters and three days of Owlery's crafters
  show where the weight went. They do not give a figure a later run must
  meet.
- **What the shell read.** The probe sums shell results by tool and not by
  the file a command printed, so a file read through `sed` or `cat` counts
  under the shell.
- **Tokens by file.** The probe counts bytes of tool results. How many
  tokens each file's bytes became is not read.
- **Owlery's week after 0.58.0.** The measuring machine holds no crafter
  transcript of Owlery whose first stamp falls from 2026-12-11 to
  2026-12-17.
