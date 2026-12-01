# Design: a new subject lives in a module of its own, and a file stays near the size its repository names (#1727)

## Grounding

The tree as read at `bb8f64cc`. The sibling work item of #1721 and #1724 was read on its branch at `0338f818`, and #1726's branch at `956aa307`, both on 2026-12-01.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The first value: efficient development through the IADD process*, the paragraph opening **Judgment is spent where meaning is the question** | Whether a file holds one subject or two is meaning, so the proofer judges it and the script only counts lines (*Scope* items 3 and 9). A script reads what a real parser returns, which decides D1 and D3 of `frame/plan.md` *Alternatives considered* |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | The check names what it did not read and decides nothing on it (A10). The `grew:` line is a claim about one run's commit, and nothing keeps it in step with the tree (H4). `## Removes` says why no mechanism goes in return |
| `docs/layout/one-root-by-lifetime.md` *What the repository decides for itself, and how it is read*, the paragraph opening **The file is read by the standard library's JSON parser** | It says each value is a string. The `File length` key holds an object, so `## Rule changes` changes the paragraph in both editions (D1) |
| `docs/checks/the-pull-request-check.md` *What the check reads at the pull request* | It lists what `chain_check.py` reads and says a draft prints what a ready pull request fails on. The new arm joins that list and takes that behaviour (*Scope* item 3, `## Rule changes`) |
| `docs/running/what-a-script-gates.md` *Which gate a script holds* and *The checks* | Each git command a script starts goes through `lib/gitcmd.py`, which bounds how the reading is built. The table's rows for `chain_check.py` and for `agentic gate` change (`## Rule changes`) |
| `docs/running/the-broad-gate.md` *What the gate runs* | The gate's arms are the repository's command, `chain_check.py --inspecting` and the mode check. The limit reaches the gate through the second, so the gate gains no arm (D5) |
| `CONTRIBUTING.md` *What a change to a gate must carry* | The pull request states the failure direction, the prompt budget, what the gate reads and what goes in return. `frame/plan.md` *Operational impact* holds the first three for `pr.md`, and `## Removes` the fourth |
| `skills/code-review/SKILL.md` *Two stages, in order*, the paragraphs opening **A promise is read four ways** and **A handover and a fixed decision are held word for word**, and *The record*, the bullet on `kind:` | A *Scope* item is a promise and a `chosen` row is held word for word, so a placement written as either is already read by a round, and its finding's `kind:` is already given. The work therefore leaves this file as it stands (D8). Read at `bb8f64cc` and at `0338f818`; the three sentences read the same at both |
| `docs/forms/the-round-record.md` *The round record*, the paragraph opening **Each round answers to the next by reference** | What matched with no earlier finding to name is prose under `## Confirmations` and holds no block. The proofer's line for a file that still holds one subject is such prose (H5, D7) |

Facts the plan stands on:

