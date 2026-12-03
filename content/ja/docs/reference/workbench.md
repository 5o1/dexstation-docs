---
title: 作業台スキーマ
weight: 50
---

# 作業台スキーマ

作業台の宣言では、解決済みの作業台プロファイルを選んで変更します。ソースの宣言と最初に使える定義例は[作業台の設定ガイド](../guides/workbench.md)にあります。

| 宣言のフィールド | 意味 |
| --- | --- |
| `id`、`title`、`version` | 一意の小文字識別子、コンソールのタイトル、リビジョン文字列です。 |
| `extends` | 親の作業台 ID です。ルートの作業台は `null` を指定します。 |
| `modes` | モード ID の一覧です。子の作業台で省略すると親のモードを継承します。 |
| `profile` | インラインのプロファイル変更、またはファイルの相対パスです。 |
| `remove` | セクションパスに、取り除く項目名を対応付けるマップです。 |

## 解決済みプロファイルのフィールド

リビジョン `1ef9035` の `src/dexstation/contracts/schemas/workbench.schema.json` から生成しています。ドット区切りのパスは入れ子のキー、`[]` はリスト内の項目のフィールド、`<key>` は設定可能なマップの項目です。**必須** は該当するオブジェクトやバリアント内での必須項目を示します。

{{< source "workbench-fields.md" >}}

## カメラの項目 {#camera-entries}

作業台とタスクの `cameras` 配列には、どちらも `src/dexstation/contracts/schemas/camera.schema.json` を使います。カメラで利用するビューに応じて、実機用とシミュレーション用のフィールドを設定します。

{{< source "camera-fields.md" >}}
