| 字段 | 类型或取值 | 必填 | 约束 | 说明 |
| --- | --- | --- | --- | --- |
| `recording` | 对象 | — |  | 仅设置 `format` 时使用全局录制器。要选择数据流，请设置 `mode`。如果任务有自己的层格式，可以同时指定 `format`。 |
| `recording.format` | 字符串 | — | 最小长度 `1` | 任务层格式标识符。省略 `mode` 时必填。 |
| `recording.mode` | `"extend"`, `"replace"` | — |  | `extend` 保留全局录制内容。`replace` 保存选中的数据流、片段元数据和时钟采样行。 |
| `recording.topics` | 对象数组 | — |  |  |
| `recording.topics[].topic` | 字符串 | 是 | 最小长度 `1` | 平台话题名称或 shell 风格的匹配模式。 |
| `recording.topics[].encoder` | 字符串 | 是 | 最小长度 `1` | 已注册的编码器名称或 `module:Factory`。 |
| `recording.topics[].options` | 对象 | — |  | 编码器专用选项。 |
| `recording.cameras` | 对象数组 | — |  |  |
| `recording.cameras[].name` | 字符串 | 是 | 最小长度 `1` | 当前模式下已声明的相机名称。 |
| `recording.cameras[].fps` | 整数 | 是 | 最小值 `1`, 最大值 `60` | 归档帧率。实机相机归档最高支持 30 FPS。 |
| `recording.ros2` | 对象数组 | — |  |  |
| `recording.ros2[].topic` | 字符串 | 是 | 最小长度 `1` | 外部 ROS2 话题名称。 |
| `recording.ros2[].type` | 字符串 | 是 | 最小长度 `1` | 已安装的 ROS2 消息类型，例如 `std_msgs/msg/String`。 |
| `recording.ros2[].encoder` | 字符串 | 是 | 最小长度 `1` | 已注册的编码器名称或 `module:Factory`。 |
| `schema` | `"dexhand-task-v1"` | 是 |  |  |
| `id` | 字符串 | 是 | 匹配模式 `"^[a-z][a-z0-9_]*$"` |  |
| `version` | 字符串 | 是 | 匹配模式 `"^[0-9]+\\.[0-9]+$"` |  |
| `title` | 字符串 | 是 | 最小长度 `1` |  |
| `workbenches` | 字符串数组 | 是 |  |  |
| `backends` | 对象 | 是 |  |  |
| `backends.sapien` | 对象 | 是 |  |  |
| `backends.mjcf_export` | 对象 | — |  |  |
| `backends.<key>` | 对象 | — |  |  |
| `objects` | 任意类型数组 | 是 |  |  |
| `objects[].name` | 字符串 | 是 | 最小长度 `1` |  |
| `objects[].type` | `"rigid"`, `"static"`, `"articulation"` | 是 |  |  |
| `objects[].geometry` | 对象 | 是 |  |  |
| `objects[].geometry.collision_mesh` | `"sdf"`, `"coacd"` | — |  |  |
| `objects[].inertial` | 对象 | — |  |  |
| `objects[].material` | 对象 | — |  |  |
| `objects[].initial_pose` | 对象 | 是 |  |  |
| `objects[].initial_pose.frame` | 字符串 | 是 | 最小长度 `1` |  |
| `objects[].initial_pose.pose` | 数值数组 | 是 | 最少元素数 `7`, 最多元素数 `7` |  |
| `objects[].randomize` | 对象 | — |  |  |
| `objects[].collision` | 对象 | 是 |  |  |
| `objects[].collision.robots` | 布尔值 | 是 |  |  |
| `objects[].collision.environment` | 布尔值 | 是 |  |  |
| `objects[].collision.objects` | 布尔值 | 是 |  |  |
| `objects[].release` | 禁止提供 | — |  |  |
| `objects[].profile` | 禁止提供 | — |  |  |
| `objects[].fixed_root` | 禁止提供 | — |  |  |
| `objects[].collision_policy` | 禁止提供 | — |  |  |
| `objects[].initial_joint_positions` | 对象 | — |  |  |
| `objects[].initial_joint_positions.<key>` | 数值 | — |  |  |
| `objects[].type` | `"articulation"` | — |  |  |
| `objects[].geometry` | 对象 | — |  |  |
| `objects[].geometry.urdf` | 字符串 | 是 | 最小长度 `1` |  |
| `objects[].geometry.fixed_root` | 布尔值 | 是 |  |  |
| `objects[].type` | `"rigid"`, `"static"` | — |  |  |
| `objects[].initial_joint_positions` | 禁止提供 | — |  |  |
| `fixtures` | 对象数组 或 字符串 | 是 |  |  |
| `fixtures[].name` | 字符串 | 是 | 最小长度 `1` |  |
| `fixtures[].type` | `"static"` | 是 |  |  |
| `fixtures[].geometry` | 对象 | 是 |  |  |
| `fixtures[].geometry.collision_mesh` | `"sdf"`, `"coacd"` | — |  |  |
| `fixtures[].inertial` | 对象 | — |  |  |
| `fixtures[].material` | 对象 | — |  |  |
| `fixtures[].initial_pose` | 对象 | 是 |  |  |
| `fixtures[].initial_pose.frame` | 字符串 | 是 | 最小长度 `1` |  |
| `fixtures[].initial_pose.pose` | 数值数组 | 是 | 最少元素数 `7`, 最多元素数 `7` |  |
| `fixtures[].randomize` | 对象 | — |  |  |
| `fixtures[].collision` | 对象 | 是 |  |  |
| `fixtures[].collision.robots` | 布尔值 | 是 |  |  |
| `fixtures[].collision.environment` | 布尔值 | 是 |  |  |
| `fixtures[].collision.objects` | 布尔值 | 是 |  |  |
| `fixtures[].release` | 禁止提供 | — |  |  |
| `fixtures[].profile` | 禁止提供 | — |  |  |
| `fixtures[].fixed_root` | 禁止提供 | — |  |  |
| `fixtures[].collision_policy` | 禁止提供 | — |  |  |
| `fixtures[].initial_joint_positions` | 禁止提供 | — |  |  |
| `observations` | 对象数组 | 是 |  |  |
| `observations[].name` | 字符串 | 是 | 最小长度 `1` |  |
| `observations[].kind` | `"object_pose"`, `"object_velocity"`, `"articulation_q"`, `"contact"`, `"contact_force"`, `"plugin"` | 是 |  |  |
| `observations[].object` | 字符串 | — | 最小长度 `1` |  |
| `observations[].with` | 字符串数组 | — |  |  |
| `observations[].shape` | 整数数组 | — |  |  |
| `observations[].dtype` | 字符串 | — | 最小长度 `1` |  |
| `observations[].unit` | 字符串 | — |  |  |
| `observations[].plugin` | 字符串 | — | 最小长度 `1` |  |
| `sources` | 对象数组 | 是 |  |  |
| `sources[].id` | 字符串 | 是 | 匹配模式 `"^[a-z][a-z0-9_]*$"` |  |
| `sources[].module` | 字符串 | 是 | 最小长度 `1` |  |
| `sources[].task_sets` | 字符串 | — | 最小长度 `1` |  |
| `sources[].default_task_set` | 字符串 | — | 最小长度 `1` |  |
| `session_options` | 对象 | — |  |  |
| `session_options.<key>` | `session_option` | — |  |  |
| `cells` | 数组（元素为 `cell`） | 是 |  |  |
| `actions` | 对象 | 是 |  |  |
| `actions.<key>` | 任意类型 | — | 任选其一 `builtin` 或 `plugin` |  |
| `actions.<key>.builtin` | `"resample_objects"`, `"restore_initial"` | — |  |  |
| `actions.<key>.plugin` | 字符串 | — | 最小长度 `1` |  |
| `actions.<key>.objects` | 字符串数组 | — |  |  |
| `actions.<key>.while_recording` | `"forbidden"`, `"allowed"` | 是 |  |  |
| `evaluation` | 对象 或 null | 是 |  | 空任务的评估值为 null。 |
| `keep_out` | 对象数组 | 是 |  |  |
| `keep_out[].name` | 字符串 | 是 | 最小长度 `1` |  |
| `keep_out[].shape` | `"box"` | 是 |  |  |
| `keep_out[].frame` | 字符串 | 是 | 最小长度 `1` |  |
| `keep_out[].pose` | 数值数组 | 是 | 最少元素数 `7`, 最多元素数 `7` |  |
| `keep_out[].half_extents_m` | 数值数组 | 是 | 最少元素数 `3`, 最多元素数 `3` |  |
| `real_robot` | 对象 | 是 |  |  |
| `real_robot.twin_objects` | `"nominal"`, `"measured"`, `"hidden"`, `"none"` | 是 |  |  |
| `appearance` | 字符串 | — | 最小长度 `1` |  |
| `initial_robot_state` | 对象 | — |  |  |
| `initial_robot_state.hand_q` | 对象 | 是 |  |  |
| `initial_robot_state.hand_q.left` | 数值数组 | — | 最少元素数 `21`, 最多元素数 `21` |  |
| `initial_robot_state.hand_q.right` | 数值数组 | — | 最少元素数 `21`, 最多元素数 `21` |  |
| `cameras` | 数组（元素为 `camera`） | — |  |  |
| `auxiliary_cameras` | 对象数组 | — |  |  |
| `auxiliary_cameras[].id` | 字符串 | 是 | 匹配模式 `"^[a-z][a-z0-9_]*$"` |  |
| `auxiliary_cameras[].record` | 布尔值 | 是 |  |  |
| `auxiliary_cameras[].fps` | 整数 | 是 | 最小值 `1`, 最大值 `60` |  |
| `auxiliary_cameras[].object` | 字符串 或 null | 是 | 最小长度 `1` |  |
| `auxiliary_cameras[].position` | 数值数组 | 是 | 最少元素数 `3`, 最多元素数 `3` |  |
| `auxiliary_cameras[].target` | 数值数组 | 是 | 最少元素数 `3`, 最多元素数 `3` |  |
| `auxiliary_cameras[].up` | 数值数组 | 是 | 最少元素数 `3`, 最多元素数 `3` |  |
| `auxiliary_cameras[].fit_render_meshes` | 布尔值 | 是 |  |  |
| `auxiliary_cameras[].framing_margin` | 数值 | 是 | 大于 `1` |  |
| `auxiliary_cameras[].atlas_slot` | 整数 | 是 | 最小值 `0`, 最大值 `4` |  |
| `panes` | 任意类型数组 | — |  |  |
| `panes[].id` | 字符串 | 是 | 匹配模式 `"^[a-z][a-z0-9_]*$"` |  |
| `panes[].title` | 字符串 | 是 | 最小长度 `1` |  |
| `panes[].weight` | 整数 | — |  |  |
| `panes[].camera` | 字符串 | — | 匹配模式 `"^[a-z][a-z0-9_]*$"` |  |
| `panes[].module` | 字符串 | — | 最小长度 `1` |  |
| `panes[].css` | 字符串 | — | 最小长度 `1` |  |
| `panes[].modes` | 数组 或 null | — |  |  |
| `panes[].visible_when` | 对象 | — |  |  |

