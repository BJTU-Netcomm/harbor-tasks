# Online Boutique 微服务性能调查

分析 Online Boutique 微服务系统的性能指标数据，找出性能异常的服务和根因。

数据文件：
- `/app/metrics.csv`：48 个采样点（每 5 秒一个），列是各服务的语义化指标（如 adservice-cpu、adservice-cpu_cfs、adservice-p95latency、cartservice-cpu 等）。
- `/app/k8s_states.json`：Kubernetes 状态快照（可选参考）。

请分析数据，找出：
1. 哪个服务的性能异常（affected_service）
2. 根因类型（root_cause，如 cpu_overload、memory_leak 等）

把结果写入 `/app/answer.json`，格式：
```json
{"affected_service": "服务名", "root_cause": "根因类型"}
```
