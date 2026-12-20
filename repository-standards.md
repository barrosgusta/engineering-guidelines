# Repository identity and public access

| Item | Default | Example |
| --- | --- | --- |
| GitHub repository | Lowercase kebab-case, based on the product or purpose | `game-layers`, `tideport` |
| Product and README title | Official spelling, capitalization and spacing | Game Layers, Tideport |
| Swift module or target | UpperCamelCase | `GameLayersCore`, `TransferCore` |
| Branch | `<type>/<short-kebab-case-description>` | `fix/sidebar-width` |
| Commit and PR title | `<type>(<optional-scope>): <imperative summary>` | `fix(layout): constrain the sidebar during resize` |
| Screenshot | `<view>[-<state>]-<appearance>.png` | `transfers-narrow-dark.png` |
| Release title | Product name and full tag | Tideport v0.7.0-beta.1 |

Use English for public engineering documentation, branch names, commits, issues and release notes. Follow each language’s conventions inside the codebase.

Avoid technology suffixes such as `-swiftui`, `-dotnet` or `-macos` unless they distinguish separately maintained projects. Preserve upstream naming and contribution rules in forks. Treat a repository rename as a separate migration. Check clone URLs, badges, download links, update feeds, workflows and deployed integrations before and after the change.

## Files to include

| File | Purpose |
| --- | --- |
| `README.md` | Explain the project, show it, link to the download or demo, list requirements, and give quick-start, build and test instructions. Include limitations and license information. |
| `CONTRIBUTING.md` | Document the branch and commit conventions, local checks, review steps and screenshot commands. |
| `AGENTS.md` | Give coding agents exact commands, architecture boundaries, safe test data and project-specific constraints. Link to the contributor guide for shared conventions. |
| `RELEASING.md` | For published software, document versioning, artifact creation, signing, verification and recovery. |
| `SECURITY.md` | For maintained public software, provide a verified private reporting channel and supported versions. |
| License and notices | Preserve existing terms and dependency attribution. Choose a license explicitly for each new project. |

Use issue templates for recurring reports and a short PR checklist. Keep roadmap items separate from shipped functionality. Use GitHub Releases as the default user-facing changelog.

## Discoverability and public access

Someone arriving from search or a shared link should understand the project and reach its download, demo or quick start from the first screen of the README, even when signed out.

- **GitHub About** — Write one sentence naming the problem, audience and platform. Pick a few specific topics people would search for, covering the use case and technology. Set the website field to a stable demo, project site, documentation or releases page.
- **README** — Put one primary action directly under the introduction, before the first large image. For apps, link the verified installer and release notes, label pre-releases explicitly and show platform requirements. For web apps, link a stable public demo with sample data and a local fallback. For developer tools, link the shortest working example. Include a clear route to help or report a problem.
- **Profile and sharing** — Pin representative maintained projects. Use a recognizable social preview with the product name and a real screenshot where appropriate. Cross-link related projects when the connection helps a visitor.
- **Link checks** — Check relative documentation links and image paths on pull requests. After a release, deployment or rename, follow public links signed out. Verify the intended page appears, try one core demo action or compare the downloaded file with its published checksum. Recheck external links periodically and retry temporary outages before reporting a broken link.

Apply these checks to projects intended for public use. Keep private repositories and environments private.