### session_option

| 字段 | 类型或取值 | 必填 | 约束 | 说明 |
| --- | --- | --- | --- | --- |
| `type` | `"enum"`, `"integer"`, `"number"`, `"boolean"`, `"string"` | 是 |  |  |
| `label` | 字符串 | 是 | 最小长度 `1` |  |
| `default` | 任意类型 | — |  |  |
| `values` | 数组 | — | 最少元素数 `1`, 元素不得重复 |  |
| `minimum` | 数值 | — |  |  |
| `maximum` | 数值 | — |  |  |
| `sources` | 字符串数组 | 是 | 最少元素数 `1`, 元素不得重复 |  |
| `modes` | 数组（元素为 `"simulation"`, `"real_robot"`） | 是 | 最少元素数 `1`, 元素不得重复 |  |
| `type` | `"enum"` | — |  |  |
| `minimum` | 禁止提供 | — |  |  |
| `maximum` | 禁止提供 | — |  |  |
| `type` | `"integer"` | — |  |  |
| `default` | 整数 | — |  |  |
| `values` | 禁止提供 | — |  |  |
| `type` | `"number"` | — |  |  |
| `default` | 数值 | — |  |  |
| `type` | `"boolean"` | — |  |  |
| `default` | 布尔值 | — |  |  |
| `type` | `"string"` | — |  |  |
| `default` | 字符串 | — |  |  |