- G1, read: `templates/setup/config.md` *The fold's values* gives `Document token ceiling` as a positive whole number written as a string, with an absent key meaning that no length is checked. `skills/settle/scripts/fold_check.py` reads it through `lib/config.py`, prints one line where the key is not declared, exits 2 on a value that will not parse, and reports a document past the ceiling without failing. The precedent holds for a number a repository sets and for a report in place of a refusal. It does not hold a list.
- G2, read: `lib/config.py` opens `config.json` in one place and parses each JSON object into pairs in file order, an object inside a value among them, so a member written twice inside a value can be seen. Its reader of one key refuses a value that is not a string for that key alone and reads each other key. A build of the plugin from before this work therefore reads a `config.json` that holds `File length` as it reads one without it, since no reader of that build asks for the key.
- G3, read: `skills/implement/scripts/agentic.py` writes `config.json` back through the standard library's serializer and turns each parsed object inside a value back into an object, so `agentic mode` keeps an object-valued key.
- G4, read: `skills/code-review/scripts/chain_check.py` returns before its record arms where the pull request declares no work item, after it has judged the commit trailers. An arm that runs on a pull request a person opens runs before that return.
- G5, read: the same file computes the merge base of HEAD and `--baseline`, prints each notice as a notice annotation and each refusal as an error at a ready pull request and as a notice at a draft, and judges as at a ready pull request under `--inspecting`.
- G6, read: `skills/verify/scripts/broad_gate.py` keeps the chain arm's output in a file and prints the arm's exit code on a passing run, so a notice that `chain_check.py` prints does not reach the gate's report unless the gate prints it itself.
- G7, read: `skills/code-review/scripts/pr_body.py` copies every line of each run block of `trail/gate.md`, from the block's opener to its closer, through `lib/fields.py`. A line the run block gains reaches the pull request body with no change to that file.
- G8, read: `lib/fields.py` refuses a line of a block whose key the block's kind does not hold, and a second line of one key. A build of that file from before this work refuses a `grew:` line in a run block.
- G9, read: `templates/setup/hygiene.yml` checks out with full history, clones the plugin whole at the release its version line names, and runs `chain_check.py --baseline origin/<base>`. A module added under `lib/` is there for that run. The file is written only where none stands, so a step added to it does not reach a repository that already installed it, and a change inside `chain_check.py` reaches such a repository when its version line moves.
- G10, executed: `git diff-tree -r --name-only --no-renames $(git hash-object -t tree /dev/null) HEAD -- ':(glob)tests/*.py'` at `bb8f64cc` printed the files directly under `tests/` and none below it, and the same command with `':(glob)lib/**'` printed the files under `lib/`. `git ls-tree -r --name-only HEAD -- ':(glob)lib/**'` ended with `pathspec magic not supported by this command: 'glob'`. So git reads a glob against a commit's tree through `diff-tree`, and `*` there does not cross a `/`.
- G11, executed: `python3 -c "import fnmatch; print(fnmatch.fnmatchcase('src/a/b.py','src/*.py'))"` printed `True`, so the standard library's `fnmatch` lets `*` cross a `/`. `lib/launch.py` holds the interpreter floor at 3.12 (read), below the version whose `glob.translate` and `PurePath.full_match` read `**`.
- G12, read: `lib/gitcmd.py` holds the oldest git the scripts support at 2.30. The `glob` pathspec magic is older than that.
- G13, read: `agents/proofer.md` *Order of work* step 7 has the proofer run `chain_check.py --baseline <base> --root <the branch worktree> --worktree` and weigh each notice that run prints. The guide's notice reaches the proofer by that run.
- G14, executed: `git -C <the sibling's worktree> diff --stat 2c37fcda..0338f818 -- agents/` printed nothing, and the same command without the path printed `lib/fields.py`, `skills/code-review/scripts/chain_check.py`, `templates/records/sdd-round.md`, `tests/lib/test_fields.py` and `tests/skills/test_chain_check.py` among its files. `git diff --name-only 2c37fcda..956aa307` in #1726's worktree printed `skills/implement/scripts/range_read.py` and `tests/skills/test_range_read.py` outside its records.
- G15, read at `0338f818` and at `bb8f64cc`: `skills/implement/fix-pass.md` *A fix that needs a unit the frame does not name waits for the fold*. A finding to split a file asks for a new module, so its fix goes to the framer's fold by that rule, and this work adds no rule for it.

## Scope

In scope:

