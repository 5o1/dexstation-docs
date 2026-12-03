| フィールド | 型または値 | 必須 | 制約 | 説明 |
| --- | --- | --- | --- | --- |
| `workspace` | 文字列 | — |  | ワークスペースのパスです。空欄にすると既存のディレクトリ構成を使います。 |
| `conda_executable` | 文字列 | — |  | ワークステーションの起動スクリプトに渡す Conda 実行ファイルです。 |
| `simulation` | オブジェクト | — |  | シミュレーションの設定です。 |
| `simulation.python` | 文字列 | — |  | シミュレーターのインタープリターのパスです。空欄にするとワークスペースのものを使います。 |
| `simulation.resources` | 文字列 | — |  | タスクのリソースルートです。空欄にするとワークスペースを使います。 |
| `physics` | オブジェクト | — |  | データ収集用のネイティブ物理エンジンの設定です。 |
| `physics.cpu_workers` | 整数 | — | 最小値 `0` | PhysX の CPU ディスパッチャーのワーカー数です。0 にすると呼び出し元のスレッドで物理演算を行います。 |
| `compute` | オブジェクト | — |  | 計算環境の設定です。 |
| `compute.ssh_profile` | 文字列 | — |  | シェルの設定解決処理が出力する、リモート計算用の SSH プロファイルです。 |
| `compute.remote_code` | 文字列 | — |  | シェルの設定解決処理が出力する、リモート側のチェックアウト先です。 |
| `compute.python` | 文字列 | — | 非推奨 | 旧バージョンとの互換性を保つフィールドです。 |
| `compute.cuda_visible_devices` | 文字列 | — |  | プロセス側で未設定の場合に適用する CUDA デバイスマスクです。 |
| `compute.render_device` | 文字列 | — |  | 子プロセスに渡すレンダリングデバイスの指定です。 |
| `station` | オブジェクト | — |  | ワークステーションの設定です。 |
| `station.ssh_profile` | 文字列 | — | 非推奨 | 旧バージョンとの互換性を保つフィールドです。 |
| `station.home` | 文字列 | — | 非推奨 | 旧バージョンとの互換性を保つフィールドです。 |
| `station.workspace` | 文字列 | — | 非推奨 | 旧バージョンとの互換性を保つフィールドです。 |
| `station.data_root` | 文字列 | — |  | ワークステーションのデータルートです。空欄にすると既存のディレクトリ構成を使います。 |
| `station.camera_root` | 文字列 | — | 非推奨 | 旧バージョンとの互換性を保つフィールドです。 |
| `station.estop_script` | 文字列 | — |  | コンソールに表示されるワークステーションの非常停止スクリプトのパスです。 |
| `station.ros_setup` | 文字列 | — |  | ネイティブドライバーと旧 Python ランタイム用のシステム側 Humble セットアップです。 |
| `station.python` | 文字列 | — |  | ROS カメラと収録に使う Python インタープリターです。 |
| `station.conda_setup` | 文字列 | — |  | ワークステーションの Python ランタイムで使う Conda のシェルフックです。 |
| `station.conda_prefix` | 文字列 | — |  | ワークステーションの Python プロセスで使う Conda プレフィックスです。空欄にすると旧ランタイムを使います。 |
| `station.ros_overlay` | 文字列 | — |  | Conda Python と RoboStack Humble 向けにビルドした colcon のインストール先です。 |
| `station.input_source` | 文字列 | — |  | 独立したミラーの構築に使う入力ソースのチェックアウト先です。 |
| `station.input_mirror` | 文字列 | — |  | 独立した ROS 入力ミラーのパスです。 |
| `station.can_roles` | オブジェクト | — |  | ワークステーションの CAN ロール設定です。 |
| `station.can_roles.linkerta` | オブジェクト | — |  | LinkerTa の CAN ロール設定です。 |
| `station.can_roles.linkerta.usb_path` | 文字列 | — |  | LinkerTa の CAN インターフェースを特定するための USB トポロジーのサフィックスです。 |
| `station.can_roles.linkerta.interface` | 文字列 | — |  | LinkerTa の CAN インターフェースを明示指定します。空欄にすると USB パスを使います。 |
| `station.can_roles.<key>` | オブジェクト | — |  | LinkerTa の CAN ロール設定です。 |
| `station.can_roles.<key>.usb_path` | 文字列 | — |  | LinkerTa の CAN インターフェースを特定するための USB トポロジーのサフィックスです。 |
| `station.can_roles.<key>.interface` | 文字列 | — |  | LinkerTa の CAN インターフェースを明示指定します。空欄にすると USB パスを使います。 |
| `station.input_log_root` | 文字列 | — |  | 入力プロセスのログのルートディレクトリです。 |
| `station.retarget_python` | 文字列 | — |  | 入力のリターゲティングプロセスで使うインタープリターです。 |
| `station.left_arm_ip` | 文字列 | — | 非推奨 | 旧バージョンとの互換性を保つフィールドです。 |
| `station.right_arm_ip` | 文字列 | — | 非推奨 | 旧バージョンとの互換性を保つフィールドです。 |
| `station.left_local_ip` | 文字列 | — | 非推奨 | 旧バージョンとの互換性を保つフィールドです。 |
| `station.right_local_ip` | 文字列 | — | 非推奨 | 旧バージョンとの互換性を保つフィールドです。 |
| `station.left_can` | 文字列 | — | 非推奨 | 旧バージョンとの互換性を保つフィールドです。 |
| `station.right_can` | 文字列 | — | 非推奨 | 旧バージョンとの互換性を保つフィールドです。 |
| `station.hand_joint` | 文字列 | — | 非推奨 | 旧バージョンとの互換性を保つフィールドです。 |
| `camera` | オブジェクト | — |  | カメラの設定です。 |
| `camera.usb_ports` | オブジェクト | — |  | ホストの USB ポートでカメラの役割を指定します。同じポートのカメラを交換しても設定を引き継ぎます。 |
| `camera.usb_ports.camera_1` | 文字列 | — | パターン `"^$\|^[1-9][0-9]*-[1-9][0-9]*(\\.[1-9][0-9]*)*$"` | ホストの USB ポートのパスです。/sys/bus/usb/devices 以下に表示される USB 機器のパス要素を使います。 |
| `camera.usb_ports.camera_2` | 文字列 | — | パターン `"^$\|^[1-9][0-9]*-[1-9][0-9]*(\\.[1-9][0-9]*)*$"` | ホストの USB ポートのパスです。/sys/bus/usb/devices 以下に表示される USB 機器のパス要素を使います。 |
| `camera.usb_ports.camera_3` | 文字列 | — | パターン `"^$\|^[1-9][0-9]*-[1-9][0-9]*(\\.[1-9][0-9]*)*$"` | ホストの USB ポートのパスです。/sys/bus/usb/devices 以下に表示される USB 機器のパス要素を使います。 |
| `camera.usb_ports.<key>` | 文字列 | — | パターン `"^$\|^[1-9][0-9]*-[1-9][0-9]*(\\.[1-9][0-9]*)*$"` | ホストの USB ポートのパスです。/sys/bus/usb/devices 以下に表示される USB 機器のパス要素を使います。 |
| `camera.width` | 整数 | — | 非推奨 | 旧バージョンとの互換性を保つフィールドです。 |
| `camera.height` | 整数 | — | 非推奨 | 旧バージョンとの互換性を保つフィールドです。 |
| `camera.port` | 整数 | — | 非推奨 | 旧バージョンとの互換性を保つフィールドです。 |
| `camera.tunnel_port` | 整数 | — | 非推奨 | 旧バージョンとの互換性を保つフィールドです。 |
| `camera.remote_port` | 整数 | — | 非推奨 | 旧バージョンとの互換性を保つフィールドです。 |
| `camera.ros_domain_id` | 整数 | — |  | カメラプロセスで使う ROS ドメインです。 |
| `camera.ego_web_script` | 文字列 | — |  | 既存の RGB-D Web 収録ツールのパスです。 |
| `udp` | オブジェクト | — |  | UDP の設定です。 |
| `udp.bind_host` | 文字列 | — |  | データ収集用 UDP ソケットの受信バインド先アドレスです。 |
| `udp.peer_host` | 文字列 | — |  | UDP の転送先アドレスです。 |
| `udp.source_host` | 文字列 | — | 非推奨 | 旧バージョンとの互換性を保つフィールドです。 |
| `udp.port` | 整数 | — |  | 収集と転送に使う UDP ポートです。 |
| `udp.allow_sources` | 文字列の配列 | — |  | 許可する UDP 送信元アドレスです。空欄にすると送信元フィルターは未設定のままになります。 |
| `operator` | オブジェクト | — |  | オペレーター画面の設定です。 |
| `operator.aux_min_fps` | 整数 | — | 最小値 `0`, 最大値 `60` | 購読中の各シミュレーション補助ビューの最低更新頻度です。各ビューの指定 FPS を上限とします。正の値を指定すると、次のメインフレームが遅れる場合があります。 |
| `operator.main_view_renderer` | オブジェクト | — |  | シミュレーションのメイン操作映像用のレンダラーです。サンプリング、ノイズ除去、深度の設定は RT に適用されます。 |
| `operator.main_view_renderer.renderer` | `"raster"`, `"rt"` | — |  |  |
| `operator.main_view_renderer.samples_per_pixel` | 整数 | — | 最小値 `1` |  |
| `operator.main_view_renderer.denoiser` | `"none"`, `"oidn"`, `"optix"` | — |  |  |
| `operator.main_view_renderer.path_depth` | 整数 | — | 最小値 `1` |  |
| `operator.bind_host` | 文字列 | — |  | オペレーター用 HTTP サーバーのバインド先アドレスです。 |
| `operator.port` | 整数 | — |  | オペレーター用 HTTP サーバーのポートです。 |
| `operator.browser_url` | 文字列 | — | 非推奨 | 旧バージョンとの互換性を保つフィールドです。 |
| `operator.debug_url` | 文字列 | — | 非推奨 | 旧バージョンとの互換性を保つフィールドです。 |
| `network` | オブジェクト | — |  | ネットワークの設定です。 |
| `network.proxy_url` | 文字列 | — | 非推奨 | 旧バージョンとの互換性を保つフィールドです。 |
| `snapshots` | オブジェクト | — |  | スナップショットの設定です。 |
| `snapshots.delay_s` | 数値 | — |  | スナップショットの既定カウントダウン時間です。単位は秒です。 |
| `snapshots.width` | 整数 | — |  | スナップショット画像の幅です。単位はピクセルです。 |
| `snapshots.height` | 整数 | — |  | スナップショット画像の高さです。単位はピクセルです。 |
| `snapshots.max_bytes` | 整数 | — |  | スナップショット応答の最大バイト数です。 |
| `collection` | オブジェクト | — |  | データ収集の設定です。 |
| `collection.motion_profile` | 文字列 | — |  | 収集に使う関節動作プロファイルを指定します。 |
| `collection.backend` | 文字列 | — |  | データ収集コンソールの既定バックエンドです。 |
| `collection.source` | 文字列 | — |  | データ収集コンソールの既定入力ソースです。 |
| `collection.scene_variant` | 文字列 | — | 非推奨 | 旧バージョンとの互換性を保つフィールドです。 |
| `collection.duration` | 数値 または null | — |  | セッションの既定の長さです。単位は秒です。null の場合は長さを指定しません。 |
| `collection.rate_hz` | 整数 | — |  | 収集の既定指令レートです。単位は Hz です。 |
| `collection.loop_replay` | 真偽値 | — |  | 既定でリプレイを繰り返すかどうかです。 |
| `collection.replay` | 文字列 | — |  | リプレイに使う既定の収録パスです。 |
| `collection.replay_files` | 任意の型の配列 | — |  | データ収集コンソールに表示するリプレイの項目です。 |
| `collection.ros_topic_prefix` | 文字列 | — |  | ROS の購読トピックのプレフィックスです。 |
| `collection.output_root` | 文字列 | — | 非推奨 | 旧バージョンとの互換性を保つフィールドです。 |
| `collection.export_python` | 文字列 | — |  | エクスポートに使うインタープリターです。空欄にするとワークスペースのデータツール用のものを使います。 |
| `collection.workbench` | 文字列 | — |  | 作業台の既定プロファイルの識別子です。 |
| `collection.task` | 文字列 | — |  | タスクの既定プロファイルの識別子です。 |
| `collection.idle_timeout_s` | 数値 | — |  | セッションのアイドルタイムアウトです。単位は秒です。 |
| `collection.resource_root` | 文字列 または null | — |  | タスクのリソースルートを明示指定します。null の場合は既存のリソース解決処理を使います。 |
| `collection.arm_startup` | 文字列 | — |  | シミュレーションでアームを起動するときの制限方式を指定します。 |
| `collection.glove_prompt_language` | `"en"`, `"zh"` | — |  | グローブの収録手順で表示する案内の言語です。 |
| `deploy` | オブジェクト | — |  | デプロイの設定です。 |
| `deploy.ssh_profile` | 文字列 | — | 非推奨 | 旧バージョンとの互換性を保つフィールドです。 |
| `deploy.remote_dir` | 文字列 | — | 非推奨 | 旧バージョンとの互換性を保つフィールドです。 |
| `deploy.repository` | 文字列 | — | 非推奨 | 旧バージョンとの互換性を保つフィールドです。 |
| `workbenches` | オブジェクト | — |  |  |
| `workbenches.extra_root` | 文字列 | — |  | 作業台のプリセット宣言を置くローカルディレクトリです。 |
| `real_robot` | オブジェクト | — |  | 実機の設定です。 |
| `real_robot.observations` | オブジェクト | — |  |  |
| `real_robot.observations.<key>` | オブジェクト | — |  |  |
| `real_robot.observations.<key>.device` | 文字列 | はい | 最小の長さ `1` |  |
| `real_robot.task_objects` | オブジェクト | — |  | タスクと物体をキーとする姿勢レコードまたは JSON ファイルのパスです。実測シーンを構成するときに検証します。 |
| `real_robot.task_objects.<key>` | オブジェクト | — |  |  |
| `real_robot.task_objects.<key>.<key>` | 任意の型 | — |  |  |
| `real_robot.rollouts` | オブジェクト | — |  |  |
| `real_robot.rollouts.settle_margin_ms` | 整数 | — | 最小値 `200` |  |
| `real_robot.rollouts.deadband_ambiguity_band_deg` | 数値 | — | 下限値（含まない） `0` |  |
| `real_robot.rollouts.start_tolerance_deg` | 数値 | — | 最大値 `0.03`, 下限値（含まない） `0` |  |
| `real_robot.workbench` | 文字列 | — |  | 実機モードとそのプリセットで使う物理作業台の ID です。 |
| `real_robot.twin_stills_dir` | 文字列 | — |  | 実測データを使ったツインのプレビュー用ランタイムディレクトリです。 |
| `real_robot.arm_observer` | 文字列 | — |  | ワークステーションで姿勢を 1 回測定する任意指定の監視プログラムです。 |
| `real_robot.watchdog_run_dir` | 文字列 | — |  | ウォッチドッグのソケットとログを置くランタイムディレクトリです。 |
| `real_robot.left_local_ip` | 文字列 | — |  | 共有のローカルインターフェースアドレスの左側用上書き値です。 |
| `real_robot.right_local_ip` | 文字列 | — |  | 共有のローカルインターフェースアドレスの右側用上書き値です。 |
| `real_robot.arm_writer` | 文字列 | — |  | 実機バックエンド用のネイティブ dexstation-arm-writer 実行ファイルのパスです。 |
| `real_robot.arm_writer_config` | 文字列 | — |  | ネイティブのアーム指令書き込みプログラム用 JSON 設定のパスです。省略できます。 |
| `real_robot.stage` | `"shadow"`, `"active"` | — |  | 実機バックエンドのロールアウト段階です。省略時は shadow を使います。active を使うには所有者の個別の承認が必要です。 |
| `real_robot.left_arm_ip` | 文字列 | — |  | 左アームのコントローラーのアドレスです。 |
| `real_robot.right_arm_ip` | 文字列 | — |  | 右アームのコントローラーのアドレスです。 |
| `real_robot.local_ip` | 文字列 | — |  | アーム状態読み取りプログラムが使うローカルインターフェースのアドレスです。 |
| `real_robot.arm_reader` | 文字列 | — |  | ネイティブのアーム状態読み取りプログラムの実行ファイルのパスです。 |
| `real_robot.arm_rate_hz` | 数値 | — |  | アームの状態を配信する頻度です。単位は Hz です。 |
| `real_robot.hand_rate_hz` | 数値 | — |  | ハンドの状態を配信する頻度です。単位は Hz です。 |
| `web` | オブジェクト | — |  |  |
| `web.pane_weights` | オブジェクト | — |  | 既知のペイン ID ごとにグリッドの重みを上書きします。未知の ID を指定すると起動に失敗します。 |
| `web.pane_weights.<key>` | 整数 | — |  |  |
| `services` | オブジェクト | — |  |  |
| `services.bootstrap` | 文字列 | — |  | module:callable で明示指定するサービス構成のエントリーです。省略できます。プラグイン検出グループから独立しています。 |
| `data_root` | 文字列 | — |  | データ収集の共通ルートディレクトリです。環境変数の設定が優先されます。 |
| `input_example` | オブジェクト | — |  |  |
| `input_example.log_root` | 文字列 | — |  |  |
| `input_example.python` | 文字列 | — |  |  |
| `input_example.ros_setup` | 文字列 | — |  |  |
| `input_example.ros_environment` | 文字列 | — |  |  |
| `input_example.ros_domain_id` | 整数 | — | 最小値 `0`, 最大値 `232` |  |
