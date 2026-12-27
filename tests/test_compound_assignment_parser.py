import pytest

from sloperator.errors import SlopSyntaxError
from sloperator.lexer import TokenType, tokenize
from sloperator.parser import parse
from sloperator.parser.ast import Assign, Binary, Literal, Variable, While


def parse_source(source: str):
    return parse(tokenize(source))


def test_plus_equal_is_one_token():
    tokens = tokenize("x += 1✨")
    assert [token.type for token in tokens] == [
        TokenType.IDENTIFIER,
        TokenType.PLUS_EQUAL,
        TokenType.NUMBER,
        TokenType.SPARKLES,
        TokenType.EOF,
    ]
    assert tokens[1].lexeme == "+="


def test_plus_still_lexes_as_plus_without_equals():
    assert [token.type for token in tokenize("1 + 2✨")] == [
        TokenType.NUMBER,
        TokenType.PLUS,
        TokenType.NUMBER,
        TokenType.SPARKLES,
        TokenType.EOF,
    ]


def test_plus_equal_parses_as_an_assign_statement():
    (statement,) = parse_source("x += 1✨")
    assert isinstance(statement, Assign)
    assert statement.name.lexeme == "x"
    assert statement.operator.type is TokenType.PLUS_EQUAL
    assert isinstance(statement.value, Literal)
    assert statement.value.value == 1


def test_plus_equal_parses_a_full_expression_on_the_right():
    (statement,) = parse_source("x += 1 + y * 2✨")
    assert isinstance(statement, Assign)
    assert statement.operator.type is TokenType.PLUS_EQUAL
    assert isinstance(statement.value, Binary)
    assert statement.value.operator.type is TokenType.PLUS
    assert isinstance(statement.value.right, Binary)
    assert isinstance(statement.value.right.left, Variable)
    assert statement.value.right.left.name.lexeme == "y"


def test_plus_equal_parses_inside_a_loop_body():
    (loop,) = parse_source("ralph ✅ { x += 1✨ }")
    assert isinstance(loop, While)
    (statement,) = loop.body.statements
    assert isinstance(statement, Assign)
    assert statement.operator.type is TokenType.PLUS_EQUAL


def test_plus_equal_requires_a_rhs_expression():
    with pytest.raises(SlopSyntaxError, match=r"expected an expression, found '✨'"):
        parse_source("x += ✨")


def test_plus_equal_is_not_an_expression():
    with pytest.raises(SlopSyntaxError, match=r"expected '\)' after arguments, found '\+='"):
        parse_source("hallucinate(x += 1)✨")
