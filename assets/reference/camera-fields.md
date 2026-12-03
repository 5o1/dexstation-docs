| Field | Type or values | Required | Constraints | Description |
| --- | --- | --- | --- | --- |
| `name` | string | yes | minimum length `1`, pattern `"^[a-z][a-z0-9_]*$"` |  |
| `record` | boolean | yes |  |  |
| `fps` | integer | yes | minimum `1`, maximum `60` |  |
| `real` | object or null | yes |  | Physical camera binding and calibration references. |
| `real.port_key` | string | yes | minimum length `1` |  |
| `real.model` | string | yes | minimum length `1` |  |
| `real.start_by_default` | boolean | yes |  |  |
| `real.calibration` | object | — |  |  |
| `sim` | null or object | yes |  |  |
| `sim.parent` | string | yes | minimum length `1` |  |
| `sim.pose_optical` | array of number | yes | fewest items `7`, most items `7` |  |
| `sim.intrinsics` | object | yes |  |  |
| `sim.intrinsics.width` | integer | yes | minimum `1` |  |
| `sim.intrinsics.height` | integer | yes | minimum `1` |  |
| `sim.intrinsics.fx` | number | yes |  |  |
| `sim.intrinsics.fy` | number | yes |  |  |
| `sim.intrinsics.cx` | number | yes |  |  |
| `sim.intrinsics.cy` | number | yes |  |  |
| `sim.intrinsics.distortion` | array of number | yes |  |  |
| `sim.intrinsics.model` | string | yes | minimum length `1` |  |
| `sim.status` | string | yes | minimum length `1` |  |
| `sim.source` | string | yes | minimum length `1` |  |
