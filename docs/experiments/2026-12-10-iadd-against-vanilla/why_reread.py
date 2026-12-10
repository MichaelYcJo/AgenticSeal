"""After a crafter's first code edit, why does it read or search code? Each such call is put
in the first class that fits, in this order:
  debug    : within the 3 calls after a test/typecheck/mutation run whose result failed
  verify   : names a file the crafter edited within the 3 calls before it
  revisit  : names a file it edited earlier in the spawn
  reread   : names a file it read or searched before, never edited
  new      : names only files it had not touched before
  tree     : names no file (a search of the whole tree)
Weight is the call's own (its cache read, writes, output) plus the carry of the tokens its
result added, over the later calls of the spawn up to a compaction."""

import collections
import json
import os
import re
import sys


def _lines(path):
    with open(path, encoding="utf-8", errors="ignore") as handle:
        yield from handle


def _json(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def _text(path):
    with open(path, encoding="utf-8") as handle:
        return handle.read()


sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carry import crafters, ctx, kind, weight  # noqa: E402

PATH = re.compile(
    r"((?:[\w@.-]+/)+[\w@.-]+\.(?:ts|tsx|mjs|cjs|js|json|py|md|css|sh|yml|yaml))"
)
CODE = {"search (bash)", "read (bash)", "Read code", "search (tool)", "git diff/show"}
RUN = {"suite/typecheck", "mutation"}


def norm(p):
    for root in (
        "apps/",
        "packages/",
        "scripts/",
        "docs/",
        "hooks/",
        "lib/",
        "tests/",
        "skills/",
        "agents/",
    ):
        i = p.find(root)
        if i >= 0:
            return p[i:]
    return p.split("/")[-1]


def failed(text):
    return bool(
        re.search(
            r"\bFAIL|failed|✗|Error:|exit (?:code )?[1-9]|Exit code [1-9]|error TS\d+",
            text or "",
        )
    )


def text_of(c):
    return (
        c
        if isinstance(c, str)
        else "".join(x.get("text", "") for x in c or [] if isinstance(x, dict))
    )


cls_w = collections.Counter()
cls_n = collections.Counter()
T = 0
tail = []
for f in crafters():
    calls = []
    byid = {}
    results = {}
    errs = {}
    for line in _lines(f):
        try:
            e = json.loads(line)
        except Exception:
            continue
        m = e.get("message")
        if not isinstance(m, dict):
            continue
        if m.get("role") == "assistant" and m.get("usage") and m.get("id"):
            if m["id"] not in byid:
                byid[m["id"]] = dict(u=m["usage"], tools=[])
                calls.append(byid[m["id"]])
            byid[m["id"]]["u"] = m["usage"]
            for b in m.get("content") or []:
                if isinstance(b, dict) and b.get("type") == "tool_use":
                    byid[m["id"]]["tools"].append(
                        (b["id"], b["name"], b.get("input") or {})
                    )
        elif m.get("role") == "user" and isinstance(m.get("content"), list):
            for b in m["content"]:
                if isinstance(b, dict) and b.get("type") == "tool_result":
                    t = text_of(b.get("content"))
                    results[b.get("tool_use_id")] = t
                    errs[b.get("tool_use_id")] = bool(b.get("is_error"))
    if len(calls) < 20:
        continue
    fe = next(
        (
            k
            for k, c in enumerate(calls)
            if any(
                n in ("Edit", "Write", "MultiEdit")
                and "/agentory/" not in i.get("file_path", "")
                for _, n, i in c["tools"]
            )
        ),
        None,
    )
    if fe is None:
        continue
    n = len(calls)
    T += sum(weight(c["u"]) for c in calls)
    resets = [
        k for k in range(1, n) if ctx(calls[k]["u"]) < ctx(calls[k - 1]["u"]) * 0.6
    ]
    edited_at = {}
    seen = set()
    last_fail = -99
    for k, c in enumerate(calls):
        kinds = [kind(nm, i) for _, nm, i in c["tools"]]
        paths = set()
        for _tid, _nm, i in c["tools"]:
            paths |= {
                norm(p) for p in PATH.findall(json.dumps(i)) if "/agentory/" not in p
            }
        if k >= fe and c["tools"] and all(kd in CODE for kd in kinds):
            if k - last_fail <= 3:
                cl = "debug"
            elif paths and any(k - edited_at.get(p, -99) <= 3 for p in paths):
                cl = "verify"
            elif paths and any(p in edited_at for p in paths):
                cl = "revisit"
            elif paths and paths <= seen:
                cl = "reread"
            elif paths:
                cl = "new"
            else:
                cl = "tree"
            end = next((r for r in resets if r > k), n)
            g = (
                max(
                    0,
                    ctx(calls[k + 1]["u"])
                    - ctx(c["u"])
                    - (c["u"].get("output_tokens") or 0),
                )
                if k + 1 < n
                else 0
            )
            cls_w[cl] += weight(c["u"]) + g * (1.25 + 0.1 * max(0, end - k - 2))
            cls_n[cl] += 1
        for tid, nm, i in c["tools"]:
            if nm in ("Edit", "Write", "MultiEdit"):
                p = norm(i.get("file_path", ""))
                if "/agentory/" not in i.get("file_path", ""):
                    edited_at[p] = k
            if kind(nm, i) in RUN and (
                errs.get(tid) or failed(results.get(tid, "")[-3000:])
            ):
                last_fail = k
        seen |= paths
tot = sum(cls_w.values())
print(
    f"reads and searches of code after the first edit: {sum(cls_n.values())} calls, {tot / T * 100:.1f}% of all crafter weight (own turn plus carry of what they added)"
)
for cl in ("debug", "verify", "revisit", "reread", "new", "tree"):
    print(
        f"  {cl:<8}{cls_n[cl]:>6} calls  {cls_w[cl] / T * 100:5.1f}% of the weight  ({cls_w[cl] / tot * 100:4.0f}% of these)"
    )
