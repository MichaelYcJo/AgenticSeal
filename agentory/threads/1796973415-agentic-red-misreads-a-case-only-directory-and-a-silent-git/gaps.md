# Closing memo: 1796973415-agentic-red-misreads-a-case-only-directory-and-a-silent-git

## Not verified

| Item | Who must answer |
|---|---|
| The cases of `tests/skills/test_revert_check.py` on Windows. Does `os.lstat` identify an NTFS entry by its device and inode, so that a name differing in case alone from HEAD's entry reads as HEAD's there (`frame/questions.md` Q1)? No machine of this run is a Windows one | the orchestrator, reading the pull request's Windows legs of CI once the pull request is open; Q1 stays open for a person |
| The branches of the folding cases that run where the file system tells two names apart: S1/S2 and S4 run the command, S6 accepts, S3 skips. On this machine every folding branch ran instead. A case-sensitive APFS volume stood in for S2 on the real path | the orchestrator, reading the pull request's Linux legs of CI |

## Not done

`agentic mutate`'s reading of an unclosed quote in `--tests` (`frame/design.md` *Scope* item 8): it splits `--tests` with the same `command_words`, and whether it ends at exit 1 there was not run. #1948 names `agentic red` alone.
