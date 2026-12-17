Closes #2013

The pull request check now runs on the pull request's own head commit. Before this, the workflow took the merge commit GitHub prepares, which already holds everything the base gained since the branch forked. A branch could then be refused for something it never touched: a file on the base grown past the length limit, a test the base moved that the branch's design points at, or a setting the base changed in the records folder's config. The check now judges the commit the run is attached to, which is also the commit the broad run and the inspection judged.

The base is still read before a merge. The session checks that the head holds the base's latest commit before it hands the pull request over, and the merge command checks it again before the squash, so whatever the base changed is read as part of the branch by then.

The issue suspected the check that compares the gate record with the tree. That check reads commits and never took the base's changes as the branch's; Owlery's own copy of it did. The checks that read files of the tree are the ones that did, and the review round found three more of them than the frame had named.

Repositories that installed the workflow earlier keep the old checkout until they remove it and install it again, because installing never overwrites an existing file. Whether a pull request from a fork can fetch its head commit this way was not tested, since only a pull request from another account starts such a run.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
