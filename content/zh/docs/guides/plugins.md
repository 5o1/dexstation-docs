---
title: 编写任务插件
weight: 60
---

# 编写任务插件

任务插件打包了任务配置、Python 钩子和可选的浏览器视图。本例复制 **Tabletop cube grasp**，为它添加一个高度读数。

## 安装任务

1. 将配置放入 `src/cube_lab/data/task.json`，把 `id` 设为 `cube_lab`。创建 `src/cube_lab/__init__.py` 和 `src/cube_lab/web/height.mjs`，再在项目根目录创建下列 `pyproject.toml`。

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

2. 导出 `TaskPlugin` 入口。将设备连接、子进程和线程的启动放到运行阶段。

   ```python
   from pathlib import Path

   from dexstation.api import TaskPlugin

   API_VERSION = 1
   ROOT = Path(__file__).parent
   entry = TaskPlugin("cube_lab", __name__, ROOT / "data", ROOT / "web")
   ```

3. 在任务的 `cells` 数组中添加一个单元。

   ```json
   {"id": "height_display", "title": "Cube height", "module": "web/height.mjs"}
   ```

   要在网格中显示相同读数，请在 `panes` 中添加模块窗格。网格模块可通过 `api.layout.enlarged` 和 `api.layout.subscribe(callback)` 随布局调整显示。
4. 在 `height.mjs` 中导出 `mount(root, api)`。订阅回调会收到实时的 `status.task`。需要清理模块自身的资源时，可导出 `unmount()`。控制台框架负责管理自身的状态订阅。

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

5. 在运行 dexstation 的 Python 环境中，从包根目录执行 `python -m pip install .`。运行 `dexstation task validate cube_lab --json` 并重启服务。`GET /api/v1/config` 会列出任务，`GET /api/v1/tasks/cube_lab/cells` 会解析模块 URL，仿真运行时单元会显示当前高度。

## 添加钩子和控件

| 需求 | 接口 |
| --- | --- |
| 发布派生值 | 在任务包中导出 `cell_state(task_status)`。返回以单元 ID 为键的 JSON，再在浏览器中读取 `task.cell_state`。 |
| 处理任务动作 | 在 `task.json` 中声明动作，通过 `ACTIONS` 或包中的命名属性导出处理函数。回调接收 `(ActionContext, params)`。用单元的 `api.action(name, params)` 请求执行动作。 |
| 读取或操作当前模式 | 使用 `api.status()` 和 `api.action(name, params)`。根据能力键决定显示哪些控件。 |
| 扩展会话表单 | 用 `api.addSessionControl(node)` 挂载节点，通过 `api.sessionOptions(read)` 为启动请求提供对象。普通的带类型字段可用配置结构中的 `session_options` 定义。 |
| 回放时还原任务显示 | 导出 `replay_reset(context)` 和 `replay_event(context, event, sim_time_s)`。事件在相应的仿真边界按日志中的顺序送达。 |
| 注册自定义物体或通道类型 | 通过入口的 `activate` 钩子注册。该钩子在校验所选任务配置前运行。 |

## 复用 Web 或 Python 工具

- **Web 工具。** 在 dexstation 内部，将共享绘图模块放在 `src/dexstation/web_tools/<tool>/index.mjs`。公开入口为 `/tools/<tool>/index.mjs`。传入 DOM 节点和普通数据。由调用方单元订阅状态，并将其转换为绘图所需的数据。工具仅供一个任务包使用时，把它与单元放在一起，通过相对路径导入。
- **Python 工具。** 将可复用的离线函数放入包，例如平台的 `src/dexstation/tools/eye_to_hand/`。传入普通参数、模型或控制数据及输出路径，从任务代码直接调用。设备操作和 HTTP 调用由调用方服务处理。例如，眼在手外规划工具接收组合后的场景、相机内参和位姿、标记物几何及解析后的限位。

## 添加输入源

1. 实现 `poll(now)`、`drain_events()`、`boundary()` 和 `close()`。输入源需要提供 `health.snapshot()`、`decode_errors` 和 `received_packets`。指令和事件采用输入契约中规定的值。
2. 用 `SourceEntry` 封装工厂函数。工厂函数接收 `SourceContext`，其中包含服务已接受的选项、场景、映射器、运动配置和初始状态。选择时钟并声明支持的 `modes`，例如 `modes=("simulation",)`。依赖特定工作台的输入源可声明 `requires={"workbench": ["ar5_08_g20_bench_bimanual"]}`。
3. 独立输入源使用 `dexstation.sources` 入口点。任务专用的输入源加入 `TaskPlugin.sources`。如果依赖任务声明，请设置 `SourceCapabilities(task_declared=True)`，并在任务的 `sources` 列表中加入该输入源的 `id` 和包模块 `module`。将 `SourceEntry` 的工厂函数指向模块的 `make_source(context)`。
4. 重启服务并检查 `GET /api/v1/config`。注册成功后，控制台会在支持的模式和工作台组合中列出新输入源。选中它并启动仿真，检查输入健康状态，并确认会话停止时输入源随之关闭。发现插件时发生的错误会出现在 `plugin_status.errors`。

### 空闲仿真的输入源示例

将下列文件保存为 `src/cube_lab/idle.py`。这个输入源提供空指令流，可在实现设备读取逻辑前检查插件发现和生命周期。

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

在 `pyproject.toml` 中注册入口，重新安装包，然后重启服务。

```toml
[project.entry-points."dexstation.sources"]
cube_idle = "cube_lab.idle:source_entry"
```

**Simulation** 模式下的 **Input** 菜单会列出 `cube_idle`。场景保持静止，输入计数保持为零。
