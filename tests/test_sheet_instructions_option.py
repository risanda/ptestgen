"""--sheet-note and --no-incorrect-example of pexams reach PTestGenPipeline.export from the command line."""
import inspect

from ptestgen.cli import build_parser
from ptestgen.commands import _export_options
from ptestgen.pipeline import PTestGenPipeline


def test_sheet_instructions_reach_the_export():
    args = ["export", "pexams", "exam.md", "--sheet-note", "**Data:** mark the model.", "--no-incorrect-example"]
    options = _export_options(build_parser().parse_args(args))
    assert options["sheet_note"] == "**Data:** mark the model." and options["incorrect_example"] is False
    assert set(options) <= set(inspect.signature(PTestGenPipeline.export).parameters)


def test_defaults_keep_the_box_as_it_was():
    options = _export_options(build_parser().parse_args(["export", "pexams", "exam.md"]))
    assert options["sheet_note"] is None and options["incorrect_example"] is True
