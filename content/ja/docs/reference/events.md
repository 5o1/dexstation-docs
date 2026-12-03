---
title: イベントストリーム
weight: 20
---

# イベントストリーム

`GET /api/v1/events` は Server-Sent Events（SSE）のストリームを開きます。名前を指定していない各 `message` には、状態のスナップショット全体が JSON として入ります。サービスは約 50 ms ごとにスナップショットを送信します。メッセージの区切りは空行です。

```sh
curl -N http://127.0.0.1:18880/api/v1/events
```

次の例は、1 メッセージからセッションのフィールドを抜き出したものです。

```text
data: {"mode":"simulation","session_state":"running","revision":1}

```

dexstation が配信するページでは `EventSource` を使います。

```js
const stream = new EventSource('/api/v1/events');
stream.onmessage = ({data}) => {
  const {session_state, recording_status} = JSON.parse(data);
  console.log(session_state, recording_status?.state);
};
```

| フィールド | 用途 |
| --- | --- |
| `mode`、`capabilities`、`session_state`、`session_id` | 現在のモード、利用可能なアクション、コントローラーの状態を確認します。 |
| `session_options` | 現在のセッションで受理された設定を表示します。 |
| `recording_status`、`episode_id`、`integrity` | 収録と読み戻しを追跡します。エピソード ID で整合性検査の結果を照合します。 |
| `parts`、`takeover`、`input_health` | 部位ごとの動作と追従、入力の新しさを確認します。 |
| `recent_control_events` | 保持件数に上限がある最近の指令一覧を読み取ります。各項目には `wall_time_ns`、`operation`、`client`、`parameters` が入ります。 |
| `revision` | このサービスプロセス内で制御イベントを数えます。複数の状態スナップショットが同じリビジョンになる場合があります。 |
| `stream`、`disk`、`scene_snapshot` | ストリームの指標、ストレージの状態、スナップショットの進捗を表示します。 |

再接続後は、次の完全なスナップショットか `GET /api/v1/status` で状態を更新します。エピソードに保存されたイベントログは `events.jsonl` を読み取ります。

ストリームを配信するハンドラーは `server/handlers/status.py` にあります。SSE と HTTP が使う状態は `server/handlers/state.py` で組み立てます。
