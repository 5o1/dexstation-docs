---
title: HTTP API
weight: 10
---

# HTTP API

Call the service on its loopback URL or through a forwarded port. API routes start with `/api/v1`. This page uses port `18880` in examples.

- Use `Content-Type: application/json` and a nonempty `X-Dexstation-Client` header for POST. Send `{}` when the route takes no body fields. If you send `Origin`, it must match the request scheme and host.
- The service accepts remote writes by default. With `--disable-remote-control`, writes require the local web session. `/api/v1/remote-control` itself requires that session.
- Many JSON replies carry `state` and `safety`. Read `GET /api/v1/status` to verify when an accepted start, recording stop, or device action completes. Errors usually include `error_code` and `message`. Read both when handling a 400 (validation), 403 (permission), 409 (conflict or readiness), or 503 (service unavailable).

## Routes

The method and path columns come from `tests/fixtures/golden/routes.json` at public revision `1ef9035`. Inputs and results come from the route registrations in `src/dexstation/server/app.py` and the handlers under `server/handlers/`. GET routes have an automatically registered HEAD. A WebSocket handshake uses GET.

{{< source "http-routes.md" >}}

## Session start options

| Field | Meaning |
| --- | --- |
| `workbench`, `task` | Workbench and task IDs. A simulation can also be started with explicit profile paths. |
| `source`, `backend` | Source and backend identifiers. Read `/config` for availability by mode and workbench. |
| `seed` | Optional nonnegative integer for scene randomization. |
| `scene_variant` | `full` for collection or `free-space` for debugging with recording disabled. |
| `clock` | Simulation clock policy when the source exposes it. Use the declared values in `config.session_option_declarations.clock`. |
| `duration_s` | Optional positive session duration in seconds. It maps to `duration` in the accepted configuration. Use `null` for an unlimited session. |
| `rate_hz` | Positive integer observation rate. Use the configured recording rate for aligned rendered video. |
| `replay`, `loop_replay` | Replay input path on the service host, and whether to loop where supported. |
| `episode` | Saved episode ID. The service derives replay input and session settings from the recording. |
| `ros_topic_prefix` | Prefix for ROS2 subscriptions. |
| `arm_startup` | `spec`, `first_command`, or `none`. |
| `motion_profile` | `auto`, `station`, `legacy`, or a supported profile. |
| `retarget` | Method from `config.retarget_methods`. |
| `diagnostics` | Boolean to enable bounded session diagnostics. |
| `task_options` | Object of task-declared option values. The selected mode and source must match each declaration. Missing applicable options use their declared defaults. |

During `starting`, `running`, and `stopping`, `status.session_options` contains the settings accepted for the current session. It becomes `null` after the session ends.

## Start and stop a simulation

Set up a helper that sends the write headers.

```sh
api=http://127.0.0.1:18880/api/v1
post() {
  curl -fsS -H 'Content-Type: application/json' \
    -H 'X-Dexstation-Client: shell' --data "$2" "$api/$1"
}

post session/start '{
  "workbench":"ar5_08_g20_bench_bimanual",
  "task":"empty",
  "source":"udp",
  "backend":"sapien"
}' | jq '.state | {mode, session_state}'
```

While the controller starts, the command returns a state like the one below.

```json
{"mode": "simulation", "session_state": "starting"}
```

Read status until it reports `running`. To end, run `post session/stop '{}'`.

## Record and read an episode

Run this in a running simulation with the helper above.

```sh
episode=$(post recording/start '{"note":"Empty table reference"}' | jq -er .episode_id)
# Collect a few seconds of data before saving.
post recording/stop '{}' | jq '{episode_id}'
curl -fsS "$api/episodes/$episode" | jq '{id, voided, integrity: .integrity.state}'
```

Repeat the episode GET until integrity is `passed` or `failed`. This is a projection of a saved simulation response, with a sample episode ID.

```json
{
  "id": "empty~session-20261204-054911-666511~episode-000000",
  "voided": false,
  "integrity": "passed"
}
```

Download the declared main video with `curl -fS "$api/episodes/$episode/video/camera_3" -o camera_3.mp4`. See [episode files](../guides/recording.md#find-the-files) for the layout.

## Video streams

Connect a WebSocket to `/video` for the active simulation's main video. For auxiliary views, connect to `/aux-video` and send a JSON text subscription.

```json
{"views":["table"],"sizes":{"table":[960,540]}}
```

Each binary packet begins with a four-byte big-endian metadata length, followed by that many UTF-8 JSON bytes and the encoded H.264 chunk. The metadata includes `codec`, `width`, `height`, `frame_id`, and the `key` flag. Start decoding at a key frame.

The worker returns an allocation with `type: "allocation"`, `revision`, and `streams`. Each stream includes an opaque `id`, the `path` to connect to, its `views`, and atlas and tile coordinates. Open that path for binary video. Reopen streams when their allocation changes. Send `{"views":[]}` to release the subscription.

For shared UI state use the [event stream](events.md). For operator motion and certification see [certified rollouts](../guides/rollouts.md).
