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
