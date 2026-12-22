"""Which of an agent's reads wait on nothing, by party and step (#2113).

Read-only. It reads Claude Code subagent transcripts and prints the figures by
party, by run and by step that the tables of
`docs/experiments/2026-12-22-which-reads-wait-on-nothing.md` are worked from:

    python3 -I probe.py <transcripts> <work-item>... [--repo <clone>]

`<transcripts>` is the directory Claude Code keeps one project's sessions in,
`<work-item>` a work item's directory name, `<number>-<words>`. A framer,
crafter, proofer or inspector is read where the first 600 characters of its
first prompt hold the words of one of those names. `--repo` is the
clone whose definitions and skills are read with `git show`, by default the
one this file stands in.

A read is sorted by heuristics (which verbs a shell command opens with, which
names its input holds), so a figure past the totals is an estimate, and no
upper or lower bound.
"""

import argparse
import collections
import glob
import json
import os
import re
import subprocess

REPO = ""
ITEMS = ()
# exempt from root_name: matches the records root inside a transcript's paths, not this repository's root
RECORDS = "agentory/threads/"


def text_of(c):
    if isinstance(c, str):
        return c
    out = []
    for x in c or []:
        if isinstance(x, str):
            out.append(x)
        elif isinstance(x, dict):
            if x.get("type") == "text":
                out.append(x.get("text", ""))
            elif x.get("type") == "tool_result":
                out.append(text_of(x.get("content")))
    return "\n".join(out)


def gitshow(rev, path):
    r = subprocess.run(
        ["git", "-C", REPO, "show", f"{rev}:{path}"],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )
    return r.stdout if r.returncode == 0 else ""


DEF = {}


def definition(party):
    if party not in DEF:
        t = ""
        for rev in ("v0.67.0", "v0.68.0", "HEAD"):
            d = gitshow(rev, f"agents/{party}.md")
            t += d
            m = re.search(r"^skills:\n((?:\s+- .*\n)+)", d, re.M)
            for s in re.findall(r"- (\S+)", m.group(1)) if m else []:
                t += gitshow(rev, f"skills/{s}/SKILL.md")
        DEF[party] = t
    return DEF[party]


READ_VERBS = {
    "cat",
    "sed",
    "head",
    "tail",
    "grep",
    "rg",
    "wc",
    "ls",
    "find",
    "echo",
    "printf",
    "test",
    "true",
    "awk",
    "sort",
    "uniq",
    "cut",
    "tr",
    "nl",
    "diff",
    "stat",
    "file",
    "pwd",
    "basename",
    "dirname",
    "comm",
    "jq",
    "cd",
    "[",
    "tee",
    "xargs",
    "mkdir",
    "export",
}
GIT_READ = {
    "grep",
    "show",
    "log",
    "diff",
    "status",
    "ls-files",
    "ls-tree",
    "rev-parse",
    "for-each-ref",
    "blame",
    "cat-file",
    "merge-base",
    "rev-list",
    "shortlog",
    "describe",
    "name-rev",
    "branch",
    "tag",
    "remote",
    "config",
    "worktree",
    "diff-tree",
    "show-ref",
    "check-ignore",
}
AGENTIC_READ = {
    "section",
    "range",
    "rules",
    "path",
    "cost",
    "payload",
    "unverified",
    "deferrals",
    "layout",
    "fold",
}


def bash_is_read(cmd):
    parts = re.split(r"&&|\|\||;|\||\n", cmd)
    for p in parts:
        w = p.strip().split()
        while w and re.match(r"^[A-Z_][A-Z0-9_]*=", w[0]):
            w = w[1:]
        if not w:
            continue
        v = os.path.basename(w[0])
        if v == "git":
            a = [x for x in w[1:] if not x.startswith("-")]
            if w[1:2] == ["-C"] and len(w) > 3:
                a = [x for x in w[3:] if not x.startswith("-")]
            if not a or a[0] not in GIT_READ:
                return False
        elif v == "gh":
            if not (
                len(w) > 2 and w[2] in ("view", "list", "diff", "checks", "status")
            ):
                return False
        elif v == "agentic":
            if not (len(w) > 1 and w[1] in AGENTIC_READ):
                return False
        elif (
            v in READ_VERBS
            or re.match(r"^[A-Za-z_]+=", v)
            or v.startswith(('"', "'", "$", "#", ">", "2>", "<"))
            or v in ("do", "done", "for", "if", "then", "fi", "else", "while")
        ):
            continue
        else:
            return False
    return True


