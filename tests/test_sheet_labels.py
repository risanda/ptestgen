"""The answer-sheet label options of pexams reach PTestGenPipeline.export from the command line."""
import inspect

from ptestgen.cli import build_parser
from ptestgen.commands import _export_options
from ptestgen.pipeline import PTestGenPipeline


def test_sheet_label_options_reach_the_export():
    args = build_parser().parse_args([
        "export", "pexams", "exam.md",
        "--id-label", "Correo UV", "--id-suffix", "@alumni.uv.es", "--signature-label", "Nº identificación",
    ])
    options = _export_options(args)
    assert (options["id_label"], options["id_suffix"], options["signature_label"]) == (
        "Correo UV", "@alumni.uv.es", "Nº identificación")
    assert set(options) <= set(inspect.signature(PTestGenPipeline.export).parameters)


def test_other_formats_leave_them_unset():
    options = _export_options(build_parser().parse_args(["export", "gift", "exam.md"]))
    assert options["id_label"] is None and options["id_suffix"] is None and options["signature_label"] is None
