# Contributing

Describe the decision a maintainer needs to make. Include a small example, the tradeoff and how to verify it. Explain which project tried the change. Keep platform-specific advice in its platform guide.

Follow the [branch workflow](git-workflow.md) and [title conventions](commit-conventions.md). For example, use `docs/clarify-beta-tags` and `docs(releases): clarify beta numbering`. Use English. From the repository root with Python 3.10+ and Git, stage new documentation before checking it.

```sh
python3 tools/check.py
python3 -m unittest discover -s tools
git diff --cached --check
```

Preview GitHub Markdown, inspect link destinations and try changed commands in a clean checkout. Run through a template with real project values before proposing it. The checker covers inline Markdown links, simple HTML images and branch and title structure. Inspect fragments, reference links and external destinations manually. Keep credentials and private project details out of examples.

Changes are distributed under the [MIT License](LICENSE). Use the [private reporting route](SECURITY.md) for sensitive issues.
