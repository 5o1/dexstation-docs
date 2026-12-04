| Tool | Mode | Effect | Inputs | Result |
| --- | --- | --- | --- | --- |
| `list_capabilities` | Both | `read` | — | Array of declarations with `name`, `modes`, `effect`, and `purpose`. |
| `status` | Both | `read` | `fields` (array of string, optional) | Status summary object, or the requested subset of raw keys. |
| `config` | Both | `read` | `section` (string, optional) | Full configuration response or the selected top-level section. |
| `start_sim_session` | `simulation` | `sim_write` | `task` (string, optional) · `source` (string, required) · `seed` (integer, optional) · `duration_s` (number, optional) · `replay` (string, optional) | Session start response with `state` and `safety`. |
| `stop_session` | `simulation` | `sim_write` | — | Session stop response with `state` and `safety`. |
| `rollout_preflight` | Both | `sim_write` | `rollout` (object, required) · `start_pose_rad` (object, required) · `task` (string, optional) · `seed` (integer, optional) | Job object with progress and the certificate or failure when available. |
| `rollout_preview` | `simulation` | `sim_write` | `certificate_id` (string, required) | Simulation session receipt with `session_id`, `certificate_id`, and `status`. |
| `rollout_execute` | `real_robot` | `hardware` | `certificate_id` (string, required) · `recording` (object, optional) | Real execution receipt with `session_id`, `certificate_id`, and `status`. |
| `measured_arm_joints` | `real_robot` | `read` | — | Cached arm joint and timing object from the real service. |
| `stop_real_session` | `real_robot` | `hardware` | — | Real session stop response with `state` and `safety`. |
| `list_topics` | Both | `read` | — | `topics` array with `name`, `last_stamp`, and `rate_hz` for the active session. |
| `read_topic` | Both | `read` | `name` (string, minimum length `1`, required) | Latest `name`, `stamp`, and `value` for the requested topic. Returns an error when no sample exists. |
| `list_cameras` | Both | `read` | — | Camera inventory object, including declared and bound cameras. |
| `camera_start` | `real_robot` | `hardware` | `usb_port` (string, required) | Action receipt. Read status for camera readiness. |
| `camera_snapshot` | `real_robot` | `hardware` | `camera_name` (string, required) · `label` (string, optional) | Same-frame metadata in a JSON text block, then the saved PNG as an image block. |
| `camera_frame` | Both | `read` | `source` (`"real"`, `"preview"`, default `"preview"`, optional) · `photo` (string, optional) · `camera_name` (string, optional) | Source and selection metadata, then a JPEG preview or saved PNG image block. |
| `sim_snapshot` | `simulation` | `sim_write` | `cameras` (array of string, optional) | JSON with `snapshot` and ordered `image_files`, then one image block for each file. |
| `list_snapshots` | Both | `read` | — | Array of saved snapshot entries and metadata. |
| `list_camera_photos` | Both | `read` | `camera_name` (string, optional) | Array of saved calibration photo entries. |
| `recent_events` | Both | `read` | `n` (integer, minimum `0`, default `20`, optional) | Array of matching recent control events. |
