| フィールド | 型または値 | 必須 | 制約 | 説明 |
| --- | --- | --- | --- | --- |
| `recording` | オブジェクト | — |  | `format` だけを指定すると共通のレコーダーを使います。ストリームを選択するには `mode` を指定します。タスク固有のレイヤー形式がある場合は `format` も指定できます。 |
| `recording.format` | 文字列 | — | 最小の長さ `1` | タスクレイヤーの形式識別子です。`mode` を省略する場合は必須です。 |
| `recording.mode` | `"extend"`, `"replace"` | — |  | `extend` は共通の収録内容を保持します。`replace` は選択したストリームとエピソードのメタデータ、クロックのサンプル行を保存します。 |
| `recording.topics` | オブジェクトの配列 | — |  |  |
| `recording.topics[].topic` | 文字列 | はい | 最小の長さ `1` | プラットフォームのトピック名またはシェル形式のパターンです。 |
| `recording.topics[].encoder` | 文字列 | はい | 最小の長さ `1` | 登録済みのエンコーダー名または `module:Factory` です。 |
| `recording.topics[].options` | オブジェクト | — |  | エンコーダー固有のオプションです。 |
| `recording.cameras` | オブジェクトの配列 | — |  |  |
| `recording.cameras[].name` | 文字列 | はい | 最小の長さ `1` | 現在のモードで宣言済みのカメラ名です。 |
| `recording.cameras[].fps` | 整数 | はい | 最小値 `1`, 最大値 `60` | 保存時のフレームレートです。実機カメラでは最大 30 FPS です。 |
| `recording.ros2` | オブジェクトの配列 | — |  |  |
| `recording.ros2[].topic` | 文字列 | はい | 最小の長さ `1` | 外部の ROS2 トピック名です。 |
| `recording.ros2[].type` | 文字列 | はい | 最小の長さ `1` | インストール済みの ROS2 メッセージ型です。例は `std_msgs/msg/String` です。 |
| `recording.ros2[].encoder` | 文字列 | はい | 最小の長さ `1` | 登録済みのエンコーダー名または `module:Factory` です。 |
| `schema` | `"dexhand-task-v1"` | はい |  |  |
| `id` | 文字列 | はい | パターン `"^[a-z][a-z0-9_]*$"` |  |
| `version` | 文字列 | はい | パターン `"^[0-9]+\\.[0-9]+$"` |  |
| `title` | 文字列 | はい | 最小の長さ `1` |  |
| `workbenches` | 文字列の配列 | はい |  |  |
| `backends` | オブジェクト | はい |  |  |
| `backends.sapien` | オブジェクト | はい |  |  |
| `backends.mjcf_export` | オブジェクト | — |  |  |
| `backends.<key>` | オブジェクト | — |  |  |
| `objects` | 任意の型の配列 | はい |  |  |
| `objects[].name` | 文字列 | はい | 最小の長さ `1` |  |
| `objects[].type` | `"rigid"`, `"static"`, `"articulation"` | はい |  |  |
| `objects[].geometry` | オブジェクト | はい |  |  |
| `objects[].geometry.collision_mesh` | `"sdf"`, `"coacd"` | — |  |  |
| `objects[].inertial` | オブジェクト | — |  |  |
| `objects[].material` | オブジェクト | — |  |  |
| `objects[].initial_pose` | オブジェクト | はい |  |  |
| `objects[].initial_pose.frame` | 文字列 | はい | 最小の長さ `1` |  |
| `objects[].initial_pose.pose` | 数値の配列 | はい | 最小要素数 `7`, 最大要素数 `7` |  |
| `objects[].randomize` | オブジェクト | — |  |  |
| `objects[].collision` | オブジェクト | はい |  |  |
| `objects[].collision.robots` | 真偽値 | はい |  |  |
| `objects[].collision.environment` | 真偽値 | はい |  |  |
| `objects[].collision.objects` | 真偽値 | はい |  |  |
| `objects[].release` | 指定不可 | — |  |  |
| `objects[].profile` | 指定不可 | — |  |  |
| `objects[].fixed_root` | 指定不可 | — |  |  |
| `objects[].collision_policy` | 指定不可 | — |  |  |
| `objects[].initial_joint_positions` | オブジェクト | — |  |  |
| `objects[].initial_joint_positions.<key>` | 数値 | — |  |  |
| `objects[].type` | `"articulation"` | — |  |  |
| `objects[].geometry` | オブジェクト | — |  |  |
| `objects[].geometry.urdf` | 文字列 | はい | 最小の長さ `1` |  |
| `objects[].geometry.fixed_root` | 真偽値 | はい |  |  |
| `objects[].type` | `"rigid"`, `"static"` | — |  |  |
| `objects[].initial_joint_positions` | 指定不可 | — |  |  |
| `fixtures` | オブジェクトの配列 または 文字列 | はい |  |  |
| `fixtures[].name` | 文字列 | はい | 最小の長さ `1` |  |
| `fixtures[].type` | `"static"` | はい |  |  |
| `fixtures[].geometry` | オブジェクト | はい |  |  |
| `fixtures[].geometry.collision_mesh` | `"sdf"`, `"coacd"` | — |  |  |
| `fixtures[].inertial` | オブジェクト | — |  |  |
| `fixtures[].material` | オブジェクト | — |  |  |
| `fixtures[].initial_pose` | オブジェクト | はい |  |  |
| `fixtures[].initial_pose.frame` | 文字列 | はい | 最小の長さ `1` |  |
| `fixtures[].initial_pose.pose` | 数値の配列 | はい | 最小要素数 `7`, 最大要素数 `7` |  |
| `fixtures[].randomize` | オブジェクト | — |  |  |
| `fixtures[].collision` | オブジェクト | はい |  |  |
| `fixtures[].collision.robots` | 真偽値 | はい |  |  |
| `fixtures[].collision.environment` | 真偽値 | はい |  |  |
| `fixtures[].collision.objects` | 真偽値 | はい |  |  |
| `fixtures[].release` | 指定不可 | — |  |  |
| `fixtures[].profile` | 指定不可 | — |  |  |
| `fixtures[].fixed_root` | 指定不可 | — |  |  |
| `fixtures[].collision_policy` | 指定不可 | — |  |  |
| `fixtures[].initial_joint_positions` | 指定不可 | — |  |  |
| `observations` | オブジェクトの配列 | はい |  |  |
| `observations[].name` | 文字列 | はい | 最小の長さ `1` |  |
| `observations[].kind` | `"object_pose"`, `"object_velocity"`, `"articulation_q"`, `"contact"`, `"contact_force"`, `"plugin"` | はい |  |  |
| `observations[].object` | 文字列 | — | 最小の長さ `1` |  |
| `observations[].with` | 文字列の配列 | — |  |  |
| `observations[].shape` | 整数の配列 | — |  |  |
| `observations[].dtype` | 文字列 | — | 最小の長さ `1` |  |
| `observations[].unit` | 文字列 | — |  |  |
| `observations[].plugin` | 文字列 | — | 最小の長さ `1` |  |
| `sources` | オブジェクトの配列 | はい |  |  |
| `sources[].id` | 文字列 | はい | パターン `"^[a-z][a-z0-9_]*$"` |  |
| `sources[].module` | 文字列 | はい | 最小の長さ `1` |  |
| `sources[].task_sets` | 文字列 | — | 最小の長さ `1` |  |
| `sources[].default_task_set` | 文字列 | — | 最小の長さ `1` |  |
| `session_options` | オブジェクト | — |  |  |
| `session_options.<key>` | `session_option` | — |  |  |
| `cells` | 配列（要素は `cell`） | はい |  |  |
| `actions` | オブジェクト | はい |  |  |
| `actions.<key>` | 任意の型 | — | いずれか一方 `builtin` または `plugin` |  |
| `actions.<key>.builtin` | `"resample_objects"`, `"restore_initial"` | — |  |  |
| `actions.<key>.plugin` | 文字列 | — | 最小の長さ `1` |  |
| `actions.<key>.objects` | 文字列の配列 | — |  |  |
| `actions.<key>.while_recording` | `"forbidden"`, `"allowed"` | はい |  |  |
| `evaluation` | オブジェクト または null | はい |  | 空のタスクの評価は null です。 |
| `keep_out` | オブジェクトの配列 | はい |  |  |
| `keep_out[].name` | 文字列 | はい | 最小の長さ `1` |  |
| `keep_out[].shape` | `"box"` | はい |  |  |
| `keep_out[].frame` | 文字列 | はい | 最小の長さ `1` |  |
| `keep_out[].pose` | 数値の配列 | はい | 最小要素数 `7`, 最大要素数 `7` |  |
| `keep_out[].half_extents_m` | 数値の配列 | はい | 最小要素数 `3`, 最大要素数 `3` |  |
| `real_robot` | オブジェクト | はい |  |  |
| `real_robot.twin_objects` | `"nominal"`, `"measured"`, `"hidden"`, `"none"` | はい |  |  |
| `appearance` | 文字列 | — | 最小の長さ `1` |  |
| `initial_robot_state` | オブジェクト | — |  |  |
| `initial_robot_state.hand_q` | オブジェクト | はい |  |  |
| `initial_robot_state.hand_q.left` | 数値の配列 | — | 最小要素数 `21`, 最大要素数 `21` |  |
| `initial_robot_state.hand_q.right` | 数値の配列 | — | 最小要素数 `21`, 最大要素数 `21` |  |
| `cameras` | 配列（要素は `camera`） | — |  |  |
| `auxiliary_cameras` | オブジェクトの配列 | — |  |  |
| `auxiliary_cameras[].id` | 文字列 | はい | パターン `"^[a-z][a-z0-9_]*$"` |  |
| `auxiliary_cameras[].record` | 真偽値 | はい |  |  |
| `auxiliary_cameras[].fps` | 整数 | はい | 最小値 `1`, 最大値 `60` |  |
| `auxiliary_cameras[].object` | 文字列 または null | はい | 最小の長さ `1` |  |
| `auxiliary_cameras[].position` | 数値の配列 | はい | 最小要素数 `3`, 最大要素数 `3` |  |
| `auxiliary_cameras[].target` | 数値の配列 | はい | 最小要素数 `3`, 最大要素数 `3` |  |
| `auxiliary_cameras[].up` | 数値の配列 | はい | 最小要素数 `3`, 最大要素数 `3` |  |
| `auxiliary_cameras[].fit_render_meshes` | 真偽値 | はい |  |  |
| `auxiliary_cameras[].framing_margin` | 数値 | はい | 下限値（含まない） `1` |  |
| `auxiliary_cameras[].atlas_slot` | 整数 | はい | 最小値 `0`, 最大値 `4` |  |
| `panes` | 任意の型の配列 | — |  |  |
| `panes[].id` | 文字列 | はい | パターン `"^[a-z][a-z0-9_]*$"` |  |
| `panes[].title` | 文字列 | はい | 最小の長さ `1` |  |
| `panes[].weight` | 整数 | — |  |  |
| `panes[].camera` | 文字列 | — | パターン `"^[a-z][a-z0-9_]*$"` |  |
| `panes[].module` | 文字列 | — | 最小の長さ `1` |  |
| `panes[].css` | 文字列 | — | 最小の長さ `1` |  |
| `panes[].modes` | 配列 または null | — |  |  |
| `panes[].visible_when` | オブジェクト | — |  |  |

