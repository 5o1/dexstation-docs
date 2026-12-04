---
title: 录制和读取采集片段
weight: 30
---

# 录制和读取采集片段

## 录制和保存

1. 启动[仿真会话](simulation.md)或[实机会话](real-robot.md)。如果要让机器人运动，请先检查相机画面和实时输入指示灯。录制实机片段时，确认绑定的录制相机能够提供图像帧。
2. 点击 {{< control "record" >}} **Record (R)**。录制区变为红色，并显示已录时长和采样行数。如果输入异常的警告阻止录制，恢复相应的输入后重试。
3. 要标记采集过程中的情况，按 **N**，输入备注，再点击 {{< control "add-note" >}} **Add note**。
4. 点击 {{< control "stop-recording" >}} **Stop recording (S)**。保存片段期间，会话继续运行。打开 {{< control "events-episodes" >}} **Events / episodes**，等待新记录在 **Integrity / Void** 列显示 **Passed**。检查该行的备注、时长和采样行数。
5. 点击相机的 **MP4** 链接下载视频。**Replay** 会在仿真运行时中打开采集片段，回放前先停止当前会话。**Void** 会将记录标记为作废，原有文件会保留。使用 **Export LeRobot** 时，请选择包含指令目标数据且符合导出条件的仿真片段。

{{< capture "recording" "红色的录制区和计时器，以及 CAM 3 四周的红色边框" "红色计时器表示录制正在进行。" >}}

{{< capture "saved-episode" "Events / episodes 中通过完整性检查的 Empty table 片段和 camera_3 MP4 链接" "已保存的片段带有备注、完整性检查结果和相机视频链接。" >}}

## 查找文件 {#find-the-files}

打开 `DEXSTATION_DATA` 指定的数据目录或采集输出根目录。API 中的片段 ID 采用 `task~session~episode` 格式，三个部分对应输出根目录下的三级目录。

```text
empty/
  session-…/
    episode-000000/
      episode.json
      integrity.json
      inputs.jsonl
      events.jsonl
      workbench/
        meta.json
        steps.jsonl
      videos/
        camera_3.mp4
```

| 文件或目录 | 读法 |
| --- | --- |
| `episode.json` | 读取格式、会话启动设置、时钟、采样行数、备注和 `camera_videos` 数组。在仿真中，`session.stopped_by` 记录停止原因，例如 `web`、`session_end` 或 `duration_limit`。 |
| `integrity.json` | 使用数据前，先检查片段 ID 和 `passed` 字段。检查未通过时，查看各项结果及错误信息。 |
| `workbench/meta.json`、`workbench/steps.jsonl` | 读取采集元数据及逐行保存的采样数据。仿真记录包含机器人状态和指令数据。实机记录按部件保存 `command`、`measured` 和 `command_minus_measured`，缺失值为 `null`。 |
| `inputs.jsonl` | 读取接收到的输入消息、源端序号和解码结果。 |
| `events.jsonl` | 读取录制时保存的控制事件和负载。控制台中的 **Recent control events** 列表读取实时状态。 |
| `videos/<camera>.mp4` | 将视频与清单中的对应条目一起读取。在 60 Hz 的仿真渲染记录中，从零开始的帧索引与工作台采样行一一对应。清单记录编解码格式、分辨率、时序和相机名称。 |
| `task/<task-id>/` | 任务声明了独立样本或相机引用时，从该目录读取。按步号和时钟对齐各层数据。 |
| `images/<camera>/` | 实机观测录制了静态图像时，从这里读取原始 PNG。采样行中的相机条目包含图像路径和对应帧的元数据。 |

