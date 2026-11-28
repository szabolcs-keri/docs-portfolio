# Verification log

| Item | Value |
|---|---|
| Upstream | https://github.com/martinblech/xmltodict |
| Commit / version | `6e29fba282e68631034dd2722a413b4e35276584` (2026-08-19) / 1.0.4 |
| Environment | Windows 10 (10.0.19045), CPython 3.13.17, isolated venv, editable install of the cloned commit with the `test` extra |
| Upstream test suite | `pytest`: **134 passed** (2026-11-28) |
| Documentation checks | `examples/docs_check.py`: **34/34 passed** (2026-11-28); full output in `examples/docs_check_output.txt` |

Status key:
- **Verified**: executed, with output captured.
- **Read-from-code**: established from the implementation or upstream tests.
- **Assumption**: not checked.

| # | Claim (where documented) | Status | Check |
|---|---|---|---|
| 1 | Quickstart values `'42'`, `'Pen'`, `'Deliver before noon'` (README) | Verified | R1 |
| 2 | Quickstart `unparse(..., pretty=True)` output (README) | Verified | R2 |
| 3 | Single element is a scalar; `force_list` makes a list (README) | Verified | R3 |
| 4 | Install check prints `{'a': 'ok'}` (installation) | Verified | I1 |
| 5 | Audit #1: README namespace example compares `False`; `@xmlns` mapping present | Verified | A1 |
| 6 | `namespaces` mapping: `None` drops URI, short prefix, unmapped URI kept (reference) | Verified | A1b |
| 7 | Audit #2: `bunzip2` without `-c` writes no stdout | Assumption (documented behaviour of bzip2; not runnable on this Windows machine) | — |
| 8 | Audit #2/#3: `python -m xmltodict 2` CLI, plus a reader that stops on `EOFError` | Verified | C1 |
| 9 | Audit #3: `marshal.load(sys.stdin)` fails on Python 3 (`TypeError`) | Verified | A3 |
| 10 | Audit #4: unsafe element names rejected | Verified | A4 |
| 11 | Audit #5: `force_cdata` stores text under `#text`; no CDATA | Verified | A5 |
| 12 | Audit #6: string `force_list` matches substrings; callable gets parent path | Verified | A6, A6b |
| 13 | Audit #7: `postprocessor` returning `None` drops the item | Verified | A7 |
| 14 | Audit #8: bool/None/bytes conversion, empty list emits nothing, `preprocessor` skip | Verified | A8, A8b |
| 15 | Audit #9: `unparse` error messages (two roots, list root, no root, bad comment, bad `bytes_errors`) | Verified | A9a–A9e |
| 16 | Audit #10: streaming returns `None`; false-ish callback raises `ParsingInterrupted` | Verified | A10 |
| 17 | Audit #11: entity declaration raises `ValueError("entities are disabled")` | Verified | A11 |
| 18 | Audit #12: `index_keys` appears only in the docstring | Verified | A12 |
| 19 | Audit #13: real nesting of the docstring `force_list` example | Verified | A13 |
| 20 | Audit #14: attributes emitted in insertion order (`color` before `stroke`) | Verified | A14 |
| 21 | Audit #15: current distribution package names | Assumption | — |
| 22 | Generator input streamed; a list is not accepted (`TypeError`) (reference) | Verified | G1 |
| 23 | `strip_whitespace=False`, `short_empty_elements`, `xml_attribs=False`, `process_comments`, `expand_iter`, `None` attribute, `ExpatError` on malformed XML, `dict_constructor` (reference) | Verified | G2–G9 |
| 24 | Streaming items are not attached to their parent (memory) | Read-from-code | `endElement` |
| 25 | Contributor setup: `pip install -e ".[test]"` and `pytest` | Verified | 134 passed |
| 26 | `tox` across all versions | Assumption (only Python 3.13 available) | — |

**Limitations:**
- Tested on Windows with CPython 3.13 only. Other Python versions and PyPy are not tested.
- Rows 7, 21 and 26 remain assumptions.
