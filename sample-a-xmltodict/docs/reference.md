# API reference — xmltodict 1.0.4

Derived from `xmltodict.py` at upstream commit `6e29fba`. Status: behaviour **verified by execution** on CPython 3.13.17 (see [../VERIFICATION.md](../VERIFICATION.md)).

The module exposes two functions and one exception:

| Name | Purpose |
|---|---|
| `xmltodict.parse(xml_input, ...)` | XML → `dict` (or streaming callbacks) |
| `xmltodict.unparse(input_dict, ...)` | `dict` → XML string, or written to a file-like object |
| `xmltodict.ParsingInterrupted` | Raised when a streaming callback returns a false-ish value |

---

## `parse()`

```python
xmltodict.parse(xml_input, encoding=None, expat=expat, process_namespaces=False,
                namespace_separator=':', disable_entities=True,
                process_comments=False, **kwargs)
```

### Input
`xml_input` may be:
- a `str` (encoded with `encoding`, default UTF-8, before parsing);
- `bytes`;
- a file-like object with `.read()`, parsed with `ParseFile`;
- a **generator** of string/bytes chunks, fed to the parser one by one. Detection uses `inspect.isgenerator`, so other iterables such as lists are *not* treated as chunk streams.

### Parameters
| Parameter | Default | Behaviour |
|---|---|---|
| `encoding` | `None` | Passed to `expat.ParserCreate`. For `str` input it is also the encoding used to turn the string into bytes. |
| `expat` | stdlib `xml.parsers.expat` | Any module offering `ParserCreate` (e.g. a hardened expat). |
| `process_namespaces` | `False` | When `True`, names become `<namespace-uri><separator><local-name>`, and each element that declares namespaces gets an `@xmlns` mapping `{prefix: uri}` (`''` for the default namespace). When `False`, `xmlns` declarations appear as ordinary attributes. |
| `namespace_separator` | `':'` | Separator used when expanding names. Only relevant with `process_namespaces=True`. |
| `namespaces` | `None` | `{uri: short_prefix}`. A URI mapped to `''` or `None` is dropped from names; an unmapped URI is kept in full. |
| `disable_entities` | `True` | Any entity declaration raises `ValueError("entities are disabled")`. |
| `process_comments` | `False` | Store comments under `comment_key` in the containing element. |
| `comment_key` | `'#comment'` | Key for comments. |
| `xml_attribs` | `True` | Include attributes, prefixed with `attr_prefix`. `False` drops them. |
| `attr_prefix` | `'@'` | Prefix for attribute keys. |
| `cdata_key` | `'#text'` | Key for text when an element also has attributes or children. |
| `cdata_separator` | `''` | Joins multiple text chunks of one element. |
| `strip_whitespace` | `True` | Strip text; whitespace-only text becomes `None`. Also strips comment text. |
| `force_list` | `None` | `True` (every element becomes a list), a container of names tested with `in` (use a tuple or set: **a `str` matches substrings**), or a callable `(parent_path, key, value) -> bool`. |
| `force_cdata` | `False` | Same forms as `force_list`. When it matches, text is stored as `{cdata_key: text}` even without attributes. **No CDATA section is involved.** |
| `postprocessor` | `None` | `f(path, key, value) -> (key, value)` or `None`. `None` drops the item; for attributes, any false-ish return drops the attribute. Runs before `force_list` is applied. |
| `dict_constructor` | `dict` | Mapping type used for results (e.g. `collections.OrderedDict`). |
| `item_depth` | `0` | `0` returns the whole document. `> 0` turns on streaming mode (below). |
| `item_callback` | always `True` | Streaming callback `f(path, item) -> bool`. |

### Output shape
- An element containing only text maps to the text (a `str`), or `None` if empty.
- Attributes and children map to keys in a dict. Text alongside them goes under `cdata_key`.
- Repeated sibling names become a list; a single occurrence stays a scalar unless `force_list` matches.

### Streaming mode
With `item_depth=N > 0`:
- every element at depth `N` is passed to `item_callback(path, item)` when it closes;
- `path` is a list of `(name, attrs_or_None)` from the root to that element;
- the item is **not** attached to its parent, so memory stays flat;
- `parse()` returns `None`;
- if the callback returns a false-ish value, `xmltodict.ParsingInterrupted` is raised.

### Errors
- `xml.parsers.expat.ExpatError` for malformed XML (raised by expat).
- `ValueError("entities are disabled")` for an entity declaration when `disable_entities=True`.
- `ParsingInterrupted` as described above.

---

## `unparse()`

```python
xmltodict.unparse(input_dict, output=None, encoding='utf-8', full_document=True,
                  short_empty_elements=False, comment_key='#comment', **kwargs)
```

| Parameter | Default | Behaviour |
|---|---|---|
| `output` | `None` | File-like object to write to. If `None`, the XML is returned as a `str`. |
| `encoding` | `'utf-8'` | Output encoding; also used to decode `bytes` values. |
| `full_document` | `True` | Emit an XML declaration and require exactly one root. |
| `short_empty_elements` | `False` | `True` writes empty elements as `<a/>`. |
| `comment_key` | `'#comment'` | Keys equal to this become `<!-- -->` comments (a str or a list of str). |
| `bytes_errors` | `'replace'` | Codec error handler for `bytes` values. An unknown name raises `ValueError`. |
| `attr_prefix` | `'@'` | Keys with this prefix become attributes. `@xmlns` with a dict value becomes namespace declarations. |
| `cdata_key` | `'#text'` | Key whose value becomes element text. |
| `pretty` | `False` | Indent and add newlines. |
| `indent` | `'\t'` | Indentation string, or an int number of spaces. |
| `newl` | `'\n'` | Newline used with `pretty`. |
| `expand_iter` | `None` | Tag used to wrap items of nested iterables (otherwise they are written as `str(value)`). Breaks round-tripping. |
| `preprocessor` | `None` | `f(key, value) -> (key, value)` or `None` to skip the element. |
| `namespaces`, `namespace_separator` | `None`, `':'` | Map a `uri:name` prefix in keys back to a short prefix. |

### Value conversion
| Python value | XML |
|---|---|
| `str` | Text |
| `True` / `False` | `true` / `false` |
| `None` (element) | Empty element |
| `None` (attribute) | `attr=""` |
| `bytes`, `bytearray`, `memoryview` | Decoded with `encoding` and `bytes_errors` |
| list or other iterable | One element per item; an **empty list emits nothing** |
| any other object | `str(value)` |

### Errors (`ValueError`)
- `full_document=True` with zero or several top-level keys: "Document must have exactly one root."
- `full_document=True` with a list as the root value: "document with multiple roots".
- Invalid element or attribute name: not a `str`, starts with `?` or `!`, or contains `<`, `>`, `/`, a quote, `=` or whitespace. This is a safety check, not a full XML-Name validation.
- Invalid comment text: contains `--`, ends with `-`, or is not valid UTF-8.
- Unknown `bytes_errors` handler.

---

## Command-line streaming

Running the module as a script reads XML from stdin and writes `marshal`-encoded `(path, item)` tuples to stdout:

```sh
python -m xmltodict 2 < big.xml > items.marshal
```

- The single required argument is `item_depth`.
- With depth `0`, one tuple `([], whole_document)` is written.

A minimal reader for Python 3:

```python
import marshal, sys

stream = sys.stdin.buffer          # marshal needs a binary stream
while True:
    try:
        path, item = marshal.load(stream)
    except EOFError:
        break
    print(item)
```
