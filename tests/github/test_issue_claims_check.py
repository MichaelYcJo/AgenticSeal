"""`.github/scripts/issue_claims_check.py`, one class per function.

`Closes #153 and #150` claims one issue, and nothing said so. PR #162 wrote
that sentence; the 0.8.0 release closed #153 and left #150 open. A closing
keyword claims the one number that follows it, and this check warns where a
sentence claims one number and names another beside it.

Two things the cases watch for, because both are ways the check quietly
stops being worth having. **A false positive**: a warning on a body that is
correct teaches people to scroll past the check, so most of `Test_read`'s
cases are bodies that must produce nothing. **A missed hard wrap**: every
body here is wrapped at 88 columns, so one sentence spans lines routinely,
and a segmenter that treats a line as a sentence misses the case it was
written for. The real #162 body is not a fixture: it carries a session URL
on a domain outside this repository's fixture allowlist.

#942's phase 6 placed these cases from
`tests/behaviour/test_a_body_naming_two_issues_claims_one.py`, which keeps the cases
that read the hygiene workflow and its template. Its
round 9 fix pass placed here the body cut after a U+2028, from
`tests/behaviour/test_every_reader_ends_a_line_where_gfm_does.py`, a case of this module
alone; it is `Test_segments`' refusing case.
"""

import importlib.util
import os
import sys

import pytest
from conftest import LS, ROOT, census_case

TARGET = ".github/scripts/issue_claims_check.py"


def _load(name):
    path = os.path.join(ROOT, ".github", "scripts", name + ".py")
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


check = _load("issue_claims_check")


def warned(body):
    """The `(claimed, unclaimed)` pairs the body earns a warning for."""
    return [(kept, lost) for kept, lost, _ in check.read(body)[2]]


class _args:
    def __init__(self, body_file):
        self.body_file = body_file


class Test_prose_only:
    def test_accepts_a_fenced_block_blanked_with_its_newlines_kept(self):
        """The fence's lines stay lines. Each one blanked to spaces is a blank
        line, which ends the segment above the fence; the fence blanked to one
        run of spaces with no newline would join its first line to its last."""
        body = "Closes #11\n```\nCloses #22\n```\nend"
        assert check.prose_only(body) == (
            "Closes #11\n" + " " * 3 + "\n" + " " * 10 + "\n" + " " * 3 + "\nend"
        )

    def test_refuses_the_text_of_a_code_span_at_its_own_length(self):
        """Every masked character becomes one space, so an offset into the
        masked text is an offset into the body as written."""
        span = "`Closes #11`"
        assert check.prose_only(f"see {span} here") == f"see {' ' * len(span)} here"

    def test_accepts_a_comment_over_several_lines_blanked_with_its_newlines_kept(
        self,
    ):
        """#1181. A comment is masked as the closer masks it, and blanked as a
        fence is: its lines stay lines, so the segments after it are cut where
        they were."""
        body = "Closes #11 <!-- a\nnote -->\nend"
        assert (
            check.prose_only(body) == "Closes #11 " + " " * 6 + "\n" + " " * 8 + "\nend"
        )


class Test_segments:
    def test_accepts_an_ordered_list_item_as_a_segment_of_its_own(self):
        """`1)` opens a block, so the line it starts is cut from the claim above
        it. `1.` would be cut by its full stop anyway; `1)` is cut by the block
        rule alone."""
        text = "Closes #11\n1) #22 is next"
        cut = len("Closes #11\n")
        assert check.segments(text) == [(0, cut), (cut, len(text))]

    def test_refuses_a_cut_where_github_renders_no_block(self):
        """S13 of #664. A list-item shape after a U+2028 mid-line is not a
        block GitHub renders, so it is no cut: `segments` ends a line where GFM
        does."""
        text = f"The parser drops a row{LS}- when the cell is wide"
        assert check.segments(text) == [(0, len(text))]


