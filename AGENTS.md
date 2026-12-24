# AGENTS.md

Sloperator is a Python 3.13 tree-walking interpreter for SlopLang. The CLI entrypoint is
`sloperator.py`.

## Project layout

| Path                    | What it is                                      |
| ----------------------- | ----------------------------------------------- |
| `sloperator.py`         | Command-line entrypoint                         |
| `sloperator/lexer/`     | Source text to tokens                           |
| `sloperator/parser/`    | Tokens to AST (`ast.py` holds node definitions) |
| `sloperator/evaluator/` | Walks the AST: values, environments, interpreter |
| `sloperator/runner.py`  | Runs source through all three stages            |
| `docs/spec.md`          | Language specification                          |
| `examples/`             | Example programs                                |
| `tests/`                | Pytest suite                                    |
| `playground/`           | Web server and editor page for running programs |

## Validation

After any code changes, run `uv run ruff format` to format the changed files.

Run from the repo root with `uv`:

```bash
uv run pytest
uv run pytest tests/test_comparisons.py
uv run ruff format --check
uv run ruff check
uv run ty check
```

## Regression tests

Add a targeted test whenever you:

- Fix a bug — add a regression test reproducing it.
- Change language behavior in the lexer, parser, or evaluator — add cases to the matching
  `tests/test_*.py` module.
- Change a diagnostic message — update the exact assertions in `tests/test_cli.py` or
  `tests/test_errors.py` intentionally.

`tests/test_examples.py` runs every `examples/*.slop`; any new example must exit cleanly
with non-empty stdout.

## Language behavior

See [docs/spec.md](docs/spec.md) for SlopLang syntax and semantics. That file is the source
of truth for language behavior.
