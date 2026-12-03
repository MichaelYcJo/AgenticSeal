"""`.github/scripts/release_readings.py`, one class per function.

#1546: a run's reading stands on the work item's pull request, and the note of
the release that merged the pull request gathers it:

  S10 a comment whose first line is the mark, from the owner, a member or a
      collaborator, is gathered into the note's last block, a fold holding
      each under a link to its comment, by pull request number and then by
      comment time
  S11 where no pull request carries one, the block is one line saying so
  S12 a mark from any other author is left out, and the job log names it with
      its pull request
  S13 a pull request whose comments cannot be read is named in a line after
      the block, and nothing raises
  S14 a note that the readings would carry past GitHub's limit on a release
      body carries each reading as its link alone
  S15 a tag a reading quotes opens or closes no fold of the note

**Nothing here reaches GitHub.** `Pages` stands in for `lib/gitcmd.py#gh`, so
every call the module makes reaches it with the arguments it passed, and a
case can assert that the module asked for nothing but a read.
"""

import json
import os

import cmarkgfm
import pytest
from cmarkgfm.cmark import Options
from conftest import ROOT, census_case
from conftest import load_module as load

TARGET = ".github/scripts/release_readings.py"

# `release_readings.py#MARK`, as `skills/verify/scripts/session_cost.py` writes
# it first in every body it posts. A case that reads the module's own constant
# would pass against any mark, so the line is spelled out here.
MARK = "<!-- agentic-cost-reading -->"
REPO = "example/repo"
SENTENCE = "The run read cheap."
READING = f"{MARK}\n{SENTENCE}\n\n```\nsegment  tokens\n```\n"


def readings():
    return load(
        os.path.join(ROOT, *TARGET.split("/")),
        "agentic_release_readings_for_tests",
    )


class Done:
    """What `lib/gitcmd.py#gh` returns, with the fields the module reads."""

    def __init__(self, code=0, out="", err=""):
        self.returncode, self.stdout, self.stderr = code, out, err


class Pages:
    """The comments each pull request holds, answered as `gh api --paginate`
    answers: each page's JSON array after the last. `pages[number]` is a
    list of pages, or a `Done` for an answer of its own; `calls` holds each
    call's arguments in order."""

    def __init__(self, pages):
        self.pages, self.calls = pages, []

    def __call__(self, *args, **_):
        self.calls.append(args)
        number = int(args[-1].split("/")[-2])
        held = self.pages.get(number, [[]])
        if isinstance(held, Done):
            return held
        return Done(0, "".join(json.dumps(page) for page in held))


def comment(body=READING, who="OWNER", at="2026-12-03T10:00:00Z", url="https://x/1"):
    return {
        "body": body,
        "author_association": who,
        "created_at": at,
        "html_url": url,
    }


def wire(monkeypatch, pages):
    mod = readings()
    stand_in = Pages(pages)
    monkeypatch.setattr(mod.gitcmd, "gh", stand_in)
    return mod, stand_in


def pulls(*numbers):
    return [{"number": n} for n in numbers]


def render(markdown):
    return cmarkgfm.github_flavored_markdown_to_html(
        markdown, options=Options.CMARK_OPT_UNSAFE
    )


class Test_is_reading:
    @pytest.mark.parametrize(
        "body",
        [
            pytest.param(READING, id="a posted reading"),
            pytest.param(f"{MARK}  \nthe rest", id="trailing spaces"),
            pytest.param(f"{MARK}\r\nthe rest", id="a web editor's CRLF"),
            pytest.param(MARK, id="the mark alone"),
        ],
    )
    def test_accepts_a_comment_whose_first_line_is_the_mark(self, body):
        """H1. The first line, trailing whitespace removed, is the mark. Seen
        red with the whole first line left unstripped."""
        assert readings().is_reading({"body": body}) is True

    @pytest.mark.parametrize(
        "body",
        [
            pytest.param(f"a line\n{MARK}\nthe rest", id="the mark second"),
            pytest.param(f" {MARK}\nthe rest", id="the mark indented"),
            pytest.param(f"{MARK} and more\nthe rest", id="more on its line"),
            pytest.param("<!-- agentic-cost-reading-->\nx", id="another spelling"),
            pytest.param("", id="an empty body"),
            pytest.param(None, id="a body that is no text"),
        ],
    )
    def test_refuses_a_comment_whose_first_line_is_anything_else(self, body):
        """H1. No other comment is a reading. Seen red with the comparison
        made against any line of the body."""
        assert readings().is_reading({"body": body}) is False