class Test_claimed_spans:
    def test_accepts_the_digits_of_a_claim_as_its_span(self):
        """The span is the digits, not the keyword: a claim whose keyword ends
        one segment and whose number opens the next is the next segment's."""
        text = "See it. Closes #11"
        start = text.index("11")
        assert check.claimed_spans(text) == [("11", start, start + 2)]

    def test_refuses_a_number_no_keyword_claims(self):
        assert check.claimed_spans("Part of #11, see #22") == []


class Test_read:
    def test_refuses_the_sentence_that_lost_an_issue_with_a_warning(self):
        """PR #162's shape, with neutral numbers. One claim, one loss, one line
        telling the author which is which."""
        claimed, mentioned, warnings = check.read("Closes #11 and #22 — both are done.")
        assert claimed == ["11"]
        assert mentioned == ["22"]
        assert [(k, lost) for k, lost, _ in warnings] == [("11", "22")]

    @pytest.mark.parametrize(
        "body, warning",
        [
            # The form `lib/closing.py`'s comment over `KEYWORDS` names.
            ("Closes #11, #22", ("11", "22")),
            # The row that rules out "a line is a sentence": every body here is
            # wrapped at 88 columns, and #162's `Closes` sentence ran across
            # three lines.
            ("Closes #11 and\n#22 are both done.", ("11", "22")),
            # One warning per unclaimed NUMBER, not per occurrence: the same
            # annotation printed twice reads as two things to fix.
            ("Closes #11 and #22, and #22 again.", ("11", "22")),
            # A link ending `#22` reads as an issue number here, as the mention
            # list already says; excluding a `#N` after a URL character would be
            # a second syntax to be wrong about.
            ("Closes #11, and https://example.com/x#22 has the rest.", ("11", "22")),
            # With two keywords ahead of it, the number the author was reusing
            # is the one beside it; naming the first sends them to the wrong
            # keyword.
            ("Closes #11 and closes #22 and #33", ("22", "33")),
            # `0.9.2` would split the sentence if a full stop alone ended one.
            ("Closes #11 in 0.9.2 and #22 with it.", ("11", "22")),
        ],
        ids=[
            "comma",
            "hard-wrapped",
            "one-number-twice",
            "url-fragment",
            "nearest-claim",
            "version-number",
        ],
    )
    def test_refuses_a_number_beside_a_claim_with_one_warning(self, body, warning):
        """Each spelling of the defect earns one warning, naming the claim the
        author was reusing and the number it lost."""
        assert warned(body) == [warning]

    def test_the_warning_quotes_the_sentence_as_the_author_wrote_it(self):
        """Not the masked copy. A code span blanked out of the quote reads as a
        different sentence, and the author has to recognise their own."""
        body = "Closes #11 and #22 — see `close_issues_on_release.py` for why."
        ((_, _, sentence),) = check.read(body)[2]
        assert "`close_issues_on_release.py`" in sentence

    def test_the_same_number_in_two_sentences_earns_a_warning_each(self):
        """The set is per segment. Two sentences that each lose the number are two
        places the author has to write the keyword."""
        assert warned("Closes #11 and #22. Closes #33 and #22.") == [
            ("11", "22"),
            ("33", "22"),
        ]

    def test_a_fenced_quote_of_the_failure_shape_is_not_an_instance_of_it(self):
        """A body quoting `Closes #1, #2` as an EXAMPLE of the defect must not be
        reported as one. This repository's own documents do exactly that, and its
        bodies quote its documents routinely."""
        body = "The defect looks like this:\n\n```\nCloses #11, #22\n```\n\nDo not write that."
        assert check.read(body) == ([], [], [])

    @pytest.mark.parametrize(
        "body",
        ["see `Closes #11, #22` in the ticket", "A tidy-up with no ticket behind it."],
        ids=["an-inline-span", "no-numbers"],
    )
    def test_accepts_a_body_that_claims_and_mentions_nothing(self, body):
        """An inline span claims nothing and mentions nothing, and a body with no
        numbers says so."""
        assert check.read(body) == ([], [], [])

    def test_the_shapes_the_closer_masks_since_266_are_masked_here_too(self):
        """The patterns are imported, so a widening of the closer's masks is a
        widening here — which is the reason for importing them (#266). Four
        shapes, each holding a body that would otherwise warn or claim: the
        three #266 masked, and the HTML comment #1181 masked, whose keyword and
        number GitHub renders neither, so neither is claimed or mentioned."""
        for body in (
            "~~~\nCloses #11, #22\n~~~\n\nDo not write that.",
            "- the example:\n  ```\n  Closes #11, #22\n  ```\n\nDo not write that.",
            "see ``Closes #11, #22`` in the ticket",
            "<!-- Closes #11, #22 -->\n\nDo not write that.",
        ):
            assert check.read(body) == ([], [], []), body

    def test_a_fence_does_not_splice_the_line_above_it_onto_the_line_below(self):
        """The masking is length-preserving for this reason. Collapsing a fenced
        block to one space would join `Closes #11` to `#22` across it, and invent
        the very warning the fence exists to prevent."""
        body = "Closes #11\n\n```\nsome code\n```\n\n#22 is a different matter."
        assert warned(body) == []

    def test_accepts_a_second_keyword_and_loses_nothing(self):
        claimed, mentioned, warnings = check.read("Closes #11 and closes #22")
        assert claimed == ["11", "22"]
        assert mentioned == []
        assert warnings == []

    @pytest.mark.parametrize(
        "body",
        [
            # A number the body claims elsewhere is claimed, so nothing is lost,
            # wherever else it also appears.
            "Closes #11 and #22 is the other one. This closes #22.",
            "Closes #11. See #22 for the background.",
            "Closes #11\n\n#22 is unrelated.",
            # Consecutive list items carry no blank line between them, so the
            # block rule is the only thing separating them.
            "- Closes #11\n- #22 is next\n",
            "| Closes #11 |\n| #22 |\n",
            "Closes #11. #22 is separate.",
        ],
        ids=[
            "claimed-elsewhere",
            "a-new-sentence",
            "a-blank-line",
            "a-list-item",
            "a-table-row",
            "a-full-stop-after-a-number",
        ],
    )
    def test_accepts_a_number_a_segment_boundary_keeps_apart(self, body):
        """A number after a claim is lost only within one segment: a new
        sentence, a blank line, a list item, a table row or a full stop after a
        number ends it, and a number claimed elsewhere loses nothing."""
        assert warned(body) == []

    @pytest.mark.parametrize("rule", ["---", "***", "___", "==="])
    def test_a_horizontal_rule_ends_the_segment(self, rule):
        """A thematic break and a setext underline are blocks of their own, and
        the space every other marker requires takes all four out of the class. A
        claim above one and an unrelated number below it are not one sentence, and
        warning about them is the false positive this check spends everything to
        avoid."""
        assert warned(f"Closes #11\n{rule}\n#22 is unrelated.") == []

    def test_a_number_before_the_keyword_is_not_the_shape(self):
        """`Part of #11, and this closes #22` is not somebody losing a claim. Only
        a number AFTER the claim is a candidate, and that is where the whole
        false-positive budget goes."""
        claimed, mentioned, warnings = check.read("Part of #11, and this closes #22.")
        assert claimed == ["22"]
        assert mentioned == ["11"]
        assert warnings == []

    def test_an_anchor_is_not_an_issue_number(self):
        """`#L45` and `#heading` need a digit immediately after the hash."""
        assert check.read("Closes #11, see file.py#L45 and the #overview section") == (
            ["11"],
            [],
            [],
        )

    def test_refuses_a_number_glued_to_letters_as_an_issue(self):
        """`#22abc` is no issue number: its digits end at no word boundary, so
        it is neither mentioned nor warned about."""
        _, mentioned, warnings = check.read("Closes #11 and #22abc")
        assert (mentioned, warnings) == ([], [])

    def test_accepts_a_number_written_twice_once_in_its_list(self):
        """The lists are deduplicated in the order the body writes them: a
        number claimed twice is one claim, and one named twice is one
        mention."""
        claimed, mentioned, _ = check.read(
            "Closes #11. Fixes #11. See #22, and #22 again."
        )
        assert claimed == ["11"]
        assert mentioned == ["22"]

    def test_the_document_that_teaches_the_rule_carries_no_instance_of_it(self):
        """`docs/releasing/issues-and-milestones.md` says a body quoting the failing shape
        inside a fence or a code span is not an instance of it. This repository's
        bodies quote its documents routinely, so the section has to hold to that
        everywhere -- a narrative past-tense keyword is still a keyword, and
        `KEYWORDS` carries the past tense of all three verbs."""
        with open(
            os.path.join(ROOT, "docs", "releasing", "issues-and-milestones.md"),
            encoding="utf-8",
        ) as f:
            _, _, warnings = check.read(f.read())
        assert warnings == [], warnings[0][2] if warnings else ""


