# Native macOS apps

Keep the bundle identifier stable, use a numeric marketing version and increment the build number. Keep the full beta tag in release metadata. Test the app bundle from a clean build with an isolated profile. Verify keyboard navigation, resizing and accessibility. Exercise upgrades using a disposable copy of an older profile.

Ship a drag-to-Applications DMG. For new download URLs, use a versioned filename such as `Tideport-0.7.0-beta.1-macOS-arm64.dmg`. Preserve existing filename contracts used by update clients. Publish the SHA-256 digest in the notes or a checksum file. Verify the mounted image, Applications link, copied app, architecture, bundled dependencies and signature. Clearly label ad hoc builds. Reserve stable public releases for Developer ID signed and notarized builds.

## Current APIs

Follow the [API review](../api-review.md) before each change involving an Apple framework. Check [Apple technology updates](https://developer.apple.com/documentation/updates), [macOS release notes](https://developer.apple.com/documentation/macos-release-notes), [Xcode release notes](https://developer.apple.com/documentation/xcode-release-notes) and the [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/). Search by capability across frameworks. A screenshot can show the desired interaction without identifying the implementation.

Compare `xcodebuild -version` and `xcrun --sdk macosx --show-sdk-version` with CI. Verify availability in the SDK declarations. Use compile-time checks for missing modules or declarations and runtime availability checks on supported older systems. Verify the shipped app, including any embedded extension, with the feature enabled and unavailable.

## Development

Keep a shared scheme or a Swift package that opens in Xcode. State the minimum macOS, Xcode and Swift versions, architectures and dependencies. Check in formatting settings. Keep user settings, DerivedData, local libraries and signing credentials outside Git.

For a Swift package, start with `swift build` and `swift test -c release -Xswiftc -warnings-as-errors`. For Xcode projects, document the shared scheme and destination for `xcodebuild test`. Check both appearances using [native window captures](../screenshots.md).
