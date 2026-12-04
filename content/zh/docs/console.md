---
title: 控制台布局
weight: 10
---

# 控制台布局

第一行用于配置和控制会话。第二行放置录制工具、视图开关和视频流状态。窗格网格显示相机画面和实时状态。底部栏包含仅显示相机的开关、各输入的健康状态及指令限幅计数。

{{< capture "simulation-console" "在 Simulation 中运行 Empty table，网格包含 CAM 3、Table top、ARMS AND HANDS 和 STATUS" "Empty table 在 AR5 / G20 双臂工作台上运行，四个部件均在跟随 UDP 指令。" >}}

## 会话栏

| 图标 | 控件 | 用途 |
| --- | --- | --- |
| | **Simulation**、**Real robot** | 选择服务提供的模式。切换时，服务先停止当前模式并等待资源释放。点击 **Start session**，在新模式中启动会话。 |
| | **Workbench**、**Task** | 选择设备配置和实验。菜单按工作台和模式筛选任务。 |
| | **Input** | 选择指令来源。选择回放时显示 **Replay file**，输入源提供时钟策略时显示 **Clock**。 |
| | **Retarget** | 输入支持重定向时，选择如何将手部输入映射为机械手指令。 |
| | **Motion**、**Backend** | 选择会话的运动配置和运行引擎。 |
| | 任务设置 | 任务可以针对选定的输入源和模式添加配置项。 |
| {{< control "start-session" >}} | **Start session** | 按当前配置启动会话。状态标记先显示 **Starting**，就绪后显示 **Running**。 |
| {{< control "stop-session" >}} | **Stop session** | 结束会话，同时结束正在录制的采集片段。 |
| {{< control "sound" >}} {{< control "sound-muted" >}} | **Sound** | 开关控制台的语音和提示音。 |
| | **Signal** | 显示当前反馈来源。 |
| | **Motion**、**RTF**、警告 | 显示当前运动配置、仿真时间与实际经过时间的比值，以及 **Limits off** 或 **Realtime session interrupted** 等警告。 |

会话启动、运行和停止期间，控件显示服务已接受的配置。会话结束后，字段恢复为先前的选择。

## 录制和工具栏

| 图标 | 控件 | 用途 |
| --- | --- | --- |
| {{< control "record" >}} | **Record (R)** | 在当前会话中录制一个采集片段。录制区变为红色，并显示已录时长和采样数。 |
| {{< control "stop-recording" >}} | **Stop recording (S)** | 结束该片段，开始保存和检查。会话继续运行。 |
| {{< control "add-note" >}} | **Note (N)** 和 **Add note** | 按 **N** 将焦点移到输入框。输入备注并将其添加到会话。 |
| | **HAND L**、**HAND R**、**ARM L**、**ARM R** | 每个指令通道各有一个指示灯。在使用实时输入的 **Simulation** 模式中，绿色表示输入有效。黄色表示尚未收到输入，或最近一次输入已过期。红色表示输入发送端发生故障。在 **Real robot** 模式中，指示灯还可以反映下方的部件状态。 |
| {{< control "glove-overlay" >}} | **Glove overlay** | 显示或隐藏手套叠加层。 |
| {{< control "glove-skeleton" >}} | **Glove skeleton · tubes** | 显示或隐藏跟踪到的手套骨架。 |
| {{< control "joint-rings" >}} | **Dexhand · joint rings** | 显示或隐藏渲染画面中的手部关节环。 |
| {{< control "snapshot" >}} | **Snapshot** | 设置 **Delay (s)**，按需填写 **Label**，然后安排场景快照。点击 **Cancel snapshot** 取消仍在倒计时的快照。 |
| {{< control "saved-snapshots" >}} | **Saved snapshots** | 打开已保存的相机静态图像及快照元数据。 |
| {{< control "glove-recording" >}} | **Glove recording** | 选择要录制的手和标签，按提示采集原始手套数据。ROS2 会话运行后，收到所选手的有效原始数据，录制按钮才会启用。点击 **Cancel recording** 提前结束采集。 |
| {{< control "camera" >}} | **Camera** | 在标定面板中点击 **Start camera** 或 **Stop camera**，切换 **Grid** 和 **Crosshair**，填写标签后点击 **Take photo**，或使用 **Start RGB-D recording** 与 **Stop and save recording**。在 **Real robot** 模式绑定相机后，面板会列出相机及其主视图和辅助视图控件。 |
| {{< control "events-episodes" >}} | **Events / episodes** | 查看最近的控制指令和片段库。在片段记录行使用 **Replay**、**Void**、**Export LeRobot** 或带相机名的 MP4 链接。 |
| {{< control "table-top" >}} {{< control "camera-view" >}} | **Table top view** | 显示或隐藏俯视相机。其他视图也有各自的开关，包括第二台工作台相机。 |

