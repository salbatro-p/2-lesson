# Automated QA incident log

## Incident 001 — runner discovery
CI 51073997089 failed because Vitest discovered Playwright. Corrected in f943719. CI 51074448383 confirms unit runner isolation, but src-only filter omitted 3 contract tests. Replaced with explicit e2e exclusion to preserve all unit tests.

## Incident 002 — Vite ambient types
CI 51074448383: 37 Python and 66 engine tests passed, TypeScript build failed TS2339 ImportMeta.env. Added standard vite/client ambient declaration. Revalidation pending. Browser test not reached.

No manual user testing required. No APK or complete gameplay mode certified.
