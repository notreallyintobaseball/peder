# peder

Command line tool that reports the exception docstrings of Python projects. It is built on the [pede](https://github.com/notreallyintobaseball/pede) library.

## Installation

```bash
pip install git+https://github.com/notreallyintobaseball/peder.git
```

For development, from a checkout:

```bash
pip install -e .
```

Requires Python 3.9 or later. Installing provides the `peder` command.

## Usage

```bash
peder --projects path/to/project-a path/to/project-b --reports-output reports/
```

| Option | Description |
| --- | --- |
| `--projects` | One or more Python project folders to scan. Required. |
| `--reports-output` | Directory where reports are saved. Created if missing. Required. |
| `--report-format` | Report format. Defaults to `markdown`. |

The markdown report is written to `<reports-output>/report.md`, with one section per project and one subsection per module.
