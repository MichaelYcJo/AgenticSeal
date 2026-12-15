# Closing memo: 1797303091-a-proofer-waits-on-a-prompt-nobody-sees

## Not verified

| Item | Who must answer |
|---|---|
| closed frame/design.md S2 and S3 on the real path: that a background agent of the plugin, spawned under the branch's tree, writes a long output to its scratch directory and opens no saved result path | executed 2026-12-15 by the orchestrator: one `claude -p` session (Claude Code, `--model claude-opus-5-5 --permission-mode auto`, the installed plugin disabled) whose plugin directory was a `git clone --no-local` of the branch at `eca5875d`, in a second clone of it, spawned one `agentic:proofer` in the background with a task to run `git log -p -10` (2,837,412 bytes) and report three facts from it. Its transcript holds 7 tool calls: it wrote the output by its own redirect, `git -C <root> log -p -10 >"<scratch>/out.txt" 2>&1; echo $?`, into its scratch directory under the session's scratchpad, read it there by range with `wc`, `grep`, `tail` and `sed -n`, and no call names a path under the config directory's `projects/`. S2 holds. S3's condition, a result reaching the agent as a saved file, did not arise in that run, since the redirect kept every output inline-sized, so a second session, the same in every flag and clone, took S3: its proofer was told to run `git log -p -6` as its first call with no redirect. The harness saved that 52.8 KB result under the config directory's `projects/<project>/<session id>/tool-results/` and showed a preview. The agent's transcript (`subagents/agent-a0a549bb87a165977.jsonl` of session `1dc129db`) holds 4 tool calls after it: two `Bash` calls that ran the command again piped through `wc -l`, `tail` and `od`, narrowed to fit inline, inside the clone, and the hand-back; no `Bash` or `Read` call names `tool-results/` or a path under `projects/`, and only the hand-back's text names the saved file, as one it did not open. S3 holds. Both sessions ended with exit 0. |
| The broad gate, the full suite, repository-wide lint and typecheck (contract rule 2) | the orchestrator |

## Not done

nothing
