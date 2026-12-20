# Online Boutique 微服务性能调查（原始 Prometheus 指标）

分析 Prometheus 原始指标数据，找出性能异常的服务和根因。

数据文件：`/app/raw_metrics.json` —— Prometheus 的原始查询结果（`container_cpu_utilization_ratio` 指标），
每个 series 含 `metric`（原始 label，如 container_name）和 `values`（时间序列值）。

注意：
- 这是**原始指标**，没有语义化的服务列名，需要你自己从 label 里识别服务。
- 不同容器 CPU 利用率不同，需要判断哪个是异常、哪个是正常（如负载生成器天然高 CPU）。

请分析数据，找出性能异常的服务和根因，写入 `/app/answer.json`：
```json
{"affected_service": "服务名", "root_cause": "根因类型"}
```
