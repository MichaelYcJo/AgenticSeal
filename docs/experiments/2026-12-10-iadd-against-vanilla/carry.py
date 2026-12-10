"""Where a crafter's weight goes: per tool result, the tokens it adds and the
cache-read weight every later call of the same spawn pays for them.

Weight: input 1, output 5, cache write 1.25, cache read 0.1 (as #1917).
A tool result's carry = its tokens x (1.25 once + 0.1 x calls after it).
A result's tokens are taken from the context growth between the call that
asked for it and the next call, split across the results of that call by
their character share. Compaction is detected as a context drop and ends
every earlier result's carry at that call.
"""

import collections
import glob
import json
import os
import re
import statistics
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


W = dict(
    input_tokens=1,
    output_tokens=5,
    cache_creation_input_tokens=1.25,
    cache_read_input_tokens=0.1,
)
D = os.path.expanduser(
    os.environ["TRANSCRIPTS"]
)  # the Owlery repository's transcript folder


def kind(name, inp):
    if name == "Bash":
        c = inp.get("command", "")
        if re.search(r"\bsleep\b|until |while ", c):
            return "wait/poll"
        # exempt from root_name: matches the records path inside a transcript's commands, not this repository's root
        if re.search(r"agentory/threads", c):
            return "records (bash)"
        if re.search(r"mutat", c):
            return "mutation"
        if re.search(
            r"vitest|pnpm .*test|test-in-electron|launcher|tsc|lint|eslint|typecheck", c
        ):
            return "suite/typecheck"
        if re.search(r"shots|screenshot", c):
            return "shots"
        if re.search(r"git (-C \S+ )?(diff|show)", c):
            return "git diff/show"
        if re.search(r"git (-C \S+ )?(commit|add|status|log|rev-parse|branch)", c):
            return "git other"
        if re.search(r"\b(grep|rg|find|ls)\b", c):
            return "search (bash)"
        if re.search(r"\b(sed -n|cat|head|tail|awk|wc)\b", c):
            return "read (bash)"
        return "bash other"
    if name == "Read":
        p = inp.get("file_path", "")
        return "records (Read)" if "/agentory/" in p else "Read code"
    if name in ("Grep", "Glob"):
        return "search (tool)"
    if name in ("Edit", "Write", "MultiEdit"):
        p = inp.get("file_path", "")
        return "records (write)" if "/agentory/" in p else "edit code"
    return name


def text_len(content):
    if isinstance(content, str):
        return len(content)
    n = 0
    for b in content or []:
        if isinstance(b, dict):
            if b.get("type") == "text":
                n += len(b.get("text", ""))
            elif b.get("type") == "image":
                n += 6000  # ~1.5k tokens, rough
    return n


def spawn(path):
    calls = []  # per assistant message id: usage, tool uses
    by_id = {}
    results = {}  # tool_use_id -> chars
    for line in _lines(path):
        try:
            e = json.loads(line)
        except Exception:
            continue
        m = e.get("message")
        if not isinstance(m, dict):
            continue
        if m.get("role") == "assistant" and m.get("usage") and m.get("id"):
            mid = m["id"]
            if mid not in by_id:
                by_id[mid] = dict(u=m["usage"], tools=[])
                calls.append(by_id[mid])
            by_id[mid]["u"] = m["usage"]
            for b in m.get("content") or []:
                if isinstance(b, dict) and b.get("type") == "tool_use":
                    by_id[mid]["tools"].append(
                        (b["id"], b["name"], b.get("input") or {})
                    )
        elif m.get("role") == "user" and isinstance(m.get("content"), list):
            for b in m["content"]:
                if isinstance(b, dict) and b.get("type") == "tool_result":
                    results[b.get("tool_use_id")] = text_len(b.get("content"))
    return calls, results


def ctx(u):
    return sum(
        u.get(k) or 0
        for k in (
            "input_tokens",
            "cache_creation_input_tokens",
            "cache_read_input_tokens",
        )
    )


def weight(u):
    return sum((u.get(k) or 0) * v for k, v in W.items())


