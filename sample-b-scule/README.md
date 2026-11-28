# scule

**Small, dependency-free string case conversion for JavaScript and TypeScript.**

scule turns identifiers like `user_id`, `order-item` or `XMLHttpRequest` into the case you need: `camelCase`, `PascalCase`, `kebab-case`, `snake_case`, `flatcase`, `Train-Case` and `Title Case`. When you pass a string literal, TypeScript infers the converted literal type for most functions.

> Independent documentation sample written against scule **1.3.0** (upstream commit `5bc6804`). Not official scule documentation. See [NOTICE.md](./NOTICE.md).

## Why scule

- **One splitting rule for everything.** Every converter uses the same word splitter (`splitByCase`), so `camelCase(x)` and `kebabCase(x)` always agree on where the words are.
- **Acronyms are kept by default.** `pascalCase("FooBAR")` stays `FooBAR`; pass `{ normalize: true }` to get `FooBar`.
- **Works with arrays of words** as well as strings: `kebabCase(["Foo", "Bar"])` → `foo-bar`.
- **ESM and CommonJS** builds, with TypeScript declarations.

## Install

```bash
npm install scule
```

## Quickstart (2 minutes)

Create `quickstart.mjs`:

```js
import { camelCase, kebabCase, pascalCase, trainCase } from "scule";

console.log(camelCase("user_id"));          // property name
console.log(pascalCase("order-item"));      // class / component name
console.log(kebabCase("PrimaryButton"));    // CSS class / file name
console.log(trainCase("content_type"));     // HTTP header name
```

Run it:

```bash
node quickstart.mjs
```

Output:

```text
userId
OrderItem
primary-button
Content-Type
```

CommonJS works the same way: `const { camelCase } = require("scule");`.

## All functions at a glance

| Function | Example input | Output |
|---|---|---|
| `camelCase` | `"foo-bar_baz"` | `"fooBarBaz"` |
| `pascalCase` | `"foo-bar_baz"` | `"FooBarBaz"` |
| `kebabCase` | `"fooBar_Baz"` | `"foo-bar-baz"` |
| `snakeCase` | `"foo-barBaz"` | `"foo_bar_baz"` |
| `flatCase` | `"foo-barBaz"` | `"foobarbaz"` |
| `trainCase` | `"content_type"` | `"Content-Type"` |
| `titleCase` | `"this-IS-aTitle"` | `"This is a Title"` |
| `upperFirst` / `lowerFirst` | `"hello world!"` | `"Hello world!"` |
| `splitByCase` | `"fooBar_baz"` | `["foo", "Bar", "baz"]` |
| `isUppercase` | `"A"` | `true` |

Every value in this table was produced by running scule 1.3.0 (see [VERIFICATION.md](./VERIFICATION.md)).

## Documentation

- [Getting started](./docs/getting-started.md): a tested walkthrough converting API payload keys, plus the three behaviours that surprise most new users.
- [API reference](./docs/api-reference.md): every export, its parameters and defaults, edge cases, and known TypeScript type limitations.
- [Contributor onboarding](./docs/onboarding.md): repository layout and the development workflow.

## License

scule is MIT-licensed by its authors. This documentation sample is described in [NOTICE.md](./NOTICE.md).
