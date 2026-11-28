# scule API reference

Covers **scule 1.3.0** (npm). The runtime code was compared with upstream commit `5bc68048` (2026-03-11): the logic in `src/index.ts` matches the published `dist/index.mjs`. Every example output on this page was produced by running the package. Claims marked *(from source)* were read from the code and not executed. See [VERIFICATION.md](../VERIFICATION.md).

```js
import { camelCase } from "scule";          // ESM
const { camelCase } = require("scule");    // CommonJS
```

The package exports exactly 11 functions (`camelCase`, `flatCase`, `isUppercase`, `kebabCase`, `lowerFirst`, `pascalCase`, `snakeCase`, `splitByCase`, `titleCase`, `trainCase`, `upperFirst`) and the TypeScript types listed under [Types](#types).

**Empty and invalid input.** The seven converters return `""` and `splitByCase` returns `[]` when called with no argument, `""`, `null` or a number (all tested). Two cases **do throw** a `TypeError`:

- `upperFirst` / `lowerFirst` given a truthy non-string such as `5`;
- any converter given an array that contains non-strings, e.g. `kebabCase([1, 2])`.

`upperFirst(null)` returns `""`. Validate untrusted input before calling these helpers.

---

## How words are split

All converters that take a string first call [`splitByCase`](#splitbycasestr-separators) with the **default separators** `-`, `_`, `/`, `.`. A new word starts:

1. at every separator character (the separator itself is dropped);
2. where a lowercase letter is followed by an uppercase letter: `fooBar` → `foo`, `Bar`;
3. before the last capital of an uppercase run that is followed by a lowercase letter: `XMLHttpRequest` → `XML`, `Http`, `Request`.

Digits are neither upper- nor lowercase, so they stick to the word before them. A capital right after a digit starts a new word only when a lowercase letter follows it (rule 3):

| Input | `splitByCase` result |
|---|---|
| `"foo2Bar"` | `["foo2", "Bar"]` |
| `"v2Api"` | `["v2", "Api"]` |
| `"HTML5Parser"` | `["HTML5", "Parser"]` |
| `"a1B"` | `["a1B"]` |
| `"fooBAR2baz"` | `["foo", "BAR2baz"]` |

Leading or repeated separators produce **empty words**: `splitByCase("-foo")` → `["", "foo"]`, `splitByCase("foo--bar")` → `["foo", "", "bar"]`. `trainCase` and `titleCase` drop empty words; `kebabCase`, `snakeCase` and `flatCase` keep them (`kebabCase("foo--bar")` → `"foo--bar"`).

Letters outside ASCII are handled through `toLowerCase`/`toUpperCase`: `splitByCase("ÄpfelÖl")` → `["Äpfel", "Öl"]`.

---

## Converters

All converters accept either a **string** (split as above) or an **array of words** (used as-is, without splitting). Called with no argument or an empty string, they return `""`.

### `camelCase(str?, opts?)`

| Parameter | Type | Default | Description |
|---|---|---|---|
| `str` | `string \| readonly string[]` | none | Input string or list of words |
| `opts.normalize` | `boolean` | `false` | Lowercase each word before capitalising it |

Returns `string`: the `pascalCase` result with its first character lowercased.

```js
camelCase("foo-bar_baz");                    // "fooBarBaz"
camelCase(["Hello", "World"]);               // "helloWorld"
camelCase("Foo-BAR", { normalize: true });   // "fooBar"
camelCase("API_KEY");                        // "aPIKEY"  (uppercase run preserved)
camelCase("API_KEY", { normalize: true });   // "apiKey"
```

### `pascalCase(str?, opts?)`

Same parameters as `camelCase`. Capitalises the first character of every word and joins the words with no separator.

```js
pascalCase("foo-bar_baz");                   // "FooBarBaz"
pascalCase("FooBAR");                        // "FooBAR"
pascalCase("FooBAR", { normalize: true });   // "FooBar"
pascalCase(["foo", "BAR"]);                  // "FooBAR"
```

### `kebabCase(str?, joiner?)`

| Parameter | Type | Default | Description |
|---|---|---|---|
| `str` | `string \| readonly string[]` | none | Input string or list of words |
| `joiner` | `string` | `"-"` | String placed between words |

Returns `string`. Every word is lowercased; there is no `normalize` option because none is needed.

```js
kebabCase("fooBar_Baz");        // "foo-bar-baz"
kebabCase("XMLHttpRequest");    // "xml-http-request"
kebabCase("fooBar", "|");       // "foo|bar"   (custom joiner)
kebabCase(["a", "b"], ".");     // "a.b"
```

The `joiner` parameter is not mentioned in the upstream README. `snakeCase` and `flatCase` are `kebabCase` with joiners `"_"` and `""` *(from source)*.

### `snakeCase(str?)`

`kebabCase(str, "_")`.

```js
snakeCase("foo-barBaz");   // "foo_bar_baz"
snakeCase(["A", "b"]);     // "a_b"
```

### `flatCase(str?)`

`kebabCase(str, "")`: all words lowercased and joined with nothing.

```js
flatCase("foo-barBaz");    // "foobarbaz"
```

### `trainCase(str?, opts?)`

Also called HTTP-Header-Case. Same parameters as `camelCase`. Capitalises the first character of every word, drops empty words and joins with `-`.

```js
trainCase("content_type");                          // "Content-Type"
trainCase("FooBARb");                               // "Foo-BA-Rb"
trainCase("WWWAuthenticate");                       // "WWW-Authenticate"
trainCase("WWWAuthenticate", { normalize: true });  // "Www-Authenticate"
trainCase("foo--bar");                              // "Foo-Bar"   (empty word dropped)
```

> **Correction to the upstream README:** it gives `trainCase("FooBARb")` as `Foo-Ba-Rb`. scule 1.3.0 actually returns `Foo-BA-Rb`. Without `normalize`, characters after the first in each word are never lowercased.

### `titleCase(str?, opts?)`

Same parameters as `camelCase`. Joins words with a space. Words matching this list, case-insensitively, are lowercased wherever they appear, **including the first word**: `a, an, and, as, at, but, by, for, if, in, is, nor, of, on, or, the, to, with`. Every other word gets its first character capitalised; with `normalize: true` the word is lowercased first.

```js
titleCase("this-IS-aTitle");                     // "This is a Title"
titleCase(["war", "and", "peace"]);              // "War and Peace"
titleCase("the-lord-of-the-rings");              // "the Lord of the Rings"
titleCase("HELLO-world");                        // "HELLO World"
titleCase("HELLO-world", { normalize: true });   // "Hello World"
```

---

## Helpers

### `splitByCase(str, separators?)`

| Parameter | Type | Default | Description |
|---|---|---|---|
| `str` | `string` | none | Input to split |
| `separators` | `readonly string[]` | `["-", "_", "/", "."]` | Characters that separate words. **Each entry must be a single character.** The input is scanned one character at a time, so multi-character entries never match. |

Returns `string[]`. Case is preserved and separators are removed. A non-string or empty `str` returns `[]`.

```js
splitByCase("fooBar_baz-qux/quux.corge");  // ["foo", "Bar", "baz", "qux", "quux", "corge"]
splitByCase("XMLHttpRequest");             // ["XML", "Http", "Request"]
splitByCase("foo bar");                    // ["foo bar"]   (space is not a default separator)
splitByCase("foo bar", [" "]);             // ["foo", "bar"]
splitByCase("a:b", [":"]);                 // ["a", "b"]
splitByCase("a::b", ["::"]);               // ["a::b"]      (multi-character separator ignored)
splitByCase("");                           // []
```

Passing `separators` **replaces** the defaults; it does not add to them.

### `upperFirst(str)` / `lowerFirst(str)`

Change the case of the first character only and return the rest unchanged. Return `""` for empty, `null` or missing input. Throw `TypeError` for a truthy non-string such as a number.

```js
upperFirst("hello world!");   // "Hello world!"
lowerFirst("Hello world!");   // "hello world!"
upperFirst("éclair");         // "Éclair"
upperFirst("");               // ""
```

### `isUppercase(char?)`

Undocumented upstream, but exported. Reports whether a character is uppercase.

| Input | Result |
|---|---|
| `"A"`, `"Ä"` | `true` |
| `"a"`, `"-"`, `""`, no argument | `false` |
| any string containing a digit, e.g. `"1"` | `undefined` |

It compares the whole string with its lowercased form *(from source)*, so a multi-character string also works: `isUppercase("AB")` → `true`.

---

## Types

Exported from the package root (`import type { … } from "scule"`):

| Type | Meaning |
|---|---|
| `CaseOptions` | `{ normalize?: boolean }` |
| `SplitByCase<T, Separator = "-" \| "_" \| "/" \| ".">` | Tuple of words for a literal string |
| `PascalCase<T, Normalize>`, `CamelCase<T, Normalize>` | Literal result types |
| `KebabCase<T, Joiner = "-">`, `SnakeCase<T>`, `FlatCase<T, Joiner = "">` | Literal result types |
| `TrainCase<T, Normalize, Joiner = "-">` | Literal result type (see limitations) |
| `JoinByCase<T, Joiner>` | Lowercased words joined by `Joiner` |

With literal input, results are typed as literals:

```ts
const a = pascalCase("foo-bar_baz");   // type "FooBarBaz"
const i = splitByCase("fooBar_baz");   // type ["foo", "Bar", "baz"]
type P = PascalCase<"hello-world">;    // "HelloWorld"
```

With non-literal `string` input, the result type is `string`.

### Known TypeScript type limitations

Checked with TypeScript 5.9.3 (`--strict`). These are **type-level only**; runtime values are correct.

| Call | Runtime value | Inferred type |
|---|---|---|
| `trainCase("content_type")` | `"Content-Type"` | `"-ContentType"` |
| `titleCase("hello-world")` | `"Hello World"` | `" HelloWorld"` |
| `pascalCase("FooBAR", { normalize: true })` | `"FooBar"` | `"FooBar" \| "FooBAR"` |

*(from source)* In `TrainCase`, the string branch passes `Joiner` in the accumulator position of the internal `CapitalizedWords` helper, and `Normalize` is not passed. The `pascalCase` implementation signature declares `opts?: CaseOptions` instead of the generic options type, so `normalize` widens to `boolean`. If you rely on literal result types from `trainCase` or `titleCase`, annotate the result as `string`.
