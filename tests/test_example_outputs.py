"""Exact stdout for example programs."""

from pathlib import Path

import pytest

from sloperator.runner import run_source

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"

OUTPUTS = {
    "equality": "✅\n❌\n❌\n",
    "short-circuit": "❌\n✅\n",
}


@pytest.mark.parametrize(("name", "expected"), OUTPUTS.items())
def test_example_output(name: str, expected: str):
    result = run_source((EXAMPLES / f"{name}.slop").read_text(encoding="utf-8"))
    assert result.stderr == ""
    assert result.exit_code == 0
    assert result.stdout == expected
