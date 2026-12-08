# Original research board (archived)

Open Artifact whiteboard `art_0mx7t708o0bf8ebfe2a515cbc`, "1 - Research", was the single board the research started on. On 2026-12-04 it was retired as a live board and its storage was moved here with `git mv` (history preserved):

- `manifest.json` (the former `.artifact.json`)
- `db/`: `board/meta.json` (title, element order), `board/inks.json`, and 1,082 files in `elements/`
- `history/`: `index.json` and 1,987 content-addressed objects
- `_agent/`: `edits.json`, `view-context.json` and 11 canvas snapshots

Nothing here was edited. Coverage proof:

- `element-coverage.csv`: each of the 1,082 elements, the thematic boards that hold it and how it compares. 20 are identical, 1,024 differ only in position/size, 38 differ in arrow defaults, text wrap or in path strings rewritten for the new `research/` layout. No element is missing.
- `blob-coverage.csv`: each of the 302 original images with its SHA-256 and the boards that hold identical bytes under the same file name. 302 of 302 are covered, so the root `_blobs/` folder was removed (git history still has it).
- The 12 link cards in the thematic boards that opened the original board were removed.

To reopen the original as a board, copy this folder to a new directory, rename `manifest.json` to `.artifact.json`, and restore `_blobs/` from the boards (names are in `blob-coverage.csv`) or from Git history before this change.