### session_option

| フィールド | 型または値 | 必須 | 制約 | 説明 |
| --- | --- | --- | --- | --- |
| `type` | `"enum"`, `"integer"`, `"number"`, `"boolean"`, `"string"` | はい |  |  |
| `label` | 文字列 | はい | 最小の長さ `1` |  |
| `default` | 任意の型 | — |  |  |
| `values` | 配列 | — | 最小要素数 `1`, 要素の重複不可 |  |
| `minimum` | 数値 | — |  |  |
| `maximum` | 数値 | — |  |  |
| `sources` | 文字列の配列 | はい | 最小要素数 `1`, 要素の重複不可 |  |
| `modes` | 配列（要素は `"simulation"`, `"real_robot"`） | はい | 最小要素数 `1`, 要素の重複不可 |  |
| `type` | `"enum"` | — |  |  |
| `minimum` | 指定不可 | — |  |  |
| `maximum` | 指定不可 | — |  |  |
| `type` | `"integer"` | — |  |  |
| `default` | 整数 | — |  |  |
| `values` | 指定不可 | — |  |  |
| `type` | `"number"` | — |  |  |
| `default` | 数値 | — |  |  |
| `type` | `"boolean"` | — |  |  |
| `default` | 真偽値 | — |  |  |
| `type` | `"string"` | — |  |  |
| `default` | 文字列 | — |  |  |

