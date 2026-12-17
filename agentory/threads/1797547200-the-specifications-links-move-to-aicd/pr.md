Closes #2017

The plugin's website link was broken. Both READMEs and the manifest's homepage pointed at the method's old site, which stopped answering when the method's specification moved to its AICD name. They now point at the new site, and the Korean README opens the Korean page. The method's documents name the specification by its new file and repository: GitHub forwards the renamed repository, but not the renamed file.

The Korean README now quotes the method's one-line description and its tagline in the specification's own Korean words. Until those words existed, it quoted the English.

A new test fails if any file outside the work records names the specification's old file, repository or site, so a stale link cannot come back unnoticed. The records of earlier work keep the old names, because a record is never rewritten. The check that refuses real-looking web addresses therefore still allows the old site's address, and the review round caught the first version of this change taking it out.

This finishes #2017: the plugin now reads, writes and links the AICD names.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
