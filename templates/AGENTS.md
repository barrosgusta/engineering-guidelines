# Working on Product Name

Read the contributor guide. Identify the entry point, module ownership and dependencies that must stay isolated.

Before changing a platform feature, follow the [shared API review](https://github.com/barrosgusta/engineering-guidelines/blob/main/api-review.md). Check the current official documentation, release notes and SDK declarations. Record availability and fallback tests in the PR.

## Commands

List the exact setup, lint, test, build and verification commands from the repository root. Mark tools that need a graphical session, network or credentials.

## Boundaries

Name protected data, identifiers, licenses, generated files and approved test locations. Explain how to use a disposable profile. State what needs separate approval before publication.
