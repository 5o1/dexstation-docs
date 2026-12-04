| ツール | モード | 操作種別 | 入力 | 結果 |
| --- | --- | --- | --- | --- |
| `list_capabilities` | 両モード | `read` | — | `name`、`modes`、`effect`、`purpose` を含む宣言の配列です。 |
| `status` | 両モード | `read` | `fields` (文字列の配列, 省略可) | 状態概要オブジェクト、または要求した元のキーの部分集合です。 |
| `config` | 両モード | `read` | `section` (文字列, 省略可) | 設定の完全な応答、または選択した最上位のセクションです。 |
| `start_sim_session` | `simulation` | `sim_write` | `task` (文字列, 省略可) · `source` (文字列, 必須) · `seed` (整数, 省略可) · `duration_s` (数値, 省略可) · `replay` (文字列, 省略可) | セッション開始の応答です。`state` と `safety` が含まれます。 |
| `stop_session` | `simulation` | `sim_write` | — | セッション停止の応答です。`state` と `safety` が含まれます。 |
| `rollout_preflight` | 両モード | `sim_write` | `rollout` (オブジェクト, 必須) · `start_pose_rad` (オブジェクト, 必須) · `task` (文字列, 省略可) · `seed` (整数, 省略可) | 進捗と、確定後の証明書または失敗情報を含むジョブオブジェクトです。 |
| `rollout_preview` | `simulation` | `sim_write` | `certificate_id` (文字列, 必須) | シミュレーションセッションの受理結果です。`session_id`、`certificate_id`、`status` が含まれます。 |
| `rollout_execute` | `real_robot` | `hardware` | `certificate_id` (文字列, 必須) · `recording` (オブジェクト, 省略可) | 実機実行の受理結果です。`session_id`、`certificate_id`、`status` が含まれます。 |
| `measured_arm_joints` | `real_robot` | `read` | — | 実機サービスがキャッシュしたアームの関節値と時刻を含むオブジェクトです。 |
| `stop_real_session` | `real_robot` | `hardware` | — | 実機セッション停止の応答です。`state` と `safety` が含まれます。 |
| `list_topics` | 両モード | `read` | — | 現在のセッションの `topics` 配列です。各項目には `name`、`last_stamp`、`rate_hz` が入ります。 |
| `read_topic` | 両モード | `read` | `name` (文字列, 最小の長さ `1`, 必須) | 指定したトピックの最新サンプルの `name`、`stamp`、`value` です。サンプルがない場合はエラーを返します。 |
| `list_cameras` | 両モード | `read` | — | 宣言済みと割り当て済みのカメラを含む一覧オブジェクトです。 |
| `camera_start` | `real_robot` | `hardware` | `usb_port` (文字列, 必須) | アクションの受理結果です。カメラの準備状況はステータスを読み取って確認します。 |
| `camera_snapshot` | `real_robot` | `hardware` | `camera_name` (文字列, 必須) · `label` (文字列, 省略可) | 同じフレームのメタデータが JSON テキストブロックに入り、保存した PNG が画像ブロックとして続きます。 |
| `camera_frame` | 両モード | `read` | `source` (`"real"`, `"preview"`, 既定値 `"preview"`, 省略可) · `photo` (文字列, 省略可) · `camera_name` (文字列, 省略可) | 取得元と選択した項目のメタデータに続き、JPEG プレビューまたは保存済み PNG の画像ブロックを返します。 |
| `sim_snapshot` | `simulation` | `sim_write` | `cameras` (文字列の配列, 省略可) | `snapshot` と順序付きの `image_files` を含む JSON に続き、ファイルごとに画像ブロックを返します。 |
| `list_snapshots` | 両モード | `read` | — | 保存済みスナップショットとメタデータの配列です。 |
| `list_camera_photos` | 両モード | `read` | `camera_name` (文字列, 省略可) | 保存済みキャリブレーション写真の項目の配列です。 |
| `recent_events` | 両モード | `read` | `n` (整数, 最小値 `0`, 既定値 `20`, 省略可) | 条件に一致する最近の制御イベントの配列です。 |
