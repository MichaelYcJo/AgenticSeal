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
| 1 | nothing | The READMEs, the manifest and the method's documents name the specification, its repository and its site by their AICD names, and the Korean README quotes the Korean line and tagline; *Scope* items 1 to 6, H1 | `python3 -m pytest tests/text/test_the_plugin_names_the_method_aicd.py tests/test_censuses.py -q`; for S1, the orchestrator's `curl -s -o /dev/null -w '%{http_code}'` of each address the READMEs and the manifest give, on the real path | |

## Overlap with the release

The release titled `release: 0.63.1` holds no other work item, as read on 2026-12-18.

## Operational impact

No migration, no new key and no compatibility break. The manifest's `homepage` changes its value, and its form does not.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| | | | |
