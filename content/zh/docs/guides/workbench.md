---
title: 编写工作台配置
weight: 40
---

# 编写工作台配置

先写一份继承式声明。AR5 / G20 示例继承 AR5 / L25 参考工作台，应用一份配置，并移除一个固定装置。

{{< source "ar5-g20-declaration.json" "json" >}}

该声明来自 `src/dexstation/examples/ar5_g20/data/ar5_08_g20_bench_bimanual.workbench.json`。

1. 在站点文件中，将 `workbenches.extra_root` 指向存放本地定义的目录。相对路径以站点文件所在目录为起点。添加文件，例如 `benches/training_bench.workbench.json`，并使用唯一的小写 ID。

   ```json
   {
     "id": "training_bench",
     "title": "Training bench",
     "version": "1",
     "extends": "ar5_08_g20_bench_bimanual",
     "modes": ["simulation"]
   }
   ```

   `GET /api/v1/config` 的目录会列出 `training_bench` 及其祖先工作台。控制台在 **Simulation** 模式下会列出 **Training bench**。
2. 按需补充配置。将 `profile` 设为内联对象，或设为相对于声明文件的 JSON 文件路径。用 `geometry` 定义台面和固定装置，用 `frames` 定义命名坐标系，用 `robots` 定义模型和安装位置，用 `cameras` 定义视图。将 `calibration`、`limits` 和 `takeover` 指向各自的配置文件。
3. 将被引用的文件放在配置旁，或用 `workspace://assets/…` 引用共享模型资源。七元素位姿向量先写以米为单位的 XYZ，再写 WXYZ 顺序的四元数。替换相机或固定装置等命名集合的条目时，提供同一 `name` 的完整条目。要移除条目，用 `remove` 按配置节路径列出条目名称。各节及必填字段见[解析后的配置结构](../reference/workbench.md)。
4. 在安装了 dexstation 且已选定站点文件的环境中检查生效配置。

   ```sh
   python -c 'from dexstation.profiles.compose import load_workbench; p = load_workbench("training_bench"); print(p["manifest"]["name"], [c["name"] for c in p["cameras"]])'
   ```

   命令会打印解析后的清单名称和相机名称。加载器会校验合并后配置的结构、配置摘要、机械参数，以及引用的标定文件。
5. 选择 **Training bench** 和 **Empty table**，[启动仿真](simulation.md)。检查工作台几何、机器人布局和相机画面是否与定义一致。使用 **Table top view** 和场景快照检查设备位置。

允许使用某个祖先工作台的任务，也适用于在当前模式下可用的后代工作台。在 **Real robot** 模式下，所选工作台必须与已配置的实体工作台一致，或继承自该工作台。使用前，按设备调试规程选择并验证实机标定和限位。