要通过 API 快速检查，先用 `GET /api/v1/episodes?task=empty` 列出采集片段，再用 `GET /api/v1/episodes/{id}` 读取所选片段的清单和完整性结果。参阅 [HTTP API](../reference/http.md#record-and-read-an-episode)。

运行以下命令检查下载的仿真视频。

```sh
ffprobe -v error -select_streams v:0 \
  -show_entries stream=codec_name,width,height,duration camera_3.mp4
```

输出包含视频的编解码格式、帧尺寸和时长。使用支持该格式的播放器打开文件，并与片段清单中的时长和相机名称核对。

## 录制任务专有数据 {#record-task-specific-data}

### 1. 在 `task.json` 中声明数据流

在[任务配置](../reference/task.md)中添加 `recording` 对象。`tabletop_cube_grasp` 使用以下声明录制方块高度和 `table` 相机画面。

```json
{
  "recording": {
    "format": "tabletop-cube-grasp-rec-v1",
    "mode": "extend",
    "topics": [
      {
        "topic": "tabletop/cube_height_m",
        "encoder": "dexstation.task_plugins.tabletop_cube_grasp:CubeHeightCsv"
      }
    ],
    "cameras": [{"name": "table", "fps": 30}]
  }
}
```

- 将 `mode` 设为 `extend`，在全局录制的基础上加入声明的数据流。轨迹回放和 LeRobot 导出使用 `extend`。将 `mode` 设为 `replace`，保存声明的数据流、片段元数据和时钟采样行。没有 `recording` 对象的 `empty` 任务使用全局录制器。仅声明 `format` 时也使用全局录制器。
- 在 `topics` 的每个条目中指定平台话题名称或 shell 风格的匹配模式、`encoder` 以及可选的编码器 `options`。
- 在 `cameras` 的每个条目中指定已声明的相机名称及其归档帧率 `fps`。仿真相机使用 1–60 FPS，已绑定的实机相机使用 1–30 FPS。选中的相机按声明的帧率录制。选中的实机相机改为录制视频。
- 要录制外部 ROS2 消息，在 `recording` 下添加 `ros2` 数组。每个条目包含 `topic`、已安装的消息类型 `type` 和 `encoder`，例如 `{"topic":"/task/state","type":"std_msgs/msg/String","encoder":"jsonl"}`。录制器在录制期间使用传感器数据 QoS 订阅话题，并将解码后的消息交给编码器。

### 2. 从任务插件发布数据

在[任务包](plugins.md)中导出 `observe(context, observation)`。内置方块任务从方块位姿中读取高度，并以米为单位发布。

```python
def observe(context, observation):
    pose = observation.object_poses.get("cube")
    if pose is not None:
        context.topics.publish("tabletop/cube_height_m", float(pose[2]))
```

`publish(topic, value, *, stamp=None)` 会复制传入的值。传入可转换为 JSON 的数据或 NumPy 数组。默认时间戳包含最近一次控制周期的 `sim_time_s` 和主机的 `monotonic_ns`。仿真时钟设置前，`sim_time_s` 为 null。任务动作和输入源工厂也可以通过 `context.topics` 发布数据。

### 3. 选择或注册编码器

使用 `jsonl` 时，每个样本保存为一行 JSON，包含 `topic`、`stamp` 和 `value`。使用 `npz` 保存形状和数据类型固定的数值或布尔样本。用 `options.chunk_size` 指定每块的样本数，默认值为 128。

自定义编码器的工厂提供 `open(episode_dir, spec)`，并返回带有 `write(sample)` 和 `close()` 的写入器。将文件写入 `spec.directory`。每个 `TopicSample` 包含 `topic`、`value` 和 `stamp`。上面的声明通过 `module:Factory` 路径加载 `CubeHeightCsv`。要使用短名称，在任务包中导出以下钩子，并将该话题的 `encoder` 设为 `cube_height_csv`。

```python
from dexstation.task_plugins.tabletop_cube_grasp import CubeHeightCsv


def configure_recording(context):
    context.recording.register_encoder("cube_height_csv", CubeHeightCsv)
```

### 4. 读取已保存的数据流

在 **Simulation** 中启动 **Tabletop cube grasp**。通过 [HTTP 话题列表](../reference/http.md#路由)或 MCP 的 [`list_topics`](../reference/mcp.md#工具)确认实时话题 `tabletop/cube_height_m` 已经出现。使用 `GET /api/v1/topics/tabletop%2Fcube_height_m` 读取最新样本，或用 `{"name":"tabletop/cube_height_m"}` 调用 `read_topic`。

[录制并保存](#录制和保存)一个采集片段。在 `tabletop_cube_grasp/` 下打开该片段的目录。`streams/` 下的目录按声明顺序编号，平台话题排在 ROS2 话题之前。此示例写入 `streams/000/cube_height.csv`，包含 `sim_time_s`、`monotonic_ns` 和 `height_m`。`jsonl` 编码器在相应目录中写入 `samples.jsonl`，`npz` 编码器写入编号的 `.npz` 分块。

查看 `episode.json` 中的 `camera_videos` 查找录制的相机文件。查看 `integrity.json` 中的 `task_streams`，确认各数据流的目录、写入和丢弃的样本数，以及编码器或 ROS2 的错误。
