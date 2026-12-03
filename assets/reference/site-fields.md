| Field | Type or values | Required | Constraints | Description |
| --- | --- | --- | --- | --- |
| `workspace` | string | — |  | Workspace path. An empty value selects the existing layout fallback. |
| `conda_executable` | string | — |  | Conda executable exported to station launchers. |
| `simulation` | object | — |  | simulation settings. |
| `simulation.python` | string | — |  | Simulation interpreter path. Empty selects the workspace interpreter. |
| `simulation.resources` | string | — |  | Optional resource root for task assets. Leave empty to use the workspace. |
| `physics` | object | — |  | Native collection physics settings. |
| `physics.cpu_workers` | integer | — | minimum `0` | PhysX CPU dispatcher workers. Zero runs physics tasks on the calling thread. |
| `compute` | object | — |  | compute settings. |
| `compute.ssh_profile` | string | — |  | Remote compute SSH profile exported by the shell resolver. |
| `compute.remote_code` | string | — |  | Remote checkout path exported by the shell resolver. |
| `compute.python` | string | — | deprecated | Legacy compatibility field. |
| `compute.cuda_visible_devices` | string | — |  | CUDA device mask applied when no process mask is already set. |
| `compute.render_device` | string | — |  | Renderer device selector exported to child processes. |
| `station` | object | — |  | station settings. |
| `station.ssh_profile` | string | — | deprecated | Legacy compatibility field. |
| `station.home` | string | — | deprecated | Legacy compatibility field. |
| `station.workspace` | string | — | deprecated | Legacy compatibility field. |
| `station.data_root` | string | — |  | Station data root. Empty selects the existing layout fallback. |
| `station.camera_root` | string | — | deprecated | Legacy compatibility field. |
| `station.estop_script` | string | — |  | Station emergency-stop script path shown by the console. |
| `station.ros_setup` | string | — |  | System Humble setup for native drivers and the legacy Python runtime. |
| `station.python` | string | — |  | ROS camera and recording interpreter. |
| `station.conda_setup` | string | — |  | Conda shell hook used for the station Python runtime. |
| `station.conda_prefix` | string | — |  | Opt-in Conda prefix for station Python processes. Empty uses the legacy runtime. |
| `station.ros_overlay` | string | — |  | Colcon install space built for the Conda Python and RoboStack Humble. |
| `station.input_source` | string | — |  | Input source checkout used to build the independent mirror. |
| `station.input_mirror` | string | — |  | Independent ROS input mirror path. |
| `station.can_roles` | object | — |  | station.can roles settings. |
| `station.can_roles.linkerta` | object | — |  | station.can roles.linkerta settings. |
| `station.can_roles.linkerta.usb_path` | string | — |  | USB topology suffix used to resolve the LinkerTa CAN interface. |
| `station.can_roles.linkerta.interface` | string | — |  | Explicit LinkerTa CAN interface override. Empty uses the USB path. |
| `station.can_roles.<key>` | object | — |  | station.can roles.linkerta settings. |
| `station.can_roles.<key>.usb_path` | string | — |  | USB topology suffix used to resolve the LinkerTa CAN interface. |
| `station.can_roles.<key>.interface` | string | — |  | Explicit LinkerTa CAN interface override. Empty uses the USB path. |
| `station.input_log_root` | string | — |  | Input process log root. |
| `station.retarget_python` | string | — |  | Interpreter for the input retarget process. |
| `station.left_arm_ip` | string | — | deprecated | Legacy compatibility field. |
| `station.right_arm_ip` | string | — | deprecated | Legacy compatibility field. |
| `station.left_local_ip` | string | — | deprecated | Legacy compatibility field. |
| `station.right_local_ip` | string | — | deprecated | Legacy compatibility field. |
| `station.left_can` | string | — | deprecated | Legacy compatibility field. |
| `station.right_can` | string | — | deprecated | Legacy compatibility field. |
| `station.hand_joint` | string | — | deprecated | Legacy compatibility field. |
| `camera` | object | — |  | camera settings. |
| `camera.usb_ports` | object | — |  | Host USB ports define camera roles. Replacing a camera on the same port needs no configuration change. |
| `camera.usb_ports.camera_1` | string | — | pattern `"^$\|^[1-9][0-9]*-[1-9][0-9]*(\\.[1-9][0-9]*)*$"` | Host USB port path. Use the USB device component shown under /sys/bus/usb/devices. |
| `camera.usb_ports.camera_2` | string | — | pattern `"^$\|^[1-9][0-9]*-[1-9][0-9]*(\\.[1-9][0-9]*)*$"` | Host USB port path. Use the USB device component shown under /sys/bus/usb/devices. |
| `camera.usb_ports.camera_3` | string | — | pattern `"^$\|^[1-9][0-9]*-[1-9][0-9]*(\\.[1-9][0-9]*)*$"` | Host USB port path. Use the USB device component shown under /sys/bus/usb/devices. |
| `camera.usb_ports.<key>` | string | — | pattern `"^$\|^[1-9][0-9]*-[1-9][0-9]*(\\.[1-9][0-9]*)*$"` | Host USB port path. Use the USB device component shown under /sys/bus/usb/devices. |
| `camera.width` | integer | — | deprecated | Legacy compatibility field. |
| `camera.height` | integer | — | deprecated | Legacy compatibility field. |
| `camera.port` | integer | — | deprecated | Legacy compatibility field. |
| `camera.tunnel_port` | integer | — | deprecated | Legacy compatibility field. |
| `camera.remote_port` | integer | — | deprecated | Legacy compatibility field. |
| `camera.ros_domain_id` | integer | — |  | ROS domain for camera processes. |
| `camera.ego_web_script` | string | — |  | Existing RGB-D web recording tool path. |
| `udp` | object | — |  | udp settings. |
| `udp.bind_host` | string | — |  | Collection UDP receive bind address. |
| `udp.peer_host` | string | — |  | UDP forwarding destination address. |
| `udp.source_host` | string | — | deprecated | Legacy compatibility field. |
| `udp.port` | integer | — |  | Collection and forwarding UDP port. |
| `udp.allow_sources` | array of string | — |  | Allowed UDP source addresses. Empty leaves the existing source filter unset. |
| `operator` | object | — |  | operator settings. |
| `operator.aux_min_fps` | integer | — | minimum `0`, maximum `60` | Minimum live update rate for each subscribed simulated auxiliary view, capped at its declared fps. Positive values can delay the next main frame. |
| `operator.main_view_renderer` | object | — |  | Renderer for the simulated main operator stream. Sampling, denoising and depth apply to RT. |
| `operator.main_view_renderer.renderer` | `"raster"`, `"rt"` | — |  |  |
| `operator.main_view_renderer.samples_per_pixel` | integer | — | minimum `1` |  |
| `operator.main_view_renderer.denoiser` | `"none"`, `"oidn"`, `"optix"` | — |  |  |
| `operator.main_view_renderer.path_depth` | integer | — | minimum `1` |  |
| `operator.bind_host` | string | — |  | Operator HTTP server bind address. |
| `operator.port` | integer | — |  | Operator HTTP server port. |
| `operator.browser_url` | string | — | deprecated | Legacy compatibility field. |
| `operator.debug_url` | string | — | deprecated | Legacy compatibility field. |
| `network` | object | — |  | network settings. |
| `network.proxy_url` | string | — | deprecated | Legacy compatibility field. |
| `snapshots` | object | — |  | snapshots settings. |
| `snapshots.delay_s` | number | — |  | Default snapshot countdown in seconds. |
| `snapshots.width` | integer | — |  | Snapshot image width in pixels. |
| `snapshots.height` | integer | — |  | Snapshot image height in pixels. |
| `snapshots.max_bytes` | integer | — |  | Maximum snapshot response size in bytes. |
| `collection` | object | — |  | collection settings. |
| `collection.motion_profile` | string | — |  | Collection joint motion profile selector. |
| `collection.backend` | string | — |  | Default backend offered by the collection console. |
| `collection.source` | string | — |  | Default input source offered by the collection console. |
| `collection.scene_variant` | string | — | deprecated | Legacy compatibility field. |
| `collection.duration` | number or null | — |  | Default session duration in seconds. Null leaves duration unset. |
| `collection.rate_hz` | integer | — |  | Default collection command rate in hertz. |
| `collection.loop_replay` | boolean | — |  | Whether replay repeats by default. |
| `collection.replay` | string | — |  | Default replay recording path. |
| `collection.replay_files` | array of any | — |  | Replay entries offered by the collection console. |
| `collection.ros_topic_prefix` | string | — |  | ROS subscription topic prefix. |
| `collection.output_root` | string | — | deprecated | Legacy compatibility field. |
| `collection.export_python` | string | — |  | Export interpreter. Empty selects the workspace data-tools interpreter. |
| `collection.workbench` | string | — |  | Default workbench profile identifier. |
| `collection.task` | string | — |  | Default task profile identifier. |
| `collection.idle_timeout_s` | number | — |  | Idle session timeout in seconds. |
| `collection.resource_root` | string or null | — |  | Optional explicit task resource root. Null uses the existing resource resolution. |
| `collection.arm_startup` | string | — |  | Simulation arm startup clamp selector. |
| `collection.glove_prompt_language` | `"en"`, `"zh"` | — |  | Display language of the glove-recording protocol prompts. |
| `deploy` | object | — |  | deploy settings. |
| `deploy.ssh_profile` | string | — | deprecated | Legacy compatibility field. |
| `deploy.remote_dir` | string | — | deprecated | Legacy compatibility field. |
| `deploy.repository` | string | — | deprecated | Legacy compatibility field. |
| `workbenches` | object | — |  |  |
| `workbenches.extra_root` | string | — |  | Local directory of workbench preset declarations. |
| `real_robot` | object | — |  | real robot settings. |
| `real_robot.observations` | object | — |  |  |
| `real_robot.observations.<key>` | object | — |  |  |
| `real_robot.observations.<key>.device` | string | yes | minimum length `1` |  |
| `real_robot.task_objects` | object | — |  | Pose records or JSON file paths, keyed by task and object. Validated at measured scene composition. |
| `real_robot.task_objects.<key>` | object | — |  |  |
| `real_robot.task_objects.<key>.<key>` | any | — |  |  |
| `real_robot.rollouts` | object | — |  |  |
| `real_robot.rollouts.settle_margin_ms` | integer | — | minimum `200` |  |
| `real_robot.rollouts.deadband_ambiguity_band_deg` | number | — | greater than `0` |  |
| `real_robot.rollouts.start_tolerance_deg` | number | — | maximum `0.03`, greater than `0` |  |
| `real_robot.workbench` | string | — |  | Physical workbench id for real mode and its presets. |
| `real_robot.twin_stills_dir` | string | — |  | Runtime directory for measured twin previews. |
| `real_robot.arm_observer` | string | — |  | Optional station one-shot measured pose observer. |
| `real_robot.watchdog_run_dir` | string | — |  | Station runtime directory for watchdog sockets and logs. |
| `real_robot.left_local_ip` | string | — |  | Left-side override for the common local interface address. |
| `real_robot.right_local_ip` | string | — |  | Right-side override for the common local interface address. |
| `real_robot.arm_writer` | string | — |  | Native dexstation-arm-writer executable path for the real backend. |
| `real_robot.arm_writer_config` | string | — |  | Optional native arm-writer JSON configuration path. |
| `real_robot.stage` | `"shadow"`, `"active"` | — |  | Real backend rollout stage. Omission uses shadow. Active requires separate owner authorization. |
| `real_robot.left_arm_ip` | string | — |  | Left arm controller address. |
| `real_robot.right_arm_ip` | string | — |  | Right arm controller address. |
| `real_robot.local_ip` | string | — |  | Local interface address used by the arm state reader. |
| `real_robot.arm_reader` | string | — |  | Native arm state reader executable path. |
| `real_robot.arm_rate_hz` | number | — |  | Arm state reader publication rate in hertz. |
| `real_robot.hand_rate_hz` | number | — |  | Hand state reader publication rate in hertz. |
| `web` | object | — |  |  |
| `web.pane_weights` | object | — |  | Grid pane weight overrides by known pane ID. Unknown IDs fail startup. |
| `web.pane_weights.<key>` | integer | — |  |  |
| `services` | object | — |  |  |
| `services.bootstrap` | string | — |  | Optional explicit module:callable service composition. No plugin discovery group. |
| `data_root` | string | — |  | Generic collection data root. Environment overrides take precedence. |
| `input_example` | object | — |  |  |
| `input_example.log_root` | string | — |  |  |
| `input_example.python` | string | — |  |  |
| `input_example.ros_setup` | string | — |  |  |
| `input_example.ros_environment` | string | — |  |  |
| `input_example.ros_domain_id` | integer | — | minimum `0`, maximum `232` |  |
