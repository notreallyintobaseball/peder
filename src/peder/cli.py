from __future__ import annotations

import argparse
from pathlib import Path
from typing import Optional, Sequence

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


def render_markdown(docstrings) -> str:
    lines = ["# Exception docstrings", ""]
    projects: dict[str, list] = {}
    for docstring in docstrings:
        projects.setdefault(docstring.project_name, []).append(docstring)
    for project_name, items in projects.items():
        lines += [f"## {project_name}", ""]
        for item in items:
            lines += [f"### `{item.module_path}`", "", item.body, ""]
    return "\n".join(lines)


RENDERERS = {"markdown": (render_markdown, "report.md")}


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = build_parser().parse_args(argv)

    for project in args.projects:
        if not project.is_dir():
            build_parser().error(f"project folder not found: {project}")

    docstrings = Pede(args.projects).extract()

    render, filename = RENDERERS[args.report_format]
    args.reports_output.mkdir(parents=True, exist_ok=True)
    report_path = args.reports_output / filename
    report_path.write_text(render(docstrings), encoding="utf-8")
    print(f"Report written to {report_path}")
    return 0
