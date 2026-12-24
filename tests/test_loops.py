from sloperator.runner import run_source


def test_loop_does_not_run_when_condition_is_false():
    result = run_source(
        """ralph ❌ {
    hallucinate(“never”)✨
}"""
    )
    assert result.stderr == ""
    assert result.stdout == ""
