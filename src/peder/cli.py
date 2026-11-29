from __future__ import annotations

import argparse
from pathlib import Path
from typing import Optional, Sequence

from jinja2 import Environment, PackageLoader
from pede import Pede

REPORT_FORMATS = ("markdown",)
DEFAULT_REPORT_FORMAT = "markdown"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="peder",
        description="Generate reports of the exception docstrings found in Python projects.",
    )
    parser.add_argument(
        "--projects",
        nargs="+",
        type=Path,
        required=True,
        metavar="PROJECT",
        help="one or more Python project folders to scan",
    )
    parser.add_argument(
        "--reports-output",
        type=Path,
        required=True,
        metavar="PATH",
        help="directory where the reports are saved",
    )
    parser.add_argument(
        "--report-format",
        choices=REPORT_FORMATS,
        default=DEFAULT_REPORT_FORMAT,
        help="format of the generated report (default: %(default)s)",
    )
    return parser


def split_docstring(body: str) -> tuple[str, str]:
    """Split a docstring into its title (first line) and the remaining text."""
    title, _, rest = body.strip().partition("\n")
    return title.strip(), rest.strip()


def render_markdown(project_name: str, docstrings) -> str:
    template = Environment(
        loader=PackageLoader("peder", "templates"),
        keep_trailing_newline=True,
    ).get_template("default.md")
    items = []
    for docstring in sorted(docstrings, key=lambda d: str(d.module_path)):
        title, body = split_docstring(docstring.body)
        items.append(
            {"title": title, "module_path": docstring.module_path, "body": body}
        )
    return template.render(project={"name": project_name, "docstrings": items})


RENDERERS = {"markdown": (render_markdown, ".md")}


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = build_parser().parse_args(argv)

    for project in args.projects:
        if not project.is_dir():
            build_parser().error(f"project folder not found: {project}")

    docstrings = Pede(args.projects).extract()

    render, extension = RENDERERS[args.report_format]
    args.reports_output.mkdir(parents=True, exist_ok=True)

    by_project: dict[str, list] = {project.name: [] for project in args.projects}
    for docstring in docstrings:
        by_project[docstring.project_name].append(docstring)

    for project_name, items in by_project.items():
        report_path = args.reports_output / f"{project_name}{extension}"
        report_path.write_text(render(project_name, items), encoding="utf-8")
        print(f"Report written to {report_path}")
    return 0