PATH_RE = re.compile(
    r"[\w.@~+-]*(?:/[\w.@~+*-]+)+/?|\b[\w-]+\.(?:md|py|json|ya?ml|toml|txt|sh|jsonl|cfg|cmd)\b"
)


def norm(p):
    p = p.rstrip("/")
    for pat in (
        r"^.*AgenticSeal-worktrees/[^/]+/",
        r"^.*/AgenticSeal/",
        r"^.*/agentic/\d+\.\d+\.\d+/",
        r"^.*/marketplaces/agenticseal/",
        r"^\./",
    ):
        p2 = re.sub(pat, "", p)
        if p2 != p:
            return p2
    return p


def is_scratch(p):
    return (
        "scratchpad" in p
        or p.startswith(("/tmp", "/private/tmp", "/dev/"))
        or "/tool-results/" in p
    )


def targets(name, inp):
    """(kind, token) pairs a read call's input stands on."""
    t = []
    if name == "Read":
        t.append(("path", norm(inp.get("file_path", ""))))
    elif name in ("Grep", "Glob"):
        if inp.get("path"):
            t.append(("path", norm(inp["path"])))
        if inp.get("pattern"):
            t.append(("word", inp["pattern"]))
    elif name == "Bash":
        cmd = inp.get("command", "")
        for q in re.findall(r"'([^']{3,})'|\"([^\"]{3,})\"", cmd):
            s = q[0] or q[1]
            if (
                re.search(r"[A-Za-z]{3}", s)
                and not PATH_RE.fullmatch(s)
                and "$" not in s
                and not re.fullmatch(r"[\d,$p;{}dq! -]+", s)
            ):
                t.append(("word", s))
        bare = re.sub(r"'[^']*'|\"[^\"]*\"", " ", cmd)
        for m in PATH_RE.finditer(cmd):
            p = m.group(0)
            if is_scratch(p) or p in ("/dev/null",):
                continue
            p = norm(p)
            if p and not p.startswith("-") and len(p) > 2:
                t.append(("path", p))
        for h in re.findall(r"\b[0-9a-f]{7,40}\b", bare):
            if re.search(r"[a-f]", h) and re.search(r"\d", h):
                t.append(("rev", h))
    return t


def known(tok, kind, K, wid):
    if tok in K:
        return True
    if kind == "path":
        if wid and tok.startswith(f"{RECORDS}{wid}/"):
            rest = tok[len(f"{RECORDS}{wid}/") :]
            if not rest or rest in K:
                return True
        if tok.startswith(RECORDS) and tok.count("/") <= 2:
            return True
        if tok in (
            ".",
            RECORDS.split("/")[0],
            RECORDS.rstrip("/"),
            "tests",
            "skills",
            "docs",
            "lib",
            "hooks",
            "agents",
            "templates",
            "bin",
        ):
            return True
        if "*" in tok:
            return tok.split("*")[0].rstrip("/") in K
    if kind == "word":
        u = tok.replace("\\", "")
        if u in K:
            return True
        alts = [a for a in re.split(r"\\\||\|", tok) if len(a) > 3]
        if len(alts) > 1 and all(a.replace("\\", "") in K for a in alts):
            return True
        ws = re.findall(r"[A-Za-z_][\w-]{3,}", u)
        return bool(ws) and all(w in K for w in ws)
    if kind == "rev":
        return tok[:7] in K
    return False


def pclass(p):
    if p.startswith(RECORDS):
        return "records"
    if p.endswith(".md") and p.split("/")[0] in (
        "skills",
        "agents",
        "templates",
        "docs",
    ):
        return "plugin text"
    if p.endswith(".md"):
        return "other .md"
    return "code"


