| 方法 | 路由 | 输入 | 结果 |
| --- | --- | --- | --- |
| GET, HEAD | `/` | — | 控制台 HTML 和浏览器会话 Cookie。 |
| GET, HEAD | `/announcer.mjs` | — | 控制台 JavaScript 模块。 |
| POST | `/api/v1/action` | `action`（字符串），可选 `params`（对象）。 | 当前模式返回的回执。动作可为任务动作 ID，或当前模式支持的下列动作。`part.set` 接受 `part` 和 `on`，`twin.set` 接受 `on`，`camera.set` 接受 `usb_port` 和 `on`。 |
| POST | `/api/v1/arms/init` | 可选 `side`（`left` 或 `right`）和 `session`（空闲时启动会话的设置）。 | 返回 202、`session_id` 和状态，并将选定手臂或双臂的前伸初始化请求加入队列。 |
| GET, HEAD | `/api/v1/camera/photos` | 可选查询参数 `camera_name`。 | 已保存的标定照片列表。 |
| GET, HEAD | `/api/v1/camera/photos/{name}` | 路径参数 `name`，可选查询参数 `camera_name`。 | 已保存的原始照片或其元数据文件。 |
| GET, HEAD | `/api/v1/camera/preview.jpg` | 可选查询参数 `camera_name`。 | 最新的 JPEG 预览。 |
| GET, HEAD | `/api/v1/camera/record/state` | — | RGB-D 录制状态和质量报告。 |
| GET, HEAD | `/api/v1/camera/status` | 可选查询参数 `camera_name`。 | 相机状态、设备和质量数据。 |
| GET, HEAD | `/api/v1/camera/still.jpg` | 查询参数 `camera_name`。 | 已停止的实机视图最后保存的静态画面。 |
| POST | `/api/v1/camera/{action}` | 路径取值为 `start`、`stop`、`snapshot`、`record/start` 或 `record/stop`。使用 `snapshot` 时，可提供查询参数 `camera_name` 和请求体字段 `label`。 | 相机操作结果。对已绑定的实体相机执行快照时，返回保存的 PNG 文件名和同帧元数据。 |
| GET, HEAD | `/api/v1/cameras` | — | 相机清单，包含 `declared`、已连接的 `cameras` 和 `disconnected` 条目。 |
| POST | `/api/v1/cameras/aux` | `usb_port`（已绑定的端口）和 `add`（布尔值）。 | 添加或移除辅助视图后的相机清单。 |
| POST | `/api/v1/cameras/main` | `usb_port`（已绑定的端口或 null）。 | 分配或取消主视图后的相机清单。 |
| POST | `/api/v1/can/bring-up` | `role: linkerta`，以及供已安装的辅助程序使用的可选 `password`。 | CAN 就绪检查结果。启动失败时返回 HTTP 409。 |
| GET, HEAD | `/api/v1/config` | — | 配置目录、能力、生效的默认值及当前 `state`。 |
| GET, HEAD | `/api/v1/episodes` | 可选查询参数 `task`。 | 片段摘要数组，包含 ID、备注、相机和完整性信息。 |
| GET, HEAD | `/api/v1/episodes/{id}` | 路径参数 `id`。 | 片段的 `id`、`meta`、`integrity` 和 `voided`，以及当前状态。 |
| POST | `/api/v1/episodes/{id}/export` | 路径参数 `id`。 | 符合条件的片段的导出结果，包含 `output`。 |
| GET, HEAD | `/api/v1/episodes/{id}/video/{camera}` | 路径参数 `id` 和 `camera`。 | 下载片段中声明的相机 MP4。 |
| POST | `/api/v1/episodes/{id}/void` | 路径参数 `id`，请求体可选 `reason`。 | 将片段标记为作废，返回操作结果和状态。 |
| GET, HEAD | `/api/v1/events` | — | 包含完整状态快照的服务器发送事件。 |
| POST | `/api/v1/glove-overlay` | `layers` 包含布尔值 `enabled`、`A` 和 `C`。 | 更新叠加层显示设置后的当前状态。 |
| POST | `/api/v1/glove-recording` | 可选 `hand`（`left` 或 `right`）和 `label`。 | 开始按提示采集手套数据，返回采集状态。 |
| POST | `/api/v1/glove-recording/cancel` | — | 取消按提示进行的采集，返回采集状态。 |
| POST | `/api/v1/hands/init` | 可选 `side`（`left` 或 `right`）和 `session`（空闲时启动会话的设置）。 | 返回 202、`session_id` 和状态，并将张开选定机械手或双手的请求加入队列。 |
| POST | `/api/v1/mode/switch` | `mode`（已注册的模式 ID）。 | 激活所请求模式后的状态。 |
| POST | `/api/v1/notes` | `text`（字符串）。 | 追加备注后的当前状态。 |
| GET, HEAD | `/api/v1/real/arm-joints` | — | 按手臂区分的缓存关节值及采样时间。 |
| POST | `/api/v1/real/arm-joints/acquire` | — | 实机空闲时重新采集的关节值，包含 `arms.<part>.q_rad`。 |
| POST | `/api/v1/real/estop` | 可选 `clicked_wall_ms`。 | 实机停止报告，包含手臂断电请求和机械手输出锁定结果。 |
| POST | `/api/v1/real/halt` | 可选 `clicked_wall_ms`。 | 实机停止报告，包含手臂保持请求和机械手输出锁定结果。 |
| POST | `/api/v1/recording/start` | 可选 `note` 和 `force`（布尔值，默认 false）。 | 开始录制，返回 `episode_id` 和状态。仅在获得操作员授权后使用 force。 |
| POST | `/api/v1/recording/stop` | — | 在保存和完整性检查期间返回 `episode_id` 和状态。 |
| POST | `/api/v1/remote-control` | `enabled`（布尔值），须使用本地浏览器会话。 | 更新远程写入权限后的当前状态。 |
| POST | `/api/v1/retarget/switch` | 从 `config.retarget_methods` 选取 `method`。 | 切换正在运行的 ROS2 重定向进程后的状态。 |
| POST | `/api/v1/rollouts/execute` | `certificate_id`，可选 `recording: {cameras: [...]}`。 | 在 Real robot 模式返回 202，包含 `session_id`、`certificate_id` 和 `status: arming`。 |
| POST | `/api/v1/rollouts/preflight` | `rollout`、`start_pose_rad`，可选 `task` 和 `seed`。 | 返回 202，包含 `preflight_id`、状态和进度计数。 |
| GET, HEAD | `/api/v1/rollouts/preflight/{id}` | 路径参数 `id`。 | 作业状态和进度。认证成功的作业包含 `certificate`、`warnings` 和 `facing`。失败的作业包含 `error`。 |
| POST | `/api/v1/rollouts/preview` | `certificate_id`。 | 在 Simulation 模式返回 202，包含 `session_id`、`certificate_id` 和 `status: starting`。 |
| POST | `/api/v1/session/start` | 使用下方表格中的会话选项。 | 接受会话启动请求后的当前状态。 |
| POST | `/api/v1/session/stop` | — | 停止会话及其资源后的当前状态。 |
| POST | `/api/v1/signal-source/switch` | `source`（`teleop` 或 `real_robot`）。 | 支持切换时，返回切换实时信号源后的状态。 |
| POST | `/api/v1/snapshot` | 可选 `delay_s`（0–3600）和 `label`（最多 120 个字符）。 | 已安排的快照及其作业 ID。 |
| POST | `/api/v1/snapshot/cancel` | — | 取消正在倒计时的快照后返回作业状态。 |
| GET, HEAD | `/api/v1/snapshots` | — | 已发布的快照及其名称、元数据和可用文件。 |
| GET, HEAD | `/api/v1/snapshots/{name}` | 路径参数 `name` 或 `name/file`。 | 快照元数据或单个 PNG、JSON 文件。 |
| GET, HEAD | `/api/v1/status` | — | 完整的状态快照，包含会话、录制、部件、视频流、磁盘和近期控制事件。 |
| POST | `/api/v1/task/action` | `action`（字符串），可选 `params`（对象）。 | 任务动作回执。动作禁止在录制期间使用时返回 409。 |
| GET, HEAD | `/api/v1/tasks/{task_id}/cells` | 路径参数 `task_id`；查询参数可选工作台 ID `workbench`。 | `cells`、`panes` 和 `actions`，以及服务提供的模块和 CSS 路径。 |
| GET, HEAD | `/api/v1/topics` | — | 当前会话的 `topics` 数组，各项包含 `name`、`last_stamp` 和 `rate_hz`。会话未运行时返回空数组。 |
| GET, HEAD | `/api/v1/topics/{name}` | 对路径参数 `name` 中的话题名称进行 URL 编码。 | 最新样本的 `name`、`stamp` 和 `value`。没有样本时返回 HTTP 404，无法读取值时返回 HTTP 422。 |
| GET, HEAD | `/api/v1/twin/still.png` | 可选查询参数 `camera`、`workbench`、`task` 和 `scene`。 | 所选仿真孪生场景的 PNG 静态图像。 |
| POST | `/api/v1/view` | `view`（主相机名称）。 | 选定主相机后的状态。 |
| GET, HEAD | `/aux-video` | 可选查询参数 `stream`。 | WebSocket 分配消息，或已分配流的二进制帧。 |
| GET, HEAD | `/auxiliary-panel.mjs` | — | 控制台 JavaScript 模块。 |
| GET, HEAD | `/camera-panel.mjs` | — | 控制台 JavaScript 模块。 |
| GET, HEAD | `/concept/{filename}` | 该前缀下的文件名。 | 控制台图形和相关资源。 |
| GET, HEAD | `/concept/twin-camera_3.png` | — | 仿真孪生的主视图静态画面。此旧路径指向与孪生静态图像 API 相同的资源。 |
| GET, HEAD | `/console-modes.mjs` | — | 控制台 JavaScript 模块。 |
| GET, HEAD | `/glove-recording.mjs` | — | 控制台 JavaScript 模块。 |
| GET, HEAD | `/overlay/{filename}` | 该前缀下的文件名。 | 控制台样式、字体和显示模块。 |
| GET, HEAD | `/real-camera.mjs` | — | 控制台 JavaScript 模块。 |
| GET, HEAD | `/session-controls.mjs` | — | 控制台 JavaScript 模块。 |
| GET, HEAD | `/task-cells.mjs` | — | 控制台 JavaScript 模块。 |
| GET, HEAD | `/tasks/{task_id}/web/{file}` | 路径参数 `task_id` 和 `file`。 | 相对于已注册任务的 Web 目录的文件。 |
| GET, HEAD | `/teleop-table.mjs` | — | 控制台 JavaScript 模块。 |
| GET, HEAD | `/tools/{filename}` | 该前缀下的文件名。 | 共享 Web 工具模块。 |
| GET, HEAD | `/twin-panel.mjs` | — | 控制台 JavaScript 模块。 |
| GET, HEAD | `/video` | — | 仿真主视图的 WebSocket 视频流。 |
| GET, HEAD | `/web/{filename}` | 该前缀下的文件名。 | 渲染器的 Web 资源。 |
