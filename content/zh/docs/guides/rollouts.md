---
title: 运行经认证的运动序列
weight: 70
---

# 运行经认证的运动序列

运动序列按时间给出双臂的目标关节角。预检会根据已完成调试的工作台、手臂模型、运动配置和限位进行离线检查。证书标识本次检查所用的输入，使服务在仿真预览和经授权的实机执行中使用同一运动序列。

使用支持设备调试和运动序列的服务。在服务主机上或通过回环端口的隧道运行命令。下列示例用 `jq` 构造和读取 JSON。

## 预检

1. 将运动序列保存为 `rollout.json`。平台示例只包含一段。每条手臂的数组包含控制器坐标系下的七个关节角，单位为弧度。段起点用相对毫秒表示。首段从零开始，后续起点严格递增，所有起点都早于 `duration_ms`。

   {{< source "rollout.json" "json" >}}

2. 将计划的起始角度保存为 `start.json`，以 `left_arm` 和 `right_arm` 为键。实机执行时，使用已完成调试的实体工作台在控制器坐标系下的最新测量值。在 **Real robot** 模式下，`GET /api/v1/real/arm-joints` 读取缓存的采样值。会话停止后，经授权的操作员可用 `POST /api/v1/real/arm-joints/acquire` 请求重新采样，并读取 `arms.<part>.q_rad`。
3. 提交一次运动序列。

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

   POST 返回 `202` 和 `preflight_id`。重复发送 GET 请求，直到 `status` 为 `certified` 或 `failed`。失败时读取 `error` 并修正运动序列或配置。成功时查看证书、到达时间和警告。

## 预览

1. 停止当前会话，选择 **Simulation**，保持控制台页面打开。
2. 从完成的作业中读取证书 ID，启动预览。

   ```sh
   certificate=$(curl -fsS "$api/rollouts/preflight/$job" | jq -er .certificate.certificate_id)
   selection=$(jq -n --arg id "$certificate" '{certificate_id: $id}')
   post rollouts/preview "$selection" | jq '{status, session_id}'
   ```

   响应返回 `starting` 和会话 ID。从 CAM 3 和俯视画面观察运动。用 `GET /api/v1/status` 检查最终的会话状态。需要提前结束时，停止预览。

## 在已完成调试的工作台上执行

1. 按现场流程取得运动许可，并清理作业范围。停止预览，选择 **Real robot**，确认实机执行阶段已启用，实测关节角仍与已检查的起始位姿相符。运动序列、起始位姿、工作台、运动配置或控制程序构建版本有变化时，重新预检。确认工作台规程所要求的相机归档。
2. 现场操作员就绪后，将 `selection` 提交到 `POST /api/v1/rollouts/execute`。用 `recording.cameras` 指定该工作台支持的相机名称。请求获准后，响应返回 `202`、`status: arming` 和会话 ID。读取状态以确认就绪、拒绝或执行情况。会话会录制这次经认证的运行。
3. 检查最终会话状态，并在 **Events / episodes** 中找到采集片段。要提前结束该会话并完成录制，点击 **Stop session**。紧急情况按[实机停止流程](real-robot.md#stop-during-operation)处理。

对应的 MCP 工具见 [MCP 参考](../reference/mcp.md)。
