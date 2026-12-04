---
title: Record and read an episode
weight: 30
---

# Record and read an episode

## Record and save

1. Start a [simulation](simulation.md) or [real-robot session](real-robot.md). Check the camera views and the live input lights if you plan to move the robot. For real episodes, the bound recording cameras need to deliver frames.
2. Select {{< control "record" >}} **Record (R)**. The recording group turns red and displays elapsed time and rows. If a health warning blocks the recording, restore the affected input and try again.
3. To mark what happened, press **N**, type a note, and select {{< control "add-note" >}} **Add note**.
4. Select {{< control "stop-recording" >}} **Stop recording (S)**. The session keeps running while the episode is saved. Open {{< control "events-episodes" >}} **Events / episodes** and wait for the new row to show **Passed** under **Integrity / Void**. Check the note, duration, and row count on that row.
5. Select a camera's **MP4** link to download it. **Replay** opens the episode in the simulation runtime. Stop the current session before replaying. **Void** marks the row and keeps its files. **Export LeRobot** needs an eligible simulation episode with recorded command targets.

{{< capture "recording" "The red recording group and elapsed counter above a red border around CAM 3" "The red counter shows an active recording." >}}

{{< capture "saved-episode" "Events / episodes showing a passed Empty table episode and a camera_3 MP4 link" "The saved episode has a note, an integrity result, and a camera video link." >}}

## Find the files

Open the data directory configured by `DEXSTATION_DATA` or the collection output root. An episode identifier in the API uses `task~session~episode`, which corresponds to the three directory levels below the output root.

```text
empty/
  session-…/
    episode-000000/
      episode.json
      integrity.json
      inputs.jsonl
      events.jsonl
      workbench/
        meta.json
        steps.jsonl
      videos/
        camera_3.mp4
```

| File or directory | How to read it |
| --- | --- |
| `episode.json` | Read the format, session start settings, clocks, row count, notes, and `camera_videos` array. In simulation, `session.stopped_by` identifies the end cause, such as `web`, `session_end`, or `duration_limit`. |
| `integrity.json` | Check the episode ID and `passed` field before consuming data. Inspect individual checks and errors if it failed. |
| `workbench/meta.json`, `workbench/steps.jsonl` | Read collection metadata and one sample per line. Simulation rows contain robot state and command data. Real rows carry `command`, `measured`, and `command_minus_measured` by part, with `null` for unavailable values. |
| `inputs.jsonl` | Read received input messages, source sequences, and decode outcomes. |
| `events.jsonl` | Read recorded control events and their payloads. The console's Recent control events list reads live status. |
| `videos/<camera>.mp4` | Read the video and its manifest entry together. The rendered 60 Hz simulation path maps zero-based frame index to the matching workbench row. The manifest records codec, resolution, timing, and camera name. |
| `task/<task-id>/` | Read task-owned samples and camera references when the task declares them. Join layers by step and clock. |
| `images/<camera>/` | Find original PNGs in real observation recordings with still-frame capture. Row camera entries carry the image path and same-frame metadata. |

For a quick API check, list episodes with `GET /api/v1/episodes?task=empty` and read the chosen manifest and integrity result with `GET /api/v1/episodes/{id}`. See the [HTTP API](../reference/http.md#record-and-read-an-episode).

To inspect a downloaded simulation video, run:

```sh
ffprobe -v error -select_streams v:0 \
  -show_entries stream=codec_name,width,height,duration camera_3.mp4
```

The output gives the codec, frame size, and clip duration. Open the file in a player that supports the reported codec. Compare its duration and camera name with the episode manifest.

## Record task-specific data

### 1. Declare the streams in `task.json`

Add a `recording` object to the [task profile](../reference/task.md). The built-in `tabletop_cube_grasp` task records cube height and the `table` camera with this declaration.

```json
{
  "recording": {
    "format": "tabletop-cube-grasp-rec-v1",
    "mode": "extend",
    "topics": [
      {
        "topic": "tabletop/cube_height_m",
        "encoder": "dexstation.task_plugins.tabletop_cube_grasp:CubeHeightCsv"
      }
    ],
    "cameras": [{"name": "table", "fps": 30}]
  }
}
```

- Set `mode` to `extend` to add the declared streams to the global recording. Use `extend` for trajectory replay and LeRobot export. Set `mode` to `replace` to save the declared streams with episode metadata and clock rows. An `empty` task with no `recording` object uses the global recorder, as does a declaration with only `format`.
- Give each `topics` entry a platform topic name or shell-style pattern, an `encoder`, and optional `options` for that encoder.
- Give each `cameras` entry the name of a declared camera and its archive `fps`. Use 1–60 FPS for simulated cameras and 1–30 FPS for bound real cameras. A selected camera uses the declared rate. A selected real camera uses video in place of that camera's PNG capture.
- To record external ROS2 messages, add a `ros2` array inside `recording`. Each entry takes a `topic`, an installed message `type`, and an `encoder`, for example `{"topic":"/task/state","type":"std_msgs/msg/String","encoder":"jsonl"}`. The recorder subscribes during the episode with sensor-data QoS and sends the decoded messages to the encoder.

### 2. Publish from the task plugin

Export `observe(context, observation)` from the [task package](plugins.md). The built-in cube task publishes height in meters from the cube pose.

```python
def observe(context, observation):
    pose = observation.object_poses.get("cube")
    if pose is not None:
        context.topics.publish("tabletop/cube_height_m", float(pose[2]))
```

The `publish(topic, value, *, stamp=None)` method copies the value. Pass JSON-compatible data or a NumPy array. The default stamp contains the last control tick's `sim_time_s` and the host's `monotonic_ns`. The `sim_time_s` field is null until the simulation clock is set. Task actions and source factories can also publish through `context.topics`.

### 3. Choose or register an encoder

Use `jsonl` for one object per sample with `topic`, `stamp`, and `value`. Use `npz` for numeric or boolean samples with a fixed shape and dtype. Set `options.chunk_size` to control the number of samples per chunk. The default is 128.

For a custom encoder, provide a factory with `open(episode_dir, spec)`. Return a writer with `write(sample)` and `close()`. Write files under `spec.directory`. Each `TopicSample` provides `topic`, `value`, and `stamp`. The declaration above loads `CubeHeightCsv` by its `module:Factory` path. To use a short name, export this hook from the task package and set the topic's `encoder` to `cube_height_csv`.

```python
from dexstation.task_plugins.tabletop_cube_grasp import CubeHeightCsv


def configure_recording(context):
    context.recording.register_encoder("cube_height_csv", CubeHeightCsv)
```

### 4. Read the saved stream

Start **Tabletop cube grasp** in **Simulation**. Check that `tabletop/cube_height_m` appears in the live [HTTP topic catalog](../reference/http.md#routes) or MCP [`list_topics`](../reference/mcp.md#tools). Read the latest sample with `GET /api/v1/topics/tabletop%2Fcube_height_m` or call `read_topic` with `{"name":"tabletop/cube_height_m"}`.

[Record and save](#record-and-save) an episode. Open its directory under `tabletop_cube_grasp/`. Stream directories are numbered under `streams/` in declaration order, with platform topics before ROS2 topics. This example writes `streams/000/cube_height.csv` with `sim_time_s`, `monotonic_ns`, and `height_m`. The `jsonl` encoder writes `samples.jsonl` in its stream directory. The `npz` encoder writes numbered `.npz` chunks.

Read `camera_videos` in `episode.json` to find the recorded camera files. Check `task_streams` in `integrity.json` for each stream's directory, samples written, dropped samples, and encoder or ROS2 errors.
