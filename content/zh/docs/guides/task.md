---
title: 编写任务配置
weight: 50
---

# 编写任务配置

**Empty table** 的配置不含任务物体和动作。**Tabletop cube grasp** 增加了刚体、观测项、反馈单元和重置动作。可以从 `src/dexstation/task_plugins/` 下这两个任务的 `data/task.json` 开始编写。

{{< capture "tabletop-cube" "Tabletop cube grasp 的 CAM 3 中可见方块，网格下方有 Result、Height 和 Reset cube" "方块显示在 CAM 3 中，任务单元显示在网格下方。" >}}

1. 将 `tabletop_cube_grasp/data/task.json` 复制到任务目录。将 `schema` 设置为 `dexhand-task-v1`，并填写唯一的 `id`、`title` 和 `version`。在 `workbenches` 中列出兼容的工作台 ID，或留空数组以接受所有兼容工作台。保留 `backends.sapien` 以支持在线仿真。用 `recording.format` 标识任务层，用 `recording.mode` [选择录制的数据流](recording.md#record-task-specific-data)。
2. 在 `objects` 中定义物体。选择命名坐标系确定物体位置，并声明它可与哪些物体发生碰撞。源码中的方块示例如下。`half_extents` 对应 5 cm 的边长。随机化前，`table_top` 坐标系中的位姿使方块底面落在台面上。

   {{< source "cube-object.json" "json" >}}

3. 声明观测项和动作。方块任务导出 `cube_pose` 和 `cube_contact`，评估器 `object_lifted` 使用 `height_m: 0.1` 和 `hold_s: 1.0`。`reset` 动作调用 `resample_objects`，其 `while_recording` 设置为 `forbidden`。`controls` 单元提供 **Reset cube** 和快捷键 **T**，`values` 单元显示 **Height**，`banner` 单元显示评估结果。
4. 添加相机视图。用 `cameras` 编写[完整的相机声明](../reference/workbench.md#camera-entries)，或用 `auxiliary_cameras` 添加定位视图。下例是 **Empty table** 的定位相机 `table`。`object: null` 时，各向量使用世界坐标系；指定物体时，向量相对于场景组合后该物体的根坐标系。用 `record` 将相机纳入带渲染的采集片段。

   {{< source "empty-table-camera.json" "json" >}}

   要为相机设置网格标题和权重，添加窗格，例如 `{"id":"overhead","title":"Overhead","camera":"table","weight":10,"modes":["simulation"]}`。每个窗格选择 `camera` 或 `module` 之一。用 `cells` 将读数和按钮放在网格下方。通过 `modes` 或 `visible_when` 控制视图的显示条件。
5. 要提供会话选项，请声明界面标签、类型、默认值、输入源和模式。下例为 UDP 仿真添加一个字段。

   ```json
   {
     "session_options": {
       "placement": {
         "type": "enum",
         "label": "Placement",
         "values": ["center", "offset"],
         "default": "center",
         "sources": ["udp"],
         "modes": ["simulation"]
       }
     }
   }
   ```

   选中相应组合后，控制台显示 **Placement**。通过 API 调用时，使用 `"task_options":{"placement":"offset"}`。插件可以从上下文读取该值，并用于自身逻辑。见[编写任务插件](plugins.md)。
6. 验证任务后，将其作为插件安装到控制台的任务目录。要先用 API 测试，请在仿真启动请求的 `task` 字段中传入任务目录的绝对路径。

   ```sh
   dexstation task validate /path/to/task --json
   ```

   验证器返回 `"valid": true`。加上 `--workspace /path/to/workspace` 可检查外部资源引用。会话运行后，检查方块、相机视图和任务单元是否出现。两次录制之间点击 **Reset cube**，确认记录中的位姿随之变化。

字段类型见[任务配置结构](../reference/task.md)。启动会话的请求示例见 [HTTP API](../reference/http.md#start-and-stop-a-simulation)。