def load(f):
    """-> list of segments; each segment = (prompt, [call]) ; call = dict(id, tools[(name,inp,id)], ctx, text, results)"""
    msgs = {}
    events = []
    with open(f, encoding="utf-8", errors="replace") as handle:
        lines = handle.readlines()
    for line in lines:
        try:
            d = json.loads(line)
        except Exception:
            continue
        t = d.get("type")
        m = d.get("message") or {}
        if t == "assistant":
            mid = m.get("id")
            if mid not in msgs:
                msgs[mid] = dict(id=mid, tools=[], ctx=0, text="", results="")
                events.append(("call", msgs[mid]))
            c = msgs[mid]
            u = m.get("usage") or {}
            ctx = (
                (u.get("input_tokens") or 0)
                + (u.get("cache_creation_input_tokens") or 0)
                + (u.get("cache_read_input_tokens") or 0)
            )
            c["ctx"] = max(c["ctx"], ctx)
            for b in m.get("content") or []:
                if b.get("type") == "tool_use":
                    c["tools"].append((b["name"], b.get("input") or {}, b["id"]))
                elif b.get("type") == "text":
                    c["text"] += b.get("text", "")
        elif t == "user":
            c = m.get("content")
            if isinstance(c, str) or (
                isinstance(c, list)
                and not any(
                    isinstance(x, dict) and x.get("type") == "tool_result" for x in c
                )
            ):
                events.append(("prompt", text_of(c)))
            else:
                events.append(("result", text_of(c)))
    return events


STEPS = {
    "crafter": [
        (
            "9 fix pass: its file, the range and the round record",
            r"skills/implement/fix-pass\.md|trail/rounds/|agentic range|range\.txt",
        ),
        ("1/7/8 parts of the implement skill", r"skills/implement/SKILL\.md"),
        (
            "2 the work item: routing, frame, earlier phases, follow-up",
            r"routing\.md|frame/(design|plan|questions)\.md|trail/phases/|follow-up\.md",
        ),
        ("5/7 sections of the verify skill", r"skills/verify/SKILL\.md"),
        ("6 sentences-against-the-code", r"sentences-against-the-code\.md"),
        (
            "8 closing: writing-style and the record templates",
            r"writing-style|templates/records/",
        ),
    ],
    "proofer": [
        ("1 the review skill", r"skills/code-review/SKILL\.md"),
        ("3 the issue and routing.md", r"gh issue view|routing\.md"),
        (
            "5 the work item records",
            r"frame/|gaps\.md|changelog\.md|trail/phases|trail/rounds",
        ),
        (
            "6 the record: writing-style, template, chain check",
            r"writing-style|templates/records|chain_check",
        ),
    ],
    "inspector": [
        (
            "2 issue, diff, changelog, routing, user-flow",
            r"gh issue view|git (-C \S+ )?diff [^|;&]*\.\.\.HEAD|changelog\.md|routing\.md|user-flow\.md",
        ),
        (
            "3 records opened for sampled claims",
            r"frame/design|frame/plan|trail/phases|trail/rounds|gaps\.md",
        ),
        (
            "5 the gate record and the inspection form",
            r"trail/gate\.md|sdd-inspection|inspection\.md|writing-style",
        ),
    ],
    "framer": [
        (
            "1 the framing skill sections and the templates",
            r"skills/implement/(framing|SKILL|fold-and-reframe)\.md|templates/records|writing-style",
        ),
        (
            "2 ticket, routing, follow-up, policy index, other issues",
            r"gh issue view|routing\.md|follow-up\.md|docs/README\.md|agentory/README",
        ),
    ],
}
TREE = "the tree: code, tests, documents and searches a step does not name"


def step_of(party, name, inp):
    s = (
        name
        + " "
        + (inp.get("file_path") or inp.get("command") or "")
        + " "
        + (inp.get("path") or "")
    )
    for label, rx in STEPS[party]:
        if re.search(rx, s):
            return label
    return TREE


def segkind_of(t):
    h = t[:400]
    if "continued from a previous conversation" in h:
        return "after a compaction"
    if re.search(r"fix pass", h):
        return "fix pass (resumed)"
    if re.search(r"[Rr]ound \d|[Vv]erifying round", h):
        return "later round (resumed)"
    if re.search(
        r"^The coordinator sent a message while you were working:\s*Inspect", h
    ):
        return "later inspection (resumed)"
    if re.search(r"reading of|proposal", h):
        return "the orchestrator's reading (resumed)"
    return "other resume"


