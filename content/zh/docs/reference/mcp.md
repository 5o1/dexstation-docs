---
title: MCP 工具
weight: 30
---

# MCP 工具

Model Context Protocol（MCP）适配器通过标准输入和输出将 HTTP 服务提供为工具。先启动 dexstation，然后在该项目的源码目录中用隔离的 Python 环境安装 MCP 扩展依赖。

```sh
python -m pip install '.[mcp]'
python -m dexstation.mcp --url http://127.0.0.1:18880
```

将 MCP 客户端设为使用该环境中的 Python 解释器。如果客户端通过 `mcpServers` 配置服务，请添加下列条目。

```json
{
  "mcpServers": {
    "dexstation": {
      "type": "stdio",
      "command": "/path/to/venv/bin/python",
      "args": ["-m", "dexstation.mcp", "--url", "http://127.0.0.1:18880"]
    }
  }
}
```

## 工具

**两种模式**指 `simulation` 和 `real_robot`。标为 `read` 的工具读取服务状态或已保存的资源，`sim_write` 启动或修改软件作业，`hardware` 操作工作站设备或实机会话。

下表的工具名称、输入、模式和操作类别取自 `src/dexstation/mcp/server.py` 中的 `TOOLS` 声明。结果列依据对应的适配器方法编写。

{{< source "mcp-tools.md" >}}

## 请求和结果

MCP 的 `tools/call` 请求包含 `name` 和 `arguments`。先尝试读取状态。

```json
{
  "name": "status",
  "arguments": {"fields": ["mode", "session_state"]}
}
```

工具把 JSON 结果编码到文本块中。

```json
{
  "content": [
    {"type": "text", "text": "{\"mode\": \"simulation\", \"session_state\": \"idle\"}"}
  ],
  "isError": false
}
```

要在站点配置的仿真工作台上启动 **Empty table**，请用以下参数调用 `start_sim_session`。

```json
{"source": "udp", "task": "empty"}
```

读取 `status`，直到会话开始运行。用 `{}` 调用 `stop_session` 结束会话。用 `{"section":"workbenches"}` 调用 `config` 可读取工作台目录。

- `recent_events` 默认返回最后 20 条记录。传入 `{"n":0}` 则返回空列表。
- `sim_snapshot` 启动渲染并等待发布。传入 `{"cameras":["camera_3"]}` 时只返回该相机的 PNG。将客户端调用超时设为至少 240 秒。适配器等待超时后，用 `list_snapshots` 检查是否已发布。
- 对于绑定的实体相机，先用 `list_cameras` 查询 `camera_start` 所需的 USB 端口。相机开始提供实时画面后，再调用 `camera_snapshot`。使用 `camera_frame` 读取当前预览或已保存的照片。
- 模式不匹配时，结果包含 `mode`、允许的 `modes`、`tool` 和 `performed: false`。HTTP 或传输错误返回 `isError: true`，并附带平台响应或 `adapter_transport_error`。传输失败后，先检查状态再重试写入。