1. A repository states its file lengths in one key of `agentory/config.json`, `File length`, in the grammar H1 gives. The key's grammar and the reading of H2 are one new subject, and it lives in a module of its own, `lib/file_length.py`. `lib/config.py` stays the one place the file is opened and gains no grammar of this key.
2. `lib/file_length.py` gives the reading H2 states: the files counted, each one's count, the files past the limit that no exception lists, the files the change grew past the guide, and what it names as not read.
3. The pull request check runs that reading on every pull request, whether or not the pull request declares a work item, and prints the lines H3 states (A1, A2, A4, A7 to A12, A14), wherever the check runs its arms (A13). `skills/code-review/scripts/chain_check.py` gains the call and the printing and no other part of the subject (D5).
4. `agentic gate` refuses a file past the limit through its chain arm, in the preflight and in the broad run, and gains no arm (A3). It prints each file the change grew past the guide in its passing report, in its failing report and in both forms of the preflight's output, and `agentic gate --record` writes them into the run block as H4 states (A5).
5. `lib/fields.py` reads the `grew:` line of a run block (H4), and `agentic pr-body` copies it into the pull request body with the block (A6).
6. `templates/setup/config.md` gains the section *File length*, the key's one home: H1, what each state of the key does, what the check names and refuses, that the plugin sets no number and reads no language, that an entry of `exceptions` is a person's to write, and the note of `frame/plan.md` *Operational impact* on the workflow's version line. The file's opening statements that each value is a JSON string, and that a value that is not a string is refused, are rewritten to except this key. `skills/config/SKILL.md` shows the key in its table and routes a change to it as it routes a fold key.
7. `agents/framer.md` states where a new subject lives (A16).
8. `agents/proofer.md` reads a placement the frame states as a promise or a fixed decision (A17).
9. `agents/proofer.md` has the proofer weigh each notice of H3 and each refusal of H3, and read each entry a diff adds to `exceptions` (A18, A19). `templates/records/sdd-round.md` shows the line H5 states.
10. Each docstring, comment and document outside the policy root that states what this work changes is rewritten in the commit that changes it, as contract rule 19 asks: the module docstrings of `chain_check.py`, `broad_gate.py`, `lib/fields.py` and `lib/config.py`, and the header comments of `templates/setup/hygiene.yml` and `.github/workflows/hygiene.yml` among them. The policy root takes the operations of `## Rule changes` at the settle.

Out of scope:

- This repository's own `agentory/config.json` takes no `File length` key, and none of its files is split. The issue says taking the counts here is a split of its own.
- The plugin sets no count, no path and no default, and first setup asks nothing about the key. The issue says the numbers are the repository's.
- No `agentic` subcommand prints the reading (D9), and the key holds no member that excludes paths (D3).
- No script reads whether the proofer judged a file the check named (D7).
- The check's exit 2 on a base it cannot diff stays as it stands, so the check judges no limit there (A13, D15).
- `skills/code-review/SKILL.md` and the files beside it stay as they stand (D8), and so do `agents/crafter.md` and `agents/inspector.md`. A subject the frame did not foresee is caught by the guide's notice at review, and a builder's rule for it is not asked for by the issue.
- `templates/records/sdd-design.md` and `templates/records/sdd-plan.md` stay as they stand. The framer reads the placement rule in its definition, and a template sentence would state it a second time.
- `Document token ceiling` stays as it stands. It counts estimated tokens of policy documents at the settle and fails nothing (G1), which is another unit, another reader and another moment.
- No eval case is added under `evals/behaviour/`. A changed suite needs a new baseline (`evals/README.md`), and the orchestrator's run of phase 3 starts the proofer once without one.
- Under `Review | straight to the PR` no round runs, so nobody owes a judgment on a file the gate names. The names still stand in the pull request body.

## User scenarios & acceptance *(mandatory)*

