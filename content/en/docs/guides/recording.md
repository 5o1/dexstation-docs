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
