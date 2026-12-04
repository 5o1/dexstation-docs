---
title: 运行仿真
weight: 10
---

# 运行仿真

## 启动服务

1. 在 dexstation 源码目录中，用隔离环境安装 Web 服务和固定版本的仿真器。下列命令适用于采用 CPython 3.12、glibc 2.35 或更新版本的 Linux x86-64 环境。要查看实时视频，请在渲染主机上准备可用的 NVIDIA 驱动及支持 NVENC 的 FFmpeg。

   ```sh
   python3.12 -m venv .venv
   . .venv/bin/activate
   python -m pip install '.[web,sim]'
   ```

   运行 `dexstation-server --help` 检查安装。服务会打印命令行选项。
2. 在工作区准备 AR5 和 G20 资源。按源码中的 `references/external_resources.json` 指定的位置放置固定版本的归档文件。资源来源和使用权限见 `references/robot_assets.md`。

   ```sh
   export DEXSTATION_WORKSPACE=/path/to/workspace
   python scripts/fetch_resources.py --workspace "$DEXSTATION_WORKSPACE"
   # Extract the G20 PBR archive at its ledger destination.
   python scripts/derive_ar5_08_arms.py --workspace "$DEXSTATION_WORKSPACE"
   python scripts/derive_g20_l25_hands.py --workspace "$DEXSTATION_WORKSPACE"
   ```

   工作区中会生成手臂和机械手的模型描述。若所选仿真配置引用了工作区之外的资源，请在启动前确认其路径。
3. 参照[站点配置示例](../reference/site.md)创建站点文件。设置下列路径并选择空闲的本地端口。如果仿真和服务使用不同的 Python 解释器，请在站点文件中设置 `simulation.python`。要使用光栅化操作画面，将 `operator.main_view_renderer.renderer` 设为 `raster`。其他设置见[站点配置](../reference/site.md)。

   ```sh
   export DEXSTATION_WORKSPACE=/path/to/workspace
   export DEXSTATION_DATA=/path/to/recordings
   export DEXSTATION_SITE_CONFIG=/path/to/site.local.json
   dexstation-server --host 127.0.0.1 --port 18880 --task empty --source udp
   ```

   服务会打印回环地址。用 Chrome 或支持 H.264 WebCodecs 的其他 Chromium 浏览器打开该地址。如果仿真主机在远端，通过 SSH 转发所选端口，再打开转发后的本地地址。

## 运行 Empty table

1. 选择 **Simulation**、**AR5 / G20 bimanual bench**、**Empty table**、**udp** 和 **sapien**。保留 **Motion** 的 `auto`，让系统按配置选择运动方案。即使尚未启动输入发送端，也可以用 **udp** 查看场景。需要让机器人运动时，再单独启动发送端。使用 **replay** 时，从 **Replay file** 选择已保存的文件，或在已有采集片段上点击 **Replay**。
2. 点击 {{< control "start-session" >}} **Start session**。会话状态变为 **Running**。使用实时输入时，在收到首条指令前或输入过期时，**ARMS AND HANDS** 中相应的部件显示黄色 **Waiting**。CAM 3 显示工作台，状态条显示帧率。会话字段以只读方式显示当前生效的配置。
3. 点击 {{< control "table-top" >}} **Table top view** 打开俯视窗格。点击相机窗格的 {{< control "enlarge" >}} **Enlarge**，再按 **Esc** 恢复布局。切换布局时，会话时钟继续前进。
4. 要保存数据，按[录制和读取采集片段](recording.md)操作。完成后点击 {{< control "stop-session" >}} **Stop session**。会话状态显示 **Stopped**，实时视频结束，会话配置恢复为可编辑。

如需查看带物体和评估规则的任务，先停止会话，选择 **Tabletop cube grasp**，再启动会话。点击 **Reset cube** 重新采样方块的位置。**Height** 以米为单位显示方块当前的 Z 坐标。方块保持在设定的抬升阈值以上并达到指定时长后，任务会判定成功。