In the rows below, "the check" is `skills/code-review/scripts/chain_check.py`, "counted" and "past" are H2's words, and "the base" is the ref the check or the gate is given.

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1. An unlisted file past the limit is refused at the pull request | Given a key with a `limit` and `paths`, and a counted file past the limit that `exceptions` does not name. When the check runs at a ready pull request, with a declared work item or with none. Then it prints a refusal at that file's path that names the file's count, the limit and the `exceptions` member of `File length`, and exits 1. At a draft it prints the same line and exits 0. The file is refused whether or not the pull request changed it | cases that drive the check over a repository built for them, one with a declaration and one with none, each seen red; the phase 1 run on the real path |
| A2. A listed file is not refused | Given the same file named in `exceptions` with a reason. When the check runs. Then it prints no refusal for it | a case, seen red by removing the entry |
| A3. The gate refuses through its chain arm | Given A1's tree. When `agentic gate --preflight --base <ref>` runs, or the broad run. Then the run fails, its failing form names the chain arm with A1's line, and it writes no `trail/gate.md` | a case that drives the gate; the phase 1 run on the real path |
| A4. A file the change grew past the guide is named | Given a key with a `guide` and `paths`. When the check runs. Then it prints a notice at the path of each counted file whose count is past the guide and greater than its count at the merge base of HEAD and the base, naming the count, the guide and the count at the merge base, and its exit code is what it would be without the notice. A file added on the branch past the guide is named. A file past the guide that the change shrank or left alone is not named, and neither is a grown file at or under the guide. A file named in `exceptions` is named like any other where it grew | cases for each of the named and unnamed kinds, the named ones seen red |
| A5. The gate names the same files, in its report and in its record | Given A4's tree. When the gate runs. Then its passing report, its failing report and both forms of the preflight's output hold one line per file A4 names, with the count and the guide, and `agentic gate --record <item>` writes the `grew:` line of H4 into the run block it appends. Where A4 names no file, the report holds no such line and the block holds no `grew:` line | cases that drive the gate; the phase 2 run on the real path |
| A6. The notice stands in the pull request body beside the rounds | Given a `trail/gate.md` whose newest run block holds a `grew:` line. When `agentic pr-body <item> --body <file>` runs. Then the body's copy of the broad run holds the line as written, and `agentic pr-body --check` and the check's body arm accept that body | a case that composes a body from such a record; the phase 2 run on the real path |
| A7. No paths, no check | Given no root, no `config.json` or no `File length` key. Then the check and the gate count nothing and print nothing about file lengths. Given a key with a `guide` or a `limit` and no `paths`, or an empty `paths`. Then nothing is counted and one notice at `agentory/config.json` says no path is named. Given a key with `paths` and neither count. Then nothing is counted and one notice says so | cases for each state |
| A8. A path outside the globs is never counted | Given `paths` of `src/**` and a file past the limit outside `src/`. Then no line names it, and it needs no entry in `exceptions`. A glob is read as H1 says: `tests/*.py` names the files directly under `tests/` and none below it | cases over a tree with files inside and outside, and at two depths |
| A9. A key that will not read is refused, and nothing is counted | Given a `File length` value that is not an object, a member of another JSON type than H1 gives, a `guide` greater than the `limit`, a member written twice at either level, a reason that is empty or blank, or a `config.json` that `lib/config.py` refuses. When the check runs at a ready pull request. Then it prints one refusal at `agentory/config.json` naming the key and what will not read, counts nothing, and exits 1. The gate fails through its chain arm | cases for each form, each seen red |
| A10. What the check does not read is named and decides nothing | Given a member of the key that H1 does not name, an entry of `paths` that matches no file of the tree read, or an entry of `exceptions` naming a path that is not a counted file past the limit. Then the check prints one notice for each at `agentory/config.json`, reads the rest of the key, and its exit code does not change | cases for each |
| A11. An older build | Given a build of the plugin from before this work and a `config.json` that holds the key. Then each command of that build reads the file's other keys as before (G2). Given a `trail/gate.md` holding a `grew:` line and such a build's check. Then that check refuses the line (G8), which `frame/plan.md` *Operational impact* names | the first by a case that reads another key beside an object-valued `File length` through `lib/config.py`; the second is stated and not held by a case, since the tree holds no older build |
| A12. Local mode | Given a root under the common git directory. Then the gate on that machine reads the key there. The check in CI finds no root in the tree and reads no key, as it reads nothing else declared there | a case over a local root |
| A13. No merge base | Given a base that shares no commit with HEAD. Then the reading of H2, given no merge base, names the grown files as not read, in one notice, and still judges the limit. The check does not reach the reading there: it stops before its arms with exit 2 and a line saying it cannot diff against the base, as it did before this work for every arm, so it prints no line of H3 and the pull request fails on that exit. This work leaves that exit as it stands (*Scope*, out of scope) | a case of the reading over two unrelated histories. The check's exit there is behaviour this work does not change, shown by the run `trail/phases/phase-1.md` records |
| A14. What is counted | A counted file is a regular file of the tree read. A symbolic link and a submodule entry are not counted. A file's count is the number of line feeds in it, plus one where the file is not empty and does not end with one, whatever the file holds | cases for an empty file, a last line with no line feed, a link and a binary file |
| A15. Interruption and concurrent runs | The reading writes nothing, so a run cut short leaves nothing and two runs at once do not meet. `trail/gate.md` is written as before this work: one block for one run, and none where the last block names the same run | the existing cases of `tests/skills/test_broad_gate.py` for the record, plus a case that a second run of the same tree appends no second `grew:` line |
| A16. The framer's definition places each new subject | `agents/framer.md` states: (a) what a subject is, as D10 of `frame/plan.md` gives it; (b) that a frame places each new subject in a module of its own and names that module's file in a *Scope* item, leaving the units inside it to the build; (c) that a frame which adds a unit to a class or a file of another subject says why in a `chosen` row of *Alternatives considered*, beside a `rejected` row for the module of its own; (d) that the size of a feature is no reason for a file to grow; and (e) in the table of what a frame states, a row for where each new subject lives | a case under `tests/text/` that reads `agents/framer.md` in the tree and holds each of the five facts, seen red with the rule's sentences removed |
| A17. The proofer's definition reads the placement | `agents/proofer.md` states that a round reads, for each *Scope* item that places a subject in a module of its own and each `chosen` row that places a unit in another subject's class or file, where the diff put that subject's logic; that logic of the subject added to another subject's class or file, where the frame placed it apart, is a finding; that a call from another file into the subject's module is wiring and no finding; and that the finding's `kind:` is the one `skills/code-review/SKILL.md` *The record* gives its ground | a case under `tests/text/` that reads `agents/proofer.md` in the tree, seen red; the orchestrator's run of phase 3 |
| A18. The proofer weighs the guide's notice | `agents/proofer.md` states that for each notice of H3 naming a grown file the proofer reads the file at the target and judges whether it holds one subject or more; that one subject is the line of H5; that more than one is a `should` finding to split the file, which quotes the notice and names the subjects and where the cut falls; and that a verifying round weighs a notice only for a file its fix range changed | a case under `tests/text/` that reads the file in the tree, seen red; the orchestrator's run of phase 3 |
| A19. The proofer reads the limit's refusal and a new exception | `agents/proofer.md` states that a refusal of H3 naming a file past the limit is a `must` finding and not a refusal the proofer leaves standing unnamed, and that an entry a diff adds to `exceptions` is a finding unless a *Scope* item, a `chosen` row or an answered row of `frame/questions.md` names it, since the reason is a person's to give | a case under `tests/text/` that reads the file in the tree, seen red |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The key `File length` of `agentory/config.json`. Its value is one JSON object with four members, each of which may be left out. `guide`: a JSON whole number of 1 or more. `limit`: a JSON whole number of 1 or more, and no smaller than `guide` where both stand. `paths`: a JSON array of strings, each a glob that git reads as a pathspec under its `glob` magic from the top of the repository, matched with case as written: `*` matches within one directory, a leading `**/` matches in every directory, and a trailing `/**` matches everything inside. `exceptions`: a JSON object whose member names are paths from the top of the repository, joined with `/`, each naming one file and no glob, and whose values are strings holding the reason, with one character or more that is not white space. A JSON number with a fraction, a boolean and a string are not whole numbers. A member of another name is not read | `lib/file_length.py`, its one reader; a person, who writes it by hand or through `/agentic:config`; phases 2 and 3 |
| H2 | The reading, for one tree, one key and one base. The tree read is HEAD. A file is counted where it is a regular file of that tree and one or more globs of `paths` match its path. Its count is A14's. It is past a number where its count is greater than that number. It is refused where it is past `limit` and `exceptions` does not name its path. It grew past the guide where it is past `guide` and its count is greater than the count of the file at the same path in the merge base of HEAD and the base, a path with no regular file there counting 0, with no rename followed. The reading also gives each thing A7, A9, A10 and A13 name. It writes nothing | `chain_check.py` for H3; `broad_gate.py` for its report and for H4; phases 2 and 3 |
| H3 | The check's lines. A refusal for each refused file, at that file's path, naming the count, the limit and the `exceptions` member of `File length`. A notice for each file that grew past the guide, at that file's path, naming the count, the guide and the count at the merge base. A refusal at `agentory/config.json` for a key that will not read (A9), and a notice there for each thing of A7 and A10. A refusal fails a ready pull request and prints at a draft, as every refusal of the check does, and a notice changes no exit code. The lines are printed on every pull request, declared or not, where the check runs its arms. Where it stops before them, as on a base it cannot diff (A13), it prints none of them | the proofer at step 7 of `agents/proofer.md` *Order of work*; the orchestrator at the preflight; a person reading the annotations of a pull request; phase 3's text |
| H4 | The `grew:` line of a run block of `trail/gate.md`. A run block holds at most one, after its `run:` line. Its value is `past <guide>: ` followed by one or more entries joined by `, `, each entry a backtick, the file's path, a backtick, a space and the file's count, in the order git lists the paths. `<guide>` and each count are whole numbers written in digits. An example value: ``past 800: `lib/a.py` 912, `tests/test b.py` 1040``. The line is absent where the run read no file that grew past the guide. A path that holds a backtick or a line break is left out of the line, and the gate's report names it as left out. The line states what the run at its `run:` commit read. No script decides on it, and an earlier block's line is history | `lib/fields.py`, through which `chain_check.py` reads the record and `pr_body.py` copies it; a person reading the pull request body |
| H5 | The proofer's line for a file that still holds one subject: one line of prose under `## Confirmations` of the round record, outside every block, that opens with `One subject:`, then the file's path in backticks as the notice names it, then why in one sentence. `templates/records/sdd-round.md` shows it | a person and the inspector reading the round record; the settle, counting the notice's catches with `git grep -F 'One subject:'` |

