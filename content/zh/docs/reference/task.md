---
title: 任务配置结构
weight: 60
---

# 任务配置结构

任务配置使用 Schema 标识 `dexhand-task-v1`。物体和相机示例见[编写任务配置](../guides/task.md)。

## 字段

下表根据版本 `391277b` 的 `src/dexstation/contracts/schemas/task.schema.json` 生成。以点分隔的路径表示嵌套键，`[]` 表示列表元素中的字段，`<key>` 表示可配置的映射条目。**必填**标记针对所在对象或变体。物体几何和评估的字段随所选类型而变。

有关 `recording` 的示例，见[录制任务专有数据](../guides/recording.md#record-task-specific-data)。

{{< source "task-fields.md" >}}
