# xmltodict: XML as Python dictionaries

> **Portfolio sample.** An independent documentation rewrite produced by the PROJECT ZERO documentation service. It is not affiliated with or endorsed by the xmltodict project. See [NOTICE.md](NOTICE.md).

`xmltodict` turns an XML document into nested Python dictionaries and back again. It is a single pure-Python module built on the standard library's Expat parser, with no runtime dependencies (Python ≥ 3.9).

Use it when you want to read or produce XML with the same code style you use for JSON. It is not a full XML toolkit: attribute order, mixed-content ordering and multiple top-level comments are not preserved. Use `lxml` or `xml.etree` when you need exact fidelity.

## Install

```sh
python -m pip install xmltodict
```

Other channels (conda, Linux distribution packages) and troubleshooting: [docs/installation.md](docs/installation.md).

## Quickstart

```python
import xmltodict

doc = xmltodict.parse("""
<order id="42">
  <item sku="A1">Pen</item>
  <item sku="B2">Paper</item>
  <note>Deliver before noon</note>
</order>
""")

doc["order"]["@id"]               # '42'       attributes use the '@' prefix
doc["order"]["item"][0]["#text"]  # 'Pen'      text next to attributes uses '#text'
doc["order"]["note"]              # 'Deliver before noon'

print(xmltodict.unparse(doc, pretty=True))   # back to XML
```

Three rules explain most of the output:
1. An element with only text becomes a string.
2. Attributes become `@name` keys; text that sits next to attributes or children goes under `#text`.
3. A repeated element becomes a list, but a single one does not. Pass `force_list=("item",)` when your code always expects a list.

## Common tasks
| Task | How |
|---|---|
| Always get lists for some elements | `parse(xml, force_list=("item",))` (use a tuple or set, not a string) |
| Convert values while parsing | `postprocessor=lambda path, key, value: (key, value)`; return `None` to drop an item |
| Expand or shorten XML namespaces | `process_namespaces=True`, optionally `namespaces={uri: "short"}` |
| Process a file too big for memory | `item_depth=2, item_callback=handle` (see the reference, Streaming mode) |
| Keep comments | `process_comments=True` |
| Write compact empty tags | `unparse(d, short_empty_elements=True)` |

## Documentation
- [API reference](docs/reference.md): every parameter of `parse()` and `unparse()`, conversion rules, errors, command-line streaming.
- [Installation](docs/installation.md)
- [Contributor setup](docs/contributing-dev-setup.md)
- [Documentation accuracy audit](docs/docs-audit.md): 15 places where the upstream docs and the code disagree.

## Security
- `parse()` refuses entity declarations by default (`disable_entities=True`). Keep that default for untrusted input.
- `unparse()` rejects element and attribute names that could break out of tag context, but it does not fully validate XML names. Do not build element names directly from untrusted input.

## License
xmltodict is © Martin Blech and contributors under the MIT License. This documentation sample is original writing by PROJECT ZERO.
