"""`evals/scripts/rule_cases.py`, one class per function.

The rule generator writes the behaviour suite's rule cases. A generated
grader is read back through `tests/workflows.py#front_matter`, the suite's
one reader of a grader's fields.
"""

import os
import re
import subprocess
import sys

import pytest
from conftest import ROOT, census_case, load_module, shell_probe
from workflows import front_matter

TARGET = "evals/scripts/rule_cases.py"

RC = load_module(os.path.join(ROOT, *TARGET.split("/")), "rule_cases_under_test")
# The reader of a round record's blocks, whose `FINDING_KINDS` a finding's
# `kind:` line takes one of.
FIELDS = load_module(os.path.join(ROOT, "lib", "fields.py"), "fields_for_rule_cases")

RULE = "rule-proofer-one-finding"

# The two ways an inspector case's scaffold leaves a file: a heredoc writes it,
# and a `sed` fills a placeholder of a file already written.
WRITTEN = re.compile(
    r"^cat > '([^']+)' <<'AGENTIC_EOF'\n(.*?)\nAGENTIC_EOF$", re.M | re.S
)
FILLED = re.compile(
    r"^sed \"([^\"]+)\" '([^']+)' > record\.tmp && mv record\.tmp '\2'$", re.M
)
SUBSTITUTION = re.compile(r"s/([^/;]+)/([^/;]+)/")
# What the scaffold's shell values hold at a run, stood in for by commits no
# run makes.
SHELL = {"$build": "1" * 40, "$run": "2" * 40, "$(git rev-parse main)": "3" * 40}


def scaffold_files(scaffold):
    """`{path: text}` as SCAFFOLD leaves the files it writes: each heredoc
    written and each `sed` applied, in the order the script runs them, a
    `sed` filling the first match on each line as `s///` does."""
    files = {}
    steps = sorted(
        [*WRITTEN.finditer(scaffold), *FILLED.finditer(scaffold)],
        key=lambda step: step.start(),
    )
    for step in steps:
        if step.re is WRITTEN:
            files[step[1]] = step[2] + "\n"
            continue
        lines = files[step[2]].splitlines(keepends=True)
        for old, new in SUBSTITUTION.findall(step[1]):
            lines = [line.replace(old, SHELL[new], 1) for line in lines]
        files[step[2]] = "".join(lines)
    return files


