| 字段 | 类型或取值 | 必填 | 约束 | 说明 |
| --- | --- | --- | --- | --- |
| `name` | 字符串 | 是 | 最小长度 `1`, 匹配模式 `"^[a-z][a-z0-9_]*$"` |  |
| `record` | 布尔值 | 是 |  |  |
| `fps` | 整数 | 是 | 最小值 `1`, 最大值 `60` |  |
| `real` | 对象 或 null | 是 |  | 实体相机的绑定和标定引用。 |
| `real.port_key` | 字符串 | 是 | 最小长度 `1` |  |
| `real.model` | 字符串 | 是 | 最小长度 `1` |  |
| `real.start_by_default` | 布尔值 | 是 |  |  |
| `real.calibration` | 对象 | — |  |  |
| `sim` | null 或 对象 | 是 |  |  |
| `sim.parent` | 字符串 | 是 | 最小长度 `1` |  |
| `sim.pose_optical` | 数值数组 | 是 | 最少元素数 `7`, 最多元素数 `7` |  |
| `sim.intrinsics` | 对象 | 是 |  |  |
| `sim.intrinsics.width` | 整数 | 是 | 最小值 `1` |  |
| `sim.intrinsics.height` | 整数 | 是 | 最小值 `1` |  |
| `sim.intrinsics.fx` | 数值 | 是 |  |  |
| `sim.intrinsics.fy` | 数值 | 是 |  |  |
| `sim.intrinsics.cx` | 数值 | 是 |  |  |
| `sim.intrinsics.cy` | 数值 | 是 |  |  |
| `sim.intrinsics.distortion` | 数值数组 | 是 |  |  |
| `sim.intrinsics.model` | 字符串 | 是 | 最小长度 `1` |  |
| `sim.status` | 字符串 | 是 | 最小长度 `1` |  |
| `sim.source` | 字符串 | 是 | 最小长度 `1` |  |