## Rule changes

- change
  file: docs/layout/one-root-by-lifetime.md
  section: What the repository decides for itself, and how it is read
  from: A key written twice, or one whose value is not a string, has no value, and every other key is read. Each value is a string in the grammar `templates/setup/config.md` gives its key, so a shell command carries a pipe as written.
  to: A key written twice has no value, and neither has a key whose value is not of the JSON type `templates/setup/config.md` gives it, and every other key is read. Each value is a string in the grammar that file gives its key, so a shell command carries a pipe as written. `File length` is the exception, and its value is an object: its exceptions are a list of paths, each with a reason in a person's words, and a list the parser returns is read exactly where a string cut at a separator is not.
- change
  file: docs/layout/one-root-by-lifetime.ko.md
  section: 저장소가 스스로 정하는 것, 그리고 그것을 읽는 방법
  from: 두 번 적힌 키와 값이 문자열이 아닌 키는 값이 없고, 나머지 키는 읽습니다. 값은 모두 `templates/setup/config.md` 가 그 키에 정한 문법의 문자열이므로, 셸 명령은 파이프를 적힌 그대로 담습니다.
  to: 두 번 적힌 키는 값이 없고, 값이 `templates/setup/config.md` 가 그 키에 정한 JSON 타입이 아닌 키도 값이 없으며, 나머지 키는 읽습니다. 값은 그 파일이 키에 정한 문법의 문자열이므로, 셸 명령은 파이프를 적힌 그대로 담습니다. `File length` 만은 예외로, 값이 객체입니다. 이 키의 예외 목록은 경로마다 사람이 쓴 이유가 붙는 목록이고, 파서가 돌려준 목록은 정확히 읽히지만 구분자로 자른 문자열은 그렇지 않습니다.
