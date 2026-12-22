# Automated QA incident log

## Incident 001 — runner discovery
CI 51073997089 failed because Vitest discovered Playwright. Corrected in f943719. CI 51074448383 confirms unit runner isolation, but src-only filter omitted 3 contract tests. Replaced with explicit e2e exclusion to preserve all unit tests.

## Incident 002 — Vite ambient types
CI 51074448383: 37 Python and 66 engine tests passed, TypeScript build failed TS2339 ImportMeta.env. Added standard vite/client ambient declaration. Revalidation pending. Browser test not reached.

No manual user testing required. No APK or complete gameplay mode certified.

## Incident 003 — browser runner OS compatibility
CI 51075543917 confirms incident 001 and 002 resolved: 37 Python, 69 Vitest, production build 1.92 s. Chromium install failed because Playwright 1.52 does not support ubuntu26.04-x64. Pin runner to Ubuntu 24.04, supported by Playwright 1.52. Revalidation pending. Browser test not reached.

## Closure
CI 51075927775 and 51076295623 passed. Incidents 001–003 closed. Latest: 37 Python, 79 Vitest, 2 Playwright tests, web build 2.75 s. Browser evidence artifact 17553958118.
