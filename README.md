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

One report is written per project, to `<reports-output>/<project-name>.md`. The markdown report is rendered with the Jinja template `src/peder/templates/default.md`. The first line of each exception docstring is used as its title.
