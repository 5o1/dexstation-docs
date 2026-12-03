---
title: 作業台の設定を作成する
weight: 40
---

# 作業台の設定を作成する

既存の定義を継承する宣言から始めます。AR5 / G20 の例では、参照用の AR5 / L25 作業台を継承し、プロファイルを適用して治具を 1 つ取り除きます。

{{< source "ar5-g20-declaration.json" "json" >}}

この宣言は `src/dexstation/examples/ar5_g20/data/ar5_08_g20_bench_bimanual.workbench.json` にあります。

1. サイトファイルの `workbenches.extra_root` に、ローカル定義を置くディレクトリを設定します。相対パスはサイトファイルがあるディレクトリを基準にします。`benches/training_bench.workbench.json` などのファイルを追加し、一意の小文字 ID を割り当てます。

   ```json
   {
     "id": "training_bench",
     "title": "Training bench",
     "version": "1",
     "extends": "ar5_08_g20_bench_bimanual",
     "modes": ["simulation"]
   }
   ```

   `GET /api/v1/config` の一覧に `training_bench` と継承元の作業台が表示されます。コンソールの **Simulation** モードには **Training bench** が表示されます。
2. 必要な変更をプロファイルに追加します。`profile` にはインラインオブジェクトか、宣言ファイルを基準とする JSON ファイルの相対パスを指定します。作業面と治具は `geometry`、名前付き座標系は `frames`、モデルと取付位置は `robots`、ビューは `cameras` で指定します。`calibration`、`limits`、`takeover` にはそれぞれ対応する設定ファイルを指定します。
3. 参照ファイルをプロファイルと同じ場所に置くか、共有モデルリソースを `workspace://assets/…` で参照します。位置と姿勢を表す 7 要素のベクトルには、メートル単位の XYZ と WXYZ 順のクォータニオンを格納します。カメラや治具などの名前付きコレクションを更新するときは、同じ `name` の項目をすべてのフィールドとともに指定します。項目を削除するには、セクションパスをキーとする `remove` に項目名を指定します。セクションと必須フィールドは[解決済みプロファイルのスキーマ](../reference/workbench.md)を参照してください。
4. dexstation をインストールし、サイトファイルを選択した環境で、有効な設定を確認します。

   ```sh
   python -c 'from dexstation.profiles.compose import load_workbench; p = load_workbench("training_bench"); print(p["manifest"]["name"], [c["name"] for c in p["cameras"]])'
   ```

   解決済みマニフェスト名とカメラ名が表示されます。ローダーはマージ後のスキーマ、プロファイルのダイジェスト、機構パラメーター、参照先のキャリブレーションファイルを検証します。
5. **Training bench** と **Empty table** を選び、[シミュレーションを開始](simulation.md)します。作業台の形状、ロボットの配置、カメラ映像が定義と一致するか確認します。配置を詳しく確認するには **Table top view** とシーンのスナップショットを使います。

継承元の作業台を許可するタスクは、選択中のモードで実行できる継承先にも適用されます。**Real robot** で選ぶ作業台は、設定済みの実機作業台と一致するか、それを継承している必要があります。使用前に機器の立ち上げ手順に従い、実機のキャリブレーションと動作制限を選択して検証します。
