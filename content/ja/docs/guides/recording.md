---
title: エピソードを収録して読み取る
weight: 30
---

# エピソードを収録して読み取る

## 収録して保存する

1. [シミュレーション](simulation.md)または[実機のセッション](real-robot.md)を開始します。ロボットを動かす場合は、カメラ映像とリアルタイム入力のインジケーターを確認します。実機の収録では、割り当て済みの収録用カメラからフレームが届いていることを確認します。
2. {{< control "record" >}} **Record (R)** を押します。収録欄が赤くなり、経過時間とサンプル行数が表示されます。入力状態の警告によって開始できない場合は、該当の入力を復旧させてから再試行します。
3. 収録中に起きたことを残すには、**N** を押してメモを入力し、{{< control "add-note" >}} **Add note** を押します。
4. {{< control "stop-recording" >}} **Stop recording (S)** を押します。保存中もセッションは続きます。{{< control "events-episodes" >}} **Events / episodes** を開き、新しい行の **Integrity / Void** に **Passed** が表示されるまで待ちます。その行でメモ、長さ、サンプル行数を確認します。
5. カメラの **MP4** リンクを選んでダウンロードします。**Replay** はエピソードをシミュレーションのランタイムで開きます。リプレイする前に現在のセッションを停止します。**Void** は行に無効の印を付け、ファイルを保持します。**Export LeRobot** には、指令の目標値を収録済みでエクスポート条件を満たすシミュレーションエピソードを選びます。

{{< capture "recording" "赤い収録欄と経過時間、CAM 3 を囲む赤い枠" "赤いカウンターは収録中であることを示します。" >}}

{{< capture "saved-episode" "Events / episodes に整合性検査を通過した Empty table のエピソードと camera_3 の MP4 リンクが表示されている" "保存したエピソードにはメモ、整合性検査の結果、カメラ映像へのリンクがあります。" >}}

## ファイルを探す {#find-the-files}

`DEXSTATION_DATA` で指定したデータディレクトリ、または収集データの出力先ルートを開きます。API のエピソード ID は `task~session~episode` の形式です。各要素は出力先ルート以下の 3 階層に対応します。

```text
empty/
  session-…/
    episode-000000/
      episode.json
      integrity.json
      inputs.jsonl
      events.jsonl
      workbench/
        meta.json
        steps.jsonl
      videos/
        camera_3.mp4
```

| ファイルまたはディレクトリ | 読み方 |
| --- | --- |
| `episode.json` | 形式、セッション開始時の設定、クロック、行数、メモ、`camera_videos` 配列を読み取ります。シミュレーションでは `session.stopped_by` に `web`、`session_end`、`duration_limit` などの終了理由が入ります。 |
| `integrity.json` | データを使う前にエピソード ID と `passed` を確認します。検査に失敗した場合は各項目の結果とエラーを確認します。 |
| `workbench/meta.json`、`workbench/steps.jsonl` | 収集のメタデータと 1 行ずつ保存したサンプルを読み取ります。シミュレーションの行にはロボットの状態と指令が入ります。実機の行には部位ごとの `command`、`measured`、`command_minus_measured` が入り、得られない値は `null` になります。 |
| `inputs.jsonl` | 受信した入力メッセージ、送信元のシーケンス番号、デコード結果を読み取ります。 |
| `events.jsonl` | 収録した制御イベントとペイロードを読み取ります。コンソールの **Recent control events** は現在の状態から読み取ります。 |
| `videos/<camera>.mp4` | 映像はマニフェストの対応項目と一緒に読み取ります。60 Hz でレンダリングしたシミュレーションでは、0 から始まるフレーム番号が作業台のサンプル行と対応します。マニフェストにはコーデック、解像度、タイミング、カメラ名が入ります。 |
| `task/<task-id>/` | タスクが固有のサンプルやカメラ参照を宣言している場合は、ここから読み取ります。ステップとクロックで各レイヤーのデータを対応付けます。 |
| `images/<camera>/` | 実機の観測で静止画を収録した場合は、ここに元の PNG があります。サンプル行のカメラ項目には画像パスと同じフレームのメタデータが入ります。 |

