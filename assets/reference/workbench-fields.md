| Field | Type or values | Required | Constraints | Description |
| --- | --- | --- | --- | --- |
| `schema` | `"dexhand-workbench-v1"` | yes |  |  |
| `manifest` | object | yes |  |  |
| `manifest.schema_version` | `1` | yes |  |  |
| `manifest.name` | string | yes | pattern `"^[a-z][a-z0-9_]*$"` |  |
| `manifest.revision` | string | yes | minimum length `1` |  |
| `manifest.composer_version` | string | yes | minimum length `1` |  |
| `manifest.upstream` | object | yes |  |  |
| `manifest.upstream.repository` | string | yes | minimum length `1` |  |
| `manifest.upstream.revision` | string | yes | pattern `"^[0-9a-f]{40}$"` |  |
| `manifest.upstream.workstation` | string | yes | minimum length `1` |  |
| `manifest.components` | object | yes |  |  |
| `manifest.components.<key>` | object | — |  |  |
| `manifest.components.<key>.name` | string | yes | minimum length `1` |  |
| `manifest.components.<key>.variant` | string | yes | minimum length `1` |  |
| `manifest.components.<key>.sha256` | string | yes | pattern `"^[0-9a-f]{64}$"` |  |
| `manifest.sha256` | string | yes | pattern `"^[0-9a-f]{64}$"` |  |
| `world_frame` | string | yes | minimum length `1` |  |
| `geometry` | object | yes |  |  |
| `geometry.generated_by` | string | yes | minimum length `1` |  |
| `geometry.table` | object | yes |  |  |
| `geometry.table.pose` | array of number | yes | fewest items `7`, most items `7` |  |
| `geometry.table.half_extents` | array of number | yes | fewest items `3`, most items `3` |  |
| `geometry.fixtures` | array of object | yes |  |  |
| `geometry.fixtures[].name` | string | yes | minimum length `1` |  |
| `geometry.fixtures[].type` | string | yes | minimum length `1` |  |
| `geometry.fixtures[].pose` | array of number | yes | fewest items `7`, most items `7` |  |
| `geometry.fixtures[].collision` | boolean | yes |  |  |
| `geometry.fixtures[].half_extents` | array of number | — | fewest items `3`, most items `3` |  |
| `geometry.fixtures[].mesh` | string | — | minimum length `1` |  |
| `geometry.fixtures[].status` | string | — | minimum length `1` |  |
| `geometry.fixtures[].source` | string | — | minimum length `1` |  |
| `frames` | object | yes |  |  |
| `frames.<key>` | object | — |  |  |
| `frames.<key>.parent` | string | yes | minimum length `1` |  |
| `frames.<key>.pose` | array of number | yes | fewest items `7`, most items `7` |  |
| `robots` | object | yes |  |  |
| `robots.sides` | array of `"left"`, `"right"` | yes | fewest items `1`, most items `2`, unique items |  |
| `robots.left_arm` | object | — |  |  |
| `robots.left_arm.model` | string | yes | minimum length `1` |  |
| `robots.left_arm.urdf` | string | yes | minimum length `1` |  |
| `robots.left_arm.base_link` | string | yes | minimum length `1` |  |
| `robots.left_arm.tip_link` | string | yes | minimum length `1` |  |
| `robots.left_arm.joint_names` | array of string | yes | fewest items `7`, most items `7` |  |
| `robots.left_arm.base_position` | array of number | yes | fewest items `3`, most items `3` |  |
| `robots.left_arm.base_orientation` | string | yes | minimum length `1` |  |
| `robots.right_arm` | object | — |  |  |
| `robots.right_arm.model` | string | yes | minimum length `1` |  |
| `robots.right_arm.urdf` | string | yes | minimum length `1` |  |
| `robots.right_arm.base_link` | string | yes | minimum length `1` |  |
| `robots.right_arm.tip_link` | string | yes | minimum length `1` |  |
| `robots.right_arm.joint_names` | array of string | yes | fewest items `7`, most items `7` |  |
| `robots.right_arm.base_position` | array of number | yes | fewest items `3`, most items `3` |  |
| `robots.right_arm.base_orientation` | string | yes | minimum length `1` |  |
| `robots.left_hand` | object | — |  |  |
| `robots.left_hand.model` | string | yes | minimum length `1` |  |
| `robots.left_hand.geometry` | string | yes | minimum length `1` |  |
| `robots.left_hand.urdf` | string | yes | minimum length `1` |  |
| `robots.left_hand.root_link` | string | yes | minimum length `1` |  |
| `robots.left_hand.mount` | array of number | yes | fewest items `7`, most items `7` |  |
| `robots.left_hand.mount_status` | string | yes | minimum length `1` |  |
| `robots.right_hand` | object | — |  |  |
| `robots.right_hand.model` | string | yes | minimum length `1` |  |
| `robots.right_hand.geometry` | string | yes | minimum length `1` |  |
| `robots.right_hand.urdf` | string | yes | minimum length `1` |  |
| `robots.right_hand.root_link` | string | yes | minimum length `1` |  |
| `robots.right_hand.mount` | array of number | yes | fewest items `7`, most items `7` |  |
| `robots.right_hand.mount_status` | string | yes | minimum length `1` |  |
| `robots.home` | object | yes |  |  |
| `robots.home.intent` | string | yes | minimum length `1` |  |
| `robots.home.q_at_teleop_reference_mount` | object | yes |  |  |
| `robots.home.q_at_teleop_reference_mount.left` | array of number | — | fewest items `7`, most items `7` |  |
| `robots.home.q_at_teleop_reference_mount.right` | array of number | — | fewest items `7`, most items `7` |  |
| `robots.hand_model` | string | — | minimum length `1` |  |
| `robots.joint_sections_sha256` | string | — | pattern `"^[0-9a-f]{64}$"` |  |
| `robots.hand_mapping` | string | yes | minimum length `1` |  |
| `robots.motion_model` | string | yes | minimum length `1` |  |
| `cameras` | array of `camera` | yes |  |  |
| `devices` | array of object | — |  |  |
| `devices[].name` | string | yes |  |  |
| `calibration` | object | yes |  |  |
| `calibration.teleop` | string | yes | minimum length `1` |  |
| `calibration.real_robot` | string | yes | minimum length `1` |  |
| `limits` | string | yes | minimum length `1` |  |
| `takeover` | string | yes | minimum length `1` |  |
| `physics` | object | yes |  |  |
| `physics.sapien` | object | yes |  |  |
| `physics.sapien.scene` | object | — |  |  |
| `physics.sapien.scene.enable_tgs` | boolean | yes |  |  |
| `physics.sapien.scene.enable_external_forces_every_iteration` | boolean | yes |  |  |
| `physics.sapien.scene_source` | string | — | minimum length `1` |  |
| `physics.sapien.timestep_s` | number | yes | greater than `0` |  |
| `physics.mujoco` | object | — |  |  |
| `physics.mujoco.timestep_s` | number | yes | greater than `0` |  |
| `real_robot` | object | yes |  |  |
| `real_robot.arms` | object | yes |  |  |
| `real_robot.arms.left_ip_key` | string | — | minimum length `1` |  |
| `real_robot.arms.right_ip_key` | string | — | minimum length `1` |  |
| `real_robot.arms.local_ip_key` | string | — | minimum length `1` |  |
| `real_robot.arms.reader_key` | string | — | minimum length `1` |  |
| `real_robot.hands` | object | yes |  |  |
| `real_robot.hands.left` | object | — |  |  |
| `real_robot.hands.left.can_key` | string | yes | minimum length `1` |  |
| `real_robot.hands.left.can_id` | string | yes | minimum length `1` |  |
| `real_robot.hands.right` | object | — |  |  |
| `real_robot.hands.right.can_key` | string | yes | minimum length `1` |  |
| `real_robot.hands.right.can_id` | string | yes | minimum length `1` |  |
| `real_robot.impedance` | object or null | yes |  | Optional real-robot impedance. Null has no configured parameters. |
| `estop_script_key` | string | yes | minimum length `1` |  |
| `appearance` | string | yes | minimum length `1` |  |
| `mechanics` | object | yes |  |  |
| `mechanics.soft_limit_margin_deg` | number | yes | minimum `0` |  |
| `mechanics.hand_mass_kg` | number | yes | greater than `0` |  |
| `mechanics.controller_soft_limits` | object | yes |  |  |
| `mechanics.controller_soft_limits.left` | object | yes |  |  |
| `mechanics.controller_soft_limits.left.lower_deg` | array of number | yes | fewest items `7`, most items `7` |  |
| `mechanics.controller_soft_limits.left.upper_deg` | array of number | yes | fewest items `7`, most items `7` |  |
| `mechanics.controller_soft_limits.right` | object | yes |  |  |
| `mechanics.controller_soft_limits.right.lower_deg` | array of number | yes | fewest items `7`, most items `7` |  |
| `mechanics.controller_soft_limits.right.upper_deg` | array of number | yes | fewest items `7`, most items `7` |  |
| `mechanics.drive` | object | yes |  |  |
| `mechanics.drive.stiffness_nm_per_rad` | array of number | yes | fewest items `7`, most items `7` |  |
| `mechanics.simulation` | object | — |  |  |
| `mechanics.simulation.source` | string | yes | minimum length `1` |  |
| `mechanics.simulation.modes` | array of `"simulation"` | yes | fewest items `1` |  |
| `mechanics.simulation.backends` | array of string | yes |  |  |
| `mechanics.simulation.frame_only_links` | object | yes |  |  |
| `mechanics.simulation.frame_only_links.<key>` | array of string | — |  |  |
| `mechanics.simulation.fixed_interfaces` | array of object | yes |  |  |
| `mechanics.simulation.fixed_interfaces[].id` | string | yes | minimum length `1` |  |
| `mechanics.simulation.fixed_interfaces[].kind` | `"rigid_attachment"` | yes |  |  |
| `mechanics.simulation.fixed_interfaces[].side` | `"left"`, `"right"` | yes |  |  |
| `mechanics.simulation.fixed_interfaces[].link` | string | yes | minimum length `1` |  |
| `mechanics.simulation.fixed_interfaces[].fixture` | string | yes | minimum length `1` |  |
| `mechanics.simulation.fixed_interfaces[].source` | string | yes | minimum length `1` |  |
| `mechanics.simulation.fixed_interfaces[].evidence` | object | yes |  |  |
| `mechanics.simulation.adapters` | object | yes |  |  |
| `mechanics.simulation.adapters.<key>` | object | — |  |  |
| `mechanics.simulation.adapters.<key>.status` | `"unknown"` | yes |  |  |
| `mechanics.simulation.adapters.<key>.source` | string | yes | minimum length `1` |  |
| `mechanics.simulation.adapters.<key>.required_measurements` | array of string | yes |  |  |
| `mechanics.simulation.material_regions` | object | yes |  |  |
| `mechanics.simulation.material_regions.<key>` | array of object | — |  |  |
| `mechanics.simulation.material_regions.<key>[].links` | array of string | yes |  |  |
| `mechanics.simulation.material_regions.<key>[].material` | string | yes | minimum length `1` |  |
| `mechanics.simulation.material_regions.<key>[].source` | string | yes | minimum length `1` |  |
| `mechanics.simulation.contact` | object | yes |  |  |
| `mechanics.simulation.contact.source` | string | yes | minimum length `1` |  |
| `mechanics.simulation.contact.combine` | `"average"` | yes |  |  |
| `mechanics.simulation.contact.pairs` | array of object | yes |  |  |
| `mechanics.simulation.contact.pairs[].materials` | array of string | yes | fewest items `2`, most items `2` |  |
| `mechanics.simulation.contact.pairs[].static_friction` | object | yes |  |  |
| `mechanics.simulation.contact.pairs[].static_friction.value` | number | yes | minimum `0` |  |
| `mechanics.simulation.contact.pairs[].static_friction.range` | array of number | yes | fewest items `2`, most items `2` |  |
| `mechanics.simulation.contact.pairs[].static_friction.status` | `"estimate"` | yes |  |  |
| `mechanics.simulation.contact.pairs[].static_friction.label` | `"estimate, literature-based"` | yes |  |  |
| `mechanics.simulation.contact.pairs[].static_friction.source` | string | yes | minimum length `1` |  |
| `mechanics.simulation.contact.pairs[].dynamic_friction` | object | yes |  |  |
| `mechanics.simulation.contact.pairs[].dynamic_friction.value` | number | yes | minimum `0` |  |
| `mechanics.simulation.contact.pairs[].dynamic_friction.range` | array of number | yes | fewest items `2`, most items `2` |  |
| `mechanics.simulation.contact.pairs[].dynamic_friction.status` | `"estimate"` | yes |  |  |
| `mechanics.simulation.contact.pairs[].dynamic_friction.label` | `"estimate, literature-based"` | yes |  |  |
| `mechanics.simulation.contact.pairs[].dynamic_friction.source` | string | yes | minimum length `1` |  |
| `mechanics.simulation.contact.pairs[].restitution` | object | yes |  |  |
| `mechanics.simulation.contact.pairs[].restitution.value` | number | yes | minimum `0` |  |
| `mechanics.simulation.contact.pairs[].restitution.range` | array of number | yes | fewest items `2`, most items `2` |  |
| `mechanics.simulation.contact.pairs[].restitution.status` | `"estimate"` | yes |  |  |
| `mechanics.simulation.contact.pairs[].restitution.label` | `"estimate, literature-based"` | yes |  |  |
| `mechanics.simulation.contact.pairs[].restitution.source` | string | yes | minimum length `1` |  |
| `mechanics.simulation.contact.encoding_note` | string | yes | minimum length `1` |  |
| `mechanics.simulation.contact.asset_materials` | object | yes |  |  |
| `mechanics.simulation.contact.asset_materials.<key>` | object | — |  |  |
| `mechanics.simulation.contact.asset_materials.<key>.asset_id` | string | yes | minimum length `1` |  |
| `mechanics.simulation.contact.asset_materials.<key>.class_id` | string | yes | minimum length `1` |  |
| `mechanics.simulation.contact.unapplied_estimates` | array of object | — |  |  |
| `mechanics.simulation.contact.unapplied_estimates[].surface` | string | yes |  |  |
| `mechanics.simulation.contact.unapplied_estimates[].status` | string | yes |  |  |
| `mechanics.simulation.contact.unapplied_estimates[].applied` | `false` | yes |  |  |
