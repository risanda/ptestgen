"""--pack-questions of pexams reaches PTestGenPipeline.export from the command line."""
import inspect

from ptestgen.cli import build_parser
from ptestgen.commands import _export_options
from ptestgen.pipeline import PTestGenPipeline


def test_pack_questions_reaches_the_export():
    options = _export_options(build_parser().parse_args(["export", "pexams", "exam.md", "--pack-questions"]))
    assert options["pack_questions"] is True
    assert set(options) <= set(inspect.signature(PTestGenPipeline.export).parameters)


def test_it_is_off_by_default():
    assert _export_options(build_parser().parse_args(["export", "pexams", "exam.md"]))["pack_questions"] is False
