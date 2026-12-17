# Design: the specification's links move to the AICD names

## Grounding

The tree as read at `dbe8d714`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/implement/SKILL.md` *Document layout* | the work's subject is the policy root's own text, the names by which `docs/method/aicd.md` and `docs/README.md` cite the specification, so the work edits `docs/` directly and states no operation for the settle (*Rule changes*) |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | a fact has one source: `README.md` and `README.ko.md` quote the line and the tagline from the specification, and `docs/method/aicd.md` keeps citing `README.md` for them (*Scope* item 4) |

**G1. The specification moved** (executed). On 2026-12-18, `gh issue view 19 -R MichaelYcJo/iadd-workflows` read the issue closed on 2026-12-17. `gh api repos/MichaelYcJo/iadd-workflows` answered with the full name `MichaelYcJo/aicd-workflows`, and `gh api repos/MichaelYcJo/aicd-workflows/contents/spec` listed `aicd.ko.md` and `aicd.md`.

**G2. The old site answers nothing** (executed). On 2026-12-18, `curl -s -o /dev/null -w '%{http_code}'` printed `000` for `https://iadd-workflows.pages.dev`, and `200` for `https://aicd-workflows.pages.dev` and `https://aicd-workflows.pages.dev/ko/`.

**G3. Where the old names stand** (executed). `git grep -n -e 'iadd-workflows' -e 'spec/iadd' -e 'iadd\.ko\.md' -e 'pages\.dev' -- ':!agentory/threads'` at `dbe8d714` printed seven lines: `.claude-plugin/plugin.json` `homepage`, the website link of `README.md` and of `README.ko.md`, `docs/README.md` *docs/method/*, the opening of `docs/method/aicd.md`, the allowed host of `tests/censuses.py#ALLOWED_DOMAINS`, and the docstring of `tests/text/test_the_plugin_names_the_method_aicd.py`. The same search for `aicd-workflows` and `spec/aicd` printed nothing. Each record under `agentory/threads/` keeps the old names, because no record already written is rewritten (the issue's *Done when*).

**G4. The specification's Korean words** (executed). `gh api repos/MichaelYcJo/aicd-workflows/contents/spec/aicd.ko.md` on 2026-12-18 gives in §1 the line *모든 변경은 한 AI가 만들고, 머지하기 전에 다른 AI가 인증합니다.* and the tagline *Zero Self-Approval: 어떤 AI도 자기 작업을 스스로 승인하지 않는다.* `README.ko.md` quotes the English line and tagline, as the open row Q2 of work item `1797483812-the-writers-take-the-aicd-spellings` defaulted to until the Korean words existed.

**G5. The allowed hosts** (read). `tests/censuses.py#ALLOWED_DOMAINS` names the hosts a tracked file may link to, and its comment names the landing page's host for both READMEs and the manifest's `homepage`. A link to a host the tuple does not name fails the `real_identifiers` census.

## Scope

1. `README.md` and `README.ko.md` link the website at `aicd-workflows.pages.dev`, the Korean README at its `/ko/` path (S1).
2. `.claude-plugin/plugin.json` gives `https://aicd-workflows.pages.dev` as its `homepage` (S1).
3. `docs/method/aicd.md` names the specification as `spec/aicd.md` of `MichaelYcJo/aicd-workflows` and links that repository, and `docs/README.md` names `MichaelYcJo/aicd-workflows` (S2).
4. `README.ko.md` quotes the line and the tagline in the Korean words G4 gives, in place of the English, and `README.md` keeps the English (S3). `docs/method/aicd.md` keeps citing `README.md` for them.
5. `tests/censuses.py#ALLOWED_DOMAINS` allows `aicd-workflows.pages.dev` in place of the old host, and the docstring of `tests/text/test_the_plugin_names_the_method_aicd.py` names `MichaelYcJo/aicd-workflows#19` (S2).
6. A case holds that no tracked file outside `agentory/threads/` names the specification's old file, repository or site (S2).

Out: every record under `agentory/threads/`, which keeps the names it was written with (G3); the version, which moves at the release (`routing.md` *Why this way*).

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 | Given a person reading either README or the plugin's page in the harness, when they follow the website link or the `homepage`, then the site opens, in Korean from `README.ko.md` | the orchestrator's `curl` of each new address on the real path |
| S2 | Given the tree, when a person or a check reads a tracked file outside `agentory/threads/`, then no line names `spec/iadd.md`, `MichaelYcJo/iadd-workflows` or `iadd-workflows.pages.dev`, and the census allows the new host | the new case of *Scope* item 6, and the `real_identifiers` census |
| S3 | Given `README.ko.md`, when a person reads its opening, then it quotes the Korean line and tagline of `spec/aicd.ko.md` §1, and `README.md` quotes the English | `tests/text/test_the_plugin_names_the_method_aicd.py#test_a_readme_quotes_the_line_and_the_tagline` |

## User flow

The work changes no flow a user follows: the addresses a person follows and the words a person reads change, and no step of the routing question, the run or the pull request does.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | `.claude-plugin/plugin.json` `homepage` reads `https://aicd-workflows.pages.dev` | the harness, which shows the plugin's page, and a person who follows it |

## Rule changes

- nothing
  why: This work item's subject is the policy root's own text, the names by which `docs/method/aicd.md` and `docs/README.md` cite the specification, so it edits `docs/` directly in its pull request, as `skills/implement/SKILL.md` *Document layout* states, and leaves the settle no operation to gather.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| the assertion that `README.ko.md` quotes the English line and tagline | `tests/text/test_the_plugin_names_the_method_aicd.py#test_a_readme_quotes_the_line_and_the_tagline` | the same case asserts the Korean words of G4 for `README.ko.md`, and the English for `README.md` |
| the allowed host `iadd-workflows.pages.dev` | `tests/censuses.py#ALLOWED_DOMAINS` | no tracked file links it once *Scope* items 1 and 2 land, and the host answers nothing (G2) |

Framed 2026-12-18 by the session, before the build.