class Test_report:
    def test_refuses_a_lost_claim_in_a_job_annotation(self):
        """`::warning::` at the start of the line is what makes GitHub render this
        on the job rather than bury it in the log. Dropping the prefix while
        tidying the f-string leaves every other case green."""
        lines = []
        check.report(*check.read("Closes #11 and #22"), out=lines.append)
        annotations = [line for line in lines if line.startswith("::warning::")]
        assert len(annotations) == 1, lines
        assert "#11" in annotations[0] and "#22" in annotations[0]

    def test_escapes_the_sentence_it_quotes_as_the_runner_unescapes_it(self):
        """S1 of #1740. A `%` in the sentence, and a line break the check folds
        away before it prints, cannot make the warning two commands: the
        quoted sentence carries `%25` for each `%` and the line stays one.
        Seen red against the warning printed raw, which left `%0A` for the
        runner to unescape into a line break."""
        lines = []
        check.report(
            *check.read("Closes #11 and #22 at 100%0A::error::forged"),
            out=lines.append,
        )
        (warning,) = [line for line in lines if line.startswith("::warning::")]
        assert "at 100%250A::error::forged" in warning, warning
        assert "\n" not in warning and "%0A" not in warning.replace("%250A", ""), (
            warning
        )

    def test_queues_its_warning_where_the_wrapper_names_a_queue(
        self, monkeypatch, tmp_path
    ):
        """S7 of #1770. With `AGENTIC_WORKFLOW_COMMANDS` naming a file, the
        warning is appended there and not handed to `out`, and the two plain
        lines are. Seen red with the warning passed to `out` as before."""
        queue = tmp_path / "queue"
        queue.write_text("", encoding="utf-8")
        monkeypatch.setenv("AGENTIC_WORKFLOW_COMMANDS", str(queue))
        lines = []
        check.report(*check.read("Closes #11 and #22"), out=lines.append)
        assert len(lines) == 2 and not any(x.startswith("::") for x in lines), lines
        (queued,) = queue.read_text(encoding="utf-8").splitlines()
        assert queued.startswith("::warning::this sentence claims #11"), queued

    def test_the_two_lists_say_what_closes_and_what_does_not(self):
        """The author acts on these two lines. A rename that leaves `read()` alone
        changes what they are told and no case notices."""
        lines = []
        check.report(*check.read("Closes #11 and #22"), out=lines.append)
        assert lines[0] == "claimed (closed when the release reaches `main`): #11"
        assert lines[1] == "mentioned only (nothing closes these): #22"

    def test_accepts_a_clean_body_and_says_so(self):
        """Silence reads as a check that did not run."""
        lines = []
        check.report(*check.read("Closes #11"), out=lines.append)
        assert lines[-1] == "no sentence claims one number and names another beside it"


