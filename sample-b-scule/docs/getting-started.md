# Getting started with scule

This walkthrough takes about ten minutes. You will install scule, convert the keys of an API payload in both directions, and learn the three behaviours that most often surprise new users.

**Tested with:** scule 1.3.0, Node.js v26.13.0, Windows 10 (build 19045), on 2026-11-28. scule has no runtime dependencies and the code below uses only standard JavaScript. It should work on any Node.js version that supports ES modules and `Object.fromEntries`, but only the version above was tested.

## 1. Create a project and install

```bash
mkdir scule-demo
cd scule-demo
npm init -y
npm install scule
```

## 2. Convert API keys from snake_case to camelCase and back

Many backends return `snake_case` keys while JavaScript code prefers `camelCase`. Create `getting-started.mjs`:

```js
import { camelCase, snakeCase } from "scule";

// 1. Convert keys from a snake_case API response to camelCase
const apiResponse = { user_id: 42, first_name: "Ada", last_login_at: "2026-11-28" };
const toCamel = (obj) =>
  Object.fromEntries(Object.entries(obj).map(([k, v]) => [camelCase(k), v]));
const user = toCamel(apiResponse);
console.log(user);

// 2. Convert back before sending
const toSnake = (obj) =>
  Object.fromEntries(Object.entries(obj).map(([k, v]) => [snakeCase(k), v]));
console.log(toSnake(user));

// 3. Acronyms: preserved by default, normalized on request
console.log(camelCase("API_KEY"), camelCase("API_KEY", { normalize: true }));
```

Run it with `node getting-started.mjs`. Output:

```text
{ userId: 42, firstName: 'Ada', lastLoginAt: '2026-11-28' }
{ user_id: 42, first_name: 'Ada', last_login_at: '2026-11-28' }
aPIKEY apiKey
```

The helpers only convert top-level keys. For nested objects, call them recursively.

## 3. Three behaviours to know before you ship

### 3.1 Uppercase runs are preserved unless you pass `normalize: true`

The last line above shows the effect: `camelCase("API_KEY")` returns `aPIKEY`. scule keeps the words `API` and `KEY` as written and lowercases only the very first character. If your input may contain all-caps words, pass `{ normalize: true }` to `camelCase`, `pascalCase`, `trainCase` or `titleCase`. `kebabCase`, `snakeCase` and `flatCase` always lowercase, so they need no option.

### 3.2 Spaces are not word separators by default

The default separators are `-`, `_`, `/` and `.`. A space is not one of them:

```js
splitByCase("foo bar");        // ["foo bar"]
splitByCase("foo bar", [" "]); // ["foo", "bar"]
```

The converters (`camelCase` and the rest) always use the default separators and cannot take custom ones. To convert human text, split it yourself and pass an **array of words**. Every converter accepts arrays:

```js
camelCase("hello world".split(" ")); // "helloWorld"
```

(`camelCase(["Hello", "World"])` returns `"helloWorld"`, verified.)

### 3.3 `titleCase` lowercases short words, even the first one

`titleCase` lowercases a fixed list of minor words (`a, an, and, as, at, but, by, for, if, in, is, nor, of, on, or, the, to, with`) wherever they appear, including at the start:

```js
titleCase("the_art_of_computer_programming"); // "the Art of Computer Programming"
```

If you need a capitalised first word, apply `upperFirst` to the result.

## Next steps

- Look up exact signatures and edge cases in the [API reference](./api-reference.md).
- Using TypeScript? Read [Known TypeScript type limitations](./api-reference.md#known-typescript-type-limitations) before relying on literal result types from `trainCase` or `titleCase`.