### cell

| フィールド | 型または値 | 必須 | 制約 | 説明 |
| --- | --- | --- | --- | --- |
| `id` | 文字列 | はい | パターン `"^[a-z][a-z0-9_]*$"` |  |
| `title` | 文字列 | はい | 最小の長さ `1` |  |
| `module` | 文字列 | — | 最小の長さ `1` |  |
| `css` | 文字列 | — | 最小の長さ `1` |  |
| `size` | 文字列 | — | 最小の長さ `1` |  |
| `modes` | 配列 または null | — |  |  |
| `visible_when` | オブジェクト | — |  |  |
| `builtin` | `"values"`, `"lamps"`, `"banner"`, `"controls"` | — |  |  |
| `source` | オブジェクト | — |  |  |
| `states` | オブジェクト | — |  |  |
| `states.<key>` | 文字列 | — |  |  |
| `speak_on_change` | 真偽値 | — |  |  |
| `fields` | オブジェクトの配列 | — |  |  |
| `fields[].key` | 文字列 | はい | 最小の長さ `1` |  |
| `fields[].label` | 文字列 | はい | 最小の長さ `1` |  |
| `fields[].unit` | 文字列 | — | 最小の長さ `1` |  |
| `fields[].digits` | 整数 | — | 最小値 `0` |  |
| `controls` | オブジェクトの配列 | — |  |  |
| `controls[].label` | 文字列 | はい | 最小の長さ `1` |  |
| `controls[].action` | 文字列 | はい | 最小の長さ `1` |  |
| `controls[].hotkey` | 文字列 | — | 最小の長さ `1` |  |