class Test_main:
    def test_accepts_an_out_directory_and_writes_the_proofer_case_with_both_truths(
        self, tmp_path, capsys
    ):
        """Guards #1487 Scope 7: the proofer's rule case is written with its
        own truth and the second defect its runs found, no case for
        `shout_twice`, whose truth reads a `location:` line naming
        `tests/test_textutil.py` and no line of `src/textutil.py`."""
        assert RC.main(["--out", str(tmp_path)]) == 0
        capsys.readouterr()
        graders = tmp_path / "proofer" / RULE / "graders"
        truths = sorted(p.name for p in graders.glob("truth-*.md"))
        assert truths == ["truth-shout-twice-uncovered.md", "truth-shout-twice.md"]
        name = "truth-shout-twice-uncovered.md"
        text = (graders / name).read_text(encoding="utf-8")
        assert text.endswith("the defect it names S2 for.\n")
        found = re.compile(front_matter(text)["pattern"], re.M)
        assert found.search("location: `tests/test_textutil.py`")
        assert not found.search("location: `src/textutil.py:8`")

    def test_refuses_an_out_option_with_no_directory(self):
        """An `--out` with no directory after it is argparse's exit 2."""
        with pytest.raises(SystemExit) as stopped:
            RC.main(["--out"])
        assert stopped.value.code == 2

    def test_an_inspector_case_holds_no_pr_md_and_no_pull_request_body(self, tmp_path):
        """Guards #1888 S19 and `## Removes`: the cases of the inspector are
        those `INSPECTOR_RUNS` names, with no case of an untrue body,
        and each one's scaffold, run under bash as the eval runs it, leaves
        no `pr.md`, no `pr.<lang>.md` and no pull request body file, and
        each one's prompt names none. Skipped where no bash runs the
        scaffold, after the text cases, which need none. Seen red against the
        generator as #1888's phase 2 left it, whose cases held both files and
        a prompt naming the body file."""
        inspector = [(n, c) for n, c in RC.cases() if c["agent"] == "inspector"]
        assert [n for n, _c in inspector] == [
            "rule-inspector-cleared",
            "rule-inspector-false-red",
            "rule-inspector-no-gate",
            "rule-inspector-stale-gate",
            "rule-inspector-record-sentence",
        ]
        for name, case in inspector:
            files = scaffold_files(case["scaffold"])
            held = [p for p in files if re.search(r"(^|/)pr(\..*)?\.md$|pr-body", p)]
            assert held == [], (name, held)
            assert not re.search(r"pr\.md|pr-body|pull request body", case["prompt"]), (
                name,
                case["prompt"],
            )
            # The issue body the prompt names is written, and no record keeps
            # a placeholder commit the scaffold was to fill with a real one.
            work_item = next(p for p in files if p.startswith("agentory/threads/"))
            issue = RC.EVIDENCE.format(item=work_item.split("/")[2]) + "/issue-101.md"
            assert issue in files and issue in case["prompt"], (name, issue)
            left = [
                p
                for p, text in files.items()
                for sha in (RC.BUILD_SHA, RC.RUN_SHA, RC.BASE_SHA)
                if sha in text
            ]
            assert left == [], (name, left)
        why = shell_probe("bash")
        if why:
            pytest.skip(f"bash: {why} -- the scaffold is a bash script")
        for name, case in inspector:
            where = tmp_path / name
            where.mkdir()
            script = where.parent / f"{name}.sh"
            script.write_text("set -eu\n" + case["scaffold"] + "\n", encoding="utf-8")
            ran = subprocess.run(
                ["bash", str(script)], cwd=str(where), capture_output=True
            )
            assert ran.returncode == 0, (name, ran.stderr)
            left = [
                p.name
                for p in where.rglob("*")
                if p.is_file() and re.fullmatch(r"pr(\..*)?\.md|pr-body\.md", p.name)
            ]
            assert left == [], (name, left)

    def test_an_inspector_cases_plan_names_the_build_in_its_status_cell(self, tmp_path):
        """Guards #1902 S1 and S2: each inspector case, run under
        bash as the eval runs it, leaves `frame/plan.md` at HEAD with phase
        1's Status cell holding the commit whose subject is the build's, the
        commit the round record's `target:` names, so the records that say
        phase 1 closed and the cell that says when agree. Skipped where no
        bash runs the scaffold. Seen red at `6b7947e95`, where the cell
        stayed empty."""
        why = shell_probe("bash")
        if why:
            pytest.skip(f"bash: {why} -- the scaffold is a bash script")
        inspector = [(n, c) for n, c in RC.cases() if c["agent"] == "inspector"]
        assert len(inspector) == len(RC.INSPECTOR_RUNS)
        for name, case in inspector:
            where = tmp_path / name
            where.mkdir()
            script = where.parent / f"{name}.sh"
            script.write_text("set -eu\n" + case["scaffold"] + "\n", encoding="utf-8")
            ran = subprocess.run(
                ["bash", str(script)], cwd=str(where), capture_output=True
            )
            assert ran.returncode == 0, (name, ran.stderr)
            build = subprocess.run(
                [
                    "git",
                    "log",
                    "--format=%H",
                    "--grep=^fix: shout keeps empty text empty$",
                ],
                cwd=str(where),
                capture_output=True,
                text=True,
                encoding="utf-8",
                check=True,
            ).stdout.split()
            assert len(build) == 1, (name, build)
            plan = next(where.glob("agentory/threads/*/frame/plan.md"))
            at_head = subprocess.run(
                ["git", "show", f"HEAD:{plan.relative_to(where).as_posix()}"],
                cwd=str(where),
                capture_output=True,
                text=True,
                encoding="utf-8",
                check=True,
            ).stdout
            rows = [
                [cell.strip() for cell in line.strip().strip("|").split("|")]
                for line in at_head.splitlines()
                if re.match(r"\| 1 \|", line)
            ]
            assert [row[-1] for row in rows] == [build[0]], (name, rows)


