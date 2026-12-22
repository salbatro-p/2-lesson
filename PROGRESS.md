# CalcForge production tracker

Core phases passed 1/7; active 2/7; pending 4/7. P00 lockfile/license audit outstanding.

P00 core CI passed; P01 active; P02 active; P03–P06 pending.

## P01 acceptance
1. Quantity 138/120 checked.
2. Topics 18/18 checked.
3. Minimum per topic 7/6 checked.
4. Linguistic review pending.
5. Candidate CI 138/138 checked.
6. Diversity partial.
7. Grader 276/276 checked; broader traps pending.
8. Preview 414/414 checked; release pending. CI preview artifact export added.

## P02 acceptance
1. Safe AST evaluator: 46 tests passed.
2. Sample comparator: initial tests passed.
3. Scalar/DNE/interval/convergence: implemented, CI pending.
4. Antiderivative component-offset comparison: implemented, CI pending; numerical limitations remain.
5. Adversarial/answer tests: 66 authored, 46 confirmed; target 60.
6. Integration and final acceptance pending.

## Automated QA infrastructure
1. Python and TypeScript CI: verified.
2. Preview bank and web build artifact export: authored, pending CI.
3. Browser/mobile E2E: pending.
4. Android emulator and APK tests: pending.

CI 51070776402: 37 Python and 49 Vitest passed; build passed. No APK.
