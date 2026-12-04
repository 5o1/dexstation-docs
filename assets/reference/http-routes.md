| Method | Route | Input | Result |
| --- | --- | --- | --- |
| GET, HEAD | `/` | — | Console HTML and browser session cookie. |
| GET, HEAD | `/announcer.mjs` | — | Console JavaScript module. |
| POST | `/api/v1/action` | `action` (string), optional `params` (object). | Receipt from the active mode. Actions include a task action ID, `part.set` with `part` and `on`, `twin.set` with `on`, and `camera.set` with `usb_port` and `on` when the mode offers them. |
| POST | `/api/v1/arms/init` | Optional `side` (`left` or `right`), optional `session` (session settings for idle start). | 202 with `session_id` and state. Queue the forward initialization of the selected arm or both arms. |
| GET, HEAD | `/api/v1/camera/photos` | Query: optional `camera_name`. | Saved calibration photo list. |
| GET, HEAD | `/api/v1/camera/photos/{name}` | Path: `name`. Query: optional `camera_name`. | Original saved photo or its metadata file. |
| GET, HEAD | `/api/v1/camera/preview.jpg` | Query: optional `camera_name`. | Fresh JPEG preview. |
| GET, HEAD | `/api/v1/camera/record/state` | — | RGB-D recording state and quality report. |
| GET, HEAD | `/api/v1/camera/status` | Query: optional `camera_name`. | Camera state, devices, and quality data. |
| GET, HEAD | `/api/v1/camera/still.jpg` | Query: `camera_name`. | Last saved still for a stopped real view. |
| POST | `/api/v1/camera/{action}` | Path: `start`, `stop`, `snapshot`, `record/start`, or `record/stop`. For `snapshot`: optional query `camera_name` and body `label`. | Camera operation result. Snapshot returns the saved PNG name and same-frame metadata when using a bound real camera. |
| GET, HEAD | `/api/v1/cameras` | — | Camera inventory with `declared`, connected `cameras`, and `disconnected` entries. |
| POST | `/api/v1/cameras/aux` | `usb_port` (bound port), `add` (boolean). | Camera inventory after adding or removing an auxiliary view. |
| POST | `/api/v1/cameras/main` | `usb_port` (bound port or null). | Camera inventory after assigning or clearing the main view. |
| POST | `/api/v1/can/bring-up` | `role: linkerta`, optional `password` for the installed helper. | CAN readiness result. HTTP 409 on a failed bring-up. |
| GET, HEAD | `/api/v1/config` | — | Configuration catalog, capabilities, effective defaults, and current `state`. |
| GET, HEAD | `/api/v1/episodes` | Query: optional `task`. | Array of episode summaries including IDs, notes, cameras, and integrity. |
| GET, HEAD | `/api/v1/episodes/{id}` | Path: `id`. | Episode `id`, `meta`, `integrity`, and `voided`, plus state. |
| POST | `/api/v1/episodes/{id}/export` | Path: `id`. | Export result including `output` for an eligible episode. |
| GET, HEAD | `/api/v1/episodes/{id}/video/{camera}` | Path: `id`, `camera`. | Download the declared episode camera MP4. |
| POST | `/api/v1/episodes/{id}/void` | Path: `id`. Body: optional `reason`. | Mark the episode void and return the result with state. |
| GET, HEAD | `/api/v1/events` | — | Server-Sent Events with full status snapshots. |
| POST | `/api/v1/glove-overlay` | `layers` with booleans `enabled`, `A`, and `C`. | Current state after updating overlay visibility. |
| POST | `/api/v1/glove-recording` | Optional `hand` (`left` or `right`) and `label`. | Start guided glove capture and return its status. |
| POST | `/api/v1/glove-recording/cancel` | — | Cancel guided capture and return its status. |
| POST | `/api/v1/hands/init` | Optional `side` (`left` or `right`), optional `session` (session settings for idle start). | 202 with `session_id` and state. Queue opening the selected hand or both hands. |
| POST | `/api/v1/mode/switch` | `mode` (registered mode ID). | State after activating the requested mode. |
| POST | `/api/v1/notes` | `text` (string). | Current state after appending the note. |
| GET, HEAD | `/api/v1/real/arm-joints` | — | Cached joints, keyed by arm, with sample timing. |
| POST | `/api/v1/real/arm-joints/acquire` | — | Fresh joints from the real-mode observer while idle. Includes `arms.<part>.q_rad`. |
| POST | `/api/v1/real/estop` | Optional `clicked_wall_ms`. | Real stop report with the arm power-off request and hand output latch result. |
| POST | `/api/v1/real/halt` | Optional `clicked_wall_ms`. | Real stop report with the arm hold request and hand output latch result. |
| POST | `/api/v1/recording/start` | Optional `note` and `force` (boolean, default false). | Start recording and return `episode_id` with state. Use force only with operator authorization. |
| POST | `/api/v1/recording/stop` | — | Return `episode_id` and state while saving and integrity checking proceed. |
| POST | `/api/v1/remote-control` | `enabled` (boolean), local browser session required. | Current state after updating remote write permission. |
| POST | `/api/v1/retarget/switch` | `method` from `config.retarget_methods`. | State after switching the running ROS2 retarget process. |
| POST | `/api/v1/rollouts/execute` | `certificate_id`, optional `recording: {cameras: [...]}`. | 202 with `session_id`, `certificate_id`, and `status: arming` in Real robot. |
| POST | `/api/v1/rollouts/preflight` | `rollout`, `start_pose_rad`, optional `task` and `seed`. | 202 with `preflight_id`, status, and progress counters. |
| GET, HEAD | `/api/v1/rollouts/preflight/{id}` | Path: `id`. | Job status and progress. A certified job includes `certificate`, `warnings`, and `facing`. A failed job includes `error`. |
| POST | `/api/v1/rollouts/preview` | `certificate_id`. | 202 with `session_id`, `certificate_id`, and `status: starting` in Simulation. |
| POST | `/api/v1/session/start` | Session options in the table below. | Current state after accepting a session start. |
| POST | `/api/v1/session/stop` | — | Current state after stopping the session and its owned resources. |
| POST | `/api/v1/signal-source/switch` | `source` (`teleop` or `real_robot`). | State after switching the live signal source when supported. |
| POST | `/api/v1/snapshot` | Optional `delay_s` (0–3600) and `label` (up to 120 characters). | Scheduled snapshot with job ID. |
| POST | `/api/v1/snapshot/cancel` | — | Snapshot job status after canceling a pending countdown. |
| GET, HEAD | `/api/v1/snapshots` | — | Published snapshots with names, metadata, and available files. |
| GET, HEAD | `/api/v1/snapshots/{name}` | Path: `name` or `name/file`. | Snapshot metadata or an individual PNG/JSON file. |
| GET, HEAD | `/api/v1/status` | — | Full status snapshot including session, recording, parts, stream, disk, and recent control events. |
| POST | `/api/v1/task/action` | `action` (string), optional `params` (object). | Task action receipt. 409 if the action forbids use during recording. |
| GET, HEAD | `/api/v1/tasks/{task_id}/cells` | Path: `task_id`. Query: optional `workbench` ID. | `cells`, `panes`, and `actions`, with served module and CSS paths. |
| GET, HEAD | `/api/v1/topics` | — | `topics` array with `name`, `last_stamp`, and `rate_hz` for the active session. Empty when no session is running. |
| GET, HEAD | `/api/v1/topics/{name}` | Path parameter `name` is the topic name. URL-encode it. | Latest `name`, `stamp`, and `value`. HTTP 404 when no sample exists and HTTP 422 when the value is unavailable. |
| GET, HEAD | `/api/v1/twin/still.png` | Query: optional `camera`, `workbench`, `task`, and `scene`. | PNG still for the selected twin scene. |
| POST | `/api/v1/view` | `view` (primary camera name). | Current state after selecting the main camera. |
| GET, HEAD | `/aux-video` | Query: optional `stream`. | WebSocket allocation messages or binary frames for an allocated stream. |
| GET, HEAD | `/auxiliary-panel.mjs` | — | Console JavaScript module. |
| GET, HEAD | `/camera-panel.mjs` | — | Console JavaScript module. |
| GET, HEAD | `/concept/{filename}` | Filename below this prefix. | Console artwork and related assets. |
| GET, HEAD | `/concept/twin-camera_3.png` | — | Main twin still. Legacy path for the same resource as the twin still API. |
| GET, HEAD | `/console-modes.mjs` | — | Console JavaScript module. |
| GET, HEAD | `/glove-recording.mjs` | — | Console JavaScript module. |
| GET, HEAD | `/overlay/{filename}` | Filename below this prefix. | Console styles, fonts, and presentation modules. |
| GET, HEAD | `/real-camera.mjs` | — | Console JavaScript module. |
| GET, HEAD | `/session-controls.mjs` | — | Console JavaScript module. |
| GET, HEAD | `/task-cells.mjs` | — | Console JavaScript module. |
| GET, HEAD | `/tasks/{task_id}/web/{file}` | Path: `task_id`, `file`. | File relative to the registered task's web directory. |
| GET, HEAD | `/teleop-table.mjs` | — | Console JavaScript module. |
| GET, HEAD | `/tools/{filename}` | Filename below this prefix. | Shared web tool module. |
| GET, HEAD | `/twin-panel.mjs` | — | Console JavaScript module. |
| GET, HEAD | `/video` | — | Main simulation WebSocket video stream. |
| GET, HEAD | `/web/{filename}` | Filename below this prefix. | Renderer web assets. |
