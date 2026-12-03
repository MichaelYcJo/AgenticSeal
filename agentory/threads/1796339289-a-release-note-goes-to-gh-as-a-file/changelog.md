### Fixed

- **A release's note now goes to `gh` as a file (#1804).** `publish_release_note.py` passed the note to `gh release create`, and `release_mark.py` passed the marked note to `gh release edit`, each as one argument after `--notes`. Linux refuses a single argument longer than 131,072 bytes, so a note heavy in Korean, emoji or box-drawing characters could have failed both jobs. Both scripts now write the note to a temporary file as UTF-8 and pass `--notes-file`, and the cases read the note from that file.
