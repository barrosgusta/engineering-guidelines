# Web

Follow the [API review](../api-review.md). Compare the supported browsers and runtime versions with current compatibility data. Test feature detection and the fallback in a browser that lacks the capability.

Provide a stable demo with resettable synthetic data and a local fallback. List the runtime version, package manager, lockfile, required environment variables and service dependencies. Keep credentials out of browser bundles.

For an npm app with these scripts, run from the lockfile directory.

```sh
npm ci
npm run lint
npm test
npm run build
```

Use the equivalent frozen install and checks for the project’s actual tools. Test a core journey on mobile and desktop with keyboard navigation, loading, empty, error and populated states. Check contrast and reduced motion. Verify the production build, deep links and signed-out access to the demo. Keep previews separate from production and identify the previous deployment for rollback.
