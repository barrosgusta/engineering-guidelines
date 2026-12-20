# Branches and pull requests

- Keep `main` releasable. Branch from the latest `main` for each focused change. Prefer short-lived branches and squash merges. Remove merged branches when they no longer serve a purpose.
- Use `feat`, `fix`, `refactor`, `perf`, `test`, `docs`, `build`, `ci` or `chore`. An issue number is optional, as in `feat/42-download-rules`. Use `release/0.7.0-beta.1` only when release preparation needs a separate branch.
- Use a PR for code changes, including solo work. State the problem, user-visible result, tests run, remaining gaps and any migration or rollback steps. Link the issue when available. Require passing checks before merge. For solo projects, self-review the diff without requiring a second maintainer.

Use [Conventional Commits](commit-conventions.md) for the squash title. Start a branch with a clean working tree.

```sh
git switch main
git pull --ff-only
git switch -c fix/sidebar-width
```

Run formatting or lint checks, a build and tests on PRs and pushes to `main`. Check that a fresh checkout works using the documented commands. Add a regression test for each reproducible bug when practical.

## Protect main

1. Enable squash merging and use the PR title for the resulting commit.
2. Run each check once. Require only jobs that run on every PR. Require up-to-date branches and resolved conversations. Block force pushes and branch deletion on main.
3. Check the exact revision you reviewed. Re-run checks after an update. Keep scheduled network probes separate from merge requirements.
4. Squash, verify the main build and remove the merged topic branch. Revert with a new PR if necessary. Preserve published history.

Use an initial commit to bootstrap an empty repository. Record exceptions to the normal workflow in its contributing guide.
