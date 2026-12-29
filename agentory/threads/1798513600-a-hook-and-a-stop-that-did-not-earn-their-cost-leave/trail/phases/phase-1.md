# Phase 1: 1798513600-a-hook-and-a-stop-that-did-not-earn-their-cost-leave

## What this phase found

### Where each old case went

`tests/hooks/test_edit_leaves_copies.py` (TARGET `hooks/edit-leaves-copies.py`, which left) and `Test_located` of `tests/lib/test_stale_copies.py`. The new cases stand in `tests/lib/test_stale_copies.py` unless another file is named. Hook case names are cut to what follows `test_`.

| Old case | What holds its behaviour now, or why it goes |
|---|---|
| accepts_and_names_a_quote_that_still_holds_the_replaced_words | `Test_places.test_accepts_a_quote_that_still_holds_the_replaced_words` (the place and its line) and `Test_context.test_accepts_places_and_says_what_the_writer_does_with_each` (rule 19, the place that stays). The head naming the record and the work item was the hook's printed text and goes; `agentic replace`'s own head is held by `test_accepts_one_place_writes_it_and_names_the_copy_left` |
| accepts_and_names_each_place_in_every_record_it_reads_with_its_line | `Test_places.test_accepts_each_place_in_every_record_it_reads_with_its_line` |
| accepts_and_names_a_quote_whose_words_cross_a_line_break | `Test_places.test_accepts_a_quote_whose_words_cross_a_line_break` |
| accepts_and_names_the_words_around_an_insertion | `Test_places.test_accepts_the_words_around_an_insertion` |
| accepts_and_names_a_copy_where_old_string_ends_at_the_change | `Test_places.test_accepts_a_copy_where_the_old_text_ends_at_the_change` |
| accepts_and_names_a_copy_where_a_word_is_cut_at_an_edge | `Test_places.test_accepts_a_copy_where_a_word_is_cut_at_an_edge` |
| accepts_and_names_a_deletion_by_the_words_of_old_string | `Test_places.test_accepts_a_deletion_by_the_words_of_the_old_text` |
| accepts_a_span_of_six_words_and_thirty_characters | `Test_places.test_accepts_a_span_of_six_words_and_thirty_characters` |
| refuses_to_print_for_a_span_under_six_words_or_thirty_characters | `Test_places.test_refuses_a_span_under_six_words_or_thirty_characters` |
| refuses_to_print_where_the_words_stand_nowhere_else | `Test_places.test_refuses_words_that_stand_nowhere_else` |
| refuses_to_print_for_an_edit_that_changes_only_whitespace | `Test_places.test_refuses_an_edit_that_changes_only_whitespace` |
| refuses_to_print_where_the_words_stand_only_in_trail_or_inspection | `Test_places.test_refuses_words_that_stand_only_in_trail_or_inspection` and `Test_records.test_refuses_the_trail_the_inspection_another_file_and_a_link` |
| refuses_to_print_where_the_words_stand_only_behind_a_link | `Test_records.test_refuses_the_trail_the_inspection_another_file_and_a_link` |
| refuses_to_print_where_the_edited_file_is_a_link | `Test_read_as.test_refuses_a_file_that_is_a_link` |
| refuses_to_print_where_the_work_items_directory_is_a_link | `Test_read_as.test_refuses_a_work_items_directory_that_is_a_link` |
| refuses_to_print_where_the_root_threads_or_a_directory_in_the_item_is_a_link | root: `Test_read_as.test_refuses_a_root_that_is_a_link_before_it_reads_the_roots_marker`; `threads/` and a directory: `test_refuses_a_link_at_the_threads_or_at_a_directory_in_the_item` |
| refuses_to_print_for_an_edit_of_a_file_it_does_not_read | `Test_read_as.test_refuses_a_file_of_the_item_it_does_not_read` |
| refuses_to_print_outside_a_marked_roots_work_item | `Test_read_as.test_refuses_a_path_outside_a_marked_roots_work_item` |
| refuses_to_print_where_a_record_does_not_read_as_utf8 | `Test_places.test_refuses_a_record_that_is_not_utf8_or_not_there` |
| refuses_to_print_for_a_payload_of_another_shape | Goes: the payload and the hook's silence on it left with the hook. Its relative path is held by `Test_read_as.test_refuses_a_relative_path_and_says_it_is_not_absolute`, and its file that is not there by `Test_places.test_refuses_a_record_that_is_not_utf8_or_not_there` |
| accepts_many_places_under_the_limit_and_says_what_it_left | `Test_context.test_refuses_to_run_past_the_limit_and_says_what_it_left`; that each occurrence in one record is a place, `Test_places.test_accepts_every_place_in_one_record` |
| accepts_a_long_span_and_cuts_it_where_it_names_the_place | `Test_context.test_accepts_a_long_span_and_cuts_it_where_it_names_the_place` |
| test_census | Goes with its module; `test_census` of `tests/lib/test_stale_copies.py` stays |
| Test_located: accepts_a_root_that_is_no_link_once_it_reads_the_roots_marker | `Test_read_as.test_accepts_a_root_that_is_no_link_once_it_reads_the_roots_marker`, asked of `read_as` |
| Test_located: refuses_a_root_that_is_a_link_before_it_reads_the_roots_marker | `Test_read_as.test_refuses_a_root_that_is_a_link_before_it_reads_the_roots_marker`, which now asserts `ROOT_IS_LINK` |
| Test_read_as: refuses_a_root_that_is_a_link_and_says_so | Merged into the case in the row above |
| `tests/skills/test_record_replace.py`: accepts_and_names_the_places_the_hook_names | Rewritten as `test_accepts_and_names_each_place_in_path_order`: no hook is left to compare with |

