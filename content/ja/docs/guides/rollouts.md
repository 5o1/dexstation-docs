---
title: 認証済みロールアウトを実行する
weight: 70
---

# 認証済みロールアウトを実行する

ロールアウトは、左右のアームの目標関節角を時刻順に並べたものです。事前検証では、立ち上げ済みの作業台、アームのモデル、動作設定、動作制限に照らしてオフラインで確認します。証明書には検証済みの入力が紐づきます。シミュレーションのプレビューと許可された実機での実行に、同じロールアウトを使えます。

機器の立ち上げとロールアウトに対応したサービスを使います。コマンドはサービスのホスト上か、ループバックポートへのトンネル経由で実行します。以下の例では `jq` で JSON を作成し、読み取ります。

## 事前検証

1. ロールアウトを `rollout.json` に保存します。プラットフォームの例は 1 セグメントです。アームごとの配列には、コントローラー座標系での 7 個の関節角をラジアン単位で入れます。各セグメントの時刻は相対ミリ秒です。先頭を 0 とし、それ以降の開始時刻は単調増加で重複なしとし、すべて `duration_ms` より前に置きます。

   {{< source "rollout.json" "json" >}}

2. 予定する開始角度を `left_arm` と `right_arm` をキーとする `start.json` に保存します。実機で動かす場合は、立ち上げ済み作業台から取得したコントローラー座標系での最新測定値を使います。**Real robot** では `GET /api/v1/real/arm-joints` でキャッシュされた値を読み取れます。セッション停止中は、権限を持つオペレーターが `POST /api/v1/real/arm-joints/acquire` で新しい測定を要求し、`arms.<part>.q_rad` を読み取れます。
3. 計画を 1 回送信します。

   ```sh
   api=http://127.0.0.1:18880/api/v1

   post() {
     curl -fsS -H 'Content-Type: application/json' \
       -H 'X-Dexstation-Client: operator' --data "$2" "$api/$1"
   }

   payload=$(jq -n --slurpfile rollout rollout.json --slurpfile start start.json \
     '{rollout: $rollout[0], start_pose_rad: $start[0], task: "empty"}')
   job=$(post rollouts/preflight "$payload" | jq -er .preflight_id)
   curl -fsS "$api/rollouts/preflight/$job" | jq '{status, checked_ticks, total_ticks, error}'
   ```

   POST は `202` と `preflight_id` を返します。`status` が `certified` または `failed` になるまで GET で確認します。失敗時は `error` を読み、計画または設定を修正します。成功時は証明書、到達時刻、警告を確認します。

## プレビュー

1. 現在のセッションを停止し、**Simulation** を選んでコンソールを開いたままにします。
2. 完了したジョブから証明書 ID を取得し、プレビューを開始します。

   ```sh
   certificate=$(curl -fsS "$api/rollouts/preflight/$job" | jq -er .certificate.certificate_id)
   selection=$(jq -n --arg id "$certificate" '{certificate_id: $id}')
   post rollouts/preview "$selection" | jq '{status, session_id}'
   ```

   応答には `starting` とセッション ID が入ります。CAM 3 と俯瞰ビューで動きを確認します。最後のセッション状態は `GET /api/v1/status` で確認します。途中で終える場合はプレビューを停止します。

## 立ち上げ済みの作業台で実行する

1. 現場の手順に従って動作許可を得て、作業範囲を確保します。プレビューを停止して **Real robot** を選びます。実機のロールアウト実行段階が有効で、実測関節角が検証済みの開始姿勢と一致することを確認します。計画、開始姿勢、作業台、動作設定、制御ソフトウェアのビルドに変更があれば、再度事前検証します。現場のロールアウト手順で必要なカメラ映像の保存設定を確認します。
2. 現場のオペレーターの準備ができたら、`selection` を `POST /api/v1/rollouts/execute` に送信します。`recording.cameras` にはその作業台で対応するカメラ名を指定します。受理されると `202`、`status: arming`、セッション ID が返ります。状態を読み取り、準備完了、拒否、実行中のいずれかを確認します。セッションは認証済みロールアウトの実行を収録します。
3. 終了時のセッション状態を確認し、**Events / episodes** でエピソードを開きます。認証済みセッションを途中で止めて収録を確定するには、**Stop session** を押します。緊急時は[実機の停止手順](real-robot.md#stop-during-operation)に従います。

同じ操作に対応するツールは [MCP リファレンス](../reference/mcp.md)を参照してください。