- change
  file: docs/checks/the-pull-request-check.md
  section: What the check reads at the pull request
  from: and, against a design's operations, the string constants of the test files under `tests/` and the rule documents, and nothing else of a round record.**
  to: and, against a design's operations, the string constants of the test files under `tests/` and the rule documents, and, on every pull request, `agentory/config.json`'s `File length` key with the line counts of the files its `paths` name, and nothing else of a round record.**
- add
  file: docs/checks/the-pull-request-check.md
  section: What the check reads at the pull request
  to: **On every pull request, declared or not, the check reads
    `agentory/config.json`'s `File length` key, refuses each file past the
    key's `limit` that its `exceptions` do not name, and names each file
    past its `guide` that the pull request grew.** The gate runs on the
    orchestrator's machine, and a pull request a person opens never passes
    through it, so the limit is held here as well. The key's home is
    `templates/setup/config.md` *File length*, and `lib/file_length.py` is
    its one reader, for this check and for `agentic gate`. The limit is
    read of HEAD's tree whatever the pull request changed, so a tree that
    passes holds no unlisted file past it. A file is refused at its own
    path, and a draft prints the line and does not fail. A file grew where
    its line count at HEAD is greater than at the merge base, and its
    notice refuses nothing: whether a grown file still holds one subject is
    the proofer's judgment at review, and a script that answered it would
    judge meaning. A key that will not read is refused at
    `agentory/config.json` and nothing is counted. A member the key's
    grammar does not name, a glob that matches no file and an exception
    that excuses no file are each named and decide nothing. A base the
    check cannot diff ends it with exit 2 before this reading, as before
    every other arm, so nothing is counted there. A repository
    whose key names no path, and one whose root is local, get no check
    here.
    check: tests/skills/test_chain_check.py