class Test_comments:
    def test_accepts_every_page_though_gh_writes_them_one_after_another(
        self, monkeypatch
    ):
        """`gh api --paginate` writes each page's array after the last, not
        one merged array. Seen red with the first page decoded alone."""
        mod, stand_in = wire(
            monkeypatch,
            {5: [[comment(url="u1"), comment(url="u2")], [comment(url="u3")]]},
        )
        found, why = mod.comments(REPO, 5)
        assert why is None
        assert [c["html_url"] for c in found] == ["u1", "u2", "u3"]
        assert stand_in.calls == [
            ("api", "--paginate", f"repos/{REPO}/issues/5/comments")
        ], stand_in.calls

    @pytest.mark.parametrize(
        "answer, said",
        [
            pytest.param(Done(1, "", "HTTP 403\n"), "HTTP 403", id="a failed call"),
            pytest.param(Done(2, "", ""), "exit 2", id="a failed call with no words"),
            pytest.param(Done(0, "not json"), "not the JSON", id="not JSON"),
            pytest.param(Done(0, '{"a": 1}'), "not a list", id="not a list"),
        ],
    )
    def test_refuses_comments_that_cannot_be_read_and_says_why(
        self, monkeypatch, answer, said
    ):
        mod, _ = wire(monkeypatch, {5: answer})
        found, why = mod.comments(REPO, 5)
        assert found is None
        assert said in why, why

    def test_a_gh_that_cannot_run_is_a_read_that_failed(self, monkeypatch):
        mod = readings()

        def unrun(*args, **_):
            raise mod.gitcmd.Unrun(["gh"], "`gh` could not be run")

        monkeypatch.setattr(mod.gitcmd, "gh", unrun)
        found, why = mod.comments(REPO, 5)
        assert found is None and "could not be run" in why, why


