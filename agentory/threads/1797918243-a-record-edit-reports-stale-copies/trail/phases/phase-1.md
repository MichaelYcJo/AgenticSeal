# Phase 1: 1797918243-a-record-edit-reports-stale-copies

## What this phase found

**What phase 2 stands on (`lib/stale_copies.py`, choice taken from the `left to the build` row of `frame/plan.md` *Alternatives considered* on the units' names and arguments).** The module imports `lib/optin.py` itself, so a caller passes no `optin`.

- `located(path)` returns `(item, rel)` or None. The path must be absolute, so the command makes `<record>` absolute first. The file need not stand. None carries no reason: A7 asks the command to name why on stderr, and the module does not say which condition failed. The link guard that stood in the hook's `main` is now inside `located`, as H1 states.
- `records(item)` lists the records the look searches. It reads none of them, so for H3 and A8 the command reads each one as UTF-8 itself before it writes.
- `places(item, rel, old, new)` returns `[(rel, line, span)]` from the files as they stand on disk, the edited one after the edit. It reads with universal newlines, so `old` and `new` are handed with `\n` line ends (A9 writes `\r\n` to the file only). It raises `OSError` or `UnicodeError` for a record it cannot read.
- `context(head, places)` returns the text that opens with the line `head`. It is written for a list with places in it, so the caller prints its own line where `places` returns none.

**Choice taken from the `left to the build` row on where the hook's cases read the constants.** `tests/hooks/test_edit_leaves_copies.py` loads the module with `conftest.load_lib_module` and reads `MIN_WORDS`, `MIN_CHARS`, `LIMIT` and `SHOWN` there. `Test__located` is now `Test_located` in `tests/lib/test_stale_copies.py`, and it replaces the module's `optin` with a stub through `monkeypatch`.

**A1, the hook's output.** A one-off probe ran the hook at 101d371e3 and the hook at c9ed1c067 over one payload with more places than fit the limit. Each printed 10465 bytes and the two outputs were equal.

The census of the old spellings ran at c9ed1c067 as `git grep -nE '_located|_widened|edit-leaves-copies\.py#' -- . ':!agentory'`. It printed the module's own `_widened` and test names of other modules that share the letters, and no line naming a unit of the hook.

In the commands below, `<scratch>` is this phase's scratch directory.

The seams are the hook's three calls into the module (`located`, `places`, `context`, in `hooks/edit-leaves-copies.py#main`), each broken in this mutation claim:

```
bin/agentic mutate hooks/edit-leaves-copies.py --replace "located = stale_copies.located(path)" "located = None" --replace "places = stale_copies.places(item, rel, old, new)" "places = []" --replace '"additionalContext": stale_copies.context(head, places),' '"additionalContext": head,' --tests "bin/test tests/hooks/test_edit_leaves_copies.py tests/lib/test_stale_copies.py -q -x -p no:xdist" --out <scratch>/mutants-hook
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (16.6s)
```

The units the move changed in the module are the link guard in `located`, the root's own link check, the absolute-path check, the choice of records to read, and `places`, which widens and then searches every record. Each is broken in this mutation claim:

```
bin/agentic mutate lib/stale_copies.py --replace "return None if _linked(item, inner) else (item, inner)" "return (item, inner)" --replace "if os.path.islink(root):
                return None" "if False:
                return None" --replace "old, new = _widened(f.read(), old, new)" "old, new = old, new" --replace "return _holding(item, records(item), _spans(old, new))" "return _holding(item, [rel], _spans(old, new))" --replace "if not os.path.isabs(path):" "if False:" --replace 'return rel.split("/", 1)[0] != TRAIL and rel != INSPECTION' 'return True' --tests "bin/test tests/hooks/test_edit_leaves_copies.py tests/lib/test_stale_copies.py -q -x -p no:xdist" --out <scratch>/mutants-lib
agentic mutate: 6 mutants, 6 red, 0 SURVIVED, 0 with no verdict (29.4s)
```

The moved case of the root's link was seen red with the root check removed, by the module's test file alone:

```
bin/agentic mutate lib/stale_copies.py --replace "if os.path.islink(root):" "if False:" --tests "bin/test tests/lib/test_stale_copies.py -q -p no:xdist" --out <scratch>/mutants-root
1 failed, 2 passed in 0.95s
```
