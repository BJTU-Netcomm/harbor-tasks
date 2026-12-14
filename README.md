# Harbor Tasks

BJTU-Netcomm 实验室的水厂 / 微服务领域 [Harbor](https://github.com/harbor-framework/harbor) 评测任务仓库。每个任务是一个自包含目录，可直接用 Harbor 运行。

## 目录结构

按领域分类：

```
.
├── swat/            # SWaT 水处理攻击检测任务
│   └── incident-001/
├── clarifier/       # 机加池排泥决策（待添加）
├── wadi/            # WADI 供水攻击检测（待添加）
└── microservice/    # 微服务性能调查（待添加）
```

每个任务目录是标准 Harbor task 结构：

```
<任务>/
├── instruction.md        # 题目（agent 只读这个 + 环境里的数据）
├── task.toml             # 任务配置（超时、产出文件、资源）
├── environment/          # agent 运行环境（Dockerfile + 数据）
├── tests/                # 评分器（expected.json 真值 + verify.py 规则评分）
└── solution/             # oracle 参考解
```

## 运行一个任务

先用 oracle 验证任务本身正确（应得 1 分）：

```bash
harbor run -p swat/incident-001 -a oracle
```

再用真实 agent 评测：

```bash
harbor run -p swat/incident-001 \
  -a codex -m deepseek/deepseek-v4-pro \
  --base-url https://api.deepseek.com \
  --api-format openai_responses \
  --api-key-name DEEPSEEK_API_KEY
```

> 国内环境跑 codex/qwen-coder 等需要 apt/npm 下载的 agent 时，请按本机说明配置国内镜像与代理，否则 agent 安装会卡在 Debian/nodejs 源。

## 数据说明

任务里的时序数据（如 `metrics.csv`）来自受使用条款约束的公开数据集（iTrust SWaT/WADI），**不随仓库分发**。运行前需将授权数据放到对应任务的 `environment/` 目录（文件名见该任务的 Dockerfile `COPY` 指令，数据文件已被 `.gitignore` 排除）。

## 任务来源

任务由本实验室的 ReAct Agent 项目（水厂 / 微服务领域分析）中的 case 转换而来。转换时把「开放式调查 + 过程评估（O/H/D、证据、安全边界）」降维为「封闭式问答 + 结果评估（0/1 规则评分）」。原始 case 的过程评估保留在源项目的 grader 中。
