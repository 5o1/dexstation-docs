---
title: サイト設定
weight: 40
---

# サイト設定

サイトファイルは、デプロイごとの設定を記述する JSON オブジェクトです。`DEXSTATION_SITE_CONFIG` にファイルのパスを設定し、編集後はサービスを再起動します。ローダーはファイルの内容を既定の設定に再帰的にマージしてから検証します。`DEXSTATION_WORKSPACE` と `DEXSTATION_DATA` は、ワークスペースとデータの場所を上書きします。セッションに適用される既定値は `GET /api/v1/config` で確認します。

次の例ではデータディレクトリ、ローカルの作業台定義ディレクトリ、ラスタライズしたメイン映像を設定します。データパスをご自身の環境に合わせます。

```json
{
  "data_root": "/path/to/recordings",
  "workbenches": {"extra_root": "benches"},
  "operator": {
    "main_view_renderer": {"renderer": "raster"}
  },
  "collection": {"task": "empty"}
}
```

## フィールド

リビジョン `1ef9035` の `src/dexstation/contracts/schemas/site.schema.json` から生成しています。ドット区切りのパスは入れ子のキー、`<key>` は設定可能なマップの項目です。**必須** は、親オブジェクトを指定した場合にその中で必須となる項目です。プロセスと機器の設定はキーと型で示しています。

{{< source "site-fields.md" >}}