def is_preload(t):
    return t.lstrip().startswith(
        ("<command-message>", "<system-reminder>", "Base directory for this skill")
    )


def work_item(name):
    if "-" not in name:
        raise argparse.ArgumentTypeError(f"`{name}` is not `<number>-<words>`")
    return name


def main(argv=None):
    global REPO, ITEMS
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(
        description="Runs of reads that wait on nothing, by party and step."
    )
    ap.add_argument(
        "transcripts", help="the directory of one project's Claude Code sessions"
    )
    ap.add_argument(
        "work_items",
        nargs="+",
        type=work_item,
        metavar="work-item",
        help="a work item's directory name",
    )
    ap.add_argument(
        "--repo",
        default=os.path.dirname(os.path.dirname(os.path.dirname(here))),
        help="the clone the definitions are read from",
    )
    args = ap.parse_args(argv)
    REPO, ITEMS = args.repo, tuple(args.work_items)
    best = {}
    for f in glob.glob(
        os.path.join(glob.escape(args.transcripts), "*", "subagents", "agent-*.jsonl")
    ):
        b = os.path.basename(f)
        if b not in best or os.path.getsize(f) > os.path.getsize(best[b]):
            best[b] = f
    agents = []
    for b, f in sorted(best.items()):
        try:
            with open(f[:-6] + ".meta.json", encoding="utf-8") as meta:
                at = json.load(meta).get("agentType") or ""
        except Exception:
            at = ""
        if not at.startswith("agentic:"):
            continue
        ev = load(f)
        p0 = next((x[1] for x in ev if x[0] == "prompt"), "")
        wid = next((k for k in ITEMS if k.split("-", 1)[1] in p0[:600]), None)
        if wid:
            agents.append((at.split(":")[1], wid, b, ev))
    PARTIES = ("framer", "crafter", "proofer", "inspector")
    agents = [a for a in agents if a[0] in PARTIES]
    if not agents:
        raise SystemExit("no agent transcript there names one of the work items")
    print(
        "agents matched:", len(agents), dict(collections.Counter(a[0] for a in agents))
    )
    C = collections.Counter
    tot = collections.defaultdict(C)
    seg = collections.defaultdict(C)
    cls = collections.defaultdict(C)
    runlen = collections.defaultdict(C)
    m2 = collections.defaultdict(C)
    first_ctx = []
    peragent = []
    examples = collections.defaultdict(list)
    stepfiles = collections.defaultdict(lambda: collections.defaultdict(set))
    for party, wid, b, ev in agents:
        Kdef = definition(party)
        Kprompt = ""
        Kres = ""
        Kown = ""
        segn = -1
        segkind = "spawn"
        run = None
        A = C()
        stepcalls = collections.defaultdict(list)
        seen = collections.defaultdict(set)
        first = True

        def close(run, party=party, wid=wid, A=A):
            if not run:
                return
            n = len(run["calls"])
            if n < 2:
                return
            lab = C()
            for c in run["calls"]:
                for name, inp, _ in c["tools"]:
                    lab[step_of(party, name, inp)] += 1
            step = lab.most_common(1)[0][0]
            key = (party, run["segkind"], step)
            sctx = sum(c["ctx"] for c in run["calls"][1:])
            for d in (tot[party], seg[key], seg[(party, "all", step)], A):
                d["runs"] += 1
                d["run_calls"] += n
                d["saved"] += n - 1
                d["saved_ctx"] += sctx
            runlen[party][min(n, 8)] += 1
            for c in run["calls"]:
                for name, inp, _ in c["tools"]:
                    ts = targets(name, inp)
                    srcs = set()
                    for k, x in ts:
                        srcs.add(
                            "the definition and preloaded skills"
                            if known(x, k, run["Kd"], wid)
                            else "a prompt"
                            if known(x, k, run["Kp"], wid)
                            else "an earlier result"
                            if known(x, k, run["Kr"], wid)
                            else "the agent's own earlier text"
                        )
                    src = next(
                        (
                            s
                            for s in (
                                "the agent's own earlier text",
                                "an earlier result",
                                "a prompt",
                                "the definition and preloaded skills",
                            )
                            if s in srcs
                        ),
                        "no path or word",
                    )
                    cls[(party, step_of(party, name, inp) == TREE)][src] += 1
            if len(examples[key]) < 2:
                examples[key].append(
                    [
                        [
                            (
                                nm,
                                (
                                    i.get("file_path")
                                    or i.get("command")
                                    or i.get("pattern")
                                    or ""
                                )[-100:],
                            )
                            for nm, i, _ in c["tools"]
                        ]
                        for c in run["calls"]
                    ][:5]
                )

        for kind, x in ev:
            if kind == "prompt":
                if is_preload(x):
                    Kdef += "\n" + x
                    continue
                close(run)
                run = None
                for s, cs in stepcalls.items():
                    flush(party, segkind, s, cs, m2)
                stepcalls = collections.defaultdict(list)
                seen = collections.defaultdict(set)
                segn += 1
                segkind = "spawn" if segn == 0 else segkind_of(x)
                Kprompt += "\n" + x
            elif kind == "result":
                Kres += "\n" + x
            else:
                c = x
                nt = len(c["tools"])
                if first:
                    first_ctx.append(c["ctx"])
                    first = False
                for d in (tot[party], A):
                    d["calls"] += 1
                    d["tools"] += nt
                    d["ctx"] += c["ctx"]
                isread = nt > 0 and all(
                    (n in ("Read", "Grep", "Glob"))
                    or (n == "Bash" and bash_is_read(i.get("command", "")))
                    for n, i, _ in c["tools"]
                )
                steps_here = C(
                    step_of(party, n, i)
                    for n, i, _ in c["tools"]
                    if n in ("Read", "Grep", "Glob", "Bash")
                )
                for s in steps_here:
                    if s != TREE:
                        # The step's paths this call's reads name. A call
                        # that names none the stretch had not read counts as
                        # a re-read.
                        named = {
                            p
                            for n, i, _ in c["tools"]
                            if n in ("Read", "Grep", "Glob")
                            or (n == "Bash" and bash_is_read(i.get("command", "")))
                            for k, p in targets(n, i)
                            if k == "path" and step_of(party, "x", {"command": p}) == s
                        }
                        stepcalls[s].append(
                            (
                                c["ctx"],
                                isread and len(steps_here) == 1,
                                bool(named - seen[s]),
                            )
                        )
                        seen[s] |= named
                        for n, i, _ in c["tools"]:
                            for k, p in targets(n, i):
                                if (
                                    k == "path"
                                    and step_of(party, "x", {"command": p}) == s
                                ):
                                    g = re.sub(RECORDS + r"[^/]+", "<item>", p)
                                    g = re.sub(r"(round|phase)-\d+", r"\1-<N>", g)
                                    stepfiles[(party, s)][g].add(b)
                if isread:
                    for d in (tot[party], A):
                        d["read_calls"] += 1
                    if run is not None:
                        K0 = run["Kd"] + run["Kp"] + run["Kr"] + run["Ko"]
                        if all(
                            known(tk, k, K0, wid)
                            for n, i, _ in c["tools"]
                            for k, tk in targets(n, i)
                        ):
                            run["calls"].append(c)
                        else:
                            close(run)
                            run = None
                    if run is None:
                        run = dict(
                            Kd=Kdef,
                            Kp=Kprompt,
                            Kr=Kres,
                            Ko=Kown,
                            calls=[c],
                            segkind=segkind,
                        )
                else:
                    close(run)
                    run = None
                Kown += (
                    "\n"
                    + c["text"]
                    + "\n"
                    + "\n".join(json.dumps(i) for _, i, _ in c["tools"])
                )
        close(run)
        for s, cs in stepcalls.items():
            flush(party, segkind, s, cs, m2)
        peragent.append((party, wid.split("-")[0], b[6:14], A))

    def row(name, d):
        return f"| {name} | {d['calls']} | {d['tools']} | {d['tools'] / max(d['calls'], 1):.2f} | {d['ctx'] / 1e6:.1f} | {d['read_calls']} | {d['runs']} | {d['run_calls']} | {d['saved']} | {d['saved_ctx'] / 1e6:.1f} | {100 * d['saved_ctx'] / max(d['ctx'], 1):.1f} % |"

    hdr = "| model calls | tool calls | tool calls per model call | context summed, M tokens | read-only model calls | runs of 2+ | model calls in runs | calls beyond a run's first | context of those calls, M tokens | share of the context summed |\n|---|---|---|---|---|---|---|---|---|---|---|"
    print("\n## T1 by party\n| party (agents) " + hdr)
    allc = C()
    for p in PARTIES:
        print(row(f"{p} ({sum(1 for a in agents if a[0] == p)})", tot[p]))
        allc.update(tot[p])
    print(row(f"all ({len(agents)})", allc))
    fc = sorted(first_ctx)
    print(
        "first-call context median",
        fc[len(fc) // 2],
        "mean ctx per call",
        allc["ctx"] / allc["calls"],
    )
    print(
        "\n## T2 runs by party and step (all segments), then by segment\n| party | segment | step | runs of 2+ | model calls in runs | calls beyond a run's first | context of those calls, M tokens | mean context of such a call, k tokens |\n|---|---|---|---|---|---|---|---|"
    )
    for k in sorted(
        seg, key=lambda k: (PARTIES.index(k[0]), k[1] != "all", k[1], k[2])
    ):
        d = seg[k]
        print(
            f"| {k[0]} | {k[1]} | {k[2]} | {d['runs']} | {d['run_calls']} | {d['saved']} | {d['saved_ctx'] / 1e6:.2f} | {d['saved_ctx'] / max(d['saved'], 1) / 1e3:.0f} |"
        )
    print("\n## T3 tool calls inside runs, by where their target was first named")
    for k in sorted(cls, key=lambda k: (PARTIES.index(k[0]), k[1])):
        print(
            f"{k[0]} / {'tree' if k[1] else 'step-named files'}: "
            + "; ".join(f"{s}={n}" for s, n in cls[k].most_common())
        )
    print("\n## T4 run lengths (model calls; 8 = 8 or more)")
    for p in PARTIES:
        print(p, dict(sorted(runlen[p].items())))
    print(
        "\n## M2 reads a step names: model calls that made them\n| party | segment | step | agent segments that made the reads | model calls holding such a read | of them, calls that hold only that step's reads | such calls beyond the first, per segment summed | context of those calls, M tokens | mean context of such a call, k tokens | of those beyond the first, calls that read a step-named file first in the stretch | their context, M tokens | the other such calls | their context, M tokens |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|"
    )
    for k in sorted(m2, key=lambda k: (PARTIES.index(k[0]), k[1], k[2])):
        d = m2[k]
        print(
            f"| {k[0]} | {k[1]} | {k[2]} | {d['segs']} | {d['calls']} | {d['whole']} | {d['extra']} | {d['extra_ctx'] / 1e6:.2f} | {d['extra_ctx'] / max(d['extra'], 1) / 1e3:.0f} | {d['new']} | {d['new_ctx'] / 1e6:.2f} | {d['again']} | {d['again_ctx'] / 1e6:.2f} |"
        )
    print("\n## M2 files by step (agents that read each)")
    for k in sorted(stepfiles, key=lambda k: (PARTIES.index(k[0]), k[1])):
        print(
            " / ".join(k)
            + ": "
            + "; ".join(
                f"{p}={len(v)}"
                for p, v in sorted(stepfiles[k].items(), key=lambda z: -len(z[1]))[:14]
            )
        )
    print("\n## T6 per agent")
    for party, w, b, A in sorted(peragent, key=lambda z: (PARTIES.index(z[0]), z[1])):
        print(row(f"{party} {w} {b}", A))
    print("\n## examples")
    for k in sorted(examples):
        for e in examples[k][:2]:
            print(k, json.dumps(e)[:700])


def flush(party, segkind, s, cs, m2):
    for key in ((party, segkind, s), (party, "all", s)):
        d = m2[key]
        d["segs"] += 1
        d["calls"] += len(cs)
        whole = [(c, new) for c, w, new in cs if w]
        d["whole"] += len(whole)
        if len(whole) > 1:
            d["extra"] += len(whole) - 1
            d["extra_ctx"] += sum(c for c, _ in whole[1:])
            for c, new in whole[1:]:
                d["new" if new else "again"] += 1
                d["new_ctx" if new else "again_ctx"] += c


main()
