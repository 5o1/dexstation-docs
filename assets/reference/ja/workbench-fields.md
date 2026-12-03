| フィールド | 型または値 | 必須 | 制約 | 説明 |
| --- | --- | --- | --- | --- |
| `schema` | `"dexhand-workbench-v1"` | はい |  |  |
| `manifest` | オブジェクト | はい |  |  |
| `manifest.schema_version` | `1` | はい |  |  |
| `manifest.name` | 文字列 | はい | パターン `"^[a-z][a-z0-9_]*$"` |  |
| `manifest.revision` | 文字列 | はい | 最小の長さ `1` |  |
| `manifest.composer_version` | 文字列 | はい | 最小の長さ `1` |  |
| `manifest.upstream` | オブジェクト | はい |  |  |
| `manifest.upstream.repository` | 文字列 | はい | 最小の長さ `1` |  |
| `manifest.upstream.revision` | 文字列 | はい | パターン `"^[0-9a-f]{40}$"` |  |
| `manifest.upstream.workstation` | 文字列 | はい | 最小の長さ `1` |  |
| `manifest.components` | オブジェクト | はい |  |  |
| `manifest.components.<key>` | オブジェクト | — |  |  |
| `manifest.components.<key>.name` | 文字列 | はい | 最小の長さ `1` |  |
| `manifest.components.<key>.variant` | 文字列 | はい | 最小の長さ `1` |  |
| `manifest.components.<key>.sha256` | 文字列 | はい | パターン `"^[0-9a-f]{64}$"` |  |
| `manifest.sha256` | 文字列 | はい | パターン `"^[0-9a-f]{64}$"` |  |
| `world_frame` | 文字列 | はい | 最小の長さ `1` |  |
| `geometry` | オブジェクト | はい |  |  |
| `geometry.generated_by` | 文字列 | はい | 最小の長さ `1` |  |
| `geometry.table` | オブジェクト | はい |  |  |
| `geometry.table.pose` | 数値の配列 | はい | 最小要素数 `7`, 最大要素数 `7` |  |
| `geometry.table.half_extents` | 数値の配列 | はい | 最小要素数 `3`, 最大要素数 `3` |  |
| `geometry.fixtures` | オブジェクトの配列 | はい |  |  |
| `geometry.fixtures[].name` | 文字列 | はい | 最小の長さ `1` |  |
| `geometry.fixtures[].type` | 文字列 | はい | 最小の長さ `1` |  |
| `geometry.fixtures[].pose` | 数値の配列 | はい | 最小要素数 `7`, 最大要素数 `7` |  |
| `geometry.fixtures[].collision` | 真偽値 | はい |  |  |
| `geometry.fixtures[].half_extents` | 数値の配列 | — | 最小要素数 `3`, 最大要素数 `3` |  |
| `geometry.fixtures[].mesh` | 文字列 | — | 最小の長さ `1` |  |
| `geometry.fixtures[].status` | 文字列 | — | 最小の長さ `1` |  |
| `geometry.fixtures[].source` | 文字列 | — | 最小の長さ `1` |  |
| `frames` | オブジェクト | はい |  |  |
| `frames.<key>` | オブジェクト | — |  |  |
| `frames.<key>.parent` | 文字列 | はい | 最小の長さ `1` |  |
| `frames.<key>.pose` | 数値の配列 | はい | 最小要素数 `7`, 最大要素数 `7` |  |
| `robots` | オブジェクト | はい |  |  |
| `robots.sides` | 配列（要素は `"left"`, `"right"`） | はい | 最小要素数 `1`, 最大要素数 `2`, 要素の重複不可 |  |
| `robots.left_arm` | オブジェクト | — |  |  |
| `robots.left_arm.model` | 文字列 | はい | 最小の長さ `1` |  |
| `robots.left_arm.urdf` | 文字列 | はい | 最小の長さ `1` |  |
| `robots.left_arm.base_link` | 文字列 | はい | 最小の長さ `1` |  |
| `robots.left_arm.tip_link` | 文字列 | はい | 最小の長さ `1` |  |
| `robots.left_arm.joint_names` | 文字列の配列 | はい | 最小要素数 `7`, 最大要素数 `7` |  |
| `robots.left_arm.base_position` | 数値の配列 | はい | 最小要素数 `3`, 最大要素数 `3` |  |
| `robots.left_arm.base_orientation` | 文字列 | はい | 最小の長さ `1` |  |
| `robots.right_arm` | オブジェクト | — |  |  |
| `robots.right_arm.model` | 文字列 | はい | 最小の長さ `1` |  |
| `robots.right_arm.urdf` | 文字列 | はい | 最小の長さ `1` |  |
| `robots.right_arm.base_link` | 文字列 | はい | 最小の長さ `1` |  |
| `robots.right_arm.tip_link` | 文字列 | はい | 最小の長さ `1` |  |
| `robots.right_arm.joint_names` | 文字列の配列 | はい | 最小要素数 `7`, 最大要素数 `7` |  |
| `robots.right_arm.base_position` | 数値の配列 | はい | 最小要素数 `3`, 最大要素数 `3` |  |
| `robots.right_arm.base_orientation` | 文字列 | はい | 最小の長さ `1` |  |
| `robots.left_hand` | オブジェクト | — |  |  |
| `robots.left_hand.model` | 文字列 | はい | 最小の長さ `1` |  |
| `robots.left_hand.geometry` | 文字列 | はい | 最小の長さ `1` |  |
| `robots.left_hand.urdf` | 文字列 | はい | 最小の長さ `1` |  |
| `robots.left_hand.root_link` | 文字列 | はい | 最小の長さ `1` |  |
| `robots.left_hand.mount` | 数値の配列 | はい | 最小要素数 `7`, 最大要素数 `7` |  |
| `robots.left_hand.mount_status` | 文字列 | はい | 最小の長さ `1` |  |
| `robots.right_hand` | オブジェクト | — |  |  |
| `robots.right_hand.model` | 文字列 | はい | 最小の長さ `1` |  |
| `robots.right_hand.geometry` | 文字列 | はい | 最小の長さ `1` |  |
| `robots.right_hand.urdf` | 文字列 | はい | 最小の長さ `1` |  |
| `robots.right_hand.root_link` | 文字列 | はい | 最小の長さ `1` |  |
| `robots.right_hand.mount` | 数値の配列 | はい | 最小要素数 `7`, 最大要素数 `7` |  |
| `robots.right_hand.mount_status` | 文字列 | はい | 最小の長さ `1` |  |
| `robots.home` | オブジェクト | はい |  |  |
| `robots.home.intent` | 文字列 | はい | 最小の長さ `1` |  |
| `robots.home.q_at_teleop_reference_mount` | オブジェクト | はい |  |  |
| `robots.home.q_at_teleop_reference_mount.left` | 数値の配列 | — | 最小要素数 `7`, 最大要素数 `7` |  |
| `robots.home.q_at_teleop_reference_mount.right` | 数値の配列 | — | 最小要素数 `7`, 最大要素数 `7` |  |
| `robots.hand_model` | 文字列 | — | 最小の長さ `1` |  |
| `robots.joint_sections_sha256` | 文字列 | — | パターン `"^[0-9a-f]{64}$"` |  |
| `robots.hand_mapping` | 文字列 | はい | 最小の長さ `1` |  |
| `robots.motion_model` | 文字列 | はい | 最小の長さ `1` |  |
| `cameras` | 配列（要素は `camera`） | はい |  |  |
| `devices` | オブジェクトの配列 | — |  |  |
| `devices[].name` | 文字列 | はい |  |  |
| `calibration` | オブジェクト | はい |  |  |
| `calibration.teleop` | 文字列 | はい | 最小の長さ `1` |  |
| `calibration.real_robot` | 文字列 | はい | 最小の長さ `1` |  |
| `limits` | 文字列 | はい | 最小の長さ `1` |  |
| `takeover` | 文字列 | はい | 最小の長さ `1` |  |
| `physics` | オブジェクト | はい |  |  |
| `physics.sapien` | オブジェクト | はい |  |  |
| `physics.sapien.scene` | オブジェクト | — |  |  |
| `physics.sapien.scene.enable_tgs` | 真偽値 | はい |  |  |
| `physics.sapien.scene.enable_external_forces_every_iteration` | 真偽値 | はい |  |  |
| `physics.sapien.scene_source` | 文字列 | — | 最小の長さ `1` |  |
| `physics.sapien.timestep_s` | 数値 | はい | 下限値（含まない） `0` |  |
| `physics.mujoco` | オブジェクト | — |  |  |
| `physics.mujoco.timestep_s` | 数値 | はい | 下限値（含まない） `0` |  |
| `real_robot` | オブジェクト | はい |  |  |
| `real_robot.arms` | オブジェクト | はい |  |  |
| `real_robot.arms.left_ip_key` | 文字列 | — | 最小の長さ `1` |  |
| `real_robot.arms.right_ip_key` | 文字列 | — | 最小の長さ `1` |  |
| `real_robot.arms.local_ip_key` | 文字列 | — | 最小の長さ `1` |  |
| `real_robot.arms.reader_key` | 文字列 | — | 最小の長さ `1` |  |
| `real_robot.hands` | オブジェクト | はい |  |  |
| `real_robot.hands.left` | オブジェクト | — |  |  |
| `real_robot.hands.left.can_key` | 文字列 | はい | 最小の長さ `1` |  |
| `real_robot.hands.left.can_id` | 文字列 | はい | 最小の長さ `1` |  |
| `real_robot.hands.right` | オブジェクト | — |  |  |
| `real_robot.hands.right.can_key` | 文字列 | はい | 最小の長さ `1` |  |
| `real_robot.hands.right.can_id` | 文字列 | はい | 最小の長さ `1` |  |
| `real_robot.impedance` | オブジェクト または null | はい |  | 実機のインピーダンス設定です。null の場合はパラメーターを設定しません。 |
| `estop_script_key` | 文字列 | はい | 最小の長さ `1` |  |
| `appearance` | 文字列 | はい | 最小の長さ `1` |  |
| `mechanics` | オブジェクト | はい |  |  |
| `mechanics.soft_limit_margin_deg` | 数値 | はい | 最小値 `0` |  |
| `mechanics.hand_mass_kg` | 数値 | はい | 下限値（含まない） `0` |  |
| `mechanics.controller_soft_limits` | オブジェクト | はい |  |  |
| `mechanics.controller_soft_limits.left` | オブジェクト | はい |  |  |
| `mechanics.controller_soft_limits.left.lower_deg` | 数値の配列 | はい | 最小要素数 `7`, 最大要素数 `7` |  |
| `mechanics.controller_soft_limits.left.upper_deg` | 数値の配列 | はい | 最小要素数 `7`, 最大要素数 `7` |  |
| `mechanics.controller_soft_limits.right` | オブジェクト | はい |  |  |
| `mechanics.controller_soft_limits.right.lower_deg` | 数値の配列 | はい | 最小要素数 `7`, 最大要素数 `7` |  |
| `mechanics.controller_soft_limits.right.upper_deg` | 数値の配列 | はい | 最小要素数 `7`, 最大要素数 `7` |  |
| `mechanics.drive` | オブジェクト | はい |  |  |
| `mechanics.drive.stiffness_nm_per_rad` | 数値の配列 | はい | 最小要素数 `7`, 最大要素数 `7` |  |
| `mechanics.simulation` | オブジェクト | — |  |  |
| `mechanics.simulation.source` | 文字列 | はい | 最小の長さ `1` |  |
| `mechanics.simulation.modes` | 配列（要素は `"simulation"`） | はい | 最小要素数 `1` |  |
| `mechanics.simulation.backends` | 文字列の配列 | はい |  |  |
| `mechanics.simulation.frame_only_links` | オブジェクト | はい |  |  |
| `mechanics.simulation.frame_only_links.<key>` | 文字列の配列 | — |  |  |
| `mechanics.simulation.fixed_interfaces` | オブジェクトの配列 | はい |  |  |
| `mechanics.simulation.fixed_interfaces[].id` | 文字列 | はい | 最小の長さ `1` |  |
| `mechanics.simulation.fixed_interfaces[].kind` | `"rigid_attachment"` | はい |  |  |
| `mechanics.simulation.fixed_interfaces[].side` | `"left"`, `"right"` | はい |  |  |
| `mechanics.simulation.fixed_interfaces[].link` | 文字列 | はい | 最小の長さ `1` |  |
| `mechanics.simulation.fixed_interfaces[].fixture` | 文字列 | はい | 最小の長さ `1` |  |
| `mechanics.simulation.fixed_interfaces[].source` | 文字列 | はい | 最小の長さ `1` |  |
| `mechanics.simulation.fixed_interfaces[].evidence` | オブジェクト | はい |  |  |
| `mechanics.simulation.adapters` | オブジェクト | はい |  |  |
| `mechanics.simulation.adapters.<key>` | オブジェクト | — |  |  |
| `mechanics.simulation.adapters.<key>.status` | `"unknown"` | はい |  |  |
| `mechanics.simulation.adapters.<key>.source` | 文字列 | はい | 最小の長さ `1` |  |
| `mechanics.simulation.adapters.<key>.required_measurements` | 文字列の配列 | はい |  |  |
| `mechanics.simulation.material_regions` | オブジェクト | はい |  |  |
| `mechanics.simulation.material_regions.<key>` | オブジェクトの配列 | — |  |  |
| `mechanics.simulation.material_regions.<key>[].links` | 文字列の配列 | はい |  |  |
| `mechanics.simulation.material_regions.<key>[].material` | 文字列 | はい | 最小の長さ `1` |  |
| `mechanics.simulation.material_regions.<key>[].source` | 文字列 | はい | 最小の長さ `1` |  |
| `mechanics.simulation.contact` | オブジェクト | はい |  |  |
| `mechanics.simulation.contact.source` | 文字列 | はい | 最小の長さ `1` |  |
| `mechanics.simulation.contact.combine` | `"average"` | はい |  |  |
| `mechanics.simulation.contact.pairs` | オブジェクトの配列 | はい |  |  |
| `mechanics.simulation.contact.pairs[].materials` | 文字列の配列 | はい | 最小要素数 `2`, 最大要素数 `2` |  |
| `mechanics.simulation.contact.pairs[].static_friction` | オブジェクト | はい |  |  |
| `mechanics.simulation.contact.pairs[].static_friction.value` | 数値 | はい | 最小値 `0` |  |
| `mechanics.simulation.contact.pairs[].static_friction.range` | 数値の配列 | はい | 最小要素数 `2`, 最大要素数 `2` |  |
| `mechanics.simulation.contact.pairs[].static_friction.status` | `"estimate"` | はい |  |  |
| `mechanics.simulation.contact.pairs[].static_friction.label` | `"estimate, literature-based"` | はい |  |  |
| `mechanics.simulation.contact.pairs[].static_friction.source` | 文字列 | はい | 最小の長さ `1` |  |
| `mechanics.simulation.contact.pairs[].dynamic_friction` | オブジェクト | はい |  |  |
| `mechanics.simulation.contact.pairs[].dynamic_friction.value` | 数値 | はい | 最小値 `0` |  |
| `mechanics.simulation.contact.pairs[].dynamic_friction.range` | 数値の配列 | はい | 最小要素数 `2`, 最大要素数 `2` |  |
| `mechanics.simulation.contact.pairs[].dynamic_friction.status` | `"estimate"` | はい |  |  |
| `mechanics.simulation.contact.pairs[].dynamic_friction.label` | `"estimate, literature-based"` | はい |  |  |
| `mechanics.simulation.contact.pairs[].dynamic_friction.source` | 文字列 | はい | 最小の長さ `1` |  |
| `mechanics.simulation.contact.pairs[].restitution` | オブジェクト | はい |  |  |
| `mechanics.simulation.contact.pairs[].restitution.value` | 数値 | はい | 最小値 `0` |  |
| `mechanics.simulation.contact.pairs[].restitution.range` | 数値の配列 | はい | 最小要素数 `2`, 最大要素数 `2` |  |
| `mechanics.simulation.contact.pairs[].restitution.status` | `"estimate"` | はい |  |  |
| `mechanics.simulation.contact.pairs[].restitution.label` | `"estimate, literature-based"` | はい |  |  |
| `mechanics.simulation.contact.pairs[].restitution.source` | 文字列 | はい | 最小の長さ `1` |  |
| `mechanics.simulation.contact.encoding_note` | 文字列 | はい | 最小の長さ `1` |  |
| `mechanics.simulation.contact.asset_materials` | オブジェクト | はい |  |  |
| `mechanics.simulation.contact.asset_materials.<key>` | オブジェクト | — |  |  |
| `mechanics.simulation.contact.asset_materials.<key>.asset_id` | 文字列 | はい | 最小の長さ `1` |  |
| `mechanics.simulation.contact.asset_materials.<key>.class_id` | 文字列 | はい | 最小の長さ `1` |  |
| `mechanics.simulation.contact.unapplied_estimates` | オブジェクトの配列 | — |  |  |
| `mechanics.simulation.contact.unapplied_estimates[].surface` | 文字列 | はい |  |  |
| `mechanics.simulation.contact.unapplied_estimates[].status` | 文字列 | はい |  |  |
| `mechanics.simulation.contact.unapplied_estimates[].applied` | `false` | はい |  |  |