状态条显示主、辅视频流的活动状态、流指标、可用磁盘空间以及采集片段的完整性。如果录制中断，或输入异常使录制无法开始，请查看录制区旁的警告。

## 窗格网格

| 图标 | 窗格 | 内容和操作 |
| --- | --- | --- |
| {{< control "+" >}} {{< control "−" >}} | **CAM 3 · WORKBENCH** | 主相机，显示帧率和画面更新时间。红色边框表示正在录制。在 **Real robot** 模式下，通过 **Camera** 中的单选按钮选择已绑定的主相机，点击添加和移除按钮管理辅助视图。点击未开启的相机窗格即可预览。 |
| | **Table top** 及其他辅助相机 | 所选任务和工作台提供的附加视图。在 **Real robot** 模式下，通过 **Camera** 面板把已绑定的相机分配到这些位置。 |
| | **ARMS AND HANDS** | 手臂和机械手的俯视图，每个部件各有一个可选区域。在 **Simulation** 模式显示输入和接管状态。在 **Real robot** 模式启用部件控制后，点击对应区域可启用或停用该部件。 |
| | **STATUS** | 遥操作摘要、输入值、指令值、反馈值和录制状态。 |
| {{< control "×" >}} | **Simulation twin** | 在 **Real robot** 模式下，打开窗格即可在实机画面旁启动仿真视图。点击关闭按钮结束实时视图并返回静态画面。 |
| | 任务窗格和单元 | 所选任务可以添加网格窗格和网格下方的单元，例如结果、测量值或重置按钮。 |

每个网格窗格的标题栏都有以下控件。

| 图标 | 控件 | 用途 |
| --- | --- | --- |
| {{< control "pin" >}} | **Pin pane** / **Unpin pane** | 在仅显示相机时，保留可用的非相机窗格。固定状态和仅显示相机模式会保存在浏览器中。 |
| {{< control "enlarge" >}} | **Enlarge** | 将一个窗格放大到整个工作区。也可以直接点击实时相机画面。放大信息或任务窗格时，请使用标题栏按钮。 |
| {{< control "restore" >}} | **Restore** | 返回网格，也可按 **Esc**。仅显示相机时暂停放大功能。点击 **Show all panes** 恢复先前的布局。 |

点击底部栏的 {{< control "cameras-only" >}} **Show cameras only**。相机和固定窗格均按相同尺寸的 16:9 区域排列，单个视图开关暂时停用。点击同一位置的 **Show all panes** 返回普通网格。

{{< capture "camera-only" "仅显示相机的布局，主相机和俯视画面旁固定了 ARMS AND HANDS" "固定后的 ARMS AND HANDS 仍可见。底部栏的按钮处于按下状态。" >}}

### ARMS AND HANDS 配色与初始化 {#arms-and-hands-colors-and-init}

图例只显示当前用到的颜色。接管指机器人从保持原位转入接收和跟随实时指令的过程。

| 图例 | 状态 | 含义 |
| --- | --- | --- |
| {{< status-swatch "off" >}} | 灰色 · **Off** | 部件已停用，或当前没有活动状态。 |
| {{< status-swatch "waiting" >}} | 黄色 · **Waiting** | 尚未收到输入或输入已过期时显示此状态。部件正在匹配、保持、恢复或等待就绪时也显示此状态。 |
| {{< status-swatch "waiting" >}} | 黄色 · **Initializing** | 对应部件正在执行初始化。 |
| {{< status-swatch "following" >}} | 绿色 · **Following** | 部件正在跟随指令。 |
| {{< status-swatch "fault" >}} | 红色 · **Fault** | 部件报告设备、写入进程或 watchdog 故障，包括设备断开连接。 |

当前模式提供手臂或机械手初始化时，会显示相应控件。选择前，将鼠标移到控件上或用键盘聚焦，以查看操作名称。

| 图标 | 手臂控件 | 机械手控件 |
| --- | --- | --- |
| {{< control "init-both" >}} | **Raise both arms forward** | **Open both hands** |
| {{< control "init-left" >}} | **Raise left arm forward** | **Open left hand** |
| {{< control "init-right" >}} | **Raise right arm forward** | **Open right hand** |

参阅[操作真实机器人](guides/real-robot.md)，了解操作顺序和停止流程。

## 底部栏读数

底部栏按输入显示消息频率、距上一条消息的时间、已接收消息数及解码错误数。**Clamps** 显示控制器执行指令限幅的次数。输入灯持续显示黄色时，检查已接收的消息数和距上一条消息的时间。输入灯变红时，查看所报错误。
