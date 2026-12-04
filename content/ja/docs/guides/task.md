---
title: タスクの設定を作成する
weight: 50
---

# タスクの設定を作成する

**Empty table** はタスク固有の物体とアクションを持たないプロファイルです。**Tabletop cube grasp** は剛体、観測、フィードバック用セル、リセット操作を追加します。`src/dexstation/task_plugins/` 以下にある各タスクの `data/task.json` を出発点にします。

{{< capture "tabletop-cube" "Tabletop cube grasp の CAM 3 にキューブが映り、グリッドの下に Result、Height、Reset cube が並んでいる" "キューブは CAM 3 に、タスクのセルはグリッドの下に表示されます。" >}}

1. `tabletop_cube_grasp/data/task.json` をタスクのディレクトリにコピーします。`schema` を `dexhand-task-v1` にし、一意の `id`、`title`、`version` を指定します。対応する作業台の ID を列挙します。対応する作業台をすべて許可する場合は `workbenches` を空の配列にします。オンラインシミュレーション用の `backends.sapien` を残します。`recording.format` でタスクレイヤーを識別し、`recording.mode` で[収録するストリームを選択](recording.md#record-task-specific-data)します。
2. `objects` に物体を定義します。名前付き座標系に対する配置を指定し、衝突を許す物体を定義します。ソースにあるキューブの例を以下に示します。`half_extents` で一辺を 5 cm に設定しています。ランダム化前は、`table_top` からの姿勢によって底面が作業面に接します。

   {{< source "cube-object.json" "json" >}}

3. 観測項目とアクションを宣言します。キューブのタスクは `cube_pose` と `cube_contact` を出力します。評価器 `object_lifted` は `height_m: 0.1` と `hold_s: 1.0` を使います。`reset` は `resample_objects` を使い、`while_recording` を `forbidden` に設定します。`controls` セルに **Reset cube** とショートカット **T** が割り当てられ、`values` セルは **Height** を、`banner` セルは評価結果を表示します。
4. カメラビューを追加します。`cameras` には[カメラの全項目](../reference/workbench.md#camera-entries)を指定し、位置確認用のビューには `auxiliary_cameras` を使います。下の例は **Empty table** の位置確認用カメラ `table` です。`object: null` のとき、各ベクトルはワールド座標系を基準にします。物体名を指定すると、構成済みシーン内のその物体のルート座標系が基準になります。レンダリング付きエピソードに含めるには `record` を使います。

   {{< source "empty-table-camera.json" "json" >}}

   カメラのグリッド上のタイトルと重みを指定するには、`{"id":"overhead","title":"Overhead","camera":"table","weight":10,"modes":["simulation"]}` のようにペインを追加します。1 つのペインには `camera` または `module` を指定します。グリッドの下に表示やボタンを置くには `cells` を使います。表示条件は `modes` または `visible_when` で設定します。
5. セッションオプションを追加するには、画面上のラベル、型、既定値、入力ソース、モードを指定します。次は UDP のシミュレーションに項目を追加する例です。

   ```json
   {
     "session_options": {
       "placement": {
         "type": "enum",
         "label": "Placement",
         "values": ["center", "offset"],
         "default": "center",
         "sources": ["udp"],
         "modes": ["simulation"]
       }
     }
   }
   ```

   該当する組み合わせでは、コンソールに **Placement** が表示されます。API では `"task_options":{"placement":"offset"}` を指定します。プラグインはコンテキストから値を読み取り、処理に反映できます。[タスクプラグインを作成する](plugins.md)を参照してください。
6. タスクを検証したら、プラグインとしてインストールしてコンソールの一覧に追加します。先に API だけで試す場合は、シミュレーションの開始リクエストの `task` にタスクディレクトリの絶対パスを渡します。

   ```sh
   dexstation task validate /path/to/task --json
   ```

   検証結果に `"valid": true` が含まれます。`--workspace /path/to/workspace` を追加すると、外部リソースの参照も検証します。セッションを開始してキューブ、カメラビュー、タスクのセルを確認します。収録と収録の間に **Reset cube** を押し、記録される姿勢が変わることを確認します。

フィールドの型は[タスクスキーマ](../reference/task.md)を参照してください。セッション開始リクエストの例は [HTTP API](../reference/http.md#start-and-stop-a-simulation) にあります。
