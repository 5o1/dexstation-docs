---
title: 事件流
weight: 20
---

# 事件流

通过 `GET /api/v1/events` 打开服务器发送事件（SSE）流。每个未命名的 `message` 都包含一个 JSON 格式的完整状态快照。服务约每 50 ms 发送一条快照，消息之间用空行分隔。

```sh
curl -N http://127.0.0.1:18880/api/v1/events
```

下例展示单条消息中的会话字段。

```text
data: {"mode":"simulation","session_state":"running","revision":1}

```

在 dexstation 提供的页面中，使用 `EventSource`。

```js
const stream = new EventSource('/api/v1/events');
stream.onmessage = ({data}) => {
  const {session_state, recording_status} = JSON.parse(data);
  console.log(session_state, recording_status?.state);
};
```

| 字段 | 用法 |
| --- | --- |
| `mode`、`capabilities`、`session_state`、`session_id` | 确认当前模式、可用动作及控制器状态。 |
| `session_options` | 显示当前会话已接受的生效设置。 |
| `recording_status`、`episode_id`、`integrity` | 跟踪录制及回读检查。按片段 ID 匹配完整性结果。 |
| `parts`、`takeover`、`input_health` | 查看各部件的运行、跟随及输入时效状态。 |
| `recent_control_events` | 读取有长度限制的近期指令列表。每条记录包含 `wall_time_ns`、`operation`、`client` 和 `parameters`。 |
| `revision` | 当前服务进程中的控制事件计数。多条状态快照可以使用同一个修订号。 |
| `stream`、`disk`、`scene_snapshot` | 显示流指标、存储状态和快照进度。 |

重新连接后，用下一条完整快照或 `GET /api/v1/status` 刷新状态。采集片段持久化的事件日志保存在 `events.jsonl` 中。

`server/handlers/status.py` 中的处理函数发布事件流。`server/handlers/state.py` 为 SSE 和 HTTP 提供状态。
