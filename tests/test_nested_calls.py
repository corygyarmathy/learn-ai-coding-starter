from sloperator.runner import run_source


def test_call_as_argument_to_another_call():
    source = """clanker double(n) {
    ship n * 2✨
}
clanker add_one(n) {
    ship n + 1✨
}
hallucinate(add_one(double(20)))✨"""
    result = run_source(source)
    assert result.stdout == "41\n"
    assert result.stderr == ""
    assert result.exit_code == 0
