---
title: シミュレーションを実行する
weight: 10
---

# シミュレーションを実行する

## サービスを起動する

1. dexstation のソースディレクトリで、Web サーバーとバージョンを固定したシミュレーターを独立した環境にインストールします。以下のコマンドは CPython 3.12 と glibc 2.35 以降を備えた Linux x86-64 向けです。ライブ映像を使う場合は、レンダリングホストで NVIDIA ドライバーと NVENC 対応の FFmpeg を用意します。

   ```sh
   python3.12 -m venv .venv
   . .venv/bin/activate
   python -m pip install '.[web,sim]'
   ```

   `dexstation-server --help` を実行してインストールを確認します。コマンドラインオプションが表示されます。
2. ワークスペースに AR5 と G20 のリソースを用意します。バージョンを固定したアーカイブの配置先は、ソース内の `references/external_resources.json` を参照してください。リソースの出所と使用許可については `references/robot_assets.md` を参照してください。

   ```sh
   export DEXSTATION_WORKSPACE=/path/to/workspace
   python scripts/fetch_resources.py --workspace "$DEXSTATION_WORKSPACE"
   # Extract the G20 PBR archive at its ledger destination.
   python scripts/derive_ar5_08_arms.py --workspace "$DEXSTATION_WORKSPACE"
   python scripts/derive_g20_l25_hands.py --workspace "$DEXSTATION_WORKSPACE"
   ```

   ワークスペースにアームとハンドのモデル記述が生成されます。選択したシミュレーションプロファイルがワークスペース外のリソースを参照する場合は、起動前にパスを確認します。
3. [サイト設定の例](../reference/site.md)を参考にサイトファイルを作成します。以下のパスを設定し、空いているローカルポートを使います。シミュレーターとサーバーで Python インタープリターが異なる場合は、サイトファイルの `simulation.python` を設定します。オペレーター画面をラスタライズするには、`operator.main_view_renderer.renderer` を `raster` に設定します。詳細は[サイト設定](../reference/site.md)を参照してください。

   ```sh
   export DEXSTATION_WORKSPACE=/path/to/workspace
   export DEXSTATION_DATA=/path/to/recordings
   export DEXSTATION_SITE_CONFIG=/path/to/site.local.json
   dexstation-server --host 127.0.0.1 --port 18880 --task empty --source udp
   ```

   サーバーがループバック URL を表示します。Chrome または H.264 の WebCodecs に対応した Chromium ベースのブラウザーで開きます。シミュレーションホストがリモートにある場合は、選んだポートを SSH で転送し、転送先のローカル URL を開きます。

## Empty table を実行する

1. **Simulation**、**AR5 / G20 bimanual bench**、**Empty table**、**udp**、**sapien** を選びます。設定に従って動作プロファイルを選ばせるには、**Motion** を `auto` のままにします。入力の送出元を接続する前でも、**udp** でシーンを表示できます。ロボットを動かすときは送出元を別途起動します。**replay** を使う場合は **Replay file** で保存済みのファイルを選ぶか、既存エピソードの **Replay** を押します。
2. {{< control "start-session" >}} **Start session** を選びます。セッションの状態表示が **Running** になります。リアルタイム入力を使う場合、最初の指令が届く前や入力の期限が切れたときは、**ARMS AND HANDS** の該当部位が黄の **Waiting** になります。CAM 3 に作業台が映り、ステータスバーにフレームレートが表示されます。セッションの項目は読み取り専用になり、適用中の設定が表示されます。
3. {{< control "table-top" >}} **Table top view** で俯瞰ペインを表示します。カメラペインの {{< control "enlarge" >}} **Enlarge** を選び、**Esc** で元に戻します。レイアウトを変えている間もセッションのクロックは進みます。
4. データを保存するには[エピソードを収録して読み取る](recording.md)の手順に従います。操作が終わったら {{< control "stop-session" >}} **Stop session** を押します。セッションが **Stopped** になり、ライブ映像が止まって設定を編集できるようになります。

物体と評価を含むタスクを試すには、セッションを停止し、**Tabletop cube grasp** を選んで再開します。**Reset cube** を押すとキューブの位置を再サンプリングします。**Height** はキューブの現在の Z 座標をメートル単位で表示します。設定した持ち上げ高さを所定の時間維持すると成功になります。