### cell

| 字段 | 类型或取值 | 必填 | 约束 | 说明 |
| --- | --- | --- | --- | --- |
| `id` | 字符串 | 是 | 匹配模式 `"^[a-z][a-z0-9_]*$"` |  |
| `title` | 字符串 | 是 | 最小长度 `1` |  |
| `module` | 字符串 | — | 最小长度 `1` |  |
| `css` | 字符串 | — | 最小长度 `1` |  |
| `size` | 字符串 | — | 最小长度 `1` |  |
| `modes` | 数组 或 null | — |  |  |
| `visible_when` | 对象 | — |  |  |
| `builtin` | `"values"`, `"lamps"`, `"banner"`, `"controls"` | — |  |  |
| `source` | 对象 | — |  |  |
| `states` | 对象 | — |  |  |
| `states.<key>` | 字符串 | — |  |  |
| `speak_on_change` | 布尔值 | — |  |  |
| `fields` | 对象数组 | — |  |  |
| `fields[].key` | 字符串 | 是 | 最小长度 `1` |  |
| `fields[].label` | 字符串 | 是 | 最小长度 `1` |  |
| `fields[].unit` | 字符串 | — | 最小长度 `1` |  |
| `fields[].digits` | 整数 | — | 最小值 `0` |  |
| `controls` | 对象数组 | — |  |  |
| `controls[].label` | 字符串 | 是 | 最小长度 `1` |  |
| `controls[].action` | 字符串 | 是 | 最小长度 `1` |  |
| `controls[].hotkey` | 字符串 | — | 最小长度 `1` |  |
