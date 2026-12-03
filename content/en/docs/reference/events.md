---
title: Event stream
weight: 20
---

# Event stream

A `GET /api/v1/events` request opens a Server-Sent Events (SSE) stream. Each unnamed `message` contains a complete status snapshot serialized as JSON. The service sends a snapshot about every 50 ms, with a blank line between messages.

```sh
curl -N http://127.0.0.1:18880/api/v1/events
```

This example shows the session fields from one message.

```text
data: {"mode":"simulation","session_state":"running","revision":1}

```

In a page served by dexstation, use `EventSource`.

```js
const stream = new EventSource('/api/v1/events');
stream.onmessage = ({data}) => {
  const {session_state, recording_status} = JSON.parse(data);
  console.log(session_state, recording_status?.state);
};
```

| Field | How to use it |
| --- | --- |
| `mode`, `capabilities`, `session_state`, `session_id` | Identify the active mode, available actions, and controller state. |
| `session_options` | Display the effective settings accepted for the active session. |
| `recording_status`, `episode_id`, `integrity` | Follow recording and readback. Match integrity results to the episode ID. |
| `parts`, `takeover`, `input_health` | Check per-part operation, following, and input freshness where available. |
| `recent_control_events` | Read the bounded recent command list. Each entry carries `wall_time_ns`, `operation`, `client`, and `parameters`. |
| `revision` | Count control events within this service process. Multiple status snapshots can share the same revision. |
| `stream`, `disk`, `scene_snapshot` | Report stream metrics, storage state, and snapshot progress. |

After reconnecting, use the next full snapshot or fetch `GET /api/v1/status` to refresh state. Read the episode's `events.jsonl` for its persistent event journal.

The handler in `server/handlers/status.py` publishes the stream. The state builder in `server/handlers/state.py` supplies both SSE and HTTP status.
