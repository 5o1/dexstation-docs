| メソッド | ルート | 入力 | 結果 |
| --- | --- | --- | --- |
| GET, HEAD | `/` | — | コンソールの HTML とブラウザーセッションの Cookie です。 |
| GET, HEAD | `/announcer.mjs` | — | コンソールの JavaScript モジュールです。 |
| POST | `/api/v1/action` | `action`（文字列）。`params`（オブジェクト）は省略できます。 | 現在のモードからの受理結果です。タスクのアクション ID のほか、モードが対応する場合は `part.set` に `part` と `on`、`twin.set` に `on`、`camera.set` に `usb_port` と `on` を指定できます。 |
| POST | `/api/v1/arms/init` | `side`（`left` または `right`）と `session`（待機状態から開始する場合のセッション設定）は省略できます。 | 202 と `session_id`、状態を返します。選んだアームまたは両腕を前方に上げる初期化をキューに入れます。 |
| GET, HEAD | `/api/v1/camera/photos` | 省略可能なクエリパラメーター `camera_name` です。 | 保存済みのキャリブレーション写真の一覧です。 |
| GET, HEAD | `/api/v1/camera/photos/{name}` | パスパラメーター `name` と省略可能なクエリパラメーター `camera_name` です。 | 保存済みの元写真またはそのメタデータファイルです。 |
| GET, HEAD | `/api/v1/camera/preview.jpg` | 省略可能なクエリパラメーター `camera_name` です。 | 最新の JPEG プレビューです。 |
| GET, HEAD | `/api/v1/camera/record/state` | — | RGB-D 収録の状態と品質レポートです。 |
| GET, HEAD | `/api/v1/camera/status` | 省略可能なクエリパラメーター `camera_name` です。 | カメラの状態、機器、品質データです。 |
| GET, HEAD | `/api/v1/camera/still.jpg` | クエリパラメーター `camera_name` です。 | 停止した実機ビューで最後に保存された静止画です。 |
| POST | `/api/v1/camera/{action}` | パスには `start`、`stop`、`snapshot`、`record/start`、`record/stop` のいずれかを指定します。`snapshot` ではクエリの `camera_name` と本文の `label` を省略できます。 | カメラ操作の結果です。割り当て済みの実機カメラでは、スナップショットが保存した PNG の名前と同じフレームのメタデータを返します。 |
| GET, HEAD | `/api/v1/cameras` | — | 宣言済みの `declared`、接続中の `cameras`、切断中の `disconnected` を含むカメラ一覧です。 |
| POST | `/api/v1/cameras/aux` | `usb_port`（割り当て済みのポート）と `add`（真偽値）です。 | 補助ビューを追加または削除した後のカメラ一覧です。 |
| POST | `/api/v1/cameras/main` | `usb_port`（割り当て済みのポートまたは null）です。 | メインビューを割り当て、または解除した後のカメラ一覧です。 |
| POST | `/api/v1/can/bring-up` | `role: linkerta` と、インストール済みの補助プログラム用の省略可能な `password` です。 | CAN の準備結果です。起動に失敗すると HTTP 409 を返します。 |
| GET, HEAD | `/api/v1/config` | — | 設定一覧、利用可能な機能、適用される既定値、現在の `state` です。 |
| GET, HEAD | `/api/v1/episodes` | 省略可能なクエリパラメーター `task` です。 | ID、メモ、カメラ、整合性検査を含むエピソード概要の配列です。 |
| GET, HEAD | `/api/v1/episodes/{id}` | パスパラメーター `id` です。 | エピソードの `id`、`meta`、`integrity`、`voided` と現在の状態です。 |
| POST | `/api/v1/episodes/{id}/export` | パスパラメーター `id` です。 | 条件を満たすエピソードのエクスポート結果です。`output` が含まれます。 |
| GET, HEAD | `/api/v1/episodes/{id}/video/{camera}` | パスパラメーター `id` と `camera` です。 | エピソードに宣言されたカメラの MP4 をダウンロードします。 |
| POST | `/api/v1/episodes/{id}/void` | パスパラメーターは `id` です。本文には `reason` を指定できます。 | エピソードを無効とし、その結果と状態を返します。 |
| GET, HEAD | `/api/v1/events` | — | 完全な状態スナップショットを含む Server-Sent Events です。 |
| POST | `/api/v1/glove-overlay` | `layers` に真偽値の `enabled`、`A`、`C` を含めます。 | オーバーレイの表示を更新した後の状態です。 |
| POST | `/api/v1/glove-recording` | `hand`（`left` または `right`）と `label` は省略できます。 | 案内付きのグローブ収録を開始し、その状態を返します。 |
| POST | `/api/v1/glove-recording/cancel` | — | 案内付きの収録を取り消し、その状態を返します。 |
| POST | `/api/v1/hands/init` | `side`（`left` または `right`）と `session`（待機状態から開始する場合のセッション設定）は省略できます。 | 202 と `session_id`、状態を返します。選んだハンドまたは両方のハンドを開く処理をキューに入れます。 |
| POST | `/api/v1/mode/switch` | `mode`（登録済みのモード ID）です。 | 要求したモードを有効にした後の状態です。 |
| POST | `/api/v1/notes` | `text`（文字列）です。 | メモを追加した後の状態です。 |
| GET, HEAD | `/api/v1/real/arm-joints` | — | アームごとのキャッシュ済み関節値とサンプル時刻です。 |
| POST | `/api/v1/real/arm-joints/acquire` | — | 待機中に実機の観測プロセスが取得した最新の関節値です。`arms.<part>.q_rad` が含まれます。 |
| POST | `/api/v1/real/estop` | `clicked_wall_ms` は省略できます。 | アームの電源遮断要求と、ハンド出力の無効化結果を含む実機の停止レポートです。 |
| POST | `/api/v1/real/halt` | `clicked_wall_ms` は省略できます。 | アームの保持要求と、ハンド出力の無効化結果を含む実機の停止レポートです。 |
| POST | `/api/v1/recording/start` | `note` と `force`（真偽値、既定値 false）は省略できます。 | 収録を開始し、`episode_id` と状態を返します。force はオペレーターの承認を受けてから使います。 |
| POST | `/api/v1/recording/stop` | — | 保存と整合性検査の処理中に `episode_id` と状態を返します。 |
| POST | `/api/v1/remote-control` | `enabled`（真偽値）です。ローカルのブラウザーセッションが必要です。 | リモート書き込み権限を更新した後の状態です。 |
| POST | `/api/v1/retarget/switch` | `method` は `config.retarget_methods` から選びます。 | 動作中の ROS2 リターゲティングプロセスを切り替えた後の状態です。 |
| POST | `/api/v1/rollouts/execute` | `certificate_id` と、省略可能な `recording: {cameras: [...]}` です。 | Real robot では 202 と `session_id`、`certificate_id`、`status: arming` を返します。 |
| POST | `/api/v1/rollouts/preflight` | `rollout` と `start_pose_rad` を指定します。`task` と `seed` は省略できます。 | 202 と `preflight_id`、状態、進捗カウンターを返します。 |
| GET, HEAD | `/api/v1/rollouts/preflight/{id}` | パスパラメーター `id` です。 | ジョブの状態と進捗です。認証済みのジョブには `certificate`、`warnings`、`facing` が入り、失敗したジョブには `error` が入ります。 |
| POST | `/api/v1/rollouts/preview` | `certificate_id` です。 | Simulation では 202 と `session_id`、`certificate_id`、`status: starting` を返します。 |
| POST | `/api/v1/session/start` | 下の表にあるセッションオプションを使います。 | セッション開始リクエストを受理した後の状態です。 |
| POST | `/api/v1/session/stop` | — | セッションとそれが管理するリソースを停止した後の状態です。 |
| POST | `/api/v1/signal-source/switch` | `source`（`teleop` または `real_robot`）です。 | 対応する場合に、リアルタイムの信号源を切り替えた後の状態です。 |
| POST | `/api/v1/snapshot` | `delay_s`（0～3600）と `label`（最大 120 文字）は省略できます。 | 予約したスナップショットとジョブ ID です。 |
| POST | `/api/v1/snapshot/cancel` | — | カウントダウン中のスナップショットを取り消した後のジョブの状態です。 |
| GET, HEAD | `/api/v1/snapshots` | — | 公開済みスナップショットとその名前、メタデータ、利用可能なファイルです。 |
| GET, HEAD | `/api/v1/snapshots/{name}` | パスパラメーター `name` または `name/file` です。 | スナップショットのメタデータ、または個別の PNG や JSON ファイルです。 |
| GET, HEAD | `/api/v1/status` | — | セッション、収録、部位、ストリーム、ディスク、最近の制御イベントを含む完全な状態スナップショットです。 |
| POST | `/api/v1/task/action` | `action`（文字列）。`params`（オブジェクト）は省略できます。 | タスクアクションの受理結果です。収録中の実行が禁止されているアクションには 409 を返します。 |
| GET, HEAD | `/api/v1/tasks/{task_id}/cells` | パスパラメーターは `task_id` です。クエリには作業台 ID の `workbench` を指定できます。 | `cells`、`panes`、`actions` と、配信するモジュールや CSS のパスです。 |
| GET, HEAD | `/api/v1/topics` | — | 現在のセッションの `topics` 配列です。各項目には `name`、`last_stamp`、`rate_hz` が入ります。実行中のセッションがない場合は空の配列を返します。 |
| GET, HEAD | `/api/v1/topics/{name}` | パスパラメーター `name` にトピック名を URL エンコードして指定します。 | 最新サンプルの `name`、`stamp`、`value` です。サンプルがない場合は HTTP 404、値を取得できない場合は HTTP 422 を返します。 |
| GET, HEAD | `/api/v1/twin/still.png` | クエリパラメーター `camera`、`workbench`、`task`、`scene` は省略できます。 | 選択したシミュレーションツインのシーンの PNG 静止画です。 |
| POST | `/api/v1/view` | `view`（メインカメラ名）です。 | メインカメラの選択後の状態です。 |
| GET, HEAD | `/aux-video` | 省略可能なクエリパラメーター `stream` です。 | WebSocket の割り当てメッセージ、または割り当て済みストリームのバイナリフレームです。 |
| GET, HEAD | `/auxiliary-panel.mjs` | — | コンソールの JavaScript モジュールです。 |
| GET, HEAD | `/camera-panel.mjs` | — | コンソールの JavaScript モジュールです。 |
| GET, HEAD | `/concept/{filename}` | このプレフィックス以下のファイル名です。 | コンソールの画像と関連リソースです。 |
| GET, HEAD | `/concept/twin-camera_3.png` | — | ツインのメイン静止画です。ツイン静止画 API と同じリソースを指す旧パスです。 |
| GET, HEAD | `/console-modes.mjs` | — | コンソールの JavaScript モジュールです。 |
| GET, HEAD | `/glove-recording.mjs` | — | コンソールの JavaScript モジュールです。 |
| GET, HEAD | `/overlay/{filename}` | このプレフィックス以下のファイル名です。 | コンソールのスタイル、フォント、表示モジュールです。 |
| GET, HEAD | `/real-camera.mjs` | — | コンソールの JavaScript モジュールです。 |
| GET, HEAD | `/session-controls.mjs` | — | コンソールの JavaScript モジュールです。 |
| GET, HEAD | `/task-cells.mjs` | — | コンソールの JavaScript モジュールです。 |
| GET, HEAD | `/tasks/{task_id}/web/{file}` | パスパラメーター `task_id` と `file` です。 | 登録済みタスクの Web ディレクトリを基準とするファイルです。 |
| GET, HEAD | `/teleop-table.mjs` | — | コンソールの JavaScript モジュールです。 |
| GET, HEAD | `/tools/{filename}` | このプレフィックス以下のファイル名です。 | 共有の Web ツールモジュールです。 |
| GET, HEAD | `/twin-panel.mjs` | — | コンソールの JavaScript モジュールです。 |
| GET, HEAD | `/video` | — | シミュレーションのメイン映像を配信する WebSocket ストリームです。 |
| GET, HEAD | `/web/{filename}` | このプレフィックス以下のファイル名です。 | レンダラーの Web リソースです。 |
