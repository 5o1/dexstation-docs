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
