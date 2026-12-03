| 字段 | 类型或取值 | 必填 | 约束 | 说明 |
| --- | --- | --- | --- | --- |
| `workspace` | 字符串 | — |  | 工作区路径。留空时使用现有目录布局。 |
| `conda_executable` | 字符串 | — |  | 导出给工作站启动程序的 Conda 可执行文件。 |
| `simulation` | 对象 | — |  | 仿真设置。 |
| `simulation.python` | 字符串 | — |  | 仿真解释器路径。留空时使用工作区的解释器。 |
| `simulation.resources` | 字符串 | — |  | 任务资源根目录，可省略。留空时使用工作区。 |
| `physics` | 对象 | — |  | 原生采集物理引擎的设置。 |
| `physics.cpu_workers` | 整数 | — | 最小值 `0` | PhysX CPU 调度线程数。设为 0 时，物理任务在调用线程上运行。 |
| `compute` | 对象 | — |  | 计算设置。 |
| `compute.ssh_profile` | 字符串 | — |  | 由 Shell 配置解析器导出的远程计算 SSH 配置。 |
| `compute.remote_code` | 字符串 | — |  | 由 Shell 配置解析器导出的远程源码目录。 |
| `compute.python` | 字符串 | — | 已弃用 | 兼容旧版本的字段。 |
| `compute.cuda_visible_devices` | 字符串 | — |  | 进程没有设置 CUDA 设备掩码时，应用此掩码。 |
| `compute.render_device` | 字符串 | — |  | 导出给子进程的渲染设备选择器。 |
| `station` | 对象 | — |  | 工作站设置。 |
| `station.ssh_profile` | 字符串 | — | 已弃用 | 兼容旧版本的字段。 |
| `station.home` | 字符串 | — | 已弃用 | 兼容旧版本的字段。 |
| `station.workspace` | 字符串 | — | 已弃用 | 兼容旧版本的字段。 |
| `station.data_root` | 字符串 | — |  | 工作站数据根目录。留空时使用现有目录布局。 |
| `station.camera_root` | 字符串 | — | 已弃用 | 兼容旧版本的字段。 |
| `station.estop_script` | 字符串 | — |  | 控制台显示的工作站急停脚本路径。 |
| `station.ros_setup` | 字符串 | — |  | 供原生驱动和旧版 Python 运行时使用的系统 Humble 环境脚本。 |
| `station.python` | 字符串 | — |  | 用于 ROS 相机和录制的 Python 解释器。 |
| `station.conda_setup` | 字符串 | — |  | 工作站 Python 运行时使用的 Conda Shell 钩子。 |
| `station.conda_prefix` | 字符串 | — |  | 为工作站 Python 进程指定的 Conda 前缀。留空时使用旧版运行时。 |
| `station.ros_overlay` | 字符串 | — |  | 为 Conda Python 和 RoboStack Humble 构建的 colcon 安装目录。 |
| `station.input_source` | 字符串 | — |  | 用于构建独立镜像的输入源源码目录。 |
| `station.input_mirror` | 字符串 | — |  | 独立 ROS 输入镜像的路径。 |
| `station.can_roles` | 对象 | — |  | 工作站 CAN 角色设置。 |
| `station.can_roles.linkerta` | 对象 | — |  | LinkerTa CAN 角色设置。 |
| `station.can_roles.linkerta.usb_path` | 字符串 | — |  | 用于找到 LinkerTa CAN 接口的 USB 拓扑后缀。 |
| `station.can_roles.linkerta.interface` | 字符串 | — |  | 显式覆盖 LinkerTa CAN 接口。留空时使用 USB 路径。 |
| `station.can_roles.<key>` | 对象 | — |  | LinkerTa CAN 角色设置。 |
| `station.can_roles.<key>.usb_path` | 字符串 | — |  | 用于找到 LinkerTa CAN 接口的 USB 拓扑后缀。 |
| `station.can_roles.<key>.interface` | 字符串 | — |  | 显式覆盖 LinkerTa CAN 接口。留空时使用 USB 路径。 |
| `station.input_log_root` | 字符串 | — |  | 输入进程的日志根目录。 |
| `station.retarget_python` | 字符串 | — |  | 输入重定向进程使用的解释器。 |
| `station.left_arm_ip` | 字符串 | — | 已弃用 | 兼容旧版本的字段。 |
| `station.right_arm_ip` | 字符串 | — | 已弃用 | 兼容旧版本的字段。 |
| `station.left_local_ip` | 字符串 | — | 已弃用 | 兼容旧版本的字段。 |
| `station.right_local_ip` | 字符串 | — | 已弃用 | 兼容旧版本的字段。 |
| `station.left_can` | 字符串 | — | 已弃用 | 兼容旧版本的字段。 |
| `station.right_can` | 字符串 | — | 已弃用 | 兼容旧版本的字段。 |
| `station.hand_joint` | 字符串 | — | 已弃用 | 兼容旧版本的字段。 |
| `camera` | 对象 | — |  | 相机设置。 |
| `camera.usb_ports` | 对象 | — |  | 用主机 USB 端口指定相机角色。在同一端口更换相机时沿用原配置。 |
| `camera.usb_ports.camera_1` | 字符串 | — | 匹配模式 `"^$\|^[1-9][0-9]*-[1-9][0-9]*(\\.[1-9][0-9]*)*$"` | 主机 USB 端口路径。使用 /sys/bus/usb/devices 下显示的 USB 设备路径段。 |
| `camera.usb_ports.camera_2` | 字符串 | — | 匹配模式 `"^$\|^[1-9][0-9]*-[1-9][0-9]*(\\.[1-9][0-9]*)*$"` | 主机 USB 端口路径。使用 /sys/bus/usb/devices 下显示的 USB 设备路径段。 |
| `camera.usb_ports.camera_3` | 字符串 | — | 匹配模式 `"^$\|^[1-9][0-9]*-[1-9][0-9]*(\\.[1-9][0-9]*)*$"` | 主机 USB 端口路径。使用 /sys/bus/usb/devices 下显示的 USB 设备路径段。 |
| `camera.usb_ports.<key>` | 字符串 | — | 匹配模式 `"^$\|^[1-9][0-9]*-[1-9][0-9]*(\\.[1-9][0-9]*)*$"` | 主机 USB 端口路径。使用 /sys/bus/usb/devices 下显示的 USB 设备路径段。 |
| `camera.width` | 整数 | — | 已弃用 | 兼容旧版本的字段。 |
| `camera.height` | 整数 | — | 已弃用 | 兼容旧版本的字段。 |
| `camera.port` | 整数 | — | 已弃用 | 兼容旧版本的字段。 |
| `camera.tunnel_port` | 整数 | — | 已弃用 | 兼容旧版本的字段。 |
| `camera.remote_port` | 整数 | — | 已弃用 | 兼容旧版本的字段。 |
| `camera.ros_domain_id` | 整数 | — |  | 相机进程使用的 ROS 域。 |
| `camera.ego_web_script` | 字符串 | — |  | 现有 RGB-D Web 录制工具的路径。 |
| `udp` | 对象 | — |  | UDP 设置。 |
| `udp.bind_host` | 字符串 | — |  | 采集 UDP 接收的绑定地址。 |
| `udp.peer_host` | 字符串 | — |  | UDP 转发的目标地址。 |
| `udp.source_host` | 字符串 | — | 已弃用 | 兼容旧版本的字段。 |
| `udp.port` | 整数 | — |  | 用于采集和转发的 UDP 端口。 |
| `udp.allow_sources` | 字符串数组 | — |  | 允许的 UDP 来源地址。留空时沿用未设置来源过滤的行为。 |
| `operator` | 对象 | — |  | 操作台设置。 |
| `operator.aux_min_fps` | 整数 | — | 最小值 `0`, 最大值 `60` | 每个已订阅的仿真辅助视图的实时更新频率下限，上限为该视图声明的帧率。设为正值时，下一帧主视图可能延后。 |
| `operator.main_view_renderer` | 对象 | — |  | 仿真操作台主视频流的渲染器。采样、降噪和深度设置适用于 RT。 |
| `operator.main_view_renderer.renderer` | `"raster"`, `"rt"` | — |  |  |
| `operator.main_view_renderer.samples_per_pixel` | 整数 | — | 最小值 `1` |  |
| `operator.main_view_renderer.denoiser` | `"none"`, `"oidn"`, `"optix"` | — |  |  |
| `operator.main_view_renderer.path_depth` | 整数 | — | 最小值 `1` |  |
| `operator.bind_host` | 字符串 | — |  | 操作台 HTTP 服务的绑定地址。 |
| `operator.port` | 整数 | — |  | 操作台 HTTP 服务端口。 |
| `operator.browser_url` | 字符串 | — | 已弃用 | 兼容旧版本的字段。 |
| `operator.debug_url` | 字符串 | — | 已弃用 | 兼容旧版本的字段。 |
| `network` | 对象 | — |  | 网络设置。 |
| `network.proxy_url` | 字符串 | — | 已弃用 | 兼容旧版本的字段。 |
| `snapshots` | 对象 | — |  | 快照设置。 |
| `snapshots.delay_s` | 数值 | — |  | 默认快照倒计时，单位为秒。 |
| `snapshots.width` | 整数 | — |  | 快照宽度，单位为像素。 |
| `snapshots.height` | 整数 | — |  | 快照高度，单位为像素。 |
| `snapshots.max_bytes` | 整数 | — |  | 快照响应的最大字节数。 |
| `collection` | 对象 | — |  | 采集设置。 |
| `collection.motion_profile` | 字符串 | — |  | 选择采集时使用的关节运动配置。 |
| `collection.backend` | 字符串 | — |  | 采集控制台提供的默认后端。 |
| `collection.source` | 字符串 | — |  | 采集控制台提供的默认输入源。 |
| `collection.scene_variant` | 字符串 | — | 已弃用 | 兼容旧版本的字段。 |
| `collection.duration` | 数值 或 null | — |  | 默认会话时长，单位为秒。设为 null 时不指定时长。 |
| `collection.rate_hz` | 整数 | — |  | 默认采集指令频率，单位为赫兹。 |
| `collection.loop_replay` | 布尔值 | — |  | 默认是否循环回放。 |
| `collection.replay` | 字符串 | — |  | 默认回放录制文件的路径。 |
| `collection.replay_files` | 任意类型数组 | — |  | 采集控制台列出的回放条目。 |
| `collection.ros_topic_prefix` | 字符串 | — |  | ROS 订阅话题的前缀。 |
| `collection.output_root` | 字符串 | — | 已弃用 | 兼容旧版本的字段。 |
| `collection.export_python` | 字符串 | — |  | 导出时使用的解释器。留空时使用工作区中数据工具的解释器。 |
| `collection.workbench` | 字符串 | — |  | 默认工作台配置的标识。 |
| `collection.task` | 字符串 | — |  | 默认任务配置的标识。 |
| `collection.idle_timeout_s` | 数值 | — |  | 会话空闲超时，单位为秒。 |
| `collection.resource_root` | 字符串 或 null | — |  | 可显式指定的任务资源根目录。设为 null 时沿用现有资源解析规则。 |
| `collection.arm_startup` | 字符串 | — |  | 选择仿真中手臂启动时的限制方式。 |
| `collection.glove_prompt_language` | `"en"`, `"zh"` | — |  | 手套录制流程中提示语的显示语言。 |
| `deploy` | 对象 | — |  | 部署设置。 |
| `deploy.ssh_profile` | 字符串 | — | 已弃用 | 兼容旧版本的字段。 |
| `deploy.remote_dir` | 字符串 | — | 已弃用 | 兼容旧版本的字段。 |
| `deploy.repository` | 字符串 | — | 已弃用 | 兼容旧版本的字段。 |
| `workbenches` | 对象 | — |  |  |
| `workbenches.extra_root` | 字符串 | — |  | 工作台预设声明所在的本地目录。 |
| `real_robot` | 对象 | — |  | 实机设置。 |
| `real_robot.observations` | 对象 | — |  |  |
| `real_robot.observations.<key>` | 对象 | — |  |  |
| `real_robot.observations.<key>.device` | 字符串 | 是 | 最小长度 `1` |  |
| `real_robot.task_objects` | 对象 | — |  | 以任务和物体为键指定的位姿记录或 JSON 文件路径。在组合实测场景时校验。 |
| `real_robot.task_objects.<key>` | 对象 | — |  |  |
| `real_robot.task_objects.<key>.<key>` | 任意类型 | — |  |  |
| `real_robot.rollouts` | 对象 | — |  |  |
| `real_robot.rollouts.settle_margin_ms` | 整数 | — | 最小值 `200` |  |
| `real_robot.rollouts.deadband_ambiguity_band_deg` | 数值 | — | 大于 `0` |  |
| `real_robot.rollouts.start_tolerance_deg` | 数值 | — | 最大值 `0.03`, 大于 `0` |  |
| `real_robot.workbench` | 字符串 | — |  | 实机模式及其预设使用的实体工作台 ID。 |
| `real_robot.twin_stills_dir` | 字符串 | — |  | 实测孪生预览的运行时目录。 |
| `real_robot.arm_observer` | 字符串 | — |  | 可选的工作站单次位姿测量程序。 |
| `real_robot.watchdog_run_dir` | 字符串 | — |  | 工作站运行时目录，用于保存 watchdog 套接字和日志。 |
| `real_robot.left_local_ip` | 字符串 | — |  | 覆盖左侧使用的公共本地接口地址。 |
| `real_robot.right_local_ip` | 字符串 | — |  | 覆盖右侧使用的公共本地接口地址。 |
| `real_robot.arm_writer` | 字符串 | — |  | 实机后端使用的原生 dexstation-arm-writer 可执行文件路径。 |
| `real_robot.arm_writer_config` | 字符串 | — |  | 原生手臂写入程序的可选 JSON 配置路径。 |
| `real_robot.stage` | `"shadow"`, `"active"` | — |  | 实机后端的运动序列执行阶段。省略时使用 shadow，启用 active 需另行获得所有者授权。 |
| `real_robot.left_arm_ip` | 字符串 | — |  | 左臂控制器地址。 |
| `real_robot.right_arm_ip` | 字符串 | — |  | 右臂控制器地址。 |
| `real_robot.local_ip` | 字符串 | — |  | 手臂状态读取程序使用的本地接口地址。 |
| `real_robot.arm_reader` | 字符串 | — |  | 原生手臂状态读取程序的可执行文件路径。 |
| `real_robot.arm_rate_hz` | 数值 | — |  | 手臂状态读取程序的发布频率，单位为赫兹。 |
| `real_robot.hand_rate_hz` | 数值 | — |  | 机械手状态读取程序的发布频率，单位为赫兹。 |
| `web` | 对象 | — |  |  |
| `web.pane_weights` | 对象 | — |  | 按已知窗格 ID 覆盖网格中的窗格权重。出现未知 ID 时，启动会失败。 |
| `web.pane_weights.<key>` | 整数 | — |  |  |
| `services` | 对象 | — |  |  |
| `services.bootstrap` | 字符串 | — |  | 用 module:callable 显式指定服务组装入口，可省略。服务组装入口独立于插件发现分组。 |
| `data_root` | 字符串 | — |  | 通用采集数据根目录。环境变量优先。 |
| `input_example` | 对象 | — |  |  |
| `input_example.log_root` | 字符串 | — |  |  |
| `input_example.python` | 字符串 | — |  |  |
| `input_example.ros_setup` | 字符串 | — |  |  |
| `input_example.ros_environment` | 字符串 | — |  |  |
| `input_example.ros_domain_id` | 整数 | — | 最小值 `0`, 最大值 `232` |  |
