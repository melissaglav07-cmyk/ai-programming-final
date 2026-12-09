# Audit – Books to Scrape

Audit for publication in a public GitHub repository, run with an AI coding assistant (Claude) using the course audit prompt. The assistant inspected the files without running the project code, committing or pushing. Secret values are not recorded here.

## What was checked
- Secrets, credentials and personal or sensitive data in all files
- Files that should be excluded (local configuration, caches, system files)
- `.gitignore` rules
- Dependencies, setup instructions and configuration examples
- README coverage of purpose, data collection, persistence, user interaction, setup, learning and limitations

## Issues found
| # | Type | Issue | Location |
|---|------|-------|----------|
| 1 | Confirmed (pre-check) | The real Supabase project URL appeared in example and code files, not only in `.env` | `env.example`, `bookshelf.html`, `upload_to_supabase.py` |
| 2 | Confirmed | No `.gitignore`, so `.env` (real URL and key) and `.DS_Store` could have been published | project folder |
| 3 | Recommended | Dependencies were only listed in the README, with no `requirements.txt` | project folder |
| 4 | Recommended | No way to recreate the Supabase table exactly | project folder |
| 5 | Possible concern | The upload script writes with the public (anon) key, so the table's rules likely let anyone with that key add or change rows | Supabase table settings (not visible from the files) |

## Fixes made
1. Replaced the real project URL with the placeholder `https://your-project-id.supabase.co` in all three files. The real URL and key now exist only in `.env`.
2. Added a `.gitignore` excluding `.env`, `.env.*` (except `env.example`), `.DS_Store`, Python caches and virtual environments. A root `.gitignore` was also added for the whole repository.
3. Added `requirements.txt` and updated the setup steps to `pip install -r requirements.txt`.
4. Added `schema.sql` with the table definition and access rules, and referenced it in the README setup steps.
5. Documented the write-access point under Limitations in the README and in comments in `schema.sql`.

## Re-check (round 2)
- Real Supabase URL and key: found only in `.env`.
- Key-like tokens and personal data: none found.
- A dry run of `git add` on a copy of the repository confirmed `.env`, `.DS_Store` and cache files would not be uploaded, while `env.example`, `requirements.txt` and `schema.sql` would be.
- README: all seven required sections present.

## Post-publish check (9 December 2026)
After the repository was published, it was cloned from GitHub without logging in. It opened successfully, and the files and full Git history were checked:
- No `.env` file, Supabase key or real Supabase project URL appears in any tracked file or in the Git history, so no key rotation was needed.
- No `.DS_Store`, cache or dependency files are tracked.
- The `.gitignore` files are present in the repository.

## Remaining limitations
- The Supabase access rules could not be verified from the files; they need to be checked in the Supabase dashboard.
- The public key is meant to be public, but anyone with it could change the table (see above).
- Finding no further issues does not prove the project is completely safe.
