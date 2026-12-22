# Design: an agent's reads that wait on nothing take one call

The tree as read at `23f3c6bc7`.

## Scope

The work ends at the measure of the issue's Asked 1, by the owner's answer to Q1 of `frame/questions.md`: a command that prints what a step names could save about 2.5 % of the context summed in the three steps that the four step texts would have named, by the runs of `frame/grounding.md` *Facts* M3, and about 3.6 % there and 5.4 % over every step once each step-named file's first read in a stretch of work is counted, in a run or not (`trail/rounds/round-1.md` finding 1, as the probe counts it at 85ea764cc); each count is an estimate with no upper or lower bound, and the owner judged that saving not worth a new command, its cases and four longer step texts.

In:

1. **The measure is kept where the repository keeps what it measured.** `docs/experiments/2026-12-22-which-reads-wait-on-nothing.md` holds it in the form `docs/experiments/README.md` gives, and `docs/experiments/2026-12-22-which-reads-wait-on-nothing/probe.py` holds the probe. The document states M1 to M5 of `frame/grounding.md` *Facts*, the figures by party, what the measure did not establish, and that the issue's Asked 2 was answered as measured and not built, with the owner's answer of 2026-12-22 and its ground. The probe is the framer's script (`frame/grounding.md` *Facts* M6), changed so that it takes the transcripts' directory and the work items' directory names as arguments and names no path of one machine. The result is row S12.

Out:

- **The command and every text that would name it.** No command `agentic reads`, no module, no entry in the tree's lists of commands, no change to `agents/proofer.md`, `agents/framer.md` or `skills/implement/framing.md`, and no paragraph in `docs/running/the-agent-set.md`. The owner's answer to Q1 of `frame/questions.md` drops them.
- **The issue's *Done when* 2.** It reads the effect of a command after its release; with no command built there is no release to read it after, and the document of item 1 says so.
- **Any sentence that tells a party to read less.** The owner's rule of 2026-12-21 stands.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S12 the measure | `docs/experiments/2026-12-22-which-reads-wait-on-nothing.md` states M1 to M5 and the answer to Asked 2, and its probe run over the same transcripts prints the totals of M1 | the probe's run by the build; a case that reads the document for the sections `docs/experiments/README.md` names |
| S13 the probe names no machine | Given the probe in the tree, it takes the transcripts' directory and the work items' directory names as arguments, and its source holds no absolute path of one machine | a case of the probe's own, through its command line |

## User flow

The work changes no flow a user follows: it adds a dated experiment document and its probe.

## Data & interfaces

The work has no handover: one phase builds it, and no program reads what it writes.

## Rule changes

The work changes no rule.

## Removes

The work removes no unit, sentence or case of the tree.

Framed 2026-12-22 by framer, before the build.
