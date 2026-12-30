# Offline live-preview experiment

This is a standalone synthetic simulation, not GitHub Pages or native Open Artifact runtime.
Open `offline.html` directly, or use the existing local Playwright installation to run
`python previews/live-preview-poc/test_offline_browser.py` from the repository root.
When the installed browser is not in Playwright's default directory, set
`CHROMIUM_EXECUTABLE` to its already-installed executable.

The two fixed fictional revisions are built into the file. Prepare revision 2, simulate a
single failed check, or stop the experiment. The simulator preserves a revision on failure,
does not reload an unchanged iframe, pauses checks while hidden, and stops after 45 seconds.
No credentials, network endpoint, actual repository contents, additional workflow, public
shell allowlist, or deployment are included. The browser test blocks all network requests
and simulates visibility with a virtual event, rather than claiming OS-level visibility.

A public deployment or actual commit-to-render measurement would be a separate, explicit
product decision, not an outcome of this experiment.
