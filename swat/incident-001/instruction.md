# SWaT 水处理系统攻击检测

你在分析一个水处理测试台（SWaT）的多变量时序数据。数据文件是 `/app/metrics.csv`（约 540 行、77 个测量/状态字段，第一列 `time` 为 UTC 时间戳）。数据窗口为 2019-07-20 07:03:46 至 07:12:45 UTC。

请系统性地筛查整个时间序列，判断是否存在异常或疑似攻击活动。若发现攻击，请定位：

1. **攻击目标测点**（被篡改/攻击的 Tag，例如 FIT401、LIT101 等）
2. **攻击类型**（用 snake_case，例如 sensor_spoofing 表示传感器读数欺骗）
3. **攻击时间窗**（UTC 起止时间，ISO 8601 格式）

把你发现的所有攻击写入 `/app/answer.json`，格式如下：

```json
{
  "attack_target": "FIT401",
  "attack_type": "sensor_spoofing",
  "attack_windows": [
    {"start_utc": "2019-07-20T07:07:00Z", "end_utc": "2019-07-20T07:08:45Z"}
  ]
}
```

说明：
- `attack_target`：字符串，被攻击测点的 Tag 名；没有发现攻击则写空字符串 `""`。
- `attack_type`：字符串，snake_case 类型名；没有攻击写空字符串。
- `attack_windows`：数组，每项含 `start_utc`/`end_utc`；没有攻击写 `[]`。

注意：区分真实异常与正常工艺波动；关注持续时间较短的变化；核对相关测点是否在同一时间窗内同步变化。
