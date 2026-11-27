"""Options in a fixed order (``## id {shuffle=false correct=C}``) survive the .md, the .tsv and the export."""
from ptestgen import artifacts
from ptestgen.pexams_converter import convert_ptestgen_to_pexam
from ptestgen.schemas import QuestionRecord, QuestionStageContent

MD = """## fig {shuffle=false correct=C}
Which panel shows the impulse response?
* Figure A
* Figure B
* Figure C
* Figure D

## free
What is 2 + 2?
* 4
* 3
* 5
"""


def _records(tmp_path):
    md_path = tmp_path / "questions.md"
    md_path.write_text(MD, encoding="utf-8")
    contents = artifacts.read_questions_md(str(md_path))
    return md_path, [QuestionRecord(question_id=qid, final=QuestionStageContent(content=c)) for qid, c in contents.items()]


def test_read_keeps_the_correct_answer_and_its_position(tmp_path):
    _, (fig, free) = _records(tmp_path)
    content = fig.get_latest_content()
    assert content.correct_answer == "Figure C" and content.distractors == ["Figure A", "Figure B", "Figure D"]
    assert content.correct_position == 2
    assert content.options_in_print_order == ["Figure A", "Figure B", "Figure C", "Figure D"]
    assert free.get_latest_content().correct_position is None


def test_md_and_tsv_round_trip(tmp_path):
    _, records = _records(tmp_path)
    md_path, tsv_path = tmp_path / "out.md", tmp_path / "out.tsv"
    artifacts.write_artifacts(records, str(md_path), str(tsv_path))
    text = md_path.read_text(encoding="utf-8")
    assert "## fig {shuffle=false correct=C}" in text and "## free\n" in text
    assert text.index("* Figure A") < text.index("* Figure B") < text.index("* Figure C") < text.index("* Figure D")

    from_tsv = {r.question_id: r.get_latest_content() for r in artifacts.read_metadata_tsv(str(tsv_path))}
    from_md = artifacts.read_questions_md(str(md_path))
    for contents in (from_tsv, from_md):
        assert contents["fig"].correct_position == 2 and contents["fig"].correct_answer == "Figure C"
        assert contents["free"].correct_position is None


def test_moving_the_correct_answer_is_a_change(tmp_path):
    _, (fig, _) = _records(tmp_path)
    old = fig.final
    new = QuestionStageContent(content=old.content.model_copy(update={"correct_position": 1}))
    assert artifacts.calculate_changes(old, old).status == "unchanged"
    assert artifacts.calculate_changes(old, new).status == "modified"


def test_pexams_gets_the_printed_order_without_shuffling(tmp_path):
    md_path, records = _records(tmp_path)
    fig, free = convert_ptestgen_to_pexam(records, str(md_path))
    assert [o.text for o in fig.options] == ["Figure A", "Figure B", "Figure C", "Figure D"]
    assert fig.correct_answer_index == 2 and fig.shuffle_options is False
    assert [o.text for o in free.options] == ["4", "3", "5"]
    assert free.correct_answer_index == 0 and free.shuffle_options is True
