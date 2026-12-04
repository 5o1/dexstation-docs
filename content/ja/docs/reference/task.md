---
title: タスクスキーマ
weight: 60
---

# タスクスキーマ

タスクのプロファイルではスキーマ識別子 `dexhand-task-v1` を使います。物体とカメラの例は[タスクの設定を作成する](../guides/task.md)を参照してください。

## フィールド

リビジョン `391277b` の `src/dexstation/contracts/schemas/task.schema.json` から生成しています。ドット区切りのパスは入れ子のキー、`[]` はリスト内の項目のフィールド、`<key>` は設定可能なマップの項目です。**必須** は該当するオブジェクトやバリアント内での必須項目を示します。物体の形状と評価で使うフィールドは、選択したタイプに応じて変わります。

`recording` の設定例は[タスク固有のデータを収録する](../guides/recording.md#record-task-specific-data)を参照してください。

{{< source "task-fields.md" >}}
