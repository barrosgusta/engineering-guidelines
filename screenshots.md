# Screenshots and visual review

Store current documentation images in `docs/screenshots/`. Use stable descriptive names and replace outdated captures in place. Keep temporary comparisons and test output outside Git.

- Capture the running UI with a reproducible sample profile. Keep window size, language, scale, selection and sample data consistent between appearances. Use optimized WebP where appropriate for web projects.
- Pair light and dark captures for the main view and key workflows. Use a README `<picture>` element with meaningful alt text. Show one primary view near the top and place supporting screenshots beside the features they explain.
- For UI changes, check the minimum supported width, ordinary window size and both appearances. Check empty, populated and error states where relevant. Include before and after images in the PR for meaningful visual changes.
- Inspect the images at README display size for clipped controls, unreadable labels and stale data. Use synthetic content. Exclude usernames, personal paths, credentials, notifications, unrelated windows and private data.

## Native macOS window captures

Use the [AirReps EQ dark-mode screenshot](https://github.com/barrosgusta/airreps-eq/blob/main/docs/screenshots/airreps-eq-dark.png) as the visual reference for **both light and dark mode** in READMEs, documentation and release notes.

1. Bring the app window to the front in windowed mode. Keep the full title bar, traffic-light controls, toolbar and rounded corners visible. Use the same window dimensions and sample state for both appearances.
2. Press **⇧⌘4**, then **Space**, and click the window. Leave Option released to retain the native shadow. For scripted captures, use `screencapture -x -t png -l "$window_id" "$output"` with the running app’s window ID. Omit `-o`, which removes the shadow.
3. Save the original Retina 2× PNG with transparency and the full macOS shadow intact. Avoid cropping the shadow, flattening the background or adding a simulated frame. Check the result on both light and dark README backgrounds.

Use offscreen SwiftUI renders for layout tests only. For a sheet, capture the sheet with its parent window so the action has context. Document the sample profile, window size in points and capture steps in `CONTRIBUTING.md`.
