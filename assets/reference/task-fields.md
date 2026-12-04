| Field | Type or values | Required | Constraints | Description |
| --- | --- | --- | --- | --- |
| `recording` | object | — |  | Use `format` alone for the global recorder. To select streams, set `mode` and include `format` if the task owns a layer format. |
| `recording.format` | string | — | minimum length `1` | Task layer format identifier. Required when `mode` is omitted. |
| `recording.mode` | `"extend"`, `"replace"` | — |  | Use `extend` to keep the global recording or `replace` to keep episode metadata and clock rows with the selected streams. |
| `recording.topics` | array of object | — |  |  |
| `recording.topics[].topic` | string | yes | minimum length `1` | Platform topic name or shell-style pattern. |
| `recording.topics[].encoder` | string | yes | minimum length `1` | Registered encoder name or `module:Factory`. |
| `recording.topics[].options` | object | — |  | Encoder-specific options. |
| `recording.cameras` | array of object | — |  |  |
| `recording.cameras[].name` | string | yes | minimum length `1` | Declared camera name for the active mode. |
| `recording.cameras[].fps` | integer | yes | minimum `1`, maximum `60` | Archive frames per second. The real camera archive supports up to 30. |
| `recording.ros2` | array of object | — |  |  |
| `recording.ros2[].topic` | string | yes | minimum length `1` | External ROS2 topic name. |
| `recording.ros2[].type` | string | yes | minimum length `1` | Installed ROS2 message type, such as `std_msgs/msg/String`. |
| `recording.ros2[].encoder` | string | yes | minimum length `1` | Registered encoder name or `module:Factory`. |
| `schema` | `"dexhand-task-v1"` | yes |  |  |
| `id` | string | yes | pattern `"^[a-z][a-z0-9_]*$"` |  |
| `version` | string | yes | pattern `"^[0-9]+\\.[0-9]+$"` |  |
| `title` | string | yes | minimum length `1` |  |
| `workbenches` | array of string | yes |  |  |
| `backends` | object | yes |  |  |
| `backends.sapien` | object | yes |  |  |
| `backends.mjcf_export` | object | — |  |  |
| `backends.<key>` | object | — |  |  |
| `objects` | array of any | yes |  |  |
| `objects[].name` | string | yes | minimum length `1` |  |
| `objects[].type` | `"rigid"`, `"static"`, `"articulation"` | yes |  |  |
| `objects[].geometry` | object | yes |  |  |
| `objects[].geometry.collision_mesh` | `"sdf"`, `"coacd"` | — |  |  |
| `objects[].inertial` | object | — |  |  |
| `objects[].material` | object | — |  |  |
| `objects[].initial_pose` | object | yes |  |  |
| `objects[].initial_pose.frame` | string | yes | minimum length `1` |  |
| `objects[].initial_pose.pose` | array of number | yes | fewest items `7`, most items `7` |  |
| `objects[].randomize` | object | — |  |  |
| `objects[].collision` | object | yes |  |  |
| `objects[].collision.robots` | boolean | yes |  |  |
| `objects[].collision.environment` | boolean | yes |  |  |
| `objects[].collision.objects` | boolean | yes |  |  |
| `objects[].release` | forbidden | — |  |  |
| `objects[].profile` | forbidden | — |  |  |
| `objects[].fixed_root` | forbidden | — |  |  |
| `objects[].collision_policy` | forbidden | — |  |  |
| `objects[].initial_joint_positions` | object | — |  |  |
| `objects[].initial_joint_positions.<key>` | number | — |  |  |
| `objects[].type` | `"articulation"` | — |  |  |
| `objects[].geometry` | object | — |  |  |
| `objects[].geometry.urdf` | string | yes | minimum length `1` |  |
| `objects[].geometry.fixed_root` | boolean | yes |  |  |
| `objects[].type` | `"rigid"`, `"static"` | — |  |  |
| `objects[].initial_joint_positions` | forbidden | — |  |  |
| `fixtures` | array of object or string | yes |  |  |
| `fixtures[].name` | string | yes | minimum length `1` |  |
| `fixtures[].type` | `"static"` | yes |  |  |
| `fixtures[].geometry` | object | yes |  |  |
| `fixtures[].geometry.collision_mesh` | `"sdf"`, `"coacd"` | — |  |  |
| `fixtures[].inertial` | object | — |  |  |
| `fixtures[].material` | object | — |  |  |
| `fixtures[].initial_pose` | object | yes |  |  |
| `fixtures[].initial_pose.frame` | string | yes | minimum length `1` |  |
| `fixtures[].initial_pose.pose` | array of number | yes | fewest items `7`, most items `7` |  |
| `fixtures[].randomize` | object | — |  |  |
| `fixtures[].collision` | object | yes |  |  |
| `fixtures[].collision.robots` | boolean | yes |  |  |
| `fixtures[].collision.environment` | boolean | yes |  |  |
| `fixtures[].collision.objects` | boolean | yes |  |  |
| `fixtures[].release` | forbidden | — |  |  |
| `fixtures[].profile` | forbidden | — |  |  |
| `fixtures[].fixed_root` | forbidden | — |  |  |
| `fixtures[].collision_policy` | forbidden | — |  |  |
| `fixtures[].initial_joint_positions` | forbidden | — |  |  |
| `observations` | array of object | yes |  |  |
| `observations[].name` | string | yes | minimum length `1` |  |
| `observations[].kind` | `"object_pose"`, `"object_velocity"`, `"articulation_q"`, `"contact"`, `"contact_force"`, `"plugin"` | yes |  |  |
| `observations[].object` | string | — | minimum length `1` |  |
| `observations[].with` | array of string | — |  |  |
| `observations[].shape` | array of integer | — |  |  |
| `observations[].dtype` | string | — | minimum length `1` |  |
| `observations[].unit` | string | — |  |  |
| `observations[].plugin` | string | — | minimum length `1` |  |
| `sources` | array of object | yes |  |  |
| `sources[].id` | string | yes | pattern `"^[a-z][a-z0-9_]*$"` |  |
| `sources[].module` | string | yes | minimum length `1` |  |
| `sources[].task_sets` | string | — | minimum length `1` |  |
| `sources[].default_task_set` | string | — | minimum length `1` |  |
| `session_options` | object | — |  |  |
| `session_options.<key>` | `session_option` | — |  |  |
| `cells` | array of `cell` | yes |  |  |
| `actions` | object | yes |  |  |
| `actions.<key>` | any | — | one of `builtin` or `plugin` |  |
| `actions.<key>.builtin` | `"resample_objects"`, `"restore_initial"` | — |  |  |
| `actions.<key>.plugin` | string | — | minimum length `1` |  |
| `actions.<key>.objects` | array of string | — |  |  |
| `actions.<key>.while_recording` | `"forbidden"`, `"allowed"` | yes |  |  |
| `evaluation` | object or null | yes |  | No evaluation for empty. |
| `keep_out` | array of object | yes |  |  |
| `keep_out[].name` | string | yes | minimum length `1` |  |
| `keep_out[].shape` | `"box"` | yes |  |  |
| `keep_out[].frame` | string | yes | minimum length `1` |  |
| `keep_out[].pose` | array of number | yes | fewest items `7`, most items `7` |  |
| `keep_out[].half_extents_m` | array of number | yes | fewest items `3`, most items `3` |  |
| `real_robot` | object | yes |  |  |
| `real_robot.twin_objects` | `"nominal"`, `"measured"`, `"hidden"`, `"none"` | yes |  |  |
| `appearance` | string | — | minimum length `1` |  |
| `initial_robot_state` | object | — |  |  |
| `initial_robot_state.hand_q` | object | yes |  |  |
| `initial_robot_state.hand_q.left` | array of number | — | fewest items `21`, most items `21` |  |
| `initial_robot_state.hand_q.right` | array of number | — | fewest items `21`, most items `21` |  |
| `cameras` | array of `camera` | — |  |  |
| `auxiliary_cameras` | array of object | — |  |  |
| `auxiliary_cameras[].id` | string | yes | pattern `"^[a-z][a-z0-9_]*$"` |  |
| `auxiliary_cameras[].record` | boolean | yes |  |  |
| `auxiliary_cameras[].fps` | integer | yes | minimum `1`, maximum `60` |  |
| `auxiliary_cameras[].object` | string or null | yes | minimum length `1` |  |
| `auxiliary_cameras[].position` | array of number | yes | fewest items `3`, most items `3` |  |
| `auxiliary_cameras[].target` | array of number | yes | fewest items `3`, most items `3` |  |
| `auxiliary_cameras[].up` | array of number | yes | fewest items `3`, most items `3` |  |
| `auxiliary_cameras[].fit_render_meshes` | boolean | yes |  |  |
| `auxiliary_cameras[].framing_margin` | number | yes | greater than `1` |  |
| `auxiliary_cameras[].atlas_slot` | integer | yes | minimum `0`, maximum `4` |  |
| `panes` | array of any | — |  |  |
| `panes[].id` | string | yes | pattern `"^[a-z][a-z0-9_]*$"` |  |
| `panes[].title` | string | yes | minimum length `1` |  |
| `panes[].weight` | integer | — |  |  |
| `panes[].camera` | string | — | pattern `"^[a-z][a-z0-9_]*$"` |  |
| `panes[].module` | string | — | minimum length `1` |  |
| `panes[].css` | string | — | minimum length `1` |  |
| `panes[].modes` | array or null | — |  |  |
| `panes[].visible_when` | object | — |  |  |

