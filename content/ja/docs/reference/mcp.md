---
title: MCP ツール
weight: 30
---

# MCP ツール

Model Context Protocol（MCP）アダプターは、HTTP サービスを標準入出力経由のツールとして公開します。最初に dexstation を起動します。そのソースディレクトリで、独立した Python 環境に MCP の追加依存関係をインストールします。

```sh
python -m pip install '.[mcp]'
python -m dexstation.mcp --url http://127.0.0.1:18880
```

MCP クライアントがその環境の Python インタープリターを起動するように設定します。クライアントが `mcpServers` でサービスを設定する場合は、次のエントリーを使います。

```json
{
  "mcpServers": {
    "dexstation": {
      "type": "stdio",
      "command": "/path/to/venv/bin/python",
      "args": ["-m", "dexstation.mcp", "--url", "http://127.0.0.1:18880"]
    }
  }
}
```

## ツール

**両モード**は `simulation` と `real_robot` を表します。`read` はサービスの状態や保存済みリソースを読み取るツールです。`sim_write` はソフトウェアのジョブを開始、変更します。`hardware` はワークステーションの機器や実機セッションを操作します。

ツール名、入力、モード、操作種別は `src/dexstation/mcp/server.py` の `TOOLS` 宣言に基づきます。結果の列は対応するアダプターメソッドに基づきます。

{{< source "mcp-tools.md" >}}

## リクエストと結果

MCP の `tools/call` リクエストには `name` と `arguments` を指定します。まずは状態を読み取ってみます。

```json
{
  "name": "status",
  "arguments": {"fields": ["mode", "session_state"]}
}
```

ツールは JSON の結果をテキストブロックに入れて返します。

```json
{
  "content": [
    {"type": "text", "text": "{\"mode\": \"simulation\", \"session_state\": \"idle\"}"}
  ],
  "isError": false
}
```

設定済みのシミュレーション作業台で **Empty table** を開始するには、以下の引数で `start_sim_session` を呼び出します。

```json
{"source": "udp", "task": "empty"}
```

セッションが実行中になるまで `status` を読み取ります。終了するには `{}` を渡して `stop_session` を呼び出します。作業台の一覧は `{"section":"workbenches"}` を渡して `config` で読み取ります。

- `recent_events` は既定で最新の 20 件を返します。空のリストを取得するには `{"n":0}` を渡します。
- `sim_snapshot` はレンダリングを開始し、公開を待ちます。`{"cameras":["camera_3"]}` を渡すと、そのカメラの PNG だけを返します。クライアント側の呼び出しには 240 秒以上のタイムアウトを設けます。アダプターがタイムアウトしたら `list_snapshots` で公開状況を確認します。
- 割り当て済み実機カメラについては、`list_cameras` で `camera_start` に渡す USB ポートを確認します。ライブ表示を開始してから `camera_snapshot` を呼び出します。現在のプレビューまたは保存済みの写真を読むには `camera_frame` を使います。
- モードが一致しないときは `mode`、許可された `modes`、`tool`、`performed: false` が返ります。HTTP エラーや通信エラーでは、`isError: true` とプラットフォームのペイロードまたは `adapter_transport_error` が返ります。通信エラー後に書き込みを再試行する前に状態を確認します。
