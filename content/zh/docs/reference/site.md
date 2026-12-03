---
title: 站点配置
weight: 40
---

# 站点配置

站点文件是为部署准备的 JSON 对象。将 `DEXSTATION_SITE_CONFIG` 设为该文件的路径，修改后重启服务。加载器先将文件递归合并到默认配置中，再进行校验。`DEXSTATION_WORKSPACE` 和 `DEXSTATION_DATA` 分别覆盖工作区和数据路径。用 `GET /api/v1/config` 检查会话的生效默认值。

下例设置数据目录、本地工作台配置目录和光栅化主操作视图。将数据路径替换为实际路径。

```json
{
  "data_root": "/path/to/recordings",
  "workbenches": {"extra_root": "benches"},
  "operator": {
    "main_view_renderer": {"renderer": "raster"}
  },
  "collection": {"task": "empty"}
}
```

## 字段

下表根据版本 `1ef9035` 的 `src/dexstation/contracts/schemas/site.schema.json` 生成。以点分隔的路径表示嵌套键，`<key>` 表示可配置的映射条目。**必填**标记针对已提供的上层对象。进程和设备设置以键及类型列出。

{{< source "site-fields.md" >}}
