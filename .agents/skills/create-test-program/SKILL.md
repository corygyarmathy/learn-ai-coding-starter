---
name: create-test-program
description: Create a SlopLang example program and an exact-output test for a language feature. Use when asked to add an example, test program, or example-output test for a feature in this repo.
---

# Create Test Program

Given a SlopLang feature, add a focused example in `examples/` and lock its
output in `tests/test_example_outputs.py`.

## Workflow

1. **Read `docs/spec.md`** for the feature's syntax and semantics, plus the
   examples in `examples/` so the new program does not duplicate an existing
   one. The spec is the source of truth for what the program should print.

2. **Choose a filename** `examples/<feature>.slop`, using a short lowercase name
   that says what the program shows.

3. **Write the program.** Keep it small and centered on the feature, while still
   looking like a real SlopLang program: a leading `—` comment naming what it
   demonstrates, the feature in use, and `hallucinate` calls that make its result
   observable. Stick to syntax and behavior that `docs/spec.md` defines.

4. **Derive the exact stdout from the spec before running the program.** Write it
   down exactly as `hallucinate` should print it, including spaces and the final
   newline. Then run the example with:

   ```bash
   uv run sloperator.py examples/<feature>.slop
   ```

   If the actual output differs from your spec-derived expectation, stop and
   report the discrepancy instead of copying the interpreter's output into the
   test. The test exists to catch implementation drift from the spec, so baking
   in a bug defeats it.

5. **Add the exact-output test** in `tests/test_example_outputs.py`. Use the
   file's existing structure if it already exists. If it does not exist yet,
   create it in this shape:

   ```python
   """Exact stdout for example programs."""

   from pathlib import Path

   import pytest

   from sloperator.runner import run_source

   EXAMPLES = Path(__file__).resolve().parent.parent / "examples"

   OUTPUTS = {
       "hello": "hello, slop\n",
   }


   @pytest.mark.parametrize(("name", "expected"), OUTPUTS.items())
   def test_example_output(name: str, expected: str):
       result = run_source((EXAMPLES / f"{name}.slop").read_text(encoding="utf-8"))
       assert result.stderr == ""
       assert result.exit_code == 0
       assert result.stdout == expected
   ```

   Add an entry keyed by the filename stem, with the exact expected stdout as
   the value. Use escape sequences such as `\n` or a triple-quoted string so the
   expected output is readable and explicit.

6. **Run the relevant checks:**

   ```bash
   uv run pytest tests/test_example_outputs.py tests/test_examples.py
   uv run ruff format --check
   uv run ruff check
   ```

   Fix any failure before finishing.
