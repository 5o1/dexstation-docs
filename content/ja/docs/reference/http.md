---
title: HTTP API
weight: 10
---

# HTTP API

サービスのループバック URL または転送したポートを使って呼び出します。API のルートは `/api/v1` から始まります。このページの例ではポート `18880` を使います。

- POST では `Content-Type: application/json` と、空でない `X-Dexstation-Client` ヘッダーを指定します。本文にフィールドがないルートには `{}` を送ります。`Origin` を送る場合は、リクエストのスキームとホストに合わせます。
- サービスは既定でリモートからの書き込みを受け付けます。`--disable-remote-control` を使う場合、書き込みにはローカルの Web セッションが必要です。`/api/v1/remote-control` にも同じセッションが必要です。
- JSON の応答には `state` と `safety` が含まれることがあります。開始、収録停止、機器操作のリクエストが受理されたら、`GET /api/v1/status` で処理の完了を確認します。400（検証）、403（権限）、409（競合または未準備）、503（サービス利用不可）では、エラー応答の `error_code` と `message` を確認します。

## ルート

メソッドとパスの列は、公開リビジョン `1ef9035` の `tests/fixtures/golden/routes.json` に基づきます。入力と結果は `src/dexstation/server/app.py` のルート登録と `server/handlers/` 内のハンドラーに基づきます。GET ルートには HEAD も自動で登録されます。WebSocket のハンドシェイクには GET を使います。

{{< source "http-routes.md" >}}

## セッション開始時のオプション

| フィールド | 意味 |
| --- | --- |
| `workbench`、`task` | 作業台とタスクの ID です。シミュレーションの開始時には、プロファイルのパスも指定できます。 |
| `source`、`backend` | 入力ソースとバックエンドの識別子です。モードと作業台に対応する値は `/config` を読み取って確認します。 |
| `seed` | シーンのランダム化用の非負整数です。省略できます。 |
| `scene_variant` | 収集には `full`、収録を無効にしてデバッグするには `free-space` を使います。 |
| `clock` | 入力ソースが提供するシミュレーションのクロック方式です。`config.session_option_declarations.clock` にある値を使います。 |
| `duration_s` | セッションの長さを秒単位の正数で指定します。省略できます。受理された設定では `duration` に対応します。無制限にするには `null` を使います。 |
| `rate_hz` | 観測の頻度を正の整数で指定します。レンダリング映像と同期させるには、設定済みの収録レートを使います。 |
| `replay`、`loop_replay` | サービスホスト上のリプレイ入力のパスと、対応している場合のループ再生の指定です。 |
| `episode` | 保存済みのエピソード ID です。サービスは収録データからリプレイの入力とセッション設定を求めます。 |
| `ros_topic_prefix` | ROS2 の購読トピックのプレフィックスです。 |
| `arm_startup` | `spec`、`first_command`、`none` のいずれかです。 |
| `motion_profile` | `auto`、`station`、`legacy`、または対応するプロファイルです。 |
| `retarget` | `config.retarget_methods` に含まれる方式です。 |
| `diagnostics` | 範囲を限定したセッション診断を有効にする真偽値です。 |
| `task_options` | タスクが宣言したオプション値のオブジェクトです。選択したモードと入力ソースは各宣言に一致させます。適用対象のオプションを省略すると、宣言の既定値を使います。 |

`starting`、`running`、`stopping` の間は、`status.session_options` に現在のセッションで受理された設定が入ります。セッション終了後は `null` になります。

## シミュレーションを開始・停止する {#start-and-stop-a-simulation}

書き込み用のヘッダーを送る補助関数を定義します。

```sh
api=http://127.0.0.1:18880/api/v1
post() {
  curl -fsS -H 'Content-Type: application/json' \
    -H 'X-Dexstation-Client: shell' --data "$2" "$api/$1"
}

post session/start '{
  "workbench":"ar5_08_g20_bench_bimanual",
  "task":"empty",
  "source":"udp",
  "backend":"sapien"
}' | jq '.state | {mode, session_state}'
```

コントローラーの起動中は、以下のような状態が返ります。

```json
{"mode": "simulation", "session_state": "starting"}
```

状態が `running` になるまで確認します。終了するには `post session/stop '{}'` を実行します。

## エピソードを収録して読み取る {#record-and-read-an-episode}

実行中のシミュレーションで、上の補助関数を使って次のコマンドを実行します。

```sh
episode=$(post recording/start '{"note":"Empty table reference"}' | jq -er .episode_id)
# Collect a few seconds of data before saving.
post recording/stop '{}' | jq '{episode_id}'
curl -fsS "$api/episodes/$episode" | jq '{id, voided, integrity: .integrity.state}'
```

整合性検査の結果が `passed` または `failed` になるまで、エピソードを GET で確認します。以下は保存済みシミュレーションの応答から必要なフィールドを抜き出した例です。ID はサンプル値です。

```json
{
  "id": "empty~session-20261204-054911-666511~episode-000000",
  "voided": false,
  "integrity": "passed"
}
```

宣言したメインカメラの映像を取得するには、`curl -fS "$api/episodes/$episode/video/camera_3" -o camera_3.mp4` を実行します。出力先の構成は[エピソードのファイル](../guides/recording.md#find-the-files)を参照してください。

## 映像ストリーム

アクティブなシミュレーションのメイン映像には `/video` で WebSocket 接続します。補助ビューの場合は `/aux-video` に接続し、購読内容を JSON テキストで送ります。

```json
{"views":["table"],"sizes":{"table":[960,540]}}
```

バイナリパケットは、ビッグエンディアンの 4 バイトで表したメタデータの長さで始まります。その長さの UTF-8 JSON と、エンコード済みの H.264 チャンクが続きます。メタデータには `codec`、`width`、`height`、`frame_id`、`key` フラグがあります。キーフレームからデコードを始めます。

ワーカーは割り当て情報を返します。情報には `type: "allocation"`、`revision`、`streams` が入ります。各ストリームには不透明な `id`、接続先の `path`、対応ビューの `views`、アトラスとタイルの座標があります。バイナリ映像を受け取るにはそのパスに接続します。割り当てが変わったら接続し直します。購読を解除するには `{"views":[]}` を送ります。

共通の画面状態は[イベントストリーム](events.md)で取得します。操作と認証の手順は[認証済みロールアウト](../guides/rollouts.md)を参照してください。