- change
  file: docs/checks/the-pull-request-check.md
  section: What the check reads at the pull request
  from: `agentic gate --record <item>` appends there, on a green run, an `iadd` block holding `run: <tree> against <base>`, below the block of every earlier run, and appends nothing where the last block names the same run.
  to: `agentic gate --record <item>` appends there, on a green run, an `iadd` block holding `run: <tree> against <base>` and, where the run read a file the change grew past the `File length` key's `guide`, one `grew:` line naming the guide and each such file with its line count, below the block of every earlier run, and appends nothing where the last block names the same run. The `grew:` line states what that run read at its tree, `agentic pr-body` copies it with the block, and the check decides nothing on it.
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: `agentory/parity.json`'s `Baseline commit`; the pull request's body, from the run's event payload
  to: `agentory/parity.json`'s `Baseline commit`; `agentory/config.json`'s `File length` key and the line counts of the files its `paths` name, at HEAD and at the merge base, through `lib/file_length.py`; the pull request's body, from the run's event payload
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: names each test pin a `from` takes out and each run a `to` shares with another rule document, refusing neither;
  to: names each test pin a `from` takes out and each run a `to` shares with another rule document, refusing neither; refuses at its own path a file past the `File length` key's `limit` that the key's `exceptions` do not name, and at `agentory/config.json` a key that will not read; names each file the change grew past the key's `guide`, each member of the key it does not read, each glob that matches no file and each exception that excuses none, refusing none of them;
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: whether a named pin or copy is a finding: the proofer at review
  to: whether a named pin or copy is a finding, and whether a file named as grown past the guide still holds one subject: the proofer at review
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: the key's command's exit code; the gate's pytest recorder; the `Mode` key
  to: the key's command's exit code; the gate's pytest recorder; the `Mode` key; the files the change grew past the `File length` key's `guide`, through `lib/file_length.py`, which it prints and writes into the run block and decides nothing on
- add
  file: docs/running/the-broad-gate.md
  section: What the gate runs
  to: **The gate names each file the change grew past the `File length`
    key's `guide`, in its report and in the run block it records, and
    refuses nothing for it.** The chain arm's output is kept in a file, so
    a notice printed only there would not reach the orchestrator or the
    pull request. The gate prints one line for each such file in its
    passing report, in its failing report and in the preflight's output,
    and `agentic gate --record` writes them as the `grew:` line of the run
    block, which `agentic pr-body` copies into the pull request body
    beside the rounds. A file past the key's `limit` that no exception
    names fails the run through the chain arm, in the preflight and in the
    broad run, and the gate has no arm of its own for it. The reading is
    `lib/file_length.py`'s, the one the pull request's check prints.
    check: tests/skills/test_broad_gate.py

## Removes

The work adds one arm of the pull request check, one key, one line of the run block and rules for two agents. No gate, check, hook, CI step or rule goes in return, because nothing in the tree bounded a file's length or asked where a subject lives before this work, so none of them holds what the new ones hold. The one neighbour read for it, `Document token ceiling`, counts another unit for another reader at another moment (G1) and has no catch this work replaces. What goes is the statement that each value of `config.json` is a string, which had no catch on record beyond the cases of `tests/lib/test_config.py` that hold the refusal of a value of another type, and those cases stay for every other key.

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| the statement that each value of `config.json` is a JSON string, with no exception | `templates/setup/config.md`, the opening paragraph, and the paragraph opening **A key written twice has no value** | rewritten in place by *Scope* item 6: each value is a string but `File length`'s, which the section *File length* states |
| the statement that every key's grammar is a string's | `lib/config.py`, the module docstring and the docstring of the reader of one key | rewritten in place by *Scope* item 10: the reader of one key still refuses a value that is not a string, and `File length` is read by `lib/file_length.py` |
| the count of the check's arms in its opening sentence | `skills/code-review/scripts/chain_check.py`, the module docstring | rewritten in place by *Scope* item 10 as the list of arms with the new one, with no count, as contract rule 19 asks |

Framed 2026-12-01 by framer, before the build.