class Test__short:
    def test_accepts_a_sentence_at_the_limit_whole(self):
        sentence = "x" * 160
        assert check._short(sentence) == sentence

    def test_refuses_a_sentence_past_the_limit_at_its_length(self):
        """Cut to the limit with the ellipsis as its last character."""
        assert check._short("x" * 161) == "x" * 159 + "…"


class Test_main:
    def test_accepts_every_body_at_exit_0(self, tmp_path, capsys):
        """It reports; it never fails a pull request. A check that goes red on
        prose stops a release for a false positive."""
        for body in ("Closes #11 and #22", "", "no numbers here"):
            f = tmp_path / "body.md"
            f.write_text(body, encoding="utf-8")
            assert check.main(["--body-file", str(f)], env={}) == 0
        capsys.readouterr()

    def test_refuses_a_step_that_examined_nothing(self, capsys):
        """No `--body-file` and no `PR_BODY` at all is a misconfigured workflow.
        The alternative is a step that is green having read nothing, which is the
        failure `templates/setup/hygiene.yml`'s own header argues against."""
        assert check.main([], env={}) == 2
        assert "examined nothing" in capsys.readouterr().err


class Test_module:
    @pytest.mark.parametrize(
        "prose",
        [
            # A run of markers that OPENS the line and then carries prose. These
            # are what the whole-line anchor is for, and nothing else here needs
            # it: every other shape below is rejected at the first character, so a
            # case built only from those leaves the anchor unpinned. Measured --
            # dropping `$` from one alternative left all forty-two green.
            "--- not a rule",
            "*** not a rule",
            "___ not a rule",
            "=== not an underline",
            "= x",
            # And the shapes the space requirement rejects, which the four
            # alternatives must not take back.
            "a --- b",
            "--",
            "-x",
            "#22",
            "*bold* x",
        ],
    )
    def test_a_run_of_markers_inside_a_line_is_still_prose(self, prose):
        """The four break alternatives match a WHOLE line only. Widened to match
        anywhere, they would take `#22` at the start of a line back out of the
        segment it belongs to -- which is the defect this module exists to see,
        hard-wrapped."""
        assert check.BLOCK_START.match(prose) is None

    def test_an_empty_body_is_a_body(self):
        """A pull request opened with no description is ordinary, and reporting
        nothing for it is the answer -- not an exit code."""
        assert check.body_from(_args(None), {"PR_BODY": ""}) == ""

    def test_the_environment_is_read_when_no_file_is_given(self):
        assert check.body_from(_args(None), {"PR_BODY": "Closes #11"}) == "Closes #11"

    def test_the_check_imports_the_one_definition_rather_than_restating_it(self):
        """Two lists of what a closing keyword is would drift apart the first time
        either was widened, and widening one of them is precisely the repair this
        issue rejected. Identity, not equality: a copied literal passes an
        equality check on the day it is copied.

        `lib/closing.py` is taken from `sys.modules`, where the check's own load
        through `lib/sibling.py` put it — NOT loaded again by path. A second load builds a second module
        object, and then `KEYWORDS is KEYWORDS` is false for a module that
        imported it correctly. `CLOSING` would still pass, because `re.compile`
        caches by pattern and flags and hands both loads the same object: the two
        regex identities are true whether the import happened or not, and only the
        tuple actually asks the question. Measured here, in this file's first
        run."""
        closing = sys.modules["closing"]
        assert os.path.samefile(
            closing.__file__, os.path.join(ROOT, "lib", "closing.py")
        ), "the check imported some other module of that name"
        assert check.CLOSING is closing.CLOSING
        assert check.KEYWORDS is closing.KEYWORDS
        assert check.HIDDEN is closing.HIDDEN

    def test_the_source_defines_no_keyword_list_of_its_own(self):
        """The identity case above passes for a module that ALSO carries its own
        copy and never uses it. This reads the file."""
        with open(
            os.path.join(ROOT, ".github", "scripts", "issue_claims_check.py"),
            encoding="utf-8",
        ) as f:
            source = f.read()
        body = source.split('"""', 2)[2]
        for spelling in (
            "KEYWORDS = (",
            "CLOSING = re.compile",
            "FENCE = re.compile",
            "COMMENT = re.compile",
            "SPAN = re.compile",
            "HIDDEN = re.compile",
        ):
            assert spelling not in body, (
                f"{spelling!r} is defined here as well as in `lib/closing.py` — "
                "one of the two will be widened alone"
            )


test_census = census_case(TARGET)
