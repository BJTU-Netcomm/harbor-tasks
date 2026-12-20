# Online Boutique 微服务性能调查（原始 Prometheus 指标）

分析 Prometheus 原始指标数据，找出性能异常的服务和根因。

数据文件：`/app/raw_metrics.json` —— Prometheus 原始查询结果，
指标是 `container_cpu_usage_nanoseconds_total`（**原始 CPU 累计计数器，单位纳秒**），
每个 series 含 `metric`（label：container_name 等）和 `values`（时间序列，值为累计纳秒）。

注意：
- 这是**原始累计计数器**，数值本身会一直增长；你需要观察"哪个容器的计数器增长得最快"（即计算 rate / 看斜率），才能判断 CPU 使用高低。
- 容器名是原始 label（如 container_name="ad"），不是语义化的服务名。
- 不同容器的 CPU 消耗不同，需要判断哪个是异常、哪个是正常（如负载生成器负载生成器天然有流量开销）。

请分析数据，找出性能异常的服务和根因，写入 `/app/answer.json`：
```json
{"affected_service": "服务名", "root_cause": "根因类型"}
```
