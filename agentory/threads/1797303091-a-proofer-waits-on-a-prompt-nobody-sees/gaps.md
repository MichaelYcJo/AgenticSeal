# Closing memo: 1797303091-a-proofer-waits-on-a-prompt-nobody-sees

## Not verified

| Item | Who must answer |
|---|---|
| closed frame/design.md S2 and S3 on the real path: that a background agent of the plugin, spawned under the branch's tree, writes a long output to its scratch directory and opens no saved result path | executed 2026-12-15 by the orchestrator: one `claude -p` session (Claude Code, `--model claude-opus-5-5 --permission-mode auto`, the installed plugin disabled) whose plugin directory was a `git clone --no-local` of the branch at `eca5875d`, in a second clone of it, spawned one `agentic:proofer` in the background with a task to run `git log -p -10` (2,837,412 bytes) and report three facts from it. Its transcript holds 7 tool calls: it wrote the output by its own redirect, `git -C <root> log -p -10 >"<scratch>/out.txt" 2>&1; echo $?`, into its scratch directory under the session's scratchpad, read it there by range with `wc`, `grep`, `tail` and `sed -n`, and no call names a path under the config directory's `projects/`. S2 holds. S3's condition, a result reaching the agent as a saved file, did not arise, since the redirect kept every output inline-sized; no call opened a saved result. The session ended with exit 0 and the agent's hand-back named the three facts. |
| The broad gate, the full suite, repository-wide lint and typecheck (contract rule 2) | the orchestrator |

## Not done

nothing