### Departures, gaps and choices

- **A statement of the frame that does not hold.** `frame/design.md` `## Removes` says that the command naming each place in order "is held beside" the case that compared the hook with the command. No other case of `tests/skills/test_record_replace.py` held order: `test_accepts_one_place_writes_it_and_names_the_copy_left` names one place, and `test_accepts_and_counts_the_places_over_the_limit` counts. The build rewrote the removed case to hold the order, as the table says.
- **`changelog.md` is written in this phase,** not only in the last, because the *Delivers* cell cites the hook's entry of *Scope* item 7. It holds a `### Process changes` table for the rewritten sentence of `decisions-after-the-frame.md`. Phase 2 adds its removal and its rows to the same file.
- **`docs/running/what-a-script-gates.md`.** The row of `agentic replace` now states the read bounds the removed hook's row stated (links, the item's directory, the marker read), which is what R1 asks of it, judged against `frame/design.md` R1.
- **`lib/stale_copies.py` docstring.** The clause on a `replace_all` edit went with the hook, since `agentic replace` has no such call. `LIMIT` stays 10,000, since S2 keeps the command's output.
- **For phase 2.** `agentory/follow-up.md` still names `hooks/edit-leaves-copies.py` in two rows (the search of R1 prints only those two lines). The row #1612 sent is answered by #2208. The row #1633 sent names the hook as a mechanism to widen, and neither #2205 nor #2206 mentions #1633 (their comments, searched for the number), so *Scope* item 6 does not remove it. Its clause on the hook states a file that is gone, and the orchestrator decides how it reads.

### S2, the command at the base and at HEAD

A script ran `agentic replace` over the same five sets of records (copies left, no copy, two places, a `trail/` file, more places than the limit) with the tree at `1f0d8d2af`, whose code is the base's, and again with the changed tree. The outputs, exit codes and the edited record were byte-identical, 12,456 bytes each, once the scratch directory's two names were made one.

### Mutation table

`lib/stale_copies.py`, each mutant alone under the module's file:

```
bin/agentic mutate lib/stale_copies.py --replace "<old n>" "<new n>" (26 pairs, below) --tests "bin/test tests/lib/test_stale_copies.py -x -q -p no:xdist"
agentic mutate: 26 mutants, 25 red, 1 SURVIVED, 0 with no verdict (5.3s)
```

| n | The break | Result |
|---|---|---|
| 1-7 | in `read_as`: the absolute check, the linked root, the marker, the empty inner path, the `.md` check, `_read`, the `_linked` answer each taken out | red |
| 8, 9 | in `_linked`: `threads/` not looked at; only the ends of the path looked at | red |
| 10 | `_read` lets `trail/` through | red |
| 11, 12 | in `records`: a link read as a record; a file that is no `.md` read | red |
| 13-15 | in `_widened`: no widening; a cut word not joined before, and after | red |
| 16-18 | the words after a span dropped; `MIN_WORDS` 7; `MIN_CHARS` 29 | red |
| 19 | `_holding` stops at a record's first occurrence | SURVIVED, then red |
| 20-22 | places not sorted; every line read as 1; whitespace not collapsed | red |
| 23-26 | in `context`: a span not cut; no limit; the head left out; the rule not cited | red |

