# AGENTS.md

Sloperator is a Python 3.13 tree-walking interpreter for SlopLang. `docs/spec.md` is the
language source of truth; the CLI entrypoint is `sloperator.py`.

## Commands

Run from the repo root with `uv` (no package is installed; the root provides imports):

```bash
uv run pytest                     # full suite, including all examples
uv run pytest tests/test_cli.py::test_runs_a_file  # single test
uv run ruff format                # format (add --check to verify)
uv run ruff check                 # lint
uv run ty check                   # type check
uv run sloperator.py file.slop    # run a program
uv run sloperator.py --check file.slop  # lex/parse only, no evaluation
uv run playground/server.py       # playground at http://localhost:8080
```

Validation order from `.agents/skills/validate/SKILL.md`: `uv run pytest`,
`uv run ruff format --check`, `uv run ruff check`; also run `uv run ty check`.
The OpenCode `run_slop` tool is defined in `.opencode/plugins/run-slop.ts` and invokes
`uv run --no-active sloperator.py <path>`.

## Architecture

Pipeline in `sloperator/runner.py`:
`lexer/scanner.py` → `parser/parser.py` (AST in `parser/ast.py`) →
`evaluator/interpreter.py` (environments in `environment.py`, values in `values.py`).

- Language changes generally touch lexer, parser/AST, evaluator, `docs/spec.md`, and tests.
- `runner.py` raises Python's recursion limit to 20,000 for parsing; the interpreter caps
  call depth at 500 (`MAX_CALL_DEPTH`) and converts `RecursionError` into `stack overflow`.
- All diagnostics are `SlopError` subclasses in `sloperator/errors.py` with line numbers.
  CLI returns 0 on success, 1 for language errors (stderr, no traceback), 2 for usage/file
  errors. Output produced before a runtime error is preserved.
- Runtime has no third-party dependencies (`[project].dependencies = []`); don't add any
  for the language runtime.

## SlopLang gotchas

- Source uses Unicode syntax: strings `“ ”`, comments `—` (U+2014), statement terminator `✨`,
  booleans `✅`/`❌`; emoji may be followed by U+FE0F. ASCII `"`, `;`, `//`, and en dash `–`
  are recognized mistakes and must produce helpful lexical errors.
- Statements end with `✨` except block closing braces. Conditions require booleans; there
  is no truthiness. Division truncates toward zero. Integers are arbitrary precision.
- Variables: `slop` mutable, `loadbearing` immutable; assignment is a statement, searches
  outward to the first binding, and rejects assigning an immutable binding.
- Functions: `clanker` only at top level, must be declared before being called (no nested
  or anonymous functions), `ship` returns, missing `ship` yields nil. No `break`, `continue`,
  `for`, `else if`, or built-ins beyond `hallucinate`.

## Tests and conventions

- `tests/test_examples.py` runs every `examples/*.slop`; each example must exit cleanly
  with non-empty stdout. Keep new examples valid or the suite fails.
- Tests assert exact diagnostic text in places (`tests/test_cli.py`, `tests/test_errors.py`);
  update them intentionally when changing error messages. Lexer/parser/evaluator
  regressions have targeted test modules.
- Ruff config: line length 100, rules `E, F, I, UP, B`. `tests` import from repo root via
  pytest `pythonpath = ["."]`.
- `.env` holds an unused placeholder key and is denied to OpenCode reads; don't read or
  rely on it.
