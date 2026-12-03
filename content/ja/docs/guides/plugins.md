---
title: タスクプラグインを作成する
weight: 60
---

# タスクプラグインを作成する

タスクプラグインには、タスクのプロファイル、Python フック、必要に応じてブラウザー用のビューをまとめます。この例では **Tabletop cube grasp** のコピーに高さの表示を追加します。

## タスクをインストールする

1. プロファイルを `src/cube_lab/data/task.json` に置き、`id` を `cube_lab` に設定します。`src/cube_lab/__init__.py` と `src/cube_lab/web/height.mjs` を作成します。プロジェクトのルートに、次の `pyproject.toml` を作成します。

   ```toml
   [build-system]
   requires = ["setuptools>=77"]
   build-backend = "setuptools.build_meta"

   [project]
   name = "dexstation-cube-lab"
   version = "0.1.0"
   requires-python = ">=3.10"
   dependencies = ["dexstation"]

   [project.entry-points."dexstation.tasks"]
   cube_lab = "cube_lab:entry"

   [tool.setuptools.packages.find]
   where = ["src"]

   [tool.setuptools.package-data]
   cube_lab = ["data/*.json", "web/*.mjs"]
   ```

2. `TaskPlugin` エントリーをエクスポートします。機器への接続、サブプロセスやスレッドの起動は、プラグインの実行時に行います。

   ```python
   from pathlib import Path

   from dexstation.api import TaskPlugin

   API_VERSION = 1
   ROOT = Path(__file__).parent
   entry = TaskPlugin("cube_lab", __name__, ROOT / "data", ROOT / "web")
   ```

3. タスクの `cells` 配列にセルを追加します。

   ```json
   {"id": "height_display", "title": "Cube height", "module": "web/height.mjs"}
   ```

   同じ表示をグリッド内に置くには、`panes` にモジュールペインを追加します。グリッド用モジュールは `api.layout.enlarged` と `api.layout.subscribe(callback)` でレイアウトに合わせて表示を調整できます。
4. `height.mjs` から `mount(root, api)` をエクスポートします。購読では最新の `status.task` を受け取ります。モジュールが確保したリソースを解放する場合は `unmount()` をエクスポートします。コンソール本体の購読は本体が管理します。

   ```js
   export function mount(root, api) {
     const height = root.ownerDocument.createElement('p');
     root.append(height);
     api.subscribe(task => {
       const z = task?.channels?.cube_pose?.[2];
       height.textContent = Number.isFinite(z) ? `${z.toFixed(3)} m` : 'Waiting for cube pose';
     });
   }
   ```

5. dexstation が動作する Python 環境で、パッケージのルートから `python -m pip install .` を実行します。`dexstation task validate cube_lab --json` を実行してサーバーを再起動します。`GET /api/v1/config` にタスクが追加され、`GET /api/v1/tasks/cube_lab/cells` でモジュールの URL を確認できます。シミュレーション中はセルに現在の高さが表示されます。

## フックとコントロールを追加する

| やりたいこと | インターフェース |
| --- | --- |
| 派生値を公開する | タスクパッケージから `cell_state(task_status)` をエクスポートします。セル ID をキーとする JSON を返し、ブラウザーで `task.cell_state` を読み取ります。 |
| タスクのアクションを処理する | `task.json` でアクションを宣言し、`ACTIONS` またはパッケージの名前付き属性で処理関数をエクスポートします。呼び出し時の引数は `(ActionContext, params)` です。セルから要求するには `api.action(name, params)` を呼び出します。 |
| 現在のモードの状態を読む、または操作する | `api.status()` と `api.action(name, params)` を使います。どのコントロールを表示するかは機能キーで判断します。 |
| セッションのフォームを拡張する | `api.addSessionControl(node)` でノードを追加し、`api.sessionOptions(read)` で開始リクエスト用のオブジェクトを返します。通常の型付きフィールドにはスキーマの `session_options` を使います。 |
| リプレイ中にタスク表示を再現する | `replay_reset(context)` と `replay_event(context, event, sim_time_s)` をエクスポートします。イベントは対応するシミュレーション境界で、ログの順番どおりに届きます。 |
| 独自の物体タイプやチャンネル型を登録する | エントリーの `activate` フックで登録します。選択したタスクのプロファイルを検証する前に呼び出されます。 |

