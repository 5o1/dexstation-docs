| フィールド | 型または値 | 必須 | 制約 | 説明 |
| --- | --- | --- | --- | --- |
| `name` | 文字列 | はい | 最小の長さ `1`, パターン `"^[a-z][a-z0-9_]*$"` |  |
| `record` | 真偽値 | はい |  |  |
| `fps` | 整数 | はい | 最小値 `1`, 最大値 `60` |  |
| `real` | オブジェクト または null | はい |  | 実機カメラの割り当てとキャリブレーション参照です。 |
| `real.port_key` | 文字列 | はい | 最小の長さ `1` |  |
| `real.model` | 文字列 | はい | 最小の長さ `1` |  |
| `real.start_by_default` | 真偽値 | はい |  |  |
| `real.calibration` | オブジェクト | — |  |  |
| `sim` | null または オブジェクト | はい |  |  |
| `sim.parent` | 文字列 | はい | 最小の長さ `1` |  |
| `sim.pose_optical` | 数値の配列 | はい | 最小要素数 `7`, 最大要素数 `7` |  |
| `sim.intrinsics` | オブジェクト | はい |  |  |
| `sim.intrinsics.width` | 整数 | はい | 最小値 `1` |  |
| `sim.intrinsics.height` | 整数 | はい | 最小値 `1` |  |
| `sim.intrinsics.fx` | 数値 | はい |  |  |
| `sim.intrinsics.fy` | 数値 | はい |  |  |
| `sim.intrinsics.cx` | 数値 | はい |  |  |
| `sim.intrinsics.cy` | 数値 | はい |  |  |
| `sim.intrinsics.distortion` | 数値の配列 | はい |  |  |
| `sim.intrinsics.model` | 文字列 | はい | 最小の長さ `1` |  |
| `sim.status` | 文字列 | はい | 最小の長さ `1` |  |
| `sim.source` | 文字列 | はい | 最小の長さ `1` |  |
