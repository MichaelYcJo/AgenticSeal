# Phase 1: 1797547200-the-specifications-links-move-to-aicd

## What this phase found

The frame held as written. The build wrote *Scope* items 1 to 6 with H1 in one commit, `7ac75ac8`.

**Gap of the frame filled.** The new case of *Scope* item 6 walks the tracked files as `tests/text/test_the_plugin_names_the_method_aicd.py#test_no_file_outside_the_records_cites_the_old_path` does, so it took a row of `APPLIES_THE_SHARED_GUARD` in `tests/behaviour/test_a_shrunken_corpus_declines_to_judge.py` beside that case's row, which the frame did not name. The case builds each old name from two parts, and its comment names them in words, because a comment holding an old name was the first thing the case refused.

**Seen red, against the files before the change.** The commit was made first. The Korean quote case failed on `README.ko.md`, which held the English line, and the absence case named `.claude-plugin/plugin.json`, both READMEs, `docs/README.md` and `docs/method/aicd.md`.

```
agentic red --from 0a6c0f64 --tests ".venv/bin/python -m pytest tests/text/test_the_plugin_names_the_method_aicd.py -q -k 'old_names or quotes_the_line'" README.md README.ko.md .claude-plugin/plugin.json docs/README.md docs/method/aicd.md tests/censuses.py
agentic red: red (exit 1 with the paths as 0a6c0f64 holds them, exit 0 at HEAD 7ac75ac8; 0 of 6 paths did not stand at 0a6c0f64, and 0 files of HEAD's were taken out; 0.8s)
```

**The phase's suites** passed at `7ac75ac8`: `.venv/bin/python -m pytest tests/text/test_the_plugin_names_the_method_aicd.py tests/test_censuses.py tests/behaviour/test_a_shrunken_corpus_declines_to_judge.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/behaviour/test_docs_line_wrap.py -q` printed `308 passed`, and `uvx ruff check .` with `uvx ruff format --check .` printed no finding.
