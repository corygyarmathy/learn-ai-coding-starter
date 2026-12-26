---
description: Start the SlopLang playground server in the background
---

Start the SlopLang playground on port $ARGUMENTS (if no port is given, use 8080).

Listening TCP sockets right now:

!`lsof -nP -iTCP -sTCP:LISTEN`

Check the socket list above for an existing Sloperator playground server before starting anything.

- If a Sloperator server is already listening on the requested port, do not start another one. Report its address and stop.
- If a different process is listening on that port, report the conflict and stop.
- Otherwise, start the server in the background from the repository root with the requested port in place of `<port>`:

```sh
uv run playground/server.py <port>
```

Confirm the server is listening and report the URL.
