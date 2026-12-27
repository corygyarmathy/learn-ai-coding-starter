from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    assert result.exit_code == 0
    return result.stdout


def fails(source: str) -> str:
    result = run_source(source)
    assert result.exit_code == 1
    assert result.stdout == ""
    return result.stderr.rstrip("\n")


def test_plus_equal_adds_and_assigns():
    source = """slop n = 2✨
n += 3 * 4✨
hallucinate(n)✨"""
    assert run(source) == "14\n"


def test_plus_equal_concatenates_strings():
    source = """slop greeting = “hello”✨
greeting += “ world”✨
hallucinate(greeting)✨"""
    assert run(source) == "hello world\n"


def test_plus_equal_updates_the_nearest_binding():
    source = """slop n = 1✨
{
    slop n = 10✨
    {
        n += 5✨
    }
    hallucinate(n)✨
}
hallucinate(n)✨"""
    assert run(source) == "15\n1\n"


def test_plus_equal_requires_an_existing_variable():
    assert fails("n += 1✨") == "SlopLang runtime error at line 1: undefined variable 'n'"


def test_plus_equal_cannot_assign_to_loadbearing():
    source = """loadbearing n = 1✨
n += 2✨"""
    assert fails(source) == ("SlopLang runtime error at line 2: cannot assign to loadbearing 'n'")


def test_plus_equal_requires_matching_operand_types():
    source = """slop n = “text”✨
n += 1✨"""
    assert fails(source) == (
        "SlopLang runtime error at line 2: operands of '+=' must both be numbers "
        "or both be strings, got string and number"
    )


def test_plus_equal_evaluates_the_right_hand_side_once():
    source = """slop calls = 0✨
clanker next() {
    calls += 1✨
    ship 2✨
}
slop n = 10✨
n += next()✨
hallucinate(n, calls)✨"""
    assert run(source) == "12 1\n"
