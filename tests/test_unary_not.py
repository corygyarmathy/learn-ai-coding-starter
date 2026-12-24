import pytest

from sloperator.runner import run_source


def test_unary_not_flips_booleans():
    result = run_source("hallucinate(!✅, !❌, !!✅)✨")
    assert result.stdout == "❌ ✅ ✅\n"
    assert result.stderr == ""
    assert result.exit_code == 0


def test_double_not_on_false():
    result = run_source("hallucinate(!!❌)✨")
    assert result.stdout == "❌\n"
    assert result.exit_code == 0


@pytest.mark.parametrize(
    ("literal", "type_name"),
    [("1", "number"), ("“hi”", "string"), ("nil", "nil")],
)
def test_unary_not_rejects_non_booleans(literal: str, type_name: str):
    if literal == "nil":
        source = "clanker f() {\n}\nhallucinate(!f())✨"
        line = 3
    else:
        source = f"hallucinate(!{literal})✨"
        line = 1
    result = run_source(source)
    assert result.stdout == ""
    assert result.stderr == (
        f"SlopLang runtime error at line {line}: "
        f"operand of unary '!' must be a boolean, got {type_name}\n"
    )
    assert result.exit_code == 1
