# .NET

Follow the [API review](../api-review.md). Check framework and package release notes, target framework support and the SDK selected by `global.json` where present.

State the supported SDK, target frameworks and the solution or project path. Use the repository’s SDK selection, .editorconfig and nullable settings. Document workloads, environment variables and local services.

```sh
dotnet restore
dotnet format --verify-no-changes --no-restore
dotnet build --configuration Release --no-restore
dotnet test --configuration Release --no-build
```

Run from the solution directory and specify a solution explicitly when ambiguous. Include integration tests with seeded local services where needed. Keep secrets in the local secret store. Verify migrations, upgrade and rollback on a disposable database. For a distributable, publish to a fresh directory and test it on a supported target without relying on developer-only files.
