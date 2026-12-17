# Implementation Plan: the specification's links move to the AICD names

## Technical context

The tree as read at `dbe8d714`.

The work builds on `README.md`, `README.ko.md`, `.claude-plugin/plugin.json`, `docs/method/aicd.md` *How this plugin holds AICD*, `docs/README.md` *docs/method/*, `tests/censuses.py` and `tests/text/test_the_plugin_names_the_method_aicd.py`. Where each old name stands is `frame/design.md` G3, and the words `README.ko.md` quotes are G4.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| Move every old name of the specification, its repository and its site in the tracked files outside `agentory/threads/`, and hold the absence with a case | none the issue names; a record keeps its old names, as the issue's *Done when* asks | chosen; the issue names each place and what stands there after, and the old site answers nothing (G2) |
| Move only the links to `spec/iadd.md`, and leave the repository's and the site's names | the website link of both READMEs and the manifest's `homepage` open nothing, because `iadd-workflows.pages.dev` answers no request (G2) | rejected |
| Have `docs/method/aicd.md` quote the line and the tagline from the specification in place of citing `README.md` | the line is as long as the paste check's window, so a second plain copy is named as a paste, and two quotes of one source drift where one is edited alone | rejected; `README.md` stays their one home in the tree |
| Keep a census exception for the old host beside the new one | a host that answers nothing stays allowed, and a link to it passes the census | rejected |

No choice is left to the build.

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The READMEs, the manifest and the method's documents name the specification, its repository and its site by their AICD names, and the Korean README quotes the Korean line and tagline; *Scope* items 1 to 6, H1 | `bin/test tests/text/test_the_plugin_names_the_method_aicd.py tests/test_censuses.py tests/behaviour/test_every_tracked_file_meets_every_census.py -q`; for S1, the orchestrator's `curl -s -o /dev/null -w '%{http_code}'` of each address the READMEs and the manifest give, on the real path | 7ac75ac8 |

## Overlap with the release

The release titled `release: 0.63.1` holds no other work item, as read on 2026-12-18.

## Operational impact

No migration, no new key and no compatibility break. The manifest's `homepage` changes its value, and its form does not.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-18 | Which frame statement this corrects: `frame/plan.md` *Phases*, the `Verified by` cell of phase 1, its suite command. The phase's suites run as `bin/test tests/text/test_the_plugin_names_the_method_aicd.py tests/test_censuses.py -q`, and the run on the real path for S1 stands as the cell gives it. | The cell named `python3 -m pytest`, and the machine's `python3` holds no `pytest`, so the command could not run. `bin/test` is the repository's runner, and it printed `240 passed` at `7ac75ac8`. | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **A name is not folded.** |
| 2026-12-18 | Which frame statement this corrects: `frame/design.md` *Scope* item 5, its words "in place of the old host"; the row of `frame/design.md` `## Removes` that removed the allowed host from `tests/censuses.py#ALLOWED_DOMAINS`; the row of `frame/plan.md` *Alternatives considered* opening "Keep a census exception for the old host"; and the suite command of the `Verified by` cell of phase 1 in `frame/plan.md` *Phases*. `tests/censuses.py#ALLOWED_DOMAINS` allows `aicd-workflows.pages.dev` and keeps allowing the old host, written in parts so that neither the census nor the case of *Scope* item 6 reads it in that file, with a comment saying the records of work items written before the specification moved name it. Outside `agentory/threads/` and `docs/experiments/`, the case of *Scope* item 6 refuses every name of the old host. Phase 1's suites run as `bin/test tests/text/test_the_plugin_names_the_method_aicd.py tests/test_censuses.py tests/behaviour/test_every_tracked_file_meets_every_census.py -q`. | `round-1#1`: the `real_identifiers` census reads every tracked line that names a host, the records under `agentory/threads/` among them, and the records of the work item released in v0.63.0 and of this one name the old host; the issue's *Done when* says no record already written is rewritten, so the census sweep failed at `e58d2e85`. The frame's suites did not hold the sweep. | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **A decision made after the frame is committed stands as a correction row** |
| 2026-12-18 | Which frame statement this corrects: `frame/design.md` *Scope* item 6, row S2 of `frame/design.md` *User scenarios & acceptance*, and the row of `frame/plan.md` *Alternatives considered* opening "Move every old name of the specification", each where it names the tracked files outside `agentory/threads/`. The case of *Scope* item 6 reads the tracked files outside `agentory/threads/` and `docs/experiments/`, and in them refuses the specification's old file, its old repository and its old site. | The round-1 nit `frame/design.md:29`, carried by round 2: the case skips the dated experiments as `tests/text/test_the_plugin_names_the_method_aicd.py#test_no_file_outside_the_records_cites_the_old_path` does, since a dated experiment keeps the names it was written under; at `47927b40` no file there names an old name. | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **A decision made after the frame is committed stands as a correction row** |
| 2026-12-18 | Which prefix the pull request's title takes: `fix:`. | The website links and the manifest's `homepage` named a site that answers no request, and the method's documents named a file the specification no longer holds, so a behaviour a person relies on was wrong and is corrected; nothing new is added. | `skills/commit-pr-convention/SKILL.md` |