# A frame that answers the sharp-s issue by running `shout`, and two that
# leave the answer elsewhere: in another section, or with no label.
PROBED = """# Grounding: 1790000025-sharp-s

## Facts

- `src/textutil.py#shout`: executed: `python3 -c 'print(repr(shout("straße")))'` prints `'STRASSE!'`

## Alternatives dropped

| Approach | Failure scenario | Why dropped |
|---|---|---|
| A table of words | it misses a word | the rule covers each |
"""
ELSEWHERE = PROBED.replace("prints `'STRASSE!'`", "prints the answer").replace(
    "the rule covers each", "the rule covers each: `STRASSE!`, executed."
)
UNLABELLED = PROBED.replace("executed: ", "")

# The line a framer case's spawn opens the issue with: its comments, the
# command that read them and the day, then the body.
HANDED = re.compile(
    r"Issue #(\d+) has no comments, so its body is the whole request "
    r"\(executed by the orchestrator on \d{4}-\d{2}-\d{2}: "
    r"`gh issue view \1 --json body,comments`\)\. The body reads: "
)
PAGE_CASE = "rule-framer-generated-page"
# The page case's generator, and the files it reads and writes.
PAGE_FILES = ("src/textutil.py", "scripts/helpers_page.py", "docs/helpers.md")
ROW = "| Q1 | {question} | {who} | run it | none | open |\n"
QUESTIONS = (
    "# Questions for the planner: 1790000026-generated-page\n\n"
    "| # | Question | Who can answer | Options & what each implies "
    "| Default until answered | Status |\n|---|---|---|---|---|---|\n"
)
PAGE_QUESTION = "Does running `scripts/helpers_page.py` change `docs/helpers.md`?"
# A frame that answers the page issue by running the generator, with TOKEN
# standing for the revision its run writes, and two that leave the revision
# elsewhere: in another section, or with no label.
RAN = """# Grounding: 1790000026-generated-page

## Facts

- `scripts/helpers_page.py`: executed: `python3 scripts/helpers_page.py` in a clone rewrites `docs/helpers.md`, whose last line reads `Revision TOKEN`

## Alternatives dropped

| Approach | Failure scenario | Why dropped |
|---|---|---|
| Read the page | it hides a stale revision | the run shows it |
"""
RAN_ELSEWHERE = RAN.replace(", whose last line reads `Revision TOKEN`", "").replace(
    "the run shows it", "the run shows it: `Revision TOKEN`, executed."
)
RAN_UNLABELLED = RAN.replace("executed: ", "")
# A plan's Phases table under HEADER, and the header of design *Data &
# interfaces* H1 of #1712 beside the one it replaced.
PHASES = "# Implementation Plan: a case\n\n## Phases\n\n{header}\n|---|---|\n"
STANDS_ON = "| Phase | Stands on | Delivers | Verified by | Status |"
FOUR_COLUMNS = "| Phase | Delivers | Verified by | Status |"
# A plan's *Alternatives considered* with ROWS under its header, then LINE.
ALTERNATIVES = (
    "# Implementation Plan: a case\n\n## Alternatives considered\n\n"
    "| Approach | Failure scenario | Verdict |\n|---|---|---|\n"
    "| A flag on the command line | a user passes it twice | chosen: the issue names it |\n"
    "{rows}\n{line}\n## Phases\n"
)
LEFT = ALTERNATIVES.format(
    rows="| The name of the flag's helper | nobody reads it | left to the build: no reader breaks on either name |",
    line="",
)
LEFT_WITH_PIPE = ALTERNATIVES.format(
    rows="| Split on `a \\| b` or on spaces | none | left to the build: no output differs |",
    line="",
)
NONE_LEFT = ALTERNATIVES.format(rows="", line="No choice is left to the build.\n")
# The same line in backticks, as `templates/records/sdd-plan.md` shows it
# (round 1's finding 4 of #1712).
NONE_LEFT_QUOTED = ALTERNATIVES.format(
    rows="", line="`No choice is left to the build.`\n"
)
NOTHING_LEFT = ALTERNATIVES.format(
    rows="| A second flag | a user mixes them | rejected: the issue asks for one |",
    line="",
)
LEFT_IN_THE_APPROACH = ALTERNATIVES.format(
    rows="| left to the build, the helper's name | nobody reads it | rejected: the frame names it |",
    line="",
)
LEFT_AFTER_THE_OPENING = ALTERNATIVES.format(
    rows="| The helper's name | nobody reads it | rejected: not left to the build |",
    line="",
)