API で確認するには、`GET /api/v1/episodes?task=empty` で一覧を取得し、`GET /api/v1/episodes/{id}` で選んだエピソードのマニフェストと整合性検査の結果を読み取ります。[HTTP API](../reference/http.md#record-and-read-an-episode)を参照してください。

ダウンロードしたシミュレーション映像は次のコマンドで検査します。

```sh
ffprobe -v error -select_streams v:0 \
  -show_entries stream=codec_name,width,height,duration camera_3.mp4
```

コーデック、フレームサイズ、映像の長さが表示されます。表示されたコーデックに対応するプレーヤーで開き、映像の長さとカメラ名をエピソードのマニフェストと照合します。

## タスク固有のデータを収録する {#record-task-specific-data}

### 1. `task.json` でストリームを宣言する

[タスクプロファイル](../reference/task.md)に `recording` オブジェクトを追加します。`tabletop_cube_grasp` は次の宣言でキューブの高さと `table` カメラの映像を収録します。

```json
{
  "recording": {
    "format": "tabletop-cube-grasp-rec-v1",
    "mode": "extend",
    "topics": [
      {
        "topic": "tabletop/cube_height_m",
        "encoder": "dexstation.task_plugins.tabletop_cube_grasp:CubeHeightCsv"
      }
    ],
    "cameras": [{"name": "table", "fps": 30}]
  }
}
```

- `mode` を `extend` にすると、共通の収録内容に指定したストリームが加わります。軌跡のリプレイや LeRobot エクスポートには `extend` を使います。`replace` にすると、指定したストリームとエピソードのメタデータ、クロックのサンプル行を保存します。`recording` オブジェクトがない `empty` タスクや、`format` だけを宣言したタスクでは、共通のレコーダーを使います。
- `topics` の各項目に、プラットフォームのトピック名またはシェル形式のパターンと `encoder` を指定します。エンコーダー固有の設定は `options` に指定できます。
- `cameras` の各項目に、宣言済みカメラの名前と保存時のフレームレート `fps` を指定します。シミュレーションカメラは 1–60 FPS、割り当て済みの実機カメラは 1–30 FPS です。選択したカメラは指定のレートで収録されます。選択した実機カメラは静止画の PNG に代えて動画を収録します。
- 外部の ROS2 メッセージを収録するには、`recording` に `ros2` 配列を追加します。各項目に `topic`、インストール済みのメッセージ型 `type`、`encoder` を指定します。指定例は `{"topic":"/task/state","type":"std_msgs/msg/String","encoder":"jsonl"}` です。レコーダーはエピソードの収録中にセンサーデータ用の QoS で購読し、デコードしたメッセージをエンコーダーに渡します。

### 2. タスクプラグインから公開する

[タスクパッケージ](plugins.md)から `observe(context, observation)` をエクスポートします。組み込みのキューブタスクはキューブの姿勢から高さを取り出し、メートル単位で公開します。

```python
def observe(context, observation):
    pose = observation.object_poses.get("cube")
    if pose is not None:
        context.topics.publish("tabletop/cube_height_m", float(pose[2]))
```

`publish(topic, value, *, stamp=None)` は値をコピーします。JSON に変換できるデータか NumPy 配列を渡します。既定のタイムスタンプには直近の制御周期の `sim_time_s` とホストの `monotonic_ns` が入ります。シミュレーションのクロックが設定されるまで `sim_time_s` は null です。タスクのアクションや入力ソースのファクトリーからも `context.topics` を通じて公開できます。

### 3. エンコーダーを選択または登録する

`jsonl` はサンプルを 1 行ずつ JSON で保存し、`topic`、`stamp`、`value` を記録します。形状とデータ型が固定の数値や真偽値のサンプルには `npz` を使います。`options.chunk_size` でチャンクごとのサンプル数を指定できます。既定値は 128 です。

独自のエンコーダーには `open(episode_dir, spec)` を持つファクトリーを用意します。`write(sample)` と `close()` を持つライターを返します。ファイルは `spec.directory` 以下に書き込みます。`TopicSample` には `topic`、`value`、`stamp` が入ります。上の宣言では `module:Factory` のパスで `CubeHeightCsv` を読み込みます。短い名前を使うには、次のフックをタスクパッケージからエクスポートし、そのトピックの `encoder` を `cube_height_csv` に設定します。

```python
from dexstation.task_plugins.tabletop_cube_grasp import CubeHeightCsv


def configure_recording(context):
    context.recording.register_encoder("cube_height_csv", CubeHeightCsv)
```

### 4. 保存されたストリームを読み取る

**Simulation** で **Tabletop cube grasp** を開始します。[HTTP のトピック一覧](../reference/http.md#ルート)または MCP の [`list_topics`](../reference/mcp.md#ツール)で、ライブトピック `tabletop/cube_height_m` が表示されることを確認します。最新のサンプルを読むには、`GET /api/v1/topics/tabletop%2Fcube_height_m` を使うか、`{"name":"tabletop/cube_height_m"}` を渡して `read_topic` を呼び出します。

エピソードを[収録して保存](#収録して保存する)し、`tabletop_cube_grasp/` 以下のエピソードディレクトリを開きます。`streams/` 以下のディレクトリには宣言順に番号が付き、プラットフォームのトピックが ROS2 トピックより先に並びます。この例では `streams/000/cube_height.csv` に `sim_time_s`、`monotonic_ns`、`height_m` を書き込みます。`jsonl` エンコーダーは各ストリームのディレクトリに `samples.jsonl` を書き込みます。`npz` エンコーダーは番号付きの `.npz` チャンクを書き込みます。

収録したカメラのファイルは `episode.json` の `camera_videos` で確認します。`integrity.json` の `task_streams` では、各ストリームのディレクトリ、書き込んだサンプル数と欠落したサンプル数、エンコーダーや ROS2 のエラーを確認します。
