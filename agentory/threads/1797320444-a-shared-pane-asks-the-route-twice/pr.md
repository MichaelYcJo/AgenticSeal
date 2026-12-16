Closes #1691

A Claude Code pane that Owlery opens for its chain no longer receives the plugin's core at startup. Owlery's chain already asks such a pane the route, and the core asked it again, so the person answered the same question twice. The plugin's startup hook now stays silent where the pane carries Owlery's chain variable. Everywhere else it prints as before, a pane on Owlery's direct route included.

This was checked on this machine's Owlery. A chain pane asked the route once, in Owlery's new-work-item form, and recorded the route Owlery stores. A direct-route pane asked none. Given those panes' environments, the branch's hook stayed silent for the chain pane and printed for the others. A pane loads the installed release, so whether a chain pane stays silent after this ships is the owner's check at the first such pane.

The owner answered one question during the run: the choice stands in the opt-in section of the layout document, and no architecture document is added. The first inspection withheld on that question and on an open row that only the older installed inspector definition refuses; the second cleared.

During the check, Owlery's chain pane pushed its throwaway branch to Owlery's remote on its own. The branch was deleted, and no pull request or workflow run followed.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