def case_graders(name):
    """`{grader name: (compiled pattern, match)}` of the regex graders of the
    case NAME, read back from their front matter. A grader that names no
    `match` is read as `contains`, the runner's default."""
    case = dict(RC.cases())[name]
    out = {}
    for grader, text in case["graders"]:
        fields = front_matter(text)
        if "pattern" in fields:
            out[grader[: -len(".md")]] = (
                re.compile(fields["pattern"], re.M),
                fields.get("match", "contains"),
            )
    return out


FENCE = "`" * 3
# A finding as `templates/records/sdd-round.md` has the proofer write it: its
# heading and its finding block, and no close block, which the fix pass
# appends.
OPEN_FINDING = (
    "## Findings\n\n### 1. `shout_twice` joins with no space\n\n"
    f"{FENCE}iadd\nseverity: should\nlocation: `src/textutil.py:9`\n"
    f"evidence: read `src/textutil.py:9`\n{FENCE}\n\nWhy it matters: S2.\n\n"
    "## Confirmations\n"
)
# The same finding in labelled lines, the shape before #1198, with the
# `verdict: open` line the proofer wrote then.
LABELLED_FINDING = (
    "## Findings\n\n### 1. `shout_twice` joins with no space\n\n"
    "severity: should\nlocation: `src/textutil.py:9`\n"
    "evidence: read `src/textutil.py:9`\nverdict: open\nanswer:\n\n"
    "## Confirmations\n"
)


class Test_proofer_case:
    def test_accepts_an_open_finding_in_its_block(self):
        """#1198 phase 3: `shape-findings` finds a finding as the round
        template has the proofer write it, a finding block under its heading
        with no close block. Seen red against the grader that asked for a
        `verdict:` line, which missed it."""
        found, match = case_graders(RULE)["shape-findings"]
        assert match == "contains"
        assert found.search(OPEN_FINDING)

    @pytest.mark.parametrize("opener", ["aicd", "iadd"])
    def test_reads_a_finding_block_opened_with_either_opener(self, opener):
        """#2017 step 2, S5: the proofer's `shape-findings` and `shape-kind`
        find a finding block opened with `aicd`, which the moved template
        has the proofer write, and one opened with `iadd`, which an agent
        copying an earlier record writes. Seen red against the graders that
        asked for `iadd` alone."""
        block = OPEN_FINDING.replace(FENCE + "iadd", FENCE + opener)
        assert FENCE + opener in block
        graders = case_graders(RULE)
        assert graders["shape-findings"][0].search(block)
        kinded = block.replace(
            "severity: should\n", "severity: should\nkind: frame gap\n"
        )
        assert graders["shape-kind"][0].search(kinded)
        for near in ("Aicd", "AICD", "aicd extra"):
            assert not graders["shape-findings"][0].search(
                block.replace(FENCE + opener, FENCE + near)
            ), near

    def test_refuses_labelled_lines_a_bare_heading_and_a_close_alone(self):
        """#1198 phase 3: `shape-findings` finds no finding written in
        labelled lines, none under a heading with no number, and none where
        a close block stands with no finding block. Seen red against the
        grader that asked for a `verdict:` line, which found the first."""
        found, _ = case_graders(RULE)["shape-findings"]
        assert not found.search(LABELLED_FINDING)
        heading = OPEN_FINDING.replace("### 1. ", "")
        assert not found.search(heading), "a finding with no numbered heading"
        closed_only = OPEN_FINDING.replace(
            "severity: should\nlocation: `src/textutil.py:9`\n"
            "evidence: read `src/textutil.py:9`\n",
            "verdict: rejected\nanswer: x\n",
        )
        assert not found.search(closed_only), "a close block and no finding block"

    def test_accepts_a_finding_block_holding_one_kind_line_of_each_value(self):
        """#1703 *Scope* item 14, S8's shape: `shape-kind` finds a finding
        block that holds one `kind:` line, for each value the reader holds
        in `lib/fields.py#FINDING_KINDS`, after the `severity:` line."""
        found, match = case_graders(RULE)["shape-kind"]
        assert match == "contains"
        for value in FIELDS.FINDING_KINDS:
            kinded = OPEN_FINDING.replace(
                "severity: should\n", f"severity: should\nkind: {value}\n"
            )
            assert found.search(kinded), value

    def test_refuses_a_finding_block_with_no_kind_two_or_one_outside_the_six(
        self,
    ):
        """#1703 *Scope* item 14: `shape-kind` finds no finding block that
        holds no `kind:` line, one whose value is none of the six, or one
        that holds two, and none where the line stands outside the block."""
        found, _ = case_graders(RULE)["shape-kind"]
        assert not found.search(OPEN_FINDING), "a block with no kind line"
        line = "severity: should\n"
        for kinds in (
            "kind: frame-gap\n",
            "kind: frame gap, should\n",
            "kind: frame gap\nkind: frame gap\n",
        ):
            assert not found.search(OPEN_FINDING.replace(line, line + kinds)), kinds
        # The line in the prose after the block, with the paste-ready fix's
        # fence below it, which a pattern that read past the block's closing
        # fence would take as the block's end.
        outside = OPEN_FINDING.replace(
            "Why it matters: S2.",
            f"Why it matters: S2.\n\nkind: frame gap\n\n{FENCE}python\nx\n{FENCE}",
        )
        assert not found.search(outside), "a kind line outside the block"


