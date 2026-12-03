---
title: HTTP API
weight: 10
---

# HTTP API

通过服务的回环 URL 或转发端口发起调用。API 路由以 `/api/v1` 开头，本页示例使用端口 `18880`。

- 发送 POST 时，使用 `Content-Type: application/json` 和非空的 `X-Dexstation-Client` 请求头。路由没有请求体字段时，发送 `{}`。如果发送 `Origin`，其协议和主机须与请求一致。
- 服务默认接受远程写入。使用 `--disable-remote-control` 时，只有本地 Web 会话可以写入。`/api/v1/remote-control` 也要求使用该会话。
- 许多 JSON 响应包含 `state` 和 `safety`。开始会话、停止录制或设备操作的请求被接受后，读取 `GET /api/v1/status` 确认何时完成。处理 400（校验）、403（权限）、409（冲突或未就绪）或 503（服务不可用）时，请查看错误响应中的 `error_code` 和 `message`。

## 路由

方法和路径两列取自公开版本 `1ef9035` 中的 `tests/fixtures/golden/routes.json`。输入和结果依据 `src/dexstation/server/app.py` 中的路由注册和 `server/handlers/` 中的处理函数编写。GET 路由会自动注册对应的 HEAD。WebSocket 握手使用 GET。

{{< source "http-routes.md" >}}

## 会话启动选项

| 字段 | 含义 |
| --- | --- |
| `workbench`、`task` | 工作台和任务 ID。启动仿真时，也可显式指定配置路径。 |
| `source`、`backend` | 输入源和后端标识。读取 `/config`，按模式和工作台检查可用项。 |
| `seed` | 可选的非负整数，用于场景随机化。 |
| `scene_variant` | 采集使用 `full`；调试可用 `free-space`，此时禁用录制。 |
| `clock` | 输入源提供的仿真时钟策略。取值见 `config.session_option_declarations.clock`。 |
| `duration_s` | 可选的正数会话时长，单位为秒。服务接受配置后将其映射到 `duration`。使用 `null` 表示不限时。 |
| `rate_hz` | 正整数观测频率。需与渲染视频对齐时，使用配置的录制频率。 |
| `replay`、`loop_replay` | 服务主机上的回放输入路径，以及在支持时是否循环播放。 |
| `episode` | 已保存的片段 ID。服务根据录制数据确定回放输入和会话设置。 |
| `ros_topic_prefix` | ROS2 订阅话题的前缀。 |
| `arm_startup` | 取值为 `spec`、`first_command` 或 `none`。 |
| `motion_profile` | 取值为 `auto`、`station`、`legacy` 或其他受支持的配置。 |
| `retarget` | 取自 `config.retarget_methods` 的方法。 |
| `diagnostics` | 布尔值，用于启用有范围限制的会话诊断。 |
| `task_options` | 任务声明的选项值对象。所选模式和输入源必须与各项声明匹配。未提供的适用选项使用声明的默认值。 |

在 `starting`、`running` 和 `stopping` 阶段，`status.session_options` 保存当前会话已接受的设置。会话结束后，该字段变为 `null`。

## 启动和停止仿真 {#start-and-stop-a-simulation}

定义一个带写入请求头的辅助函数。

```sh
api=http://127.0.0.1:18880/api/v1
post() {
  curl -fsS -H 'Content-Type: application/json' \
    -H 'X-Dexstation-Client: shell' --data "$2" "$api/$1"
}

post session/start '{
  "workbench":"ar5_08_g20_bench_bimanual",
  "task":"empty",
  "source":"udp",
  "backend":"sapien"
}' | jq '.state | {mode, session_state}'
```

控制器启动时，命令会返回类似下例的状态。

```json
{"mode": "simulation", "session_state": "starting"}
```

持续查询状态，直到看到 `running`。要结束会话，运行 `post session/stop '{}'`。

## 录制和读取采集片段 {#record-and-read-an-episode}

在运行中的仿真会话内，使用上面的辅助函数执行下列命令。

```sh
episode=$(post recording/start '{"note":"Empty table reference"}' | jq -er .episode_id)
# Collect a few seconds of data before saving.
post recording/stop '{}' | jq '{episode_id}'
curl -fsS "$api/episodes/$episode" | jq '{id, voided, integrity: .integrity.state}'
```

重复查询片段，直到完整性结果为 `passed` 或 `failed`。下例从已保存的仿真响应中取出部分字段，并包含示例片段 ID。

```json
{
  "id": "empty~session-20261204-054911-666511~episode-000000",
  "voided": false,
  "integrity": "passed"
}
```

运行 `curl -fS "$api/episodes/$episode/video/camera_3" -o camera_3.mp4` 下载声明的主视图视频。目录布局见[采集片段文件](../guides/recording.md#find-the-files)。

## 视频流

连接 `/video` 的 WebSocket，读取当前仿真的主视频。辅助视图使用 `/aux-video`，连接后发送 JSON 文本订阅。

```json
{"views":["table"],"sizes":{"table":[960,540]}}
```

每个二进制包以四字节大端序的元数据长度开头，随后是相应字节数的 UTF-8 JSON 和编码后的 H.264 数据块。元数据包含 `codec`、`width`、`height`、`frame_id` 和 `key` 标记。请从关键帧开始解码。

工作进程返回分配结果，其中包含 `type: "allocation"`、`revision` 和 `streams`。每条流包括一个不透明的 `id`、连接用的 `path`、对应的 `views`，以及图集和图块坐标。打开该路径以读取二进制视频。分配变化时重新连接；要取消订阅，发送 `{"views":[]}`。

通过[事件流](events.md)读取共享的界面状态。操作和认证流程见[经认证的运动序列](../guides/rollouts.md)。
