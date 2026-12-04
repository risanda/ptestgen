"""--model-bubbles of pexams reaches PTestGenPipeline.export from the command line."""
import inspect

from ptestgen.cli import build_parser
from ptestgen.commands import _export_options
from ptestgen.pipeline import PTestGenPipeline


def test_model_bubbles_reaches_the_export():
    options = _export_options(build_parser().parse_args(["export", "pexams", "exam.md", "--model-bubbles"]))
    assert options["model_bubbles"] is True
    assert set(options) <= set(inspect.signature(PTestGenPipeline.export).parameters)


def test_it_is_off_by_default():
    assert _export_options(build_parser().parse_args(["export", "pexams", "exam.md"]))["model_bubbles"] is False
    assert _export_options(build_parser().parse_args(["export", "gift", "exam.md"]))["model_bubbles"] is False


def test_mark_model_reaches_the_export():
    options = _export_options(build_parser().parse_args(["export", "pexams", "exam.md", "--mark-model"]))
    assert options["mark_model"] is True and options["model_bubbles"] is False
    assert _export_options(build_parser().parse_args(["export", "pexams", "exam.md"]))["mark_model"] is False
