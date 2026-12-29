# Closing memo: 1798421236-a-long-wait-loses-the-agents-cache

## Not verified

```aicd
unverified: 1
item: S1, S4 and S9 on the real path (Done when 1 and 3): an agent spawned from a clone of the branch, on a script that runs eleven minutes, ends each wait within rule 25's bound on a wait and the calls of each other message within its lower bound, writes its conversation again at no request after the first, and sends no wait beside another call; its transcript is read for expired caches
answerer: before the preflight: the orchestrator, skills/implement/before-the-preflight.md *Orchestrator: the runs on the real path*
state: closed
closure: ran `claude -p '<the prompt of the run>' --plugin-dir '<clone>' --model claude-opus-5-6` at `1c6dc33feee198c0ea905c5a48df208cedd73878`: a session of Opus 5.6 with a clone of the branch at that commit as its plugin directory spawned an inspector on a script that runs eleven minutes, on 2026-12-28. The agent started the script in the background and took four waits of 175, 175, 175 and 115 seconds, each alone in its message; no other message took over 18 seconds; its transcript shows no request after the first that wrote the conversation again; its verdict was cleared, and the run cost USD 0.67
```

```aicd
unverified: 2
item: the full suite, the repository-wide lint and the typecheck
answerer: the broad run: the orchestrator
state: closed
closure: answered: the check `broad gate` passed at `a8180bfdd`, the head of pull request #2196
```

```aicd
unverified: 3
item: the row of agentory/follow-up.md for #2192: whether the agents of the first runs with the release that carries it still lose their cache on their own waits
answerer: a later act, phase 1: the first run with the release that carries the work, read by the repository owner
state: closed
closure: re-homed: the row of `agentory/follow-up.md` *Schedulable items with nowhere else to go* on #2192 asks it
```

## Not done

- The case the *Decision* column of `frame/design.md` *Cases left out* marks `deferred`: a session whose own cache lasts five minutes waits up to 540 seconds, and its next call writes its conversation again, as at the base. The cell records that nothing is owed.
- The case the owner left out in answer to Q1 of `frame/questions.md`: an agent that thinks for over three minutes before a foreground run that lasts its whole bound, or for over two before a wait that lasts its whole bound, writes its conversation again once. The follow-up row for #2192 names such a loss apart.
