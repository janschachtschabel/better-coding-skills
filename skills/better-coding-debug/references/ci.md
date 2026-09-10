# CI and environment failures

Resolve the requested repository, PR/branch, commit and failed run. Use available
GitHub tools or authenticated CLI; do not silently switch targets.

1. Read the failing job and relevant log section, including the first useful
   error and final exit state. Ignore successful setup noise but retain context
   needed to distinguish install, build, test and infrastructure failures.
2. Compare runtime, lockfile, working directory, commands, OS and required
   configuration with the local environment. Check whether a secret is present,
   not its value. Never dump all environment variables.
3. Reproduce the failing command locally or in an isolated fixture when possible.
   A CI-only assertion or missing service is not fixed by retrying blindly.
4. Implement the verified correction if requested. Keep the CI check meaningful;
   do not remove tests, lower expectations or add broad ignores to turn it green.
5. Run the relevant local checks, then inspect the new remote run when available
   and authorized. Confirm it covers the new commit. Pending, skipped, missing
   logs and local success must not be reported as remote success.

For an external CI provider, use available authorized access or report its
details link and the evidence still needed. Do not install another provider or
request broader credentials as a default response to one missing log.
