# Installation

**Requirements:** Python 3.9 or newer (`requires-python = ">=3.9"` in `pyproject.toml`), CPython or PyPy. There are no runtime dependencies.

## pip (all platforms)
```sh
python -m pip install xmltodict
```
Using `python -m pip` rather than `pip` makes sure the package goes into the interpreter you will run. On Windows with the Python launcher, use `py -m pip install xmltodict`.

Inside a virtual environment (recommended for projects):
```sh
python -m venv .venv
# Windows:      .venv\Scripts\activate
# macOS/Linux:  source .venv/bin/activate
python -m pip install xmltodict
```

## conda
```sh
conda install -c conda-forge xmltodict
```

## Linux distributions
Versions may lag behind PyPI. These commands are **modernised** from the upstream README, which uses `yum`, the Python 2 Debian name `python-xmltodict` and the FreeBSD `py36-` prefix:

| Distribution | Command |
|---|---|
| Fedora / RHEL | `sudo dnf install python3-xmltodict` |
| Arch Linux | `sudo pacman -S python-xmltodict` |
| Debian / Ubuntu | `sudo apt install python3-xmltodict` |
| FreeBSD | `pkg install py311-xmltodict` (the prefix follows your Python version) |
| openSUSE | `sudo zypper in python3-xmltodict` |

*Status: **Assumption**. The modernised names and commands have not been checked against each distribution's package index.*

## Type hints
xmltodict ships without inline type annotations. Third-party stubs are available:
```sh
python -m pip install types-xmltodict
```

## Check the installation
```sh
python -c "import xmltodict; print(xmltodict.parse('<a>ok</a>'))"
```
Expected output: `{'a': 'ok'}`

## Troubleshooting
| Symptom | Cause | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'xmltodict'` | Installed into a different interpreter | Install with the same interpreter: `python -m pip install xmltodict` |
| `xmltodict.py: command not found` when following old shell examples | pip installs a module, not an executable script | Use `python -m xmltodict <depth>` |
| `ValueError: entities are disabled` | The document declares entities and `disable_entities=True` (the default) | Keep the default for untrusted XML; set `disable_entities=False` only for trusted input |