class Test_gather:
    def test_accepts_a_trusted_authors_reading_by_number_then_time(
        self, monkeypatch, capsys
    ):
        """S10. The owner, a member and a collaborator are gathered; the
        readings stand by pull request number and then the comment's time,
        whatever order the pull requests and the comments came in. A comment
        that is no reading is passed over. Seen red with the sort removed
        and with `MEMBER` left out of the trusted."""
        mod, _ = wire(
            monkeypatch,
            {
                9: [
                    [
                        comment(who="MEMBER", at="2026-12-03T12:00:00Z", url="late"),
                        comment(body="a remark", url="remark"),
                        comment(
                            who="COLLABORATOR", at="2026-12-03T11:00:00Z", url="early"
                        ),
                    ]
                ],
                4: [[comment(url="four")]],
            },
        )
        found = mod.gather(REPO, pulls(9, 4))
        assert [(r.number, r.url) for r in found.readings] == [
            (4, "four"),
            (9, "early"),
            (9, "late"),
        ]
        assert found.unread == [] and found.no_pulls is False
        assert capsys.readouterr().out == ""

    @pytest.mark.parametrize("who", ["CONTRIBUTOR", "NONE", "FIRST_TIMER", None])
    def test_refuses_a_mark_from_another_author_and_names_it(
        self, monkeypatch, capsys, who
    ):
        """S12. Anyone can comment on a public pull request, so the mark from
        any other association is left out, and the job log names the pull
        request, the association and the comment. Seen red with the
        association unchecked."""
        mod, _ = wire(monkeypatch, {7: [[comment(who=who, url="https://x/outside")]]})
        found = mod.gather(REPO, pulls(7))
        assert found.readings == []
        said = capsys.readouterr().out
        assert "#7" in said and repr(who) in said and "https://x/outside" in said, said

    def test_a_pull_request_whose_comments_cannot_be_read_is_named(
        self, monkeypatch, capsys
    ):
        """S13. The read of one pull request failing leaves the rest read,
        names the failing one in the log, and raises nothing."""
        mod, _ = wire(
            monkeypatch,
            {3: Done(1, "", "HTTP 502"), 4: [[comment()]]},
        )
        found = mod.gather(REPO, pulls(3, 4))
        assert [r.number for r in found.readings] == [4]
        assert found.unread == [3]
        assert "#3" in capsys.readouterr().out

    def test_pull_requests_that_could_not_be_read_ask_for_nothing(self, monkeypatch):
        """`merged_pulls` returned None: no comment is asked for, and the
        result says the pull requests were unread."""
        mod, stand_in = wire(monkeypatch, {})
        found = mod.gather(REPO, None)
        assert found.no_pulls is True and found.readings == []
        assert stand_in.calls == []

    def test_every_call_is_a_read(self, monkeypatch):
        """The dry run writes nothing because the gathering only reads: each
        call is `gh api --paginate <path>` with no method and no field."""
        mod, stand_in = wire(monkeypatch, {1: [[comment()]], 2: [[]]})
        mod.gather(REPO, pulls(1, 2))
        for call in stand_in.calls:
            assert call[:2] == ("api", "--paginate") and len(call) == 3, call


class Test_as_text:
    def test_refuses_a_tag_outside_a_code_span_and_a_fence(self):
        """S15. `<details>` and `</details>` in prose become `&lt;...`, so
        they open and close no fold; the same tags inside a code span and
        inside a fenced block stay as they are, since a renderer draws them as
        code. Seen red with the escape removed."""
        body = (
            f"{MARK}\nA <details> tag and `<details>` here.\n\n"
            "```\n</details>\n```\n\nAnd </details> after.\n"
        )
        text = readings().as_text(body)
        assert text.splitlines()[0] == MARK
        assert "A &lt;details> tag and `<details>` here." in text
        assert "```\n</details>\n```" in text
        assert "And &lt;/details> after." in text

    def test_an_unclosed_html_comment_hides_nothing_below_it(self):
        """A `<!--` with no end would hide the rest of the note from a
        renderer, so it is escaped like any tag."""
        text = readings().as_text(f"{MARK}\nprose <!-- never closed\nmore\n")
        assert "&lt;!-- never closed" in text

    def test_accepts_the_first_line_as_it_is(self):
        assert readings().as_text(f"{MARK}\r\nbody\r\n").startswith(f"{MARK}\r\n")

    def test_a_fence_that_never_closes_is_escaped_whole(self):
        """No fenced block ends, so none is kept; a `<` below it is escaped,
        which shows `&lt;` inside what a renderer draws as code and opens
        nothing."""
        text = readings().as_text(f"{MARK}\n```\n<details>\n")
        assert "&lt;details>" in text


def found_of(mod, *numbers, unread=(), no_pulls=False):
    return mod.Gathered(
        [
            mod.Reading(n, f"https://x/{n}", f"2026-12-03T10:0{n}:00Z", READING)
            for n in numbers
        ],
        list(unread),
        no_pulls,
    )


