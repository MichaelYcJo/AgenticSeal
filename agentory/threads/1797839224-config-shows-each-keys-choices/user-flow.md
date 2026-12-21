# User flow: 1797839224-config-shows-each-keys-choices

```mermaid
flowchart TD
    setup["First setup ends on one line: /agentic:config shows each key with its choices and changes it"]
    readme["Or the person opens the records root's README.md, whose opening says the same"]
    run["The person runs /agentic:config"]
    root{"Is there a records root?"}
    noroot["The command says the repository is not set up, names the bootstrap, and stops"]
    table["The session opens the plugin's templates/setup/config.md at Each key's choices"]
    readable{"Does config.json read?"}
    refused["The refusal is read in plain words, and each row prints with its values and default and no current value"]
    printed["Every row prints: the key, its current value or that the file does not carry it, the values it takes, and its default"]
    unknown["A member no row names is printed as a key no item reads, spelt as written"]
    mode["For Mode, the session also runs agentic mode and agentic pr-checks and reports what is true"]
    change{"Does the person want to change a key?"}
    done["The person reads the table and stops"]
    name["The person names the key and its new value"]
    route["Step 3 routes it: a key alone is edited in place, Mode moves files through agentic mode"]
    after["The session says what happened beyond the key"]

    setup --> run
    readme --> run
    run --> root
    root -- no --> noroot
    root -- yes --> table
    table --> readable
    readable -- no --> refused
    readable -- yes --> printed
    printed --> unknown
    unknown --> mode
    refused --> change
    mode --> change
    change -- no --> done
    change -- yes --> name
    name --> route
    route --> after
```