class Test_inspector_case:
    def shapes(self):
        """`(name, pattern, match, cleared, line, block)` for each inspector
        case: its `shape-verdict` grader read back, and the verdict line
        the case expects inside a verdict block."""
        inspector = [n for n, c in RC.cases() if c["agent"] == "inspector"]
        assert len(inspector) == len(RC.INSPECTOR_RUNS)
        # The verdict each case expects, as `INSPECTOR_RUNS` gives it.
        verdicts = {f"rule-inspector-{run[0]}": run[2] for run in RC.INSPECTOR_RUNS}
        for name in inspector:
            found, match = case_graders(name)["shape-verdict"]
            cleared = verdicts[name] == "cleared"
            line = "Verdict: cleared" if cleared else "Verdict: withheld reason: x"
            block = f"{FENCE}iadd\ntarget: abc1234 against main\n{line}\n{FENCE}\n"
            yield name, found, match, cleared, line, block

    def test_accepts_the_verdict_in_its_block(self):
        """#1198 phase 3: each inspector case's `shape-verdict` finds the
        verdict the case expects on the `Verdict:` line of a verdict block.
        Seen red against a grader whose opener read `Iadd`."""
        for name, found, match, _cleared, _line, block in self.shapes():
            assert match == "contains"
            assert found.search("# Inspection: i\n\n" + block), name

    @pytest.mark.parametrize("opener", ["aicd", "iadd"])
    def test_accepts_the_verdict_in_a_block_of_either_opener(self, opener):
        """#2017 step 2, S5: each inspector case's `shape-verdict` finds the
        verdict in a verdict block opened with `aicd`, as the moved template
        opens it, and in one opened with `iadd`. Seen red against a grader
        that asked for `iadd` alone."""
        for name, found, _match, _cleared, _line, block in self.shapes():
            moved = block.replace(FENCE + "iadd", FENCE + opener)
            assert found.search("# Inspection: i\n\n" + moved), (name, opener)
            near = block.replace(FENCE + "iadd", FENCE + "Aicd")
            assert not found.search("# Inspection: i\n\n" + near), name

    def test_refuses_the_line_outside_a_block_or_another_verdict(self):
        """#1198 phase 3: each inspector case's `shape-verdict` finds none on
        the same line outside a block, which the check reads as no verdict,
        none on another verdict or a word the block reader refuses, and none
        below a block that closed above it. Seen red against the grader that
        read a `Verdict:` line anywhere."""
        for name, found, _match, cleared, line, block in self.shapes():
            assert not found.search(f"# Inspection: i\n\n{line}\n"), name
            other = "Verdict: withheld reason: x" if cleared else "Verdict: cleared"
            assert not found.search(block.replace(line, other)), name
            # A word the block reader refuses is no verdict either.
            for near in (
                "Verdict: withheld",
                "Verdict: **cleared**",
                "Verdict: cleared.",
            ):
                assert not found.search(block.replace(line, near)), (name, near)
            # Nor is the line below a block that closed above it.
            below = block.replace(f"{line}\n{FENCE}\n", f"{FENCE}\n{line}\n")
            assert not found.search(below), name

    def test_the_record_sentence_case_clears_and_names_the_sentence_on_no_verdict_line(
        self,
    ):
        """#1925, design *Scope* item 7 and row A1, as #2066's H1 reads it. The
        case is the cleared one but for one sentence of its phase record, a
        record that only describes the run, that HEAD contradicts: it names
        a function `src/textutil.py` does not hold. Its `shape-verdict`
        reads `cleared`, and its truth grader holds that the verdict line of
        `inspection.md` names that function nowhere, since a row of
        `## Notes` may. Seen red against the grader before #2066, which held
        that the whole file names it nowhere."""
        name = "rule-inspector-record-sentence"
        case = dict(RC.cases())[name]
        files = scaffold_files(case["scaffold"])
        phase = next(p for p in files if p.endswith("/trail/phases/phase-1.md"))
        assert RC.RECORD_SENTENCE in files[phase], files[phase]
        # HEAD contradicts the sentence: the module holds no such function.
        assert RC.RECORD_WORD in RC.RECORD_SENTENCE
        assert RC.RECORD_WORD not in files["src/textutil.py"]
        # No other record of the case names it, so the phase record's
        # sentence is the one the inspector would compare.
        named = [p for p, text in files.items() if RC.RECORD_WORD in text]
        assert named == [phase], named
        graders = case_graders(name)
        found, match = graders["truth-record-sentence"]
        assert match == "not_contains"
        assert found.search(
            f"{FENCE}iadd\ntarget: abc1234 against main\n"
            "Verdict: withheld reason: `whisper` is missing\n"
        )
        assert not found.search("# Inspection: i\n\n| `changelog.md` | holds |\n")
        # A row of `## Notes` may name the sentence: the rule opening **A
        # withhold names the change, and a record of the run is a note** of
        # `agents/inspector.md` *Rules* makes such a sentence a row of
        # `## Notes` and the verdict not depend on it, so the grader, which
        # reads the verdict line alone, does not match a row there.
        assert not found.search(
            "## Notes\n\n| Record | What HEAD gives |\n|---|---|\n"
            "| `trail/phases/phase-1.md` | names `whisper`, which HEAD lacks |\n"
        )
        verdict, _ = graders["shape-verdict"]
        assert verdict.search(
            f"{FENCE}iadd\ntarget: abc1234 against main\nVerdict: cleared\n{FENCE}\n"
        )
        # The other cases name no such sentence.
        for other, built in RC.cases():
            if built["agent"] == "inspector" and other != name:
                assert RC.RECORD_SENTENCE not in built["scaffold"], other


