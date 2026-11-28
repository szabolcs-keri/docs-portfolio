# Contributor setup

A guide for a new developer making a first change. It is based on `pyproject.toml`, `tox.ini` and `CONTRIBUTING.md` at upstream commit `6e29fba`.

## Repository layout
| Path | Contents |
|---|---|
| `xmltodict.py` | The whole library: `parse()`, `unparse()`, the SAX handler and the command-line entry point |
| `tests/test_xmltodict.py` | Tests for XML → dict |
| `tests/test_dicttoxml.py` | Tests for dict → XML, including name and comment validation |
| `pyproject.toml` | Packaging (setuptools); `test` extra = `pytest`, `pytest-cov` |
| `tox.ini` | Test matrix: py39–py314 and PyPy |
| `CHANGELOG.md`, `release-please-config.json` | Release notes, generated from commit messages |

## One-time setup
```sh
git clone https://github.com/martinblech/xmltodict.git
cd xmltodict
python -m venv .venv
# Windows: .venv\Scripts\activate   macOS/Linux: source .venv/bin/activate
python -m pip install -e ".[test]"
```

## Run the tests
```sh
pytest                     # quick run
pytest --cov=xmltodict     # what tox runs for each environment
tox                        # every configured Python version you have installed
```

## Make a change
1. Create a branch from the default branch.
2. Add or update a test in the matching `tests/` file. Parsing behaviour belongs in `test_xmltodict.py`, generation behaviour in `test_dicttoxml.py`.
3. Run `pytest` until it passes.
4. Commit using **Conventional Commits**: `type(scope?): subject`.
   - `type` is one of `build`, `chore`, `ci`, `docs`, `feat`, `fix`, `perf`, `refactor`, `revert`, `style`, `test`.
   - The subject is imperative, lowercase, has no full stop and is at most 50 characters.
   - Example: `fix: keep xmlns mapping in namespace example`.
   - The changelog and releases are generated from these messages, so the type matters.
5. Open a pull request with a clear description.

## Where to look first
- Parsing output shape: `_DictSAXHandler.push_data()` (list creation, `force_list`, `postprocessor`).
- Streaming: `_DictSAXHandler.endElement()`, in the branch where `len(self.path) == self.item_depth`.
- Generation and validation: `_emit()`, `_validate_name()`, `_validate_comment()`.

*Status: `pip install -e ".[test]"` and `pytest` verified on Windows 10 / CPython 3.13.17 (134 passed, 2026-11-28). `tox` across all versions not run (see ../VERIFICATION.md).*
