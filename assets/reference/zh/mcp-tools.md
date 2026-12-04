| 工具 | 模式 | 操作类别 | 输入 | 结果 |
| --- | --- | --- | --- | --- |
| `list_capabilities` | 两种模式 | `read` | — | 声明数组，包含 `name`、`modes`、`effect` 和 `purpose`。 |
| `status` | 两种模式 | `read` | `fields` (字符串数组, 可选) | 状态摘要对象，或仅包含所请求的原始键。 |
| `config` | 两种模式 | `read` | `section` (字符串, 可选) | 完整的配置响应或选中的顶层配置节。 |
| `start_sim_session` | `simulation` | `sim_write` | `task` (字符串, 可选) · `source` (字符串, 必填) · `seed` (整数, 可选) · `duration_s` (数值, 可选) · `replay` (字符串, 可选) | 会话启动响应，包含 `state` 和 `safety`。 |
| `stop_session` | `simulation` | `sim_write` | — | 会话停止响应，包含 `state` 和 `safety`。 |
| `rollout_preflight` | 两种模式 | `sim_write` | `rollout` (对象, 必填) · `start_pose_rad` (对象, 必填) · `task` (字符串, 可选) · `seed` (整数, 可选) | 作业对象，包含进度，以及可用时的证书或失败信息。 |
| `rollout_preview` | `simulation` | `sim_write` | `certificate_id` (字符串, 必填) | 仿真会话回执，包含 `session_id`、`certificate_id` 和 `status`。 |
| `rollout_execute` | `real_robot` | `hardware` | `certificate_id` (字符串, 必填) · `recording` (对象, 可选) | 实机执行回执，包含 `session_id`、`certificate_id` 和 `status`。 |
| `measured_arm_joints` | `real_robot` | `read` | — | 实机服务缓存的手臂关节数据和时间信息对象。 |
| `stop_real_session` | `real_robot` | `hardware` | — | 实机会话停止响应，包含 `state` 和 `safety`。 |
| `list_topics` | 两种模式 | `read` | — | 当前会话的 `topics` 数组，各项包含 `name`、`last_stamp` 和 `rate_hz`。 |
| `read_topic` | 两种模式 | `read` | `name` (字符串, 最小长度 `1`, 必填) | 指定话题最新样本的 `name`、`stamp` 和 `value`。没有样本时返回错误。 |
| `list_cameras` | 两种模式 | `read` | — | 相机清单对象，包含声明和已绑定的相机。 |
| `camera_start` | `real_robot` | `hardware` | `usb_port` (字符串, 必填) | 动作回执。读取状态以确认相机是否就绪。 |
| `camera_snapshot` | `real_robot` | `hardware` | `camera_name` (字符串, 必填) · `label` (字符串, 可选) | 先返回含同帧元数据的 JSON 文本块，再返回保存的 PNG 图像块。 |
| `camera_frame` | 两种模式 | `read` | `source` (`"real"`, `"preview"`, 默认值 `"preview"`, 可选) · `photo` (字符串, 可选) · `camera_name` (字符串, 可选) | 先返回来源和所选项的元数据，再返回 JPEG 预览或保存的 PNG 图像块。 |
| `sim_snapshot` | `simulation` | `sim_write` | `cameras` (字符串数组, 可选) | 先返回包含 `snapshot` 和有序 `image_files` 的 JSON，再为每个文件返回一块图像。 |
| `list_snapshots` | 两种模式 | `read` | — | 已保存的快照条目及元数据的数组。 |
| `list_camera_photos` | 两种模式 | `read` | `camera_name` (字符串, 可选) | 已保存的标定照片条目数组。 |
| `recent_events` | 两种模式 | `read` | `n` (整数, 最小值 `0`, 默认值 `20`, 可选) | 匹配条件的近期控制事件数组。 |
