# Parser conventions

- **One method per grammar rule.** Each grammar rule in `docs/spec.md` gets its own
  `Parser` method named after that rule (for example `expression`, `logic_or`, `primary`),
  returning the matching AST node. Keep helpers such as `match`, `expect`, `error`, and
  `terminator` separate from rule methods.
- **Syntax errors describe what token was found.** Raise through `self.error(token, message)`:
  it appends `, found '<token.lexeme>'` or `, but reached end of file` for EOF. Write the
  message as the expectation before that token (e.g. `"expected ')' after arguments"`), not
  as a full sentence naming the found token.