## Web ツールや Python ツールを再利用する

- **Web ツール。** dexstation 内で共有する描画モジュールは `src/dexstation/web_tools/<tool>/index.mjs` に置きます。公開エントリーは `/tools/<tool>/index.mjs` です。DOM ノードとデータを渡します。呼び出し側のセルで状態を購読し、描画に必要なデータに変換します。1 つのタスクパッケージだけで使う場合は、補助モジュールをセルと同じ場所に置き、相対パスでインポートします。
- **Python ツール。** オフラインで使う処理は、プラットフォームの `src/dexstation/tools/eye_to_hand/` のようなパッケージにまとめます。通常の引数、モデルや制御のデータ、出力先を渡し、タスクのコードから直接呼び出します。機器の操作と HTTP 呼び出しは呼び出し側のサービスで扱います。たとえば Eye-to-Hand の計画ツールには、構成済みのシーン、カメラの内部パラメーターと姿勢、マーカーの形状、適用済みの制限を渡します。

## 入力ソースを追加する

1. `poll(now)`、`drain_events()`、`boundary()`、`close()` を実装します。入力ソースは `health.snapshot()`、`decode_errors`、`received_packets` を公開します。指令とイベントの値は入力の契約に従います。
2. ファクトリーを `SourceEntry` に登録します。ファクトリーには受理済みオプション、シーン、マッパー、動作プロファイル、初期状態を含む `SourceContext` が渡されます。クロックを選択し、`modes=("simulation",)` のように対応する `modes` を宣言します。特定の作業台に依存する場合は `requires={"workbench": ["ar5_08_g20_bench_bimanual"]}` のように指定できます。
3. 独立した入力ソースは `dexstation.sources` エントリーポイントを使います。タスク固有の入力ソースは `TaskPlugin.sources` に追加します。タスクの宣言に依存する場合は `SourceCapabilities(task_declared=True)` を設定し、タスクの `sources` に入力の `id` とパッケージの `module` を追加します。`SourceEntry` のファクトリーにはモジュールの `make_source(context)` を指定します。
4. サーバーを再起動し、`GET /api/v1/config` を確認します。入力ソースが登録されると、対応するモードと作業台でコンソールの選択肢に表示されます。選んでシミュレーションを実行し、入力状態を確認します。セッション停止時に入力ソースも閉じることを確認します。検出時のエラーは `plugin_status.errors` に表示されます。

### 待機状態のシミュレーション用入力ソース

次のファイルを `src/cube_lab/idle.py` として追加します。この入力ソースは空の指令ストリームを返します。機器の読み取り処理を実装する前に、プラグインの検出とライフサイクルを確認できます。

```python
from dexstation.api import InputHealth, SourceCapabilities, SourceEntry


class IdleInput:
    def __init__(self):
        self.health = InputHealth()
        self.decode_errors = 0
        self.received_packets = 0

    def poll(self, now):
        return []

    def drain_events(self):
        return []

    def boundary(self):
        return [], self.received_packets

    def close(self):
        pass


def make_source(context):
    return IdleInput()


source_entry = SourceEntry(
    "cube_idle", make_source, SourceCapabilities(clock="simulation"),
    modes=("simulation",),
)
```

`pyproject.toml` にエントリーを登録し、パッケージを再インストールしてサービスを再起動します。

```toml
[project.entry-points."dexstation.sources"]
cube_idle = "cube_lab.idle:source_entry"
```

**Simulation** の **Input** メニューに `cube_idle` が表示されます。シーンは静止し、入力カウントは 0 のままです。
