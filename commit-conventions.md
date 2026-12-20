# Commits and pull request titles

- Use Conventional Commits. Omit the parentheses when there is no scope. Aim for a subject under 72 characters, with a lowercase imperative verb and no trailing period. Use the body for rationale, tradeoffs or migration instructions. Mark breaking changes with `!` and describe the upgrade path.
- Keep each commit coherent and buildable. Include related tests. Separate unrelated cleanup and generated files. Use a release commit such as `chore(release): prepare v0.7.0-beta.1` only when release metadata changes.

## Examples

| Intent | Subject |
| --- | --- |
| Feature | `feat(rss): preview matching articles` |
| Bug fix | `fix(layout): constrain the sidebar during resize` |
| Maintenance | `ci: check documentation links` |
| Breaking change | `feat(api)!: require a versioned request body` |

Use `feat`, `fix`, `perf`, `refactor`, `test`, `docs`, `build`, `ci` or `chore`. Use short, lowercase scopes like `rss` or `macos`. Include a `BREAKING CHANGE:` footer with migration instructions for incompatible changes.

The [checker](tools/check.py) checks the branch and PR title structure. Review the meaning, imperative verb and subject length in the [PR](git-workflow.md).
