# Native macOS apps

Keep the distributed app’s bundle identifier stable, use a numeric marketing version and increment the build number. Keep the full beta tag in release metadata. Test the app bundle from a clean build with an isolated profile. Verify keyboard navigation, resizing and accessibility. Exercise upgrades using a disposable copy of an older profile.

Ship a drag-to-Applications DMG. For new download URLs, use a versioned filename such as `Tideport-0.7.0-beta.1-macOS-arm64.dmg`. Preserve existing filename contracts used by update clients. Publish the SHA-256 digest in the notes or a checksum file. Verify the mounted image, Applications link, copied app, architecture, bundled dependencies and signature. Clearly label ad hoc builds. Reserve stable public releases for Developer ID signed and notarized builds.

## Current APIs

Follow the [API review](../api-review.md) before each change involving an Apple framework. Check [Apple technology updates](https://developer.apple.com/documentation/updates), [macOS release notes](https://developer.apple.com/documentation/macos-release-notes), [Xcode release notes](https://developer.apple.com/documentation/xcode-release-notes) and the [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/). Search by capability across frameworks. A screenshot can show the desired interaction without identifying the implementation.

Compare `xcodebuild -version` and `xcrun --sdk macosx --show-sdk-version` with CI. Verify availability in the SDK declarations. Use compile-time checks for missing modules or declarations and runtime availability checks on supported older systems. Verify the shipped app, including any embedded extension, with the feature enabled and unavailable.

## Development

Keep a shared scheme or a Swift package that opens in Xcode. State the minimum macOS, Xcode and Swift versions, architectures and dependencies. Check in formatting settings. Keep user settings, DerivedData, local libraries and signing credentials outside Git.

For a Swift package, start with `swift build` and `swift test -c release -Xswiftc -warnings-as-errors`. For Xcode projects, document the shared scheme and destination for `xcodebuild test`. Check both appearances using [native window captures](../screenshots.md).

## Isolate development builds

Finder can [register an app when it discovers the bundle](https://developer.apple.com/library/archive/documentation/Carbon/Conceptual/LaunchServicesConcepts/LSCConcepts.html). A temporary home directory protects test data, but other apps on the Mac can still discover the test app and its extensions.

Make local builds use a development identity by default. Choose a stable ID for each channel and derive the extension IDs from their host. Keep the existing identity for public updates. For example, an app with one Live Activity could use these values.

| Setting | Development | Distribution |
| --- | --- | --- |
| Host | `org.example.Harbor.Dev` | `org.example.Harbor` |
| Extension | `org.example.Harbor.Dev.Activity` | `org.example.Harbor.Activity` |
| Activity link scheme | `harbor-dev-activity` | `harbor-activity` |
| Profile and default download folder name | `Harbor Dev` | `Harbor` |

- Give the development app a recognizable name. Separate preferences, app groups, keychain access, login items and writable paths where used. Omit public document and URL handlers from test builds. Check both ends of every [custom link](https://developer.apple.com/documentation/xcode/defining-a-custom-url-scheme-for-your-app).
- Set identities before extracting intent metadata and signing. Verify the signed host and each embedded extension, including version, entitlements and routing. Reject development identities in release packaging.
- Build release candidates in a fresh temporary directory. Eject test volumes and clean up only the copies the run created, including after failure. Keep installers, checksums and logs. Store historical bundles as verified archives, especially on removable volumes. Exercise the exact release in a disposable environment.
- Run a read-only check for duplicate and stale extension registrations before and after packaging. Include a negative fixture with a missing parent app. Report conflicts for targeted review. Never reset system registration databases from an app or CI job.

### Verify a Live Activity

Automate rendering with synthetic state. Verify that the card has visible content and changes with progress. In a separate system test, start the packaged app, expand the activity from the menu bar, check a live update and confirm its controls reach the correct app. An active session alone does not prove that macOS rendered the card.

Repeat after login or restart and after reconnecting removable build storage. Check the disabled or unavailable fallback. Record which checks ran, which required a graphical session and any remaining gaps.
