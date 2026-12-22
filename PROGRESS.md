# CalcForge tracker

P00 core CI passed (lockfile/licenses pending). P01 active: 138 candidates, 276 grader variants, 414 preview records verified; diversity/linguistic/release gates pending. P02 active: 66 engine tests verified; domain and integration gates pending. P03 active: first untimed Taktik practice UI and mobile browser test authored. P04–P06 pending.

Core phases passed 1/7; active 3/7; pending 3/7.

## QA incident 001
1. CI 51073997089: 37 Python and 69 Vitest assertions passed; preview artifact uploaded.
2. Overall job failed because Vitest discovered the Playwright spec.
3. Root cause correction: restrict Vitest to src; Playwright retains separate e2e directory.
4. Re-run automatically on main; browser acceptance pending.

No complete mode or APK.