Mutant 19 was held by the old many-places case, which the split into `Test_context` lost. `test_accepts_every_place_in_one_record` was added, and it was seen red on it:

```
bin/agentic mutate lib/stale_copies.py --replace '                at = collapsed.find(span, at + 1)' '                at = -1' --tests "bin/test tests/lib/test_stale_copies.py -x -q -p no:xdist"
red: the cases failed against the mutation (exit 1) (0.4s)
```

The seams: the calls of `agentic replace` into the look. Broken in `skills/implement/scripts/record_replace.py` under `tests/skills/test_record_replace.py`: the `places` call, the `records` call, the `read_as` call, the `context` call, and, for the module's classes, the empty-old-text refusal in `split` and the overlapping search in `standing`.

```
bin/agentic mutate skills/implement/scripts/record_replace.py --replace "<old n>" "<new n>" (6 pairs) --tests "bin/test tests/skills/test_record_replace.py -x -q -p no:xdist"
agentic mutate: 6 mutants, 6 red, 0 SURVIVED, 0 with no verdict (1.4s)
```

The order the command names places in, seen red in the rewritten case `test_accepts_and_names_each_place_in_path_order`:

```
bin/agentic mutate lib/stale_copies.py --replace '    return sorted(set(places))' '    return sorted(set(places), reverse=True)' --tests "bin/test tests/skills/test_record_replace.py -x -q -p no:xdist -k each_place_in_path_order"
red: the cases failed against the mutation (exit 1) (0.5s)
```

S1 and the rewritten sentence of `decisions-after-the-frame.md`, seen red with the hook, its entry and the old sentence back (`test_the_plugin_registers_its_hooks_and_writes_none_into_git` and `test_a_decision_after_the_frame_is_written_into_the_frame_in_place` both fail):

```
bin/agentic red --from 1f0d8d2af --tests "bin/test tests/behaviour/test_chain_hooks_hardening.py tests/text/test_the_rules_have_one_owner.py -q -p no:xdist -k 'registers_its_hooks or written_into_the_frame_in_place'" skills/implement/decisions-after-the-frame.md hooks/hooks.json hooks/edit-leaves-copies.py
agentic red: red (exit 1 with the paths as 1f0d8d2af holds them, exit 0 at HEAD 825053ccc; 0 of 3 paths did not stand at 1f0d8d2af, and 0 files of HEAD's were taken out; 0.7s)
```

`test_a_changed_quote_is_named_by_agentic_replace` holds words the base's sentence also held, so it was seen red with the sentence deleted:

```
bin/agentic mutate skills/code-review/pr-first-part.md --replace '`agentic replace` names it after
the edit of its source.' '' --tests "bin/test tests/text/test_the_rules_have_one_owner.py -q -p no:xdist -k changed_quote_is_named"
red: the cases failed against the mutation (exit 1) (0.4s)
```

### Cases and seconds

On the building machine, `bin/test <file> -q -p no:xdist` for each file, census cases counted. No case runs real git.

| File | Before | After |
|---|---|---|
| `tests/hooks/test_edit_leaves_copies.py` | 23 cases, 1.13 s | gone |
| `tests/lib/test_stale_copies.py` | 6 cases, 0.14 s | 31 cases, 0.09 s |
| `tests/skills/test_record_replace.py` | 37 cases, 0.16 s | 37 cases, 0.10 s |

The `test_start` helper of `tests/hooks/test_core_start.py` is no longer imported by `tests/skills/test_record_replace.py`.

Cases that drive another program: none in `tests/lib/test_stale_copies.py` (calls the module in process), `tests/skills/test_record_replace.py` (calls the command's `main` in process), `tests/behaviour/test_chain_hooks_hardening.py` (the changed case reads `hooks/hooks.json` and one `git ls-files` run to its end), `tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py` and `tests/text/test_the_rules_have_one_owner.py` (read documents).
