# Verification record

| Item | Value |
|---|---|
| Upstream repository | https://github.com/unjs/scule |
| Upstream commit | `5bc68048caad7c0e7de35842c83a510e8e1a7c4f` (2026-03-11) |
| Package tested | `scule@1.3.0` from npm (installed with `--ignore-scripts`) |
| Source ↔ package | Runtime logic in `src/index.ts` at the commit above compared by reading with `node_modules/scule/dist/index.mjs`; identical logic |
| Runtime | Node.js v26.13.0 |
| TypeScript | 5.9.3, `--strict --module nodenext --moduleResolution nodenext` |
| OS | Windows 10 (10.0.19045) |
| Date | 2026-11-28 |
| License check | `LICENSE` file read: MIT License, © Pooya Parsa |

## Status legend
- **Verified:** executed on the environment above; output matched the documentation exactly.
- **Read-from-code:** derived by reading source or config; not executed.
- **Assumption:** neither run nor read directly.

## Executed checks
`examples/docs-check.mjs` asserts every example output that appears in README.md, docs/getting-started.md and docs/api-reference.md: **88 assertions, 88 passed, 0 failed.** `examples/types.ts` is meant to fail type-checking: each `const _x: 0 = x` line makes `tsc` print the inferred type. `examples/probe.mjs` and `examples/probe2.cjs` are the exploratory probes (ESM and CommonJS) used to discover behaviour.

| # | Claim / example | Where | Status |
|---|---|---|---|
| 1 | Quickstart output (`userId`, `OrderItem`, `primary-button`, `Content-Type`) | README | Verified (`examples/quickstart.mjs`) |
| 2 | "All functions at a glance" table (10 rows) | README | Verified (docs-check) |
| 3 | Package exports exactly 11 functions | API ref | Verified (`Object.keys` in ESM and CJS: 11) |
| 4 | CommonJS `require("scule")` works | README, API ref | Verified (`probe2.cjs`) |
| 5 | Getting-started script output (3 lines) | Getting started | Verified (`examples/getting-started.mjs`) |
| 6 | `camelCase("API_KEY")` → `aPIKEY`; with normalize → `apiKey` | Getting started, API ref | Verified |
| 7 | Space is not a default separator; custom `[" "]` splits | Getting started, API ref | Verified |
| 8 | `camelCase("hello world".split(" "))` → `helloWorld` | Getting started | Verified |
| 9 | `titleCase` lowercases minor words including the first word | Getting started, API ref | Verified |
| 10 | Minor-word list (18 words) | API ref | Read-from-code (`titleCaseExceptions` regex) |
| 11 | Splitting rules 1–3 | API ref | Read-from-code; each rule illustrated by verified examples |
| 12 | Digit behaviour table (5 rows) | API ref | Verified |
| 13 | Empty words from leading/repeated separators; train/title drop them, kebab keeps them | API ref | Verified |
| 14 | Non-ASCII letters (`ÄpfelÖl`, `éclair`) | API ref | Verified |
| 15 | Converters return `""` for no argument, `""`, `null`, number (7 functions × 4 inputs) | API ref | Verified |
| 16 | `upperFirst(5)`, `lowerFirst(5)`, `kebabCase([1,2])` throw `TypeError`; `upperFirst(null)` → `""` | API ref | Verified |
| 17 | All per-function examples (camel, pascal, kebab, snake, flat, train, title, split, upper/lowerFirst) | API ref | Verified (docs-check) |
| 18 | `trainCase("FooBARb")` → `Foo-BA-Rb` (upstream README says `Foo-Ba-Rb`) | API ref | Verified |
| 19 | `separators` replaces defaults; multi-character separators never match | API ref | Verified (`"a-b c"`, `"a::b"`) |
| 20 | `snakeCase`/`flatCase` are `kebabCase` with `_` / `""` | API ref | Read-from-code |
| 21 | `isUppercase` result table, incl. digit → `undefined`, `"AB"` → `true` | API ref | Verified |
| 22 | Literal result types (`"FooBarBaz"`, `["foo","Bar","baz"]`, `PascalCase<"hello-world">` = `"HelloWorld"`) | API ref | Verified (`examples/types.ts` with tsc) |
| 23 | Type limitations table (3 rows) | API ref | Verified (tsc diagnostics) |
| 24 | Cause of the type limitations | API ref | Read-from-code (`src/types.ts`, `src/index.ts`) |
| 25 | Exported type names and defaults | API ref | Read-from-code (`src/types.ts`) |
| 26 | Getting-started tested on Node 26 only; "should work" on other ESM-capable versions | Getting started | Assumption, stated as such |
| 27 | Repository layout, scripts, CI steps, Node 18 in CI, pnpm 9.0.6 | Onboarding | Read-from-code (`package.json`, `ci.yml`, `autofix.yml`) |
| 28 | `TrainCase` has no type test | Onboarding | Read-from-code (no match in `test/types.test-d.ts`) |
| 29 | Development commands work | Onboarding | **Verified with npm, not pnpm** (2026-11-28, Node 26.13.0, Windows 10). Dependencies installed with `npm install --ignore-scripts` from the declared version ranges (pnpm and Corepack unavailable, so the `pnpm-lock.yaml` versions were not used; resolved vitest 1.6.1, typescript 5.9.3, unbuild 2.0.0, eslint 8.57.1, prettier 3.10.1). `vitest run --typecheck --coverage`: 75/75 tests passed, no type errors, 100% statements / 84.21% branches. `unbuild` built all 5 dist files. `eslint` clean. `prettier -c src test` **failed on 4 files because of CRLF line endings** from Windows `core.autocrlf=true`, and passed with `--end-of-line auto`. `pnpm dev` (watch mode) not run. |
| 30 | Windows CRLF troubleshooting note | Onboarding | Verified (see row 29) |

## Upstream documentation gaps this sample addresses
1. `isUppercase` is exported but undocumented.
2. `kebabCase`'s `joiner` parameter is undocumented.
3. Array input (all converters) is undocumented.
4. The upstream README example `trainCase("FooBARb")` → `Foo-Ba-Rb` does not match actual output `Foo-BA-Rb`.
5. Undocumented gotchas: `aPIKEY`, space not a separator, first-word lowercasing in `titleCase`, digit splitting, empty words, single-character separators, the `TypeError` cases.
6. Exported TypeScript types and their literal-type limitations are undocumented.
7. The `splitByCase` section has no example, and `snakeCase`/`flatCase` have no signatures.
