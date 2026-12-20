# Security and data handling

- Keep credentials, signing keys, machine-specific configuration, private helpers, real profiles, build products and installers out of source control. Use disposable data for file operations and test recovery when a change can affect user data.

- Confirm private reporting works before linking it in SECURITY.md. Identify maintained releases and the information a reporter can safely include. Keep sensitive reports and reproductions private.
- Grant workflows the minimum permissions. Pin external actions to reviewed commit hashes, pass PR text through environment variables and keep untrusted code away from signing or deployment secrets.
- Track dependencies and licenses. Review automated update PRs and run the usual tests. Replace exposed credentials promptly and coordinate disclosure with affected maintainers.
- Test backup and restore with disposable profiles. Verify paths, permissions, failure handling and rollback before enabling destructive operations.
