### Changed

- **The orchestrator's two procedure files are cut by the step that opens each part, so the file a session opens before its first edit holds half the bytes it held (#2032).** The core sends every session that receives a request to change code to `skills/implement/orchestration.md` before its first edit, so every ticket paid for that file, and it had grown to 15,195 words. Five parts that one step, one condition or one answer alone needs now stand in a file each: the reading of the frame at the spawn (`skills/implement/frame-reading.md`), the route under `agentic` (`skills/implement/agentic-route.md`), a decision made after the frame is committed (`skills/implement/decisions-after-the-frame.md`), the runs on the real path with the drain of the rows (`skills/implement/before-the-preflight.md`), and a correction the person gives during a run (`skills/implement/kept-corrections.md`). The same reading of `skills/code-review/orchestration.md` moved two parts: a merge of the base into the branch (`skills/code-review/merge-of-the-base.md`) and the pull request body's first part (`skills/code-review/pr-first-part.md`). The text each step works from names the file it opens and the condition that opens it. Each citation of a moved part names its new home, and so do the refusals `agentic pr-merge` and the chain check give on a merge of the base. A sentence that stated again a rule of the file it cites is cut down to the citation. The hook's edge case that the hook's docstring states is gone from the routing, and so is the crafter's cost figure that `docs/running/the-agent-set.md` *What a spawn costs* states. No rule changes what a party does.

  Each file's words and bytes, as `wc -w -c` prints them at `111cd3fa6`, the commit the frame read, and at `9bf458c3a`, the last commit that changed one of them:

  | File | Words, bytes at `111cd3fa6` | Words, bytes at `9bf458c3a` |
  |---|---|---|
  | `skills/implement/orchestration.md` | 15,195, 88,986 | 7,473, 44,883 |
  | `skills/code-review/orchestration.md` | 8,903, 54,024 | 6,535, 39,486 |
  | `skills/implement/agentic-route.md` | absent | 2,628, 15,631 |
  | `skills/implement/frame-reading.md` | absent | 1,082, 6,456 |
  | `skills/implement/decisions-after-the-frame.md` | absent | 2,594, 15,077 |
  | `skills/implement/before-the-preflight.md` | absent | 1,074, 6,401 |
  | `skills/implement/kept-corrections.md` | absent | 988, 5,575 |
  | `skills/code-review/merge-of-the-base.md` | absent | 1,614, 9,704 |
  | `skills/code-review/pr-first-part.md` | absent | 1,134, 7,314 |

  The bytes a ticket opens among those files:

  | What the ticket opens | Bytes at `111cd3fa6` | Bytes at `9bf458c3a` |
  |---|---|---|
  | Before its first edit, where the answer to the routing question is not `agentic`: `skills/implement/orchestration.md` | 88,986 | 44,883 |
  | Before its first edit, where the answer is `agentic`: that file and `skills/implement/agentic-route.md` | 88,986 | 60,514 |
  | Over a ticket that runs every step: each file of the first table | 143,010 | 150,527 |

  A ticket that runs every step opens 7,517 bytes more than before, because each new file carries a title and an opening of its own. A ticket pays those bytes only at the steps it reaches, and each part read at a late step is held through fewer of the run's calls.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-19 | `skills/implement/orchestration.md` holds what every ticket needs before its first edit and at each reply. The reading of the frame at the spawn, the route under `agentic`, a decision made after the frame is committed, the runs on the real path with the drain of the rows, and a correction the person gives each stand in a file of their own, opened at the step that names it | every ticket paid for the bytes of later steps and of single conditions before its first edit | #2032 |
| 2026-12-19 | A merge of the base into the branch and the pull request body's first part leave `skills/code-review/orchestration.md` for a file each, opened before the merge and once the inspection reads `cleared` | each is read at one step of the run, and only where the run reaches that step | #2032 |
| 2026-12-19 | A sentence of `skills/implement/orchestration.md` that stated again a rule of the file it cites is cut down to the citation | the issue's third *Asked* item: a restated rule is a second statement a later change has to keep in step | #2032 |
