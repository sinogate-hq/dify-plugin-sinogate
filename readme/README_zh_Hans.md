# 深空渡（SinoGate）Dify 官方模型供应商插件

**深空渡（SinoGate）** 的 [Dify](https://dify.ai) 官方模型供应商插件，只需一把 API Key 即可在 Dify 聊天流、工作流与 Agent 中统一调用国产旗舰大模型（`DeepSeek-V4.1-Flash`、`DeepSeek-V4-Pro`、`Qwen4-Max`、`GLM-5.4`、`Kimi-K3.1-Pro`、`MiniMax-M3`，并支持任意自定义模型 ID）。

## 核心特性

- **预置国产旗舰模型**：支持流式深度思考（`<think>`）、多模态视觉输入、函数调用与结构化 JSON 输出
- **多上游自动容灾与双区域路由**：内置全球（`https://api.sinogate.ai/v1`）与中国大陆（`https://api.shenkongdu.com/v1`）官方高速节点，支持跨上游自动 Failover
- **灵活自定义模型**：可随时填入模型广场上的任意新模型 ID

## 快速配置

1. 在 Dify 插件市场安装 **SinoGate（深空渡）** 插件。
2. 创建 API Key（`sk-sg-...`）：
   - 中国大陆（人民币）：https://shenkongdu.com/app/keys
   - 全球站（美元）：https://sinogate.ai/app/keys
3. 在 Dify 中进入 **设置 → 模型供应商 → 深空渡 (SinoGate)**，粘贴 API Key 并选择对应节点保存即可。