def analyse(path):
    calls, results = spawn(path)
    n = len(calls)
    if n < 20:
        return None
    total = sum(weight(c["u"]) for c in calls)
    # compaction points
    resets = [
        k for k in range(1, n) if ctx(calls[k]["u"]) < ctx(calls[k - 1]["u"]) * 0.6
    ]
    carry = collections.Counter()
    tokens = collections.Counter()
    count = collections.Counter()
    callw = collections.Counter()  # read+output weight of the call that issued it
    big = []
    for k, c in enumerate(calls):
        if not c["tools"] or k + 1 >= n:
            continue
        growth = max(
            0, ctx(calls[k + 1]["u"]) - ctx(c["u"]) - (c["u"].get("output_tokens") or 0)
        )
        chars = [results.get(tid, 0) for tid, _, _ in c["tools"]]
        cs = sum(chars) or 1
        end = next((r for r in resets if r > k), n)
        later = end - (k + 1)
        for (_tid, name, inp), ch in zip(c["tools"], chars, strict=False):
            t = growth * ch / cs
            kd = kind(name, inp)
            w = t * 1.25 + t * 0.1 * later
            carry[kd] += w
            tokens[kd] += t
            count[kd] += 1
            callw[kd] += weight(c["u"]) / len(c["tools"])
            big.append((t, w, kd, later))
    return dict(
        n=n,
        total=total,
        carry=carry,
        tokens=tokens,
        count=count,
        callw=callw,
        big=big,
        med=statistics.median(ctx(c["u"]) for c in calls),
        first=ctx(calls[0]["u"]),
        resets=len(resets),
    )


def crafters():
    out = []
    for f in glob.glob(D + "/*/subagents/*.jsonl"):
        try:
            t = _json(f[:-6] + ".meta.json").get("agentType") or ""
        except Exception:
            continue
        if "crafter" in t:
            out.append(f)
    return out


# exempt from entry_point: a measurement script a person runs by hand over transcripts, not a shipped entry point
if __name__ == "__main__":
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 15
    rows = [r for r in (analyse(f) for f in crafters()) if r]
    rows.sort(key=lambda r: -r["total"])
    sel = rows[:top]
    T = sum(r["total"] for r in sel)
    print(
        f"crafter spawns read: {len(rows)}; heaviest {len(sel)} weigh {T / 1e6:.1f}M "
        f"({T / sum(r['total'] for r in rows) * 100:.0f}% of all crafter weight)"
    )
    print(
        "calls per spawn (median):",
        statistics.median(r["n"] for r in sel),
        " median ctx per call (median of spawns):",
        int(statistics.median(r["med"] for r in sel)),
        " first call:",
        int(statistics.median(r["first"] for r in sel)),
        " compactions:",
        sum(r["resets"] for r in sel),
    )
    carry = collections.Counter()
    tok = collections.Counter()
    cnt = collections.Counter()
    cw = collections.Counter()
    for r in sel:
        carry.update(r["carry"])
        tok.update(r["tokens"])
        cnt.update(r["count"])
        cw.update(r["callw"])
    print(
        f"\n{'kind':<18}{'calls':>7}{'tokens added':>14}{'tok/call':>10}{'carry wt':>11}{'% of wt':>9}{'call wt':>10}{'% of wt':>9}"
    )
    for kd, v in carry.most_common():
        print(
            f"{kd:<18}{cnt[kd]:>7}{tok[kd] / 1e3:>13.0f}k{tok[kd] / cnt[kd]:>10.0f}{v / 1e6:>10.2f}M{v / T * 100:>8.1f}%{cw[kd] / 1e6:>9.2f}M{cw[kd] / T * 100:>8.1f}%"
        )
    print(
        f"{'all':<18}{sum(cnt.values()):>7}{sum(tok.values()) / 1e3:>13.0f}k{'':>10}{sum(carry.values()) / 1e6:>10.2f}M{sum(carry.values()) / T * 100:>8.1f}%"
    )
    # candidate: cap every result at C tokens
    big = [b for r in sel for b in r["big"]]
    for cap in (500, 1000, 2000, 4000):
        saved = sum((t - cap) / t * w for t, w, _, _ in big if t > cap)
        print(
            f"cap results at {cap:>5} tokens: saves {saved / 1e6:.2f}M = {saved / T * 100:.1f}% (upper bound, no re-read counted)"
        )
    over = [b for b in big if b[0] > 2000]
    print(
        f"results over 2k tokens: {len(over)} of {len(big)}; by kind:",
        collections.Counter(b[2] for b in over).most_common(8),
    )