### session_option

| Field | Type or values | Required | Constraints | Description |
| --- | --- | --- | --- | --- |
| `type` | `"enum"`, `"integer"`, `"number"`, `"boolean"`, `"string"` | yes |  |  |
| `label` | string | yes | minimum length `1` |  |
| `default` | any | — |  |  |
| `values` | array | — | fewest items `1`, unique items |  |
| `minimum` | number | — |  |  |
| `maximum` | number | — |  |  |
| `sources` | array of string | yes | fewest items `1`, unique items |  |
| `modes` | array of `"simulation"`, `"real_robot"` | yes | fewest items `1`, unique items |  |
| `type` | `"enum"` | — |  |  |
| `minimum` | forbidden | — |  |  |
| `maximum` | forbidden | — |  |  |
| `type` | `"integer"` | — |  |  |
| `default` | integer | — |  |  |
| `values` | forbidden | — |  |  |
| `type` | `"number"` | — |  |  |
| `default` | number | — |  |  |
| `type` | `"boolean"` | — |  |  |
| `default` | boolean | — |  |  |
| `type` | `"string"` | — |  |  |
| `default` | string | — |  |  |

### cell

| Field | Type or values | Required | Constraints | Description |
| --- | --- | --- | --- | --- |
| `id` | string | yes | pattern `"^[a-z][a-z0-9_]*$"` |  |
| `title` | string | yes | minimum length `1` |  |
| `module` | string | — | minimum length `1` |  |
| `css` | string | — | minimum length `1` |  |
| `size` | string | — | minimum length `1` |  |
| `modes` | array or null | — |  |  |
| `visible_when` | object | — |  |  |
| `builtin` | `"values"`, `"lamps"`, `"banner"`, `"controls"` | — |  |  |
| `source` | object | — |  |  |
| `states` | object | — |  |  |
| `states.<key>` | string | — |  |  |
| `speak_on_change` | boolean | — |  |  |
| `fields` | array of object | — |  |  |
| `fields[].key` | string | yes | minimum length `1` |  |
| `fields[].label` | string | yes | minimum length `1` |  |
| `fields[].unit` | string | — | minimum length `1` |  |
| `fields[].digits` | integer | — | minimum `0` |  |
| `controls` | array of object | — |  |  |
| `controls[].label` | string | yes | minimum length `1` |  |
| `controls[].action` | string | yes | minimum length `1` |  |
| `controls[].hotkey` | string | — | minimum length `1` |  |
