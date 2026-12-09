# Audit – TVmaze API (Showreel)

Audit for publication in a public GitHub repository, run with an AI coding assistant (Claude) using the course audit prompt. The assistant inspected the files without running the project code, committing or pushing.

## What was checked
- Secrets, credentials and personal or sensitive data in all files
- Files that should be excluded (local configuration, caches, system files)
- `.gitignore` rules
- Dependencies, setup instructions and configuration examples
- README coverage of purpose, data collection, persistence, user interaction, setup, learning and limitations

## Issues found
| # | Type | Issue | Location |
|---|------|-------|----------|
| 1 | Minor | No `.gitignore` inside the folder | project folder |
| 2 | Possible concern | The page loads fonts from Google Fonts and data from the TVmaze API, so it depends on outside services | `index.html` |

No secrets were found: the TVmaze API is open and needs no key.

## Fixes made
1. Covered by the root `.gitignore`, which excludes `.DS_Store` and other system and cache files for the whole repository. No separate file was needed.
2. No change needed; the internet requirement is documented in the README's Setup and Limitations sections.

## Re-check (round 2)
- Secrets, key-like tokens and personal data: none found.
- A dry run of `git add` confirmed no system or cache files would be uploaded.
- README: all seven required sections present (Data persistence marked "Not applicable" with an explanation).

## Post-publish check (9 December 2026)
After the repository was published, it was cloned from GitHub without logging in. It opened successfully, and the files and full Git history were checked:
- No secrets, keys or personal data appear in any tracked file or in the Git history.
- No `.DS_Store`, cache or dependency files are tracked.
- The `.gitignore` files are present in the repository.

## Remaining limitations
- The app was not run during the audit (as the audit prompt requires); it was tested separately in a browser.
- Finding no issues does not prove the project is completely safe.
