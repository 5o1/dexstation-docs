| 字段 | 类型或取值 | 必填 | 约束 | 说明 |
| --- | --- | --- | --- | --- |
| `schema` | `"dexhand-workbench-v1"` | 是 |  |  |
| `manifest` | 对象 | 是 |  |  |
| `manifest.schema_version` | `1` | 是 |  |  |
| `manifest.name` | 字符串 | 是 | 匹配模式 `"^[a-z][a-z0-9_]*$"` |  |
| `manifest.revision` | 字符串 | 是 | 最小长度 `1` |  |
| `manifest.composer_version` | 字符串 | 是 | 最小长度 `1` |  |
| `manifest.upstream` | 对象 | 是 |  |  |
| `manifest.upstream.repository` | 字符串 | 是 | 最小长度 `1` |  |
| `manifest.upstream.revision` | 字符串 | 是 | 匹配模式 `"^[0-9a-f]{40}$"` |  |
| `manifest.upstream.workstation` | 字符串 | 是 | 最小长度 `1` |  |
| `manifest.components` | 对象 | 是 |  |  |
| `manifest.components.<key>` | 对象 | — |  |  |
| `manifest.components.<key>.name` | 字符串 | 是 | 最小长度 `1` |  |
| `manifest.components.<key>.variant` | 字符串 | 是 | 最小长度 `1` |  |
| `manifest.components.<key>.sha256` | 字符串 | 是 | 匹配模式 `"^[0-9a-f]{64}$"` |  |
| `manifest.sha256` | 字符串 | 是 | 匹配模式 `"^[0-9a-f]{64}$"` |  |
| `world_frame` | 字符串 | 是 | 最小长度 `1` |  |
| `geometry` | 对象 | 是 |  |  |
| `geometry.generated_by` | 字符串 | 是 | 最小长度 `1` |  |
| `geometry.table` | 对象 | 是 |  |  |
| `geometry.table.pose` | 数值数组 | 是 | 最少元素数 `7`, 最多元素数 `7` |  |
| `geometry.table.half_extents` | 数值数组 | 是 | 最少元素数 `3`, 最多元素数 `3` |  |
| `geometry.fixtures` | 对象数组 | 是 |  |  |
| `geometry.fixtures[].name` | 字符串 | 是 | 最小长度 `1` |  |
| `geometry.fixtures[].type` | 字符串 | 是 | 最小长度 `1` |  |
| `geometry.fixtures[].pose` | 数值数组 | 是 | 最少元素数 `7`, 最多元素数 `7` |  |
| `geometry.fixtures[].collision` | 布尔值 | 是 |  |  |
| `geometry.fixtures[].half_extents` | 数值数组 | — | 最少元素数 `3`, 最多元素数 `3` |  |
| `geometry.fixtures[].mesh` | 字符串 | — | 最小长度 `1` |  |
| `geometry.fixtures[].status` | 字符串 | — | 最小长度 `1` |  |
| `geometry.fixtures[].source` | 字符串 | — | 最小长度 `1` |  |
| `frames` | 对象 | 是 |  |  |
| `frames.<key>` | 对象 | — |  |  |
| `frames.<key>.parent` | 字符串 | 是 | 最小长度 `1` |  |
| `frames.<key>.pose` | 数值数组 | 是 | 最少元素数 `7`, 最多元素数 `7` |  |
| `robots` | 对象 | 是 |  |  |
| `robots.sides` | 数组（元素为 `"left"`, `"right"`） | 是 | 最少元素数 `1`, 最多元素数 `2`, 元素不得重复 |  |
| `robots.left_arm` | 对象 | — |  |  |
| `robots.left_arm.model` | 字符串 | 是 | 最小长度 `1` |  |
| `robots.left_arm.urdf` | 字符串 | 是 | 最小长度 `1` |  |
| `robots.left_arm.base_link` | 字符串 | 是 | 最小长度 `1` |  |
| `robots.left_arm.tip_link` | 字符串 | 是 | 最小长度 `1` |  |
| `robots.left_arm.joint_names` | 字符串数组 | 是 | 最少元素数 `7`, 最多元素数 `7` |  |
| `robots.left_arm.base_position` | 数值数组 | 是 | 最少元素数 `3`, 最多元素数 `3` |  |
| `robots.left_arm.base_orientation` | 字符串 | 是 | 最小长度 `1` |  |
| `robots.right_arm` | 对象 | — |  |  |
| `robots.right_arm.model` | 字符串 | 是 | 最小长度 `1` |  |
| `robots.right_arm.urdf` | 字符串 | 是 | 最小长度 `1` |  |
| `robots.right_arm.base_link` | 字符串 | 是 | 最小长度 `1` |  |
| `robots.right_arm.tip_link` | 字符串 | 是 | 最小长度 `1` |  |
| `robots.right_arm.joint_names` | 字符串数组 | 是 | 最少元素数 `7`, 最多元素数 `7` |  |
| `robots.right_arm.base_position` | 数值数组 | 是 | 最少元素数 `3`, 最多元素数 `3` |  |
| `robots.right_arm.base_orientation` | 字符串 | 是 | 最小长度 `1` |  |
| `robots.left_hand` | 对象 | — |  |  |
| `robots.left_hand.model` | 字符串 | 是 | 最小长度 `1` |  |
| `robots.left_hand.geometry` | 字符串 | 是 | 最小长度 `1` |  |
| `robots.left_hand.urdf` | 字符串 | 是 | 最小长度 `1` |  |
| `robots.left_hand.root_link` | 字符串 | 是 | 最小长度 `1` |  |
| `robots.left_hand.mount` | 数值数组 | 是 | 最少元素数 `7`, 最多元素数 `7` |  |
| `robots.left_hand.mount_status` | 字符串 | 是 | 最小长度 `1` |  |
| `robots.right_hand` | 对象 | — |  |  |
| `robots.right_hand.model` | 字符串 | 是 | 最小长度 `1` |  |
| `robots.right_hand.geometry` | 字符串 | 是 | 最小长度 `1` |  |
| `robots.right_hand.urdf` | 字符串 | 是 | 最小长度 `1` |  |
| `robots.right_hand.root_link` | 字符串 | 是 | 最小长度 `1` |  |
| `robots.right_hand.mount` | 数值数组 | 是 | 最少元素数 `7`, 最多元素数 `7` |  |
| `robots.right_hand.mount_status` | 字符串 | 是 | 最小长度 `1` |  |
| `robots.home` | 对象 | 是 |  |  |
| `robots.home.intent` | 字符串 | 是 | 最小长度 `1` |  |
| `robots.home.q_at_teleop_reference_mount` | 对象 | 是 |  |  |
| `robots.home.q_at_teleop_reference_mount.left` | 数值数组 | — | 最少元素数 `7`, 最多元素数 `7` |  |
| `robots.home.q_at_teleop_reference_mount.right` | 数值数组 | — | 最少元素数 `7`, 最多元素数 `7` |  |
| `robots.hand_model` | 字符串 | — | 最小长度 `1` |  |
| `robots.joint_sections_sha256` | 字符串 | — | 匹配模式 `"^[0-9a-f]{64}$"` |  |
| `robots.hand_mapping` | 字符串 | 是 | 最小长度 `1` |  |
| `robots.motion_model` | 字符串 | 是 | 最小长度 `1` |  |
| `cameras` | 数组（元素为 `camera`） | 是 |  |  |
| `devices` | 对象数组 | — |  |  |
| `devices[].name` | 字符串 | 是 |  |  |
| `calibration` | 对象 | 是 |  |  |
| `calibration.teleop` | 字符串 | 是 | 最小长度 `1` |  |
| `calibration.real_robot` | 字符串 | 是 | 最小长度 `1` |  |
| `limits` | 字符串 | 是 | 最小长度 `1` |  |
| `takeover` | 字符串 | 是 | 最小长度 `1` |  |
| `physics` | 对象 | 是 |  |  |
| `physics.sapien` | 对象 | 是 |  |  |
| `physics.sapien.scene` | 对象 | — |  |  |
| `physics.sapien.scene.enable_tgs` | 布尔值 | 是 |  |  |
| `physics.sapien.scene.enable_external_forces_every_iteration` | 布尔值 | 是 |  |  |
| `physics.sapien.scene_source` | 字符串 | — | 最小长度 `1` |  |
| `physics.sapien.timestep_s` | 数值 | 是 | 大于 `0` |  |
| `physics.mujoco` | 对象 | — |  |  |
| `physics.mujoco.timestep_s` | 数值 | 是 | 大于 `0` |  |
| `real_robot` | 对象 | 是 |  |  |
| `real_robot.arms` | 对象 | 是 |  |  |
| `real_robot.arms.left_ip_key` | 字符串 | — | 最小长度 `1` |  |
| `real_robot.arms.right_ip_key` | 字符串 | — | 最小长度 `1` |  |
| `real_robot.arms.local_ip_key` | 字符串 | — | 最小长度 `1` |  |
| `real_robot.arms.reader_key` | 字符串 | — | 最小长度 `1` |  |
| `real_robot.hands` | 对象 | 是 |  |  |
| `real_robot.hands.left` | 对象 | — |  |  |
| `real_robot.hands.left.can_key` | 字符串 | 是 | 最小长度 `1` |  |
| `real_robot.hands.left.can_id` | 字符串 | 是 | 最小长度 `1` |  |
| `real_robot.hands.right` | 对象 | — |  |  |
| `real_robot.hands.right.can_key` | 字符串 | 是 | 最小长度 `1` |  |
| `real_robot.hands.right.can_id` | 字符串 | 是 | 最小长度 `1` |  |
| `real_robot.impedance` | 对象 或 null | 是 |  | 可选的实机阻抗设置。设为 null 时不配置参数。 |
| `estop_script_key` | 字符串 | 是 | 最小长度 `1` |  |
| `appearance` | 字符串 | 是 | 最小长度 `1` |  |
| `mechanics` | 对象 | 是 |  |  |
| `mechanics.soft_limit_margin_deg` | 数值 | 是 | 最小值 `0` |  |
| `mechanics.hand_mass_kg` | 数值 | 是 | 大于 `0` |  |
| `mechanics.controller_soft_limits` | 对象 | 是 |  |  |
| `mechanics.controller_soft_limits.left` | 对象 | 是 |  |  |
| `mechanics.controller_soft_limits.left.lower_deg` | 数值数组 | 是 | 最少元素数 `7`, 最多元素数 `7` |  |
| `mechanics.controller_soft_limits.left.upper_deg` | 数值数组 | 是 | 最少元素数 `7`, 最多元素数 `7` |  |
| `mechanics.controller_soft_limits.right` | 对象 | 是 |  |  |
| `mechanics.controller_soft_limits.right.lower_deg` | 数值数组 | 是 | 最少元素数 `7`, 最多元素数 `7` |  |
| `mechanics.controller_soft_limits.right.upper_deg` | 数值数组 | 是 | 最少元素数 `7`, 最多元素数 `7` |  |
| `mechanics.drive` | 对象 | 是 |  |  |
| `mechanics.drive.stiffness_nm_per_rad` | 数值数组 | 是 | 最少元素数 `7`, 最多元素数 `7` |  |
| `mechanics.simulation` | 对象 | — |  |  |
| `mechanics.simulation.source` | 字符串 | 是 | 最小长度 `1` |  |
| `mechanics.simulation.modes` | 数组（元素为 `"simulation"`） | 是 | 最少元素数 `1` |  |
| `mechanics.simulation.backends` | 字符串数组 | 是 |  |  |
| `mechanics.simulation.frame_only_links` | 对象 | 是 |  |  |
| `mechanics.simulation.frame_only_links.<key>` | 字符串数组 | — |  |  |
| `mechanics.simulation.fixed_interfaces` | 对象数组 | 是 |  |  |
| `mechanics.simulation.fixed_interfaces[].id` | 字符串 | 是 | 最小长度 `1` |  |
| `mechanics.simulation.fixed_interfaces[].kind` | `"rigid_attachment"` | 是 |  |  |
| `mechanics.simulation.fixed_interfaces[].side` | `"left"`, `"right"` | 是 |  |  |
| `mechanics.simulation.fixed_interfaces[].link` | 字符串 | 是 | 最小长度 `1` |  |
| `mechanics.simulation.fixed_interfaces[].fixture` | 字符串 | 是 | 最小长度 `1` |  |
| `mechanics.simulation.fixed_interfaces[].source` | 字符串 | 是 | 最小长度 `1` |  |
| `mechanics.simulation.fixed_interfaces[].evidence` | 对象 | 是 |  |  |
| `mechanics.simulation.adapters` | 对象 | 是 |  |  |
| `mechanics.simulation.adapters.<key>` | 对象 | — |  |  |
| `mechanics.simulation.adapters.<key>.status` | `"unknown"` | 是 |  |  |
| `mechanics.simulation.adapters.<key>.source` | 字符串 | 是 | 最小长度 `1` |  |
| `mechanics.simulation.adapters.<key>.required_measurements` | 字符串数组 | 是 |  |  |
| `mechanics.simulation.material_regions` | 对象 | 是 |  |  |
| `mechanics.simulation.material_regions.<key>` | 对象数组 | — |  |  |
| `mechanics.simulation.material_regions.<key>[].links` | 字符串数组 | 是 |  |  |
| `mechanics.simulation.material_regions.<key>[].material` | 字符串 | 是 | 最小长度 `1` |  |
| `mechanics.simulation.material_regions.<key>[].source` | 字符串 | 是 | 最小长度 `1` |  |
| `mechanics.simulation.contact` | 对象 | 是 |  |  |
| `mechanics.simulation.contact.source` | 字符串 | 是 | 最小长度 `1` |  |
| `mechanics.simulation.contact.combine` | `"average"` | 是 |  |  |
| `mechanics.simulation.contact.pairs` | 对象数组 | 是 |  |  |
| `mechanics.simulation.contact.pairs[].materials` | 字符串数组 | 是 | 最少元素数 `2`, 最多元素数 `2` |  |
| `mechanics.simulation.contact.pairs[].static_friction` | 对象 | 是 |  |  |
| `mechanics.simulation.contact.pairs[].static_friction.value` | 数值 | 是 | 最小值 `0` |  |
| `mechanics.simulation.contact.pairs[].static_friction.range` | 数值数组 | 是 | 最少元素数 `2`, 最多元素数 `2` |  |
| `mechanics.simulation.contact.pairs[].static_friction.status` | `"estimate"` | 是 |  |  |
| `mechanics.simulation.contact.pairs[].static_friction.label` | `"estimate, literature-based"` | 是 |  |  |
| `mechanics.simulation.contact.pairs[].static_friction.source` | 字符串 | 是 | 最小长度 `1` |  |
| `mechanics.simulation.contact.pairs[].dynamic_friction` | 对象 | 是 |  |  |
| `mechanics.simulation.contact.pairs[].dynamic_friction.value` | 数值 | 是 | 最小值 `0` |  |
| `mechanics.simulation.contact.pairs[].dynamic_friction.range` | 数值数组 | 是 | 最少元素数 `2`, 最多元素数 `2` |  |
| `mechanics.simulation.contact.pairs[].dynamic_friction.status` | `"estimate"` | 是 |  |  |
| `mechanics.simulation.contact.pairs[].dynamic_friction.label` | `"estimate, literature-based"` | 是 |  |  |
| `mechanics.simulation.contact.pairs[].dynamic_friction.source` | 字符串 | 是 | 最小长度 `1` |  |
| `mechanics.simulation.contact.pairs[].restitution` | 对象 | 是 |  |  |
| `mechanics.simulation.contact.pairs[].restitution.value` | 数值 | 是 | 最小值 `0` |  |
| `mechanics.simulation.contact.pairs[].restitution.range` | 数值数组 | 是 | 最少元素数 `2`, 最多元素数 `2` |  |
| `mechanics.simulation.contact.pairs[].restitution.status` | `"estimate"` | 是 |  |  |
| `mechanics.simulation.contact.pairs[].restitution.label` | `"estimate, literature-based"` | 是 |  |  |
| `mechanics.simulation.contact.pairs[].restitution.source` | 字符串 | 是 | 最小长度 `1` |  |
| `mechanics.simulation.contact.encoding_note` | 字符串 | 是 | 最小长度 `1` |  |
| `mechanics.simulation.contact.asset_materials` | 对象 | 是 |  |  |
| `mechanics.simulation.contact.asset_materials.<key>` | 对象 | — |  |  |
| `mechanics.simulation.contact.asset_materials.<key>.asset_id` | 字符串 | 是 | 最小长度 `1` |  |
| `mechanics.simulation.contact.asset_materials.<key>.class_id` | 字符串 | 是 | 最小长度 `1` |  |
| `mechanics.simulation.contact.unapplied_estimates` | 对象数组 | — |  |  |
| `mechanics.simulation.contact.unapplied_estimates[].surface` | 字符串 | 是 |  |  |
| `mechanics.simulation.contact.unapplied_estimates[].status` | 字符串 | 是 |  |  |
| `mechanics.simulation.contact.unapplied_estimates[].applied` | `false` | 是 |  |  |
