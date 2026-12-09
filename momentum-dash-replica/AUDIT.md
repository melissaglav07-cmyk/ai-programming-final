# Audit – Momentum Dash Replica

Audit for publication in a public GitHub repository, run with an AI coding assistant (Claude) using the course audit prompt. The assistant inspected the files without running the project code, committing or pushing.

## What was checked
- Secrets, credentials and personal or sensitive data in all files
- Files that should be excluded (local configuration, caches, system files)
- `.gitignore` rules
- Dependencies, setup instructions and configuration examples
- The extension's permissions in `manifest.json`
- README coverage of purpose, data collection, persistence, user interaction, setup, learning and limitations

## Issues found
| # | Type | Issue | Location |
|---|------|-------|----------|
| 1 | Possible concern | The background photo is loaded from an outside service (picsum.photos), so opening a new tab sends a request to that site | `script.js` |

No secrets or personal data were found. The extension only asks for the `storage` permission, and user data (name, focus, to-dos) is stored locally in the browser, not in the repository.

## Fixes made
1. No code change needed: the outside service is documented in the README (Data collection and Limitations), and a gradient is shown if the photo can't load.
- A `.gitignore` excluding `.DS_Store` and zip files was already present.

## Re-check (round 2)
- Secrets, key-like tokens and personal data: none found.
- A dry run of `git add` confirmed no system files would be uploaded.
- README: all seven required sections present.

## Post-publish check (9 December 2026)
After the repository was published, it was cloned from GitHub without logging in. It opened successfully, and the files and full Git history were checked:
- No secrets, keys or personal data appear in any tracked file or in the Git history.
- No `.DS_Store`, cache or dependency files are tracked.
- The `.gitignore` files are present in the repository.

## Remaining limitations
- The extension was tested in Chrome only.
- Finding no issues does not prove the project is completely safe.
