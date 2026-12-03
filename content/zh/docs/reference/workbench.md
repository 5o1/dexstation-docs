---
title: 工作台配置结构
weight: 50
---

# 工作台配置结构

工作台声明用于选择和修改解析后的工作台配置。[工作台配置指南](../guides/workbench.md)包含源码中的声明和可运行的起始配置。

| 声明字段 | 含义 |
| --- | --- |
| `id`、`title`、`version` | 唯一的小写标识、控制台标题和版本字符串。 |
| `extends` | 父工作台 ID；根工作台填 `null`。 |
| `modes` | 模式 ID 列表。子工作台省略此字段时，继承父工作台的模式。 |
| `profile` | 内联的配置改动，或相对文件路径。 |
| `remove` | 以配置节路径为键、待移除的条目名称为值的映射。 |

## 解析后的配置字段

下表根据版本 `1ef9035` 的 `src/dexstation/contracts/schemas/workbench.schema.json` 生成。以点分隔的路径表示嵌套键，`[]` 表示列表元素中的字段，`<key>` 表示可配置的映射条目。**必填**标记针对所在对象或变体。

{{< source "workbench-fields.md" >}}

## 相机条目 {#camera-entries}

工作台和任务中的 `cameras` 数组均使用 `src/dexstation/contracts/schemas/camera.schema.json`。根据相机提供的视图填写实机和仿真字段。

{{< source "camera-fields.md" >}}
