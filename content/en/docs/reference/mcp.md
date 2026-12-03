---
title: MCP tools
weight: 30
---

# MCP tools

The Model Context Protocol (MCP) adapter exposes the HTTP service as tools over standard input and output. Start dexstation first. In an isolated Python environment with a checkout of the package, install the MCP extra.

```sh
python -m pip install '.[mcp]'
python -m dexstation.mcp --url http://127.0.0.1:18880
```

Configure the MCP client to launch the interpreter from that environment. Use the following entry if your client uses an `mcpServers` configuration.

```json
{
  "mcpServers": {
    "dexstation": {
      "type": "stdio",
      "command": "/path/to/venv/bin/python",
      "args": ["-m", "dexstation.mcp", "--url", "http://127.0.0.1:18880"]
    }
  }
}
```

## Tools

**Both** means `simulation` and `real_robot`. `read` reads service state or saved resources. `sim_write` starts or changes a software job. `hardware` acts on a station device or real session.

The names, inputs, modes, and effects below come from the `TOOLS` declarations in `src/dexstation/mcp/server.py`. The result column follows the corresponding adapter methods.

{{< source "mcp-tools.md" >}}

## Requests and results

An MCP `tools/call` request uses `name` and `arguments`. Try a status read first.

```json
{
  "name": "status",
  "arguments": {"fields": ["mode", "session_state"]}
}
```

The tool encodes the JSON result in a text block.

```json
{
  "content": [
    {"type": "text", "text": "{\"mode\": \"simulation\", \"session_state\": \"idle\"}"}
  ],
  "isError": false
}
```

To start Empty table in the station's configured simulation workbench, call `start_sim_session` with these arguments.

```json
{"source": "udp", "task": "empty"}
```

Read `status` until the session is running. Use `stop_session` with `{}` to end it. `config` with `{"section":"workbenches"}` reads just the workbench catalog.

- `recent_events` defaults to the last 20 entries. Pass `{"n":0}` for an empty list.
- `sim_snapshot` starts a render and waits for publication. Pass `{"cameras":["camera_3"]}` to return only that PNG. Allow at least 240 seconds for the client call. Use `list_snapshots` to check publication after an adapter timeout.
- For a bound real camera, `list_cameras` gives the USB port used by `camera_start`. Wait for the camera to become live before requesting `camera_snapshot`. `camera_frame` can read the current preview or an already saved photo.
- A mode mismatch returns `mode`, allowed `modes`, `tool`, and `performed: false`. HTTP and transport errors return `isError: true` with the platform payload or `adapter_transport_error`. Check status before retrying a write after a transport failure.
