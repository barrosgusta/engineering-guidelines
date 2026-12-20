# Engineering guidelines

How I name, review, document and ship projects across macOS, .NET and the web.

[Start with the templates](templates) · [See the first adoption in Tideport](https://github.com/barrosgusta/tideport) · [Suggest a change](https://github.com/barrosgusta/engineering-guidelines/issues/new/choose)

## Adopt the conventions

1. Choose a lowercase, purpose-based repository name. Keep the product’s own spelling in the app and README. Preserve existing identifiers, release URLs and history.
2. Start with the [README](templates/README.md) and [contributor guide](templates/CONTRIBUTING.md). Replace every prompt with a working example, verified link or project decision. Document exceptions in the project.
3. Pick a platform guide. From a fresh checkout, try the first-use instructions and run the same checks as CI. Copy the [PR template](templates/pull_request_template.md) and adapt the [check workflow](.github/workflows/guidelines.yml).
4. Open a short-lived branch, review the result and squash after checks pass. Verify the project signed out from a visitor’s perspective.

## Find a decision

| I’m working on | Read |
| --- | --- |
| Repository name, About, topics, links and discoverability | [Repository standards](repository-standards.md) |
| Branches, pull requests and protecting main | [Git workflow](git-workflow.md) |
| Commit subjects, scopes and breaking changes | [Commit conventions](commit-conventions.md) |
| README, issue templates and coding agents | [Documentation](documentation.md) |
| Choosing current APIs, SDK availability and fallbacks | [API review](api-review.md) |
| Native macOS screenshots and paired appearances | [Screenshots](screenshots.md) |
| Dependencies, sensitive data and reporting | [Security practices](security-practices.md) |
| Version numbers, tags, checksums and rollback | [Releases](releases.md) |

**Platform guides** · [macOS](platforms/macos.md) · [.NET](platforms/dotnet.md) · [Web](platforms/web.md)

## Check a change

With Git and Python 3.10+ installed, run these commands from the checkout.

```sh
python3 tools/check.py
python3 -m unittest discover -s tools
```

The checker verifies local document links, image paths and the shape of the PR title and branch. [Contributing](CONTRIBUTING.md) explains what still needs human review. Report sensitive issues [privately](SECURITY.md).

The guides, scripts and templates use the [MIT License](LICENSE). Keep the notice when copying them. Each adopting project keeps its own license.
