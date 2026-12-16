# User flow: the pull request's path drawn in lanes, and the flow its work gives a user (#1872)

```mermaid
flowchart TD
    start["A work item reaches its last round"]
    owes{"Does frame/design.md ## User flow say the work changes a flow a user follows?"}
    none["No drawing is owed: no user-flow.md, and the body holds no flow section"]
    who{"routing.md Implementation answers the session?"}
    own["The orchestrator draws user-flow.md itself"]
    resume["The orchestrator resumes the implementer, or spawns a fresh crafter handed the phase records, to draw user-flow.md"]
    commit["The builder commits user-flow.md alone, from the code at HEAD, so no round is owed for it"]
    records["The orchestrator runs agentic pr-body --records and repairs a line the body would refuse"]
    inspect["The inspector reads the outgoing records against HEAD and the issue, user-flow.md among them where it stands"]
    ok{"Does the frame owe user-flow.md and it is missing, or does a user-flow.md that stands draw a step, decision or outcome that HEAD or the issue contradicts?"}
    withheld["Verdict withheld, naming user-flow.md"]
    cleared["Verdict cleared"]
    body["agentic pr-body composes the body: the path in a lane for each kind of party that took a step, then the flow section copied from user-flow.md"]
    open["The reviewer opens the pull request"]
    lanes["The reviewer reads who built and who checked: the person and orchestrator lane, the build lane and the check lane, each drawn where it holds a step, with passes and refusals coloured"]
    flow["The reviewer reads the flow the merged work gives a user"]
    cmd["A person runs agentic path --mermaid and reads the same lanes in the terminal's output"]
    check["agentic pr-body --check and the pull request's check refuse a body line that differs from the composed one"]

    start --> owes
    owes -- no --> none
    owes -- yes --> who
    who -- yes --> own
    who -- no --> resume
    own --> commit
    resume --> commit
    commit --> records
    records --> inspect
    inspect --> ok
    ok -- yes --> withheld
    withheld -- repair, then the inspector runs again --> who
    ok -- no --> cleared
    none --> records
    cleared --> body
    body --> check
    check --> open
    open --> lanes
    lanes --> flow
    cmd -.-> lanes
```

The closing records after the verdict (`trail/gate.md`, `inspection.md`, `pr.md`) leave the lanes and the flow section as they were. A commit of `user-flow.md` after a `cleared` verdict lapses the inspection, so the inspector runs again.
