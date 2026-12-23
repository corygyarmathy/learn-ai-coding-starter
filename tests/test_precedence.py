from sloperator.lexer import TokenType, tokenize
from sloperator.parser import parse
from sloperator.parser.ast import Binary, ExprStmt, Literal
from sloperator.runner import run_source


def test_multiplication_binds_tighter_than_addition_in_ast():
    (statement,) = parse(tokenize("1 + 2 * 3✨"))
    assert isinstance(statement, ExprStmt)
    expr = statement.expression
    assert isinstance(expr, Binary) and expr.operator.type is TokenType.PLUS
    assert isinstance(expr.right, Binary) and expr.right.operator.type is TokenType.STAR
    assert isinstance(expr.left, Literal) and expr.left.value == 1


def test_multiplication_is_evaluated_before_addition():
    result = run_source("hallucinate(2 + 3 * 4)✨")
    assert result.stderr == ""
    assert result.stdout == "14\n"


def test_multiplication_binds_tighter_on_the_left_too():
    result = run_source("hallucinate(2 * 3 + 4)✨")
    assert result.stderr == ""
    assert result.stdout == "10\n"
