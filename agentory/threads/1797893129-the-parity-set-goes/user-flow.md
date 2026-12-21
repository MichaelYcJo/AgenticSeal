# User flow: 1797893129-the-parity-set-goes

```mermaid
flowchart TD
    subgraph first["First setup of a repository"]
        ask["The session asks once: the mode, the Broad gate command and the two record languages"]
        ask --> create["The session creates the root and says what it created"]
        create --> done["No question about porting from another codebase follows, and /agentic:parity-setup no longer exists"]
    end

    subgraph update["A repository that declared agentory/parity.json"]
        take["The person updates the plugin"] --> remove["The person deletes agentory/parity.json, which this release no longer reads"]
        remove --> paths["The person may delete ~/.claude/agentic/parity-paths.json"]
        paths --> open{"Does a record of a still-open work item hold an original: line?"}
        open -->|yes| refused["The pull request check refuses the line as no field of its block"]
        refused --> fix["The person removes the line in a new commit"]
        fix --> pin
        open -->|no| pin{"Does a workflow run an earlier release's check?"}
        pin -->|yes| move["Deleting the declaration already ends its ask for the line; agentic pr-checks remove, then install, moves the pin"]
        pin -->|no| ready["Nothing else to do"]
        move --> ready
    end
```
