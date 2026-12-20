# Reviewing platform APIs

Check for newer APIs before implementing or revising a feature that depends on a platform, framework or external service. Repeat this review when raising the minimum supported version or replacing a deprecated API. For documentation-only changes, a short “No API changes” in the PR is enough.

## Choose an API

1. Describe the user-visible behavior first. Search the current official documentation and release notes for that behavior, including adjacent frameworks. Check for replacements and deprecations.
2. Compare the installed SDK or package declarations with the versions in CI and the oldest supported runtime. Check which permissions, entitlements, extension targets and distribution steps the API needs.
3. Prefer the newest public API that meets the requirement reliably. If the new API cannot preserve compatibility, provide a fallback or document why the existing implementation is still appropriate. Treat a higher minimum version as an explicit product decision.
4. Exercise the feature in the packaged product on a supported runtime. Verify the fallback separately, including denied access where relevant. Record untested combinations. Building against a new SDK alone does not establish runtime behavior.

## Include evidence in the PR

Link to the official sources. Name the SDK and runtime versions you checked, the API chosen, the reason for the choice and how the fallback behaves. A short paragraph under Compatibility is enough.

For example, a Mac download manager can use [Live Activities](https://developer.apple.com/videos/play/tech-talks/111467/) for temporary progress and keep a [menu bar extra](https://developer.apple.com/documentation/swiftui/menubarextra) for persistent controls. Check the activity on a supported Mac and run the menu alone when activities are unavailable. Confirm that the packaged app contains the required extension.

See the [macOS](platforms/macos.md), [.NET](platforms/dotnet.md) and [web](platforms/web.md) guides for platform-specific checks.
