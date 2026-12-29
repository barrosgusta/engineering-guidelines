# Releases and verification

- Use `vMAJOR.MINOR.PATCH` for stable tags and `vMAJOR.MINOR.PATCH-beta.N` for test builds. Increment the beta number for another build of the same version. Tag the exact commit that passed CI. Keep published tags and files immutable.
- Release notes should cover changes users can try, requirements, upgrade steps, known limitations and what was verified. Distinguish automated checks from hands-on validation. Re-download public artifacts and compare them with the verified originals.

## Publication checklist

1. Update the version, release notes and compatibility information. Complete the platform checks for [macOS](platforms/macos.md), [.NET](platforms/dotnet.md) or [web](platforms/web.md).
2. Verify the exact revision from a clean checkout. Record the toolchain, tests, manual checks, upgrade path and recovery steps. Verify the resulting artifact with disposable data. For macOS, check [build isolation and extension registration](platforms/macos.md#isolate-development-builds) before and after packaging.
3. Tag the tested commit and attach the verified files and digest to the draft. Check the title, filenames and pre-release flag. Publish when authorized.
4. Test the public page and download signed out. Check the digest and update the README, About link and documentation. Avoid a stable-only link when shipping a beta.
5. If a build fails in the field, flag the affected version, link a known-good version, explain data compatibility and ship a corrected tag. Keep old files and checksums intact.
