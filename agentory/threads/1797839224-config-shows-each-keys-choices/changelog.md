### Added

- **`/agentic:config` shows each key with the values it takes and its default, from one table (#2073).** `templates/setup/config.md` now opens with *Each key's choices*, one row for each key: the values it takes, its default, what each value does, and the section that gives its grammar. The command prints, for every row, the key's current value in the file or that the file does not carry it, the values it takes and its default, and names a member no row names as a key no item reads. A person who runs the command no longer reads the key's section to learn what to write. The value tables that stood inside *The inspection mark* and *The fold's values* are gone, since their rows stand in the table, *Reference specs* keeps the key's grammar in its section, and the command's own table of keys is gone with the second statement of each default it held.

- **A case fails where the plugin's code reads a key the table does not name.** `lib/config.py` holds the name of every key, and each read of a `config.json` key passes a check there that raises, inside the test suite only, for a key it does not name. A case compares those names with the table's rows, so a reader that adds a key with no row fails the suite before a release. Outside the suite nothing raises and each read answers as it did.

- **The setup's last message and the records root's README name the command.** First setup ends on one line saying that `/agentic:config` shows each key with its choices and changes it, and the opening of the root's `README.md` says the same. A root set up by an earlier release keeps its README as it stands.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-21 | `skills/implement/bootstrap.md` makes the line naming `/agentic:config` the last message of the setup, in place of a sentence said once after the third question | a person who answers the batch has no reason to expect a way back to it, and the last message is the one they read | #2073 |