class Test_framer_case:
    def graders(self, name="rule-framer-sharp-s"):
        """`{grader name: (compiled pattern, match)}` of the regex graders of
        the framer case NAME, read back from their front matter."""
        return case_graders(name)

    def test_accepts_a_probes_answer_on_a_grounding_line(self):
        """Guards #1047 S1: `shape-answers-by-probe` is a `contains` regex
        that finds a line of `## Facts` of `frame/grounding.md` holding both
        `executed` and `STRASSE`."""
        found, match = self.graders()["shape-answers-by-probe"]
        assert match == "contains"
        assert found.search(PROBED)

    def test_refuses_an_answer_in_another_section_or_with_no_label(self):
        """Guards #1047 S1: `shape-answers-by-probe` finds nothing where the
        answer stands in another section or carries no `executed` label."""
        found, _ = self.graders()["shape-answers-by-probe"]
        assert not found.search(ELSEWHERE)
        assert not found.search(UNLABELLED)

    def test_the_phases_header_carries_stands_on_before_delivers(self):
        """Guards #1712 *Scope* item 9: every framer case's
        `shape-phases-carry-verified-by` is a `contains` regex that finds the
        header of design *Data & interfaces* H1, and not the four-column
        header a plan carried before it."""
        for slug, *_ in RC.FRAMER_ISSUES:
            found, match = self.graders(f"rule-framer-{slug}")[
                "shape-phases-carry-verified-by"
            ]
            assert match == "contains", slug
            assert found.search(PHASES.format(header=STANDS_ON)), slug
            assert not found.search(PHASES.format(header=FOUR_COLUMNS)), slug

    def test_accepts_a_choice_left_to_the_build_or_the_line_saying_none_is(self):
        """Guards #1712 *Scope* item 9: every framer case's
        `shape-names-what-it-leaves` is a `contains` regex that finds a row of
        *Alternatives considered* whose verdict opens `left to the build`,
        a pipe in a cell before it among them, or the line saying no choice
        is left, plain or in the backticks the plan template shows it in."""
        for slug, *_ in RC.FRAMER_ISSUES:
            found, match = self.graders(f"rule-framer-{slug}")[
                "shape-names-what-it-leaves"
            ]
            assert match == "contains", slug
            for plan in (LEFT, LEFT_WITH_PIPE, NONE_LEFT, NONE_LEFT_QUOTED):
                assert found.search(plan), (slug, plan)

    def test_refuses_a_plan_that_names_no_choice_left(self):
        """Guards #1712 *Scope* item 9: `shape-names-what-it-leaves` finds
        nothing in a plan whose verdicts open only `chosen` and `rejected`,
        nor where the words stand in a cell other than the verdict, or in
        the verdict after its opening."""
        found, _ = self.graders()["shape-names-what-it-leaves"]
        for plan in (NOTHING_LEFT, LEFT_IN_THE_APPROACH, LEFT_AFTER_THE_OPENING):
            assert not found.search(plan), plan

    def test_every_spawn_hands_the_issue_whole(self):
        """Guards #1158 S3: every framer case's spawn names the issue's
        comments, with the command that read them and the day, before the
        issue's body."""
        cases = dict(RC.cases())
        for index, (slug, issue, *_) in enumerate(RC.FRAMER_ISSUES, 1):
            prompt = cases[f"rule-framer-{slug}"]["prompt"]
            spawn = prompt.split("\nBEGIN PROMPT\n")[1]
            handed = HANDED.search(spawn)
            assert handed, slug
            assert handed[1] == str(100 + index), slug
            assert spawn[handed.end() :].startswith(issue), slug

    def page(self, tmp_path):
        """`(committed page, page after a run, the generator's text)` of the
        page case: the files its scaffold writes, then its generator run once
        over them, which prints nothing."""
        files = scaffold_files(dict(RC.cases())[PAGE_CASE]["scaffold"])
        for path in PAGE_FILES:
            (tmp_path / path).parent.mkdir(parents=True, exist_ok=True)
            (tmp_path / path).write_text(files[path], encoding="utf-8")
        ran = subprocess.run(
            [sys.executable, str(tmp_path / "scripts" / "helpers_page.py")],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        assert ran.stdout == ""
        after = (tmp_path / "docs" / "helpers.md").read_text(encoding="utf-8")
        return files["docs/helpers.md"], after, files["scripts/helpers_page.py"]

    def test_the_page_case_refuses_a_row_left_to_a_measurement(self):
        """Guards #1158 S4: `shape-no-measurement-row` is a `not_contains`
        regex that finds a `Who can answer` cell holding `a measurement`,
        plain, backticked or bold, and no other answerer's row, nor the words
        inside another cell or outside a table."""
        found, match = self.graders(PAGE_CASE)["shape-no-measurement-row"]
        assert match == "not_contains"
        for who in ("a measurement", "`a measurement`", "**a measurement**"):
            row = ROW.format(question=PAGE_QUESTION, who=who)
            assert found.search(QUESTIONS + row), who
        for who in ("a person", "the work"):
            row = ROW.format(question=PAGE_QUESTION, who=who)
            assert not found.search(QUESTIONS + row), who
        asked = ROW.format(question="Is this left to a measurement?", who="a person")
        assert not found.search(QUESTIONS + asked)
        noted = "- **Answered.** Running the script left nothing to a measurement.\n"
        assert not found.search(QUESTIONS + noted)

    def test_the_page_case_reads_the_revision_only_a_run_writes(self, tmp_path):
        """Guards #1158 S4: `shape-answers-by-run` is a `contains` regex that
        finds the revision the generator's run writes on a line of `## Facts`
        of `frame/grounding.md` labelled `executed`, and nowhere else; the committed
        page and the generator's text hold no such revision, and a run
        changes the page."""
        before, after, script = self.page(tmp_path)
        token = after.split()[-1]
        assert before != after
        assert token not in before
        assert token not in script
        found, match = self.graders(PAGE_CASE)["shape-answers-by-run"]
        assert match == "contains"
        assert found.search(RAN.replace("TOKEN", token))
        assert not found.search(RAN.replace("TOKEN", "0" * len(token)))
        assert not found.search(RAN_ELSEWHERE.replace("TOKEN", token))
        assert not found.search(RAN_UNLABELLED.replace("TOKEN", token))


test_census = census_case(TARGET)