class Test_block:
    def test_none_stands_as_one_line(self):
        """S11."""
        mod = readings()
        assert mod.block(mod.Gathered([], [], False)) == (
            "📏 No pull request of this release carries a reading."
        )

    def test_accepts_readings_as_a_fold_counted_in_its_summary(self):
        """H3. The fold's summary names the count, and each reading is a link
        to its comment followed by its body. Seen red with the count not
        computed."""
        mod = readings()
        text = mod.block(found_of(mod, 3, 4))
        assert text == (
            "<details>\n"
            "<summary>📏 Readings — what each work item's run cost (2)</summary>\n\n"
            f"[#3](https://x/3)\n\n{READING.strip()}\n\n"
            f"[#4](https://x/4)\n\n{READING.strip()}\n\n"
            "</details>"
        ), text

    def test_the_fold_is_one_html_block_and_the_readings_are_markdown(self):
        """The blank line after the summary makes what follows Markdown: the
        link is a link and the fenced reading is code, inside one `details`."""
        mod = readings()
        html = render(mod.block(found_of(mod, 3)))
        assert html.count("<details>") == 1 and html.count("</details>") == 1, html
        assert '<a href="https://x/3">#3</a>' in html, html
        assert "<pre><code>segment  tokens" in html, html

    def test_a_tag_a_reading_quotes_opens_no_second_fold(self):
        """S15 at the block: a reading whose prose holds both tags adds
        no `details` to the rendered note."""
        mod = readings()
        found = mod.Gathered(
            [
                mod.Reading(
                    3, "https://x/3", "t", f"{MARK}\nA </details><details> in prose\n"
                )
            ],
            [],
            False,
        )
        html = render(mod.block(found))
        assert html.count("<details>") == 1 and html.count("</details>") == 1, html

    def test_a_line_names_the_pull_requests_that_could_not_be_read(self):
        """S13."""
        mod = readings()
        text = mod.block(found_of(mod, 3, unread=[5, 6]))
        assert text.endswith(
            "\n\n📏 The comments of #5, #6 could not be read, so a reading "
            "there is not in this note."
        ), text
        assert mod.block(mod.Gathered([], [5], False)).startswith(
            "📏 No pull request of this release carries a reading.\n\n"
        )

    def test_unread_pull_requests_say_so_after_the_block(self):
        """The pull requests themselves could not be read: the block says
        none stands, and a line after it says why."""
        mod = readings()
        assert mod.block(mod.Gathered([], [], True)) == (
            "📏 No pull request of this release carries a reading.\n\n"
            "📏 The pull requests of this release could not be read, so no "
            "reading was gathered."
        )

    def test_refuses_the_whole_fold_where_the_room_is_short(self):
        """S14. Where the whole fold is longer than the room the note has
        left, each reading is its link alone, in the same fold with the same
        count; one that fits is whole. Seen red with the room not read."""
        mod = readings()
        found = found_of(mod, 3, 4)
        whole = mod.block(found)
        assert mod.block(found, room=len(whole)) == whole
        links = mod.block(found, room=len(whole) - 1)
        assert links == (
            "<details>\n"
            "<summary>📏 Readings — what each work item's run cost (2)</summary>\n\n"
            "- [#3](https://x/3)\n- [#4](https://x/4)\n\n"
            "</details>"
        ), links
        assert SENTENCE not in links


class Test_place:
    def test_accepts_the_block_as_the_notes_last(self):
        mod = readings()
        found = mod.Gathered([], [], False)
        assert mod.place("the note", found) == f"the note\n\n{mod.NO_READING}"

    def test_refuses_the_whole_fold_for_a_note_near_the_limit(self):
        """S14 through `place`: the room is the limit less the note and the
        blank line before the block. A note that leaves room for the whole
        fold gets it; one a character shorter of room gets the links."""
        mod = readings()
        found = found_of(mod, 3, 4)
        whole = mod.block(found)
        short = "x" * (mod.BODY_LIMIT - len(whole) - 2)
        assert mod.place(short, found).endswith(whole)
        assert len(mod.place(short, found)) == mod.BODY_LIMIT
        longer = short + "x"
        placed = mod.place(longer, found)
        assert SENTENCE not in placed and "- [#3](https://x/3)" in placed, placed[-300:]

    def test_the_limit_is_githubs(self):
        assert readings().BODY_LIMIT == 125_000


test_census = census_case(TARGET)
